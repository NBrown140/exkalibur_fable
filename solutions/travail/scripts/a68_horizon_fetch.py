"""A68 - Profils radiaux LiDAR HD (MNT + MNS, Géoplateforme, API altimétrie) depuis la tour d'Avalon
et depuis la Rue du Rempart, azimuts 55-175 deg tous les 0,5 deg.
Segment A : 0-5 km, 1001 points (pas 5 m) ; segment B : 5-40 km, 701 points (pas 50 m).
Sortie : <out>/rays_<origine>.json  {az: {"A": [[d, mnt, mns],...], "B": [...]}}
Usage : python3 -I a68_horizon_fetch.py <dossier_sortie>
"""
import json, math, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

OUT = sys.argv[1]
ORIGINS = {"tour": (45.42892, 6.03100), "rue": (45.42977, 6.03118)}
R = 6371008.8
URL = ("https://data.geopf.fr/altimetrie/1.0/calcul/alti/rest/elevationLine.json?"
       "lon={lon0:.6f}|{lon1:.6f}&lat={lat0:.6f}|{lat1:.6f}&resource=ign_lidar_hd_mnx_mono_wld"
       "&sampling={n}&measures=true&profile_mode=simple")


def dest(lat, lon, az, d):
    p1, l1, t, dr = math.radians(lat), math.radians(lon), math.radians(az), d / R
    p2 = math.asin(math.sin(p1) * math.cos(dr) + math.cos(p1) * math.sin(dr) * math.cos(t))
    l2 = l1 + math.atan2(math.sin(t) * math.sin(dr) * math.cos(p1), math.cos(dr) - math.sin(p1) * math.sin(p2))
    return math.degrees(p2), math.degrees(l2)


def fetch(lat0, lon0, az, d0, d1, n):
    a = dest(lat0, lon0, az, d0) if d0 > 0 else (lat0, lon0)
    b = dest(lat0, lon0, az, d1)
    url = URL.format(lat0=a[0], lon0=a[1], lat1=b[0], lon1=b[1], n=n)
    for k in range(5):
        try:
            d = json.load(urllib.request.urlopen(url, timeout=120))
            res = []
            for i, e in enumerate(d["elevations"]):
                dist = d0 + (d1 - d0) * i / (n - 1)
                m = e.get("measures") or [{"z": e["z"]}, {"z": e["z"]}]
                res.append([round(dist, 1), m[0]["z"], m[1]["z"]])
            return res
        except Exception as ex:  # noqa
            time.sleep(3 * (k + 1))
    raise RuntimeError(url)


def job(args):
    name, az = args
    lat0, lon0 = ORIGINS[name]
    return name, az, {"A": fetch(lat0, lon0, az, 0, 5000, 1001), "B": fetch(lat0, lon0, az, 5000, 40000, 701)}


if __name__ == "__main__":
    azs = [55 + 0.5 * i for i in range(241)]  # 55-175 deg
    for name in ORIGINS:
        fn = os.path.join(OUT, f"rays_{name}.json")
        done = json.load(open(fn)) if os.path.exists(fn) else {}
        todo = [(name, az) for az in azs if f"{az:.1f}" not in done]
        with ThreadPoolExecutor(5) as ex:
            for k, (nm, az, r) in enumerate(ex.map(job, todo)):
                done[f"{az:.1f}"] = r
                if k % 20 == 0:
                    json.dump(done, open(fn, "w")); print(name, az, flush=True)
        json.dump(done, open(fn, "w"))
        print("fini", name, len(done), flush=True)
