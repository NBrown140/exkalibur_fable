"""Extrait, pour chaque ravin, les points LiDAR HD (toutes classes) dans une bande de ±40 m
autour de la ligne guide BD TOPO. Lecture des LAZ par morceaux (laspy + lazrs).
Usage: python -I extract.py <dossier_laz> <out_dir>"""
import sys, json, math, glob
import numpy as np, laspy
from pyproj import Transformer
from shapely.geometry import shape, LineString, Point
from shapely.ops import linemerge

laz_dir, out_dir = sys.argv[1], sys.argv[2]
T = Transformer.from_crs("EPSG:4326", "EPSG:2154", always_xy=True)
H = json.load(open(f"{out_dir}/bdtopo_troncon_hydrographique.json"))["features"]
seg = {f["properties"]["cleabs"]: LineString([T.transform(c[0], c[1]) for c in shape(f["geometry"]).coords]) for f in H}

def chain(ids):
    return linemerge([seg[i] for i in ids]) if len(ids) > 1 else seg[ids[0]]

def window(line, pt, up, down):
    """portion de la ligne de s0-up à s0+down (sens BD TOPO = amont→aval)"""
    s0 = line.project(Point(pt)); a, b = max(0, s0 - up), min(line.length, s0 + down)
    pts = [line.interpolate(s) for s in np.arange(a, b, 1.0)] + [line.interpolate(b)]
    return LineString([(p.x, p.y) for p in pts]), s0 - a

K = {"K1": T.transform(6.04166, 45.42337), "K2": T.transform(6.04783, 45.42204), "K4": T.transform(6.05150, 45.41707)}
# K1 : tout le ravin vers l'étang (856 m). K2 : 200 m amont / 500 m aval (le ruisseau de K2 rejoint la tête du ravin de K1).
# K4 : 200 m amont / 500 m aval du point le plus proche.
L1 = seg["TRON_EAU0000000246605326"]
ravins = {
    "K1": (L1, 0.0),
    "K2": window(chain(["TRON_EAU0000000007482230", "TRON_EAU0000000246605326"]), K["K2"], 200, 500),
    "K4": window(chain(["TRON_EAU0000000007482228", "TRON_EAU0000000007482222"]), K["K4"], 200, 500),
}
BUF = 40.0
meta = {}
for name, (line, s_junction) in ravins.items():
    poly = line.buffer(BUF); minx, miny, maxx, maxy = poly.bounds
    keep = {k: [] for k in ["x", "y", "z", "c", "rn", "nr", "i"]}
    for f in sorted(glob.glob(f"{laz_dir}/*.laz")):
        with laspy.open(f) as fh:
            hd = fh.header
            if hd.maxs[0] < minx or hd.mins[0] > maxx or hd.maxs[1] < miny or hd.mins[1] > maxy: continue
            for ch in fh.chunk_iterator(4_000_000):
                x, y = ch.x, ch.y
                m = (x >= minx) & (x <= maxx) & (y >= miny) & (y <= maxy)
                if not m.any(): continue
                keep["x"].append(x[m]); keep["y"].append(y[m]); keep["z"].append(ch.z[m])
                keep["c"].append(np.asarray(ch.classification[m], dtype=np.uint8))
                keep["rn"].append(np.asarray(ch.return_number[m], dtype=np.uint8))
                keep["nr"].append(np.asarray(ch.number_of_returns[m], dtype=np.uint8))
                keep["i"].append(np.asarray(ch.intensity[m], dtype=np.uint16))
    A = {k: np.concatenate(v) if v else np.array([]) for k, v in keep.items()}
    # filtre fin : distance à la ligne ≤ BUF (bbox → bande)
    from shapely import points as shp_points, distance as shp_distance
    d = shp_distance(shp_points(np.c_[A["x"], A["y"]]), line) if len(A["x"]) else np.array([])
    m = d <= BUF
    A = {k: v[m] for k, v in A.items()}
    np.savez_compressed(f"{out_dir}/pts_{name}.npz", **A)
    cl, cnt = np.unique(A["c"], return_counts=True)
    meta[name] = {"line": list(line.coords), "s_junction": s_junction, "length": line.length, "n": int(len(A["x"])),
                  "classes": {int(a): int(b) for a, b in zip(cl, cnt)}, "junction": K[name]}
    print(name, "points", len(A["x"]), "classes", meta[name]["classes"], "long.", round(line.length), file=sys.stderr)
json.dump(meta, open(f"{out_dir}/ravins.json", "w"))
