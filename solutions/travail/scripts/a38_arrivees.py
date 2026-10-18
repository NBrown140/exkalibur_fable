"""A38 — géométrie de l'ultime traversée : Montsalvage candidats x angles candidats x multiplicateurs.

Usage : uv run --with pyproj --with numpy --with shapely python -I solutions/travail/scripts/a38_arrivees.py [--all]
Lit les polygones Natural Earth 10m depuis le scratchpad (téléchargés par curl).
"""
import json
import math
import sys

from pyproj import Geod
from shapely.geometry import Point, shape

G = Geod(ellps="WGS84")
NE = "/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/51994a6f-e20c-454f-aa8b-e618f5fa025b/scratchpad/dl/ne_10m_countries.geojson"

D_OMNIA = 193.2  # km, Eilean Donan -> Machrie Moor (entrée du brief)
PHI = (1 + 5 ** 0.5) / 2

MONTSALVAGE = {
    "Winchester Great Hall": (51.0627, -1.3197),
    "Winchester cathédrale": (51.0609, -1.3131),
    "León (cathédrale)": (42.5993, -5.5668),
    "Toledo": (39.8581, -4.0226),
    "Guimarães": (41.4425, -8.2918),
    "Dunfermline": (56.0719, -3.4393),
    "Caerleon": (51.6104, -2.9570),
    "Oviedo": (43.3619, -5.8494),
}

# Lieux de "derniers chevaliers" possibles
LIEUX = {
    "Roncevaux (Orreaga, Roland)": (43.0094, -1.3194),
    "Roncevaux collégiale (OSM)": (43.00953, -1.31984),
    "Burguete / Auritz": (42.9890, -1.3350),
    "Pas de Roland (Itxassou)": (43.3141, -1.4004),
    "St-Jean-Pied-de-Port citadelle": (43.1624, -1.2340),
    "St-Jean-Pied-de-Port porte St-Jacques": (43.1632, -1.2332),
    "Aoiz / Agoitz": (42.7900, -1.3700),
    "Col d'Ibañeta (Roland)": (43.0206, -1.3236),
    "Blaye citadelle (tombe de Roland)": (45.1290, -0.6640),
    "Rocamadour (Durandal)": (44.7995, 1.6187),
    "Montmorillon (tombe La Hire)": (46.4260, 0.8710),
    "Montauban (mort La Hire)": (44.0176, 1.3550),
    "Préchacq-les-Bains (naiss. La Hire)": (43.7520, -0.9330),
    "Meaux St-Faron (Ogier)": (48.9600, 2.8800),
    "Bamburgh / Joyous Gard (Lancelot)": (55.6090, -1.7100),
    "Glastonbury (ermitage Lancelot)": (51.1460, -2.7140),
    "La Forest-Landerneau Joyeuse Garde": (48.4600, -4.2800),
    "Birdoswald / Camboglanna (Mordred)": (54.9890, -2.6020),
    "Slaughterbridge Camlann (Mordred)": (50.6300, -4.6800),
    "Pontcharra château Bayard": (45.4300, 6.0220),
    "Grenoble St-André (tombe Bayard)": (45.1920, 5.7290),
    "Machrie Moor": (55.5408, -5.3137),
}

ANGLES = {
    # Table de Winchester : 25 quartiers de 14,4°, roi en haut, horaire
    "Galahad #1 table (14,4°)": 14.4,
    "Launcelot #2 table (28,8°)": 28.8,
    "Launcelot #2 table 24 quartiers (30°)": 30.0,
    "Launcelot #2 table 24 quartiers centre (22,5°)": 22.5,
    "Ector de Marys #18 table (259,2°)": 259.2,
    "Mordred #24 table (345,6°)": 345.6,
    "Mordred #24 table 24 q. (352,5°)": 352.5,
    "Bors #14 table (201,6°)": 201.6,
    # Enluminure 11 : secteurs
    "secteur N (coeur) 0°": 0.0,
    "secteur E (trèfle) 90°": 90.0,
    "secteur S (carreau) 180°": 180.0,
    "secteur O (pique) 270°": 270.0,
    "bras haut image (23°)": 23.1,
    "bras droit image (116°)": 116.2,
    "bras bas image (201°)": 201.0,
    "bras gauche image (261°)": 261.0,
    "coeur image (305°)": 304.8,
    "trèfle image (76°)": 75.7,
    "carreau image (151°)": 150.9,
    "pique image (231°)": 231.2,
    # Cercle de 52 cartes, ordre pique-coeur-carreau-trèfle, as->roi, 0° = début
    "V♠ cercle52 (72,7°)": (10.5) * 360 / 52,
    "V♥ cercle52 (162,7°)": (23.5) * 360 / 52,
    "V♦ cercle52 (252,7°)": (36.5) * 360 / 52,
    "V♣ cercle52 (342,7°)": (49.5) * 360 / 52,
    # Rose des vents (I=N ... VIII=NO) pour 1,3,5,11
    "rose I (0°)": 0.0, "rose III (90°)": 90.0, "rose V (180°)": 180.0, "rose XI=III (90°)": 90.0,
    "rose 11x45 (135°)": 135.0,
}

KS = {
    "phi": PHI, "1,6": 1.6, "pi": math.pi, "e": math.e, "2": 2.0, "phi^2": PHI ** 2,
    "4": 4.0, "phi^pi": PHI ** math.pi, "pi+phi": math.pi + PHI, "6": 6.0, "15": 15.0,
    "16": 16.0, "28": 28.0, "31": 31.0,
}

SIX = {"Portugal", "Spain", "Andorra", "France", "United Kingdom", "Ireland"}


def load_countries():
    with open(NE, encoding="utf-8") as f:
        d = json.load(f)
    out = []
    for ft in d["features"]:
        name = ft["properties"].get("ADMIN") or ft["properties"].get("NAME")
        geom = shape(ft["geometry"])
        if geom.bounds[2] < -35 or geom.bounds[0] > 20 or geom.bounds[3] < 30 or geom.bounds[1] > 65:
            continue
        out.append((name, geom))
    return out


def country_of(lat, lon, countries):
    p = Point(lon, lat)
    for name, geom in countries:
        if geom.contains(p):
            return name
    return "mer"


def along(lat0, lon0, az, dist_km):
    lon, lat, _ = G.fwd(lon0, lat0, az, dist_km * 1000)
    return lat, lon


def inv(lat0, lon0, lat1, lon1):
    az, _, d = G.inv(lon0, lat0, lon1, lat1)
    return (az + 360) % 360, d / 1000


def cross_track(lat0, lon0, az, lat1, lon1):
    """distance (km) du point 1 au grand cercle partant de 0 avec azimut az, et abscisse le long du rayon."""
    b, d = inv(lat0, lon0, lat1, lon1)
    R = 6371.0
    d_ang = d / R
    dxt = math.asin(math.sin(d_ang) * math.sin(math.radians(b - az))) * R
    dat = math.acos(max(-1, min(1, math.cos(d_ang) / math.cos(dxt / R)))) * R
    return dxt, dat


def main():
    countries = load_countries()
    show_all = "--all" in sys.argv
    print("=== Gisements et distances depuis Winchester Great Hall vers les lieux de chevaliers ===")
    lat0, lon0 = MONTSALVAGE["Winchester Great Hall"]
    for name, (la, lo) in LIEUX.items():
        b, d = inv(lat0, lon0, la, lo)
        print(f"  {name:40s} gisement {b:6.1f}°  distance {d:7.1f} km  = D x {d / D_OMNIA:5.2f}")

    print("\n=== Arrivées (Winchester Great Hall) ===")
    rows = []
    for aname, az in ANGLES.items():
        for kname, k in KS.items():
            dist = D_OMNIA * k
            if dist > 3200:
                continue
            la, lo = along(lat0, lon0, az, dist)
            c = country_of(la, lo, countries)
            # lieu de chevalier le plus proche du rayon (écart latéral) et du point d'arrivée
            best = None
            for lname, (ll, lg) in LIEUX.items():
                dxt, dat = cross_track(lat0, lon0, az, ll, lg)
                _, dpt = inv(la, lo, ll, lg)
                if best is None or abs(dxt) < abs(best[1]):
                    best = (lname, dxt, dat, dpt)
            rows.append((aname, kname, az, dist, la, lo, c, best))
    ok = 0
    for aname, kname, az, dist, la, lo, c, best in rows:
        if c in SIX or show_all:
            ok += 1
            lname, dxt, dat, dpt = best
            print(f"  {aname:44s} k={kname:6s} {dist:7.1f} km -> {la:7.3f},{lo:8.3f}  {c:15s} | rayon passe à {dxt:6.1f} km de {lname[:30]:30s} (abscisse {dat:6.1f} km, arrivée à {dpt:6.1f} km)")
    print(f"\n{ok} arrivées à terre dans les six pays sur {len(rows)} combinaisons (angles x k).")

    print("\n=== Rayon plein sud (180°) depuis Winchester : points à terre tous les 25 km ===")
    for d in range(250, 1200, 25):
        la, lo = along(lat0, lon0, 180.0, d)
        print(f"  {d:5d} km  {la:7.3f},{lo:8.3f}  {country_of(la, lo, countries)}   (= D x {d / D_OMNIA:4.2f})")

    print("\n=== Autres Montsalvage candidats : gisement/distance vers Roncevaux et Blaye ===")
    for mname, (la0, lo0) in MONTSALVAGE.items():
        for lname in ["Roncevaux (Orreaga, Roland)", "Blaye citadelle (tombe de Roland)", "Montmorillon (tombe La Hire)"]:
            la, lo = LIEUX[lname]
            b, d = inv(la0, lo0, la, lo)
            print(f"  {mname:24s} -> {lname[:28]:28s} gisement {b:6.1f}°  {d:7.1f} km  (D x {d / D_OMNIA:5.2f})")


if __name__ == "__main__":
    main()
