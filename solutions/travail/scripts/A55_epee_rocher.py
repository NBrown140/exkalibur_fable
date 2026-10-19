"""A55 — L'épée d'E1, son « rocher » et la grande roche d'E12 : tests géométriques.

Sphère (comme Google Maps / MyMaps) et ellipsoïde WGS84 (pyproj.Geod) quand utile.
Usage : python3 A55_epee_rocher.py
"""
import math
import numpy as np
from pyproj import Geod

G = Geod(ellps="WGS84")
R = 6371.0088

P = {
    "Leon": (42.5993, -5.5672),
    "Montsegur": (42.8756, 1.8325),
    "Valence": (39.4756, -0.3753),
    "Urquhart": (57.3241, -4.4420),
    "SaintPalais": (43.3290, -1.0330),
    "Tour_Avalon": (45.4291, 6.0308),
    "Rue_Rempart": (45.42977, 6.03118),
    "Pierre_St_Martin_col": (42.9733, -0.7594),
    "Pic_Anie": (42.9469, -0.7183),
    "Lescun": (42.9283, -0.6339),
}
LOC = {
    "K1": (45.42337, 6.04166),
    "K4": (45.41707, 6.05150),
    "cascade_K1_M3": (45.42364, 6.04402),
    "cascade_K4": (45.41678, 6.05047),
    "ressaut_K1_M4": (45.42288, 6.04469),
    "ressaut_K1_M2": (45.42496, 6.04075),
    "fouille_1": (45.42371, 6.04419),
}


def xyz(lat, lon):
    la, lo = math.radians(lat), math.radians(lon)
    return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])


def ll(v):
    v = v / np.linalg.norm(v)
    return math.degrees(math.asin(v[2])), math.degrees(math.atan2(v[1], v[0]))


def dist_sph(a, b):
    return R * math.acos(max(-1, min(1, float(np.dot(xyz(*a), xyz(*b))))))


def az_sph(a, b):
    la1, lo1 = map(math.radians, a)
    la2, lo2 = map(math.radians, b)
    y = math.sin(lo2 - lo1) * math.cos(la2)
    x = math.cos(la1) * math.sin(la2) - math.sin(la1) * math.cos(la2) * math.cos(lo2 - lo1)
    return (math.degrees(math.atan2(y, x)) + 360) % 360


def geod(a, b):
    az1, az2, d = G.inv(a[1], a[0], b[1], b[0])
    return az1 % 360, az2 % 360, d


def xtrack(p, a, b):
    """distance (km) de p au grand cercle (a, b), + à gauche de a->b ;
    abscisse (km) du pied de la perpendiculaire le long de a->b."""
    n = np.cross(xyz(*a), xyz(*b))
    n /= np.linalg.norm(n)
    s = math.asin(float(np.dot(xyz(*p), n)))
    foot = xyz(*p) - math.sin(s) * n
    along = R * math.atan2(float(np.dot(np.cross(xyz(*a), foot), n)), float(np.dot(xyz(*a), foot)))
    return R * s, along


def crossing(a1, b1, a2, b2):
    n1 = np.cross(xyz(*a1), xyz(*b1))
    n2 = np.cross(xyz(*a2), xyz(*b2))
    c = np.cross(n1, n2)
    c /= np.linalg.norm(c)
    if np.dot(c, xyz(*a1) + xyz(*b1)) < 0:
        c = -c
    return ll(c)


def rotation_mapping(a, b, a2, b2):
    """Rotation de la sphère qui envoie a sur a2 et la direction a->b sur a2->b2."""
    def frame(p, q):
        e1 = xyz(*p)
        n = np.cross(e1, xyz(*q))
        n /= np.linalg.norm(n)
        e2 = np.cross(n, e1)
        return np.vstack([e1, e2, n]).T
    return frame(a2, b2) @ frame(a, b).T


def main():
    out = []
    pr = lambda *s: out.append(" ".join(str(x) for x in s))

    pr("== 1. L'épée d'E1 et son « rocher » ==")
    X = crossing(P["Leon"], P["Montsegur"], P["Valence"], P["Urquhart"])
    pr(f"croisement garde/lame : {X[0]:.4f} N, {X[1]:.4f} E")
    for k in ["Leon", "Montsegur", "Valence", "Urquhart", "SaintPalais", "Pierre_St_Martin_col", "Pic_Anie", "Lescun"]:
        pr(f"  croisement -> {k:22s} {dist_sph(X, P[k]):7.1f} km, cap {az_sph(X, P[k]):6.1f}")
    g = dist_sph(P["Leon"], P["Montsegur"])
    lm = dist_sph(P["Valence"], P["Urquhart"])
    pr(f"garde WGS84 {geod(P['Leon'], P['Montsegur'])[2]/1000:.1f} km, Saint-Palais->tour WGS84 {geod(P['SaintPalais'], P['Tour_Avalon'])[2]/1000:.1f} km")
    pr(f"garde {g:.1f} km ; lame {lm:.1f} km ; León->croisement {dist_sph(P['Leon'], X):.1f} km ({dist_sph(P['Leon'], X)/g:.3f} de la garde)")
    pr(f"Valence->croisement {dist_sph(P['Valence'], X):.1f} km ; croisement->Urquhart {dist_sph(X, P['Urquhart']):.1f} km")
    a_g = az_sph(X, P["Montsegur"]); a_l = az_sph(X, P["Urquhart"])
    pr(f"au croisement : cap vers Montségur {a_g:.2f}, vers Urquhart {a_l:.2f}, angle garde/lame {((a_g - a_l) % 360):.2f}")
    pr(f"cap de la lame au départ de Valence {az_sph(P['Valence'], P['Urquhart']):.2f} ; de la garde au départ de León {az_sph(P['Leon'], P['Montsegur']):.2f}")
    sp_x, sp_al = xtrack(P["SaintPalais"], P["Valence"], P["Urquhart"])
    pr(f"Saint-Palais : {sp_x:+.2f} km de la lame, à {sp_al:.1f} km de Valence le long de la lame")

    pr("\n== 2. L'épée d'E1 passe-t-elle près d'Avalon ? ==")
    T = P["Tour_Avalon"]
    for name, (a, b) in {"garde León-Montségur prolongée": (P["Leon"], P["Montsegur"]),
                         "lame Valence-Urquhart prolongée": (P["Valence"], P["Urquhart"])}.items():
        x, al = xtrack(T, a, b)
        pr(f"  tour -> {name}: écart {x:+.1f} km, pied à {al:.0f} km de l'origine")
    for k in ["Leon", "Montsegur", "Valence", "Urquhart", "SaintPalais"]:
        az1, _, d = geod(T, P[k])
        pr(f"  tour -> {k:12s} {d/1000:7.1f} km, cap {az1:6.1f}")
    pr(f"  tour -> croisement {dist_sph(T, X):.1f} km, cap {az_sph(T, X):.1f}")

    pr("\n== 3. Épée redéployée en bloc, la garde posée sur l'ultime traversée ==")
    cases = {"León->Saint-Palais, garde vers la tour": (P["Leon"], P["Montsegur"], P["SaintPalais"], T),
             "Montségur->tour, garde vers Saint-Palais": (P["Montsegur"], P["Leon"], T, P["SaintPalais"])}
    for lab, (a, b, a2, b2) in cases.items():
        Rm = rotation_mapping(a, b, a2, b2)
        pr(" ", lab)
        for k, v in [("croisement", X), ("Valence", P["Valence"]), ("Urquhart", P["Urquhart"]), ("Montségur", P["Montsegur"]), ("León", P["Leon"])]:
            q = ll(Rm @ xyz(*v))
            pr(f"    {k:10s} -> {q[0]:8.4f} N {q[1]:8.4f} E ; à {dist_sph(q, T):7.1f} km de la tour")

    pr("\n== 4. Échelle locale : rempart, carrefours, roches ==")
    O = P["Rue_Rempart"]
    for k, v in LOC.items():
        az1, _, d = geod(O, v)
        az1t, _, dt = geod(T, v)
        pr(f"  {k:15s} depuis Rue du Rempart : {d:7.0f} m cap {az1:6.1f} | depuis la tour : {dt:7.0f} m cap {az1t:6.1f}")
    for a, b in [("K1", "cascade_K1_M3"), ("K4", "cascade_K4"), ("cascade_K1_M3", "cascade_K4")]:
        az1, _, d = geod(LOC[a], LOC[b])
        pr(f"  {a} -> {b}: {d:.0f} m cap {az1:.1f}")
    pr("  droites lieu de l'épée -> tour, prolongées au-delà de la tour :")
    for k in ["Urquhart", "Valence", "Leon", "Montsegur", "SaintPalais"]:
        az_arr = (geod(P[k], T)[1] + 180) % 360  # pyproj : az2 = azimut retour
        for r in ["cascade_K1_M3", "cascade_K4", "K1"]:
            az_r, _, d = geod(T, LOC[r])
            off = d * math.sin(math.radians(az_r - az_arr))
            along = d * math.cos(math.radians(az_r - az_arr))
            pr(f"    {k:11s}->tour (cap d'arrivée {az_arr:6.1f}) : {r:14s} à {off:+6.0f} m de la droite, {along:+6.0f} m le long (cap {az_r:.1f})")
    print("\n".join(out))


if __name__ == "__main__":
    main()
