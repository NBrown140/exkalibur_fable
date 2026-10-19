"""A52 — horizon du chemin de rempart (Rue du Rempart, 45.42977 N, 6.03118 E) sur 360°, au pas de 1°,
d'après le MNT européen 25 m (EU-DEM) interrogé sur opentopodata.org (100 points par requête, une requête par seconde).
Hauteur angulaire corrigée de la courbure terrestre et de la réfraction (k = 0,13), observateur à 2 m au-dessus du sol.
Les réponses sont gardées dans un cache JSON pour ne jamais interroger deux fois le même point.
Usage : python -I a52_horizon360.py <cache.json> <horizon360.json>"""
import sys, json, math, time, os, urllib.request

CACHE, OUT = sys.argv[1:3]
R = 6371008.8
LAT, LON = 45.42977, 6.03118
DISTS = [50, 100, 150, 200, 300, 400, 500, 650, 800, 1000, 1250, 1500, 1800, 2200, 2700, 3300, 4000, 5000,
         6000, 7500, 9000, 11000, 13000, 15000, 18000, 21000, 25000, 30000, 36000, 43000, 50000]
AZS = list(range(0, 360))

def dest(lat, lon, brg, d):
    la1, lo1, b, dr = math.radians(lat), math.radians(lon), math.radians(brg), d / R
    la2 = math.asin(math.sin(la1) * math.cos(dr) + math.cos(la1) * math.sin(dr) * math.cos(b))
    lo2 = lo1 + math.atan2(math.sin(b) * math.sin(dr) * math.cos(la1), math.cos(dr) - math.sin(la1) * math.sin(la2))
    return round(math.degrees(la2), 6), round(math.degrees(lo2), 6)

pts = [(LAT, LON)] + [dest(LAT, LON, a, d) for a in AZS for d in DISTS]
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
todo = [p for p in dict.fromkeys(pts) if f"{p[0]},{p[1]}" not in cache]
print(f"{len(pts)} points, {len(todo)} à demander ({math.ceil(len(todo) / 100)} requêtes)", flush=True)
for i in range(0, len(todo), 100):
    chunk = todo[i:i + 100]
    url = "https://api.opentopodata.org/v1/eudem25m?locations=" + "|".join(f"{a},{b}" for a, b in chunk)
    for essai in range(5):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                data = json.load(r)
            if data.get("status") != "OK": raise RuntimeError(data.get("error"))
            break
        except Exception as e:
            print("  nouvel essai", essai, e, flush=True); time.sleep(3 + 3 * essai); data = None
    if data is None: sys.exit(f"échec à la requête {i // 100}")
    for (a, b), res in zip(chunk, data["results"]):
        cache[f"{a},{b}"] = res["elevation"]
    json.dump(cache, open(CACHE, "w"))
    if (i // 100) % 10 == 0: print(f"  {i + len(chunk)} / {len(todo)}", flush=True)
    time.sleep(1.1)

z0 = cache[f"{LAT},{LON}"] + 2.0
hor = {}
for a in AZS:
    best, bd = -90.0, 0
    for d in DISTS:
        z = cache[f"{dest(LAT, LON, a, d)[0]},{dest(LAT, LON, a, d)[1]}"]
        if z is None: continue
        ang = math.degrees(math.atan2(z - z0 - d * d / (2 * R) * 0.87, d))
        if ang > best: best, bd = ang, d
    hor[a] = (round(best, 2), bd)
json.dump({"z0": z0, "source": "opentopodata eudem25m", "horizon": hor}, open(OUT, "w"))
print("z0", z0)
for a in range(0, 360, 15): print(a, hor[a])
