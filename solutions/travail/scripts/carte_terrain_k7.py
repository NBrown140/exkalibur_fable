# Cartes de terrain de la chaîne porte Rachestia → K7, en PDF géoréférencé (GeoPDF, Avenza Maps), plus GPX et KML.
# Usage : python3 carte_terrain_k7.py [ensemble_ombrage ensemble_satellite clairiere_ombrage clairiere_satellite reperes]
#   → solutions/carte_terrain/E12_K7_*.pdf, E12_K7_reperes.gpx, E12_K7_reperes.kml
# Données : tuiles IGN (ombrage LiDAR HD, orthophoto, plan), BD TOPO et OSM (e12_lab/donnees), marches du rapport A51,
# itinéraire de itineraire_tour_k7.py, porte Rachestia relevée sur le cadastre de 1838 (lieu_du_troisieme_2026-10-31).
import json, math, os, sys
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageOps
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import carte_avenza_e12 as CA
RAC = os.path.abspath(os.path.join(ICI, "..", "..", ".."))
DON = os.path.join(RAC, "e12_lab", "donnees")
sys.path.insert(0, os.path.join(DON, "scripts"))
import terrain as T

OUT = CA.OUT
F = CA.F

# --- repères ---
TOUR = T.TOUR                                   # terrasse, repère géodésique
PORTE = (45.429282, 6.030712)                   # Rachestia retenue (cadastre 1838), ± 15 m
PORTE_A = (45.429522, 6.030996)                 # variante : départ du chemin ouest
PORTE_A2 = (45.429657, 6.031076)                # variante : coude de la rue du Rempart
DREYTAZ = (45.42987, 6.03239)                   # ± 10 m
K7 = (45.41856, 6.04873)
K7_VOISINE = (45.41878, 6.04872)
FOURCHE = (45.41825, 6.04899)
CROUPE = (45.42172, 6.04379)
K1 = (45.42337, 6.04166)
TAPON = (45.42907, 6.05576)
VARANGER = (45.42431, 6.04349)
ROI = (45.41861, 6.04886)                       # droite du roi : 1 850 m au cap 129,84° depuis la porte
R_IN, R_OUT = 1831.5, 1868.5

def dep(p, az, m):
    g = CA.G.Direct(p[0], p[1], az, m)
    return (g["lat2"], g["lon2"])

# positions possibles de la porte : disque de 15 m autour de B et rue de 1838 jusqu'au coude
def echantillons_porte():
    pts = [PORTE] + [dep(PORTE, a, 15) for a in range(0, 360, 30)]
    for a, b in ((PORTE, PORTE_A), (PORTE_A, PORTE_A2)):
        for k in range(1, 9):
            t = k / 8
            pts.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return pts

# marches du rapport A51 (hauteur ≥ 2 m), haut et pied
MARCHES = json.load(open(os.path.join(ICI, "a51_table.json")))
PRINC = {  # roche candidate : (lettre, marche A51 du haut, description, part de K7, couleur)
    "A": ("A184", "double ressaut 6,1 m, aval, 145 m", "1/3", "#1565c0"),
    "B": ("E135", "ressaut 3,6 m, bras est, 151 m", "1/3", "#2e7d32"),
    "C": ("P241", "cascade 14,7 m, branche principale, 240 m", "1/4", "#6a1b9a"),
    "D": ("E1", "confluence perchée 2,7 m, fourche, 40 m", "1/8", "#8d4a00"),
}
MAR = {m["id"]: m for m in MARCHES}
PAS, PAS_ROM = 0.75, 1.48

def cibles(roche, pas):
    s = dep(dep(roche, 0, 10 * pas), 90, 10 * pas)
    return s, dep(s, 90, 8 * pas), dep(s, 0, 8 * pas)

ROUGE, ORANGE, MAGENTA, BLEU, OR = "#d0021b", "#ef6c00", "#c2185b", "#1e6fd9", "#b8860b"


class Carte:
    def __init__(s, lat0, lat1, lon0, lon1, z):
        s.z = z
        x0, y0 = CA.gpx(lat1, lon0, z); x1, y1 = CA.gpx(lat0, lon1, z)
        s.x0, s.y0, s.x1, s.y1 = math.floor(x0), math.floor(y0), math.ceil(x1), math.ceil(y1)
        s.W, s.H = s.x1 - s.x0, s.y1 - s.y0
        s.mpp = 2 * CA.R / (256 * 2 ** z) * math.cos(math.radians((lat0 + lat1) / 2))
        s.bbox = (lat0, lat1, lon0, lon1)

    def tuiles(s, src, z):
        k = 2 ** (s.z - z)
        return CA.mosaic(src, z, s.x0 / k, s.y0 / k, s.x1 / k, s.y1 / k, (s.W, s.H))

    def fond(s, im):
        s.base = im.convert("RGBA")
        s.couche()

    def couche(s):
        if hasattr(s, "cur"):
            s.base = Image.alpha_composite(s.base, s.cur)
        s.cur = Image.new("RGBA", (s.W, s.H), (0, 0, 0, 0))
        s.d = ImageDraw.Draw(s.cur)

    def px(s, lat, lon):
        x, y = CA.gpx(lat, lon, s.z)
        return (x - s.x0, y - s.y0)

    def m(s, metres):
        return metres / s.mpp

    # --- dessin ---
    def ligne(s, pts, col, w, dash=None, halo=None, hw=4):
        p = [s.px(*q) for q in pts]
        if halo:
            s._poly(p, halo, w + hw, dash)
        s._poly(p, col, w, dash)

    def _poly(s, p, col, w, dash):
        if not dash:
            s.d.line(p, fill=col, width=int(w), joint="curve")
            return
        on, off = dash
        periode, phase, marge = on + off, 0.0, 200
        for a, b in zip(p[:-1], p[1:]):
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            if L == 0:
                continue
            hors = (max(a[0], b[0]) < -marge or min(a[0], b[0]) > s.W + marge or
                    max(a[1], b[1]) < -marge or min(a[1], b[1]) > s.H + marge)
            if hors:
                phase += L
                continue
            t = 0.0
            while t < L:
                pos = phase % periode
                pas = max(0.5, (on - pos) if pos < on else (periode - pos))
                e = min(L, t + pas)
                if pos < on:
                    s.d.line([(a[0] + (b[0] - a[0]) * t / L, a[1] + (b[1] - a[1]) * t / L),
                              (a[0] + (b[0] - a[0]) * e / L, a[1] + (b[1] - a[1]) * e / L)], fill=col, width=int(w))
                phase += e - t
                t = e

    def cercle(s, p, r_m, col, w=3, fill=None, dash=None):
        if dash:
            pts = [dep(p, a, r_m) for a in range(0, 361, 6)]
            s.ligne(pts, col, w, dash=dash)
            return
        x, y = s.px(*p); r = s.m(r_m)
        s.d.ellipse([x - r, y - r, x + r, y + r], outline=col, width=int(w), fill=fill)

    def texte(s, x, y, t, fs, col="black", gras=False, halo="white", hw=4, ancre="la"):
        s.d.text((x, y), t, font=F(fs, gras), fill=col, stroke_width=hw, stroke_fill=halo, anchor=ancre)

    def point(s, p, label, col, r, fs, dx=14, dy=-14, forme="rond", gras=False, halo="white", lcol=None):
        x, y = s.px(*p)
        if forme == "etoile":
            pts = [(x + r * 1.9 * math.cos(math.radians(-90 + 36 * i)) * (1 if i % 2 == 0 else .45),
                    y + r * 1.9 * math.sin(math.radians(-90 + 36 * i)) * (1 if i % 2 == 0 else .45)) for i in range(10)]
            s.d.polygon(pts, fill=col, outline="white", width=3)
        elif forme == "croix":
            s.d.line([(x - r, y - r), (x + r, y + r)], fill="white", width=max(5, r // 2) + 4)
            s.d.line([(x - r, y + r), (x + r, y - r)], fill="white", width=max(5, r // 2) + 4)
            s.d.line([(x - r, y - r), (x + r, y + r)], fill=col, width=max(4, r // 2))
            s.d.line([(x - r, y + r), (x + r, y - r)], fill=col, width=max(4, r // 2))
        elif forme == "carre":
            s.d.rectangle([x - r, y - r, x + r, y + r], fill=col, outline="white", width=3)
        elif forme == "triangle":
            s.d.polygon([(x, y - r), (x - r * .9, y + r * .6), (x + r * .9, y + r * .6)], fill=col, outline="black", width=2)
        elif forme == "cible":
            for k, c in ((1.0, col), (0.66, "white"), (0.33, col)):
                s.d.ellipse([x - r * k, y - r * k, x + r * k, y + r * k], fill=c, outline="white", width=2)
        else:
            s.d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline="white", width=3)
        if label:
            s.texte(x + dx, y + dy, label, fs, lcol or col, gras, halo)

    def fleche(s, a, b, col, w, tete=26, halo="white"):
        pa, pb = s.px(*a), s.px(*b)
        ang = math.atan2(pb[1] - pa[1], pb[0] - pa[0])
        q1 = (pb[0] - tete * math.cos(ang - .45), pb[1] - tete * math.sin(ang - .45))
        q2 = (pb[0] - tete * math.cos(ang + .45), pb[1] - tete * math.sin(ang + .45))
        s.d.line([pa, pb], fill=halo, width=w + 6); s.d.line([pa, pb], fill=col, width=w)
        s.d.polygon([pb, q1, q2], fill=col, outline=halo, width=2)

    def masque(s, m, rgba):
        a = np.zeros((s.H, s.W, 4), np.uint8); a[m] = rgba
        s.couche(); s.cur = Image.fromarray(a, "RGBA"); s.d = ImageDraw.Draw(s.cur); s.couche()

    def anneau(s, centres, az_min, az_max, ref):
        """Pixels à 1 831,5-1 868,5 m d'au moins une des positions de la porte, dans le secteur du matin."""
        xs = np.arange(s.W, dtype=np.float32) + .5
        ys = np.arange(s.H, dtype=np.float32) + .5
        dmin = np.full((s.H, s.W), np.inf, np.float32); dmax = np.zeros((s.H, s.W), np.float32)
        for c in centres:
            cx, cy = s.px(*c)
            d = np.hypot(((xs - cx) * s.mpp)[None, :], ((ys - cy) * s.mpp)[:, None])
            np.minimum(dmin, d, out=dmin); np.maximum(dmax, d, out=dmax)
        cx, cy = s.px(*ref)
        az = (np.degrees(np.arctan2((xs - cx)[None, :], -(ys - cy)[:, None])) + 360) % 360
        return (dmin <= R_OUT) & (dmax >= R_IN) & (az >= az_min) & (az <= az_max)

    def arc(s, centre, r, az0, az1, col, w, dash=None):
        s.ligne([dep(centre, a / 4, r) for a in range(int(az0 * 4), int(az1 * 4) + 1)], col, w, dash=dash)

    def graduations(s, pas, fs, decimales):
        lat0, lat1, lon0, lon1 = s.bbox
        v = math.ceil(lat0 / pas) * pas
        while v <= lat1:
            _, y = s.px(v, lon0)
            for x0, x1, xt, an in ((0, 30, 36, "lm"), (s.W - 30, s.W, s.W - 36, "rm")):
                s.d.line([(x0, y), (x1, y)], fill="black", width=4)
                s.texte(xt, y, f"{v:.{decimales}f}° N", fs, "black", False, "white", 4, an)
            v += pas
        v = math.ceil(lon0 / pas) * pas
        while v <= lon1:
            x, _ = s.px(lat0, v)
            for y0, y1, yt, an in ((0, 30, 36, "mt"), (s.H - 30, s.H, s.H - 36, "mb")):
                s.d.line([(x, y0), (x, y1)], fill="black", width=4)
                s.texte(x, yt, f"{v:.{decimales}f}° E", fs, "black", False, "white", 4, an)
            v += pas

    def echelle(s, metres, x, y, fs):
        L = s.m(metres)
        s.d.rectangle([x - 16, y - fs - 26, x + L + 16, y + 22], fill=(255, 255, 255, 235), outline="black", width=3)
        for k in range(4):
            a, b = x + L * k / 4, x + L * (k + 1) / 4
            s.d.rectangle([a, y - 6, b, y + 6], fill="black" if k % 2 == 0 else "white", outline="black", width=2)
        s.texte(x, y - fs - 16, f"0", fs, "black", True, hw=0)
        s.texte(x + L, y - fs - 16, f"{metres:g} m", fs, "black", True, hw=0, ancre="ra")

    def nord(s, x, y, h):
        s.d.polygon([(x, y - h), (x - h * .38, y + h * .32), (x, y + h * .12), (x + h * .38, y + h * .32)], fill="black", outline="white", width=3)
        s.texte(x, y + h * .4, "N", int(h * .5), "black", True, ancre="mt")

    def panneau(s, x, y, w, lignes, fs, fond=(255, 255, 255, 238)):
        """lignes : (texte, couleur, gras, symbole) ; symbole = None ou (type, couleur, extra)"""
        h = int(fs * 1.38)
        H = 24 + sum(h if t != "-" else h // 2 for t, *_ in lignes)
        s.d.rectangle([x, y, x + w, y + H], fill=fond, outline="black", width=3)
        yy = y + 14
        for t, col, gras, sym in lignes:
            if t == "-":
                yy += h // 2; continue
            xt = x + 18
            if sym:
                kind, sc, ex = sym; cx, cy = x + 40, yy + fs * .62
                if kind == "ligne":
                    if ex:
                        for k in range(3):
                            s.d.line([(x + 16 + k * 16, cy), (x + 26 + k * 16, cy)], fill=sc, width=7)
                    else:
                        s.d.line([(x + 16, cy), (x + 64, cy)], fill=sc, width=9)
                elif kind == "zone":
                    s.d.rectangle([x + 16, cy - fs * .4, x + 64, cy + fs * .4], fill=sc, outline=ex or sc, width=3)
                elif kind == "rond":
                    s.d.ellipse([cx - fs * .35, cy - fs * .35, cx + fs * .35, cy + fs * .35], fill=sc, outline="white", width=2)
                elif kind == "cercle":
                    s.d.ellipse([cx - fs * .38, cy - fs * .38, cx + fs * .38, cy + fs * .38], outline=sc, width=4)
                elif kind == "carre":
                    s.d.rectangle([cx - fs * .32, cy - fs * .32, cx + fs * .32, cy + fs * .32], fill=sc, outline="white", width=2)
                elif kind == "triangle":
                    r = fs * .4; s.d.polygon([(cx, cy - r), (cx - r, cy + r * .7), (cx + r, cy + r * .7)], fill=sc, outline="black", width=2)
                elif kind == "croix":
                    r = fs * .32; s.d.line([(cx - r, cy - r), (cx + r, cy + r)], fill=sc, width=6); s.d.line([(cx - r, cy + r), (cx + r, cy - r)], fill=sc, width=6)
                elif kind == "etoile":
                    r = fs * .36
                    pts = [(cx + r * 1.4 * math.cos(math.radians(-90 + 36 * i)) * (1 if i % 2 == 0 else .45),
                            cy + r * 1.4 * math.sin(math.radians(-90 + 36 * i)) * (1 if i % 2 == 0 else .45)) for i in range(10)]
                    s.d.polygon(pts, fill=sc, outline="white")
                elif kind == "cible":
                    for k, c in ((1, sc), (.6, "white"), (.3, sc)):
                        r = fs * .38 * k; s.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
                xt = x + 80
            s.texte(xt, yy, t, fs, col, gras, hw=0)
            yy += h
        return y + H

    def ruisseaux(s, col=BLEU, w=5, halo="white"):
        lat0, lat1, lon0, lon1 = s.bbox
        def dedans(c):
            return any(lat0 - .002 < la < lat1 + .002 and lon0 - .002 < lo < lon1 + .002 for la, lo in c)
        for f in json.load(open(os.path.join(DON, "bdtopo_troncon_hydrographique.geojson")))["features"]:
            g = f["geometry"]
            if not g:
                continue
            for c in ([g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]):
                c = [(q[1], q[0]) for q in c]
                if dedans(c):
                    s.ligne(c, col, w, halo=halo, hw=4)

    def chemins(s, col="#222222", halo="white", w=4):
        lat0, lat1, lon0, lon1 = s.bbox
        style = {"Route à 1 chaussée": (None, w + 2), "Route empierrée": ((18, 8), w + 1), "Chemin": ((14, 10), w), "Sentier": ((6, 8), w - 1)}
        for f in json.load(open(os.path.join(DON, "bdtopo_troncon_de_route.geojson")))["features"]:
            g, p = f["geometry"], f["properties"]
            if not g or p.get("nature") not in style:
                continue
            for c in ([g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]):
                c = [(q[1], q[0]) for q in c]
                if any(lat0 < la < lat1 and lon0 < lo < lon1 for la, lo in c):
                    dash, ww = style[p["nature"]]
                    s.ligne(c, col, ww, dash=dash, halo=halo, hw=3)

    def geopdf(s, nom, titre):
        s.couche()
        s.im = s.base.convert("RGB")
        x0r = s.x0 * 2 * CA.R / (256 * 2 ** s.z) - CA.R
        y0r = CA.R - s.y0 * 2 * CA.R / (256 * 2 ** s.z)
        x1r = s.x1 * 2 * CA.R / (256 * 2 ** s.z) - CA.R
        y1r = CA.R - s.y1 * 2 * CA.R / (256 * 2 ** s.z)
        os.makedirs(OUT, exist_ok=True)
        png, tif, pdf = os.path.join(CA.TMP, nom + ".png"), os.path.join(CA.TMP, nom + ".tif"), os.path.join(OUT, nom + ".pdf")
        s.im.save(png)
        import subprocess
        subprocess.run(["gdal_translate", "-q", "-of", "GTiff", "-a_srs", "EPSG:3857", "-a_ullr", str(x0r), str(y0r), str(x1r), str(y1r), png, tif], check=True)
        if os.path.exists(pdf):
            os.remove(pdf)
        subprocess.run(["gdal_translate", "-q", "-of", "PDF", "-co", "GEO_ENCODING=ISO32000", "-co", "COMPRESS=JPEG", "-co", "JPEG_QUALITY=88",
                        "-co", "DPI=300", "-co", "TILED=YES", "-co", f"TITLE={titre}", "-co", "CREATOR=exkalibur_fable", tif, pdf], check=True)
        s.im.resize((s.W // 4, s.H // 4)).save(os.path.join(OUT, "apercus", nom + ".jpg"), quality=85)
        print(nom, (s.W, s.H), f"{s.mpp:.2f} m/px", f"{os.path.getsize(pdf) / 1e6:.1f} Mo")


ITI = json.load(open(os.path.join(RAC, "solutions", "carte_terrain", "donnees", "itineraire_tour_k7.json")))
ROUTE = [tuple(p) for p in ITI["points"]]


def point_km(km):
    c = ITI["cumul_m"]
    for i in range(len(c) - 1):
        if c[i] <= km <= c[i + 1]:
            t = (km - c[i]) / max(1e-9, c[i + 1] - c[i]); a, b = ROUTE[i], ROUTE[i + 1]
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    return ROUTE[-1]


# ---------------------------------------------------------------------------------------------------------------
def ensemble(version):
    c = Carte(45.4166, 45.4313, 6.0235, 6.0540, 18)
    if version == "ombrage":
        sh = c.tuiles(CA.OMBRE, 18); pl = c.tuiles(CA.PLAN, 18)
        c.fond(Image.blend(sh, ImageChops.multiply(sh, pl), .6))
        cf, halo = "#111111", "white"
    else:
        ortho = c.tuiles(CA.ORTHO, 18); sh = c.tuiles(CA.OMBRE, 18)
        c.fond(ImageChops.multiply(ortho, Image.blend(Image.new("RGB", sh.size, "white"), sh, .35)))
        cf, halo = "white", "black"
    fond_pur = c.base.copy()
    fs = 44
    # anneau de dix stades : toutes les positions possibles de la porte (clair), porte retenue (traits)
    c.masque(c.anneau(echantillons_porte(), 55, 155, PORTE), (239, 108, 0, 70))
    c.arc(PORTE, R_IN, 55, 155, ORANGE, 4); c.arc(PORTE, R_OUT, 55, 155, ORANGE, 4)
    # secteur du matin et lever du 1er novembre
    for az, lab in ((59, "lever le plus au nord (21 juin), 59°"), (149, "lever le plus au sud (21 déc.), 149°")):
        b = dep(PORTE, az, 2300 if az == 59 else 1950)
        c.ligne([PORTE, b], OR, 4, dash=(10, 16), halo=None)
    x, y = c.px(*dep(PORTE, 149, 1420)); c.texte(x + 18, y, "lever le plus au sud (21 déc.) : 149°", 34, OR, True, halo)
    x, y = c.px(*dep(PORTE, 59, 900)); c.texte(x + 22, y - 40, "lever le plus au nord (21 juin) : 59°", 34, OR, True, halo)
    sol = dep(TOUR, 128.6, 1500)
    c.ligne([TOUR, sol], "#ffd400", 6, dash=(26, 14), halo="black", hw=3)
    x, y = c.px(*dep(TOUR, 128.6, 1000)); c.texte(x + 70, y - 40, "1er nov. : premier rayon 128,6°, vers 8 h 55", 36, "#ffd400", True, "black")
    # droite du roi
    c.ligne([PORTE, ROI], "#7b1fa2", 3, dash=(6, 12))
    x, y = c.px(*dep(PORTE, 129.84, 700)); c.texte(x - 40, y + 30, "droite Tintagel → Avalon (129,8°, seconde voie)", 32, "#7b1fa2", True, "white")
    # ruisseaux, croupe
    c.ruisseaux(BLEU, 5, halo)
    x, y = c.px(*CROUPE); c.point(CROUPE, "", "#555555", 10, 30)
    c.texte(x + 18, y - 4, "croupe : cache K7 depuis le rempart", 32, cf, False, halo)
    # itinéraire
    c.couche()
    c.ligne(ROUTE, MAGENTA, 11, halo="white", hw=8)
    for km in (500, 1000, 1500, 2000):
        p = point_km(km); x, y = c.px(*p)
        c.d.ellipse([x - 15, y - 15, x + 15, y + 15], fill="white", outline=MAGENTA, width=6)
        c.texte(x + 22, y - 24, f"{km / 1000:.1f} km".replace(".", ","), 38, MAGENTA, True, "white")
    x, y = c.px(*VARANGER); c.texte(x + 26, y + 6, "route de Varanger : entrée des pistes", 34, MAGENTA, True, "white")
    # repères
    c.cercle(DREYTAZ, 10, "#777777", 4)
    c.point(DREYTAZ, "porte Dreytaz (± 10 m)", "#777777", 9, 34, 18, -40, lcol=cf)
    c.ligne([PORTE, PORTE_A, PORTE_A2], ORANGE, 12, halo="white", hw=4)
    c.cercle(PORTE, 15, ORANGE, 5)
    c.point(PORTE, "", ORANGE, 10, fs)
    x, y = c.px(*PORTE); c.texte(x - 30, y + 40, "porte Rachestia (le 3e)", fs, ORANGE, True, "white", ancre="ra")
    c.texte(x - 30, y + 92, "cadastre 1838 : ± 15 m ; trait = rue ouest", 32, cf, False, halo, ancre="ra")
    c.point(TOUR, "", OR, 16, fs, forme="etoile")
    x, y = c.px(*TOUR); c.texte(x - 34, y + 30, "tour d'Avalon, chemin de rempart (départ)", fs, OR, True, "white", ancre="ra")
    c.point(K1, "K1 (écarté)", "#888888", 9, 32, 16, -40, forme="croix", lcol=cf)
    c.point(K7, "", ROUGE, 26, fs, forme="cible")
    x, y = c.px(*K7)
    c.texte(x + 40, y - 30, "K7 : la clairière (le 11e)", fs + 6, ROUGE, True, "white")
    c.texte(x + 40, y + 28, "1 844 m de la porte, cap 130° ; plate-forme ≈ 12 × 8 m", 34, cf, True, halo)
    # cartouche
    c.couche()
    W, H = c.W, c.H
    st = ITI
    yb = c.panneau(W - 1640, 50, 1600, [
        ("Énigme 12 — de la tour d'Avalon à la clairière K7", "black", True, None),
        (("Fond : ombrage LiDAR HD IGN et plan IGN" if version == "ombrage" else "Fond : orthophoto IGN et ombrage LiDAR HD"), "#333333", False, None),
        ("-", None, False, None),
        ("tour d'Avalon, chemin de rempart : le départ", "black", False, ("etoile", OR, None)),
        ("porte Rachestia (le 3e), cadastre de 1838, ± 15 m", "black", False, ("cercle", ORANGE, None)),
        ("positions possibles de la porte : rue ouest de 1838", "black", False, ("ligne", ORANGE, None)),
        ("anneau de dix stades (1 850 m ± 1 %) depuis la porte", "black", False, ("zone", (239, 108, 0, 110), ORANGE)),
        ("   bande claire : toutes les positions possibles de la porte", "#444444", False, None),
        ("K7, la clairière : jonction + plate-forme sur le ruisseau", "black", False, ("cible", ROUGE, None)),
        ("itinéraire à pied sur routes et chemins (BD TOPO)", "black", False, ("ligne", MAGENTA, None)),
        ("ruisseaux", "black", False, ("ligne", BLEU, None)),
        ("secteur du matin : levers de 59° à 149°", "black", False, ("ligne", OR, True)),
        ("lever du 1er novembre vu de la motte", "black", False, ("ligne", "#ffd400", True)),
        ("-", None, False, None),
        (f"Itinéraire : {st['longueur_m'] / 1000:.1f} km, + {st['denivele_plus_m']} m, − {st['denivele_moins_m']} m, ≈ 1 h 15".replace(".", ","), MAGENTA, True, None),
        ("Rue du Rempart → rue de la Tour → chemin de la Scierie →", "black", False, None),
        ("route du Vieux Saint-Maximin → impasse du Tilleul → route de", "black", False, None),
        ("Varanger, puis 1,1 km de chemin forestier et la piste qui", "black", False, None),
        ("descend sur K7. Rester sur les chemins : rives et bois privés.", "black", False, None),
        ("-", None, False, None),
        ("Demain 1er nov. : premier rayon vu de la motte vers 8 h 55", "#8a6d00", True, None),
        ("(heure de Paris), azimut 128,6°, à 1-2° de la direction de K7.", "#8a6d00", False, None),
        ("Le sol de K7 ne se voit pas du rempart (croupe à 1,3 km).", "#8a6d00", False, None),
        ("-", None, False, None),
        ("GPS sous les arbres : ± 5 à 10 m. Coordonnées WGS84.", "black", False, None),
        ("Détail de la clairière : carte E12_K7_clairiere_*.", "black", False, None),
        ("Préparée le 31 oct. 2026 — sources : IGN, cadastre 1838 (ADI).", "#555555", False, None),
    ], 37)
    # médaillon : la porte agrandie
    k = 3.0; cx, cy = c.px(45.42925, 6.03140); demi_w, demi_h = 250, 160
    zone = fond_pur.crop((int(cx - demi_w), int(cy - demi_h), int(cx + demi_w), int(cy + demi_h)))
    zone = zone.resize((int(2 * demi_w * k), int(2 * demi_h * k)), Image.Resampling.LANCZOS)
    dz = ImageDraw.Draw(zone)
    def zp(p):
        x, y = c.px(*p); return ((x - cx + demi_w) * k, (y - cy + demi_h) * k)
    debut = [zp(p) for p in ROUTE[:40]]
    dz.line(debut, fill="white", width=24); dz.line(debut, fill=MAGENTA, width=14)
    xd, yd = zp(DREYTAZ); rd = c.m(10) * k
    dz.ellipse([xd - rd, yd - rd, xd + rd, yd + rd], outline="#666666", width=6)
    dz.text((xd + rd + 10, yd - 20), "porte Dreytaz ± 10 m", font=F(36, True), fill="#444444", stroke_width=5, stroke_fill="white")
    pts = [zp(p) for p in (PORTE, PORTE_A, PORTE_A2)]
    dz.line(pts, fill="white", width=26); dz.line(pts, fill=ORANGE, width=16)
    r = c.m(15) * k; x, y = zp(PORTE); dz.ellipse([x - r, y - r, x + r, y + r], outline=ORANGE, width=8)
    dz.ellipse([x - 16, y - 16, x + 16, y + 16], fill=ORANGE, outline="white", width=4)
    dz.text((max(14, x - r), y + r + 10), "porte Rachestia ± 15 m (le 3e)", font=F(40, True), fill=ORANGE, stroke_width=5, stroke_fill="white")
    xa, ya = zp(PORTE_A2); dz.text((xa + 26, ya - 22), "coude de la rue du Rempart", font=F(36, True), fill="black", stroke_width=5, stroke_fill="white")
    xt, yt = zp(TOUR); r = 26
    dz.polygon([(xt + r * 1.9 * math.cos(math.radians(-90 + 36 * i)) * (1 if i % 2 == 0 else .45),
                 yt + r * 1.9 * math.sin(math.radians(-90 + 36 * i)) * (1 if i % 2 == 0 else .45)) for i in range(10)], fill=OR, outline="white", width=4)
    dz.text((xt + 56, yt + 4), "tour (terrasse)", font=F(40, True), fill=OR, stroke_width=5, stroke_fill="white")
    dz.text((zp(ROUTE[30])[0] + 20, zp(ROUTE[30])[1] + 10), "itinéraire", font=F(36, True), fill=MAGENTA, stroke_width=5, stroke_fill="white")
    dz.rectangle([0, 0, zone.width - 1, zone.height - 1], outline="black", width=6)
    dz.rectangle([0, 0, zone.width - 1, 70], fill=(255, 255, 255, 235))
    dz.text((20, 14), "Détail du rempart (× 3) : la porte sur la rue ouest de 1838", font=F(38, True), fill="black")
    ox, oy = 50, H - zone.height - 760
    c.base.alpha_composite(Image.alpha_composite(zone, Image.new("RGBA", zone.size, (0, 0, 0, 0))), (ox, oy))
    # profil de l'itinéraire
    px0, py0, pw, ph = 50, H - 700, 1280, 600
    c.d.rectangle([px0, py0, px0 + pw, py0 + ph], fill=(255, 255, 255, 240), outline="black", width=3)
    c.texte(px0 + 20, py0 + 14, "Profil de l'itinéraire (altitude, m)", 36, "black", True, hw=0)
    zs, ds = ITI["alt_m"], ITI["cumul_m"]
    zmin, zmax = 380, 680; L = ds[-1]
    gx = lambda d: px0 + 110 + (pw - 150) * d / L
    gy = lambda z: py0 + ph - 70 - (ph - 150) * (z - zmin) / (zmax - zmin)
    for zz in (400, 500, 600):
        c.d.line([(gx(0), gy(zz)), (gx(L), gy(zz))], fill="#cccccc", width=2); c.texte(px0 + 14, gy(zz) - 16, str(zz), 30, "#444444", hw=0)
    for km in (0, 500, 1000, 1500, 2000):
        c.d.line([(gx(km), gy(zmin)), (gx(km), gy(zmin) + 10)], fill="black", width=3)
        c.texte(gx(km), gy(zmin) + 16, f"{km / 1000:g} km".replace(".", ","), 30, "#444444", hw=0, ancre="mt")
    c.d.line([(gx(d), gy(z)) for d, z in zip(ds, zs)], fill=MAGENTA, width=6)
    c.texte(gx(0) + 10, gy(zs[0]) - 50, f"tour {zs[0]:.0f} m", 30, "black", True, hw=0)
    c.texte(gx(L) - 10, gy(zs[-1]) + 20, f"K7 {zs[-1]:.0f} m", 30, ROUGE, True, hw=0, ancre="ra")
    c.graduations(0.005, 30, 3)
    c.echelle(500, W - 90 - c.m(500), H - 70, 36)
    c.nord(W - 120, yb + 130, 110)
    c.geopdf(f"E12_K7_ensemble_{version}", f"Exkalibur E12 - tour d'Avalon a K7 ({version})")


# ---------------------------------------------------------------------------------------------------------------
def clairiere(version):
    c = Carte(45.41575, 45.42030, 6.04530, 6.05560, 19)
    if version == "ombrage":
        sh = c.tuiles(CA.OMBRE, 18)
        c.fond(sh)
        cf, halo, cch = "#111111", "white", "#3a3a3a"
    else:
        ortho = c.tuiles(CA.ORTHO, 19); sh = c.tuiles(CA.OMBRE, 18)
        c.fond(ImageChops.multiply(ortho, Image.blend(Image.new("RGB", sh.size, "white"), sh, .3)))
        cf, halo, cch = "white", "black", "#f5f5f5"
    # anneau de dix stades
    c.masque(c.anneau(echantillons_porte(), 100, 160, PORTE), (239, 108, 0, 60))
    c.arc(PORTE, R_IN, 125, 136, ORANGE, 4, dash=(18, 10)); c.arc(PORTE, R_OUT, 125, 136, ORANGE, 4, dash=(18, 10))
    x, y = c.px(*dep(PORTE, 132.6, 1860)); c.texte(x + 10, y, "anneau de dix stades depuis la porte (1 850 m ± 1 %)", 30, ORANGE, True, "white")
    # chemins, ruisseaux, itinéraire
    c.chemins(cch, halo, 4)
    c.ruisseaux(BLEU, 7, halo)
    fin = [p for p in ROUTE if p[0] < 45.4200]
    c.ligne(fin, MAGENTA, 9, halo="white", hw=6)
    x, y = c.px(*fin[0]); c.texte(x + 24, y + 60, "arrivée par la piste du nord (itinéraire)", 32, MAGENTA, True, "white")
    # sens d'écoulement
    for a, b in (((45.41815, 6.04935), (45.41838, 6.04905)), ((45.41890, 6.04820), (45.41912, 6.04790)), ((45.41842, 6.05030), (45.41841, 6.04985))):
        c.fleche(a, b, BLEU, 5, 22, halo)
    x, y = c.px(45.41925, 6.04770); c.texte(x + 14, y - 50, "ruisseau de Rebouchet, coule vers le nord-ouest", 30, BLEU, True, halo)
    # « à senestre »
    c.fleche(dep(K7, 90, 8), dep(K7, 315, 60), "#00acc1", 6, 26, halo)
    x, y = c.px(*dep(K7, 315, 70)); c.texte(x - 20, y - 40, "A : face à l'eau depuis la plate-forme, la gauche = l'aval", 28, "#00acc1", True, halo, ancre="ra")
    c.fleche(dep(FOURCHE, 135, 5), dep(FOURCHE, 85, 60), "#00acc1", 6, 26, halo)
    x, y = c.px(*dep(FOURCHE, 85, 64)); c.texte(x - 40, y + 26, "B : en remontant, la gauche = le bras est", 28, "#00acc1", True, halo)
    # toutes les marches A51
    c.couche()
    for mm in MARCHES:
        h = mm["h"]
        col = "#ffd54f" if h < 3 else ("#ff9800" if h < 5 else "#e53935")
        c.point(tuple(mm["haut"]), f"{h:.1f} m".replace(".", ","), col, 11, 26, 14, 2, forme="triangle", lcol=cf, halo=halo)
    # roches candidates, souches, coffres
    c.couche()
    tab = []
    for lettre, (mid, desc, part, col) in PRINC.items():
        mh = MAR[mid]
        haut, pied = tuple(mh["haut"]), tuple(mh["pied"])
        for pas, dash in ((PAS_ROM, (10, 8)), (PAS, None)):
            s_h, ce_h, cn_h = cibles(haut, pas); s_p, ce_p, cn_p = cibles(pied, pas)
            # zone de recherche de la souche : 5 m autour des cibles depuis le haut et depuis le pied
            if dash:
                c.cercle(s_h, 5, "#fff176", 3, dash=dash); c.cercle(s_p, 5, "#fff176", 3, dash=dash)
            else:
                c.ligne([haut, dep(haut, 0, 10 * pas), s_h], "white", 4, dash=(10, 8), halo="black", hw=3)
                c.ligne([s_h, ce_h], ROUGE, 5, halo="white", hw=3)
                c.ligne([s_h, cn_h], ORANGE, 4, halo="white", hw=3)
                c.cercle(s_h, 5, "#ffeb3b", 6); c.cercle(s_p, 5, "#ffeb3b", 4)
                c.point(s_h, "", "#ffeb3b", 7, 26)
                c.cercle(ce_h, 2, ROUGE, 4); c.point(ce_h, "", ROUGE, 10, 26, forme="croix")
                c.cercle(cn_h, 2, ORANGE, 4); c.point(cn_h, "", ORANGE, 8, 26, forme="croix")
                tab.append((lettre, s_h, ce_h, cn_h, cibles(haut, PAS_ROM)[1]))
        x, y = c.px(*haut)
        c.point(haut, "", col, 16, 30, forme="carre")
        c.texte(x, y, lettre, 26, "white", True, halo=col, hw=0, ancre="mm")
        off = {"A": (-26, 20, "ra"), "B": (24, 30, "la"), "C": (-26, 26, "ra"), "D": (24, 34, "la")}[lettre]
        c.texte(x + off[0], y + off[1], f"{lettre} : {desc}", 32, col, True, "white", ancre=off[2])
    c.point(K7_VOISINE, "", "#ffffff", 7, 24)
    c.point(K7, "", ROUGE, 24, 40, forme="cible")
    x, y = c.px(*K7)
    c.texte(x - 34, y - 70, "K7 : jonction, plate-forme ≈ 12 × 8 m", 38, ROUGE, True, "white", ancre="ra")
    c.texte(x - 34, y - 24, "45.41856 N, 6.04873 E", 32, cf, True, halo, ancre="ra")
    # panneau
    c.couche()
    W, H = c.W, c.H
    x0 = W - 1080
    lignes = [
        ("Clairière K7 et options de fouille", "black", True, None),
        (("Fond : ombrage LiDAR HD IGN" if version == "ombrage" else "Fond : orthophoto IGN et ombrage LiDAR HD"), "#333333", False, None),
        ("-", None, False, None),
        ("K7 : la jonction des chemins (le 11e)", "black", False, ("cible", ROUGE, None)),
        ("roche candidate (marche LiDAR, haut)", "black", False, ("carre", "#1565c0", None)),
        ("marche du lit ≥ 2 m (hauteur LiDAR)", "black", False, ("triangle", "#ff9800", None)),
        ("souche : 10 pas N + 10 pas E, cherchée à 5 m", "black", False, ("cercle", "#ffeb3b", None)),
        ("   traits pleins : pas de 0,75 m ; pointillés : pas romain 1,48 m", "#444444", False, None),
        ("   deux cercles : départ du haut ou du pied de la marche", "#444444", False, None),
        ("coffre : 8 pas vers l'est (55 %), sonder à 2 m", "black", False, ("croix", ROUGE, None)),
        ("coffre : 8 pas vers le nord (25 %)", "black", False, ("croix", ORANGE, None)),
        ("anneau de dix stades depuis la porte", "black", False, ("zone", (239, 108, 0, 100), ORANGE)),
        ("itinéraire d'arrivée", "black", False, ("ligne", MAGENTA, None)),
        ("ruisseau (BD TOPO)", "black", False, ("ligne", BLEU, None)),
        ("-", None, False, None),
        ("Ordre de visite : A, B, C, puis D", "black", True, None),
        ("Parts si K7 est juste : A 1/3, B 1/3, C 1/4, D 1/8", "black", False, None),
        ("1. À K7 : plate-forme, 3 voies, ruisseau à 4 m ?", "black", False, None),
        ("2. Suivre le lit : la 1re marche > 2 m qui bloque", "black", False, None),
        ("   le passage (mur mouillé ; fendue ?) = la roche.", "black", False, None),
        ("   Une marche franchissable ne compte pas.", "black", False, None),
        ("3. Depuis le point bloqué : 10 pas N, 10 pas E.", "black", False, None),
        ("   Grosse souche à 5 m, où s'asseoir, d'où la roche", "black", False, None),
        ("   ne se voit plus. Sinon : pas romain. Sinon : rien.", "black", False, None),
        ("4. Côté est de la souche : 8 pas est, sonder 2 m,", "black", False, None),
        ("   30-40 cm. Rien : 8 pas nord depuis le côté nord.", "black", False, None),
        ("-", None, False, None),
        ("Pas de souche : ne pas creuser. Sans détecteur.", ROUGE, True, None),
        ("Reboucher. GPS sous futaie : ± 5 à 10 m ;", "black", False, None),
        ("se fier à la roche et à la souche, pas au point.", "black", False, None),
        ("-", None, False, None),
        ("Cibles, pas de 0,75 m, depuis le haut de la marche :", "black", True, None),
    ]
    for lettre, s_h, ce_h, cn_h, ce_r in tab:
        lignes.append((f"{lettre}  souche {s_h[0]:.5f}, {s_h[1]:.5f}", PRINC[lettre][3], True, None))
        lignes.append((f"    est {ce_h[0]:.5f}, {ce_h[1]:.5f}  nord {cn_h[0]:.5f}, {cn_h[1]:.5f}", "black", False, None))
    lignes += [("-", None, False, None), ("Préparée le 31 oct. 2026 — IGN, BD TOPO, LiDAR A51.", "#555555", False, None)]
    yb = c.panneau(x0, 40, 1040, lignes, 31)
    c.graduations(0.0005, 26, 4)
    c.echelle(50, W - 1250, H - 70, 32)
    c.nord(W - 1180, 150, 90)
    c.geopdf(f"E12_K7_clairiere_{version}", f"Exkalibur E12 - clairiere K7 et fouilles ({version})")


# ---------------------------------------------------------------------------------------------------------------
# Validations de terrain : points V1 à V19 de E12_K7_validations_terrain.md
P3, P2, P1 = "#d0021b", "#ef6c00", "#4a6fa5"
MUR_NE, ETANG, ROCHE_LD, BLOC = (45.43023, 6.03158), (45.42838, 6.03282), (45.42898, 6.03404), (45.41799, 6.04904)
RUE_COUDE = (45.42966, 6.03108)
VALID = [  # (numéro, point, priorité, texte court)
    ("V1", TOUR, P3, "tour : lever 8 h 55 au cap 128,6°, visée de K7"),
    ("V2", RUE_COUDE, P2, "coude de la rue du Rempart : même visée"),
    ("V3", PORTE, P3, "porte Rachestia ± 15 m : vestiges, seuil"),
    ("V4", DREYTAZ, P1, "porte Dreytaz : vestiges"),
    ("V5", MUR_NE, P2, "mur nord-est : un chemin de rempart ?"),
    ("V6", ETANG, P1, "étang, la Roche du lieu-dit"),
    ("V7", VARANGER, P1, "écart GPS / carte (aussi à la tour et à K7)"),
    ("V8", CROUPE, P1, "croupe : voit-on la tour ? le vallon de K7 ?"),
    ("V9", K1, P1, "K1 : clairière ou lisière ?"),
    ("V10", K7, P3, "K7 : 3 voies, plate-forme, âge, ruisseau, soleil"),
    ("V11", K7_VOISINE, P1, "jonction voisine à 24 m"),
    ("V12", FOURCHE, P2, "D : confluence perchée 2,7 m"),
    ("V13", tuple(MAR["A184"]["haut"]), P3, "A : double ressaut 6 m, aval"),
    ("V14", tuple(MAR["E135"]["haut"]), P3, "B : ressaut 3,6 m (+ 2,5 m avant, 6,9 m après)"),
    ("V15", tuple(MAR["P241"]["haut"]), P2, "C : cascade 14,7 m (+ marches de 2 m avant)"),
    ("V16", BLOC, P1, "bloc 2,2 m à 68 m de K7"),
]
CROIX_V20 = [(45.42834, 6.03780), (45.42922, 6.03674), (45.43078, 6.03481)]   # croix de chemin (OSM)

def marque(d, x, y, num, col, r=26, fs=26):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline="white", width=4)
    d.text((x, y), num, font=F(fs, True), fill="white", anchor="mm")

def encart(lat0, lat1, lon0, lon1, echelle, titre, souches=False):
    e = Carte(lat0, lat1, lon0, lon1, 19)
    ortho = e.tuiles(CA.ORTHO, 19); sh = e.tuiles(CA.OMBRE, 18)
    e.fond(ImageChops.multiply(ortho, Image.blend(Image.new("RGB", sh.size, "white"), sh, .3)))
    e.ruisseaux(BLEU, 6, "black")
    e.ligne(ROUTE, MAGENTA, 10, halo="white", hw=5)
    if souches:
        for lettre, (mid, *_r) in PRINC.items():
            s_h = cibles(tuple(MAR[mid]["haut"]), PAS)[0]
            e.cercle(s_h, 5, "#ffeb3b", 5)
            x, y = e.px(*s_h); e.texte(x + 30, y - 14, f"V17 souche {lettre}", 30, "#ffeb3b", True, "black")
        for mm in MARCHES:
            e.point(tuple(mm["haut"]), f"{mm['h']:.1f} m".replace(".", ","), "#ffd54f", 10, 26, 14, 2, forme="triangle", lcol="white", halo="black")
    e.couche()
    for num, p, col, txt in VALID:
        x, y = e.px(*p)
        if -40 < x < e.W + 40 and -40 < y < e.H + 40:
            marque(e.d, x, y, num, col, 30, 26)
            e.texte(x + 38, y - 18, txt, 30, "white", True, "black")
    for p in CROIX_V20:
        x, y = e.px(*p)
        if 0 < x < e.W and 0 < y < e.H:
            marque(e.d, x, y, "V20", P2, 30, 22)
            e.texte(x + 38, y - 18, "croix : station numérotée ?", 30, "white", True, "black")
    e.couche()
    im = e.base.convert("RGB")
    im = im.resize((int(im.width * echelle), int(im.height * echelle)), Image.Resampling.LANCZOS)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, im.width - 1, 64], fill="white")
    d.text((16, 12), titre, font=F(36, True), fill="black")
    d.rectangle([0, 0, im.width - 1, im.height - 1], outline="black", width=6)
    return im

def validations():
    c = Carte(45.4166, 45.4313, 6.0235, 6.0540, 18)
    sh = c.tuiles(CA.OMBRE, 18); pl = c.tuiles(CA.PLAN, 18)
    c.fond(Image.blend(sh, ImageChops.multiply(sh, pl), .6))
    c.masque(c.anneau(echantillons_porte(), 55, 155, PORTE), (239, 108, 0, 55))
    c.ruisseaux(BLEU, 5, "white")
    c.couche()
    c.ligne(ROUTE, MAGENTA, 11, halo="white", hw=8)
    for num, p, col, txt in VALID:
        x, y = c.px(*p)
        marque(c.d, x, y, num, col, 24, 24)
        if num in ("V7", "V8", "V9", "V10", "V1", "V3"):
            c.texte(x + 32, y - 20, txt, 34, col, True, "white")
    for p in CROIX_V20:
        x, y = c.px(*p); marque(c.d, x, y, "V20", P2, 24, 20)
    c.couche()
    W, H = c.W, c.H
    village = encart(45.42800, 45.43080, 6.02985, 6.03450, 0.62, "Médaillon 1 (non géoréférencé) : rempart, portes, étang")
    clair = encart(45.41640, 45.41980, 6.04650, 6.05140, 0.52, "Médaillon 2 (non géoréférencé) : K7, roches, souches", souches=True)
    c.base.alpha_composite(village.convert("RGBA"), (30, 30))
    c.base.alpha_composite(clair.convert("RGBA"), (30, H - clair.height - 30))
    lignes = [("Énigme 12 — validations de terrain du 1er novembre", "black", True, None),
              ("Liste détaillée : E12_K7_validations_terrain.pdf", "#333333", False, None),
              ("-", None, False, None),
              ("priorité 1 : essentiel", "black", True, ("rond", P3, None)), ("priorité 2 : utile", "black", True, ("rond", P2, None)),
              ("priorité 3 : si le temps le permet", "black", True, ("rond", P1, None)), ("-", None, False, None)]
    for num, p, col, txt in VALID:
        lignes.append((f"{num}  {txt}", "black", False, ("rond", col, None)))
    lignes += [("V17  souche à 10 pas N + 10 pas E de chaque roche qui bloque", "black", False, ("cercle", "#c9a800", None)),
               ("V18  croix, gravure, marque près des roches et des souches", "black", False, None),
               ("V19  panneaux ONF, forêt communale, propriété privée", "black", False, None),
               ("V20  croix du village : stations d'un chemin de croix ?", "black", False, ("rond", P2, None)),
               ("-", None, False, None),
               ("itinéraire à pied (2,2 km, + 294 m)", "black", False, ("ligne", MAGENTA, None)),
               ("anneau de dix stades depuis la porte", "black", False, ("zone", (239, 108, 0, 100), ORANGE)),
               ("-", None, False, None),
               ("Ordre conseillé : V1-V2 au lever (8 h 40-9 h 20), V3-V6,", "black", False, None),
               ("le trajet (V7-V9), K7 (V10-V12), les roches (V13-V16),", "black", False, None),
               ("les souches (V17-V18). Négatifs à noter aussi.", "black", False, None),
               ("Chasse possible (dimanche de la Toussaint) : gilet orange.", P3, True, None),
               ("Coucher du soleil vers 17 h 20. GPS sous futaie : ± 5-10 m.", "black", False, None)]
    yb = c.panneau(W - 1560, 40, 1520, lignes, 34)
    c.graduations(0.005, 30, 3)
    c.echelle(500, W - 90 - c.m(500), H - 70, 36)
    c.nord(W - 120, yb + 130, 110)
    c.geopdf("E12_K7_validations", "Exkalibur E12 - validations de terrain")


# ---------------------------------------------------------------------------------------------------------------
def reperes():
    wpt = [("Tour d'Avalon (départ)", TOUR), ("Porte Rachestia (3e) ±15 m", PORTE), ("Porte Rachestia variante (départ chemin ouest)", PORTE_A),
           ("Porte Dreytaz ±10 m", DREYTAZ), ("Route de Varanger (entrée des pistes)", VARANGER), ("Croupe qui cache K7", CROUPE),
           ("K7 clairière (11e)", K7), ("Jonction voisine de K7", K7_VOISINE), ("Fourche", FOURCHE)]
    for lettre, (mid, desc, part, col) in PRINC.items():
        haut = tuple(MAR[mid]["haut"]); s, ce, cn = cibles(haut, PAS)
        wpt += [(f"Roche {lettre} : {desc}", haut), (f"Souche {lettre} (pas 0,75 m)", s), (f"Coffre {lettre} 8 pas est", ce), (f"Coffre {lettre} 8 pas nord", cn)]
        s2, ce2, cn2 = cibles(haut, PAS_ROM)
        wpt += [(f"Souche {lettre} (pas romain)", s2), (f"Coffre {lettre} 8 pas est (pas romain)", ce2)]
    for mm in MARCHES:
        wpt.append((f"Marche {mm['id']} {mm['h']:.1f} m".replace(".", ","), tuple(mm["haut"])))
    wpt += [(f"V20 croix de chemin {i + 1}", p) for i, p in enumerate(CROIX_V20)]
    wpt += [(f"{num} {txt}", p) for num, p, col, txt in VALID]
    gpx = ['<?xml version="1.0" encoding="UTF-8"?>', '<gpx version="1.1" creator="exkalibur_fable" xmlns="http://www.topografix.com/GPX/1/1">']
    gpx += [f'<wpt lat="{p[0]:.6f}" lon="{p[1]:.6f}"><name>{n}</name></wpt>' for n, p in wpt]
    gpx += ['<trk><name>Tour d\'Avalon → K7</name><trkseg>'] + [f'<trkpt lat="{p[0]:.6f}" lon="{p[1]:.6f}"><ele>{z:.0f}</ele></trkpt>' for p, z in zip(ROUTE, ITI["alt_m"])] + ['</trkseg></trk></gpx>']
    open(os.path.join(OUT, "E12_K7_reperes.gpx"), "w", encoding="utf-8").write("\n".join(gpx))
    kml = ['<?xml version="1.0" encoding="UTF-8"?>', '<kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>Exkalibur E12 - K7</name>']
    kml += [f'<Placemark><name>{n}</name><Point><coordinates>{p[1]:.6f},{p[0]:.6f},0</coordinates></Point></Placemark>' for n, p in wpt]
    kml += ['<Placemark><name>Itinéraire tour → K7</name><LineString><coordinates>' + " ".join(f"{p[1]:.6f},{p[0]:.6f},0" for p in ROUTE) + '</coordinates></LineString></Placemark>', '</Document></kml>']
    open(os.path.join(OUT, "E12_K7_reperes.kml"), "w", encoding="utf-8").write("\n".join(kml))
    print("repères", len(wpt))


if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "apercus"), exist_ok=True)
    taches = sys.argv[1:] or ["ensemble_ombrage", "ensemble_satellite", "clairiere_ombrage", "clairiere_satellite", "reperes"]
    for t in taches:
        if t.startswith("ensemble_"):
            ensemble(t.split("_")[1])
        elif t.startswith("clairiere_"):
            clairiere(t.split("_")[1])
        else:
            globals()[t]()
