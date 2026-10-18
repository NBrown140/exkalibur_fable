"""A29 — test générique des paires d'objets ponctuels à 1 850 m ± 1 % (10 stades romains) autour de la tour d'Avalon,
et chiffrage du hasard.

Usage : uv run --with shapely python -I a29_paires_1850.py <osm_objs.json> <dossier_terrain_bdtopo> <dossier_dl_a29>

Familles testées (de même nature, un seul de chaque) : croix (OSM + BD TOPO), clochers/églises/chapelles, pylônes (BD TOPO),
repères de nivellement IGN, sites géodésiques IGN, poteaux directionnels (guideposts), fontaines/points d'eau, abris, tables de pique-nique,
bancs, arbres isolés OSM, hydrants numérotés (ref), lampadaires, et « objets numérotés par ref » (ref = 3 et ref = 11 toutes familles).
Hasard : pour chaque famille de n objets dans un rayon R, nombre de paires et proportion attendue à ± 1 % de 1 850 m.
"""
import json, math, sys, os, itertools
LAT0, LON0 = 45.4291, 6.0308
KX = 111320 * math.cos(math.radians(LAT0)); KY = 110950
def xy(lat, lon): return ((lon - LON0) * KX, (lat - LAT0) * KY)
def dist(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])
D10 = 1850.0; TOL = 0.01
RMAX = 4000  # on ne garde que les objets à moins de 4 km de la tour (zone finale « quelques encablures »)

objs = json.load(open(sys.argv[1]))
T = sys.argv[2]; DL = sys.argv[3]
fam = {}
def add(name, lat, lon, label):
    x, y = xy(lat, lon)
    if math.hypot(x, y) <= RMAX: fam.setdefault(name, []).append(((x, y), (round(lat, 5), round(lon, 5)), label))
for o in objs:
    t = o["tags"]; la, lo = o["lat"], o["lon"]
    if t.get("historic") == "wayside_cross" or t.get("man_made") == "cross": add("croix (OSM)", la, lo, t.get("name", ""))
    if t.get("amenity") == "place_of_worship" or t.get("building") in ("church", "chapel"): add("églises/chapelles (OSM)", la, lo, t.get("name", ""))
    if t.get("information") == "guidepost": add("poteaux directionnels (OSM)", la, lo, t.get("name", ""))
    if t.get("amenity") in ("fountain", "drinking_water") or t.get("man_made") in ("water_well", "water_tap"): add("fontaines/points d'eau (OSM)", la, lo, t.get("name", ""))
    if t.get("amenity") == "shelter": add("abris (OSM)", la, lo, t.get("name", ""))
    if t.get("leisure") == "picnic_table": add("tables de pique-nique (OSM)", la, lo, "")
    if t.get("amenity") == "bench": add("bancs (OSM)", la, lo, "")
    if t.get("natural") == "tree": add("arbres (OSM)", la, lo, t.get("species", ""))
    if t.get("power") == "tower": add("pylônes (OSM)", la, lo, t.get("ref", ""))
    if t.get("power") == "pole": add("poteaux électriques (OSM)", la, lo, t.get("ref", ""))
    if t.get("highway") == "street_lamp": add("lampadaires (OSM)", la, lo, t.get("ref", ""))
    if t.get("emergency") == "fire_hydrant": add("hydrants (OSM)", la, lo, t.get("ref", ""))
    if t.get("historic") == "memorial": add("mémoriaux (OSM)", la, lo, t.get("name", ""))
    if t.get("man_made") == "survey_point": add("repères géodésiques (OSM)", la, lo, t.get("ref", ""))
    if t.get("barrier") == "gate": add("barrières (OSM)", la, lo, "")
    if "ref" in t and o["type"] == "node": add("objets à ref", la, lo, f"{t['ref']}|{t.get('power') or t.get('emergency') or t.get('highway') or t.get('man_made') or '?'}")
cp = json.load(open(os.path.join(T, "bdtopo_construction_ponctuelle.json")))["features"]
for f in cp:
    lon, lat = f["geometry"]["coordinates"][:2]; n = f["properties"]["nature"]
    if n == "Croix": add("croix (BD TOPO)", lat, lon, f["properties"].get("toponyme") or "")
    if n == "Clocher": add("clochers (BD TOPO)", lat, lon, "")
    if n == "Transformateur": add("transformateurs (BD TOPO)", lat, lon, "")
    if n == "Antenne": add("antennes (BD TOPO)", lat, lon, "")
for f in json.load(open(os.path.join(DL, "BDTOPO_V3_pylone.json")))["features"]:
    lon, lat = f["geometry"]["coordinates"][:2]; add("pylônes (BD TOPO)", lat, lon, "")
for f in json.load(open(os.path.join(DL, "IGNF_GEODESIE_rn.json")))["features"]:
    lon, lat = f["geometry"]["coordinates"][:2]; add("repères de nivellement IGN", lat, lon, f["properties"]["nom"])
for f in json.load(open(os.path.join(DL, "GEODESIE_data_geod.json")))["features"]:
    lon, lat = f["geometry"]["coordinates"][:2]; add("sites géodésiques IGN", lat, lon, f["properties"]["nom"])
# lieux-dits BD TOPO (non habités) et carrefours
for f in json.load(open(os.path.join(T, "bdtopo_lieu_dit_non_habite.json")))["features"]:
    g = f["geometry"]
    if g["type"] == "Point": lon, lat = g["coordinates"][:2]
    else:
        c = g["coordinates"]
        while isinstance(c[0][0], (list, tuple)): c = c[0]
        lon = sum(p[0] for p in c) / len(c); lat = sum(p[1] for p in c) / len(c)
    add("lieux-dits non habités (BD TOPO)", lat, lon, f["properties"].get("toponyme", ""))
for j in json.load(open(os.path.join(T, "junctions.json"))):
    add("carrefours de chemins (BD TOPO)", j["lat"], j["lon"], f"deg {j['deg']}")

print(f"Rayon {RMAX} m autour de la tour. Tolérance ± {TOL*100:.0f} % autour de {D10:.0f} m.\n")
print(f"{'famille':38s} {'n':>5s} {'paires':>8s} {'attendu':>8s} {'obs ±1%':>8s}  (attendu = paires x proportion empirique des distances dans la bande)")
tot_pairs = 0; tot_hits = 0
details = {}
for name, L in sorted(fam.items()):
    n = len(L); pairs = n * (n - 1) // 2
    hits = []
    for (a, b) in itertools.combinations(L, 2):
        d = dist(a[0], b[0])
        if abs(d - D10) <= D10 * TOL: hits.append((d, a, b))
    # attendu : proportion de paires dans [1813, 1887] si distances uniformes sur la distribution réelle ~ on estime par la bande ± 10 % / 20
    wide = sum(1 for (a, b) in itertools.combinations(L, 2) if abs(dist(a[0], b[0]) - D10) <= D10 * 0.10)
    expected = wide / 10.0
    tot_pairs += pairs; tot_hits += len(hits)
    details[name] = hits
    print(f"{name:38s} {n:5d} {pairs:8d} {expected:8.1f} {len(hits):8d}")
print(f"\nTOTAL paires testées : {tot_pairs}, à ± 1 % : {tot_hits}")
print("\n== Paires à ± 1 % dans les familles peu nombreuses (n ≤ 40), avec le milieu de la droite et son carrefour le plus proche ==")
junc = fam.get("carrefours de chemins (BD TOPO)", [])
def nearest_j(p):
    best = min(junc, key=lambda j: dist(j[0], p)) if junc else None
    return (round(dist(best[0], p)), best[1]) if best else None
for name, hits in details.items():
    if len(fam[name]) <= 40 and hits:
        print(f"\n[{name}]")
        for d, a, b in hits:
            mid = ((a[0][0] + b[0][0]) / 2, (a[0][1] + b[0][1]) / 2)
            print(f"   {d:6.0f} m ({(d/D10-1)*100:+.2f} %) : {a[1]} '{a[2]}'  <->  {b[1]} '{b[2]}'  | d tour {math.hypot(*a[0]):.0f} / {math.hypot(*b[0]):.0f} m | milieu→carrefour {nearest_j(mid)}")
print("\n== Objets portant ref = 3, 11, 13 (toutes familles) à moins de 4 km ==")
for p, ll, lab in fam.get("objets à ref", []):
    r = lab.split("|")[0]
    if r.lstrip("0") in ("3", "11", "13"): print(f"   ref {lab} {ll} d tour {math.hypot(*p):.0f} m")
