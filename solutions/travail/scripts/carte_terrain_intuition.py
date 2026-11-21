#!/usr/bin/env python3
"""Génère le fichier KML/GPX des cibles de la solution E12 révisée (Triangle Méta d'Avalon, 11 nov. 2026)
ainsi que deux cartes PDF géoréférencées (GeoPDF ISO 32000 pour Avenza Maps) :
  - solutions/carte_terrain/E12_intuition_cibles.kml
  - solutions/carte_terrain/E12_intuition_cibles.gpx
  - solutions/carte_terrain/E12_intuition_terrain_plan_ombrage.pdf
  - solutions/carte_terrain/E12_intuition_terrain_satellite.pdf
"""
import csv, gzip, io, json, math, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageChops, ImageDraw
from shapely.geometry import shape

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import carte_avenza_e12 as CA
from carte_terrain_k7 import Carte, dep, cibles, PAS, PAS_ROM

RAC = os.path.abspath(os.path.join(ICI, "..", "..", ".."))
DON = os.path.join(RAC, "e12_lab", "donnees")
OUT = os.path.join(RAC, "solutions", "carte_terrain")
F = CA.F

def _fast_get(u):
    for k in range(3):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (exkalibur-doc)"})
            return Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=15).read())).convert("RGB")
        except Exception:
            time.sleep(0.5 * (k + 1))
    return Image.new("RGB", (256, 256), (240, 240, 240))

def _fast_mosaic(src, z, x0, y0, x1, y1, size):
    c0, r0, c1, r1 = int(x0 // 256), int(y0 // 256), int(x1 // 256), int(y1 // 256)
    im = Image.new("RGB", (256 * (c1 - c0 + 1), 256 * (r1 - r0 + 1)))
    coords = [(r, c) for r in range(r0, r1 + 1) for c in range(c0, c1 + 1)]
    with ThreadPoolExecutor(max_workers=12) as ex:
        tiles = list(ex.map(lambda rc: _fast_get(src(z, rc[1], rc[0])), coords))
    for (r, c), tile in zip(coords, tiles):
        im.paste(tile, (256 * (c - c0), 256 * (r - r0)))
    box = (x0 - 256 * c0, y0 - 256 * r0, x1 - 256 * c0, y1 - 256 * r0)
    return im.resize(size, Image.LANCZOS, box=box)

CA.mosaic = _fast_mosaic

# --- Points clés du Triangle Méta d'Avalon ---
TOUR = (45.428890, 6.031020)
RUE_REMPART = (45.429657, 6.031076)
RACHESTIA = (45.429282, 6.030712)
DREYTAZ = (45.429870, 6.032390)
BAYARD = (45.423410, 6.018570)
STATUE_BAY = (45.433190, 6.023980)
EGLISE_SM = (45.428410, 6.037920)

# Cible 1 (Le 11e du Triangle Méta : Clairière K1 & Ruisseau de Rebouchet à 1 850 m plein Est de Bayard)
K1 = (45.423370, 6.041660)
REB_K1 = (45.423800, 6.042300)
REB_1845 = (45.424020, 6.042570)
M2_ROCHE = (45.424960, 6.040750)
M1_ROCHE = (45.423970, 6.041810)
M4_ROCHE = (45.422880, 6.044690)
SOUCHE_LIDAR_M4 = (45.422930, 6.044810)
REB_B2680 = (45.425920, 6.039800)
REB_B2583 = (45.427100, 6.037100)

# Cible 2 (Au pied immédiat de la Tour : Le Vivier & Chemin de la Scierie — « Le Chêne, la Roche et le Vivier »)
VIVIER_O = (45.428760, 6.034350)
VIVIER_N = (45.429160, 6.033610)
CARR_VIVIER = (45.428130, 6.033200)
SCIERIE_REB = (45.425840, 6.034760)

def generer_kml_gpx():
    os.makedirs(OUT, exist_ok=True)
    s_m2, ce_m2, cn_m2 = cibles(M2_ROCHE, PAS)
    s_m2_rom, ce_m2_rom, cn_m2_rom = cibles(M2_ROCHE, PAS_ROM)
    s_m1, ce_m1, cn_m1 = cibles(M1_ROCHE, PAS)
    _, ce_m4, cn_m4 = cibles(M4_ROCHE, PAS)
    ce_m4_lidar = dep(SOUCHE_LIDAR_M4, 90, 8 * PAS)
    cn_m4_lidar = dep(SOUCHE_LIDAR_M4, 0, 8 * PAS)

    groupes = [
        ("0. Les 3 Pôles du Triangle Méta d'Avalon", "ff0086b8", [
            ("Sommet (Départ E12) : Tour d'Avalon (chemin de rempart)", TOUR, "Point de départ précis d'E12 (terrasse crénelée, alt. 409 m). Sommet du Triangle Méta : voit le Château Bayard au couchant (236,5°, 1 125 m, photo 143206382) et la clairière K1 au levant (126,5°, 1 060 m, photo 143121870)."),
            ("Rue du Rempart (coude)", RUE_REMPART, "Voie publique longeant le pied nord de la motte d'Avalon."),
            ("Porte Rachestia (1266, ouest, ±15 m)", RACHESTIA, "Porte occidentale de l'enceinte médiévale d'Avalon."),
            ("Porte Dreytaz (1266, est, ±10 m)", DREYTAZ, "Porte orientale de l'enceinte médiévale d'Avalon."),
            ("Le 3e (Pôle Ouest, couchant) : Château Bayard (« 3 » sur Enl. 11)", BAYARD, "Maison natale du narrateur (Bayard) et château au couchant marqué « 3 » sur l'Enluminure 11 (pierre = pas d'écharde, FAQ07-068). À 1 125 m OSO (236,5°) de la Tour."),
            ("Le 11e (Pôle Est, levant) : Clairière K1", K1, "Unique jonction de la zone située à 10 stades romains (1 802–1 852 m) PLEIN EST (90°) du Château Bayard (le 3e) ET sur la droite Méta E3 (Tintagel) -> E11 (Tour d'Avalon) à 126,5° (1 060 m de la Tour). Seule vraie clairière ouverte visible de la Tour et du ciel."),
            ("Le 11e (Eau) : Ruisseau de Rebouchet face à K1 (1 852,5 m = 10 stades)", REB_K1, "Point où le sentier de K1 rejoint le Ruisseau de Rebouchet : à 1 852,5 m (+0,13 % de 10 stades romains) plein Est (88,7°) du Château Bayard."),
        ]),
        ("1. CIBLE 1 — Roches, Souches & Fouilles autour de K1 (Ruisseau de Rebouchet)", "ff2b39c0", [
            ("C1A — Roche M2 (aval « à senestre », chute 3,8 m)", M2_ROCHE, "En arrivant de K1 face au ruisseau, la gauche (« à senestre ») est l'aval : M2 est une marche rocheuse franche de 3,8 m qui barre le lit à 150 m en aval, à 134 m du bâti."),
            ("C1A — Souche M2 (pas 0,75 m : 7,5 m N + 7,5 m E)", s_m2, "Position attendue de la souche depuis M2 (pas de 0,75 m)."),
            ("C1A — Coffre M2 (8 pas NORD = I)", cn_m2, "Fouille 6 m plein Nord depuis la souche M2 (après avoir traversé la souche)."),
            ("C1A — Coffre M2 (8 pas EST = III)", ce_m2, "Fouille 6 m plein Est depuis la souche M2 (après avoir traversé la souche)."),
            ("C1A — Souche M2 (pas romain 1,48 m)", s_m2_rom, "Variante au pas romain (14,8 m N + 14,8 m E depuis M2)."),
            ("C1A — Rive communale B 2680 (Commune de Saint-Maximin, aval de M2)", REB_B2680, "Parcelle communale B 2680 / B 2362 juste en aval de M2 sur le Ruisseau de Rebouchet (pente douce, alt. 431 m)."),
            ("C1B — Roche M4 (amont, chute 2,8 m, à 150 m du bâti)", M4_ROCHE, "Marche rocheuse franche de 2,8 m en amont, seul ressaut de l'étude LiDAR possédant un objet compact de taille souche (1,4 m x 1,0 m) au NE."),
            ("C1B — Souche LiDAR M4 (objet 1,4 m x 1,0 m)", SOUCHE_LIDAR_M4, "Objet solide détecté au LiDAR à 5,2 m N et 9,5 m E du ressaut M4."),
            ("C1B — Coffre M4 (8 pas NORD = I depuis souche LiDAR)", cn_m4_lidar, "Fouille 6 m plein Nord depuis la souche LiDAR de M4."),
            ("C1B — Coffre M4 (8 pas EST = III depuis souche LiDAR)", ce_m4_lidar, "Fouille 6 m plein Est depuis la souche LiDAR de M4."),
            ("C1C — Roche M1 (chute 4,3 m face à K1)", M1_ROCHE, "Chute de 4,3 m au débouché direct du sentier de K1 sur le ruisseau."),
            ("C1C — Souche M1 (pas 0,75 m)", s_m1, "7,5 m N + 7,5 m E depuis M1."),
            ("C1C — Coffre M1 (8 pas NORD = I)", cn_m1, "6 m plein Nord depuis la souche M1."),
            ("C1C — Coffre M1 (8 pas EST = III)", ce_m1, "6 m plein Est depuis la souche M1."),
        ]),
        ("2. CIBLE 2 — Au pied de la Tour : Le Vivier & Chemin de la Scierie (Enl. 9)", "ff347e1e", [
            ("C2-A : Sentier du Vivier (marches en rondins de bois)", VIVIER_O, "Marches en rondins de bois menant à l'Étang du Vivier (photo 142326004, écharde possible pieds nus, FAQ07-068). À 260 m de la Tour."),
            ("C2-B : Étang d'Avalon (Le Vivier, parcelle communale B 1969)", VIVIER_N, "Lieu-dit cadastral « Le Chêne, la Roche et le Vivier » réunissant les trois motifs du 1er plan de l'Enluminure 9."),
            ("C2-C : Carrefour Route du Vivier / Chemin de la Scierie (B 1315)", CARR_VIVIER, "Parcelle communale B 1315 à 190 m de la Tour (« très proches » du chemin de rempart, FAQ06-025)."),
            ("C2-D : Jonction Chemin de la Scierie / Ruisseau de Rebouchet", SCIERIE_REB, "Franchissement du Ruisseau de Rebouchet au bout du Chemin de la Scierie (447 m SE de la Tour, visible)."),
            ("C2-E : Ruisseau de Rebouchet — Parcelle communale B 2583", REB_B2583, "Tronçon public communal du Rebouchet à 515 m de la Tour."),
        ]),
    ]

    kml = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<kml xmlns="http://www.opengis.net/kml/2.2"><Document>',
        '<name>Exkalibur E12 - Triangle Méta d\'Avalon (11 nov. 2026)</name>',
        '<description>Solution Méta E12 (100 % jouable sur Google MyMaps) : Triangle d\'Avalon entre la Tour d\'Avalon (Départ), le Château Bayard (le 3e, à l\'Ouest au couchant) et la Clairière K1 / Ruisseau de Rebouchet (le 11e, à 10 stades = 1 850 m plein Est de Bayard et sur la droite Méta E3 Tintagel -> E11 Avalon à 126,5°).</description>',
    ]
    all_wpts = []
    for gname, kcol, pts in groupes:
        kml.append(f'<Folder><name>{gname}</name>')
        for nom, (lat, lon), desc in pts:
            all_wpts.append((nom, (lat, lon), desc))
            kml.append(
                f'<Placemark><name>{nom}</name>'
                f'<description>{desc}</description>'
                f'<Style><IconStyle><color>{kcol}</color></IconStyle></Style>'
                f'<Point><coordinates>{lon:.6f},{lat:.6f},0</coordinates></Point></Placemark>'
            )
        kml.append('</Folder>')

    arc_iso = [dep(TOUR, a, 1085) for a in range(110, 251, 2)]
    lignes_kml = [
        ("Base 10 stades romains (1 850 m plein Est, 90°) : Château Bayard (3e) -> K1 / Rebouchet (11e)", "ff2b39c0", [BAYARD, REB_K1]),
        ("Côté Ouest (Arrivée E11, 236,5°, 1 125 m, couchant) : Tour d'Avalon -> Château Bayard (3e)", "ff111111", [TOUR, BAYARD]),
        ("Côté Est (Droite Méta E3 Tintagel -> E11 Avalon, 126,5°, 1 060 m, levant) : Tour d'Avalon -> K1 (11e)", "ff9c4e1f", [TOUR, K1]),
        ("Arc isocèle / trigone (R = 1 085 m autour de la Tour d'Avalon, corde 1 850 m)", "ff0086b8", arc_iso),
    ]
    kml.append('<Folder><name>3. Le Triangle Méta d\'Avalon (Tracés)</name>')
    for lnom, lcol, lpts in lignes_kml:
        coords = " ".join(f"{lo:.6f},{la:.6f},0" for la, lo in lpts)
        kml.append(
            f'<Placemark><name>{lnom}</name>'
            f'<Style><LineStyle><color>{lcol}</color><width>4</width></LineStyle></Style>'
            f'<LineString><coordinates>{coords}</coordinates></LineString></Placemark>'
        )
    kml.append('</Folder></Document></kml>')

    kml_path = os.path.join(OUT, "E12_intuition_cibles.kml")
    open(kml_path, "w", encoding="utf-8").write("\n".join(kml))

    gpx = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<gpx version="1.1" creator="exkalibur_fable" xmlns="http://www.topografix.com/GPX/1/1">',
    ]
    for nom, (lat, lon), desc in all_wpts:
        gpx.append(f'<wpt lat="{lat:.6f}" lon="{lon:.6f}"><name>{nom}</name><desc>{desc}</desc></wpt>')
    for lnom, _, lpts in lignes_kml:
        gpx.append(f'<trk><name>{lnom}</name><trkseg>' + "".join(f'<trkpt lat="{la:.6f}" lon="{lo:.6f}"/>' for la, lo in lpts) + '</trkseg></trk>')
    gpx.append('</gpx>')
    gpx_path = os.path.join(OUT, "E12_intuition_cibles.gpx")
    open(gpx_path, "w", encoding="utf-8").write("\n".join(gpx))
    print(f"KML/GPX écrits : {len(all_wpts)} points -> {kml_path}")


def charger_parcelles_publiques(bbox):
    lat0, lat1, lon0, lon1 = bbox
    pm = {}
    for r in csv.DictReader(open(os.path.join(DON, "terrain", "proprietaires_personnes_morales_426_314.csv"), encoding="utf-8"), delimiter=";"):
        pm.setdefault(r["parcelle"], r["denomination"])
    polys = []
    for fn in ("parcelles_38426.json.gz", "parcelles_38314.json.gz"):
        raw = gzip.decompress(open(os.path.join(DON, "terrain", fn), "rb").read())
        for f in json.loads(raw)["features"]:
            pid = f["properties"]["id"]
            den = pm.get(pid, "")
            if any(k in den for k in ("COMMUNE", "COMMUNAUTE", "DEPARTEMENT", "ETAT", "OFFICE", "CONSERVATOIRE")):
                g = shape(f["geometry"])
                minx, miny, maxx, maxy = g.bounds
                if maxx >= lon0 and minx <= lon1 and maxy >= lat0 and miny <= lat1:
                    polys.append((g, pid, den))
    return polys


def dessiner_parcelles_publiques(c, polys):
    c.couche()
    ov = Image.new("RGBA", (c.W, c.H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for g, pid, den in polys:
        geoms = [g] if g.geom_type == "Polygon" else list(g.geoms)
        for poly in geoms:
            pts = [c.px(la, lo) for lo, la in poly.exterior.coords]
            od.polygon(pts, fill=(46, 160, 67, 58), outline=(30, 120, 45, 185))
    c.base = Image.alpha_composite(c.base, ov)
    c.couche()


def carte_geopdf(version="plan_ombrage"):
    bbox = (45.4205, 45.4322, 6.0165, 6.0468)
    z = 17
    c = Carte(*bbox, z)
    if version == "plan_ombrage":
        sh = c.tuiles(CA.OMBRE, z)
        pl = c.tuiles(CA.PLAN, z)
        c.fond(Image.blend(sh, ImageChops.multiply(sh, pl), 0.62))
        cf, halo = "#111111", "white"
        nom_pdf = "E12_intuition_terrain_plan_ombrage"
    else:
        ortho = c.tuiles(CA.ORTHO, z)
        sh = c.tuiles(CA.OMBRE, z)
        c.fond(ImageChops.multiply(ortho, Image.blend(Image.new("RGB", sh.size, "white"), sh, 0.32)))
        cf, halo = "white", "black"
        nom_pdf = "E12_intuition_terrain_satellite"

    # 1. Parcelles publiques en vert translucide
    polys = charger_parcelles_publiques(bbox)
    dessiner_parcelles_publiques(c, polys)

    # 2. Arc isocèle / trigone (R ≈ 1 085 m autour de la Tour d'Avalon)
    c.arc(TOUR, 1085, 115, 245, "#b8860b", 4, dash=(14, 10))

    # 3. Cours d'eau et chemins
    c.ruisseaux("#0088ff", 4, halo)
    c.chemins("#333333" if version == "plan_ombrage" else "#ffd54f", halo, w=3)

    # 4. Le Triangle Méta d'Avalon
    c.couche()
    c.ligne([BAYARD, TOUR], "#111111", 6, halo="white", hw=4)
    p_nw = dep(TOUR, 126.4 - 180, 500)
    c.ligne([p_nw, TOUR], "#1e6fd9", 5, dash=(16, 10), halo="white", hw=3)
    c.ligne([TOUR, K1], "#1e6fd9", 7, halo="white", hw=4)
    c.ligne([BAYARD, REB_K1], "#d0021b", 8, halo="white", hw=5)

    # 5. Cercles de 150 m autour du ravin de K1 et du Vivier
    c.cercle(REB_K1, 160, "#d0021b", w=4, dash=(12, 8))
    c.cercle(CARR_VIVIER, 150, "#2e7d32", w=4, dash=(12, 8))

    # 6. Points et étiquettes
    c.point(TOUR, "TOUR D'AVALON (Départ)", "#b8860b", 13, 24, -270, 16, forme="etoile", gras=True, halo=halo, lcol="#ffd700" if version=="satellite" else "#8a5a00")
    c.point(RUE_REMPART, "Rue du Rempart", "#ef6c00", 7, 19, -180, -28, gras=True, halo=halo, lcol=cf)
    c.point(RACHESTIA, "Porte Rachestia (O)", "#ef6c00", 7, 18, -210, -14, gras=False, halo=halo, lcol=cf)
    c.point(DREYTAZ, "Porte Dreytaz (E)", "#ef6c00", 7, 18, 12, -22, gras=False, halo=halo, lcol=cf)

    c.point(BAYARD, "LE 3e : CHÂTEAU BAYARD (« 3 » Enl. 11)", "#111111", 12, 23, 16, -34, forme="carre", gras=True, halo="white", lcol="#111111" if version=="plan_ombrage" else "#ffd54f")
    c.point(EGLISE_SM, "Église St-Maximin", "#444444", 7, 19, 14, -22, gras=True, halo=halo, lcol=cf)

    # Cible 1 : K1 & Ruisseau de Rebouchet (M2, M1, M4, B2680)
    c.point(K1, "LE 11e (CIBLE 1) : CLAIRIÈRE K1 (126,5° de la Tour)", "#d0021b", 13, 22, -520, 18, forme="cible", gras=True, halo="white", lcol="#d0021b")
    c.point(REB_K1, "Ruisseau K1 (1 852,5 m = 10 stades plein Est de Bayard)", "#1e6fd9", 11, 20, -560, -30, forme="rond", gras=True, halo="white", lcol="#0d47a1" if version=="plan_ombrage" else "#90caf9")
    c.point(M2_ROCHE, "C1A : Roche M2 (aval 3,8 m, à senestre)", "#6a1b9a", 11, 20, -420, -22, forme="triangle", gras=True, halo="white", lcol="#6a1b9a" if version=="plan_ombrage" else "#ce93d8")
    c.point(M1_ROCHE, "C1C : Roche M1 (4,3 m)", "#6a1b9a", 9, 18, 16, -12, forme="triangle", gras=False, halo=halo, lcol=cf)
    c.point(M4_ROCHE, "C1B : Roche M4 (2,8 m + souche LiDAR)", "#6a1b9a", 11, 20, -420, 18, forme="triangle", gras=True, halo="white", lcol="#6a1b9a" if version=="plan_ombrage" else "#ce93d8")
    c.point(REB_B2680, "Rive communale B 2680 (aval M2)", "#2e7d32", 10, 19, -330, -22, forme="rond", gras=True, halo=halo, lcol="#1b5e20" if version=="plan_ombrage" else "#a5d6a7")

    # Cible 2 : Le Vivier & Chemin de la Scierie
    c.point(VIVIER_O, "C2-A : Sentier rondins bois (Vivier O)", "#2e7d32", 9, 19, 14, -10, forme="rond", gras=True, halo=halo, lcol="#1b5e20" if version=="plan_ombrage" else "#a5d6a7")
    c.point(VIVIER_N, "C2-B : Le Chêne, la Roche et le Vivier (B 1969)", "#2e7d32", 9, 19, 14, -26, forme="rond", gras=True, halo=halo, lcol="#1b5e20" if version=="plan_ombrage" else "#a5d6a7")
    c.point(CARR_VIVIER, "C2-C : Carrefour Vivier / Scierie (B 1315)", "#2e7d32", 10, 19, -350, 24, forme="cible", gras=True, halo=halo, lcol="#1b5e20" if version=="plan_ombrage" else "#a5d6a7")
    c.point(SCIERIE_REB, "C2-D : Pont Chemin de la Scierie / Rebouchet", "#2e7d32", 10, 19, -430, 16, forme="rond", gras=True, halo=halo, lcol="#1b5e20" if version=="plan_ombrage" else "#a5d6a7")

    # Textes sur les 3 côtés du Triangle Méta
    xm_base, ym_base = c.px(*dep(BAYARD, 89.5, 920))
    c.texte(xm_base - 320, ym_base - 30, "10 STADES ROMAINS (1 850 m) PLEIN EST (90°) : 3e (Bayard) → 11e (K1 / Rebouchet)", 21, "#d0021b", True, "white")

    xm_est, ym_est = c.px(*dep(TOUR, 126.4, 520))
    c.texte(xm_est + 18, ym_est - 22, "Droite Méta E3 (Tintagel) → E11 (Avalon) : 126,5° (1 060 m)", 20, "#1e6fd9", True, "white")

    xm_ouest, ym_ouest = c.px(*dep(BAYARD, 56.5, 560))
    c.texte(xm_ouest - 260, ym_ouest - 26, "Arrivée E11 (236,5°, 1 125 m)", 20, "#111111" if version=="plan_ombrage" else "#ffd54f", True, halo)

    # Graduations AVANT le panneau
    c.graduations(0.005, 19, 3)

    # 7. Panneau de légende et d'instructions terrain en haut à gauche
    lignes = [
        ("EXKALIBUR E12 — CARTE DE TERRAIN GÉORÉFÉRENCÉE (TRIANGLE MÉTA D'AVALON)", "black", True, None),
        ("Sommet (Départ) : Tour d'Avalon & Rue du Rempart (45.42889 N, 6.03102 E)", "#8a5a00", True, ("etoile", "#b8860b", None)),
        ("Le 3e (Ouest, couchant, 1 125 m) : Château Bayard (« 3 » d'Enl. 11, pierre = sans écharde)", "#111111", True, ("carre", "#111111", None)),
        ("Le 11e (Est, levant, 1 060 m, 126,5°) : Clairière K1 & Rebouchet (1 850 m plein Est de Bayard)", "#d0021b", True, ("cible", "#d0021b", None)),
        ("Roches candidates autour de K1 : M2 (aval 3,8 m, à senestre), M4 (amont 2,8 m + souche), M1", "#6a1b9a", True, ("triangle", "#6a1b9a", None)),
        ("Parcelles publiques (Commune de St-Maximin : Vivier B 1969, Rebouchet B 2680)", "#1b5e20", True, ("zone", (46, 160, 67, 110), "#1b5e20")),
        ("-", "black", False, None),
        ("Protocole sur le terrain (à partir de la clairière K1 / Rebouchet) :", "black", True, None),
        ("1. Suivre à senestre (gauche = aval vers M2/B2680, ou ravin amont vers M4) jusqu'à la grande roche", "#222222", False, None),
        ("2. Compter 10 pas plein Nord (7,5 m, ou 14,8 m pas romain) puis 10 pas plein Est → Souche", "#222222", False, None),
        ("3. « Traverser l'arbre » (se placer de l'autre côté de la souche, FAQ03-027 & 06-226)", "#d0021b", True, None),
        ("4. Compter 8 pas (6 m, ou 11,8 m) vers le NORD (I) ou vers l'EST (III) → Sonder à 40 cm", "#1e6fd9", True, None),
    ]
    c.panneau(40, 42, 1120, lignes, 19)
    c.echelle(500, c.W - 60 - c.m(500), c.H - 45, 22)
    c.nord(c.W - 75, 95, 65)
    c.geopdf(nom_pdf, f"Exkalibur E12 - Triangle Meta ({version})")


if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "apercus"), exist_ok=True)
    generer_kml_gpx()
    carte_geopdf("plan_ombrage")
    carte_geopdf("satellite")


def clairiere_k1_geopdf(version="satellite"):
    # Zoom 19 (0.21 m/px) centré sur la clairière K1 et tout le ravin du Ruisseau de Rebouchet (de M4 en amont à B2680/M5 en aval)
    bbox = (45.42210, 45.42645, 6.03860, 6.04820)
    z = 19
    c = Carte(*bbox, z)
    if version == "ombrage":
        sh = c.tuiles(CA.OMBRE, 18)
        pl = c.tuiles(CA.PLAN, 18)
        c.fond(Image.blend(sh, ImageChops.multiply(sh, pl), 0.55))
        cf, halo, cch = "#111111", "white", "#333333"
        nom_pdf = "E12_intuition_clairiere_K1_ombrage"
    else:
        ortho = c.tuiles(CA.ORTHO, 19)
        sh = c.tuiles(CA.OMBRE, 18)
        c.fond(ImageChops.multiply(ortho, Image.blend(Image.new("RGB", sh.size, "white"), sh, 0.28)))
        cf, halo, cch = "white", "black", "#ffd54f"
        nom_pdf = "E12_intuition_clairiere_K1_satellite"

    # 1. Parcelles publiques communales (B 2680, B 2362) en vert translucide
    polys = charger_parcelles_publiques(bbox)
    dessiner_parcelles_publiques(c, polys)

    # 2. Anneau de 10 stades romains (1 850 m ± 1 % = 1 831,5 à 1 868,5 m) depuis le Château Bayard (le 3e)
    c.arc(BAYARD, 1831.5, 80, 96, "#ef6c00", 5, dash=(18, 10))
    c.arc(BAYARD, 1868.5, 80, 96, "#ef6c00", 5, dash=(18, 10))
    # Axe 90° plein Est depuis le Château Bayard -> Ruisseau de K1 (1 852,5 m)
    p_bay_w = dep(REB_K1, 268.7, 450)
    c.ligne([p_bay_w, REB_K1], "#d0021b", 8, halo="white", hw=5)
    xb, yb = c.px(45.42374, 6.03910)
    c.texte(xb, yb - 24, "Axe PLEIN EST (90°) depuis Château Bayard (3e) : 10 stades = 1 850 m", 26, "#d0021b", True, "white", ancre="la")

    # 3. Rayon Méta E3 (Tintagel) -> E11 (Tour d'Avalon) prolongé à 126,5° jusqu'à K1 (1 060 m de la Tour)
    p_tour_nw = dep(K1, 126.5 - 180, 480)
    c.ligne([p_tour_nw, K1], "#1e6fd9", 8, dash=(20, 12), halo="white", hw=5)
    xt, yt = c.px(45.42470, 6.03910)
    c.texte(xt, yt - 26, "Droite Méta E3 (Tintagel) → E11 (Avalon) : 126,5° (1 060 m)", 26, "#1e6fd9", True, "white", ancre="la")

    # 4. Chemins et Ruisseau de Rebouchet
    c.chemins(cch, halo, w=5)
    c.ruisseaux("#0088ff", 8, halo)

    # Sentier de liaison K1 -> Ruisseau (64 m)
    c.ligne([K1, REB_K1], "#ffeb3b", 7, dash=(12, 8), halo="black", hw=4)

    # Flèches de sens du courant (coule du SE vers le NO)
    for a, b in (((45.42320, 6.04450), (45.42350, 6.04415)), ((45.42430, 6.04130), (45.42465, 6.04095)), ((45.42545, 6.04015), (45.42575, 6.03965))):
        c.fleche(a, b, "#0088ff", 6, 26, halo)

    # Flèches « à senestre » depuis le débouché du sentier de K1 sur le ruisseau
    c.fleche(dep(REB_K1, 315, 10), dep(REB_K1, 315, 75), "#00e5ff", 7, 28, "black")
    xs1, ys1 = c.px(*dep(REB_K1, 315, 80))
    c.texte(xs1 - 15, ys1 + 10, "Face à l'eau depuis K1 : « à senestre » (gauche) = AVAL (M1, M2, B 2680)", 26, "#00e5ff", True, "black", ancre="ra")

    c.fleche(dep(REB_K1, 130, 10), dep(REB_K1, 130, 75), "#76ff03", 7, 28, "black")
    xs2, ys2 = c.px(*dep(REB_K1, 130, 80))
    c.texte(xs2 + 15, ys2 + 12, "Amont du ravin : vers M3 et M4 (souche LiDAR)", 26, "#76ff03", True, "black", ancre="la")

    # 5. Roches candidates du ravin de K1, cercles de souche (10N + 10E) et croix de coffre (8N = I et 8E = III)
    c.couche()
    ROCHES_K1 = [
        ("A", M2_ROCHE, "M2 : ressaut aval 3,8 m (« à senestre », 150 m, d_bâti 134 m)", "#1565c0", (32, 18, "la")),
        ("B", M4_ROCHE, "M4 : ressaut amont 2,8 m + souche LiDAR 1,4×1,0 m (d_bâti 150 m)", "#2e7d32", (-28, 22, "ra")),
        ("C", M1_ROCHE, "M1 : ressaut 4,3 m au débouché de K1 (67 m)", "#8e24aa", (-30, -28, "ra")),
        ("D", (45.42595, 6.03939), "M5 : ressaut 2,7 m sur rive communale B 2680", "#00838f", (30, 8, "la")),
        ("E", (45.42364, 6.04402), "M3 : cascade 3,6 m (rétrogradée : maison à 51 m)", "#757575", (26, 22, "la")),
    ]

    tab_coords = []
    for lettre, roche, desc, col, off in ROCHES_K1:
        # Pas romain 1,48 m en pointillés jaunes
        sr, cer, cnr = cibles(roche, PAS_ROM)
        c.cercle(sr, 5, "#fff176", 3, dash=(10, 8))
        # Pas standard 0,75 m en trait plein
        s0, ce0, cn0 = cibles(roche, PAS)
        if lettre == "B":
            # Pour M4, on utilise aussi la souche LiDAR exacte détectée à 5,2 m N et 9,5 m E
            s0 = SOUCHE_LIDAR_M4
            ce0 = dep(s0, 90, 8 * PAS)
            cn0 = dep(s0, 0, 8 * PAS)
        c.ligne([roche, dep(roche, 0, 10 * PAS), s0], "white", 5, dash=(10, 8), halo="black", hw=3)
        c.ligne([s0, cn0], "#ff1744", 6, halo="white", hw=3)
        c.ligne([s0, ce0], "#ff9100", 6, halo="white", hw=3)
        c.cercle(s0, 5, "#ffeb3b", 6)
        c.point(s0, "", "#ffeb3b", 8, 26)
        c.cercle(cn0, 2, "#ff1744", 4); c.point(cn0, "", "#ff1744", 10, 26, forme="croix")
        c.cercle(ce0, 2, "#ff9100", 4); c.point(ce0, "", "#ff9100", 10, 26, forme="croix")
        tab_coords.append((lettre, roche, s0, cn0, ce0, col))

        xr, yr = c.px(*roche)
        c.point(roche, "", col, 18, 30, forme="carre")
        c.texte(xr, yr, lettre, 26, "white", True, halo=col, hw=0, ancre="mm")
        c.texte(xr + off[0], yr + off[1], f"{lettre} — {desc}", 29, col if version == "ombrage" else "#ffffff", True, "white" if version == "ombrage" else "black", ancre=off[2])

    # Marches secondaires utiles (M7 = 2,2 m juste en aval de M2 ; M10 = 2,1 m face à K1)
    c.point((45.42523, 6.04052), "M7 (2,2 m)", "#ffd54f", 10, 24, 16, -10, forme="triangle", lcol=cf, halo=halo)
    c.point((45.42396, 6.04155), "M10 (2,1 m)", "#ffd54f", 10, 24, -115, 16, forme="triangle", lcol=cf, halo=halo)

    # Clairière K1 et point du ruisseau à 1 852,5 m
    c.point(REB_K1, "Ruisseau face à K1 (1 852,5 m = 10 stades de Bayard)", "#00e5ff", 13, 28, 20, -34, forme="rond", gras=True, halo="black" if version=="satellite" else "white", lcol="#00e5ff" if version=="satellite" else "#006064")
    c.point(K1, "", "#d0021b", 26, 40, forme="cible")
    xk, yk = c.px(*K1)
    c.texte(xk - 34, yk + 10, "CLAIRIÈRE K1 : jonction des 3 sentiers (le 11e)", 36, "#ffeb3b" if version=="satellite" else "#d0021b", True, "black" if version=="satellite" else "white", ancre="ra")
    c.texte(xk - 34, yk + 52, "45.42337 N, 6.04166 E · Seule vraie clairière visible du ciel (FAQ07-078)", 28, cf, True, halo, ancre="ra")

    # Rive communale B 2680
    xb2, yb2 = c.px(*REB_B2680)
    c.texte(xb2 + 22, yb2 + 34, "Parcelle communale publique B 2680 / B 2362 (Commune de St-Maximin)", 26, "#69f0ae" if version=="satellite" else "#1b5e20", True, halo, ancre="la")

    # Graduations AVANT le panneau
    c.graduations(0.001, 26, 3)

    # 6. Panneau de légende et de coordonnées GPS de fouille en haut à droite
    c.couche()
    W, H = c.W, c.H
    pw = 1320
    x0 = W - pw - 45
    lignes = [
        ("CLAIRIÈRE K1 & RUISSEAU DE REBOUCHET — VUE SATELLITE & CIBLES DE FOUILLE", "black", True, None),
        ("Fond : Orthophoto IGN zoom 19 (0,21 m/px) + ombrage LiDAR HD + parcelles publiques", "#333333", False, None),
        ("-", None, False, None),
        ("Clairière K1 (45.42337 N, 6.04166 E) : jonction des 3 sentiers dans la trouée ouverte", "black", True, ("cible", "#d0021b", None)),
        ("Axe plein Est (90°) depuis Château Bayard (3e) : 10 stades romains = 1 850 m ± 1 %", "black", False, ("ligne", "#d0021b", None)),
        ("Droite Méta E3 (Tintagel) → E11 (Tour d'Avalon) : azimut 126,5° (1 060 m de la Tour)", "black", False, ("ligne", "#1e6fd9", True)),
        ("Rocher / ressaut candidat qui barre le lit (M2, M4, M1, M5, M3 — hauteur LiDAR ≥ 2,7 m)", "black", False, ("carre", "#1565c0", None)),
        ("Souche-majesté : 10 pas N + 10 pas E (plein = pas 0,75 m ; pointillé = pas romain 1,48 m)", "black", False, ("cercle", "#ffeb3b", None)),
        ("Coffre : 8 pas NORD (I = Lundi / Dimanche, après avoir traversé la souche)", "black", True, ("croix", "#ff1744", None)),
        ("Coffre : 8 pas EST (III = Aurore / Équinoxe, après avoir traversé la souche)", "black", True, ("croix", "#ff9100", None)),
        ("Parcelles communales publiques (B 2680 & B 2362 — Commune de Saint-Maximin)", "black", False, ("zone", (46, 160, 67, 110), "#1b5e20")),
        ("-", None, False, None),
        ("Protocole sur place (sans détecteur, FAQ03-113) :", "black", True, None),
        ("1. Depuis K1 (jonction des 3 chemins dans la clairière), descendre 64 m au NE jusqu'au ruisseau.", "black", False, None),
        ("2. En aval à gauche (« à senestre », A = M2 puis D = B 2680) ou en amont (B = M4) :", "black", False, None),
        ("   repérer la grande roche mouillée qui barre le lit et la souche à 10 pas N + 10 pas E.", "black", False, None),
        ("3. Traverser la souche (se placer au Nord ou à l'Est) et compter 8 pas → sonder à 30-40 cm.", "#d0021b", True, None),
        ("-", None, False, None),
        ("Coordonnées GPS (WGS84, pas de 0,75 m) :", "black", True, None),
    ]
    for lettre, roche, s0, cn0, ce0, col in tab_coords:
        lignes.append((f"{lettre}  roche {roche[0]:.5f}, {roche[1]:.5f}  |  souche {s0[0]:.5f}, {s0[1]:.5f}", col, True, None))
        lignes.append((f"    → 8 pas NORD (I) : {cn0[0]:.5f}, {cn0[1]:.5f}   |   8 pas EST (III) : {ce0[0]:.5f}, {ce0[1]:.5f}", "#222222", False, None))

    yb = c.panneau(x0, 45, pw, lignes, 25)
    c.echelle(100, W - 70 - c.m(100), H - 55, 30)
    c.nord(x0 - 80, 120, 90)
    c.geopdf(nom_pdf, f"Exkalibur E12 - Clairiere K1 et cibles ({version})")

    if version == "satellite":
        out_img = os.path.join(RAC, "solutions", "images", "carte_satellite_clairiere_K1_cibles_2026-11-10.jpg")
        w2, h2 = c.W // 2, c.H // 2
        c.im.resize((w2, h2), Image.Resampling.LANCZOS).save(out_img, quality=92)
        print("Image satellite HD enregistrée :", out_img, (w2, h2))
