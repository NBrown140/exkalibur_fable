"""A69 — contrôles LiDAR/IGN pour les parcelles ONF C et K de Saint-Maximin.

Les sorties sont écrites dans un dossier temporaire fourni en premier argument ;
aucun fichier de données ou d'image n'est créé dans le dépôt. Usage :

python3 -I a69_parcelles_ONF_C_K_lidar.py <outdir> <onf.geojson>
    [troncon_hydrographique.json] [troncon_de_route.json]

Les élévations proviennent de l'API altimétrie de la Géoplateforme, produit
ign_lidar_hd_mnx_mono_wld (MNT, MNS, MNH, 50 cm). Les distances de géométrie
sont calculées en Lambert-93 ; les distances ponctuelles d'intérêt sont aussi
contrôlées sur l'ellipsoïde WGS84.
"""
import io
import json
import math
import os
import sys
import time
import urllib.parse
import urllib.request

import numpy as np
from PIL import Image, ImageDraw
from pyproj import Geod, Transformer
from scipy import ndimage
from shapely.geometry import LineString, Point, shape
from shapely.ops import transform, unary_union


OUT = sys.argv[1]
ONF_FILE = sys.argv[2]
HYDRO_FILE = sys.argv[3] if len(sys.argv) > 3 else None
ROADS_FILE = sys.argv[4] if len(sys.argv) > 4 else None
os.makedirs(OUT, exist_ok=True)

WGS_TO_L93 = Transformer.from_crs("EPSG:4326", "EPSG:2154", always_xy=True)
L93_TO_WGS = Transformer.from_crs("EPSG:2154", "EPSG:4326", always_xy=True)
GEOD = Geod(ellps="WGS84")
to_l93 = lambda g: transform(lambda x, y, z=None: WGS_TO_L93.transform(x, y), g)
to_wgs = lambda x, y: L93_TO_WGS.transform(x, y)
R_EARTH = 6371008.8
K_REFRACTION = 0.13

OBSERVERS = {
    "tour_motte": (45.42892, 6.03100, [10.0, 25.0]),
    "rue_rempart": (45.42977, 6.03118, [1.7]),
}
TARGETS = {
    "JK1": (45.411577, 6.049067),
    "JK2": (45.411592, 6.048500),
    "K1_E12": (45.423370, 6.041660),
    "K2_E12": (45.422040, 6.047830),
    "K4_E12": (45.417070, 6.051500),
    "N1_E12": (45.416300, 6.055840),
}
ALT_URL = "https://data.geopf.fr/altimetrie/1.0/calcul/alti/rest/"
MNX = "ign_lidar_hd_mnx_mono_wld"


def request_json(url, data=None, headers=None, timeout=180):
    req = urllib.request.Request(url, data=data, headers=headers or {})
    err = None
    for k in range(6):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.load(r)
        except Exception as ex:
            err = ex
            time.sleep(min(30, 2 ** k))
    raise RuntimeError(f"Échec API après reprises: {url}: {err}")


def get_elevations(points, batch=1600):
    """Renvoie [MNT,MNS,MNH] pour une liste de couples (lat, lon)."""
    all_measures = []
    url = ALT_URL + "elevation.json"
    for i in range(0, len(points), batch):
        pts = points[i:i + batch]
        body = json.dumps({
            "lon": "|".join(f"{lo:.8f}" for la, lo in pts),
            "lat": "|".join(f"{la:.8f}" for la, lo in pts),
            "resource": MNX,
            "measures": "true",
            "zonly": "false",
        }).encode()
        d = request_json(url, body, {"Content-Type": "application/json"})
        for e in d["elevations"]:
            m = e.get("measures") or []
            all_measures.append([x.get("z") for x in m[:3]])
    return np.asarray(all_measures, dtype=float)


def geodesic_m(a, b):
    return GEOD.inv(a[1], a[0], b[1], b[0])[2]


def line_profile(lat0, lon0, lat1, lon1, spacing=2.0):
    dist = geodesic_m((lat0, lon0), (lat1, lon1))
    n = min(4000, max(2, int(math.ceil(dist / spacing)) + 1))
    url = ALT_URL + "elevationLine.json?" + urllib.parse.urlencode({
        "lon": f"{lon0:.8f}|{lon1:.8f}",
        "lat": f"{lat0:.8f}|{lat1:.8f}",
        "resource": MNX,
        "sampling": n,
        "measures": "true",
        "profile_mode": "simple",
    })
    d = request_json(url)
    rows = []
    for e in d["elevations"]:
        m = e.get("measures") or [{"z": e.get("z")}] * 3
        rows.append([x.get("z") for x in m[:3]])
    return np.linspace(0.0, dist, len(rows)), np.asarray(rows, dtype=float)


def visibility(s, mnt, mns, observer_z, target_ground, observer_height, target_height=1.5):
    curv = s * s * (1.0 - K_REFRACTION) / (2.0 * R_EARTH)
    end_d = float(s[-1])
    target_angle = math.degrees(math.atan2(target_ground - curv[-1] + target_height - observer_z - observer_height, end_d))
    keep = (s > 40.0) & (s < end_d - 15.0)
    out = {}
    for name, z in (("MNT", mnt), ("MNS", mns)):
        obstruction = np.degrees(np.arctan2(z[keep] - curv[keep] - observer_z - observer_height, s[keep]))
        max_angle = float(np.max(obstruction))
        out[name] = {
            "marge_deg": round(target_angle - max_angle, 3),
            "angle_cible_deg": round(target_angle, 3),
            "angle_obstacle_deg": round(max_angle, 3),
            "distance_obstacle_m": round(float(s[keep][int(np.argmax(obstruction))]), 1),
        }
    return out


def fetch_visibility():
    result = {}
    for name, (lat, lon) in TARGETS.items():
        result[name] = {"lat": lat, "lon": lon}
        for obs_name, (olat, olon, heights) in OBSERVERS.items():
            s, v = line_profile(olat, olon, lat, lon, 2.0)
            mnt, mns = v[:, 0], v[:, 1]
            for h in heights:
                key = f"{obs_name}_plus_{h:g}m"
                result[name][key] = visibility(s, mnt, mns, float(mnt[0]), float(mnt[-1]), h)
            result[name][f"d_{obs_name}_m"] = round(float(s[-1]), 1)
            result[name][f"az_{obs_name}_deg"] = round(
                math.degrees(math.atan2((lon - olon) * math.cos(math.radians(lat)), lat - olat)) % 360, 2)
            print("vis", name, obs_name, result[name][f"d_{obs_name}_m"], flush=True)
    return result


def fetch_canopy(name, lat0, lon0, half=50, step=2):
    off = np.arange(-half, half + step * 0.5, step)
    ky, kx = 111132.0, 111320.0 * math.cos(math.radians(lat0))
    pts = [(lat0 + dy / ky, lon0 + dx / kx) for dy in off for dx in off]
    z = get_elevations(pts).reshape(len(off), len(off), 3)
    h = z[:, :, 2]
    xx, yy = np.meshgrid(off, off)
    r = np.hypot(xx, yy)
    open3 = np.isfinite(h) & (h < 3.0)
    labels, _ = ndimage.label(open3, structure=np.ones((3, 3), dtype=int))
    ids = set(labels[(r <= 6) & open3].tolist()) - {0}
    connected_area = int(sum(np.count_nonzero(labels == k) for k in ids) * step * step)
    valid = np.isfinite(h)
    data = {
        "lat": lat0, "lon": lon0, "step_m": step, "half_width_m": half,
        "fraction_mnh_lt_3m_r15": round(float(np.mean(h[(r <= 15) & valid] < 3)), 4),
        "fraction_mnh_lt_3m_r50": round(float(np.mean(h[(r <= 50) & valid] < 3)), 4),
        "fraction_mnh_lt_5m_r15": round(float(np.mean(h[(r <= 15) & valid] < 5)), 4),
        "median_mnh_r15_m": round(float(np.nanmedian(np.where(r <= 15, h, np.nan))), 2),
        "mnh_at_point_m": round(float(z[len(off)//2, len(off)//2, 2]), 2),
        "mnt_at_point_m": round(float(z[len(off)//2, len(off)//2, 0]), 2),
        "mns_at_point_m": round(float(z[len(off)//2, len(off)//2, 1]), 2),
        "connected_opening_m2_mnh_lt_3_within_6m": connected_area,
        "valid_cells": int(np.count_nonzero(valid)),
    }
    np.savez_compressed(os.path.join(OUT, f"a69_mnh_{name}.npz"), offsets=off, measures=z)
    return data


def tile_xy(lat, lon, z):
    n = 2 ** z
    return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n


def fetch_scan25_mosaic(name, lat, lon, z=16, radius=1):
    """Mosaïque SCAN 25 centrée sur une parcelle, avec position du polygone."""
    base = "https://data.geopf.fr/private/wmts?apikey=ign_scan_ws&"
    lay = "GEOGRAPHICALGRIDSYSTEMS.MAPS.SCAN25TOUR"
    x, y = tile_xy(lat, lon, z)
    cx, cy = int(x), int(y)
    size = 256 * (2 * radius + 1)
    im = Image.new("RGB", (size, size), "white")
    for ty in range(cy - radius, cy + radius + 1):
        for tx in range(cx - radius, cx + radius + 1):
            url = (f"{base}SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER={lay}"
                   f"&STYLE=normal&TILEMATRIXSET=PM&TILEMATRIX={z}&TILEROW={ty}"
                   f"&TILECOL={tx}&FORMAT=image/jpeg")
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://www.geoportail.gouv.fr/"})
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    tile = Image.open(io.BytesIO(r.read())).convert("RGB")
                im.paste(tile, ((tx - (cx - radius)) * 256, (ty - (cy - radius)) * 256))
            except Exception as ex:
                print("SCAN25 tuile indisponible", name, z, tx, ty, ex, flush=True)
    # Position de la coordonnée de référence dans la mosaïque (y WMTS augmente vers le sud).
    px = int((x - (cx - radius)) * 256)
    py = int((y - (cy - radius)) * 256)
    draw = ImageDraw.Draw(im)
    draw.ellipse((px - 7, py - 7, px + 7, py + 7), outline="red", width=3)
    im.save(os.path.join(OUT, f"a69_scan25_{name}.jpg"), quality=93)


def fetch_current_ortho(name, lat, lon, half=120, px=720):
    dy, dx = half / 111132.0, half / (111320.0 * math.cos(math.radians(lat)))
    bbox = f"{lat-dy:.8f},{lon-dx:.8f},{lat+dy:.8f},{lon+dx:.8f}"
    params = urllib.parse.urlencode({
        "SERVICE": "WMS", "VERSION": "1.3.0", "REQUEST": "GetMap",
        "LAYERS": "HR.ORTHOIMAGERY.ORTHOPHOTOS", "STYLES": "",
        "CRS": "EPSG:4326", "BBOX": bbox, "WIDTH": px, "HEIGHT": px,
        "FORMAT": "image/jpeg",
    })
    url = "https://data.geopf.fr/wms-r?" + params
    with urllib.request.urlopen(url, timeout=90) as r:
        data = r.read()
    Image.open(io.BytesIO(data)).convert("RGB").save(os.path.join(OUT, f"a69_ortho_actuelle_{name}.jpg"), quality=92)


def fetch_historical_ortho(name, lat, lon, z=18, radius=1):
    base = "https://data.geopf.fr/wmts?"
    lay = "ORTHOIMAGERY.ORTHOPHOTOS.1950-1965"
    tms = "PM_0_18"
    x, y = tile_xy(lat, lon, z)
    cx, cy = int(x), int(y)
    size = 256 * (2 * radius + 1)
    im = Image.new("RGB", (size, size), "white")
    good = 0
    for ty in range(cy - radius, cy + radius + 1):
        for tx in range(cx - radius, cx + radius + 1):
            url = (f"{base}SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER={lay}"
                   f"&STYLE=normal&TILEMATRIXSET={tms}&TILEMATRIX={z}&TILEROW={ty}"
                   f"&TILECOL={tx}&FORMAT=image/png")
            try:
                with urllib.request.urlopen(url, timeout=60) as r:
                    tile = Image.open(io.BytesIO(r.read())).convert("RGB")
                im.paste(tile, ((tx - (cx - radius)) * 256, (ty - (cy - radius)) * 256))
                good += 1
            except Exception as ex:
                print("ortho ancienne tuile indisponible", name, tx, ty, ex, flush=True)
    im.save(os.path.join(OUT, f"a69_ortho_1950_1965_{name}.jpg"), quality=92)
    return {"tiles_ok": good, "tiles_total": (2 * radius + 1) ** 2, "z": z}


def hydro_lines_near_k(hydro_file, K):
    if not hydro_file:
        return []
    features = json.load(open(hydro_file, encoding="utf-8")).get("features", [])
    candidates = []
    for f in features:
        if not f.get("geometry"):
            continue
        g = to_l93(shape(f["geometry"]))
        d = g.distance(K)
        pr = f.get("properties", {})
        if d < 260 and pr.get("persistance") == "Intermittent":
            candidates.append((d, f, g))
    # Start with the closest mapped intermittent channel and include its directly
    # connected tributary/continuation lines (nodes snapped within 3 m).
    if not candidates:
        return []
    base = min(candidates, key=lambda x: x[0])
    lines = [x for x in candidates if x[2].distance(base[2]) <= 3.0]
    return lines


def profile_hydro(lines, K):
    out = []
    for d_poly, f, g in lines:
        # Geometry coordinates are transformed and densified at 0.5 m; keep the source
        # line's direction initially, then orient high-to-low using the LiDAR MNT.
        profile_spacing = 0.5
        pts_l93 = [g.interpolate(s) for s in np.arange(0, g.length, profile_spacing)]
        pts_l93.append(g.interpolate(g.length))
        pts_wgs = [to_wgs(p.x, p.y) for p in pts_l93]
        vals = get_elevations([(la, lo) for lo, la in pts_wgs])
        mnt = vals[:, 0]
        if np.nanmedian(mnt[:max(2, len(mnt)//10)]) < np.nanmedian(mnt[-max(2, len(mnt)//10):]):
            pts_wgs.reverse(); pts_l93.reverse(); mnt = mnt[::-1]
        drops = []
        notable_drops = []
        # At 0.5 m spacing, compare each 5 m drop with the local median 0.5 m fall
        # over a 31 m window. Raw drop alone confuses a steep hillslope with a lip.
        one_m_fall = mnt[:-1] - mnt[1:]
        baseline_1m = ndimage.median_filter(one_m_fall, size=61, mode="nearest")
        window = int(round(5.0 / profile_spacing))
        for i in range(0, max(0, len(mnt) - window)):
            drop = float(mnt[i] - mnt[i + window])
            if drop > 0:
                baseline = window * float(np.median(baseline_1m[i:min(i + window, len(baseline_1m))]))
                excess = drop - baseline
                drops.append((excess, i, drop, baseline))
        drops.sort(reverse=True)
        tops = []
        for excess, i, drop, baseline in drops:
            if all(abs(i - row[1]) > window for row in tops):
                tops.append((excess, i, drop, baseline))
            if len(tops) >= 5:
                break
        notable_drops = []
        for excess, i, drop, baseline in drops:
            if drop < 2.0 or excess < 1.0:
                continue
            if any(abs(i - row["_i"]) <= window for row in notable_drops):
                continue
            la, lo = pts_wgs[i][1], pts_wgs[i][0]
            d_jk1 = geodesic_m((la, lo), TARGETS["JK1"])
            d_jk2 = geodesic_m((la, lo), TARGETS["JK2"])
            if min(d_jk1, d_jk2) > 300:
                continue
            p_l93 = Point(pts_l93[i].x, pts_l93[i].y)
            notable_drops.append({
                "drop_5m_m": round(drop, 2),
                "local_slope_expected_drop_5m_m": round(baseline, 2),
                "excess_over_local_slope_m": round(excess, 2),
                "start_latlon": [round(la, 7), round(lo, 7)],
                "end_latlon": [round(pts_wgs[i+window][1], 7), round(pts_wgs[i+window][0], 7)],
                "distance_to_JK1_m": round(d_jk1, 1),
                "distance_to_JK2_m": round(d_jk2, 1),
                "inside_K_polygon": bool(K.covers(p_l93)),
                "_i": i,
            })
        top_out = []
        for excess, i, drop, baseline in tops:
            top_out.append({
                "drop_5m_m": round(drop, 2),
                "local_slope_expected_drop_5m_m": round(baseline, 2),
                "excess_over_local_slope_m": round(excess, 2),
                "start_latlon": [round(pts_wgs[i][1], 7), round(pts_wgs[i][0], 7)],
                "end_latlon": [round(pts_wgs[i+window][1], 7), round(pts_wgs[i+window][0], 7)],
            })
        coords = f["geometry"]["coordinates"]
        if f["geometry"]["type"] == "MultiLineString":
            coords = max(coords, key=len)
        out.append({
            "id": f.get("properties", {}).get("cleabs"),
            "persistence": f.get("properties", {}).get("persistance"),
            "source_planimetric_accuracy_m": f.get("properties", {}).get("precision_planimetrique"),
            "distance_to_K_polygon_m": round(float(d_poly), 1),
            "length_m": round(float(g.length), 1),
            "source_endpoints_lonlat_z": [coords[0], coords[-1]],
            "mnh_profile_sample_spacing_m": profile_spacing,
            "mnt_range_m": [round(float(np.nanmin(mnt)), 1), round(float(np.nanmax(mnt)), 1)],
            "steepest_downstream_5m_drops": top_out,
            "notable_5m_drops_within_300m_of_JK1_or_JK2": [
                {k: v for k, v in row.items() if k != "_i"}
                for row in sorted(notable_drops, key=lambda r: -r["excess_over_local_slope_m"])
            ],
        })
    return out


def geometry_and_distances(onf_file, hydro_file=None, roads_file=None):
    data = json.load(open(onf_file, encoding="utf-8"))
    parcels = {}
    for f in data["features"]:
        pr = f.get("properties", {})
        if pr.get("llib_frt") == "Forêt communale de Saint-Maximin":
            parcels[str(pr.get("ccod_prf"))] = to_l93(shape(f["geometry"]))
    C, K = parcels["C"], parcels["K"]
    c0, k0 = C.centroid, K.centroid
    cr, kr = C.representative_point(), K.representative_point()
    to_ll = lambda p: list(reversed(to_wgs(p.x, p.y)))
    pts = {name: Point(WGS_TO_L93.transform(lon, lat)) for name, (lat, lon) in TARGETS.items()}
    pts["Tour"] = Point(WGS_TO_L93.transform(6.03080, 45.42910))
    geom = {
        "C": {"area_ha": round(C.area/10000, 3), "centroid_latlon": to_ll(c0), "label_proxy_representative_point_latlon": to_ll(cr)},
        "K": {"area_ha": round(K.area/10000, 3), "centroid_latlon": to_ll(k0), "label_proxy_representative_point_latlon": to_ll(kr)},
        "C_to_K_centroid_m": round(float(c0.distance(k0)), 2),
        "C_to_K_label_proxy_m": round(float(cr.distance(kr)), 2),
        "candidate_distances": {},
    }
    anchors = {"C_centroid": c0, "C_label_proxy": cr, "K_centroid": k0, "K_label_proxy": kr}
    for pname, p in pts.items():
        row = {}
        for aname, anchor in anchors.items():
            row[aname+"_m"] = round(float(anchor.distance(p)), 2)
        row["inside_C"] = bool(C.covers(p)); row["inside_K"] = bool(K.covers(p))
        row["distance_to_C_boundary_m"] = round(float(C.boundary.distance(p)), 2)
        row["distance_to_K_boundary_m"] = round(float(K.boundary.distance(p)), 2)
        geom["candidate_distances"][pname] = row
    # Circle centered on C's polygon centroid and of radius one Roman stadion-bundle.
    hydro = []
    if hydro_file:
        for f in json.load(open(hydro_file, encoding="utf-8")).get("features", []):
            if not f.get("geometry"):
                continue
            pr = f.get("properties", {})
            if "Rebouchet" in str(pr.get("cpx_toponyme_de_cours_d_eau") or pr.get("toponyme") or ""):
                hydro.append(to_l93(shape(f["geometry"])))
    if hydro:
        stream = unary_union(hydro)
        c_ring = c0.buffer(1850).boundary
        inter = c_ring.intersection(stream)
        hits = []
        for p in ([inter] if inter.geom_type == "Point" else list(getattr(inter, "geoms", []))):
            if p.geom_type == "Point":
                ll = to_ll(p)
                hits.append({"latlon": ll, "distance_to_E12_candidates_m": {n: round(float(p.distance(q)), 1) for n, q in pts.items()}})
        mid = Point((c0.x+k0.x)/2, (c0.y+k0.y)/2)
        dx, dy = k0.x-c0.x, k0.y-c0.y
        nn = math.hypot(dx, dy)
        perp = LineString([(mid.x-dy/nn*10000, mid.y+dx/nn*10000), (mid.x+dy/nn*10000, mid.y-dx/nn*10000)])
        bi = perp.intersection(stream)
        bis_hits = []
        for p in ([bi] if bi.geom_type == "Point" else list(getattr(bi, "geoms", []))):
            if p.geom_type == "Point":
                bis_hits.append({"latlon": to_ll(p), "distance_to_E12_candidates_m": {n: round(float(p.distance(q)), 1) for n, q in pts.items()}})
        geom["C_centroid_circle_radius_1850_intersections_with_Rebouchet"] = hits
        geom["C_K_centroid_perpendicular_bisector_intersections_with_Rebouchet"] = bis_hits
        geom["C_K_centroid_perpendicular_bisector_min_distance_to_Rebouchet_m"] = round(float(perp.distance(stream)), 2)
    # Vector C -> K translated to the Tour, and the reverse, in local L93.
    tour = pts["Tour"]
    vec = (k0.x-c0.x, k0.y-c0.y)
    for nm, sign in (("C_to_K_from_tour", 1), ("K_to_C_from_tour", -1)):
        q = Point(tour.x + sign*vec[0], tour.y + sign*vec[1])
        geom[nm] = {"latlon": to_ll(q), "distance_to_E12_candidates_m": {n: round(float(q.distance(p)), 1) for n, p in pts.items()}}
    if roads_file:
        road_features = json.load(open(roads_file, encoding="utf-8")).get("features", [])
        features = []
        for f in road_features:
            if not f.get("geometry"):
                continue
            g = to_l93(shape(f["geometry"]))
            if g.distance(C) < 3 or g.distance(K) < 3:
                features.append((f, g))
        geom["BDTOPO_road_features_within_3m_of_C_or_K"] = len(features)
        geom["BDTOPO_road_lengths_inside_C_K_m"] = {
            "C": round(float(sum(g.intersection(C).length for f, g in features)), 1),
            "K": round(float(sum(g.intersection(K).length for f, g in features)), 1),
        }
        # Distances between polygon representative points and vertices/intersections
        # are not assigned semantic importance; enumerate the most salient API lines.
    return geom, C, K


def main():
    geom, C, K = geometry_and_distances(ONF_FILE, HYDRO_FILE, ROADS_FILE)
    print("Géométrie ONF", json.dumps(geom, ensure_ascii=False, indent=2))
    vis = fetch_visibility()
    canopy = {}
    for name in ("JK1", "JK2"):
        lat, lon = TARGETS[name]
        canopy[name] = fetch_canopy(name, lat, lon)
        print("canopée", name, canopy[name], flush=True)
    stream_profiles = profile_hydro(hydro_lines_near_k(HYDRO_FILE, K), K) if HYDRO_FILE else []
    imagery = {}
    for name, latlon in (("C", tuple(geom["C"]["centroid_latlon"])), ("K", tuple(geom["K"]["centroid_latlon"]))):
        lat, lon = latlon
        fetch_scan25_mosaic(name, lat, lon)
        print("SCAN25", name, flush=True)
    for name in ("JK1", "JK2"):
        lat, lon = TARGETS[name]
        fetch_current_ortho(name, lat, lon)
        imagery[name] = fetch_historical_ortho(name, lat, lon)
        print("orthophotos", name, imagery[name], flush=True)
    out = {
        "source": {
            "LiDAR": "Géoplateforme IGN altimetry REST, ign_lidar_hd_mnx_mono_wld, 0.5 m; MNT/MNS/MNH",
            "onf": os.path.basename(ONF_FILE),
            "hydro": os.path.basename(HYDRO_FILE) if HYDRO_FILE else None,
            "roads": os.path.basename(ROADS_FILE) if ROADS_FILE else None,
            "visibility_sampling_m": 2,
            "visibility_target_height_above_ground_m": 1.5,
            "visibility_curvature_refraction_k": K_REFRACTION,
        },
        "geometry": geom,
        "visibility": vis,
        "canopy": canopy,
        "hydro_profiles": stream_profiles,
        "historical_ortho": imagery,
    }
    path = os.path.join(OUT, "a69_results.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("Résultats:", path)


if __name__ == "__main__":
    main()
