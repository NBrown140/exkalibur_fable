"""A29 (a) — parcelles cadastrales n° 3 et n° 11 de chaque section (communes autour de la tour d'Avalon).

Usage : uv run --with shapely --with numpy --with pyproj python -I a29_cadastre_3_11.py <dossier_cadastre> [dossier_cadastre_2 ...]
Chaque dossier contient des fichiers cadastre-<insee>-parcelles.json (Etalab, GeoJSON WGS84).

Pour chaque (commune, préfixe, section) : parcelles 3, 11 (et 13) ; distance centroïde-centroïde,
distance bord à bord, distance de la tour, et test 1 850 m ± 1 % (et ± 20 m).
Hasard : distribution des distances 3-11 et proportion de paires de parcelles quelconques à ± 1 %.
"""
import glob, json, math, sys, os
from shapely.geometry import shape, Point
from shapely.ops import transform

LAT0, LON0 = 45.4291, 6.0308  # tour d'Avalon
KX = 111320 * math.cos(math.radians(LAT0)); KY = 110950
tr = lambda g: transform(lambda x, y, z=None: ((x - LON0) * KX, (y - LAT0) * KY), g)
U = lambda p: (LAT0 + p.y / KY, LON0 + p.x / KX)
TOUR = Point(0, 0)
STADE10 = 1850.0

files = []
for d in sys.argv[1:]:
    files += glob.glob(os.path.join(d, "cadastre-*-parcelles.json"))
sections = {}
nparc = 0
for f in sorted(files):
    j = json.load(open(f))
    for ft in j["features"]:
        p = ft["properties"]
        try:
            n = int(p["numero"])
        except Exception:
            continue
        key = (p["commune"], p["prefixe"], p["section"])
        g = tr(shape(ft["geometry"]))
        sections.setdefault(key, {})[n] = g
        nparc += 1
print(f"{nparc} parcelles, {len(sections)} sections")

rows = []
for key, d in sorted(sections.items()):
    if 3 in d and 11 in d:
        g3, g11 = d[3], d[11]
        c3, c11 = g3.centroid, g11.centroid
        dc = c3.distance(c11); db = g3.distance(g11)
        dmax = g3.hausdorff_distance(g11)
        rows.append((key, dc, db, dmax, g3.distance(TOUR), g11.distance(TOUR), U(c3), U(c11),
                     U(d[13].centroid) if 13 in d else None, d[13].distance(TOUR) if 13 in d else None))
print("\n== Sections avec parcelles 3 et 11 ==")
print("commune pref sect | d(centroides) d(bords) d(max) | d3-tour d11-tour | lat3,lon3 | lat11,lon11 | p13 (lat,lon,d tour)")
hits = []
for r in sorted(rows, key=lambda r: abs(r[1] - STADE10)):
    key, dc, db, dmax, dt3, dt11, c3, c11, c13, dt13 = r
    flag = ""
    if abs(dc - STADE10) <= STADE10 * 0.01 or (db <= STADE10 * 1.01 <= dmax):
        flag = "  <== 1850 m atteignable (centroïde ±1 % ou bord..max)"
        hits.append(r)
    print(f"{key[0]} {key[1]} {key[2]:3s} | {dc:7.0f} {db:7.0f} {dmax:7.0f} | {dt3:6.0f} {dt11:6.0f} | {c3[0]:.5f},{c3[1]:.5f} | {c11[0]:.5f},{c11[1]:.5f} | {c13 and (round(c13[0],5), round(c13[1],5), round(dt13))}{flag}")

# Hasard : toutes les paires (i, j) de parcelles d'une même section, i<j, proportion à ±1 % de 1850 m
tot = 0; ok = 0
import random
random.seed(1)
for key, d in sections.items():
    nums = sorted(d)
    if len(nums) < 2: continue
    cents = {n: d[n].centroid for n in nums}
    for _ in range(min(400, len(nums) * (len(nums) - 1) // 2)):
        a, b = random.sample(nums, 2)
        tot += 1
        if abs(cents[a].distance(cents[b]) - STADE10) <= STADE10 * 0.01: ok += 1
print(f"\nHasard : {ok}/{tot} paires aléatoires intra-section à 1 850 m ± 1 % ({100*ok/max(tot,1):.2f} %)")
print(f"Sections testées (3 et 11 présentes) : {len(rows)} ; attendu au hasard ≈ {len(rows)*ok/max(tot,1):.2f} ; observé : {len(hits)}")
