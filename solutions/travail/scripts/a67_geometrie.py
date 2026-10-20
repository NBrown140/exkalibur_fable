"""A67 - Constructions geometriques 'atouts III et XI a 1 850 m' depuis le rempart.
Teste contre les 1 367 jonctions d'a64_jonctions.json (lots souple / strict d'A64) et K1.
  A. Cadrans de N positions (N = 21, 22, 24, 25, 41, 78) centres sur la tour ou la rue :
     III et XI a 8 positions d'ecart, rayon tel que la corde = 1 850 m ;
     A1 orientation fixe (position 0 ou I au nord, sens horaire ou anti-horaire) ;
     A2 orientation libre : paires de jonctions equidistantes du depart (+/- 50 m) a 1 850 m +/- 1 %.
  B. Rangee lineaire depuis le depart (le Mat ou le Bateleur au rempart, pas de 231,25 m) :
     paires de jonctions alignees avec le depart (< 3 deg) a 1 850 m +/- 1 %, rayons 3u et 11u.
  C. K1 pris comme III ou XI dans chaque modele : ou tombe l'autre point ?
Usage : python3 -I a67_geometrie.py   (lance depuis solutions/travail/scripts)
"""
import json, math, itertools, os
HERE = os.path.dirname(os.path.abspath(__file__))
J = json.load(open(os.path.join(HERE, "a64_jonctions.json")))
TOUR = (45.4291, 6.0308); RUE = (45.42977, 6.03118); K1 = (45.42337, 6.04166)
D = 1850.0; TOL = 18.5
LAT0 = TOUR[0]; MY = 111194.9; MX = MY*math.cos(math.radians(LAT0))
def xy(p): return ((p[1]-TOUR[1])*MX, (p[0]-TOUR[0])*MY)
def ll(x, y): return (TOUR[0]+y/MY, TOUR[1]+x/MX)
vis = lambda r: r["vis_tour"] > 0 or r["vis_rue"] > 0
souple = lambda r: vis(r) and r["d_hydro"] <= 100 and r["d_bat"] >= 100
strict = lambda r: souple(r) and r["public"]
def tag(r): return "STRICT" if strict(r) else ("souple" if souple(r) else "-")
P = [xy((r["lat"], r["lon"])) for r in J]
def nearest(x, y):
    best = min(range(len(J)), key=lambda i: (P[i][0]-x)**2+(P[i][1]-y)**2)
    return best, math.hypot(P[best][0]-x, P[best][1]-y)
def az(x, y): return math.degrees(math.atan2(x, y)) % 360
print("jonctions %d, souple %d, strict %d" % (len(J), sum(map(souple, J)), sum(map(strict, J))))
k1x, k1y = xy(K1); k1i, _ = nearest(k1x, k1y)

# ---------- A1. cadrans a orientation fixe
print("\n=== A1. Cadrans a orientation fixe (centre tour), III et XI sur le cercle")
for N in (21, 22, 24, 25, 41, 78):
    th = 8*360/N; R = D/(2*math.sin(math.radians(th/2)))
    for s in (0, 1):
        for sens in (1, -1):
            out = []
            for k in (3, 11):
                a = sens*(k-s)*360/N; x, y = R*math.sin(math.radians(a)), R*math.cos(math.radians(a))
                i, dn = nearest(x, y); out.append("%s cap %5.1f -> jonction a %3.0f m (%s)" % ("III" if k == 3 else "XI", a % 360, dn, tag(J[i])))
            print("N=%2d R=%6.1f m, %s au nord, %s : %s | %s" % (N, R, "0 (Mat)" if s == 0 else "I", "horaire" if sens == 1 else "anti-horaire", out[0], out[1]))

# ---------- paires de jonctions a 1 850 m
pairs = []
for i, j in itertools.combinations(range(len(J)), 2):
    dx = P[i][0]-P[j][0]; dy = P[i][1]-P[j][1]
    if abs(dx) > D+TOL or abs(dy) > D+TOL: continue
    d = math.hypot(dx, dy)
    if abs(d-D) <= TOL: pairs.append((i, j, d))
print("\nPaires de jonctions a 1 850 m +/- 1 %% : %d (dont deux souples : %d ; une souple au moins : %d)" % (
    len(pairs), sum(souple(J[i]) and souple(J[j]) for i, j, _ in pairs), sum(souple(J[i]) or souple(J[j]) for i, j, _ in pairs)))

for nom, O in (("tour", (0.0, 0.0)), ("rue", xy(RUE))):
    print("\n=== A2. Orientation libre, depart = %s : paires equidistantes du depart (|r1-r2| <= 50 m)" % nom)
    iso = []
    for i, j, d in pairs:
        r1 = math.hypot(P[i][0]-O[0], P[i][1]-O[1]); r2 = math.hypot(P[j][0]-O[0], P[j][1]-O[1])
        if abs(r1-r2) <= 50:
            a1 = az(P[i][0]-O[0], P[i][1]-O[1]); a2 = az(P[j][0]-O[0], P[j][1]-O[1])
            ang = abs((a1-a2+180) % 360-180); Neq = 8*360/ang if ang > 0 else 0
            iso.append((i, j, r1, r2, ang, Neq))
    print("  paires isoceles : %d ; une souple : %d ; deux souples : %d ; une stricte : %d" % (
        len(iso), sum(souple(J[i]) or souple(J[j]) for i, j, *_ in iso),
        sum(souple(J[i]) and souple(J[j]) for i, j, *_ in iso), sum(strict(J[i]) or strict(J[j]) for i, j, *_ in iso)))
    for N in (21, 22, 24, 25, 41):
        th = 8*360/N
        sel = [t for t in iso if abs(t[4]-th) <= 2]
        so = [t for t in sel if souple(J[t[0]]) or souple(J[t[1]])]
        print("  N=%2d (angle %.1f deg +/- 2) : %d paires, dont %d avec une jonction souple" % (N, th, len(sel), len(so)))
        for i, j, r1, r2, ang, Neq in so:
            print("     %.5f %.5f (%s, %.0f m) <-> %.5f %.5f (%s, %.0f m) angle %.1f" % (
                J[i]["lat"], J[i]["lon"], tag(J[i]), r1, J[j]["lat"], J[j]["lon"], tag(J[j]), r2, ang))
    bothsoft = [t for t in iso if souple(J[t[0]]) and souple(J[t[1]])]
    for i, j, r1, r2, ang, Neq in bothsoft:
        print("  deux souples : %.5f %.5f (%.0f m) <-> %.5f %.5f (%.0f m), angle %.1f deg => N = %.1f" % (
            J[i]["lat"], J[i]["lon"], r1, J[j]["lat"], J[j]["lon"], r2, ang, Neq))

    print("\n=== B. Rangee lineaire depuis le depart = %s (paires alignees a < 3 deg, meme cote)" % nom)
    lin = []
    for i, j, d in pairs:
        r1 = math.hypot(P[i][0]-O[0], P[i][1]-O[1]); r2 = math.hypot(P[j][0]-O[0], P[j][1]-O[1])
        a1 = az(P[i][0]-O[0], P[i][1]-O[1]); a2 = az(P[j][0]-O[0], P[j][1]-O[1])
        if abs((a1-a2+180) % 360-180) <= 3:
            n, f = (i, j) if r1 < r2 else (j, i)
            lin.append((n, f, min(r1, r2), max(r1, r2)))
    u = D/8
    for lab, s in (("Mat (0) au rempart", 0), ("Bateleur (I) au rempart", 1), ("II au rempart", 2)):
        r3 = (3-s)*u
        sel = [t for t in lin if abs(t[2]-r3) <= 50]
        so = [t for t in sel if souple(J[t[0]]) or souple(J[t[1]])]
        print("  %s : III a %.0f m, XI a %.0f m : %d paires alignees, %d avec une souple, %d avec deux" % (
            lab, r3, (11-s)*u, len(sel), len(so), sum(souple(J[t[0]]) and souple(J[t[1]]) for t in sel)))
        for n, f, rn, rf in so:
            print("     III %.5f %.5f (%s, %.0f m, cap %.0f) / XI %.5f %.5f (%s, %.0f m)" % (
                J[n]["lat"], J[n]["lon"], tag(J[n]), rn, az(P[n][0]-O[0], P[n][1]-O[1]), J[f]["lat"], J[f]["lon"], tag(J[f]), rf))

# ---------- C. K1 dans chaque modele
print("\n=== C. K1 pris comme III ou XI (depart = tour)")
rk = math.hypot(k1x, k1y); ak = az(k1x, k1y)
print("  K1 : %.0f m, cap %.1f" % (rk, ak))
for N in (21, 22, 24, 25):
    th = 8*360/N; R = D/(2*math.sin(math.radians(th/2)))
    for sg in (1, -1):
        a = ak+sg*th; x, y = rk*math.sin(math.radians(a)), rk*math.cos(math.radians(a))
        i, dn = nearest(x, y)
        print("  N=%2d (R=%.0f, ecart de rayon %+.0f m) : autre point cap %5.1f -> %.5f %.5f, jonction a %.0f m (%s)" % (
            N, R, rk-R, a % 360, *ll(x, y), dn, tag(J[i])))
u = D/8
print("  rangee lineaire : K1 = %.2f pas de 231,25 m ; III exige 3, 2 ou 1 pas, XI 11, 10 ou 9 pas -> incompatible" % (rk/u))
# K1 comme XI avec un III a 1 850 m sur le cercle de 1 850 m autour de K1 : combien de jonctions souples ?
ring = [i for i in range(len(J)) if abs(math.hypot(P[i][0]-k1x, P[i][1]-k1y)-D) <= TOL]
print("  jonctions a 1 850 m +/- 1 %% de K1 : %d, dont souples %d, strictes %d" % (len(ring), sum(souple(J[i]) for i in ring), sum(strict(J[i]) for i in ring)))
for i in ring:
    if souple(J[i]): print("     %.5f %.5f  %s  d_tour %d m cap %.0f" % (J[i]["lat"], J[i]["lon"], tag(J[i]), J[i]["d_tour"], J[i]["az_tour"]))

# ---------- D. Sieges 3 (Gauvain, 48,05 deg) et 11 (Lucan, 159,8 deg) de la table de Winchester (A21, Arthur au nord)
print("\n=== D. Table de Winchester, sieges 3 et 11 (centres A21), corde 1 850 m")
a3, a11 = 48.05, 159.8; th = a11-a3; R = D/(2*math.sin(math.radians(th/2)))
print("  angle %.2f deg, rayon %.0f m" % (th, R))
for nom, a in (("siege 3 Gauvain", a3), ("siege 11 Lucan", a11)):
    x, y = R*math.sin(math.radians(a)), R*math.cos(math.radians(a)); i, dn = nearest(x, y)
    print("  %s : %.5f %.5f -> jonction a %.0f m (%s)" % (nom, *ll(x, y), dn, tag(J[i])))
print("  K1 : rayon %.0f m (ecart %+.0f m), cap %.1f (siege %s)" % (rk, rk-R, ak, "9 Blubrys (124,2-138,2)" if 124.2 <= ak < 138.2 else "autre"))
