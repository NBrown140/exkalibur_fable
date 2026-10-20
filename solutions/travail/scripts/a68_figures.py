"""A68 - Figures : (1) horizon LiDAR vu de la tour et trajectoires du soleil levant aux dates candidates ;
(2) carte du secteur est (SCAN 25) avec rayons du premier rayon, jonctions, visibilité, ruisseaux, forêt communale.
Usage : python3 -I a68_figures.py <dossier_a68> <topo_cours_d_eau.json> <onf.geojson> <a64_jonctions.json> <dossier_figures>
"""
import json, math, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a68_soleil as S

D, HYD, ONF, JJ, OUT = sys.argv[1:6]
R = json.load(open(os.path.join(D, "lever_2026.json")))
TOUR = (45.42892, 6.03100)

# ---------- figure 1 : horizon ----------
fig, ax = plt.subplots(figsize=(14, 6.5))
for key, col, lab in (("tour+10/MNT", "#555", "horizon sol nu (LiDAR MNT), oeil à 418 m"),
                      ("tour+10/MNS", "#2a7a2a", "horizon avec arbres (LiDAR MNS)")):
    hz = np.array([h[:2] for h in R[key]["horizon"]])
    ax.plot(hz[:, 0], hz[:, 1], color=col, lw=2 if "MNS" in key else 1.3, label=lab)
hz = np.array([h[:2] for h in R["tour+10/MNS"]["horizon"]])
ax.fill_between(hz[:, 0], 0, hz[:, 1], color="#cfe3cf", alpha=.5)
dates = [("21 juin", 2026, 6, 21, False, "#d4a000"), ("30 avr. 1524 (jul.)", 1524, 4, 30, True, "#a05000"),
         ("Pâques 2025", 2025, 4, 20, False, "#c06"), ("Pâques 2026", 2026, 4, 5, False, "#e3a"),
         ("Annonciation 25 mars", 2026, 3, 25, False, "#06c"), ("21 mars", 2026, 3, 21, False, "#00a"),
         ("Chandeleur 2 févr.", 2026, 2, 2, False, "#709"), ("Toussaint", 2026, 11, 1, False, "#960"),
         ("21 déc. / Noël", 2026, 12, 21, False, "#000")]
for lab, y, m, d, jul, col in dates:
    jd0 = S.jd_from_date(y, m, d, 3.0, jul); az_l, h_l = [], []
    for k in range(0, 8 * 3600, 60):
        az, alt, sd = S.sun_azalt(jd0 + k / 86400, *TOUR)
        if alt > -2:
            az_l.append(az); h_l.append(S.apparent_alt(alt) + sd)
        if alt > 22:
            break
    ax.plot(az_l, h_l, "--", color=col, lw=1, label=f"bord sup. du soleil, {lab}")
TG = {"Tire-Loup": 98.6, "lieu-dit Tire-Loup": 100.8, "Grande Côte": 109.2, "K2": 120.2, "K1": 126.5, "N1": 125.9,
      "K4": 129.4, "Crêt Brûlé": 130.9, "Tapon": 87.4}
for i, (nm, a) in enumerate(TG.items()):
    ax.axvline(a, color="r", lw=.6, alpha=.6); ax.text(a + .2, 1 + (i % 3) * 1.1, nm, color="r", fontsize=8, rotation=90)
ax.set_xlim(55, 160); ax.set_ylim(0, 20); ax.set_xlabel("azimut depuis le sommet de la motte (°)"); ax.set_ylabel("hauteur apparente (°)")
ax.set_title("Tour d'Avalon : horizon réel (LiDAR HD) et premier rayon du soleil aux dates candidates")
ax.legend(fontsize=7.5, ncol=2, loc="upper left"); ax.grid(alpha=.3)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "A68_horizon_lever.png"), dpi=130); plt.close(fig)

# ---------- figure 2 : carte ----------
fn = [f for f in os.listdir(os.path.join(D, "cartes")) if f.startswith("scan25_z16")][0]
img = Image.open(os.path.join(D, "cartes", fn))
LA0, LA1, LO0, LO1 = 45.411, 45.436, 6.026, 6.070
def merc(la): return math.log(math.tan(math.pi / 4 + math.radians(la) / 2))
def px(la, lo):
    return ((lo - LO0) / (LO1 - LO0) * img.size[0], (merc(LA1) - merc(la)) / (merc(LA1) - merc(LA0)) * img.size[1])
fig, ax = plt.subplots(figsize=(15, 12.6)); ax.imshow(img, alpha=.75)
for f in json.load(open(ONF))["features"]:
    if "Saint-Maximin" not in f["properties"]["llib_frt"]:
        continue
    g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    for p in polys:
        xy = np.array([px(la, lo) for lo, la in p[0]]); ax.plot(xy[:, 0], xy[:, 1], color="#0a0", lw=1.2)
for f in json.load(open(HYD))["features"]:
    nm = f["properties"].get("toponyme") or ""
    if nm not in ("Ruisseau de Tapon", "Ruisseau de Rebouchet", "Ruisseau de la Burge"):
        continue
    g = f["geometry"]; ls = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
    for l in ls:
        xy = np.array([px(c[1], c[0]) for c in l]); ax.plot(xy[:, 0], xy[:, 1], color="#06f", lw=2.2, alpha=.8)
ox, oy = px(*TOUR)
rays = [("21 juin 59°", 59.3, "#d4a000"), ("Pâques 2026 91°", 91.3, "#e3a"), ("25 mars 99,4°", 99.4, "#06c"),
        ("21 mars 102,7°", 102.7, "#00a"), ("équinoxe 20 mars 103,4°", 103.4, "#00a"),
        ("Toussaint 128,5°", 128.5, "#960"), ("Chandeleur 132,5°", 132.5, "#709"), ("21 déc. 148,7°", 148.7, "#000")]
for lab, a, col in rays:
    la2 = TOUR[0] + 3000 * math.cos(math.radians(a)) / 111132; lo2 = TOUR[1] + 3000 * math.sin(math.radians(a)) / (111320 * math.cos(math.radians(TOUR[0])))
    x2, y2 = px(la2, lo2); ax.plot([ox, x2], [oy, y2], color=col, lw=1.4); ax.text(min(x2, img.size[0] - 160), min(max(y2, 15), img.size[1] - 10), lab, color=col, fontsize=8, clip_on=True)
V = json.load(open(os.path.join(D, "visibilite.json")))
J = json.load(open(JJ))
sel = sorted([j for j in J if 85 <= j["az_tour"] <= 112 and j["d_tour"] <= 2600], key=lambda j: j["d_tour"])
for k, j in enumerate(sel):
    v = V.get(f"J{k:02d}", {}).get("tour+10/MNT", 0)
    x, y = px(j["lat"], j["lon"]); ax.plot(x, y, "o", ms=7, mfc="lime" if v > 0 else "red", mec="k")
    ax.text(x + 6, y - 6, f"J{k:02d}", fontsize=7)
for nm, (la, lo) in {"K1": (45.42337, 6.04166), "K2": (45.42204, 6.04783), "K4": (45.41707, 6.05150), "N1": (45.41630, 6.05584),
                     "Tire-Loup": (45.42679, 6.05105), "TL cad.": (45.42589, 6.05370), "Grande Côte": (45.42374, 6.05219)}.items():
    x, y = px(la, lo); ax.plot(x, y, "*", ms=13, color="m", mec="k"); ax.text(x + 8, y + 12, nm, color="m", fontsize=9, weight="bold")
ax.plot(ox, oy, "s", ms=10, color="orange", mec="k")
ax.set_xlim(0, img.size[0]); ax.set_ylim(img.size[1], 0)
ax.set_axis_off(); ax.set_title("Secteur est : premier rayon du soleil vu de la tour (+10 m), jonctions 85-112° (vert : visibles au LiDAR MNT, rouge : cachées), "
                                 "ruisseaux de Tapon / Burge / Rebouchet (bleu), forêt communale de Saint-Maximin (vert)", fontsize=9)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "A68_carte_secteur_est.png"), dpi=110); plt.close(fig)
print("ok")
