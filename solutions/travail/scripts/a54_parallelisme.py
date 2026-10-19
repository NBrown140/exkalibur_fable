"""A54 - Parallélisme nouvelle garde (E7) / chemin royal (E4) / garde (E1).

Usage : uv run --with geographiclib python a54_parallelisme.py
Sphère R = 6 371,0088 km (Google Maps) ; WGS84 en contrôle.
"""
import math
import random
from geographiclib.geodesic import Geodesic

R = 6371.0088
SPH = Geodesic(R * 1000, 0)
WGS = Geodesic.WGS84

P = {
    # E1
    "León": (42.5993, -5.5672),
    "Montségur": (42.8756, 1.8325),
    "Valence": (39.4756, -0.3753),
    "Urquhart": (57.3241, -4.4420),
    # E3/E4
    "Tintagel": (50.6682, -4.7585),          # dossier 03/04
    "Tintagel_00": (50.6683, -4.7598),       # valeur de 00
    "Tintagel_île": (50.6690, -4.7612),      # plateau de l'île
    "Tintagel_village": (50.6633, -4.7516),  # église/village
    "Silchester": (51.3585, -1.0845),
    "Westminster": (51.4994, -0.1273),       # abbaye
    "Westminster_palais": (51.4990, -0.1248),
    "Westminster_tour": (51.5007, -0.1246),  # Elizabeth Tower
    # E5
    "Carnac": (47.5930, -3.0840),
    "Stonehenge": (51.1789, -1.8262),
    # E6/E7
    "Sainte-Chapelle": (48.8554, 2.3450),
    "Notre-Dame": (48.8530, 2.3499),
    "Rennes": (48.1116, -1.6834),            # cathédrale
    "Rennes_Mordelaises": (48.1113, -1.6858),
    "Rennes_mairie": (48.1115, -1.6795),
    "Rennes_Thabor": (48.1142, -1.6720),
    "Lorient": (47.7515, -3.3674),
    "Paimpont": (48.0213, -2.1712),
    "Dol": (48.5497, -1.7577),
    # E9 / E11
    "Chartres": (48.4478, 1.4875),
    "Saint-Palais": (43.3292, -1.0325),
    "Avalon": (45.4291, 6.0308),
    "Bayard": (45.4234, 6.0186),
}


def vec(p):
    la, lo = map(math.radians, p)
    return (math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la))


def unvec(v):
    x, y, z = v
    return (math.degrees(math.atan2(z, math.hypot(x, y))), math.degrees(math.atan2(y, x)))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def norm(a):
    n = math.sqrt(sum(c * c for c in a))
    return tuple(c / n for c in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def inv(a, b, g=SPH):
    r = g.Inverse(a[0], a[1], b[0], b[1])
    return r["s12"] / 1000, r["azi1"] % 360, r["azi2"] % 360


def direct(a, az, d, g=SPH):
    r = g.Direct(a[0], a[1], az, d * 1000)
    return (r["lat2"], r["lon2"]), r["azi2"] % 360


def merc(a, b):
    """Cap de la corde sur l'écran Mercator (= cap loxodromique)."""
    y = lambda la: math.log(math.tan(math.pi / 4 + math.radians(la) / 2))
    dx = math.radians(b[1] - a[1])
    dy = y(b[0]) - y(a[0])
    return math.degrees(math.atan2(dx, dy)) % 360


def line_ax(az):
    return az % 180


def gc_inter(a1, b1, a2, b2, near):
    n1 = norm(cross(vec(a1), vec(b1)))
    n2 = norm(cross(vec(a2), vec(b2)))
    x = norm(cross(n1, n2))
    if dot(x, vec(near)) < 0:
        x = tuple(-c for c in x)
    return unvec(x)


def az_line_at(pt, a, b):
    """Cap (orienté vers b) du grand cercle ab au point pt situé dessus."""
    n = norm(cross(vec(a), vec(b)))
    p = vec(pt)
    t = cross(n, p)  # tangente dans le sens a->b
    la, lo = map(math.radians, pt)
    east = (-math.sin(lo), math.cos(lo), 0)
    north = (-math.sin(la) * math.cos(lo), -math.sin(la) * math.sin(lo), math.cos(la))
    return math.degrees(math.atan2(dot(t, east), dot(t, north))) % 360


def xtrack(p, a, b):
    n = norm(cross(vec(a), vec(b)))
    return math.asin(dot(vec(p), n)) * R


def along(p, a, b):
    """Abscisse (km) de la projection de p sur le grand cercle ab, depuis a, signée vers b."""
    n = norm(cross(vec(a), vec(b)))
    v = vec(p)
    proj = norm(tuple(vi - dot(v, n) * ni for vi, ni in zip(v, n)))
    ang = math.atan2(dot(cross(vec(a), proj), n), dot(vec(a), proj))
    return ang * R


def transport(az_at_p, p, q, g=SPH):
    _, a1, a2 = inv(p, q, g)
    return (a2 + (az_at_p - a1)) % 360


def diff_ax(a, b):
    d = abs((a - b) % 180)
    return min(d, 180 - d)


def sec(t):
    print("\n" + "=" * 8, t)


if __name__ == "__main__":
    T, S, W = P["Tintagel"], P["Silchester"], P["Westminster"]
    SC, RN, LO = P["Sainte-Chapelle"], P["Rennes"], P["Lorient"]
    LE, MO, VA, UR = P["León"], P["Montségur"], P["Valence"], P["Urquhart"]
    CA, ST = P["Carnac"], P["Stonehenge"]

    sec("1. Caps (direction de la droite, 0-180) : Mercator écran ; géodésique départ/arrivée, sphère et WGS84")
    segs = [
        ("E1 garde León→Montségur", LE, MO),
        ("E1 lame Valence→Urquhart", VA, UR),
        ("E4 Tintagel→Westminster", T, W),
        ("E4 Tintagel→Silchester", T, S),
        ("E4 Silchester→Westminster", S, W),
        ("E4 Tintagel_00→Westminster", P["Tintagel_00"], W),
        ("E4 Tintagel_île→Westminster", P["Tintagel_île"], W),
        ("E4 Tintagel_village→Westminster", P["Tintagel_village"], W),
        ("E4 Tintagel→Westminster_palais", T, P["Westminster_palais"]),
        ("E4 Tintagel_île→Westminster_tour", P["Tintagel_île"], P["Westminster_tour"]),
        ("E7 Sainte-Chapelle→Rennes", SC, RN),
        ("E7 Sainte-Chapelle→Rennes_Mordelaises", SC, P["Rennes_Mordelaises"]),
        ("E7 Sainte-Chapelle→Rennes_mairie", SC, P["Rennes_mairie"]),
        ("E7 Sainte-Chapelle→Rennes_Thabor", SC, P["Rennes_Thabor"]),
        ("E7 Notre-Dame→Rennes", P["Notre-Dame"], RN),
        ("E7 Sainte-Chapelle→Lorient", SC, LO),
        ("E7 Rennes→Lorient", RN, LO),
        ("E7 var. Sainte-Chapelle→Dol", SC, P["Dol"]),
        ("E5 royaume Carnac→Stonehenge", CA, ST),
        ("E11 Saint-Palais→Avalon", P["Saint-Palais"], P["Avalon"]),
    ]
    rows = {}
    for name, a, b in segs:
        d, a1, a2 = inv(a, b)
        dw, w1, w2 = inv(a, b, WGS)
        m = merc(a, b)
        rows[name] = (m, a1, a2, w1, w2, d, dw)
        print(f"{name:40s} merc {line_ax(m):7.2f} | sph dép {line_ax(a1):7.2f} arr {line_ax(a2):7.2f} | "
              f"wgs dép {line_ax(w1):7.2f} arr {line_ax(w2):7.2f} | {d:7.1f} km (wgs {dw:7.1f})")

    sec("2. Écarts Mercator au chemin royal Tintagel→Westminster")
    ref = line_ax(rows["E4 Tintagel→Westminster"][0])
    for name in rows:
        print(f"{name:40s} {line_ax(rows[name][0]) - ref:+7.2f}°")

    sec("3. Transport parallèle")
    azW = az_line_at(W, T, W)              # cap du chemin royal à Westminster, vers l'est
    azSC = az_line_at(SC, RN, SC)          # cap de la nouvelle garde à la Sainte-Chapelle, vers l'est
    tr = transport(azW, W, SC)
    print(f"chemin royal à Westminster {azW:.3f} ; nouvelle garde à SC {azSC:.3f} ; écart brut {diff_ax(azW, azSC):.3f}")
    print(f"  transporté W→SC le long de la géodésique ({inv(W, SC)[0]:.1f} km) : {tr:.3f} ; écart {diff_ax(tr, azSC):.3f}")
    # transport entre points homologues
    pairs = [("Tintagel", T, "Rennes", RN), ("Tintagel", T, "Lorient", LO), ("Silchester", S, "Rennes", RN),
             ("Westminster", W, "Rennes", RN), ("milieu E4", None, "milieu SC-Lorient", None)]
    for la_, pa, lb_, pb in pairs:
        if pa is None:
            pa, _ = direct(T, inv(T, W)[1], inv(T, W)[0] / 2)
            pb, _ = direct(SC, inv(SC, LO)[1], inv(SC, LO)[0] / 2)
        a4 = az_line_at(pa, T, W)
        a7 = az_line_at(pb, RN, SC) if xtrack(pb, SC, RN) ** 2 < 1 else az_line_at(pb, LO, SC)
        t = transport(a4, pa, pb)
        print(f"  {la_:12s}→{lb_:18s} : E4 local {a4:.3f}, transporté {t:.3f} ; E7 local {a7:.3f} → écart {diff_ax(t, a7):.3f}")
    azWw = inv(T, W, WGS)[2]
    azSCw = (inv(SC, RN, WGS)[1] + 180) % 360
    trw = transport(azWw, W, SC, WGS)
    print(f"WGS84 : W {azWw:.3f}, SC {azSCw:.3f}, brut {diff_ax(azWw, azSCw):.3f}, transporté {trw:.3f}, écart {diff_ax(trw, azSCw):.3f}")
    for lab, pt in [("Montségur", MO), ("León", LE)]:
        a1 = az_line_at(pt, LE, MO)
        t1 = transport(a1, pt, SC)
        print(f"garde E1 à {lab} {a1:.3f} transportée à SC {t1:.3f} ; écart à E7 {diff_ax(t1, azSC):.3f}")

    sec("4. La lame comme transversale")
    X1 = gc_inter(LE, MO, VA, UR, (42.8, -1))
    X4 = gc_inter(T, W, VA, UR, (50.8, -3))
    X7 = gc_inter(SC, RN, VA, UR, (48.0, -2))
    XR = gc_inter(CA, ST, VA, UR, (49, -2))
    ori = {}
    for nm, X, a, b in [("E1", X1, LE, MO), ("E4", X4, T, W), ("E7", X7, RN, SC), ("royaume", XR, CA, ST)]:
        ag = az_line_at(X, a, b)
        al = az_line_at(X, VA, UR)
        o = (ag - al) % 360
        ori[nm] = o
        print(f"{nm:8s}: croisement {X[0]:.4f}, {X[1]:.4f} ; {inv(VA, X)[0]:7.1f} km de Valence ; cap garde {ag:.3f}, cap lame {al:.3f}, angle orienté {o:.3f}")
    print("E1 : León–X1 %.1f, X1–Montségur %.1f" % (inv(LE, X1)[0], inv(X1, MO)[0]))
    print("E4 : abscisse de X4 depuis Tintagel %.1f km (négatif = à l'ouest), X4–Westminster %.1f, Silchester %.1f" % (
        along(X4, T, W), inv(X4, W)[0], along(S, T, W)))
    print("E7 : SC–X7 %.1f, X7–Rennes %.1f, X7–Lorient %.1f" % (inv(SC, X7)[0], inv(X7, RN)[0], inv(X7, LO)[0]))
    print("lame : X1→X7 %.1f km, X7→X4 %.1f km" % (inv(X1, X7)[0], inv(X7, X4)[0]))
    def ori_w(X, a, b):
        return (inv(X, b, WGS)[1] - inv(X, UR, WGS)[1]) % 360
    print(f"WGS84 (caps au point sphérique) : E1 {ori_w(X1, LE, MO):.3f}, E4 {ori_w(X4, T, W):.3f}, E7 {ori_w(X7, RN, SC):.3f}")

    sec("5. Translations")
    LT, LS, L1 = inv(T, W)[0], inv(S, W)[0], inv(LE, MO)[0]
    az_to_W = inv(SC, RN)[1]
    print(f"longueurs : chemin royal {LT:.1f} (wgs {inv(T, W, WGS)[0]:.1f}) ; Silchester–Westminster {LS:.1f} ; Tintagel–Silchester {inv(T, S)[0]:.1f} ; garde E1 {L1:.1f} (wgs {inv(LE, MO, WGS)[0]:.1f})")
    camors = gc_inter(SC, RN, CA, ST, (47.8, -3))
    print(f"croisée Camors {camors[0]:.4f}, {camors[1]:.4f}")
    for k, p in [("Rennes", RN), ("lame X7", X7), ("Paimpont", P["Paimpont"]), ("croisée Camors", camors), ("Lorient", LO), ("Chartres", P["Chartres"])]:
        print(f"   {k:16s} abscisse {along(p, SC, RN):6.1f} km depuis SC ; écart à la droite {xtrack(p, SC, RN):+7.2f} km")
    for lab, L in [("chemin royal entier depuis SC (W↦SC)", LT), ("Silchester–Westminster depuis SC", LS),
                   ("garde E1 entière depuis SC", L1), ("demi-garde E1", L1 / 2)]:
        pt, _ = direct(SC, az_to_W, L)
        print(f"   {lab:38s} {L:6.1f} km → {pt[0]:.4f}, {pt[1]:.4f} ; Rennes à {inv(pt, RN)[0]:.1f} km, Paimpont {inv(pt, P['Paimpont'])[0]:.1f}")
    # glissement le long de la lame
    sT, sW, sS = along(T, X4, W), along(W, X4, W), along(S, X4, W)
    print(f"abscisses depuis X4 (vers Westminster) : Tintagel {sT:.1f}, Silchester {sS:.1f}, Westminster {sW:.1f}")
    az7 = inv(X7, SC)[1]
    for lab, s in [("Tintagel'", sT), ("Silchester'", sS), ("Westminster'", sW)]:
        pt, _ = direct(X7, az7, s)
        print(f"   {lab:13s} → {pt[0]:.4f}, {pt[1]:.4f} ; abscisse depuis SC {along(pt, SC, RN):.1f} ; Lorient {inv(pt, LO)[0]:.1f} km, Chartres {inv(pt, P['Chartres'])[0]:.1f} km, SC {inv(pt, SC)[0]:.1f} km")
    sL, sM = along(LE, X1, MO), along(MO, X1, MO)
    for lab, s in [("León'", sL), ("Montségur'", sM)]:
        pt, _ = direct(X7, az7, s)
        print(f"   {lab:13s} → {pt[0]:.4f}, {pt[1]:.4f} ; abscisse depuis SC {along(pt, SC, RN):.1f} ; Chartres {inv(pt, P['Chartres'])[0]:.1f} km")
    print(f"vecteur W→SC {inv(W, SC)[0]:.1f} km cap {inv(W, SC)[1]:.2f} ; T→Lorient {inv(T, LO)[0]:.1f} cap {inv(T, LO)[1]:.2f} ; T→Rennes {inv(T, RN)[0]:.1f} ; S→Rennes {inv(S, RN)[0]:.1f}")
    print(f"écart entre les deux droites (distance de SC au grand cercle E4) {xtrack(SC, T, W):.1f} km ; de Rennes {xtrack(RN, T, W):.1f} ; de Lorient {xtrack(LO, T, W):.1f}")

    sec("6. Hasard : Monte-Carlo (ancrage uniforme dans un disque de 70 km autour de 48,35 N, -1,75)")
    random.seed(54)
    c = (48.35, -1.75)
    refm = line_ax(merc(T, W))
    N = 200000
    tol_m = [0.3, 0.5, 1.0, 2.0]
    tol_t = [0.1, 0.3, 1.0]
    cm = dict.fromkeys(tol_m, 0)
    ct = dict.fromkeys(tol_t, 0)
    cl = dict.fromkeys(tol_t, 0)
    caps = []
    for _ in range(N):
        r = 70 * math.sqrt(random.random())
        a, _ = direct(c, random.random() * 360, r)
        m = line_ax(merc(SC, a))
        caps.append(m)
        for k in tol_m:
            cm[k] += diff_ax(m, refm) <= k
        az = (inv(SC, a)[1] + 180) % 360
        for k in tol_t:
            ct[k] += diff_ax(az, tr) <= k
        Xa = gc_inter(SC, a, VA, UR, (48.0, -2))
        oa = (az_line_at(Xa, a, SC) - az_line_at(Xa, VA, UR)) % 360
        for k in tol_t:
            cl[k] += diff_ax(oa, ori["E4"]) <= k
    caps.sort()
    print(f"cap Mercator des ancrages : 5e-95e centiles {caps[int(.05*N)]:.1f}–{caps[int(.95*N)]:.1f} ; min {caps[0]:.1f} max {caps[-1]:.1f}")
    for k in tol_m:
        print(f"   |Δ Mercator| ≤ {k}° : {100*cm[k]/N:.2f} %")
    for k in tol_t:
        print(f"   |Δ transport W→SC| ≤ {k}° : {100*ct[k]/N:.2f} % ; |Δ angle à la lame| ≤ {k}° : {100*cl[k]/N:.2f} %")
    for k in [0.1, 0.3, 1.0]:
        print(f"   direction uniforme sur 180°, |Δ| ≤ {k}° : {100*2*k/180:.3f} %")

    sec("7. Divers : angle 65°, royaume, E9")
    sp = P["Saint-Palais"]
    al_sp = az_line_at(sp, VA, UR) if abs(xtrack(sp, VA, UR)) < 1 else None
    print(f"cap de la lame près de Saint-Palais {al_sp:.3f} ; + angle E7 {(al_sp + ori['E7']) % 360:.3f} ; + angle E4 {(al_sp + ori['E4']) % 360:.3f} ; + angle E1 {(al_sp + ori['E1']) % 360:.3f}")
    print(f"cap SP→Avalon sphère {inv(sp, P['Avalon'])[1]:.3f} ; Mercator {merc(sp, P['Avalon']):.3f} ; SP→Bayard {inv(sp, P['Bayard'])[1]:.3f}")
    print(f"transport géodésique de E7 (SC) à SP : {transport(azSC, SC, sp):.3f} ; de E4 (W) à SP : {transport(azW, W, sp):.3f}")
    print(f"Mercator : E1 − E4 = {line_ax(merc(LE, MO)) - refm:.3f}° ; E1 − E7(SC→Lorient) = {line_ax(merc(LE, MO)) - line_ax(merc(SC, LO)):.3f}°")
    print(f"angle royaume × nouvelle garde à Camors {diff_ax(az_line_at(camors, CA, ST), az_line_at(camors, RN, SC)):.3f}")
    d_c, az_c, _ = inv(camors, P["Chartres"])
    print(f"Camors→Chartres {d_c:.2f} km cap {az_c:.2f} ; Mercator {merc(camors, P['Chartres']):.2f}")
    X4R = gc_inter(T, W, CA, ST, (51.2, -1.8))
    print(f"croisée chemin royal × royaume {X4R[0]:.4f}, {X4R[1]:.4f} ; angle {diff_ax(az_line_at(X4R, CA, ST), az_line_at(X4R, T, W)):.3f}")
