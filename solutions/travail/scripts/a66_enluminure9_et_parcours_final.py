"""A66 — Vérifications et figures pour la révision de l'énigme 12 et de l'enluminure 9 :
1. Figure 1 (A66_enluminure9_ciel_etang_et_cibles_K1.png) :
   - Panneau A : Les 7 éléments du ciel de l'enluminure 9 (sans couvrir le glyphe sous le loup, et en entourant le croissant de lune caché dans l'arbre).
   - Panneau B : Les deux plans d'eau de l'enluminure 9, avec la Tour d'Avalon clairement entourée en arrière-plan.
   - Panneau C : Carte complète de la Tour d'Avalon jusqu'à K1 et aux seules cibles retenues (Fouille M2 en aval et Fouille M4 en amont), sans les anciennes fouilles écartées.
2. Figure 2 (A66_comparaison_symboles_ciel.png) :
   - Zooms haute résolution sur chacun des 7 éléments du ciel de l'enluminure 9 (dont macro-zoom sur le glyphe sous le loup et macro-zoom sur le croissant de lune dans l'arbre) ;
   - Comparaison visuelle directe du glyphe peint sous le loup avec les tracés de référence des symboles astrologiques/planétaires (☿ Mercure, ♀ Vénus, ♏ Scorpion/Mars, ♑ Capricorne) ;
   - Tableau visuel de la correspondance Pierre / Couleur / Planète / Jour et des étapes du parcours final.
"""
import json
import math
import urllib.request
from pathlib import Path
import numpy as np
from PIL import Image
import shapely
from shapely.geometry import shape, Polygon, Point
import matplotlib.pyplot as plt
import matplotlib.patches as patches

R_SPHERE = 6371000.0

def dist_az(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    d = 2 * R_SPHERE * math.asin(math.sqrt(a))
    y = math.sin(dl) * math.cos(p2)
    x = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    az = (math.degrees(math.atan2(y, x)) + 360) % 360
    return d, az

root = Path(__file__).resolve().parent.parent.parent.parent
im9_path = root / "Photos" / "enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg"
im9 = np.asarray(Image.open(im9_path).convert("RGB")).astype(float)

kx = 111320 * math.cos(math.radians(45.426))
ky = 111132
lat0, lon0 = 45.42337, 6.04166  # K1 comme origine (0, 0)

def fetch_wfs(typename, bbox="6.028,45.420,6.048,45.432"):
    url = f"https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&TYPENAMES={typename}&SRSNAME=EPSG:4326&OUTPUTFORMAT=application/json&BBOX={bbox},CRS:84"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))["features"]

bats = fetch_wfs("BDTOPO_V3:batiment")
routes = fetch_wfs("BDTOPO_V3:troncon_de_route")
hydro = fetch_wfs("BDTOPO_V3:troncon_hydrographique")
plans_eau = fetch_wfs("BDTOPO_V3:surface_hydrographique")

def to_xy(geom):
    g = shape(geom)
    return shapely.transform(g, lambda a: a[:, :2] * [kx, ky] - [lon0 * kx, lat0 * ky])

bat_geoms = [to_xy(f["geometry"]) for f in bats]
eau_geoms = [to_xy(f["geometry"]) for f in plans_eau]

# ==============================================================================
# FIGURE 1 : A66_enluminure9_ciel_etang_et_cibles_K1.png
# ==============================================================================
fig = plt.figure(figsize=(16.5, 11.0), dpi=150)
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.3], hspace=0.26, wspace=0.18)

# --- Panneau A : Le ciel de l'enluminure 9 (sans couvrir aucun symbole !)
ax_sky = fig.add_subplot(gs[0, :])
# Crop x: 50..2140, y: 20..650 (offset x0=50, y0=20)
x0_s, y0_s = 50, 20
sky_crop = im9[y0_s:650, x0_s:2140].astype(np.uint8)
ax_sky.imshow(sky_crop)
ax_sky.set_title("A. Le ciel de l'enluminure 9 : les 6 symboles + l'Arbre d'or à traverser (FAQ06-226) = 7 éléments de gauche à droite",
                 fontsize=11.2, fontweight="bold", pad=10)
ax_sky.axis("off")

# Cercles sur les symboles clés (coordonnées dans sky_crop : x - 50, y - 20)
# 1. Loup (230-50=180, 345-20=325) et glyphe sous le loup (230-50=180, 470-20=450)
c_loup = patches.Circle((180, 390), 95, fill=False, edgecolor="#ff4d6d", lw=2.2, ls="--")
ax_sky.add_patch(c_loup)
# 7. Croissant de lune caché dans l'arbre : pixel image (2052, 418) -> crop (2002, 398)
c_lune = patches.Circle((2002, 398), 42, fill=False, edgecolor="#00f5d4", lw=2.8)
ax_sky.add_patch(c_lune)

# Annotations décalées avec flèches pour ne couvrir aucun dessin
sky_labels = [
    # (box_x, box_y, target_x, target_y, text, fc, ec)
    (520, 520, 235, 455, "1. Loup + glyphe blanc\n(voir zoom Figure 2)\n1re étape : veille au rempart", "#f8d7da", "#842029"),
    (540, 340, 535, 225, "2. Étoile blanche\n2e étape : apparition / clairière\n(carrefour en étoile)", "#e2e3e5", "#41464b"),
    (950, 300, 950, 200, "3. Arc-en-ciel\n3e étape : ruisseau magnifié\npar l'astre (eau + lumière)", "#cfe2ff", "#084298"),
    (1225, 470, 1400, 350, "4. Émeraude (verte) + Âne\nÉmeraude = Sinople = Vénus = VENDREDI\n4e étape : la grande roche", "#d1e7dd", "#0f5132"),
    (1655, 365, 1735, 310, "5. Diamant + Ancre noire\nDiamant = Sable (noir) = Saturne = SAMEDI\nAvant-dernière étape (FAQ06-181) : la souche", "#e2d9f3", "#432874"),
    (1780, 560, 1910, 520, "6. [Traverser l'Arbre aux pommes d'or]\nOr = Soleil = DIMANCHE (jour dernier = 1er jour)\nTraverser la souche → viser Plein Est (90°)", "#fff3cd", "#664d03"),
    (1760, 115, 1975, 375, "7. Croissant de lune (entouré en cyan)\nCaché dans les feuilles à droite du tronc !\nArgent = Lune = LUNDI → Point de fouille", "#cff4fc", "#055160"),
]
for bx, by, tx, ty, txt, fc, ec in sky_labels:
    ax_sky.annotate(txt, xy=(tx, ty), xytext=(bx, by), ha="center", va="center",
                    fontsize=7.8, fontweight="bold", color=ec,
                    bbox=dict(boxstyle="round,pad=0.28", fc=fc, ec=ec, lw=1.3, alpha=0.94),
                    arrowprops=dict(arrowstyle="->", color=ec, lw=1.8, connectionstyle="arc3,rad=0.08"))

# --- Panneau B : Les deux plans d'eau de l'enluminure 9 et la Tour d'Avalon entourée
ax_wat = fig.add_subplot(gs[1, 0])
x0_w, y0_w = 580, 480
wat_crop = im9[y0_w:1360, x0_w:1780].astype(np.uint8)
ax_wat.imshow(wat_crop)
ax_wat.set_title("B. Enluminure 9 : la Tour d'Avalon sur sa motte et les deux plans d'eau\n(Second plan : Étang d'Avalon allongé | Premier plan : Vivier aux 2 poissons ♓)",
                 fontsize=10.2, fontweight="bold", pad=8)
ax_wat.axis("off")

# Entourer clairement la Tour d'Avalon sur sa motte : image (1035, 575) -> crop (455, 95)
c_tour = patches.Circle((455, 95), 62, fill=False, edgecolor="#d90429", lw=2.8)
ax_wat.add_patch(c_tour)
ax_wat.annotate("TOUR D'AVALON sur sa motte\n+ mur du chemin de rempart\n(départ d'E12, FAQ03-355)",
                xy=(455, 95), xytext=(210, 95), ha="center", va="center", fontsize=8.0, fontweight="bold", color="#9b2226",
                bbox=dict(boxstyle="round,pad=0.28", fc="#fff8e1", ec="#d90429", lw=1.5, alpha=0.95),
                arrowprops=dict(arrowstyle="->", color="#d90429", lw=2.2))

ax_wat.annotate("Plan d'eau n° 1 (second plan, au pied de la tour) :\nLac allongé aux deux cygnes (allongement 3,05)\n= ÉTANG D'AVALON (allongement 3,73, à 170 m de la tour)\n« Grandement rapproché, mais loin du pile-poil » (FAQ03-308)",
                xy=(360, 290), xytext=(290, 250), ha="center", va="center", fontsize=7.6, fontweight="bold", color="#005f73",
                bbox=dict(boxstyle="round,pad=0.28", fc="#e0fbfc", ec="#005f73", lw=1.3, alpha=0.93))

ax_wat.annotate("Grande roche fendue\n+ eaux enchantées\n+ Coupe du charpentier",
                xy=(755, 455), xytext=(830, 355), ha="center", va="center", fontsize=7.8, fontweight="bold", color="#9b2226",
                bbox=dict(boxstyle="round,pad=0.25", fc="#fff8e1", ec="#9b2226", lw=1.3, alpha=0.93),
                arrowprops=dict(arrowstyle="->", color="#9b2226", lw=1.8))

ax_wat.annotate("Tronc abattu / Souche\ndésigné par le soldat",
                xy=(315, 625), xytext=(155, 485), ha="center", va="center", fontsize=7.8, fontweight="bold", color="#5a2d0c",
                bbox=dict(boxstyle="round,pad=0.25", fc="#f8d7da", ec="#5a2d0c", lw=1.3, alpha=0.93),
                arrowprops=dict(arrowstyle="->", color="#5a2d0c", lw=1.8))

ax_wat.text(750, 725, "Plan d'eau n° 2 (premier plan, au pied de la roche) :\nBassin aux 2 poissons = « Le Vivier » (lieu-dit d'Avalon)\n+ Signe des Poissons (♓, 12e énigme)\n→ Fin des Poissons = Équinoxe = Plein Est (90°)",
            ha="center", va="center", fontsize=7.6, fontweight="bold", color="#023e8a",
            bbox=dict(boxstyle="round,pad=0.28", fc="#caf0f8", ec="#023e8a", lw=1.3, alpha=0.93))

# --- Panneau C : Carte complète depuis la Tour d'Avalon jusqu'à K1 et aux 2 seules fouilles retenues (M2 et M4)
ax_k1 = fig.add_subplot(gs[1, 1])
ax_k1.set_title("C. De la Tour d'Avalon à la clairière K1 et aux deux cibles retenues :\nFouille M2 (aval, « à senestre ») et Fouille M4 (amont, avec souche LiDAR)",
                fontsize=10.2, fontweight="bold", pad=8)

# Plot water surfaces (Étang d'Avalon)
eau_labeled = False
for eg in eau_geoms:
    polys = [eg] if eg.geom_type == "Polygon" else (list(eg.geoms) if hasattr(eg, "geoms") else [])
    for poly in polys:
        ex, ey = poly.exterior.xy
        ax_k1.fill(ex, ey, facecolor="#90e0ef", edgecolor="#0077b6", lw=1.2, alpha=0.75, zorder=2,
                   label="Étang d'Avalon (Le Vivier)" if not eau_labeled else None)
        eau_labeled = True

# Plot routes
route_labeled = False
for f in routes:
    g = to_xy(f["geometry"])
    geoms = [g] if g.geom_type == "LineString" else (list(g.geoms) if hasattr(g, "geoms") else [])
    for gm in geoms:
        xs, ys = gm.xy
        ax_k1.plot(xs, ys, color="#adb5bd", linestyle="--", lw=1.1, zorder=2,
                   label="Chemins / sentiers BD TOPO" if not route_labeled else None)
        route_labeled = True

# Plot hydro
hydro_labeled = False
for f in hydro:
    g = to_xy(f["geometry"])
    geoms = [g] if g.geom_type == "LineString" else (list(g.geoms) if hasattr(g, "geoms") else [])
    for gm in geoms:
        xs, ys = gm.xy
        ax_k1.plot(xs, ys, color="#0077b6", lw=2.3, zorder=3,
                   label="Ruisseau de Rebouchet" if not hydro_labeled else None)
        hydro_labeled = True

# Plot buildings
bat_labeled = False
for bg in bat_geoms:
    polys = [bg] if bg.geom_type == "Polygon" else (list(bg.geoms) if hasattr(bg, "geoms") else [])
    for poly in polys:
        bx, by = poly.exterior.xy
        ax_k1.fill(bx, by, facecolor="#e63946", edgecolor="#9d0208", lw=0.8, alpha=0.55, zorder=4,
                   label="Bâtiments (FAQ05-107)" if not bat_labeled else None)
        bat_labeled = True

# Coordonnées relatives à K1 (0, 0)
tx_tour, ty_tour = (6.03080 - lon0) * kx, (45.42910 - lat0) * ky
rx_ruis, ry_ruis = (6.04230 - lon0) * kx, (45.42380 - lat0) * ky
m2x, m2y = (6.04092 - lon0) * kx, (45.42503 - lat0) * ky
m4x, m4y = (6.04486 - lon0) * kx, (45.42295 - lat0) * ky

# Flèche Tour d'Avalon -> K1
ax_k1.annotate("", xy=(0, 0), xytext=(tx_tour, ty_tour),
               arrowprops=dict(arrowstyle="->", color="#f77f00", lw=2.4, ls="-"), zorder=5)
ax_k1.text((tx_tour) * 0.52 + 30, (ty_tour) * 0.52 + 25, "1. Vue du matin depuis le rempart\n(1 060 m, azimut 126,9°)",
           fontsize=7.8, fontweight="bold", color="#b55400", bbox=dict(boxstyle="round,pad=0.2", fc="#fff8e1", ec="#f77f00", alpha=0.9))

# Flèche Château Bayard (à l'ouest) -> Ruisseau face à K1 (1 852,5 m plein est)
ax_k1.annotate("", xy=(rx_ruis, ry_ruis), xytext=(-920, ry_ruis - 30),
               arrowprops=dict(arrowstyle="->", color="#6a040f", lw=2.0, ls=":"), zorder=5)
ax_k1.text(-520, ry_ruis - 75, "Depuis Château Bayard : 1 852,5 m (10 stades) plein est (90°)",
           fontsize=7.5, fontweight="bold", color="#6a040f", bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#6a040f", alpha=0.9))

# Flèches K1 -> Ruisseau -> Cible 1A (M2 aval) et Cible 1B (M4 amont)
ax_k1.annotate("", xy=(rx_ruis, ry_ruis), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color="#1d3557", lw=1.8))
ax_k1.annotate("", xy=(m2x, m2y), xytext=(rx_ruis, ry_ruis), arrowprops=dict(arrowstyle="->", color="#2a9d8f", lw=2.2))
ax_k1.annotate("", xy=(m4x, m4y), xytext=(rx_ruis, ry_ruis), arrowprops=dict(arrowstyle="->", color="#2b9348", lw=2.2))

# Points principaux uniquement (Tour, K1, Ruisseau, Cible 1A M2, Cible 1B M4)
main_pts = [
    ("TOUR D'AVALON\n(chemin de rempart)\nPoint de départ d'E12", tx_tour, ty_tour, "#d90429", "^", 160, (35, -15), "left"),
    ("K1 : CLAIRIÈRE (3 sentiers)\nSeule trouée visible du ciel (FAQ07-078)", 0, 0, "#1d3557", "o", 115, (-340, -100), "center"),
    ("Accès au ruisseau (64 m)", rx_ruis, ry_ruis, "#0077b6", "s", 65, (25, 25), "left"),
    ("FOUILLE 1A : Ressaut M2 (aval)\n« À senestre » face à l'eau (150 m)\nRoche de 3,8 m | 45.42503 N, 6.04092 E", m2x, m2y, "#2a9d8f", "*", 190, (-25, 75), "center"),
    ("FOUILLE 1B : Ressaut M4 (amont)\nRoche de 2,8 m + souche LiDAR 1,4 m\n45.42295 N, 6.04486 E", m4x, m4y, "#2b9348", "*", 190, (-20, -140), "center"),
]
for lbl, px, py, col, mk, sz, (ox, oy), ha in main_pts:
    ax_k1.scatter([px], [py], c=col, marker=mk, s=sz, zorder=6, edgecolors="black" if mk in ("*", "^") else None)
    ax_k1.annotate(lbl, xy=(px, py), xytext=(px + ox, py + oy), fontsize=7.5, fontweight="bold", color=col, ha=ha, va="center",
                   bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=col, lw=1.3, alpha=0.93),
                   arrowprops=dict(arrowstyle="->", color=col, lw=1.5), zorder=7)

ax_k1.set_xlim(-960, 420)
ax_k1.set_ylim(-230, 740)
ax_k1.set_aspect("equal")
ax_k1.grid(True, linestyle=":", alpha=0.5)
ax_k1.set_xlabel("Mètres à l'est de K1 (0, 0)")
ax_k1.set_ylabel("Mètres au nord de K1 (0, 0)")
ax_k1.legend(loc="lower left", fontsize=7.4, framealpha=0.92)

out_fig1 = Path(__file__).parent.parent / "A66_enluminure9_ciel_etang_et_cibles_K1.png"
plt.savefig(out_fig1, dpi=150, bbox_inches="tight")
plt.close(fig)
print(f"Figure 1 enregistrée : {out_fig1}")

# ==============================================================================
# FIGURE 2 : A66_comparaison_symboles_ciel.png
# ==============================================================================
fig2 = plt.figure(figsize=(16.5, 10.8), dpi=150)
gs2 = fig2.add_gridspec(2, 7, height_ratios=[1.1, 1.05], hspace=0.30, wspace=0.22)

fig2.suptitle("A66 — Zooms haute résolution sur les 7 éléments du ciel de l'enluminure 9 et comparaison avec les symboles de référence",
              fontsize=12.5, fontweight="bold", y=0.97)

# Ligne 1 : Les 7 zooms haute résolution extraits de l'enluminure 9
zooms_sky = [
    ("1. Loup + glyphe\n(dans la marge gauche)", (155, 275, 345, 540)),
    ("2. Étoile blanche\n(à 5 branches)", (515, 130, 665, 305)),
    ("3. Arc-en-ciel\n(6 bandes colorées)", (840, 65, 1175, 265)),
    ("4. Émeraude + Âne\n(pierre verte + tête d'âne)", (1355, 70, 1555, 405)),
    ("5. Diamant + Ancre\n(diamant + ancre noire)", (1700, 145, 1885, 405)),
    ("6. Arbre aux pommes d'or\n(à traverser, FAQ06-226)", (1770, 260, 2145, 725)),
    ("7. Croissant de lune\n(macro-zoom dans l'arbre !)", (1970, 325, 2125, 505)),
]

for idx, (ztitle, (x1, y1, x2, y2)) in enumerate(zooms_sky):
    axz = fig2.add_subplot(gs2[0, idx])
    sub_im = im9[y1:y2, x1:x2].astype(np.uint8)
    axz.imshow(sub_im)
    axz.set_title(ztitle, fontsize=9.0, fontweight="bold", pad=6)
    axz.axis("off")
    if idx == 0:
        rect_g = patches.Rectangle((75, 155), 108, 102, fill=False, edgecolor="#00f5d4", lw=2.2, ls="--")
        axz.add_patch(rect_g)
    elif idx == 5:
        circ_l6 = patches.Circle((2052 - x1, 418 - y1), 36, fill=False, edgecolor="#00f5d4", lw=2.5)
        axz.add_patch(circ_l6)
    elif idx == 6:
        circ_l7 = patches.Circle((2052 - x1, 418 - y1), 32, fill=False, edgecolor="#00f5d4", lw=2.8)
        axz.add_patch(circ_l7)
        axz.text(78, 162, "Croissant bleu pâle\n(x=2052, y=418)", color="#00f5d4", fontsize=7.8, fontweight="bold",
                 ha="center", bbox=dict(boxstyle="round,pad=0.2", fc="black", alpha=0.7))

# Ligne 2, gauche (colonnes 0 à 2) : Macro-zoom sur le glyphe sous le loup vs symboles astrologiques de référence
ax_comp = fig2.add_subplot(gs2[1, 0:3])
ax_comp.set_title("Comparaison du glyphe sous le loup avec les symboles classiques",
                  fontsize=10.2, fontweight="bold", pad=8)
ax_comp.set_xlim(0, 10)
ax_comp.set_ylim(0, 4.4)
ax_comp.axis("off")

# Afficher le macro-zoom du glyphe (crops_A7/glyph.png, photo pleine résolution)
glyph_path = Path(__file__).parent.parent / "crops_A7" / "glyph.png"
if glyph_path.exists():
    glyph_crop = np.asarray(Image.open(glyph_path).convert("RGB"))
else:
    glyph_crop = im9[430:555, 230:342].astype(np.uint8)
ax_ins = ax_comp.inset_axes([0.00, 0.10, 0.27, 0.80])
ax_ins.imshow(glyph_crop)
ax_ins.set_title("Glyphe peint\n(sous le loup)", fontsize=8.8, fontweight="bold", color="#842029")
ax_ins.axis("off")

# Disposer les 4 symboles de référence en grille 2x2 à droite du macro-zoom, badge au-dessus du texte
ref_syms = [
    (4.65, 3.1, "♏", "Scorpion (♏) — Domicile de MARS\n• Pointe en V à gauche + boucle/croix\n• Le Loup est l'animal sacré de Mars", "#842029", "#f8d7da"),
    (8.30, 3.1, "♑", "Capricorne (♑) — Domicile de SATURNE\n• Pointe en V à gauche + boucle à droite\n• Queue bouclée et croisée en bas", "#432874", "#e2d9f3"),
    (4.65, 0.9, "☿", "Mercure (☿) — Lecture A24/A28\n• Cornes posées SUR le cercle\n• Pas de V à gauche du cercle !", "#41464b", "#e2e3e5"),
    (8.30, 0.9, "♀", "Vénus (♀) — Lecture guuigs\n• Simple cercle + croix dessous\n• N'explique pas la branche de gauche", "#41464b", "#e2e3e5"),
]
for rx, ry, sym_char, desc, col, bgc in ref_syms:
    ax_comp.text(rx, ry + 0.82, sym_char, fontsize=22, ha="center", va="center", color=col, fontweight="bold",
                 bbox=dict(boxstyle="circle,pad=0.14", fc=bgc, ec=col, lw=1.5))
    ax_comp.text(rx, ry + 0.02, desc, fontsize=6.9, ha="center", va="center", color=col,
                 bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=col, lw=1.0))

# Ligne 2, droite (colonnes 3 à 6) : Explication claire de la table héraldique (FAQ02-088) et des deux niveaux de lecture
ax_tab = fig2.add_subplot(gs2[1, 3:7])
ax_tab.set_title("Table médiévale des couleurs, pierres, astres et jours (FAQ02-088, FAQ 8)",
                 fontsize=10.2, fontweight="bold", pad=8)
ax_tab.axis("off")

table_data = [
    ["Symbole (Enl. 9)", "Couleur = Pierre", "Astre", "Jour associé", "Étape terrain (Énigme 12)"],
    ["1. Loup + ♏/♂", "Gueules = Rubis", "MARS (loup)", "MARDI (Mars-di)", "1. Veille au rempart (nuit)"],
    ["2. Étoile blanche", "Pourpre = Améthyste", "MERCURE", "MERCREDI", "2. Apparition / Clairière"],
    ["3. Arc-en-ciel", "Azur = Saphir", "JUPITER", "JEUDI (Jovis-di)", "3. Ruisseau (eaux + soleil)"],
    ["4. Émeraude + Âne", "Sinople = ÉMERAUDE", "VÉNUS", "VENDREDI (Vénus-di)", "4. Grande roche (dos d'âne)"],
    ["5. Diamant + Ancre", "Sable = DIAMANT", "SATURNE", "SAMEDI (Saturn-day)", "5. Avant-dernière : Souche"],
    ["6. [Arbre d'or]", "Or = TOPAZE / OR", "SOLEIL", "DIMANCHE (Dernier=1er)", "[Traverser souche → Est 90°]"],
    ["7. Croissant lune", "Argent = PERLE", "LUNE", "LUNDI (Lune-di)", "6. Dernière : 8 pas / Coffre"],
]

tbl = ax_tab.table(cellText=table_data[1:], colLabels=table_data[0], loc="center", cellLoc="left", bbox=[0.0, 0.02, 1.0, 0.94])
tbl.auto_set_font_size(False)
tbl.set_fontsize(7.3)
col_widths = [0.18, 0.21, 0.15, 0.21, 0.25]
for (row, col), cell in tbl.get_celld().items():
    cell.set_width(col_widths[col])
    if row == 0:
        cell.set_facecolor("#1d3557")
        cell.get_text().set_color("white")
        cell.get_text().set_weight("bold")
    elif row in (5, 6, 7):
        cell.set_facecolor("#fff8e1" if row == 6 else "#f1faee")
        cell.get_text().set_weight("bold")
    else:
        cell.set_facecolor("#ffffff" if row % 2 == 1 else "#f8f9fa")

out_fig2 = Path(__file__).parent.parent / "A66_comparaison_symboles_ciel.png"
plt.savefig(out_fig2, dpi=150, bbox_inches="tight")
plt.close(fig2)
print(f"Figure 2 enregistrée : {out_fig2}")
