"""A60 — compléments : (1) mêmes rayons depuis la Rue du Rempart et depuis deux « portes » fictives à ±100 m ;
(2) l'épée posée le long du rayon du soleil de la 3e heure (piège à coïncidences) et son taux de hasard ;
(3) croisées en forme d'épée (deux droites qui se coupent)."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, A60_commun as C
J, H, B, th, tb = C.charge()
def setup(O):
    for j in J: j["d"], j["az"] = C.polar(j["lat"], j["lon"], O)
    E = C.eligibles(J, vis=False); xo, yo = C.l93(*O)
    return E, np.array([[j["x"] - xo, j["y"] - yo] for j in E]), (O[1] - 3.0) * math.sin(math.radians(46.519943))
NOM = {}
for n, (la, lo) in C.CAND.items():
    x, y = C.l93(la, lo); NOM[min(range(len(J)), key=lambda i: math.hypot(J[i]["x"] - x, J[i]["y"] - y))] = n
def lab(j): return NOM.get(J.index(j)) or f"{j['lat']:.5f},{j['lon']:.5f}"
RAYS = [0, 45, 90, 135, 180, 225, 270, 315, 67.5, 112.5, 157.5, 352.88, 172.88, 171.5, 84.59, 264.59, 74.05, 254.05, 69.98, 65.04, 249.98,
        165.18, 334.78, 174, 354, 86, 266, 305.5, 79]
for nomO, O in (("Rue du Rempart", C.RUE), ("porte fictive 100 m N", (45.4291 + 100 / 111130, 6.0308)), ("porte fictive 100 m S", (45.4291 - 100 / 111130, 6.0308)),
                ("porte fictive 100 m E", (45.4291, 6.0308 + 100 / 78180)), ("porte fictive 100 m O", (45.4291, 6.0308 - 100 / 78180))):
    E, EX, gam = setup(O); hits = 0; named = []
    for az in RAYS:
        a = math.radians(az - gam); u = np.array([math.sin(a), math.cos(a)]); al = EX @ u; cr = EX[:, 0] * u[1] - EX[:, 1] * u[0]
        ok = np.where((al >= 300) & (al <= 2600) & (np.abs(cr) <= 40))[0]
        if len(ok): hits += 1
        named += [(az, lab(E[i]), round(float(cr[i]))) for i in ok if lab(E[i]) in ("K1", "K2", "K4", "N1", "K3", "K6")]
    base = []
    for az in np.arange(0, 360, 0.25):
        a = math.radians(az - gam); u = np.array([math.sin(a), math.cos(a)]); al = EX @ u; cr = EX[:, 0] * u[1] - EX[:, 1] * u[0]
        base.append(bool(((al >= 300) & (al <= 2600) & (np.abs(cr) <= 40)).any()))
    print(f"{nomO:24s} rayons-épée touchant un éligible : {hits}/{len(RAYS)} (hasard {np.mean(base):.2f} x {len(RAYS)} = {np.mean(base)*len(RAYS):.1f}) ; candidats nommés : {named}")
# (2) épée posée le long du soleil de 9 h
E, EX, gam = setup(C.TOUR)
def unit(az): a = math.radians(az - gam); return np.array([math.sin(a), math.cos(a)])
FR = {"garde": 0.245, "fissure début": 0.245 + 0.755 * 0.48, "fissure fourche": 0.245 + 0.755 * 0.69, "fissure fin": 0.245 + 0.755 * 0.74, "pointe": 1.0}
def score(az, L, r=75):
    u = unit(az); out = []
    for k, f in FR.items():
        p = f * L * u; dd = np.hypot(EX[:, 0] - p[0], EX[:, 1] - p[1]); i = int(np.argmin(dd))
        if dd[i] <= r: out.append((k, lab(E[i]), round(float(dd[i]))))
    return out
for L, nm in ((1850, "épée = 10 stades"), (1850 / 0.755, "lame = 10 stades")):
    print(f"axe 125,5° (soleil 3e heure), {nm} : {score(125.5, L)}")
rng = random.Random(7); n2 = 0; n1 = 0; N = 4000
for _ in range(N):
    az = rng.uniform(0, 360); L = rng.choice([1850, 1850 / 0.755]); s = score(az, L)
    n1 += len(s) >= 1; n2 += len(s) >= 2
print(f"hasard (cap au hasard, L = 1850 ou 2450 m) : >= 1 point sur un éligible {n1/N:.2f} ; >= 2 points {n2/N:.3f}")
# même chose, mais en ne tirant que des caps qui passent déjà par >= 3 éligibles (comme le rayon de 9 h)
dense = [az for az in np.arange(0, 360, 0.25) if sum(1 for q in EX if 300 <= q @ unit(az) <= 2600 and abs(q[0]*unit(az)[1]-q[1]*unit(az)[0]) <= 40) >= 3]
n2d = sum(len(score(az, L)) >= 2 for az in dense for L in (1850, 1850 / 0.755))
print(f"caps « denses » (>= 3 éligibles à 40 m) : {len(dense)} ; part avec >= 2 points d'épée sur un éligible : {n2d/(2*len(dense)):.2f}")
# (3) croisées en forme d'épée
print("croisées (4 branches) formées de deux droites (chaque paire alignée à <= 20°) :")
for j in E:
    if j["deg"] < 4: continue
    c = j["caps"]; best = None
    import itertools
    for (a, b), (p, q) in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
        s1 = abs(((c[a] - c[b]) % 360) - 180); s2 = abs(((c[p] - c[q]) % 360) - 180)
        if s1 <= 20 and s2 <= 20:
            x = abs(((c[a] - c[p]) % 180)); x = min(x, 180 - x); best = (round(s1), round(s2), round(x))
    if best: print(f"   {lab(j)} d={j['d']:.0f} cap={j['az']:.1f} ruisseau {j['ruisseau']:.0f} m ; écarts à la droite {best[0]}°/{best[1]}°, angle de croisement {best[2]}°")
