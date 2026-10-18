"""A37 — chiffrage du hasard : toutes les fortifications Wikidata (châteaux Q23413, murs Q16748868/Q57346)
autour de Winchester (boîtes), puis pour chaque siège (modèle 26) et chaque multiplicateur : combien
d'objets tombent dans le secteur ET à ±1 % (ou ±0,3 %) du rayon. Sauvegarde brute en JSON.
Usage : uv run --with pyproj python -I a37_anneaux.py <lat> <lon> <nom>
"""
import sys, json, math, re, time, urllib.request, urllib.parse
from pyproj import Geod
G = Geod(ellps='WGS84'); D = 193.2; PHI = (1+5**0.5)/2
lat0, lon0 = float(sys.argv[1]), float(sys.argv[2]); name = sys.argv[3]
MULTS = {'0,5': .5, '1': 1, '1,5': 1.5, '1,6': 1.6, 'phi': PHI, 'rac2': 2**.5, '2': 2, 'phi2': PHI**2, 'e': math.e, '3': 3, 'pi': math.pi}
KN = ["Galahallt","Launcelot","Gauen","Percyvale","Lyonell","Trystram","Garethe","Bedwere","Blubrys","Lacotemale Tayle","Lucane","Plomyde","Lamorak","Bors","Safer","Pelleus","Kay","Ectorde Marys","Dagonet","Degore","Brumear","Lybyus Dysconyus","Alynore","Mordrede"]
u = 360/26
def fetch(S, N, W, E):
    Q = '''SELECT DISTINCT ?item ?itemLabel ?loc WHERE {
 SERVICE wikibase:box { ?item wdt:P625 ?loc . bd:serviceParam wikibase:cornerSouthWest "Point(%f %f)"^^geo:wktLiteral . bd:serviceParam wikibase:cornerNorthEast "Point(%f %f)"^^geo:wktLiteral . }
 ?item wdt:P31 ?class . { ?class wdt:P279* wd:Q23413 } UNION { ?class wdt:P279* wd:Q16748868 } UNION { ?class wdt:P279* wd:Q57346 }
 SERVICE wikibase:label { bd:serviceParam wikibase:language "fr,en". } } LIMIT 30000''' % (W, S, E, N)
    url = 'https://query.wikidata.org/sparql?' + urllib.parse.urlencode({'query': Q})
    req = urllib.request.Request(url, headers={'Accept': 'text/csv', 'User-Agent': 'a37-exkalibur/1.0 (nicolas.brown@overstory.com)'})
    import csv, io
    for k in range(3):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                txt = r.read().decode('utf-8', 'replace')
            rows = list(csv.DictReader(io.StringIO(txt)))
            return [{'item': {'value': x['item']}, 'itemLabel': {'value': x['itemLabel']}, 'loc': {'value': x['loc']}} for x in rows if x.get('loc')]
        except Exception as e:
            print('retry', k, e, file=sys.stderr); time.sleep(10)
    return []
items = {}
# 8 boîtes de 2,9° de lat x 5,5° de lon autour du centre (rayon ~ 650 km)
for S in (lat0-5.8, lat0-2.9, lat0, lat0+2.9):
    for W in (lon0-11, lon0-5.5, lon0, lon0+5.5):
        b = fetch(S, S+2.9, W, W+5.5)
        for x in b:
            p = x['loc']['value'].strip('Point()').split(); lon, lat = float(p[0]), float(p[1])
            items[x['item']['value']] = (x['itemLabel']['value'], lat, lon)
        print(f"boîte S={S:.1f} W={W:.1f}: {len(b)} ; total {len(items)}", file=sys.stderr); time.sleep(2)
rows = []
for q, (lab, lat, lon) in items.items():
    az, _, d = G.inv(lon0, lat0, lon, lat); az %= 360; d /= 1000
    if d < 30: continue
    seat = int(((az - u) % 360)//u)  # 0..25 ; 24,25 = place du roi
    rows.append((lab, lat, lon, az, d, d/D, KN[seat] if seat < 24 else 'ROI'))
json.dump(rows, open(f'a37_anneaux_{name}.json', 'w'), ensure_ascii=False)
print(len(rows), 'fortifications à >30 km de', name)
print("Nombre d'objets par (siège, multiplicateur) à ±1 % du rayon [et ±0,3 %] :")
hdr = 'siège'.ljust(17) + ''.join(f"{m:>11s}" for m in MULTS)
print(hdr)
tot1 = tot03 = 0
for k in KN:
    line = k.ljust(17)
    for m, v in MULTS.items():
        n1 = sum(1 for r in rows if r[6] == k and abs(r[5]-v)/v <= .01)
        n03 = sum(1 for r in rows if r[6] == k and abs(r[5]-v)/v <= .003)
        tot1 += n1; tot03 += n03
        line += f"{n1:5d}[{n03:2d}]  "
    print(line)
print('total ±1 %:', tot1, ' total ±0,3 %:', tot03, ' moyenne par (siège,mult) ±1 %:', round(tot1/(24*len(MULTS)), 2), ' ±0,3 %:', round(tot03/(24*len(MULTS)), 2))
