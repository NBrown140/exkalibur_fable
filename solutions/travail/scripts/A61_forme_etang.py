"""A61 — Le contour de l'étang de l'enluminure 9 ressemble-t-il à l'étang d'Avalon ?

FAQ07-052 : « vous avez raison de vous intéresser au contour de ces eaux » ; FAQ03-308 : le bassin
de l'illustration 9 s'identifie « sur une carte ». On compare le contour peint (masque segmenté) aux
plans d'eau de la BD TOPO (IGN) dans un rectangle de 0,9° x 0,7° autour de la tour d'Avalon.

Mesure : IoU (intersection / union) des deux formes ramenées à la même aire et au même centroïde,
maximisée sur la rotation (pas de 3°), sur un étirement vertical du contour peint (k = 1 à 3,
pour « déplier » la vue en perspective) et sur la symétrie miroir. Le rang de l'étang d'Avalon
parmi tous les plans d'eau donne le témoin : un rang quelconque = aucune ressemblance particulière.

Usage : python -I A61_forme_etang.py <dossier_donnees> <image_enluminure_9> <png_sortie>
  <dossier_donnees> contient pond_mask2.npy (masque peint), surf_big_0.json (surfaces BD TOPO).
"""
import sys, json, math
import numpy as np
import shapely
from shapely.geometry import shape, Polygon, MultiPolygon
from shapely import affinity
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

dd, img_path, out_png = sys.argv[1], sys.argv[2], sys.argv[3]

# --- 1. contour peint (masque binaire, image y vers le bas)
m = np.load(f"{dd}/pond_mask2.npy")
fig0 = plt.figure(); cs = plt.contour(m.astype(float), levels=[0.5]); plt.close(fig0)
segs = cs.allsegs[0]; seg = max(segs, key=len)
P = Polygon([(x, -y) for x, y in seg]).buffer(0)
if P.geom_type == "MultiPolygon": P = max(P.geoms, key=lambda g: g.area)
P = Polygon(P.exterior)

def norm(g):
    """centroïde à l'origine, aire 1"""
    c = g.centroid; g = affinity.translate(g, -c.x, -c.y)
    return affinity.scale(g, 1 / math.sqrt(g.area), 1 / math.sqrt(g.area), origin=(0, 0))

P0 = norm(P).simplify(0.01)
variants, params = [], []
for mir in (False, True):
    for k in (1.0, 1.4, 2.0, 2.8):
        g = affinity.scale(P0, -1 if mir else 1, k, origin=(0, 0)); g = norm(g)
        for th in range(0, 360, 3):
            variants.append(affinity.rotate(g, th, origin=(0, 0))); params.append((mir, k, th))
V = np.array(variants, dtype=object)
print("variantes du contour peint :", len(V), file=sys.stderr)

# --- 2. plans d'eau BD TOPO
STILL = {"Retenue", "Lac", "Mare", "Réservoir-bassin", "Réservoir-bassin d'orage", "Plan d'eau de gravière",
         "Marais", "Retenue-barrage", "Réservoir-bassin piscicole", "Plan d'eau de mine", "Retenue-bassin portuaire"}
F = json.load(open(f"{dd}/surf_big_0.json"))["features"]
lat0 = 45.43; KX, KY = 111320 * math.cos(math.radians(lat0)), 110540
def to_m(g):
    return shapely.transform(g, lambda a: np.c_[a[:, 0] * KX, a[:, 1] * KY])
rows = []
for f in F:
    p = f["properties"]
    if p.get("nature") not in STILL: continue
    g = shape(f["geometry"]); g = to_m(shapely.force_2d(g))
    if g.geom_type == "MultiPolygon": g = max(g.geoms, key=lambda q: q.area)
    g = Polygon(g.exterior)
    if g.area < 300: continue
    c = shape(f["geometry"]).centroid
    rows.append(dict(nature=p["nature"], nom=p.get("cpx_toponyme_de_plan_d_eau"), aire=g.area, lat=c.y, lon=c.x, g=g))
print("plans d'eau d'au moins 300 m2 :", len(rows), file=sys.stderr)

for r in rows:
    T = norm(r["g"]).simplify(0.01)
    inter = shapely.area(shapely.intersection(T, V))
    iou = inter / (2 - inter); j = int(np.argmax(iou))
    r["iou"] = float(iou[j]); r["par"] = params[j]; r["Tn"] = T; r["Vn"] = V[j]
    # sans miroir
    nm = [i for i, q in enumerate(params) if not q[0]]
    r["iou_sans_miroir"] = float(iou[nm].max())

def is_avalon(r): return abs(r["lat"] - 45.4284) < 0.0005 and abs(r["lon"] - 6.03275) < 0.0006
rows.sort(key=lambda r: -r["iou"])
ia = [i for i, r in enumerate(rows) if is_avalon(r)][0]
A = rows[ia]
n = len(rows)
print(f"étang d'Avalon : IoU {A['iou']:.3f} (sans miroir {A['iou_sans_miroir']:.3f}), rang {ia + 1}/{n}"
      f" (percentile {100 * (1 - ia / n):.1f}), paramètres {A['par']}")
ious = np.array([r["iou"] for r in rows])
print(f"IoU des plans d'eau : médiane {np.median(ious):.3f}, 90e centile {np.percentile(ious, 90):.3f}, max {ious.max():.3f}")
# allongement (rapport des axes) : peint contre réel
def elong(g):
    xy = np.asarray(g.exterior.coords)[:-1]; xy = xy - xy.mean(0); ev = np.linalg.eigvalsh(np.cov(xy.T))
    return math.sqrt(ev[1] / ev[0])
print(f"allongement : contour peint {elong(P):.2f} ; étang d'Avalon {elong(A['g']):.2f}")
print("dix meilleures ressemblances :")
for r in rows[:10]:
    print(f"  IoU {r['iou']:.3f}  {r['nature']:<22} {r['nom'] or '-':<28} {r['aire']:9.0f} m2  ({r['lat']:.5f}, {r['lon']:.5f})  {r['par']}")
print("plans d'eau à moins de 3 km de la tour :")
for r in rows:
    dkm = math.hypot((r["lon"] - 6.0308) * KX, (r["lat"] - 45.4291) * KY) / 1000
    if dkm < 3: print(f"  IoU {r['iou']:.3f}  rang {rows.index(r) + 1:4d}/{n}  {r['nature']:<24} {r['aire']:8.0f} m2  {dkm:.2f} km  allongement {elong(r['g']):.2f}")
el = np.array([elong(r["g"]) for r in rows])
print(f"part des plans d'eau au moins aussi allongés que l'étang d'Avalon : {np.mean(el >= elong(A['g'])) * 100:.1f} %")
named = [r for r in rows if r["nom"]]
print("plans d'eau nommés (lacs du Grésivaudan, de Savoie...) :")
for r in sorted(named, key=lambda r: -r["iou"])[:15]:
    print(f"  IoU {r['iou']:.3f}  rang {rows.index(r) + 1:4d}  {r['nom']:<30} {r['aire']:10.0f} m2")
for nm_ in ("Lac du Bourget", "Lac de Sainte-Hélène", "Lac de Saint-Clair", "Lac de la Thuile", "Lacs de Francin"):
    rr = [r for r in rows if r["nom"] == nm_]
    if rr: print(f"  {nm_}: IoU {rr[0]['iou']:.3f}, rang {rows.index(rr[0]) + 1}")

# --- 3. figure
im = plt.imread(img_path)
fig, ax = plt.subplots(1, 3, figsize=(15, 5.2))
s = 1.28; x0, y0, x1, y1 = int(900 * s), int(640 * s), int(1450 * s), int(1150 * s)
ax[0].imshow(im[y0:y1, x0:x1]); xs, ys = np.asarray(P.exterior.coords).T
ax[0].plot(xs, -ys, color="#d62728", lw=2); ax[0].set_title("Contour peint (enluminure 9)", fontsize=11); ax[0].axis("off")
def draw(a, r, title):
    t = np.asarray(r["Tn"].exterior.coords); v = np.asarray(r["Vn"].exterior.coords)
    a.fill(t[:, 0], t[:, 1], color="#1f77b4", alpha=0.35, label="plan d'eau réel (nord en haut)")
    a.plot(v[:, 0], v[:, 1], color="#d62728", lw=2, label="contour peint, meilleur calage")
    a.set_aspect("equal"); a.set_xticks([]); a.set_yticks([]); a.set_title(title, fontsize=11)
draw(ax[1], A, f"Étang d'Avalon : IoU {A['iou']:.2f}, rang {ia + 1}/{n}")
ax[1].legend(loc="lower left", fontsize=8)
draw(ax[2], rows[0], f"Meilleur plan d'eau de la région : IoU {rows[0]['iou']:.2f}\n{rows[0]['nature']} ({rows[0]['lat']:.4f} N, {rows[0]['lon']:.4f} E)")
fig.suptitle(f"A61 — Contour de l'étang peint contre plans d'eau réels (BD TOPO, {n} plans d'eau autour de la tour)", fontsize=12)
fig.tight_layout(rect=(0, 0, 1, 0.92)); fig.savefig(out_png, dpi=110)
print("figure :", out_png, file=sys.stderr)
