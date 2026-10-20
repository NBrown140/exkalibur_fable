"""A68 - Horizon réel (LiDAR HD MNT et MNS) et azimut du premier rayon du soleil vu du chemin de rempart.
Entrées : rays_tour.json, rays_rue.json (a68_horizon_fetch.py). Sorties : horizon_*.json, lever_*.json.
Usage : python3 -I a68_lever.py <dossier_rays>
"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a68_soleil as S

D = sys.argv[1] if len(sys.argv) > 1 else "."
RE, K = 6371008.8, 0.13
OBS = {  # nom : (fichier, lat, lon, altitude oeil, distance mini ignorée)
    "tour+10": ("tour", 45.42892, 6.03100, 408.1 + 10.0, 60.0),
    "tour+25": ("tour", 45.42892, 6.03100, 408.1 + 25.0, 60.0),
    "rue+1,7": ("rue", 45.42977, 6.03118, 395.0 + 1.7, 60.0),
}


def horizon(rays, zobs, dmin, surf):
    """surf=1 : MNT (sol nu) ; surf=2 : MNS (houppiers, toits). Renvoie az, h (deg), d (m) du point limitant."""
    azs = sorted(rays, key=float)
    out = []
    for a in azs:
        pts = rays[a]["A"] + rays[a]["B"]
        d = np.array([p[0] for p in pts]); z = np.array([p[surf] for p in pts], dtype=float)
        ok = (d >= dmin) & (z > -1000)
        d, z = d[ok], z[ok]
        ze = z - d * d * (1 - K) / (2 * RE)
        ang = np.degrees(np.arctan2(ze - zobs, d))
        i = int(ang.argmax())
        out.append((float(a), float(ang[i]), float(d[i]), float(z[i])))
    return out


def first_ray(hz, lat, lon, y, m, d, julian=False):
    """Premier instant où le bord supérieur apparent dépasse l'horizon ; renvoie az, heure UT, h vraie du centre."""
    az_h = np.array([h[0] for h in hz]); h_h = np.array([h[1] for h in hz])
    jd0 = S.jd_from_date(y, m, d, 3.0, julian)
    prev = None
    for k in range(0, 8 * 3600, 20):  # 3 h-11 h UT
        jd = jd0 + k / 86400.0
        az, alt, sd = S.sun_azalt(jd, lat, lon)
        if az < az_h[0] or az > az_h[-1]:
            continue
        H = float(np.interp(az, az_h, h_h))
        top = S.apparent_alt(alt) + sd
        if top >= H:
            # affinage à la seconde
            for s in range(-20, 1):
                jd2 = jd + s / 86400.0
                az2, alt2, sd2 = S.sun_azalt(jd2, lat, lon)
                if S.apparent_alt(alt2) + sd2 >= float(np.interp(az2, az_h, h_h)):
                    return az2, 3.0 + (k + s) / 3600.0, alt2
            return az, 3.0 + k / 3600.0, alt
    return None


if __name__ == "__main__":
    import datetime
    res = {}
    for name, (f, lat, lon, zobs, dmin) in OBS.items():
        rays = json.load(open(os.path.join(D, f"rays_{f}.json")))
        for surf, lab in ((1, "MNT"), (2, "MNS")):
            hz = horizon(rays, zobs, dmin, surf)
            key = f"{name}/{lab}"
            days = []
            t = datetime.date(2026, 1, 1)
            while t.year == 2026:
                r = first_ray(hz, lat, lon, t.year, t.month, t.day)
                days.append((t.isoformat(), round(r[0], 2), round(r[1], 3), round(r[2], 2)) if r else (t.isoformat(), None, None, None))
                t += datetime.timedelta(days=1)
            res[key] = dict(horizon=hz, jours=days)
            print(key, "fait", flush=True)
    json.dump(res, open(os.path.join(D, "lever_2026.json"), "w"))
