"""A28 - caps candidats pour les huit derniers pas et ecart entre points de fouille.

Calcule (1) l'azimut du lever du soleil a la latitude de la tour d'Avalon pour
quelques dates (horizon plat, refraction 0,833 deg, calendrier julien converti),
(2) la position du coffre par rapport a la grande roche pour chaque cap
candidat (10 pas N, 10 pas E, puis 8 pas au cap), et (3) la matrice des
distances entre ces points de fouille, pour deux longueurs de pas.
Aucune dependance hors bibliotheque standard.
"""
import math, itertools

LAT = 45.429  # tour d'Avalon

def julian_to_jdn(y, m, d):
    a = (14 - m) // 12
    y2 = y + 4800 - a
    m2 = m + 12 * a - 3
    return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - 32083

def weekday(jdn):
    return ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"][jdn % 7]

def sun_decl(jdn):
    # formule simplifiee (Meeus, precision ~0,3 deg, suffisante ici)
    n = jdn - 2451545.0
    L = (280.460 + 0.9856474 * n) % 360
    g = math.radians((357.528 + 0.9856003 * n) % 360)
    lam = math.radians(L + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g))
    eps = math.radians(23.439 - 0.0000004 * n)
    return math.degrees(math.asin(math.sin(eps) * math.sin(lam)))

def sunrise_az(decl_deg, lat_deg=LAT, h0=-0.833):
    lat, dec, h = map(math.radians, (lat_deg, decl_deg, h0))
    cosA = (math.sin(dec) - math.sin(lat) * math.sin(h)) / (math.cos(lat) * math.cos(h))
    return math.degrees(math.acos(max(-1, min(1, cosA))))  # azimut du lever, 0 = N, 90 = E

print("== Dates candidates (calendrier julien) ==")
for y, m, d, label in [(1524, 4, 30, "mort de Bayard"), (1515, 9, 14, "Marignan"),
                       (1521, 9, 27, "levee du siege de Mezieres"), (1524, 3, 25, "Vendredi saint 1524"),
                       (1524, 3, 27, "Paques 1524"), (1066, 12, 25, "sacre de Guillaume"),
                       (1307, 10, 13, "arrestation des Templiers"), (1415, 10, 25, "Azincourt")]:
    j = julian_to_jdn(y, m, d)
    print(f"{d:02d}/{m:02d}/{y:4d} {label:28s} {weekday(j):9s} lever du soleil az = {sunrise_az(sun_decl(j)):5.1f} deg")

caps = {"nord (I)": 0.0, "nord-est (II)": 45.0, "est (III)": 90.0, "ouest (VII)": 270.0,
        "nord-ouest (VIII)": 315.0, "lever 30/04/1524": 63.5}
for pas in (0.75, 1.48):
    print(f"\n== Pas de {pas} m : coffre par rapport a la grande roche (N, E en m) ==")
    pts = {}
    for k, cap in caps.items():
        n = 10 * pas + 8 * pas * math.cos(math.radians(cap))
        e = 10 * pas + 8 * pas * math.sin(math.radians(cap))
        pts[k] = (n, e)
        print(f"{k:18s} N={n:6.2f} E={e:6.2f}  (depuis la souche : N={8*pas*math.cos(math.radians(cap)):5.2f} E={8*pas*math.sin(math.radians(cap)):5.2f})")
    print("distances entre points de fouille (m) :")
    for a, b in itertools.combinations(pts, 2):
        d = math.dist(pts[a], pts[b])
        print(f"  {a:18s} - {b:18s} : {d:5.2f}")
