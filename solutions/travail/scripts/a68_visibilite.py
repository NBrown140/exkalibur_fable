"""A68 - Visibilité depuis le sommet de la motte (+10 m, +25 m) et depuis la Rue du Rempart (+1,7 m)
des jonctions du secteur est et des points de référence, sur le LiDAR HD (profil 2 m, MNT et MNS).
Marge = angle de la cible (sol + 1,5 m) - angle maximal du relief intermédiaire. MNT : sol nu ; MNS : avec arbres.
Usage : python3 -I a68_visibilite.py <a64_jonctions.json> <sortie.json>
"""
import json, math, os, sys, time, urllib.request
import numpy as np

J = json.load(open(sys.argv[1])); OUT = sys.argv[2]
URL = ("https://data.geopf.fr/altimetrie/1.0/calcul/alti/rest/elevationLine.json?lon={a:.6f}|{b:.6f}&lat={c:.6f}|{d:.6f}"
       "&resource=ign_lidar_hd_mnx_mono_wld&sampling={n}&measures=true&profile_mode=simple")
OBS = {"tour": (45.42892, 6.03100, 408.1), "rue": (45.42977, 6.03118, 395.0)}
RE, K = 6371008.8, 0.13
sel = sorted([j for j in J if 85 <= j["az_tour"] <= 112 and j["d_tour"] <= 2600], key=lambda j: j["d_tour"])
pts = [(f"J{k:02d}", j["lat"], j["lon"]) for k, j in enumerate(sel)]
pts += [("K1", 45.42337, 6.04166), ("K2", 45.42204, 6.04783), ("K4", 45.41707, 6.05150), ("N1", 45.41630, 6.05584),
        ("TireLoup_BDTOPO", 45.42679, 6.05105), ("TireLoup_cadastre", 45.42589, 6.05370), ("Tapon_BDTOPO", 45.42965, 6.05384)]
res = json.load(open(OUT)) if os.path.exists(OUT) else {}
for nm, la, lo in pts:
    if nm in res:
        continue
    res[nm] = {}
    for on, (ola, olo, oz) in OBS.items():
        Dm = math.hypot((lo - olo) * 111320 * math.cos(math.radians(la)), (la - ola) * 111132)
        n = min(4000, int(Dm / 2) + 1)
        for k in range(8):
            try:
                d = json.load(urllib.request.urlopen(URL.format(a=olo, b=lo, c=ola, d=la, n=n), timeout=120)); break
            except Exception:
                time.sleep(10 * (k + 1))
        e = d["elevations"]
        s = np.linspace(0, Dm, len(e))
        mnt = np.array([x["measures"][0]["z"] for x in e]); mns = np.array([x["measures"][1]["z"] for x in e])
        curv = s * s * (1 - K) / (2 * RE)
        zt = mnt[-1] - curv[-1] + 1.5
        mid = (s > 40) & (s < Dm - 15)
        for hname, h in (("+10", 10.0), ("+25", 25.0)) if on == "tour" else (("+1,7", 1.7),):
            z0 = oz + h
            at = math.degrees(math.atan2(zt - z0, Dm))
            for lab, surf in (("MNT", mnt), ("MNS", mns)):
                ar = np.degrees(np.arctan2(surf[mid] - curv[mid] - z0, s[mid])).max()
                res[nm][f"{on}{hname}/{lab}"] = round(at - ar, 2)
        res[nm][f"d_{on}"] = round(Dm); res[nm][f"az_{on}"] = round((math.degrees(math.atan2((lo - olo) * math.cos(math.radians(la)), la - ola)) + 360) % 360, 1)
    print(nm, res[nm], flush=True)
    json.dump(res, open(OUT, "w"), indent=1)
