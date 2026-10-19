"""A60 — base commune : carrefours éligibles autour du chemin de rempart (BD TOPO + LiDAR HD).
Données lues (déjà sur disque) : roads/hydro/batiments/junctions.json (session e4-impasse, BD TOPO WFS du 19/10/2026)
et grids_filled.npz (MNT LiDAR HD 0,5 m, session brave-cori, campagne A51)."""
import json, math, os, numpy as np
from pyproj import Transformer
BD = "/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable--claude-worktrees-e4-impasse-investigation-3890d1/5fa94a94-6024-4643-8c97-81af82d6098a/scratchpad"
LI = "/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable--claude-worktrees-brave-cori-fd1e90/070b3905-d941-4bf8-a72a-73d2793e99cc/scratchpad/work"
RUE = (45.42977, 6.03118); TOUR = (45.4291, 6.0308)
R_E = 6371008.8
T = Transformer.from_crs("EPSG:4326", "EPSG:2154", always_xy=True)
def l93(lat, lon): return T.transform(lon, lat)
X0r, Y0r = l93(*RUE)
def polar(lat, lon, o=RUE):
    x0, y0 = l93(*o); x, y = l93(lat, lon)
    # convergence des méridiens en Lambert 93 : gamma = (lon-3°)*sin(lat0 L93 ~ 46.5°)
    g = (o[1] - 3.0) * math.sin(math.radians(46.519943))
    az = (math.degrees(math.atan2(x - x0, y - y0)) + g) % 360
    return math.hypot(x - x0, y - y0), az
def dest(d, az, o=RUE):
    g = (o[1] - 3.0) * math.sin(math.radians(46.519943)); a = math.radians(az - g)
    x0, y0 = l93(*o); return x0 + d * math.sin(a), y0 + d * math.cos(a)
def coords(g):
    if g["type"] == "LineString": return [g["coordinates"]]
    if g["type"] == "MultiLineString": return g["coordinates"]
    return []
CAND = {"K1": (45.42337, 6.04166), "K2": (45.42204, 6.04783), "K4": (45.41707, 6.05150), "N1": (45.41630, 6.05584),
        "K3": (45.43359, 6.04490), "K5": (45.42898, 6.03404), "K6": (45.41428, 6.03015), "K7": (45.41856, 6.04873)}

def charge():
    roads = json.load(open(f"{BD}/roads.json"))["features"]
    hydro = json.load(open(f"{BD}/hydro.json"))["features"]
    bat = json.load(open(f"{BD}/batiments.json"))["features"]
    # carrefours : extrémités communes à >= 3 tronçons, avec cap de chaque branche
    from collections import defaultdict
    ends = defaultdict(list)
    for f in roads:
        for line in coords(f["geometry"]):
            for p, q in ((line[0], line[min(3, len(line) - 1)]), (line[-1], line[max(-4, -len(line))])):
                k = (round(p[0], 6), round(p[1], 6)); ends[k].append((q, f["properties"]["nature"]))
    J = []
    for k, br in ends.items():
        if len(br) < 3: continue
        x, y = l93(k[1], k[0]); caps = []
        for q, nat in br:
            qx, qy = l93(q[1], q[0]); caps.append(round((math.degrees(math.atan2(qx - x, qy - y))) % 360, 1))
        d, az = polar(k[1], k[0])
        J.append(dict(lat=k[1], lon=k[0], x=x, y=y, deg=len(br), caps=caps, nat=[n for _, n in br], d=d, az=az))
    H = []
    for f in hydro:
        for line in coords(f["geometry"]):
            P = [l93(p[1], p[0]) for p in line]
            for (ax, ay), (bx, by) in zip(P[:-1], P[1:]):
                n = max(1, int(math.hypot(bx - ax, by - ay) / 5))
                for t in range(n): H.append((ax + (bx - ax) * t / n, ay + (by - ay) * t / n))
    H = np.array(H)
    B = []
    for f in bat:
        g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            for p in poly[0]: B.append(l93(p[1], p[0]))
    B = np.array(B)
    from scipy.spatial import cKDTree
    th, tb = cKDTree(H), cKDTree(B)
    for j in J:
        j["ruisseau"] = float(th.query((j["x"], j["y"]))[0]); j["bati"] = float(tb.query((j["x"], j["y"]))[0])
    return J, H, B, th, tb

# visibilité au MNT LiDAR (sol nu), ramené à 2 m
_G = None
def mnt():
    global _G
    if _G is None:
        g = np.load(f"{LI}/grids_filled.npz"); Z = g["dtm"].astype(float)
        Z2 = Z[: Z.shape[0] // 4 * 4, : Z.shape[1] // 4 * 4].reshape(Z.shape[0] // 4, 4, Z.shape[1] // 4, 4).mean(axis=(1, 3))
        _G = (Z2, float(g["x0"]), float(g["y0"]), 2.0)
    return _G
def zat(x, y):
    Z, x0, y0, r = mnt(); i = (y - y0) / r - 0.5; j = (x - x0) / r - 0.5
    if i < 0 or j < 0 or i >= Z.shape[0] - 1 or j >= Z.shape[1] - 1: return float("nan")
    i0, j0 = int(i), int(j); fi, fj = i - i0, j - j0
    return Z[i0, j0] * (1 - fi) * (1 - fj) + Z[i0 + 1, j0] * fi * (1 - fj) + Z[i0, j0 + 1] * (1 - fi) * fj + Z[i0 + 1, j0 + 1] * fi * fj
def marge(x, y, obs=RUE, hobs=2.0, ht=1.5):
    """> 0 : la ligne de visée passe au-dessus du sol (visible) ; nan : hors emprise LiDAR"""
    xo, yo = l93(*obs); zo = zat(xo, yo) + hobs; zt = zat(x, y) + ht
    if math.isnan(zt) or math.isnan(zo): return float("nan")
    D = math.hypot(x - xo, y - yo); n = max(2, int(D / 2)); worst = 1e9
    for k in range(3, n - 2):
        t = k / n; dd = D * t; zl = zo + (zt - zo) * t - dd * (D - dd) * 0.87 / (2 * R_E)
        zz = zat(xo + (x - xo) * t, yo + (y - yo) * t)
        if not math.isnan(zz): worst = min(worst, zl - zz)
    return worst
def visible(x, y):
    m1 = marge(x, y, RUE, 2.0); m2 = marge(x, y, TOUR, 10.0)
    if math.isnan(m1) and math.isnan(m2): return None, float("nan")
    m = np.nanmax([m1, m2]); return bool(m > 0), float(m)

def eligibles(J, dmin=300, dmax=2600, ruis=80, bati=150, vis=True):
    out = []
    for j in J:
        if not (dmin <= j["d"] <= dmax and j["ruisseau"] <= ruis and j["bati"] >= bati): continue
        if vis:
            if "vis" not in j: j["vis"], j["marge"] = visible(j["x"], j["y"])
            if j["vis"] is False: continue
        out.append(j)
    return out
