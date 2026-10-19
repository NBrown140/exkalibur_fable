"""A59 - La garde posée trois fois : longueurs, Brocéliande, centres, règles d'angle.

Usage : uv run --with geographiclib python A59_garde_poses.py
Sphère R = 6 371,0088 km (Google Maps). Caps « carte » = Mercator (loxodromie).
Coordonnées des sites de Brocéliande : Nominatim (OSM), 19 oct. 2026.
"""
import math
from geographiclib.geodesic import Geodesic

R = 6371.0088
SPH = Geodesic(R * 1000, 0)

P = {
    "León": (42.5993, -5.5672), "Montségur": (42.8756, 1.8325),
    "Valence": (39.4756, -0.3753), "Urquhart": (57.3241, -4.4420),
    "Tintagel": (50.6682, -4.7585), "Silchester": (51.3585, -1.0845),
    "Westminster": (51.4994, -0.1273),
    "Tour de Londres": (51.5081, -0.0759), "Battle": (50.9145, 0.4873),
    "Sainte-Chapelle": (48.8554, 2.3450), "Rennes": (48.1116, -1.6834),
    "Lorient": (47.7486, -3.3660), "Dol": (48.5497, -1.7577),
    "Carnac": (47.5930, -3.0840), "Stonehenge": (51.1789, -1.8262),
    "Chartres": (48.4478, 1.4875), "Saint-Palais": (43.3292, -1.0325),
    "Avalon": (45.4291, 6.0308), "Bayard": (45.4234, 6.0186),
    "Glastonbury Tor": (51.1442, -2.6987),
}
# Sites arthuriens de Brocéliande (liste fixée avant les calculs)
BROC = {
    "Paimpont, abbaye": (48.0191, -2.1739),
    "Château de Comper": (48.0700, -2.1724),
    "Fontaine de Barenton": (48.0389, -2.2469),
    "Tombeau de Merlin": (48.0780, -2.1177),
    "Fontaine de Jouvence": (48.0782, -2.1155),
    "Val sans Retour (Miroir aux fées)": (48.0010, -2.2865),
    "Val sans Retour (Siège de Merlin)": (48.0011, -2.2827),
    "Tréhorenteuc, église du Graal": (48.0079, -2.2874),
    "Hotié de Viviane": (48.0001, -2.2687),
    "Tombeau du Géant": (47.9919, -2.2692),
    "Château de Trécesson": (47.9757, -2.2736),
    "Jardin aux Moines": (48.0197, -2.2900),
    "Chêne à Guillotin": (48.0563, -2.2265),
}


# ---------- outils sphère ----------
def inv(a, b):
    r = SPH.Inverse(a[0], a[1], b[0], b[1])
    return r["s12"] / 1000, r["azi1"] % 360, r["azi2"] % 360


def direct(a, az, d):
    r = SPH.Direct(a[0], a[1], az, d * 1000)
    return (r["lat2"], r["lon2"]), r["azi2"] % 360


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


def xtrack(p, a, b):
    """distance (km, signée) de p au grand cercle a-b"""
    n = norm(cross(vec(a), vec(b)))
    return R * math.asin(max(-1, min(1, dot(vec(p), n))))


def along(p, a, b):
    """abscisse (km) de la projection de p sur le grand cercle a->b, depuis a"""
    n = norm(cross(vec(a), vec(b)))
    v = vec(p)
    proj = norm(tuple(vi - dot(v, n) * ni for vi, ni in zip(v, n)))
    ang = math.atan2(dot(cross(vec(a), proj), n), dot(vec(a), proj))
    return R * ang


def gc_inter(a, b, c, d, near):
    n1 = norm(cross(vec(a), vec(b)))
    n2 = norm(cross(vec(c), vec(d)))
    x = norm(cross(n1, n2))
    cand = [x, tuple(-c for c in x)]
    return min((unvec(c) for c in cand), key=lambda q: inv(q, near)[0])


# ---------- outils Mercator ----------
def merc(p):
    la, lo = p
    return (math.radians(lo), math.log(math.tan(math.pi / 4 + math.radians(la) / 2)))


def unmerc(xy):
    x, y = xy
    return (math.degrees(2 * math.atan(math.exp(y)) - math.pi / 2), math.degrees(x))


def mcap(a, b):
    xa, ya = merc(a)
    xb, yb = merc(b)
    return math.degrees(math.atan2(xb - xa, yb - ya)) % 360


def rhumb_direct(a, cap, d):
    phi1 = math.radians(a[0])
    th = math.radians(cap)
    dphi = d * math.cos(th) / R
    phi2 = phi1 + dphi
    dpsi = math.log(math.tan(math.pi / 4 + phi2 / 2) / math.tan(math.pi / 4 + phi1 / 2))
    q = dphi / dpsi if abs(dpsi) > 1e-12 else math.cos(phi1)
    dlam = d * math.sin(th) / (R * q)
    return (math.degrees(phi2), a[1] + math.degrees(dlam))


def rhumb_dist(a, b):
    phi1, phi2 = math.radians(a[0]), math.radians(b[0])
    dphi = phi2 - phi1
    dlam = math.radians(b[1] - a[1])
    dpsi = math.log(math.tan(math.pi / 4 + phi2 / 2) / math.tan(math.pi / 4 + phi1 / 2))
    q = dphi / dpsi if abs(dpsi) > 1e-12 else math.cos(phi1)
    return R * math.hypot(dphi, q * dlam)


def nearest(q, dic=BROC):
    return sorted(((inv(q, v)[0], k) for k, v in dic.items()))[:3]


def fmt(q):
    return f"{q[0]:.4f} N, {q[1]:.4f}"


SC, RN, LO = P["Sainte-Chapelle"], P["Rennes"], P["Lorient"]
T, S, W = P["Tintagel"], P["Silchester"], P["Westminster"]
LE, MO = P["León"], P["Montségur"]
VA, UR = P["Valence"], P["Urquhart"]
SP, AV = P["Saint-Palais"], P["Avalon"]

if __name__ == "__main__":
    L1 = inv(LE, MO)[0]
    L4 = inv(T, W)[0]
    L4a, L4b = inv(T, S)[0], inv(S, W)[0]
    L11 = inv(SP, AV)[0]
    print(f"Longueurs (sphère) : garde E1 {L1:.1f} ; chemin royal {L4:.1f} (= {L4a:.1f} + {L4b:.1f}) ; "
          f"traversée E11 {L11:.1f} (Bayard {inv(SP, P['Bayard'])[0]:.1f}) ; 193,1 x pi = {193.1 * math.pi:.1f}")

    # ================= 1. Les sites de Brocéliande sur la droite d'E7 =================
    print("\n=== 1. Sites de Brocéliande : abscisse sur Sainte-Chapelle -> Rennes (géodésique) et écart ===")
    for k, v in BROC.items():
        print(f"  {k:38s} abscisse {along(v, SC, RN):6.1f} km   écart {xtrack(v, SC, RN):+5.1f} km")
    X7 = gc_inter(SC, RN, VA, UR, RN)
    print(f"  croisement E7 x lame X7 : {fmt(X7)}, abscisse {along(X7, SC, RN):.1f} km ; "
          f"plus proches : {[(round(d, 1), k) for d, k in nearest(X7)]}")
    print(f"  Lorient : abscisse {along(LO, SC, RN):.1f}, écart {xtrack(LO, SC, RN):+.2f}")

    # ================= 2. Longueurs reportées depuis la Sainte-Chapelle =================
    print("\n=== 2. Longueurs reportées depuis la Sainte-Chapelle ===")
    _, az_rn, _ = inv(SC, RN)
    _, az_lo, _ = inv(SC, LO)
    cap_e4 = mcap(T, W)
    lines = {
        "géod. SC->Rennes": lambda d: direct(SC, az_rn, d)[0],
        "géod. SC->Lorient": lambda d: direct(SC, az_lo, d)[0],
        "écran, cap E4 (74,05°)": lambda d: rhumb_direct(SC, (cap_e4 + 180) % 360, d),
        "écran, SC->Rennes": lambda d: rhumb_direct(SC, mcap(SC, RN), d),
    }
    lengths = {
        "chemin royal (336,4)": L4,
        "Tintagel->Silchester (268,2)": L4a,
        "garde E1 (604,9)": L1,
        "demi-garde E1": L1 / 2,
        "E1 côté León du croisement": None,  # rempli plus bas
        "traversée E11 (607,7)": L11,
    }
    X1 = gc_inter(LE, MO, VA, UR, MO)
    lengths["E1 côté León du croisement"] = inv(LE, X1)[0]
    lengths["E1 côté Montségur du croisement"] = inv(X1, MO)[0]
    # longueur d'écran du chemin royal convertie au sol à la latitude d'E7
    lat4 = math.radians((T[0] + W[0]) / 2)
    lat7 = math.radians((SC[0] + 48.0) / 2)
    lengths["chemin royal, longueur d'écran"] = rhumb_dist(T, W) * math.cos(lat7) / math.cos(lat4)
    for ln, d in lengths.items():
        for name, f in lines.items():
            q = f(d)
            nn = nearest(q)
            print(f"  {ln:34s} {d:6.1f} km | {name:24s} -> {fmt(q)} | "
                  + " ; ".join(f"{k} {dd:.1f}" for dd, k in nn[:2]))

    # ================= 3. Translation par calque (écran Mercator) =================
    print("\n=== 3. Le chemin royal décalqué : translation sur l'écran Mercator ===")
    X4 = gc_inter(T, W, VA, UR, S)
    pts4 = {"Tintagel": T, "Silchester": S, "Westminster": W, "croisement X4": X4,
            "milieu": unvec(norm(tuple(a + b for a, b in zip(vec(T), vec(W)))))}
    anchors = {"Westminster abbaye -> SC": (W, SC),
               "Westminster palais -> SC": ((51.4990, -0.1248), SC),
               "Tour de Londres -> SC": (P["Tour de Londres"], SC),
               "Westminster -> Notre-Dame": (W, (48.8530, 2.3499))}
    for an, (src, dst) in anchors.items():
        xs, ys = merc(src)
        xd, yd = merc(dst)
        dx, dy = xd - xs, yd - ys
        print(f"  ancrage {an}")
        for k, p in pts4.items():
            x, y = merc(p)
            q = unmerc((x + dx, y + dy))
            nn = nearest(q)
            print(f"    {k:14s} -> {fmt(q)} ; à {inv(dst, q)[0]:6.1f} km de l'ancre ; écart à SC->Rennes "
                  f"{xtrack(q, SC, RN):+5.2f} km ; " + " ; ".join(f"{kk} {dd:.2f}" for dd, kk in nn))
    # vecteur exact d'E6 (Tour -> Battle -> 341,4 km)
    _, azb, _ = inv(P["Tour de Londres"], P["Battle"])
    A6, _ = direct(P["Tour de Londres"], azb, 341.4)
    xs, ys = merc(P["Tour de Londres"])
    xd, yd = merc(A6)
    x, y = merc(T)
    q = unmerc((x + xd - xs, y + yd - ys))
    print(f"  vecteur d'E6 : Tintagel -> {fmt(q)} ; " + " ; ".join(f"{kk} {dd:.2f}" for dd, kk in nearest(q)))

    # ================= 4. Les quatre poses et la lame =================
    print("\n=== 4. Les poses et la lame (croisements, fractions, angles) ===")
    poses = {"E1 León->Montségur": (LE, MO), "E4 Tintagel->Westminster": (T, W),
             "E7 SC->Rennes": (SC, RN), "E11 Saint-Palais->Avalon": (SP, AV)}
    for k, (a, b) in poses.items():
        X = gc_inter(a, b, VA, UR, a if k.startswith("E11") else b)
        if k.startswith("E11"):
            X = SP
        L = inv(a, b)[0]
        sa = along(X, a, b)
        sb = along(X, VA, UR)
        az_blade = inv(X, UR)[1]
        az_pose = inv(X, b)[1] if inv(X, b)[0] > 1 else (inv(a, X)[2])
        ang = (az_pose - az_blade) % 180
        print(f"  {k:26s} cap écran {mcap(a, b):6.2f}  longueur {L:6.1f}  croisement {fmt(X)} "
              f"à {sa:6.1f} km du départ ({100 * sa / L:5.1f} %)  ; sur la lame à {sb:7.1f} km de Valence ; "
              f"angle géod. avec la lame {ang:5.2f}°")
    print(f"  cap écran de la lame (corde Valence->Urquhart) : {mcap(VA, UR):.2f}° ; "
          f"azimut local de la lame à Saint-Palais : {inv(SP, UR)[1]:.2f}°")
    print(f"  Glastonbury Tor : écart à la lame {xtrack(P['Glastonbury Tor'], VA, UR):+.2f} km, "
          f"au chemin royal {xtrack(P['Glastonbury Tor'], T, W):+.2f} km, à X4 {inv(P['Glastonbury Tor'], X4)[0]:.1f} km")

    # ================= 5. Hasard : un point de la droite d'E7 tombe-t-il près d'un site ? =================
    print("\n=== 5. Hasard : couverture de la droite d'E7 par les sites de Brocéliande ===")
    q_tr = None
    xs, ys = merc(W)
    xd, yd = merc(SC)
    x, y = merc(T)
    q_tr = unmerc((x + xd - xs, y + yd - ys))
    print(f"  Tintagel décalqué : abscisse {along(q_tr, SC, RN):.1f} km sur SC->Rennes ; "
          f"distance au sol depuis SC {inv(SC, q_tr)[0]:.1f} km")
    for name, f in [("géod. SC->Rennes", lines["géod. SC->Rennes"]), ("écran SC->Rennes", lines["écran, SC->Rennes"])]:
        for dmax in (1.0, 1.5, 3.0):
            for (a, b) in [(0, 440), (250, 440)]:
                n = hit = 0
                s_ = a
                while s_ <= b:
                    q = f(s_)
                    n += 1
                    if nearest(q)[0][0] <= dmax:
                        hit += 1
                    s_ += 0.1
                print(f"  {name:18s} seuil {dmax:3.1f} km, abscisses {a}-{b} km : {100 * hit / n:5.2f} % de la droite")
    # fenêtre « dans la forêt » : abscisses où un site est à moins de 7 km
    f = lines["géod. SC->Rennes"]
    inside = [s_ / 10 for s_ in range(3000, 3800) if nearest(f(s_ / 10))[0][0] <= 7]
    print(f"  à moins de 7 km d'un site (≈ dans le massif) : abscisses {min(inside):.1f} à {max(inside):.1f} km")

    # ================= 6. Règles naturelles pour l'angle de la quatrième pose =================
    print("\n=== 6. Règles « quatrième pose » : valeurs et hasard ===")

    def rules(c1, c4, c7, b):
        d1, d2 = c4 - c1, c7 - c4
        return {
            "suite arithm. c7+(c7-c4)": c7 + d2,
            "répéter la 1re rotation c7+(c4-c1)": c7 + d1,
            "demi-rotation c7+(c4-c1)/2": c7 + d1 / 2,
            "tiers de rotation c7+(c4-c1)/3": c7 + d1 / 3,
            "rotation inverse c7-(c4-c1)": c7 - d1,
            "retour à E1 : c1": c1,
            "symétrique de E1 par E4 : 2c4-c1": 2 * c4 - c1,
            "symétrique de E1 par E7 : 2c7-c1": 2 * c7 - c1,
            "moyenne c1,c4,c7": (c1 + c4 + c7) / 3,
            "bissectrice E1/E4": (c1 + c4) / 2,
            "bissectrice E1/E7": (c1 + c7) / 2,
            "symétrique de E7 par la lame": 2 * b - c7,
            "symétrique de E1 par la lame": 2 * b - c1,
            "symétrique de E4 par la lame": 2 * b - c4,
            "perpendiculaire à la lame": b + 90,
            "perpendiculaire à E7": c7 + 90,
            "trois rotations c1+3(c4-c1)": c1 + 3 * d1,
            "décroissance géom. c7+d2^2/d1": c7 + d2 * d2 / d1,
            "diff. seconde constante c7+2d2-d1": c7 + 2 * d2 - d1,
        }

    tol_list = (0.1, 0.25, 0.5)
    conv = {
        "écran, E7 = SC->Rennes": (mcap(LE, MO), mcap(T, W), mcap(SC, RN) - 180, mcap(VA, UR) - 180, mcap(SP, AV)),
        "écran, E7 = SC->Lorient": (mcap(LE, MO), mcap(T, W), mcap(SC, LO) - 180, mcap(VA, UR) - 180, mcap(SP, AV)),
        "géod. au départ": (inv(LE, MO)[1], inv(T, W)[1], (inv(SC, RN)[1] - 180) % 360, inv(VA, UR)[1] - 360, inv(SP, AV)[1]),
    }
    allv = []
    for cn, (c1, c4, c7, b, target) in conv.items():
        rr = rules(c1, c4, c7, b)
        vals = {k: v % 180 for k, v in rr.items()}
        print(f"  [{cn}] c1 {c1:.2f}  c4 {c4:.2f}  c7 {c7:.2f}  lame {b % 180:.2f}  cible {target:.2f}")
        for k, v in sorted(vals.items(), key=lambda kv: abs(kv[1] - target)):
            flag = " <==" if abs(v - target) <= 0.5 else ""
            print(f"     {k:38s} {v:7.2f}  écart {v - target:+6.2f}{flag}")
        for tol in tol_list:
            cov = sum(1 for i in range(18000) if any(abs(((i / 100) - v + 90) % 180 - 90) <= tol for v in vals.values())) / 18000
            hits = sum(1 for v in vals.values() if abs(v - target) <= tol)
            print(f"     tolérance ±{tol}° : {hits} règle(s) touchent ; hasard (cible uniforme sur 180°) {100 * cov:.1f} %")
        allv.append((cn, vals, target))
    # famille entière, deux cibles (écran 67,41 et géodésique 64,97) acceptées
    for tol in tol_list:
        cov = 0
        for i in range(18000):
            t = i / 100
            ok = any(abs(((t - v + 90) % 180) - 90) <= tol for _, vals, _ in allv for v in vals.values())
            cov += ok
        print(f"  famille entière (3 conventions x {len(allv[0][1])} règles) ±{tol}° : hasard {100 * cov / 18000:.1f} %")
    # numérologie
    d = mcap(LE, MO) - mcap(T, W)
    print("  numérologie k x (c1-c4) : " + ", ".join(f"{k}x={k * d:.2f}" for k in range(1, 8)))

    # ================= 7. Transformations entre poses =================
    print("\n=== 7. Transformations entre poses ===")

    def rot_pole(a1, b1, a2, b2):
        """rotation de la sphère envoyant a1 sur a2 et la direction a1->b1 sur a2->b2 (Kabsch à 2 vecteurs)"""
        import itertools
        def frame(a, b):
            u = vec(a)
            n = norm(cross(vec(a), vec(b)))
            w = cross(n, u)
            return [u, w, n]
        F1, F2 = frame(a1, b1), frame(a2, b2)
        # M = F2^T F1  (colonnes)
        M = [[sum(F2[k][i] * F1[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        ang = math.degrees(math.acos(max(-1, min(1, (M[0][0] + M[1][1] + M[2][2] - 1) / 2))))
        ax = norm((M[2][1] - M[1][2], M[0][2] - M[2][0], M[1][0] - M[0][1]))
        return unvec(ax), ang

    for nm, (a1, b1, a2, b2) in {
        "E1 -> E11 (León->Saint-Palais, Montségur->Avalon)": (LE, MO, SP, AV),
        "E4 -> E7 décalqué (Westminster->SC, Tintagel->Tintagel')": (W, T, SC, q_tr),
        "E1 -> E4 (León->Tintagel, Montségur->Westminster)": (LE, MO, T, W),
    }.items():
        pole, ang = rot_pole(a1, b1, a2, b2)
        anti = (-pole[0], (pole[1] + 180) % 360 - 180)
        pn = pole if abs(pole[1]) < 60 and pole[0] > 0 else anti
        print(f"  {nm} : pôle {fmt(pn)} (ou antipode), angle {ang:.2f}°")

    # similitude sur l'écran E1 -> E4, puis appliquée à E7 (règle « même chute »)
    zc = lambda p: complex(*merc(p))
    a = (zc(W) - zc(T)) / (zc(MO) - zc(LE))
    bb = zc(T) - a * zc(LE)
    print(f"  similitude écran E1->E4 : rapport {abs(a):.4f} (longueurs sol {L4 / L1:.4f}), rotation {math.degrees(math.atan2(a.imag, a.real)):+.2f}°")
    for nm, (p, q) in {"E7 décalqué": (q_tr, SC)}.items():
        z1, z2 = a * zc(p) + bb, a * zc(q) + bb
        print(f"  la même similitude appliquée à {nm} : {fmt(unmerc((z1.real, z1.imag)))} -> {fmt(unmerc((z2.real, z2.imag)))}")
        ainv = 1 / a
        z1, z2 = ainv * (zc(p) - bb), ainv * (zc(q) - bb)
        q1, q2 = unmerc((z1.real, z1.imag)), unmerc((z2.real, z2.imag))
        print(f"  la similitude inverse (E4->E1) appliquée à {nm} : {fmt(q1)} -> {fmt(q2)} ; "
              f"Saint-Palais à {inv(q1, SP)[0]:.0f} / {inv(q2, SP)[0]:.0f} km")
    print(f"  blade length {inv(VA, UR)[0]:.1f} ; SP - X1 sur la lame {432.0 - 375.8:.1f} km")

    # ================= 8. « Taille conservée » : sol ou écran ? =================
    print("\n=== 8. Taille conservée au sol ou à l'écran ? ===")

    def mlen(a, b):
        xa, ya = merc(a)
        xb, yb = merc(b)
        return math.hypot(xb - xa, yb - ya)

    def rhumb_until_mlen(a, cap, m):
        lo, hi = 0.0, 3000.0
        for _ in range(80):
            mid = (lo + hi) / 2
            if mlen(a, rhumb_direct(a, cap, mid)) < m:
                lo = mid
            else:
                hi = mid
        return lo, rhumb_direct(a, cap, lo)

    m1, m4 = mlen(LE, MO), mlen(T, W)
    d, q = rhumb_until_mlen(SP, mcap(SP, AV), m1)
    print(f"  garde E1 à l'écran reportée depuis Saint-Palais au cap {mcap(SP, AV):.2f} : {d:.1f} km au sol -> {fmt(q)} ; "
          f"tour d'Avalon à {inv(q, AV)[0]:.1f} km, Bayard à {inv(q, P['Bayard'])[0]:.1f} km")
    print(f"  (contrôle : rhumb SP->Avalon {rhumb_dist(SP, AV):.1f} km ; géodésique {inv(SP, AV)[0]:.1f} km ; garde E1 rhumb {rhumb_dist(LE, MO):.1f} km)")
    d, q = rhumb_until_mlen(SC, mcap(SC, RN), m4)
    print(f"  chemin royal à l'écran reporté depuis la Sainte-Chapelle : {d:.1f} km au sol -> {fmt(q)}")
    print(f"  rapport écran E11/E1 : {mlen(SP, AV) / m1:.4f} ; rapport sol E11/E1 : {inv(SP, AV)[0] / L1:.4f}")
