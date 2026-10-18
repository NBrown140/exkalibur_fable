"""A37 — chiffrage du hasard par anneau : châteaux/murs Wikidata à r x 193,2 km (±1 %) de Winchester,
toutes directions, comptés par siège (modèle 26 unités). Usage : uv run --with pyproj python -I a37_anneau_193.py <mult>
"""
import sys, csv, io, time, urllib.request, urllib.parse, json
from pyproj import Geod
G = Geod(ellps='WGS84'); D = 193.2; lat0, lon0 = 51.0628, -1.3197
m = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
R = D*m
KN = ["Galahallt","Launcelot","Gauen","Percyvale","Lyonell","Trystram","Garethe","Bedwere","Blubrys","Lacotemale Tayle","Lucane","Plomyde","Lamorak","Bors","Safer","Pelleus","Kay","Ectorde Marys","Dagonet","Degore","Brumear","Lybyus Dysconyus","Alynore","Mordrede"]
u = 360/26
Q = '''SELECT DISTINCT ?item ?itemLabel ?loc WHERE {
 SERVICE wikibase:around { ?item wdt:P625 ?loc . bd:serviceParam wikibase:center "Point(%f %f)"^^geo:wktLiteral . bd:serviceParam wikibase:radius "%f" . }
 ?item wdt:P31 ?class . { ?class wdt:P279* wd:Q23413 } UNION { ?class wdt:P279* wd:Q16748868 } UNION { ?class wdt:P279* wd:Q57346 }
 SERVICE wikibase:label { bd:serviceParam wikibase:language "fr,en". } } LIMIT 40000''' % (lon0, lat0, R*1.012)
url = 'https://query.wikidata.org/sparql?' + urllib.parse.urlencode({'query': Q})
req = urllib.request.Request(url, headers={'Accept': 'text/csv', 'User-Agent': 'a37-exkalibur/1.0 (nicolas.brown@overstory.com)'})
rows = None
for k in range(4):
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            txt = r.read().decode('utf-8', 'replace')
        if not txt.startswith('item'): raise ValueError(txt[:80])
        rows = list(csv.DictReader(io.StringIO(txt))); break
    except Exception as e:
        print('retry', k, e, file=sys.stderr); time.sleep(20)
if rows is None: sys.exit('échec')
print(len(rows), 'châteaux/murs dans le disque de', round(R*1.012, 1), 'km')
ring = []
for x in rows:
    try:
        p = x['loc'].strip('Point()').split(); lon, lat = float(p[0]), float(p[1])
    except Exception: continue
    az, _, d = G.inv(lon0, lat0, lon, lat); az %= 360; d /= 1000
    if abs(d/R-1) <= 0.012:
        seat = int(((az-u) % 360)//u)
        ring.append((x['itemLabel'], lat, lon, round(az, 1), round(d, 1), round(d/R, 4), KN[seat] if seat < 24 else 'ROI'))
json.dump(ring, open(f'a37_anneau_{m:g}.json', 'w'), ensure_ascii=False)
print(len(ring), 'objets dans l\'anneau ±1,2 %')
for k in KN + ['ROI']:
    s1 = [r for r in ring if r[6] == k and abs(r[5]-1) <= .01]; s03 = [r for r in ring if r[6] == k and abs(r[5]-1) <= .003]
    print(f"{k:17s} ±1 % : {len(s1):2d}   ±0,3 % : {len(s03):2d}   {[r[0] for r in s03][:4]}")
n1 = sum(1 for r in ring if abs(r[5]-1) <= .01); n03 = sum(1 for r in ring if abs(r[5]-1) <= .003)
print('total ±1 % :', n1, ' ±0,3 % :', n03, ' moyenne par siège ±1 % :', round(n1/24, 2), ' ±0,3 % :', round(n03/24, 2))
