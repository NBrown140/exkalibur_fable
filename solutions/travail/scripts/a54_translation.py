"""A54 - La nouvelle garde comme translation des quillons d'E4.

Usage : uv run --with geographiclib python a54_translation.py
Teste : translation dans le plan de Mercator (écran Google Maps) par le vecteur
Westminster -> Sainte-Chapelle et par le vecteur d'E6 (Tour de Londres -> 341,4 km
au cap Tour -> Battle) ; « même cap, même distance » sur la sphère ; images de
Tintagel et Silchester ; distances aux repères de la droite d'E7.
"""
import math
from a54_parallelisme import P, inv, direct, along, xtrack, merc, line_ax, WGS, SPH, R

T, S, W = P["Tintagel"], P["Silchester"], P["Westminster"]
SC, RN, LO = P["Sainte-Chapelle"], P["Rennes"], P["Lorient"]
TOWER, BATTLE = (51.5081, -0.0759), (50.9145, 0.4873)


def m(p):
    return (math.radians(p[1]), math.log(math.tan(math.pi / 4 + math.radians(p[0]) / 2)))


def unm(xy):
    x, y = xy
    return (math.degrees(2 * math.atan(math.exp(y)) - math.pi / 2), math.degrees(x))


def translate(p, a, b):
    """Image de p par la translation de Mercator qui envoie a sur b."""
    pa, pb, pp = m(a), m(b), m(p)
    return unm((pp[0] + pb[0] - pa[0], pp[1] + pb[1] - pa[1]))


def report(lab, q):
    ab = along(q, SC, RN)
    xt = xtrack(q, SC, RN)
    near = {k: inv(q, P[k])[0] for k in ["Rennes", "Paimpont", "Lorient", "Chartres"]}
    print(f"   {lab:12s} {q[0]:.4f}, {q[1]:.4f} | abscisse {ab:6.1f} km depuis SC, écart {xt:+6.2f} km | "
          + ", ".join(f"{k} {v:.1f}" for k, v in near.items()))


if __name__ == "__main__":
    d6 = 341.4
    _, az_tb, _ = inv(TOWER, BATTLE)
    A6, _ = direct(TOWER, az_tb, d6)
    print(f"E6 : Tour→Battle cap {az_tb:.2f} ; arrivée à 341,4 km {A6[0]:.4f}, {A6[1]:.4f}, à {inv(A6, SC)[0]:.2f} km de la Sainte-Chapelle")
    print(f"Tour→SC {inv(TOWER, SC)[0]:.2f} km cap {inv(TOWER, SC)[1]:.2f} ; Westminster→SC {inv(W, SC)[0]:.2f} km cap {inv(W, SC)[1]:.2f} ; Tour–Westminster {inv(TOWER, W)[0]:.2f} km")

    print("\n1. Translation de Mercator Westminster ↦ Sainte-Chapelle")
    for k, p in [("Tintagel'", T), ("Silchester'", S), ("Westminster'", W)]:
        report(k, translate(p, W, SC))
    print("\n2. Translation de Mercator par le vecteur d'E6 (Tour ↦ arrivée à 341,4 km)")
    for k, p in [("Tintagel'", T), ("Silchester'", S), ("Westminster'", W)]:
        report(k, translate(p, TOWER, A6))
    print("\n3. Sphère : même cap et même distance que Westminster → SC, depuis chaque point")
    d, az, _ = inv(W, SC)
    for k, p in [("Tintagel'", T), ("Silchester'", S)]:
        q, _ = direct(p, az, d)
        report(k, q)
    print("\n4. Sphère : chemin royal reporté depuis SC avec sa longueur (336,4 km) et ses étapes")
    _, azr, _ = inv(SC, RN)
    for k, dist in [("Silchester'", inv(S, W)[0]), ("Tintagel'", inv(T, W)[0])]:
        q, _ = direct(SC, azr, dist)
        report(k, q)
    # longueur écran : rapport des facteurs d'échelle
    k4 = 1 / math.cos(math.radians((T[0] + W[0]) / 2))
    k7 = 1 / math.cos(math.radians((SC[0] + RN[0]) / 2))
    print(f"\nfacteurs d'échelle Mercator : chemin royal {k4:.4f}, nouvelle garde {k7:.4f} ; 336,4 km écran-équivalents = {336.4 * k4 / k7:.1f} km au sol")
    # distance SC->lame, comparaison
    print("\n5. Comparaisons de longueurs (sphère / WGS84)")
    for lab, a, b in [("chemin royal T→W", T, W), ("SC→Rennes", SC, RN), ("SC→Lorient", SC, LO), ("Westminster→SC", W, SC),
                      ("Tour→SC", TOWER, SC), ("Rennes→Lorient", RN, LO), ("Tintagel→Lorient", T, LO), ("Tintagel→Rennes", T, RN)]:
        print(f"   {lab:18s} {inv(a, b)[0]:7.1f} / {inv(a, b, WGS)[0]:7.1f} km")
