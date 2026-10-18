"""A37 — balayage inverse : toutes les fortifications Wikidata (sous-classes de Q57821, murs Q16748868/Q57346,
oppida Q744099) dans une boîte, puis filtre par secteur d'azimut depuis Montsalvage ; ratio d/d_E10 et
proximité d'un multiplicateur « remarquable ».
Usage : uv run --with pyproj python -I a37_secteur_wikidata.py <lat> <lon> <az_min> <az_max> <dmax_km> [nom]
"""
import sys, json, math, time, urllib.request, urllib.parse
from pyproj import Geod
G = Geod(ellps='WGS84')
lat0, lon0, a1, a2, dmax = map(float, sys.argv[1:6]); name = sys.argv[6] if len(sys.argv) > 6 else 'mont'
D = 193.2; PHI = (1+5**0.5)/2
MULTS = {'1': 1, '1,5': 1.5, '1,6': 1.6, 'phi': PHI, '2': 2, 'phi2': PHI**2, 'e': math.e, '3': 3, 'pi': math.pi, '0,5': .5, 'rac2': 2**.5, '4': 4}
# boîte englobante du secteur
pts = [G.fwd(lon0, lat0, a, d*1000) for a in (a1, (a1+a2)/2, a2) for d in (0, dmax)]
lats = [p[1] for p in pts]+[lat0]; lons = [p[0] for p in pts]+[lon0]
S, N, W, E = min(lats)-.1, max(lats)+.1, min(lons)-.1, max(lons)+.1
Q = '''SELECT DISTINCT ?item ?itemLabel ?classLabel ?loc WHERE {
 SERVICE wikibase:box { ?item wdt:P625 ?loc . bd:serviceParam wikibase:cornerSouthWest "Point(%f %f)"^^geo:wktLiteral . bd:serviceParam wikibase:cornerNorthEast "Point(%f %f)"^^geo:wktLiteral . }
 ?item wdt:P31 ?class . { ?class wdt:P279* wd:Q16748868 } UNION { ?class wdt:P279* wd:Q57346 } UNION { ?class wdt:P279* wd:Q23413 }
 SERVICE wikibase:label { bd:serviceParam wikibase:language "fr,en,es,pt". } } LIMIT 20000''' % (W, S, E, N)
url = 'https://query.wikidata.org/sparql?' + urllib.parse.urlencode({'query': Q})
req = urllib.request.Request(url, headers={'Accept': 'application/sparql-results+json', 'User-Agent': 'a37-exkalibur/1.0 (nicolas.brown@overstory.com)'})
with urllib.request.urlopen(req, timeout=300) as r:
    b = json.loads(r.read().decode('utf-8'), strict=False)['results']['bindings']
print(len(b), 'éléments dans la boîte', (S, N, W, E), file=sys.stderr)
rows = []
for x in b:
    p = x['loc']['value'].strip('Point()').split(); lon, lat = float(p[0]), float(p[1])
    az, _, d = G.inv(lon0, lat0, lon, lat); az %= 360; d /= 1000
    if a1 <= az <= a2 and 20 < d <= dmax:
        r = d/D
        best = min(MULTS.items(), key=lambda kv: abs(kv[1]-r))
        rows.append((abs(best[1]-r)/best[1]*100, best[0], r, az, d, x['itemLabel']['value'], x['classLabel']['value'], lat, lon))
rows.sort()
json.dump(rows, open(f'a37_secteur_{name}_{int(a1)}_{int(a2)}.json', 'w'), ensure_ascii=False)
print(f"{len(rows)} fortifications dans le secteur [{a1},{a2}] ≤ {dmax} km depuis {name}")
for r in rows[:60]:
    print(f"écart {r[0]:5.2f}% x{r[1]:5s} ratio={r[2]:.3f} az={r[3]:6.1f} d={r[4]:6.1f} {r[5]} [{r[6]}] ({r[7]:.4f},{r[8]:.4f})")
