"""A61 — L'étang d'Avalon comme repère : direction, distance, visibilité, ruisseau.

Données : BD TOPO (IGN, WFS) surface_hydrographique et troncon_hydrographique ; MNT et MNS LiDAR HD 50 cm
(grilles comblées du rapport A51, grids_filled.npz).
Usage : python -I A61_etang_reperes.py <dossier_donnees_A61> <grids_filled.npz> <png_sortie>
"""
import sys, json, math
import numpy as np
from scipy import ndimage
from shapely.geometry import shape, Point, LineString
from pyproj import Transformer, Geod
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

dd, grids, out_png = sys.argv[1:4]
G = Geod(ellps="WGS84")
T = Transformer.from_crs("EPSG:4326", "EPSG:2154", always_xy=True)
Gd = np.load(grids); dtm, dsm = Gd["dtm"].astype(float), Gd["dsm"].astype(float)
X0, Y0, RES = float(Gd["x0"]), float(Gd["y0"]), float(Gd["res"])
def zat(Z, x, y):
    x, y = np.atleast_1d(np.asarray(x, float)), np.atleast_1d(np.asarray(y, float))
    return ndimage.map_coordinates(Z, [(y - Y0) / RES - 0.5, (x - X0) / RES - 0.5], order=1, mode="nearest")
R_E, K_REF = 6371000.0, 0.13
def curv(d): return d * d * (1 - K_REF) / (2 * R_E)
def los(o, zo, t, zt, Z, skip=3.0):
    (xo, yo), (xt, yt) = o, t
    D = math.hypot(xt - xo, yt - yo); s = np.arange(skip, max(D - skip, skip + 0.5), 0.5)
    xs, ys = xo + (xt - xo) * s / D, yo + (yt - yo) * s / D; zs = zat(Z, xs, ys) - curv(s)
    ang = np.degrees(np.arctan2(zs - zo, s)); at = math.degrees(math.atan2(zt - curv(D) - zo, D))
    return at - float(ang.max())

P = {  # lat, lon
    "Rue du Rempart": (45.42977, 6.03118), "Tour (motte)": (45.42899, 6.03100), "Tour (point de 00)": (45.4291, 6.0308),
    "K1": (45.42337, 6.04166), "K2": (45.42204, 6.04783), "K4": (45.41707, 6.05150), "N1": (45.41630, 6.05584),
    "K5 Le Vivier": (45.42898, 6.03404), "K7": (45.41856, 6.04873),
    "cascade K1": (45.42364, 6.04402), "cascade K4": (45.41678, 6.05047),
}
xy = {k: T.transform(v[1], v[0]) for k, v in P.items()}
S = json.load(open(f"{dd}/surface_hydrographique.json"))["features"]
E = [shape(f["geometry"]) for f in S if shape(f["geometry"]).distance(Point(6.03275, 45.4284)) < 1e-5][0]
E = max(E.geoms, key=lambda g: g.area) if E.geom_type == "MultiPolygon" else E
Ec = E.centroid; ring = np.asarray(E.exterior.coords)[:, :2]
ring_xy = np.array([T.transform(lo, la) for lo, la in ring])
zE = float(np.median(zat(dtm, ring_xy[:, 0], ring_xy[:, 1])))
print(f"étang d'Avalon : centroïde {Ec.y:.5f} N, {Ec.x:.5f} E ; altitude du bord (médiane MNT) {zE:.1f} m")
# longueur et largeur
from shapely.geometry import Polygon
Exy = Polygon(ring_xy); mrr = Exy.minimum_rotated_rectangle; c = np.asarray(mrr.exterior.coords)
L = sorted([math.hypot(*(c[i + 1] - c[i])) for i in range(2)])
print(f"  aire {Exy.area:.0f} m2, rectangle englobant {L[1]:.0f} x {L[0]:.0f} m")

print("\n1. Depuis le rempart")
for o, h in (("Rue du Rempart", 2.0), ("Tour (motte)", 2.0), ("Tour (motte)", 10.0)):
    zo = float(zat(dtm, *xy[o])[0]) + h
    az = [G.inv(P[o][1], P[o][0], lo, la)[0] % 360 for lo, la in ring]
    d = [G.inv(P[o][1], P[o][0], lo, la)[2] for lo, la in ring]
    vis = [los(xy[o], zo, (x, y), zat(dtm, x, y)[0] + 0.2, dtm) > 0 for x, y in ring_xy]
    vis_s = [los(xy[o], zo, (x, y), zat(dtm, x, y)[0] + 0.2, dsm) > 0 for x, y in ring_xy]
    dep = [math.degrees(math.atan2(zo - zE, di)) for di in d]
    print(f"  {o} (+{h:.0f} m, alt. {zo:.1f}) : azimuts {min(az):.1f}-{max(az):.1f}°, distances {min(d):.0f}-{max(d):.0f} m,"
          f" bord visible {np.mean(vis) * 100:.0f} % (sol nu) / {np.mean(vis_s) * 100:.0f} % (avec arbres et bâtiments) ;"
          f" dépression {min(dep):.1f}-{max(dep):.1f}°")
for k in ("K1", "K4", "K2", "N1", "K5 Le Vivier", "cascade K1"):
    az, _, d = G.inv(P["Tour (point de 00)"][1], P["Tour (point de 00)"][0], P[k][1], P[k][0])
    print(f"  depuis la tour (point de 00) : {k:<13} azimut {az % 360:6.1f}°  distance {d:6.0f} m")
# le rayon de 9 h (équinoxe, 125,5°) et ceux de 127-133° croisent-ils l'étang ?
for a in (101, 116, 125.5, 127, 132.5):
    o_ = P["Tour (point de 00)"]; lo, la, _ = G.fwd(o_[1], o_[0], a, 3000)
    hit = LineString([(o_[1], o_[0]), (lo, la)]).intersects(E)
    print(f"  rayon {a:5.1f}° : traverse l'étang ? {'oui' if hit else 'non'}")

print("\n2. Depuis les carrefours candidats : l'étang et la tour")
for k in ("K1", "K2", "K4", "N1", "cascade K1", "cascade K4"):
    azT, _, dT = G.inv(P[k][1], P[k][0], P["Tour (motte)"][1], P["Tour (motte)"][0])
    azE, _, dE = G.inv(P[k][1], P[k][0], Ec.x, Ec.y)
    zo = float(zat(dtm, *xy[k])[0]) + 1.7
    vT = los(xy[k], zo, xy["Tour (motte)"], zat(dtm, *xy["Tour (motte)"])[0] + 20, dtm)
    vE = np.mean([los(xy[k], zo, (x, y), zat(dtm, x, y)[0] + 0.2, dtm) > 0 for x, y in ring_xy]) * 100
    vEs = np.mean([los(xy[k], zo, (x, y), zat(dtm, x, y)[0] + 0.2, dsm) > 0 for x, y in ring_xy]) * 100
    print(f"  {k:<11} tour à {azT % 360:5.1f}° / {dT:5.0f} m ; étang à {azE % 360:5.1f}° / {dE:5.0f} m ;"
          f" écart {((azE - azT + 180) % 360) - 180:+5.1f}° ; tour (sommet) visible au sol nu : {'oui' if vT > 0 else 'non'} ;"
          f" étang visible {vE:.0f} % (sol nu) / {vEs:.0f} % (avec arbres)")

print("\n3. Le ruisseau de Rebouchet atteint-il l'étang ?")
H = json.load(open(f"{dd}/troncon_hydro.json"))["features"]
reb = [shape(f["geometry"]) for f in H if f["properties"].get("cpx_toponyme_de_cours_d_eau") == "Ruisseau de Rebouchet"]
dmin = min(G.inv(*q[:2], *p)[2] for g in reb for q in g.coords for p in np.asarray(E.exterior.coords)[:, :2][::3])
print(f"  distance minimale Rebouchet - étang : {dmin:.0f} m")
near = [f["properties"]["nature"] for f in H if shape(f["geometry"]).distance(E) < 3e-4]
print(f"  tronçons hydrographiques à moins de ~25 m de l'étang : {near or 'aucun'}")
# exutoire du ravin : altitude comparée à l'étang
xe, ye = T.transform(6.03737, 45.42672)
print(f"  coude du Rebouchet (45.42672, 6.03737) : alt. {zat(dtm, xe, ye)[0]:.1f} m ; étang {zE:.1f} m")

# --- figure
fig, ax = plt.subplots(figsize=(8.5, 8))
for f in H:
    g = shape(f["geometry"]); p = f["properties"]
    if p["nature"] in ("Ecoulement naturel",):
        x, y = np.asarray(g.coords)[:, 0], np.asarray(g.coords)[:, 1]
        reb_ = p.get("cpx_toponyme_de_cours_d_eau") == "Ruisseau de Rebouchet"
        ax.plot(x, y, color="#1f77b4" if reb_ else "#9ecae1", lw=2 if reb_ else 1)
for f in S:
    g = shape(f["geometry"])
    for q in (g.geoms if g.geom_type == "MultiPolygon" else [g]):
        if q.area * 7.8e9 > 150:
            x, y = q.exterior.xy; ax.fill(x, y, color="#6baed6", alpha=0.8)
for oname, a, lab, col in (("Tour (point de 00)", 125.5, "9 h, équinoxe (125,5°), depuis la tour (A35)", "#ff7f0e"),
                           ("Rue du Rempart", 132.5, "apparition du soleil, Chandeleur (132,5°), depuis la rue (A50)", "#d62728"),
                           ("Rue du Rempart", 124.5, "apparition, début des Poissons (124,5°), depuis la rue", "#2ca02c"),
                           ("Rue du Rempart", 101.3, "apparition, équinoxe (101°), depuis la rue", "#bcbd22")):
    o = P[oname]; lo, la, _ = G.fwd(o[1], o[0], a, 2600); ax.plot([o[1], lo], [o[0], la], "--", color=col, lw=1.2, label=lab)
for k, (la, lo) in P.items():
    if k == "Tour (point de 00)": continue
    ax.plot(lo, la, "k^" if k.startswith(("Rue", "Tour")) else ("ko" if not k.startswith("cascade") else "kx"), ms=6)
    ax.annotate(k, (lo, la), xytext=(4, 4), textcoords="offset points", fontsize=8)
ax.annotate("étang d'Avalon\n(Le Vivier)", (Ec.x, Ec.y), xytext=(-70, -35), textcoords="offset points", fontsize=9,
            color="#08519c", arrowprops=dict(arrowstyle="-", color="#08519c"))
ax.set_xlim(6.024, 6.060); ax.set_ylim(45.412, 45.436); ax.set_aspect(1 / math.cos(math.radians(45.43)))
ax.legend(loc="lower left", fontsize=8); ax.set_title("A61 — L'étang d'Avalon, le Rebouchet et les carrefours candidats\n(BD TOPO IGN ; le Rebouchet passe à 250 m de l'étang sans s'y jeter)", fontsize=10)
ax.set_xlabel("longitude"); ax.set_ylabel("latitude")
fig.tight_layout(); fig.savefig(out_png, dpi=110)
