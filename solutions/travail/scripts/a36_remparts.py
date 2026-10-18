"""A36 - Pour chaque arrivee (CSV de a36_geometrie.py) situee dans les six pays, interroge Overpass
(OpenStreetMap) pour lister les remparts / murs de ville / portes / chateaux / forts a moins de R km.
Usage : uv run --with requests python -I a36_remparts.py <combos.csv> <montsalvage> <rayon_m> <sortie.json> [orient]
"""
import sys, csv, json, time, math
import requests

OVERPASS_LIST = ['https://overpass-api.de/api/interpreter', 'https://overpass.kumi.systems/api/interpreter', 'https://overpass.private.coffee/api/interpreter']
HEADERS = {'User-Agent': 'exkalibur-a36-research/1.0 (contact: nicolas.brown@overstory.com)'}
TAGS = ['["historic"="citywalls"]', '["barrier"="city_wall"]', '["historic"="city_gate"]',
        '["historic"="castle"]', '["historic"="fort"]', '["historic"="castle_wall"]', '["castle_type"]',
        '["historic"="tower"]', '["wall"="castle_wall"]', '["historic"="ruins"]["ruins"="castle"]']

def main():
    path, mont, radius, out_path = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    orient_filter = sys.argv[5] if len(sys.argv) > 5 else None
    rows = [r for r in csv.DictReader(open(path, encoding='utf-8'))
            if r['montsalvage'] == mont and r['pays'] in ('Portugal', 'Spain', 'Andorra', 'France', 'United Kingdom', 'Ireland')
            and (orient_filter is None or r['orient'] == orient_filter)]
    print(len(rows), 'arrivees a verifier')
    results = {}
    batch = 40
    for i in range(0, len(rows), batch):
        chunk = rows[i:i + batch]
        parts = []
        for r in chunk:
            for t in TAGS:
                parts.append(f'nwr{t}(around:{radius},{r["lat"]},{r["lon"]});')
        q = f'[out:json][timeout:180];({"".join(parts)});out center tags;'
        for attempt in range(6):
            try:
                resp = requests.post(OVERPASS_LIST[attempt % len(OVERPASS_LIST)], data={'data': q}, headers=HEADERS, timeout=240)
                if resp.status_code == 200:
                    data = resp.json(); break
                print('HTTP', resp.status_code, resp.text[:200]); time.sleep(20 * (attempt + 1))
            except Exception as e:
                print('err', e); time.sleep(20 * (attempt + 1))
        else:
            raise SystemExit('Overpass indisponible')
        feats = []
        for el in data.get('elements', []):
            lat = el.get('lat') or el.get('center', {}).get('lat')
            lon = el.get('lon') or el.get('center', {}).get('lon')
            if lat is None: continue
            feats.append((lat, lon, el.get('tags', {})))
        for r in chunk:
            la, lo = float(r['lat']), float(r['lon'])
            near = []
            for lat, lon, tags in feats:
                d = math.hypot((lon - lo) * math.cos(math.radians(la)) * 111.32, (lat - la) * 111.32)
                if d <= radius / 1000 + 0.05:
                    near.append({'d_km': round(d, 2), 'name': tags.get('name', '?'),
                                 'historic': tags.get('historic', ''), 'barrier': tags.get('barrier', ''),
                                 'castle_type': tags.get('castle_type', ''), 'ruins': tags.get('ruins', '')})
            near.sort(key=lambda x: x['d_km'])
            key = f"{r['orient']}|{r['siege']}|{r['chevalier']}|{r['k']}"
            results[key] = {'lat': la, 'lon': lo, 'pays': r['pays'], 'ville': r['ville_proche'], 'features': near}
        print(f'  lot {i//batch+1}: {len(feats)} objets OSM')
        time.sleep(3)
    json.dump(results, open(out_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # resume
    for key, v in results.items():
        walls = [f for f in v['features'] if f['historic'] in ('citywalls', 'city_gate', 'castle_wall') or f['barrier'] == 'city_wall' or f['castle_type'] in ('defensive', 'fortress', 'stately', 'castrum')]
        if walls:
            print(key, v['pays'], v['ville'], '->', '; '.join(f"{w['name']} ({w['historic'] or w['barrier']}{'/'+w['castle_type'] if w['castle_type'] else ''}, {w['d_km']} km)" for w in walls[:6]))

if __name__ == '__main__':
    main()
