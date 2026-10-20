"""A68 - Carte MNT/MNS/MNH (LiDAR HD, API altimétrie, POST) du secteur est (Tire-Loup, Grande Côte, Tapon), pas 10 m.
Usage : python3 -I a68_mnh_secteur.py <sortie.npz>
"""
import json, math, sys, time, urllib.request
import numpy as np

URL = "https://data.geopf.fr/altimetrie/1.0/calcul/alti/rest/elevation.json"
LA0, LA1, LO0, LO1, STEP = 45.4185, 45.4335, 6.0380, 6.0680, 10.0
ky, kx = 111132.0, 111320 * math.cos(math.radians(45.426))
lats = np.arange(LA0, LA1, STEP / ky); lons = np.arange(LO0, LO1, STEP / kx)
pts = [(la, lo) for la in lats for lo in lons]
out = []
for i in range(0, len(pts), 2000):
    ch = pts[i:i + 2000]
    body = json.dumps({"lon": "|".join("%.6f" % p[1] for p in ch), "lat": "|".join("%.6f" % p[0] for p in ch),
                       "resource": "ign_lidar_hd_mnx_mono_wld", "measures": "true", "zonly": "false"}).encode()
    for k in range(8):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json"}), timeout=180)); break
        except Exception:
            time.sleep(10 * (k + 1))
    out += [[m["z"] for m in e["measures"]] for e in d["elevations"]]
    print(i, flush=True)
a = np.array(out).reshape(len(lats), len(lons), 3)
np.savez_compressed(sys.argv[1], lats=lats, lons=lons, mnt=a[:, :, 0], mns=a[:, :, 1], mnh=a[:, :, 2])
