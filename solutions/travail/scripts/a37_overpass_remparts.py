"""A37 — pour chaque arrivée (Montsalvage x siège x multiplicateur), interroger Overpass :
murs de ville / châteaux / forts / ruines dans un rayon donné. Pose les requêtes par paquets.
Usage : uv run --with pyproj --with numpy python -I a37_overpass_remparts.py <arrivees.json> <rayon_m> <mults séparés par virgules> <modèle 26|25> [monts filtre]
"""
import sys, json, time, urllib.request, urllib.parse
arr = json.load(open(sys.argv[1]))
radius = int(sys.argv[2]); mults = sys.argv[3].split(','); model = int(sys.argv[4])
montf = sys.argv[5] if len(sys.argv) > 5 else ''
pts = [o for o in arr if o['mult'] in mults and o['model'] == model and montf in o['mont']]
print(len(pts), 'points')
URLS = ['https://overpass.kumi.systems/api/interpreter', 'https://overpass-api.de/api/interpreter', 'https://overpass.private.coffee/api/interpreter']
def query(batch):
    parts = []
    for i, o in enumerate(batch):
        a = f"(around:{radius},{o['lat']},{o['lon']})"
        parts.append(f'nwr["historic"~"^(castle|city_wall|citywalls|fort|fortification|ruins|tower|castle_wall|archaeological_site)$"]{a};'
                     f'nwr["barrier"="city_wall"]{a};nwr["castle_type"]{a};')
    q = "[out:json][timeout:120];(" + "".join(parts) + ");out tags center 400;"
    data = urllib.parse.urlencode({'data': q}).encode()
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(URLS[k % len(URLS)], data=data, headers={'User-Agent': 'a37-exkalibur/1.0'}), timeout=120) as r:
                return json.load(r)
        except Exception as e:
            print('retry', k, e); time.sleep(15*(k+1))
    return {'elements': []}
from pyproj import Geod
G = Geod(ellps='WGS84')
res = []
B = 6
for i in range(0, len(pts), B):
    batch = pts[i:i+B]
    js = query(batch)
    els = js.get('elements', [])
    for o in batch:
        found = []
        for e in els:
            lat = e.get('lat') or e.get('center', {}).get('lat'); lon = e.get('lon') or e.get('center', {}).get('lon')
            if lat is None: continue
            _, _, d = G.inv(o['lon'], o['lat'], lon, lat)
            if d <= radius:
                t = e.get('tags', {})
                found.append((round(d/1000, 1), t.get('name', '?'), t.get('historic') or t.get('barrier') or t.get('castle_type')))
        found.sort()
        o2 = dict(o); o2['remparts'] = found[:12]
        res.append(o2)
        print(f"{o['mont'][:10]:10s} {o['knight']:16s} az={o['az']:6.1f} x{o['mult']:4s} ({o['lat']},{o['lon']}) -> {found[:6]}")
    time.sleep(2)
json.dump(res, open(f'a37_remparts_{model}_{radius}.json', 'w'), ensure_ascii=False, indent=0)
