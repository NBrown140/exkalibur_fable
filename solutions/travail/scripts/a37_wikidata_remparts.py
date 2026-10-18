"""A37 — remplaçant d'Overpass (injoignable) : pour chaque arrivée, interroger Wikidata (SPARQL,
wikibase:around) : fortifications (sous-classes de Q57821 : châteaux, murs de ville, forts, oppida...),
murs de ville Q16748868, murailles Q57346, dans un rayon donné (km).
Usage : uv run --with pyproj python -I a37_wikidata_remparts.py <arrivees.json> <rayon_km> <mults> <modèle> [filtre mont]
"""
import sys, json, time, urllib.request, urllib.parse
arr = json.load(open(sys.argv[1]))
radius = float(sys.argv[2]); mults = sys.argv[3].split(';'); model = int(sys.argv[4])
montf = sys.argv[5] if len(sys.argv) > 5 else ''
pts = [o for o in arr if o['mult'] in mults and o['model'] == model and montf in o['mont']]
print(len(pts), 'points', flush=True)
Q = '''SELECT DISTINCT ?item ?itemLabel ?classLabel ?loc WHERE {
 SERVICE wikibase:around { ?item wdt:P625 ?loc . bd:serviceParam wikibase:center "Point(%f %f)"^^geo:wktLiteral . bd:serviceParam wikibase:radius "%f" . }
 ?item wdt:P31 ?class .
 { ?class wdt:P279* wd:Q57821 } UNION { ?class wdt:P279* wd:Q16748868 } UNION { ?class wdt:P279* wd:Q57346 } UNION { ?class wdt:P279* wd:Q744099 }
 SERVICE wikibase:label { bd:serviceParam wikibase:language "fr,en,es,pt". }
} LIMIT 40'''
def ask(lat, lon):
    q = Q % (lon, lat, radius)
    url = 'https://query.wikidata.org/sparql?' + urllib.parse.urlencode({'query': q})
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'Accept': 'application/sparql-results+json', 'User-Agent': 'a37-exkalibur/1.0 (nicolas.brown@overstory.com)'}), timeout=90) as r:
                return json.load(r)['results']['bindings']
        except Exception as e:
            print('retry', k, e, flush=True); time.sleep(5*(k+1))
    return []
from pyproj import Geod
G = Geod(ellps='WGS84')
res = []
for o in pts:
    b = ask(o['lat'], o['lon'])
    found = {}
    for x in b:
        p = x['loc']['value'].strip('Point()').split()
        lon, lat = float(p[0]), float(p[1])
        _, _, d = G.inv(o['lon'], o['lat'], lon, lat)
        name = x['itemLabel']['value']
        if name not in found or found[name][0] > d/1000:
            found[name] = (round(d/1000, 1), x['classLabel']['value'])
    fl = sorted((v[0], k, v[1]) for k, v in found.items())
    o2 = dict(o); o2['remparts'] = fl; res.append(o2)
    print(f"{o['mont'][:10]:10s} {o['knight']:16s} az={o['az']:6.1f} x{o['mult']:4s} {o['dist_km']:6.1f}km ({o['lat']},{o['lon']}) -> {fl[:5]}", flush=True)
    time.sleep(1.0)
json.dump(res, open(f'a37_wd_{montf[:4] or "all"}_{model}_{int(radius)}km.json', 'w'), ensure_ascii=False, indent=0)
