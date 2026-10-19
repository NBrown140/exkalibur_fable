# A47 : angles + tests de significativité (simulation). python3 -I a47_mm_stats.py
import sys, itertools, json, numpy as np
sys.path.insert(0, ".")
from a47_mm_data import *
rng = np.random.default_rng(4747); NS = 20000; TOL = 0.3; TARG = np.array([65., 25., 115.])
names = list(MM); n = len(names)
P = {k: ll(k) for k in names}
ED = (57.274167, -5.516111)               # Wikidata Q79182
# repère local plan, nord vrai : x=est, y=nord (m), origine = centroïde
def enu(pt, o):
    b, d = brg(o, pt); return np.array([d*np.sin(np.radians(b)), d*np.cos(np.radians(b))])
o = (np.mean([P[k][0] for k in names]), np.mean([P[k][1] for k in names]))
X = np.array([enu(P[k], o) for k in names])
sig = np.array([MM[k][2] for k in names], float) / 2.0
# ---- astro : azimuts de lever (0-180) et coucher (360-lever), lat 55,54 ----
lat = np.radians(55.54)
def rise(dec, h=-0.833):
    d, hh = np.radians(dec), np.radians(h)
    return np.degrees(np.arccos((np.sin(d) - np.sin(lat)*np.sin(hh)) / (np.cos(lat)*np.cos(hh))))
ASTRO = {}
for eps, lab in ((23.44, "2026"), (23.98, "-2000")):
    for nm, dec in (("sol.ete", eps), ("sol.hiv", -eps), ("lune maj.N", eps+5.145+.25), ("lune min.N", eps-5.145+.25),
                    ("lune maj.S", -(eps+5.145+.25)), ("lune min.S", -(eps-5.145+.25))):
        a = rise(dec); ASTRO["%s lever %s" % (nm, lab)] = a; ASTRO["%s coucher %s" % (nm, lab)] = 360 - a
ASTRO["equinoxe lever"] = rise(0); ASTRO["equinoxe coucher"] = 360 - rise(0)
AZ = np.array(list(ASTRO.values()))
# ---- fonctions de statistique sur une configuration Xc (n,2) ----
def hits_mask(a, tol=TOL): return (np.abs(a[..., None] - TARG) <= tol).any(-1)
def vertex_angles(Y):
    out = []
    for v in range(n):
        o_ = [i for i in range(n) if i != v]
        for a, b in itertools.combinations(o_, 2):
            u, w = Y[a]-Y[v], Y[b]-Y[v]
            out.append(np.degrees(np.arccos(np.clip(u@w/np.hypot(*u)/np.hypot(*w), -1, 1))))
    return np.array(out)
def directed_bearings(Y):
    return np.array([np.degrees(np.arctan2(*(Y[j]-Y[i])))%360 for i in range(n) for j in range(n) if i != j])
def angdiff(b, a): d = np.abs(b - a) % 360; return np.minimum(d, 360 - d)
def stat_a(Y): return int(hits_mask(vertex_angles(Y)).sum())
def stat_b(Y):   # droite à ±0,3 de 65/115 vs nord, ou 25/155 (=65 vs est) : bearings mod 180
    b = directed_bearings(Y) % 180
    return int(((np.abs(b[:, None] - np.array([65., 115., 25., 155.])) <= TOL).any(1)).sum()/2)
def stat_d(Y):   # angle entre ligne de visée dirigée et azimut astro
    b = directed_bearings(Y); return int(hits_mask(angdiff(b[:, None], AZ[None, :])).sum())
def rot(Y, t): c, s = np.cos(t), np.sin(t); return Y @ np.array([[c, s], [-s, c]])
real = {"a": stat_a(X), "b": stat_b(X), "d": stat_d(X)}
print("réel :", real, "| trials a=%d b=%d d=%d" % (n*(n-1)*(n-2)//2*3, n*(n-1)//2*4, n*(n-1)*len(AZ)*3))
# modèles nuls
def null_unif(): return rng.uniform(X.min(0), X.max(0), size=X.shape)
def null_jit(s=100.): return X + rng.normal(size=X.shape) * s
res = {}
for nm, gen, ks in (("uniforme(boite)", null_unif, "a"), ("jitter100m", null_jit, "a")):
    v = np.array([stat_a(gen()) for _ in range(2000)]); res["a/" + nm] = v
    print("(a) nul %-16s moy %.2f sd %.2f  P(>=réel %d)=%.3f" % (nm, v.mean(), v.std(), real["a"], (v >= real["a"]).mean()))
# nul orientation (rotation globale) pour b et d : conserve les angles internes
vb = np.array([stat_b(rot(X, rng.uniform(0, 2*np.pi))) for _ in range(NS)])
vd = np.array([stat_d(rot(X, rng.uniform(0, 2*np.pi))) for _ in range(NS)])
print("(b) rotation: moy %.2f P(>=%d)=%.3f" % (vb.mean(), real["b"], (vb >= real["b"]).mean()))
print("(d) rotation: moy %.2f P(>=%d)=%.3f" % (vd.mean(), real["d"], (vd >= real["d"]).mean()))
# détail des hits réels pour (d) et (a)
va = vertex_angles(X); idx = [(v, a, b) for v in range(n) for a, b in itertools.combinations([i for i in range(n) if i != v], 2)]
print("(a) hits réels (angle, sigma MC):")
for k in np.where(hits_mask(va))[0]:
    v, a, b = idx[k]; r = []
    for _ in range(1500):
        Y = X + rng.normal(size=X.shape)*sig[:, None]; u, w = Y[a]-Y[v], Y[b]-Y[v]
        r.append(np.degrees(np.arccos(u@w/np.hypot(*u)/np.hypot(*w))))
    print("   %s entre %s et %s : %.2f° (sigma %.2f)" % (names[v], names[a], names[b], va[k], np.std(r)))
labs = list(ASTRO)
print("(d) hits réels :")
for i in range(n):
    for j in range(n):
        if i == j: continue
        b = np.degrees(np.arctan2(*(X[j]-X[i])))%360
        for k, a in enumerate(AZ):
            d = angdiff(b, a)
            if (abs(d-TARG) <= TOL).any(): print("   %s->%s %.2f° vs %s %.2f : %.2f°" % (names[i], names[j], b, labs[k], a, d))
# ---- (c) pierres OSM de MM5 et MM4, axes ----
import json as _j
d = _j.load(open(sys.argv[1] if len(sys.argv) > 1 else "ov4.json"))
nodes = {}
st = []
for e in d["elements"]:
    if e["type"] == "way" and e.get("tags", {}).get("area") == "yes":
        xy = np.array([T4.transform(p["lon"], p["lat"]) for p in e["geometry"]]); st.append(xy[:-1].mean(0))
st = np.array(st)
def circfit(Q):
    A = np.c_[2*Q, np.ones(len(Q))]; bb = (Q**2).sum(1); s = np.linalg.lstsq(A, bb, rcond=None)[0]
    c = s[:2]; r = np.sqrt(s[2] + c@c); return c, r
mm5 = st[(st[:, 0] > 190860) & (st[:, 0] < 190900)]; mm4 = st[(st[:, 0] > 190995) & (st[:, 0] < 191015)]
c5 = mm5.mean(0); rr = np.hypot(*(mm5-c5).T)
print("MM5 stones OSM :", len(mm5), "centre moyen OSGB", c5.round(1), "Canmore (190878,632353)")
srt = np.argsort(rr); print(" rayons triés", rr[srt].round(1))
for nm, Q in (("MM5 anneau interne(r<7.5)", mm5[rr < 7.5]), ("MM5 anneau externe(r>=7.5)", mm5[rr >= 7.5]), ("MM4", mm4)):
    if len(Q) >= 3:
        c, r = circfit(Q); lon, lat_ = T27.transform(*c)
        print(" %-28s n=%d centre OSGB %s WGS84 %.6f %.6f r=%.2f m" % (nm, len(Q), c.round(1), lat_, lon, r))
# axe majeur d'ellipse (PCA sur l'anneau externe) en cap vrai (convergence de grille incluse via enu)
def true_bearing_of_vec(E, N_, at):  # vecteur en repère OSGB -> cap vrai : convergence en ce point
    lon, lat_ = T27.transform(*at); conv = (lon + 2.0) * np.sin(np.radians(lat_))  # deg, grille -> vrai (Ouest du méridien central = négatif)
    return (np.degrees(np.arctan2(E, N_)) - conv) % 180
for nm, Q in (("MM5 ext", mm5[rr >= 7.5]), ("MM5 int", mm5[rr < 7.5])):
    if len(Q) >= 5:
        Z = Q - Q.mean(0); w, v = np.linalg.eigh(Z.T@Z); ax = v[:, 1]; print(" axe majeur %s (PCA) cap vrai %.1f° (rapport val.pr. %.2f)" % (nm, true_bearing_of_vec(ax[0], ax[1], Q.mean(0)), np.sqrt(w[1]/w[0])))
print("convergence de grille au site : %.2f°" % ((T27.transform(190878, 632353)[0] + 2.0) * np.sin(np.radians(55.54))))
# ---- (c) angles entre les axes connus (MM11 48/228 donné en cap, pas de convergence info) et les autres lignes ----
AXES = {"MM11 axe ellipse (Pollock, 48/228)": 48.0, "MM5->MM3 (Glen)": None}
b53 = brg(P["MM5"], P["MM3"])[0]; AXES["MM5->MM3 (Glen)"] = b53
print("MM5->MM3 cap vrai %.2f ; MM11 ellipse 48 : écart %.2f" % (b53, abs(b53-48)))
tc = 0; hc = []
lines = {}
for i, j in itertools.combinations(range(n), 2):
    lines["%s-%s" % (names[i], names[j])] = brg(P[names[i]], P[names[j]])[0] % 180
for an, av in AXES.items():
    for ln, lb in lines.items():
        dd = abs(lb - av % 180) % 180; dd = min(dd, 180-dd)*1.0; ddf = abs(lb - av % 180); ddf = min(ddf, 180-ddf)
        # angle entre deux droites, 0-90 ; cibles 65, 25 (=65 vs perp.)
        tc += 1
        if min(abs(ddf-65), abs(ddf-25)) <= TOL: hc.append((an, ln, round(ddf, 2)))
print("(c) droites vs axes : %d essais, hits:" % tc, hc)
# ---- (e) Eilean Donan ----
cen = (np.mean([P[k][0] for k in ["MM1","MM2","MM3","MM4","MM5","MM11"]]), np.mean([P[k][1] for k in ["MM1","MM2","MM3","MM4","MM5","MM11"]]))
fw, bw, dist = G.inv(ED[1], ED[0], cen[1], cen[0]); print("(e) ED->centre %.2f° (retour %.2f°), dist %.2f km" % (fw % 360, bw % 360, dist/1000))
fm = G.fwd(ED[1], ED[0], fw, dist/2); mid = (fm[1], fm[0]); print("   milieu route %.4f %.4f; centre->milieu %.2f°" % (mid[0], mid[1], brg(cen, mid)[0]))
for k in names:
    b, dd = brg(ED, P[k]); print("   ED->%s %.2f° %.2f km" % (k, b, dd/1000))
brED = brg(cen, ED)[0]
Ha = []; trE = 0
for v in names:
    for w_ in names:
        if w_ == v: continue
        a = vangle(P[v], ED, P[w_]); trE += 1
        if (abs(a-TARG) <= TOL).any(): Ha.append((v, w_, round(a, 2)))
print("(e) angle en X entre ED et Y : %d essais, hits %s" % (trE, Ha))
Hb = []
for k, v in lines.items():
    for ref, rn in ((brED % 180, "moor->ED 176.x/356.x"), (176.2, "E10 176.2")):
        trE += 1; dd = abs(v-ref) % 180; dd = min(dd, 180-dd)  # angle entre droites 0-90
        if min(abs(dd-65), abs(dd-25)) <= TOL: Hb.append((k, rn, round(dd, 2)))
print("(e) droites vs ligne ED : hits", Hb, "total essais (e) =", trE)
