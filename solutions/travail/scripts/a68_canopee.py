"""A68 - Ouverture du couvert autour des jonctions (MNH LiDAR HD, API altimétrie Géoplateforme, POST).
Grille 2 m sur +-50 m autour de chaque point. Mesures : part du sol à MNH<2 m / <5 m dans 15 m et 50 m,
surface de la trouée (MNH<3 m) connexe au point, MNT au point.
Usage : python3 -I a68_canopee.py <a64_jonctions.json> <sortie.json>
"""
import json, math, os, sys, time, urllib.request
import numpy as np
from scipy import ndimage

URL = "https://data.geopf.fr/altimetrie/1.0/calcul/alti/rest/elevation.json"
TOUR = (45.42892, 6.03100)


def grid(lat0, lon0, half=50, step=2):
    ky, kx = 111132.0, 111320 * math.cos(math.radians(lat0))
    ys = np.arange(-half, half + 1, step)
    pts = [(lat0 + dy / ky, lon0 + dx / kx) for dy in ys for dx in ys]
    out = []
    for i in range(0, len(pts), 2000):
        ch = pts[i:i + 2000]
        body = json.dumps({"lon": "|".join("%.7f" % p[1] for p in ch), "lat": "|".join("%.7f" % p[0] for p in ch),
                           "resource": "ign_lidar_hd_mnx_mono_wld", "measures": "true", "zonly": "false"}).encode()
        req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json"})
        for k in range(8):
            try:
                d = json.load(urllib.request.urlopen(req, timeout=180)); break
            except Exception:
                time.sleep(10 * (k + 1))
        out += [[m["z"] for m in e["measures"]] for e in d["elevations"]]
    a = np.array(out).reshape(len(ys), len(ys), 3)
    return ys, a


def metrics(ys, a):
    h = a[:, :, 2]
    X, Y = np.meshgrid(ys, ys)
    r = np.hypot(X, Y)
    c = len(ys) // 2
    open3 = h < 3
    lab, n = ndimage.label(open3)
    # trouée connexe au point (ou à moins de 6 m)
    near = lab[(r <= 6) & open3]
    area = 0
    if near.size:
        ids = set(near.tolist()) - {0}
        area = sum((lab == i).sum() for i in ids) * 4.0
    return dict(f2_15=round(float((h[r <= 15] < 2).mean()), 2), f5_15=round(float((h[r <= 15] < 5).mean()), 2),
                f2_50=round(float((h[r <= 50] < 2).mean()), 2), h_med15=round(float(np.median(h[r <= 15])), 1),
                h_pt=round(float(h[c, c]), 1), trouee_m2=round(area), mnt=round(float(a[c, c, 0]), 1))


if __name__ == "__main__":
    J = json.load(open(sys.argv[1]))
    sel = [j for j in J if 85 <= j["az_tour"] <= 112 and j["d_tour"] <= 2600]
    refs = {"K1": (45.42337, 6.04166), "K2": (45.42204, 6.04783), "K4": (45.41707, 6.05150), "N1": (45.41630, 6.05584),
            "TireLoup_BDTOPO": (45.42679, 6.05105)}
    pts = [(f"J{k:02d}", j["lat"], j["lon"]) for k, j in enumerate(sorted(sel, key=lambda j: j["d_tour"]))]
    pts += [(k, v[0], v[1]) for k, v in refs.items()]
    res = json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else {}
    for name, la, lo in pts:
        if name in res:
            continue
        ys, a = grid(la, lo)
        res[name] = dict(lat=la, lon=lo, **metrics(ys, a))
        np.save(sys.argv[2].replace(".json", f"_{name}.npy"), a)
        print(name, res[name], flush=True)
        json.dump(res, open(sys.argv[2], "w"), indent=1)
    json.dump(res, open(sys.argv[2], "w"), indent=1)
