"""A68 - Clairières et prés enclavés du secteur est : taches ouvertes (MNH LiDAR < 2 m) de 200 m² et plus,
dont l'anneau de 20 m est boisé à 80 % ou plus, entre 85 et 112 deg et 900-2 600 m de la tour.
Usage : python3 -I a68_clairieres.py <secteur.npz> <a64_jonctions.json> <topo_cours_d_eau.json> <sortie.json>
"""
import json, math, sys
import numpy as np
from scipy import ndimage
from shapely.geometry import shape, Point

Z = np.load(sys.argv[1]); lats, lons, mnh, mnt = Z["lats"], Z["lons"], Z["mnh"], Z["mnt"]
J = json.load(open(sys.argv[2])); H = [shape(f["geometry"]) for f in json.load(open(sys.argv[3]))["features"]]
T = (45.42892, 6.03100); kx = 111320 * math.cos(math.radians(45.426)); ky = 111132.0
op = mnh < 2.0
lab, n = ndimage.label(op)
forest = mnh > 5.0
out = []
for i in range(1, n + 1):
    m = lab == i; area = m.sum() * 100.0
    if area < 200:
        continue
    ring = ndimage.binary_dilation(m, iterations=2) & ~m
    fr = forest[ring].mean() if ring.any() else 0
    yy, xx = np.nonzero(m); la = float(lats[yy].mean()); lo = float(lons[xx].mean())
    x = (lo - T[1]) * kx; y = (la - T[0]) * ky; d = math.hypot(x, y); az = (math.degrees(math.atan2(x, y)) + 360) % 360
    if not (85 <= az <= 112 and 900 <= d <= 2600) or fr < 0.8:
        continue
    p = Point(lo, la)
    dh = min(h.distance(p) for h in H) * 78000
    dj = min(math.hypot((j["lon"] - lo) * kx, (j["lat"] - la) * ky) for j in J)
    out.append(dict(lat=round(la, 5), lon=round(lo, 5), aire_m2=area, anneau_boise=round(float(fr), 2), d_tour=round(d), az=round(az, 1),
                    d_cours_eau_nomme=round(dh), d_jonction=round(dj), alt=round(float(mnt[yy, xx].mean()))))
out.sort(key=lambda r: -r["aire_m2"])
for r in out:
    print(r)
json.dump(out, open(sys.argv[4], "w"), indent=1)
