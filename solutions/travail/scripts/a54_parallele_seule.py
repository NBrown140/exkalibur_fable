"""A54 - La nouvelle garde tracée SANS Rennes : parallèle au chemin royal depuis la Sainte-Chapelle.

Usage : uv run --with geographiclib python a54_parallele_seule.py
Variantes : (a) droite d'écran Mercator (loxodromie) au cap de la corde Tintagel→Westminster ;
(b) géodésique partant de SC au cap qu'a le chemin royal à Westminster (même cap, sans transport) ;
(c) géodésique au cap transporté parallèlement de Westminster à SC.
Pour chaque variante : écarts à Rennes, Paimpont, Lorient, Dol ; croisée avec le royaume ; distance à Chartres.
"""
import math
from a54_parallelisme import P, inv, direct, merc, xtrack, along, gc_inter, az_line_at, transport, SPH

T, W, SC = P["Tintagel"], P["Westminster"], P["Sainte-Chapelle"]
CA, ST = P["Carnac"], P["Stonehenge"]
D4C = 341.4


def rhumb_points(p0, brg, dmax, step=1.0):
    """Points d'une loxodromie (sphère) depuis p0 au cap brg."""
    out = []
    la0, lo0 = map(math.radians, p0)
    b = math.radians(brg)
    for i in range(int(dmax / step) + 1):
        d = i * step / 6371.0088
        la = la0 + d * math.cos(b)
        dpsi = math.log(math.tan(math.pi / 4 + la / 2) / math.tan(math.pi / 4 + la0 / 2))
        q = (la - la0) / dpsi if abs(dpsi) > 1e-12 else math.cos(la0)
        lo = lo0 + d * math.sin(b) / q
        out.append((math.degrees(la), math.degrees(lo)))
    return out


def geod_points(p0, az, dmax, step=1.0):
    return [direct(p0, az, i * step)[0] for i in range(int(dmax / step) + 1)]


def mindist(pts, q):
    best = min(range(len(pts)), key=lambda i: inv(pts[i], q)[0])
    return inv(pts[best], q)[0], best


def cross_royaume(pts):
    # premier changement de signe de l'écart au grand cercle du royaume
    prev = None
    for i, p in enumerate(pts):
        s = xtrack(p, CA, ST)
        if prev is not None and (s > 0) != (prev > 0):
            return pts[i]
        prev = s
    return None


variants = {
    "(a) Mercator, cap corde E4": rhumb_points(SC, (merc(T, W) + 180) % 360, 520),
    "(b) géodésique, cap E4 à Westminster": geod_points(SC, (az_line_at(W, T, W) + 180) % 360, 520),
    "(c) géodésique, cap transporté W→SC": geod_points(SC, (transport(az_line_at(W, T, W), W, SC) + 180) % 360, 520),
    "(réf.) SC→Rennes": geod_points(SC, inv(SC, P["Rennes"])[1], 520),
}
for name, pts in variants.items():
    print(name)
    for k in ["Rennes", "Dol", "Paimpont", "Lorient"]:
        d, i = mindist(pts, P[k])
        print(f"   {k:9s} à {d:5.1f} km (abscisse {i} km)")
    x = cross_royaume(pts)
    if x:
        dc, azc, _ = inv(x, P["Chartres"])
        print(f"   croisée royaume {x[0]:.4f}, {x[1]:.4f} ; Chartres {dc:.1f} km ({100*(dc-D4C)/D4C:+.2f} %) cap {azc:.1f}")
