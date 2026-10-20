"""A65 — Vérifications chiffrées de la Piste 2 :
1. Les trois sous-cryptos de l'enluminure 11 (FAQ07-190, FAQ07-035, FAQ 8 l. 186) :
   - Crypto A : pierres chiffrées (3, 5, 1, ?) + « Compte-les » de Machrie Moor (FAQ06-150 : corriger, compléter, agréger ; FAQ07-215 ; FAQ06-100 ; FAQ07-294).
   - Crypto B : pierres aux enseignes (♥D, ♣C, ♦, ♠) + têtes casquées + épée (FAQ05-101, FAQ07-071, FAQ07-086).
   - Crypto C : croix aux 4 R (PATERNOSTER, FAQ07-098) et lien avec E12 (FAQ07-239).
2. Le triangle d'Avalon en E12 (Tour d'Avalon / Rue du Rempart — Château Bayard — Carrefour K1 / Ruisseau de K1) :
   - Distance et azimut Château Bayard -> K1 et ruisseau de K1 (10 stades romains = 1 850 m, plein est 90°).
   - Taux de hasard sur les 598 carrefours de la zone.
3. Génération de la figure A65_enluminure11_et_triangle_avalon.png.
"""
import json
import math
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches

R_SPHERE = 6371000.0  # Sphère MyMaps / Google Maps

def dist_az_sphere(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    d = 2 * R_SPHERE * math.asin(math.sqrt(a))
    y = math.sin(dl) * math.cos(p2)
    x = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    az = (math.degrees(math.atan2(y, x)) + 360) % 360
    return d, az

def dist_az_wgs84(lat1, lon1, lat2, lon2):
    try:
        from pyproj import Geod
        g = Geod(ellps="WGS84")
        az12, _, d = g.inv(lon1, lat1, lon2, lat2)
        return d, (az12 + 360) % 360
    except Exception:
        return dist_az_sphere(lat1, lon1, lat2, lon2)

print("=== 1. CRYPTO A : MACHRIE MOOR & ENLUMINURE 11 (CORRIGER, COMPLÉTER, AGRÉGER) ===")
mm_circles = {
    "MM1":  {"coords": (55.540490, -5.310915), "enl11": "1 (SE)",  "orig": 11, "debout": 7,  "vis": 11, "detail": "6 blocs granit (4 tombés) + 5 dalles grès"},
    "MM2":  {"coords": (55.540650, -5.311975), "enl11": "— (centre-E)", "orig": 8,  "debout": 3,  "vis": 5,  "detail": "7 ou 8 dalles grès d'origine, 3 debout (+ 2 meules au centre)"},
    "MM3":  {"coords": (55.540929, -5.313965), "enl11": "3 (NO)",  "orig": 9,  "debout": 1,  "vis": 4,  "detail": "9 pierres d'origine, 1 debout (+ 3 souches visibles)"},
    "MM4":  {"coords": (55.540012, -5.313967), "enl11": "— (centre-O)", "orig": 4,  "debout": 4,  "vis": 4,  "detail": "4 blocs granit debout"},
    "MM5":  {"coords": (55.539941, -5.315911), "enl11": "5 (SO)",  "orig": 23, "debout": 23, "vis": 23, "detail": "Siège de Fingal : 8 intérieur + 15 extérieur = 23"},
    "MM11": {"coords": (55.540739, -5.310667), "enl11": "?=11 (NE)", "orig": 10, "debout": 10, "vis": 10, "detail": "10 pierres basses dressées"},
}

lat_c = sum(v["coords"][0] for v in mm_circles.values()) / len(mm_circles)
lon_c = sum(v["coords"][1] for v in mm_circles.values()) / len(mm_circles)
kx_mm = 111320 * math.cos(math.radians(lat_c))
ky_mm = 111132

for k, v in mm_circles.items():
    dx = (v["coords"][1] - lon_c) * kx_mm
    dy = (v["coords"][0] - lat_c) * ky_mm
    print(f"  {k:4s} | Enl.11: {v['enl11']:12s} | dE={dx:+6.1f}m, dN={dy:+5.1f}m | orig={v['orig']:2d}, debout={v['debout']:2d} | {v['detail']}")

s_4_ids = 1 + 3 + 5 + 11
s_6_ids = 1 + 2 + 3 + 4 + 5 + 11
s_4_orig = sum(mm_circles[k]["orig"] for k in ("MM1", "MM3", "MM5", "MM11"))
s_6_orig_8 = sum(v["orig"] for v in mm_circles.values())
s_6_orig_7 = s_6_orig_8 - 1
s_6_debout = sum(v["debout"] for v in mm_circles.values())
s_6_vis = sum(v["vis"] for v in mm_circles.values())

print(f"\n  Somme des 4 numéros sur Enl.11 (1+3+5+11)             = {s_4_ids}")
print(f"  Somme des 6 numéros des cercles (1+2+3+4+5+11)        = {s_6_ids}")
print(f"  Somme des pierres des 4 cercles d'Enl.11 (1,3,5,11)   = {s_4_orig} (11+9+23+10)")
print(f"  Somme des pierres des 2 cercles à compléter (MM2+MM4) = {mm_circles['MM2']['orig'] + mm_circles['MM4']['orig']} (8+4)")
print(f"  Somme totale corrigée + complétée + agrégée (MM2=8)   = {s_6_orig_8}  <--- ANGLE 65°")
print(f"  Somme totale corrigée + complétée + agrégée (MM2=7)   = {s_6_orig_7}")
print(f"  Somme des seules pierres intactes debout              = {s_6_debout}")
print(f"  Somme des pierres visibles (avec souches/tombées)     = {s_6_vis}")

# Évaluation du taux de hasard pour les sommes naturelles de Machrie Moor :
# Combien de sommes naturelles peut-on former avec {4 cercles Enl.11, 6 cercles} x {numéros, debout, visibles, origine (MM2=7 ou 8)} ?
natural_sums = {
    "4 IDs (1+3+5+11)": s_4_ids,
    "6 IDs (1+2+3+4+5+11)": s_6_ids,
    "4 cercles debout (7+1+23+10)": 7 + 1 + 23 + 10,
    "6 cercles debout (7+3+1+4+23+10)": s_6_debout,
    "4 cercles visibles (11+4+23+10)": 11 + 4 + 23 + 10,
    "6 cercles visibles (11+5+4+4+23+10)": s_6_vis,
    "4 cercles origine (11+9+23+10)": s_4_orig,
    "6 cercles origine MM2=7 (11+7+9+4+23+10)": s_6_orig_7,
    "6 cercles origine MM2=8 (11+8+9+4+23+10)": s_6_orig_8,
}
print("\n  Les 9 sommes d'agrégation naturelles des cercles de Machrie Moor :")
for name, val in natural_sums.items():
    print(f"    - {name:42s} : {val}")
print("  -> Sur 9 sommes naturelles possibles (plage 20..65), 1 tombe pile sur 65 (hasard pur dans [15..75] : ~9/60 = 15 %).")

print("\n=== 2. CRYPTO B & ULTIME TRAVERSÉE (E11) ===")
st_palais = (43.32920, -1.03250)
ch_bayard = (45.42341, 6.01857)
tour_avalon = (45.42910, 6.03080)
gde_chartreuse = (45.36330, 5.79360)
eilean_donan = (57.27400, -5.51610)
mm5_coord = mm_circles["MM5"]["coords"]

d_e10_sph, _ = dist_az_sphere(*eilean_donan, *mm5_coord)
d_e10_wgs, _ = dist_az_wgs84(*eilean_donan, *mm5_coord)
print(f"  E10 (Eilean Donan -> MM5) : sphère = {d_e10_sph/1000:.3f} km | WGS84 = {d_e10_wgs/1000:.3f} km")
print(f"  D * pi                    : sphère = {d_e10_sph*math.pi/1000:.3f} km | WGS84 = {d_e10_wgs*math.pi/1000:.3f} km")

for label, pt in [("Château Bayard", ch_bayard), ("Tour d'Avalon", tour_avalon), ("Grande-Chartreuse", gde_chartreuse)]:
    ds, azs = dist_az_sphere(*st_palais, *pt)
    dw, azw = dist_az_wgs84(*st_palais, *pt)
    print(f"  Saint-Palais -> {label:18s}: sphère {ds/1000:6.2f} km (az {azs:6.3f}°) | WGS84 {dw/1000:6.2f} km (az {azw:6.3f}°)")

print("\n=== 3. ÉNIGME 12 : LE TRIANGLE D'AVALON ET LES 10 STADES ROMAINS (1 850 m) ===")
rue_rempart = (45.42977, 6.03118)
bayard_points = {
    "Château Bayard (centre 45.42341, 6.01857)": (45.42341, 6.01857),
    "Château Bayard (terrasse ouest 45.42337, 6.01800)": (45.42337, 6.01800),
    "Château Bayard (entrée/grille est 45.42350, 6.01915)": (45.42350, 6.01915),
}
k1_points = {
    "K1 carrefour (45.42337, 6.04166)": (45.42337, 6.04166),
    "Ruisseau face à K1 (45.42380, 6.04230)": (45.42380, 6.04230),
    "Ressaut face à K1 (45.42397, 6.04181)": (45.42397, 6.04181),
    "K1_M2 roche aval senestre (45.42496, 6.04075)": (45.42496, 6.04075),
    "K1_M3 cascade amont (45.42364, 6.04402)": (45.42364, 6.04402),
    "K1_M4 ressaut amont (45.42288, 6.04469)": (45.42288, 6.04469),
}

for bname, bpt in bayard_points.items():
    print(f"\n  Depuis {bname} :")
    for kname, kpt in k1_points.items():
        d, az = dist_az_sphere(*bpt, *kpt)
        ecart = (d - 1850.0) / 18.50
        print(f"    -> {kname:46s}: d = {d:7.1f} m ({ecart:+5.2f} % vs 1850 m), az = {az:6.2f}°")

# Test sur tous les carrefours de a64_jonctions.json
j_path = Path(__file__).parent / "a64_jonctions.json"
if j_path.exists():
    juncs = json.load(open(j_path))
    hits_bayard_east = []
    hits_combined = []
    for j in juncs:
        la, lo = j["lat"], j["lon"]
        db, azb = dist_az_sphere(*ch_bayard, la, lo)
        dt, azt = dist_az_sphere(*tour_avalon, la, lo)
        # Condition 1: à 1850m ± 3% de Château Bayard et plein est (90° ± 3°)
        if abs(db - 1850) <= 55 and abs(azb - 90) <= 3.0:
            vis = (j.get("vis_tour", -99) > 0) or (j.get("vis_rue", -99) > 0)
            hits_bayard_east.append((la, lo, db, azb, dt, azt, j.get("d_hydro"), j.get("d_bat"), vis))
            if j.get("d_hydro", 999) <= 80 and j.get("d_bat", 0) >= 150 and vis:
                hits_combined.append((la, lo, db, azb, dt, azt, j.get("d_hydro"), j.get("d_bat")))
    print(f"\n  Test sur les {len(juncs)} jonctions BD TOPO (rayon 3,4 km) :")
    print(f"    - Jonctions à 1850 m ± 3% et cap 90° ± 3° de Château Bayard : {len(hits_bayard_east)}")
    for h in hits_bayard_east:
        print(f"      ({h[0]:.5f}, {h[1]:.5f}) : d_Bayard={h[2]:.1f}m (az {h[3]:.2f}°), d_Tour={h[4]:.1f}m (az {h[5]:.2f}°), eau={h[6]}m, bat={h[7]}m, vis={h[8]}")
    print(f"    - Dont éligibles (ruisseau <= 80 m, bâtiment >= 150 m, visible du rempart) : {len(hits_combined)}")

# === 4. FIGURE A65 ===
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.5, 7.2), dpi=160)

# Panel 1: Enluminure 11 - les 4 quadrants et les 2 cryptos (Cartes + Machrie Moor)
ax1.set_xlim(-1.35, 1.38)
ax1.set_ylim(-1.35, 1.35)
ax1.set_aspect("equal")
ax1.axis("off")
ax1.set_title("A. Enluminure 11 : les 4 quadrants et l'emboîtement des 2 cryptos\n(FAQ07-086 : « confirmer la zone, puis repréciser le bon rayon »)", fontsize=11, fontweight="bold", pad=12)

# Highlight NE quadrant (0° to 90°)
wedge_ne = patches.Wedge((0, 0), 1.15, 0, 90, facecolor="#fff3cd", edgecolor="#d39e00", linewidth=2, alpha=0.7, zorder=1)
ax1.add_patch(wedge_ne)
ax1.text(0.55, 0.94, "ZONE DE L'ANGLE (0°–90° NE)\nConfirmée par ♣ C\nRayon reprécisé par ? → 65°", fontsize=8.8, fontweight="bold", color="#856404", ha="center", bbox=dict(boxstyle="round,pad=0.3", fc="#fff8e1", ec="#d39e00"))

# Circle & Cross arms (4 R)
circle = patches.Circle((0, 0), 1.15, fill=False, edgecolor="#444444", linestyle="--", linewidth=1.5)
ax1.add_patch(circle)
ax1.plot([0, 0], [-1.15, 1.15], color="#5a4632", linewidth=6, alpha=0.35, zorder=2)
ax1.plot([-1.15, 1.15], [0, 0], color="#5a4632", linewidth=6, alpha=0.35, zorder=2)
ax1.text(0, 0, "N\n(croix)", ha="center", va="center", fontsize=8.5, fontweight="bold", bbox=dict(boxstyle="square,pad=0.25", fc="#e9ecef", ec="#495057"))

# 4 R on cross arms
for rx, ry, lbl in [(0, 0.35, "R (1re)"), (-0.35, 0, "R (1re)"), (0.95, 0, "R (5e)"), (0, -0.95, "R (5e)")]:
    ax1.text(rx, ry, lbl, ha="center", va="center", fontsize=8, fontweight="bold", color="#5a2d0c", bbox=dict(boxstyle="round,pad=0.2", fc="#f8d7da", ec="#842029"))

# 4 Quadrants stones
quads = [
    (-0.68, 0.68, "NO (Haut-Gauche)", "Pierre 3\n→ Machrie 3 (9 pierres)", "Pierre ♥ D\n(Dame / Dernier)", "#cfe2ff"),
    (0.58, 0.42, "NE (Haut-Droit)", "Pierre ? = 11\n→ Machrie 11 (10 pierres)\nCorriger+Compléter+Agréger\n11+8+9+4+23+10 = 65°", "Pierre ♣ C\n(Chevalier de Trèfle = 11♣\nLancelot / secteur NE Table)", "#ffe69c"),
    (0.68, -0.68, "SE (Bas-Droit)", "Pierre 1\n→ Machrie 1 (11 pierres)", "Pierre ♦\n(Carreau — 3♦ sur pommeau)", "#e2e3e5"),
    (-0.68, -0.68, "SO (Bas-Gauche)", "Pierre 5\n→ Machrie 5 (23 pierres)\n(Siège de Fingal = le Roi)", "Pierre ♠\n(Pique = Épée / Ogier)", "#e2e3e5"),
]
for qx, qy, qtitle, qnum, qcard, col in quads:
    ax1.text(qx, qy, f"{qtitle}\n• {qnum}\n• {qcard}", ha="center", va="center", fontsize=7.6,
             bbox=dict(boxstyle="round,pad=0.32", fc=col, ec="#495057", lw=1.2), zorder=4)

# Ray 65° (from North = +Y clockwise: angle in math = 90 - 65 = 25°)
ang_math = math.radians(90 - 65)
ax1.annotate("", xy=(1.15 * math.cos(ang_math), 1.15 * math.sin(ang_math)), xytext=(0, 0),
             arrowprops=dict(arrowstyle="->", color="#d90429", lw=2.8), zorder=5)
ax1.text(1.19 * math.cos(ang_math), 1.19 * math.sin(ang_math), "Rayon 65°\n(cap E11)", color="#d90429", fontweight="bold", fontsize=9, ha="left", va="center")

# Panel 2: Triangle of Avalon (Tour d'Avalon - Château Bayard - K1 / Ruisseau)
lat0, lon0 = tour_avalon
kx = 111320 * math.cos(math.radians(lat0))
ky = 111132
def to_xy(pt):
    return ((pt[1] - lon0) * kx, (pt[0] - lat0) * ky)

pts_map = [
    ("Tour d'Avalon\n(chemin de rempart)", (0, 0), "#1d3557", "^", 120, (-20, -110), "right"),
    ("Rue du Rempart", to_xy(rue_rempart), "#457b9d", "s", 60, (35, 35), "left"),
    ("Château Bayard\n(narrateur / 11e h)", to_xy(ch_bayard), "#6a040f", "D", 100, (0, 55), "center"),
    ("Carrefour K1\n(clairière n°1)", to_xy((45.42337, 6.04166)), "#d90429", "o", 100, (-35, -125), "right"),
    ("Ruisseau face à K1\n(1 852,5 m = 10 stades)", to_xy((45.42380, 6.04230)), "#0077b6", "o", 80, (40, 45), "left"),
    ("M2 (aval senestre)", to_xy((45.42496, 6.04075)), "#2a9d8f", "v", 70, (0, 50), "center"),
    ("M3 (cascade amont)", to_xy((45.42364, 6.04402)), "#e76f51", "v", 70, (45, -25), "left"),
    ("K2", to_xy((45.42204, 6.04783)), "#8d99ae", "o", 50, (35, -15), "left"),
    ("K7 (caché LiDAR)", to_xy((45.41856, 6.04873)), "#adb5bd", "x", 50, (35, -15), "left"),
    ("K4 (forêt communale)", to_xy((45.41707, 6.05150)), "#2b9348", "o", 70, (-35, -55), "right"),
]

ax2.set_title("B. Le triangle d'Avalon (Énigme 12) : 10 stades romains (1 850 m)\nplein est (90°) entre Château Bayard et K1 / son ruisseau", fontsize=11, fontweight="bold", pad=12)

bx, by = to_xy(ch_bayard)
kx1, ky1 = to_xy((45.42337, 6.04166))
rx1, ry1 = to_xy((45.42380, 6.04230))

# Draw triangle sides
ax2.plot([0, bx], [0, by], color="#6a040f", linestyle="--", lw=1.8, label="Tour → Château Bayard : 1 145 m (az 236,5°)")
ax2.plot([0, kx1], [0, ky1], color="#f77f00", linestyle="-", lw=2.2, label="Tour → K1 : 1 060 m (az 126,9°, aube / tierce)")
ax2.plot([bx, rx1], [by, ry1], color="#d90429", linestyle="-", lw=2.8, label="Château Bayard → Ruisseau K1 : 1 852,5 m = 10 stades (az 88,7°–90,1° plein est)")

# Draw circle of 1068 m around Tour
circ_1068 = patches.Circle((0, 0), 1068, fill=False, edgecolor="#f77f00", linestyle=":", lw=1.5, label="Anneau 1 068 m (corde 1 850 m sous 120°)")
ax2.add_patch(circ_1068)

for lbl, (px, py), col, mk, sz, (ox, oy), ha in pts_map:
    ax2.scatter([px], [py], c=col, marker=mk, s=sz, zorder=5)
    ax2.text(px + ox, py + oy, lbl, fontsize=7.8, color=col, ha=ha,
             fontweight="bold" if ("K1" in lbl or "Bayard" in lbl or "Tour" in lbl) else "normal")

ax2.set_xlim(-1300, 2000)
ax2.set_ylim(-1680, 450)
ax2.set_aspect("equal")
ax2.grid(True, linestyle=":", alpha=0.5)
ax2.set_xlabel("Mètres à l'est de la Tour d'Avalon")
ax2.set_ylabel("Mètres au nord de la Tour d'Avalon")
ax2.legend(loc="lower left", fontsize=7.8, framealpha=0.92)

plt.tight_layout()
out_fig = Path(__file__).parent.parent / "A65_enluminure11_et_triangle_avalon.png"
plt.savefig(out_fig, dpi=160)
print(f"\nFigure enregistrée : {out_fig}")
