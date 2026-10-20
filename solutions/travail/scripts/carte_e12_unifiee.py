"""Génération de la grande carte unifiée de l'énigme 12 (avec zooms B et C)
et des deux figures épurées de l'enluminure 9 pour 00_SOLUTION_FINALE.md (Partie IV).
"""
import io
import json
import math
import urllib.parse
import urllib.request
import time
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from geographiclib.geodesic import Geodesic
import shapely
from shapely.geometry import shape
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.patheffects as pe

G = Geodesic.WGS84
ROOT = Path(__file__).resolve().parent.parent.parent.parent
IMG_DIR = ROOT / "solutions" / "images"
CACHE_DIR = Path("/private/var/folders/nz/8f1znby90q17dz1y25g4208h0000gn/T/opencode/wmts_cache")
CACHE_DIR.mkdir(parents=True, exist_ok=True)


def tilexy(lat, lon, z):
    n = 2 ** z
    x = (lon + 180.0) / 360.0 * n
    y = (1.0 - math.log(math.tan(math.radians(lat)) + 1.0 / math.cos(math.radians(lat))) / math.pi) / 2.0 * n
    return x, y


def fetch_tile(layer, fmt, z, c, r):
    safe_layer = layer.replace(".", "_")
    ext = "png" if "png" in fmt else "jpg"
    cache_file = CACHE_DIR / f"{safe_layer}_{z}_{c}_{r}.{ext}"
    if cache_file.exists():
        return Image.open(cache_file).convert("RGB")
    url = (
        f"https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0"
        f"&LAYER={layer}&STYLE=normal&TILEMATRIXSET=PM&TILEMATRIX={z}&TILEROW={r}&TILECOL={c}"
        f"&FORMAT={urllib.parse.quote(fmt, safe='')}"
    )
    for k in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (exkalibur-doc)"})
            data = urllib.request.urlopen(req, timeout=30).read()
            im = Image.open(io.BytesIO(data)).convert("RGB")
            im.save(cache_file)
            return im
        except Exception as e:
            print("retry tile", k, e)
            time.sleep(0.8)
    return Image.new("RGB", (256, 256), "white")


def fetch_wmts_bbox(layer, fmt, z, lat0, lat1, lon0, lon1):
    """Retourne (image_rgb_array, extent=[lon0, lon1, lat0, lat1]) en projection locale."""
    x0, y0 = tilexy(lat1, lon0, z)
    x1, y1 = tilexy(lat0, lon1, z)
    c0, r0 = int(x0), int(y0)
    c1, r1 = int(x1), int(y1)
    ts = 256
    canvas = Image.new("RGB", (ts * (c1 - c0 + 1), ts * (r1 - r0 + 1)))
    for r in range(r0, r1 + 1):
        for c in range(c0, c1 + 1):
            canvas.paste(fetch_tile(layer, fmt, z, c, r), (ts * (c - c0), ts * (r - r0)))
    px0, py0 = (x0 - c0) * ts, (y0 - r0) * ts
    px1, py1 = (x1 - c0) * ts, (y1 - r0) * ts
    cropped = canvas.crop((int(px0), int(py0), int(px1), int(py1)))
    return np.asarray(cropped)


def fetch_wfs(typename, bbox="6.010,45.410,6.065,45.438"):
    cache_file = CACHE_DIR / f"wfs_{typename.replace(':', '_')}_{bbox.replace(',', '_')}.json"
    if cache_file.exists():
        return json.loads(cache_file.read_text())["features"]
    url = (
        f"https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature"
        f"&TYPENAMES={typename}&SRSNAME=EPSG:4326&OUTPUTFORMAT=application/json&BBOX={bbox},CRS:84"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        txt = resp.read().decode("utf-8")
        cache_file.write_text(txt)
        return json.loads(txt)["features"]


# Coordonnées de référence
P_ST_PALAIS = (43.3292, -1.0325)
P_BAYARD = (45.42341, 6.01857)
P_TOUR = (45.42910, 6.03080)
P_REMPART = (45.42977, 6.03118)
P_ETANG = (45.42775, 6.03255)
P_K1 = (45.42337, 6.04166)
P_RUIS_K1 = (45.42380, 6.04230)
P_M1 = (45.42397, 6.04181)
P_M2 = (45.42496, 6.04075)
P_FOUILLE_M2 = (45.42503, 6.04092)
P_M3 = (45.42364, 6.04402)
P_MAISON = (45.42402, 6.04375)
P_M4 = (45.42288, 6.04469)
P_SOUCHE_M4 = (45.42293, 6.04481)
P_FOUILLE_M4 = (45.42295, 6.04486)
P_K4 = (45.41707, 6.05150)
P_FOUILLE_K4 = (45.41685, 6.05064)
P_N1 = (45.41630, 6.05584)
P_FOUILLE_N1 = (45.41646, 6.05636)

# Projection métrique locale centrée sur la Tour d'Avalon pour le panneau A
LAT_REF, LON_REF = 45.425, 6.035
KX = 111320.0 * math.cos(math.radians(LAT_REF))
KY = 111132.0


def ll2xy(lat, lon):
    return (lon - LON_REF) * KX, (lat - LAT_REF) * KY


def xy2ll(x, y):
    return LAT_REF + y / KY, LON_REF + x / KX


print("Chargement des couches WFS BD TOPO...")
bats = fetch_wfs("BDTOPO_V3:batiment")
routes = fetch_wfs("BDTOPO_V3:troncon_de_route")
hydro = fetch_wfs("BDTOPO_V3:troncon_hydrographique")
plans_eau = fetch_wfs("BDTOPO_V3:surface_hydrographique")

# ==============================================================================
# 1. GRANDE CARTE UNIFIÉE (Panneau A : Plan IGN + LiDAR ombragé ; Panneau B : Zoom Ortho K1 ; Panneau C : Zoom pas)
# ==============================================================================
fig = plt.figure(figsize=(16.0, 18.2), dpi=160, facecolor="white")
gs = fig.add_gridspec(2, 2, height_ratios=[1.52, 1.0], width_ratios=[1.18, 1.0], hspace=0.13, wspace=0.11)

# --- PANNEAU A : VUE D'ENSEMBLE DE LA ZONE D'AVALON (PLAN IGN + LIDAR OMBRAGÉ EN TRANSPARENCE) ---
ax_a = fig.add_subplot(gs[0, :])
lat0_a, lat1_a = 45.4128, 45.4352
lon0_a, lon1_a = 6.0115, 6.0605
img_ign = fetch_wmts_bbox("GEOGRAPHICALGRIDSYSTEMS.PLANIGNV2", "image/png", 16, lat0_a, lat1_a, lon0_a, lon1_a)
img_lidar = fetch_wmts_bbox(
    "IGNF_LIDAR-HD_MNT_ELEVATION.ELEVATIONGRIDCOVERAGE.SHADOW", "image/png", 16, lat0_a, lat1_a, lon0_a, lon1_a
)
if img_lidar.shape[:2] != img_ign.shape[:2]:
    img_lidar = np.asarray(Image.fromarray(img_lidar).resize((img_ign.shape[1], img_ign.shape[0]), Image.BILINEAR))

# Fusion du LiDAR ombragé (en dessous) et du Plan IGN (en transparence par-dessus) :
# On renforce légèrement le contraste de l'ombrage LiDAR puis on le combine (multiply + alpha blend) au Plan IGN
lidar_f = img_lidar.astype(float) / 255.0
lidar_contrast = np.clip((lidar_f - 0.5) * 1.35 + 0.5, 0.0, 1.0)
ign_f = img_ign.astype(float) / 255.0
# Combinaison : le plan IGN en semi-transparence (58 %) sur le relief LiDAR ombragé (42 %) + modulation d'ombrage
blended = (0.58 * ign_f + 0.42 * lidar_contrast) * (0.72 + 0.32 * lidar_contrast)
img_a_comp = (np.clip(blended, 0.0, 1.0) * 255.0).astype(np.uint8)

x0_a, y0_a = ll2xy(lat0_a, lon0_a)
x1_a, y1_a = ll2xy(lat1_a, lon1_a)
ax_a.imshow(img_a_comp, extent=[x0_a, x1_a, y0_a, y1_a], aspect="equal", zorder=1)

# Surligner l'Étang d'Avalon sur le panneau A
for f in plans_eau:
    g = shape(f["geometry"])
    polys = [g] if g.geom_type == "Polygon" else (list(g.geoms) if hasattr(g, "geoms") else [])
    for poly in polys:
        pts = [ll2xy(c[1], c[0]) for c in poly.exterior.coords]
        xs, ys = zip(*pts)
        ax_a.fill(xs, ys, facecolor="#00b4d8", edgecolor="#03045e", lw=1.4, alpha=0.70, zorder=3)

# Surligner discrètement les pistes, chemins et sentiers (BD TOPO) sur le panneau A
piste_lbl = False
for f in routes:
    nat = f.get("properties", {}).get("nature", "")
    if nat not in ("Sentier", "Chemin", "Route empierrée"):
        continue
    g = shape(f["geometry"])
    lines = [g] if g.geom_type == "LineString" else (list(g.geoms) if hasattr(g, "geoms") else [])
    for ln in lines:
        pts = [ll2xy(c[1], c[0]) for c in ln.coords]
        xs, ys = zip(*pts)
        ax_a.plot(xs, ys, color="#fff6cc", lw=2.0, alpha=0.45, zorder=2)
        ax_a.plot(xs, ys, color="#5c3d1e", ls=(0, (4, 3)), lw=1.15, alpha=0.72, zorder=2,
                  label="Pistes et sentiers forestiers (BD TOPO)" if not piste_lbl else None)
        piste_lbl = True

# Surligner le ruisseau de Rebouchet sur le panneau A
for f in hydro:
    nom = (f.get("properties", {}).get("cpx_toponyme_de_cours_d_eau") or "").lower()
    g = shape(f["geometry"])
    lines = [g] if g.geom_type == "LineString" else (list(g.geoms) if hasattr(g, "geoms") else [])
    for ln in lines:
        pts = [ll2xy(c[1], c[0]) for c in ln.coords]
        xs, ys = zip(*pts)
        if "rebouchet" in nom or (min(xs) > -400 and max(ys) < 400):
            ax_a.plot(xs, ys, color="#0077b6", lw=2.3, alpha=0.88, zorder=3)

# 1. Droite E11 (Saint-Palais -> Château Bayard -> Tour d'Avalon, cap 65°)
az_e11 = G.Inverse(*P_ST_PALAIS, *P_TOUR)["azi2"]
p_start_e11 = G.Direct(*P_TOUR, az_e11 + 180, 2200)
p_end_e11 = G.Direct(*P_TOUR, az_e11, 1400)
xa1, ya1 = ll2xy(p_start_e11["lat2"], p_start_e11["lon2"])
xa2, ya2 = ll2xy(p_end_e11["lat2"], p_end_e11["lon2"])
xt, yt = ll2xy(*P_TOUR)
xb, yb = ll2xy(*P_BAYARD)
xk1, yk1 = ll2xy(*P_K1)
xruis, yruis = ll2xy(*P_RUIS_K1)

ax_a.plot([xa1, xt], [ya1, yt], color="#111111", lw=3.0, zorder=4,
          label="Énigme 11 (cap 65° : Bayard → ① Tour d'Avalon)")
ax_a.plot([xt, xa2], [yt, ya2], color="#111111", lw=1.8, ls="--", alpha=0.55, zorder=4)

# 2. Anneau de 1 068 m autour de la Tour d'Avalon (3e et 11e à 120° pour une corde de 1 850 m)
circle_1068 = patches.Circle((xt, yt), 1068.0, fill=False, edgecolor="#b8860b", lw=2.0, ls=(0, (6, 4)), zorder=4,
                             label="Anneau de 1 068 m (3e et 11e secteurs à 120°)")
ax_a.add_patch(circle_1068)

# 3. Flèche vue du matin : Tour d'Avalon -> Clairière K1 (1 060 m, cap ~127°)
ax_a.annotate("", xy=(xk1, yk1), xytext=(xt, yt),
              arrowprops=dict(arrowstyle="-|>", mutation_scale=18, color="#e85d04", lw=2.8), zorder=6)
ax_a.plot([], [], color="#e85d04", lw=2.8,
          label="Vue du matin vers le vallon (1 060 m, cap 127°)")

# 4. Trait rouge plein est (90°) : Château Bayard -> K1 (1 802 m, -2,6 % de 10 stades)
ax_a.annotate("", xy=(xk1, yk1), xytext=(xb, yb),
              arrowprops=dict(arrowstyle="-|>", mutation_scale=18, color="#d00000", lw=3.0), zorder=6)
ax_a.plot([], [], color="#d00000", lw=3.0,
          label="Indice de cohérence : Bayard → K1 = 1 802 m plein est (90°, −2,6 %)")

# Cadre du Zoom B autour de K1 et de son ravin (étiquette compacte sur le coin du cadre)
zx0, zy0 = ll2xy(45.4221, 6.0396)
zx1, zy1 = ll2xy(45.4256, 6.0459)
rect_zoom = patches.Rectangle((zx0, zy0), zx1 - zx0, zy1 - zy0, fill=True,
                              facecolor="#ffd166", alpha=0.12, edgecolor="#d00000", lw=2.2, ls="--", zorder=5)
ax_a.add_patch(rect_zoom)
ax_a.text(zx1, zy1 + 25, "Zoom B (ravin de K1)",
          fontsize=8.2, fontweight="bold", color="#9d0208", ha="right", va="bottom",
          bbox=dict(boxstyle="round,pad=0.18", fc="#fff8e6", ec="#d00000", lw=1.2, alpha=0.92), zorder=8)

# Marqueurs principaux sur le Panneau A (étiquettes courtes et peu encombrantes)
# Château Bayard
ax_a.scatter([xb], [yb], c="#111111", s=95, marker="D", edgecolors="white", linewidths=1.4, zorder=7)
ax_a.annotate("Château Bayard (narrateur)",
              xy=(xb, yb), xytext=(xb - 20, yb - 135), ha="center", va="top",
              fontsize=8.3, fontweight="bold", color="#111111",
              bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#111111", lw=1.1, alpha=0.90),
              arrowprops=dict(arrowstyle="->", color="#111111", lw=1.3), zorder=8)

# ① Tour d'Avalon / Rue du Rempart
ax_a.scatter([xt], [yt], c="#ffb703", s=280, marker="*", edgecolors="#9d0208", linewidths=1.6, zorder=8)
ax_a.annotate("① Tour d'Avalon (chemin de rempart)",
              xy=(xt, yt), xytext=(xt - 310, yt + 150), ha="center", va="bottom",
              fontsize=8.8, fontweight="bold", color="#7f1d1d",
              bbox=dict(boxstyle="round,pad=0.24", fc="#fff3cd", ec="#d00000", lw=1.5, alpha=0.94),
              arrowprops=dict(arrowstyle="->", color="#d00000", lw=1.6), zorder=8)

# Étang d'Avalon
x_et, y_et = ll2xy(*P_ETANG)
ax_a.annotate("Étang d'Avalon (« Le Vivier »)",
              xy=(x_et, y_et), xytext=(x_et + 290, y_et + 120), ha="center", va="bottom",
              fontsize=8.0, fontweight="bold", color="#023e8a",
              bbox=dict(boxstyle="round,pad=0.20", fc="#e0fbfc", ec="#0077b6", lw=1.1, alpha=0.90),
              arrowprops=dict(arrowstyle="->", color="#0077b6", lw=1.3), zorder=8)

# ② Clairière K1
ax_a.scatter([xk1], [yk1], c="#1d3557", s=120, marker="o", edgecolors="white", linewidths=1.8, zorder=8)
ax_a.annotate("② Clairière K1 (3 sentiers)",
              xy=(xk1, yk1), xytext=(xk1 - 160, yk1 - 175), ha="center", va="top",
              fontsize=8.6, fontweight="bold", color="#1d3557",
              bbox=dict(boxstyle="round,pad=0.24", fc="#eef4ff", ec="#1d3557", lw=1.5, alpha=0.94),
              arrowprops=dict(arrowstyle="->", color="#1d3557", lw=1.6), zorder=8)

# Étiquettes compactes directement le long des deux segments géométriques vers K1
ax_a.text((xb + xk1) / 2 - 60, (yb + yk1) / 2 + 42,
          "1 802 m plein est (90°, −2,6 %)",
          fontsize=8.2, fontweight="bold", color="#b00000", ha="center", va="bottom",
          bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#d00000", lw=1.0, alpha=0.88), zorder=7)

ax_a.text((xt + xk1) / 2 + 80, (yt + yk1) / 2 + 35,
          "1 060 m · cap 127°",
          fontsize=8.0, fontweight="bold", color="#b54800", ha="center", va="bottom",
          bbox=dict(boxstyle="round,pad=0.18", fc="#fff8e6", ec="#e85d04", lw=1.0, alpha=0.88), zorder=7)

# Carrefours de repli publics K4 et N1 en bas à droite (étiquettes légères)
xk4, yk4 = ll2xy(*P_K4)
xn1, yn1 = ll2xy(*P_N1)
ax_a.scatter([xk4, xn1], [yk4, yn1], c="#495057", s=65, marker="o", edgecolors="white", linewidths=1.2, zorder=7)
ax_a.text(xk4 - 25, yk4 - 35, "K4 (repli ONF)", fontsize=7.8, fontweight="bold", color="#212529", ha="right", va="top",
          bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="#6c757d", lw=0.9, alpha=0.88), zorder=8)
ax_a.text(xn1 + 25, yn1 + 20, "N1 (repli comm.)", fontsize=7.8, fontweight="bold", color="#212529", ha="left", va="bottom",
          bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="#6c757d", lw=0.9, alpha=0.88), zorder=8)

# Échelle 500 m et flèche Nord sur Panneau A
ax_a.plot([x0_a + 120, x0_a + 620], [y0_a + 120, y0_a + 120], color="black", lw=3.8, zorder=9)
ax_a.text(x0_a + 370, y0_a + 150, "500 m", ha="center", va="bottom", fontsize=9.0, fontweight="bold",
          bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.82), zorder=9)
ax_a.annotate("N", xy=(x1_a - 120, y1_a - 100), xytext=(x1_a - 120, y1_a - 260),
              ha="center", va="center", fontsize=10.5, fontweight="bold",
              arrowprops=dict(arrowstyle="-|>", mutation_scale=16, color="black", lw=2.0),
              bbox=dict(boxstyle="circle,pad=0.15", fc="white", ec="black", lw=1.1), zorder=9)

ax_a.set_xlim(x0_a, x1_a)
ax_a.set_ylim(y0_a, y1_a)
ax_a.set_xticks([])
ax_a.set_yticks([])
ax_a.legend(loc="upper left", fontsize=8.0, framealpha=0.90, edgecolor="#444444")
ax_a.set_title("A. VUE D'ENSEMBLE (plan IGN sur relief LiDAR HD ombragé) — Du rempart ① à la clairière K1 ②",
               fontsize=11.8, fontweight="bold", pad=7, color="#111111")

# --- PANNEAU B : ZOOM SUR LA CLAIRIÈRE K1 ET LE RAVIN DU REBOUCHET (ORTHOPHOTO IGN) ---
ax_b = fig.add_subplot(gs[1, 0])
lat0_b, lat1_b = 45.4221, 45.4256
lon0_b, lon1_b = 6.0396, 6.0459
img_ortho = fetch_wmts_bbox("HR.ORTHOIMAGERY.ORTHOPHOTOS", "image/jpeg", 18, lat0_b, lat1_b, lon0_b, lon1_b)
x0_b, y0_b = ll2xy(lat0_b, lon0_b)
x1_b, y1_b = ll2xy(lat1_b, lon1_b)
ax_b.imshow(img_ortho, extent=[x0_b, x1_b, y0_b, y1_b], aspect="equal", zorder=1)

# Sentiers BD TOPO dans le zoom B
sentier_lbl = False
for f in routes:
    g = shape(f["geometry"])
    lines = [g] if g.geom_type == "LineString" else (list(g.geoms) if hasattr(g, "geoms") else [])
    for ln in lines:
        pts = [ll2xy(c[1], c[0]) for c in ln.coords]
        xs, ys = zip(*pts)
        ax_b.plot(xs, ys, color="#ffee99", ls="--", lw=1.8, alpha=0.9, zorder=3,
                  label="Sentiers / chemins (BD TOPO)" if not sentier_lbl else None)
        sentier_lbl = True

# Ruisseau de Rebouchet dans le zoom B
ruis_lbl = False
for f in hydro:
    g = shape(f["geometry"])
    lines = [g] if g.geom_type == "LineString" else (list(g.geoms) if hasattr(g, "geoms") else [])
    for ln in lines:
        pts = [ll2xy(c[1], c[0]) for c in ln.coords]
        xs, ys = zip(*pts)
        ax_b.plot(xs, ys, color="#00e5ff", lw=3.5, alpha=0.95, zorder=4,
                  label="Ruisseau de Rebouchet (« eaux enchantées »)" if not ruis_lbl else None)
        ruis_lbl = True

# Bâtiments (dont la maison proche de M3) dans le zoom B
bat_lbl = False
for f in bats:
    g = shape(f["geometry"])
    polys = [g] if g.geom_type == "Polygon" else (list(g.geoms) if hasattr(g, "geoms") else [])
    for poly in polys:
        pts = [ll2xy(c[1], c[0]) for c in poly.exterior.coords]
        xs, ys = zip(*pts)
        ax_b.fill(xs, ys, facecolor="#ff4d6d", edgecolor="white", lw=1.0, alpha=0.75, zorder=4,
                  label="Bâtiments (FAQ05-107 : coffre loin du bâti)" if not bat_lbl else None)
        bat_lbl = True

# Coordonnées dans le zoom B
xm2, ym2 = ll2xy(*P_M2)
xfm2, yfm2 = ll2xy(*P_FOUILLE_M2)
xm3, ym3 = ll2xy(*P_M3)
xmai, ymai = ll2xy(*P_MAISON)
xm4, ym4 = ll2xy(*P_M4)
xfm4, yfm4 = ll2xy(*P_FOUILLE_M4)

# Flèches de parcours dans le zoom B :
# K1 -> Accès ruisseau (64 m)
ax_b.annotate("", xy=(xruis, yruis), xytext=(xk1, yk1),
              arrowprops=dict(arrowstyle="-|>", mutation_scale=15, color="#ffffff", lw=2.4), zorder=5)
# Ruisseau -> Aval M2 (« à senestre » face à l'eau)
ax_b.annotate("", xy=(xm2, ym2), xytext=(xruis, yruis),
              arrowprops=dict(arrowstyle="-|>", mutation_scale=16, color="#2ec4b6", lw=2.6), zorder=5)
# Ruisseau -> Amont M4
ax_b.annotate("", xy=(xm4, ym4), xytext=(xruis, yruis),
              arrowprops=dict(arrowstyle="-|>", mutation_scale=16, color="#80ed99", lw=2.6), zorder=5)

# Marqueurs du Zoom B (étiquettes courtes et aérées, sans chevauchement)
ax_b.scatter([xk1], [yk1], c="#1d3557", s=140, marker="o", edgecolors="white", linewidths=2.0, zorder=7)
ax_b.annotate("② Clairière K1 (3 sentiers)\nEn lisière de la trouée HT (visible du ciel)",
              xy=(xk1, yk1), xytext=(xk1 - 95, yk1 + 55), ha="center", va="bottom",
              fontsize=7.8, fontweight="bold", color="#1d3557",
              bbox=dict(boxstyle="round,pad=0.20", fc="white", ec="#1d3557", lw=1.4, alpha=0.92),
              arrowprops=dict(arrowstyle="->", color="white", lw=1.6), zorder=8)

ax_b.scatter([xruis], [yruis], c="#00b4d8", s=75, marker="s", edgecolors="white", linewidths=1.4, zorder=7)
ax_b.annotate("Accès ruisseau (64 m)",
              xy=(xruis, yruis), xytext=(xruis + 110, yruis + 8), ha="center", va="center",
              fontsize=7.6, fontweight="bold", color="#005f73",
              bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#00b4d8", lw=1.1, alpha=0.90),
              arrowprops=dict(arrowstyle="->", color="white", lw=1.3), zorder=8)

# Cible 1A : M2 (aval)
ax_b.scatter([xm2], [ym2], c="#ff9f1c", s=100, marker="^", edgecolors="black", linewidths=1.1, zorder=7)
ax_b.scatter([xfm2], [yfm2], c="#e63946", s=190, marker="*", edgecolors="white", linewidths=1.4, zorder=8)
ax_b.annotate("③a Roche M2 (3,8 m, aval « à senestre »)\n⑤a Cible 1A : 45.42503 N, 6.04092 E",
              xy=(xfm2, yfm2), xytext=(xfm2 + 145, yfm2 + 5), ha="center", va="center",
              fontsize=7.8, fontweight="bold", color="#0f5132",
              bbox=dict(boxstyle="round,pad=0.22", fc="#d1e7dd", ec="#0f5132", lw=1.4, alpha=0.94),
              arrowprops=dict(arrowstyle="->", color="#d1e7dd", lw=1.6), zorder=8)

# Cible 1B : M4 (amont)
ax_b.scatter([xm4], [ym4], c="#ff9f1c", s=100, marker="^", edgecolors="black", linewidths=1.1, zorder=7)
ax_b.scatter([xfm4], [yfm4], c="#e63946", s=190, marker="*", edgecolors="white", linewidths=1.4, zorder=8)
ax_b.annotate("③b Roche M4 (2,8 m, amont) + ④ cand. souche (à 3 m)\n⑤b Cible 1B : 45.42295 N, 6.04486 E",
              xy=(xfm4, yfm4), xytext=(xfm4 - 140, yfm4 - 10), ha="center", va="center",
              fontsize=7.8, fontweight="bold", color="#0f5132",
              bbox=dict(boxstyle="round,pad=0.22", fc="#d1e7dd", ec="#0f5132", lw=1.4, alpha=0.94),
              arrowprops=dict(arrowstyle="->", color="#d1e7dd", lw=1.6), zorder=8)

# M3 écartée (maison à 47-51 m)
ax_b.scatter([xm3], [ym3], c="#adb5bd", s=65, marker="x", linewidths=1.8, zorder=7)
ax_b.annotate("Cascade M3 écartée\n(maison à 47–51 m)",
              xy=(xm3, ym3), xytext=(xm3 + 35, ym3 + 85), ha="center", va="bottom",
              fontsize=7.5, fontweight="bold", color="#842029",
              bbox=dict(boxstyle="round,pad=0.18", fc="#f8d7da", ec="#842029", lw=1.1, alpha=0.92),
              arrowprops=dict(arrowstyle="->", color="#f8d7da", lw=1.3), zorder=8)

# Échelle 50 m sur le Panneau B (en haut à gauche dans le pré)
ax_b.plot([x0_b + 20, x0_b + 70], [y1_b - 25, y1_b - 25], color="white", lw=4, zorder=9)
ax_b.text(x0_b + 45, y1_b - 32, "50 m", ha="center", va="top", fontsize=8.8, fontweight="bold", color="white",
          path_effects=[pe.withStroke(linewidth=2.5, foreground="black")], zorder=9)

ax_b.set_xlim(x0_b, x1_b)
ax_b.set_ylim(y0_b, y1_b)
ax_b.set_xticks([])
ax_b.set_yticks([])
ax_b.legend(loc="lower left", fontsize=7.4, framealpha=0.92, edgecolor="#333333")
ax_b.set_title("B. ZOOM SUR LE RAVIN DE K1 (orthophoto IGN) — De la clairière ② aux roches M2 et M4 ③",
               fontsize=10.8, fontweight="bold", pad=8, color="#111111")

# --- PANNEAU C : ZOOM SUR LES DERNIERS PAS (DE LA GRANDE ROCHE ③ AU COFFRE ⑤) ---
ax_c = fig.add_subplot(gs[1, 1])
ax_c.set_facecolor("#fcfbf7")
ax_c.set_xlim(-6.8, 20.8)
ax_c.set_ylim(-6.2, 14.2)
ax_c.set_aspect("equal")
ax_c.grid(True, linestyle=":", color="#cccccc", alpha=0.8)

# Ruisseau symbolique passant au pied de la grande roche ③
ax_c.plot([-5.5, 4.0], [1.6, -3.2], color="#0077b6", lw=8, alpha=0.25, zorder=1)
ax_c.plot([-5.5, 4.0], [1.6, -3.2], color="#0077b6", lw=2.2, ls="--", zorder=2)
ax_c.text(-3.6, 1.0, "Ruisseau", fontsize=8.0, color="#005f73", fontweight="bold", rotation=-27)

# ③ Grande roche à (0, 0)
rock_poly = patches.Polygon([(-1.2, -0.6), (1.2, -0.6), (1.5, 0.5), (0.2, 1.1), (-1.1, 0.6)],
                            closed=True, facecolor="#6c757d", edgecolor="#212529", lw=2.0, zorder=5)
ax_c.add_patch(rock_poly)
ax_c.text(0.0, -1.2, "③ GRANDE ROCHE (M2 ou M4)\nMouillée, barre le ruisseau",
          ha="center", va="top", fontsize=8.4, fontweight="bold", color="#212529",
          bbox=dict(boxstyle="round,pad=0.24", fc="white", ec="#6c757d", lw=1.4))

# 10 pas au nord (0,0) -> (0, 7.5)
ax_c.annotate("", xy=(0.0, 7.5), xytext=(0.0, 1.0),
              arrowprops=dict(arrowstyle="-|>", mutation_scale=16, color="#1d3557", lw=3.0), zorder=4)
ax_c.text(-0.6, 4.3, "10 pas au Nord\n(7,5 m)", ha="right", va="center", fontsize=8.5, fontweight="bold", color="#1d3557",
          bbox=dict(boxstyle="round,pad=0.2", fc="#eef4ff", ec="#1d3557", lw=1.1))

# 10 pas à l'est (0, 7.5) -> (7.5, 7.5)
ax_c.annotate("", xy=(6.7, 7.5), xytext=(0.0, 7.5),
              arrowprops=dict(arrowstyle="-|>", mutation_scale=16, color="#1d3557", lw=3.0), zorder=4)
ax_c.text(2.6, 8.3, "10 pas à l'Est\n(7,5 m)", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#1d3557",
          bbox=dict(boxstyle="round,pad=0.2", fc="#eef4ff", ec="#1d3557", lw=1.1))

# ④ Souche-majesté à (7.5, 7.5)
stump = patches.Circle((7.5, 7.5), 0.72, facecolor="#8d5524", edgecolor="#3d2314", lw=2.2, zorder=6)
ax_c.add_patch(stump)
ax_c.annotate("④ SOUCHE-MAJESTÉ\n(5e symbole du ciel = l'Ancre)\nOn « traverse l'arbre » :\nse placer sur son flanc Est",
              xy=(7.5, 8.3), xytext=(9.2, 11.7), ha="center", va="center",
              fontsize=8.0, fontweight="bold", color="#5a2d0c",
              bbox=dict(boxstyle="round,pad=0.24", fc="#fff3cd", ec="#8d5524", lw=1.4),
              arrowprops=dict(arrowstyle="->", color="#8d5524", lw=1.6), zorder=7)

# 8 pas plein est (7.5, 7.5) -> (13.5, 7.5)
ax_c.annotate("", xy=(12.9, 7.5), xytext=(8.25, 7.5),
              arrowprops=dict(arrowstyle="-|>", mutation_scale=18, color="#d00000", lw=3.4), zorder=5)
ax_c.annotate("8 pas « suivant le jour dernier »\n= PLEIN EST (90° · 6,0 m)",
              xy=(10.6, 7.3), xytext=(8.8, 4.3), ha="center", va="center",
              fontsize=8.2, fontweight="bold", color="#b00000",
              bbox=dict(boxstyle="round,pad=0.22", fc="#ffe5e5", ec="#d00000", lw=1.3),
              arrowprops=dict(arrowstyle="->", color="#d00000", lw=1.5), zorder=7)

# ⑤ Coffre à (13.5, 7.5)
ax_c.scatter([13.5], [7.5], c="#d00000", s=260, marker="*", edgecolors="black", linewidths=1.3, zorder=7)
ax_c.annotate("⑤ LE COFFRE (le Graal)\n7,5 m N et 13,5 m E de la roche\nCreuser à 40 cm (sans détecteur)",
              xy=(13.5, 6.7), xytext=(13.8, 1.7), ha="center", va="center",
              fontsize=8.2, fontweight="bold", color="#9d0208",
              bbox=dict(boxstyle="round,pad=0.25", fc="#f8d7da", ec="#d00000", lw=1.6),
              arrowprops=dict(arrowstyle="->", color="#d00000", lw=1.6), zorder=7)

# Note en bas du Panneau C sur le pas double romain et la boussole
ax_c.text(7.0, -4.6,
          "Pas de 0,75 m (doubler à 14,8 m N et 26,6 m E pour un passus romain de 1,48 m).\n"
          "« Dernier jour = 1er jour » (FAQ07-107) : fin des Poissons (♓) = équinoxe = 90° Est.",
          ha="center", va="center", fontsize=7.5, color="#333333",
          bbox=dict(boxstyle="round,pad=0.24", fc="white", ec="#adb5bd", lw=1.0))

# Flèche Nord et échelle 5 m sur le Panneau C
ax_c.annotate("N", xy=(17.8, 12.8), xytext=(17.8, 10.7),
              ha="center", va="center", fontsize=10.5, fontweight="bold",
              arrowprops=dict(arrowstyle="-|>", mutation_scale=16, color="black", lw=2.0))
ax_c.plot([13.5, 18.5], [-0.8, -0.8], color="black", lw=3.5)
ax_c.text(16.0, -0.4, "5 m", ha="center", va="bottom", fontsize=8.8, fontweight="bold")

ax_c.set_xlabel("Mètres à l'est de la grande roche ③", fontsize=8.8)
ax_c.set_ylabel("Mètres au nord de la grande roche ③", fontsize=8.8)
ax_c.set_title("C. ZOOM SUR LES PAS — De la roche ③ au coffre ⑤ (échelle ~1 m)",
               fontsize=10.8, fontweight="bold", pad=8, color="#111111")

out_carte = IMG_DIR / "carte_03_zone_avalon.jpg"
fig.savefig(out_carte, dpi=160, bbox_inches="tight", facecolor="white", pil_kwargs={"quality": 92})
plt.close(fig)
print("Sauvegardé :", out_carte)

# ==============================================================================
# 2. FIGURE ÉPURÉE DU PAYSAGE ET DES DEUX PLANS D'EAU DE L'ENLUMINURE 9
# ==============================================================================
im9_path = ROOT / "Photos" / "enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg"
im9 = np.asarray(Image.open(im9_path).convert("RGB"))

fig_w, ax_w = plt.subplots(figsize=(10.5, 7.4), dpi=150, facecolor="white")
x0_w, y0_w = 580, 480
wat_crop = im9[y0_w:1360, x0_w:1780]
ax_w.imshow(wat_crop)
ax_w.set_title("Enluminure 9 (paysage) : la Tour d'Avalon ①, les deux plans d'eau, la grande roche ③ et la souche ④",
               fontsize=11.0, fontweight="bold", pad=8)
ax_w.axis("off")

c_tour = patches.Circle((455, 95), 62, fill=False, edgecolor="#d90429", lw=2.8)
ax_w.add_patch(c_tour)
ax_w.annotate("① TOUR D'AVALON sur sa motte\n+ mur du chemin de rempart\n(départ d'E12, FAQ03-355)",
              xy=(455, 95), xytext=(210, 95), ha="center", va="center", fontsize=8.5, fontweight="bold", color="#9b2226",
              bbox=dict(boxstyle="round,pad=0.28", fc="#fff8e1", ec="#d90429", lw=1.5, alpha=0.95),
              arrowprops=dict(arrowstyle="->", color="#d90429", lw=2.2))

ax_w.annotate("Plan d'eau n° 1 (second plan, au pied de la tour ①) :\nLac allongé aux deux cygnes (allongement 3,05)\n= ÉTANG D'AVALON (allongement 3,73, à 170 m de la tour)\n« Grandement rapproché, mais loin du pile-poil » (FAQ03-308)",
              xy=(360, 290), xytext=(290, 250), ha="center", va="center", fontsize=8.0, fontweight="bold", color="#005f73",
              bbox=dict(boxstyle="round,pad=0.28", fc="#e0fbfc", ec="#005f73", lw=1.3, alpha=0.94))

ax_w.annotate("③ Grande roche fendue\n+ eaux enchantées\n+ ⑤ Coupe du charpentier (Graal)",
              xy=(755, 455), xytext=(830, 355), ha="center", va="center", fontsize=8.2, fontweight="bold", color="#9b2226",
              bbox=dict(boxstyle="round,pad=0.26", fc="#fff8e1", ec="#9b2226", lw=1.3, alpha=0.94),
              arrowprops=dict(arrowstyle="->", color="#9b2226", lw=1.8))

ax_w.annotate("④ Souche-majesté (tronc coupé)\nmontrée du doigt par le soldat",
              xy=(315, 625), xytext=(160, 485), ha="center", va="center", fontsize=8.2, fontweight="bold", color="#5a2d0c",
              bbox=dict(boxstyle="round,pad=0.26", fc="#f8d7da", ec="#5a2d0c", lw=1.3, alpha=0.94),
              arrowprops=dict(arrowstyle="->", color="#5a2d0c", lw=1.8))

ax_w.text(750, 725, "Plan d'eau n° 2 (premier plan, au pied de la grande roche ③) :\nBassin aux 2 poissons = « Le Vivier » (lieu-dit « Le Chêne, la Roche et le Vivier »)\n+ Signe des Poissons (♓, 12e énigme) → Fin des Poissons = Équinoxe = Plein Est (90°)",
          ha="center", va="center", fontsize=8.0, fontweight="bold", color="#023e8a",
          bbox=dict(boxstyle="round,pad=0.28", fc="#caf0f8", ec="#023e8a", lw=1.3, alpha=0.94))

out_wat = IMG_DIR / "a66_enluminure9_plans_eau.png"
fig_w.savefig(out_wat, dpi=150, bbox_inches="tight", facecolor="white")
plt.close(fig_w)
print("Sauvegardé :", out_wat)

# ==============================================================================
# 3. FIGURE UNIFIÉE DU CIEL DE L'ENLUMINURE 9 (BANDEAU + ZOOMS CLÉS SANS TABLEAU REDONDANT)
# ==============================================================================
fig_s = plt.figure(figsize=(15.5, 7.6), dpi=150, facecolor="white")
gs_s = fig_s.add_gridspec(2, 7, height_ratios=[1.35, 1.0], hspace=0.22, wspace=0.18)

ax_sky = fig_s.add_subplot(gs_s[0, :])
x0_s, y0_s = 50, 20
sky_crop = im9[y0_s:650, x0_s:2140]
ax_sky.imshow(sky_crop)
ax_sky.set_title("Le ciel de l'enluminure 9 : les 7 éléments de gauche à droite (table de Sicile et charnière finale, 40 %)",
                 fontsize=11.5, fontweight="bold", pad=8)
ax_sky.axis("off")

c_loup = patches.Circle((180, 390), 95, fill=False, edgecolor="#ff4d6d", lw=2.4, ls="--")
ax_sky.add_patch(c_loup)
c_lune = patches.Circle((2002, 398), 42, fill=False, edgecolor="#00f5d4", lw=2.8)
ax_sky.add_patch(c_lune)

sky_labels = [
    (515, 520, 235, 455, "1. Loup + glyphe (♏ ou ☿)\nMardi ou Mercredi\n(glyphe : 3 lectures)", "#f8d7da", "#842029"),
    (540, 340, 535, 225, "2. Étoile blanche\n(hors table de Sicile)\nMercredi ?", "#e2e3e5", "#41464b"),
    (950, 300, 950, 200, "3. Arc-en-ciel\n(hors table de Sicile)\nJeudi ?", "#cfe2ff", "#084298"),
    (1225, 470, 1400, 350, "4. Émeraude + Âne\nSinople = VÉNUS = VENDREDI\n(table de Sicile)", "#d1e7dd", "#0f5132"),
    (1655, 365, 1735, 310, "5. Diamant + Ancre noire\nSable = SATURNE = SAMEDI\n④ Souche (avant-dernière étape)", "#e2d9f3", "#432874"),
    (1780, 560, 1910, 520, "6. [Traverser l'Arbre d'or]\nOr = SOLEIL = DIMANCHE (jour dernier)\nTraverser la souche → 8 pas Est (90°)", "#fff3cd", "#664d03"),
    (1760, 115, 1975, 375, "7. Croissant de lune (caché)\nArgent = LUNE = LUNDI\n⑤ Le coffre (au bout des 8 pas)", "#cff4fc", "#055160"),
]
for bx, by, tx, ty, txt, fc, ec in sky_labels:
    ax_sky.annotate(txt, xy=(tx, ty), xytext=(bx, by), ha="center", va="center",
                    fontsize=8.0, fontweight="bold", color=ec,
                    bbox=dict(boxstyle="round,pad=0.26", fc=fc, ec=ec, lw=1.3, alpha=0.94),
                    arrowprops=dict(arrowstyle="->", color=ec, lw=1.8, connectionstyle="arc3,rad=0.08"))

zooms_sky = [
    ("1. Loup + glyphe\n(♏/♂ ou ☿ : 3 lectures)", (155, 275, 345, 540)),
    ("2. Étoile blanche\n(hors table de Sicile)", (515, 130, 665, 305)),
    ("3. Arc-en-ciel\n(hors table de Sicile)", (840, 65, 1175, 265)),
    ("4. Émeraude + Âne\n(Sinople = Vénus = Vendredi)", (1355, 70, 1555, 405)),
    ("5. Diamant + Ancre noire\n(Sable = Saturne = Samedi)", (1700, 145, 1885, 405)),
    ("6. Arbre aux pommes d'or\n(Or = Soleil = Dimanche)", (1770, 260, 2145, 725)),
    ("7. Macro-zoom : Lune\n(Argent = Lune = Lundi)", (1970, 340, 2135, 505)),
]
for idx, (title, (x1, y1, x2, y2)) in enumerate(zooms_sky):
    ax_z = fig_s.add_subplot(gs_s[1, idx])
    crop = im9[y1:y2, x1:x2].copy()
    ax_z.imshow(crop)
    if idx == 0:
        rect = patches.Rectangle((35, 145), 115, 110, fill=False, edgecolor="#00f5d4", lw=2.2, ls="--")
        ax_z.add_patch(rect)
    elif idx == 5:
        c = patches.Circle((2052 - x1, 418 - y1), 35, fill=False, edgecolor="#00f5d4", lw=2.2)
        ax_z.add_patch(c)
    elif idx == 6:
        c = patches.Circle((2052 - x1, 418 - y1), 28, fill=False, edgecolor="#00f5d4", lw=2.4)
        ax_z.add_patch(c)
    ax_z.set_title(title, fontsize=8.2, fontweight="bold", pad=4)
    ax_z.axis("off")

out_sky = IMG_DIR / "a66_enluminure9_ciel.png"
fig_s.savefig(out_sky, dpi=150, bbox_inches="tight", facecolor="white")
plt.close(fig_s)
print("Sauvegardé :", out_sky)
