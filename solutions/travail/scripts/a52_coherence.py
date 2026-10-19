"""A52 — indice de cohérence de la fissure avec le ruisseau du Rebouchet, les autres ruisseaux, les côtes (région par
région) et la ligne d'horizon du rempart.

Deux ressemblances, calculées sur chaque fenêtre glissante de chaque cible :
  - forme globale : disparité de Procrustes (60 points, similitude libre, deux sens, miroir) ; 0 = identique ;
  - motif des lobes : corrélation |r| entre l'écart à la corde de la fissure et celui de la fenêtre (100 points en
    abscisse curviligne, deux sens, miroir) ; 1 = mêmes lobes aux mêmes endroits. Cette mesure ignore l'allongement,
    qui domine la première, et ne regarde que ce qui distingue la fissure (trois lobes, deux à droite, un à gauche).
Indice de cohérence (IC) d'une cible = part des 300 fissures de substitution (même sinuosité, même allongement,
lobes au hasard) dont la meilleure ressemblance avec cette cible est MOINS bonne que celle de la vraie fissure.
IC 50 = ce que donne une ligne quelconque ; IC >= 95 = remarquable (1 chance sur 20) ; IC >= 99 = fort.

Usage : python -I a52_coherence.py <svg> <cours_d_eau.json> <troncon_hydrographique.json> <grids_filled.npz>
                                   <ne_10m_countries.geojson> <horizon.json> <sortie.json> <figure.png>"""
import sys, json, math, heapq
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from a52_commun import fissure, resample, as_complex, variantes, substituts
from pyproj import Transformer
from shapely.geometry import shape, LineString, MultiLineString
from shapely.ops import linemerge
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

SVG, CDE, HYD, GR, NE, HOR, OUT, FIG = sys.argv[1:9]
rng = np.random.default_rng(52)
T = Transformer.from_crs("EPSG:4326", "EPSG:2154", always_xy=True)
TW = Transformer.from_crs("EPSG:2154", "EPSG:4326", always_xy=True)
F = fissure(SVG)["principal"] * np.array([1, -1])
SUB = substituts(F, 300, rng)

def profil(P, n=100):
    Q = resample(P, n); u = Q[-1] - Q[0]; L = np.hypot(*u)
    if L == 0: return np.zeros(n)
    u = u / L; d = u[0] * (Q - Q[0])[:, 1] - u[1] * (Q - Q[0])[:, 0]
    s = d.std(); return (d - d.mean()) / s if s > 1e-9 else np.zeros(n)

# ---------- fenêtres ----------
W, Z, META, GRP = [], [], [], []
def ajoute(lignes, longueurs, groupe, pas=15, geo=None):
    for k, p in enumerate(lignes):
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
        for w in longueurs:
            if w > d[-1]: continue
            for s0 in np.arange(0, d[-1] - w + 1e-6, w / pas):
                s = np.linspace(s0, s0 + w, 100)
                q = np.c_[np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])]
                W.append(resample(q, 60)); Z.append(profil(q)); GRP.append(groupe)
                META.append(dict(groupe=groupe, L=float(w), ligne=k, s0=float(s0), pts=q[::5].tolist(), geo=geo))

def lignes_geojson(fn, filt=None):
    out = []
    for f in json.load(open(fn))["features"]:
        if filt and not filt(f["properties"]): continue
        g = shape(f["geometry"])
        for l in (g.geoms if hasattr(g, "geoms") else [g]):
            out.append(LineString([T.transform(x, y) for x, y, *_ in l.coords]))
    m = linemerge(MultiLineString(out))
    return [np.array(l.coords) for l in (m.geoms if hasattr(m, "geoms") else [m])]

# 1. ruisseau de Rebouchet (BD TOPO, tracé entier)
reb = lignes_geojson(CDE, lambda p: p.get("toponyme") == "Ruisseau de Rebouchet")
print(f"Rebouchet BD TOPO : {sum(np.hypot(*np.diff(p, axis=0).T).sum() for p in reb):.0f} m")
ajoute(reb, [150, 200, 270, 360, 480, 640, 850, 1100, 1500, 2000, 2700, 3600, 4800], "Rebouchet (BD TOPO)", geo="l93")

# 2. Rebouchet au LiDAR : thalweg D8 sur le MNT 2 m, de la tête à la sortie de l'emprise, passant par la cascade de K1
g = np.load(GR); z05 = g["dtm"]; X0, Y0, R0 = float(g["x0"]), float(g["y0"]), float(g["res"]); k = 4; R = R0 * k
z = z05[: z05.shape[0] // k * k, : z05.shape[1] // k * k].reshape(z05.shape[0] // k, k, z05.shape[1] // k, k).mean(axis=(1, 3))
ny, nx = z.shape; f = z.copy(); done = np.zeros(z.shape, bool); h = []
for i in range(ny):
    for j in (0, nx - 1): heapq.heappush(h, (f[i, j], i, j)); done[i, j] = True
for j in range(1, nx - 1):
    for i in (0, ny - 1): heapq.heappush(h, (f[i, j], i, j)); done[i, j] = True
NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
while h:
    e, i, j = heapq.heappop(h)
    for di, dj in NB:
        a, b = i + di, j + dj
        if 0 <= a < ny and 0 <= b < nx and not done[a, b]:
            done[a, b] = True
            if f[a, b] <= e: f[a, b] = e + 1e-4
            heapq.heappush(h, (f[a, b], a, b))
rec = -np.ones((ny, nx), np.int64); best = np.zeros((ny, nx))
for di, dj in NB:
    sh = np.full((ny, nx), np.inf); ys0, ys1 = max(0, -di), ny - max(0, di); xs0, xs1 = max(0, -dj), nx - max(0, dj)
    sh[ys0:ys1, xs0:xs1] = f[ys0 + di:ys1 + di, xs0 + dj:xs1 + dj]
    sl = (f - sh) / math.hypot(di, dj); upd = sl > best; best[upd] = sl[upd]
    ii, jj = np.nonzero(upd); rec[ii, jj] = (ii + di) * nx + (jj + dj)
acc = np.ones(ny * nx); r_ = rec.ravel()
for c in np.argsort(-f.ravel()):
    if r_[c] >= 0: acc[r_[c]] += acc[c]
up = {}
for c in np.flatnonzero(acc >= 2500):
    d_ = r_[c]
    if d_ >= 0 and (d_ not in up or acc[c] > acc[up[d_]]): up[d_] = c
xy = lambda c: (X0 + (c % nx + 0.5) * R, Y0 + (c // nx + 0.5) * R)
cx, cy = T.transform(6.04402, 45.42364)
c0 = int((cy - Y0) / R) * nx + int((cx - X0) / R)
c0 = max([c0 + di * nx + dj for di in range(-3, 4) for dj in range(-3, 4)], key=lambda c: acc[c])
amont = [c0]
while amont[-1] in up: amont.append(up[amont[-1]])
aval = [c0]
while r_[aval[-1]] >= 0: aval.append(r_[aval[-1]])
thal = np.array([xy(c) for c in amont[::-1] + aval[1:]])
print(f"Rebouchet LiDAR : thalweg de {np.hypot(*np.diff(thal, axis=0).T).sum():.0f} m dans l'emprise du MNT")
ajoute([thal], [50, 80, 120, 180, 250, 350, 500, 700, 1000, 1400], "Rebouchet (LiDAR 2 m)", geo="l93")

# 3. tous les ruisseaux à 5 km (BD TOPO)
hyd = lignes_geojson(HYD, lambda p: p.get("nature") == "Ecoulement naturel")
ajoute(hyd, [150, 200, 270, 360, 480, 640, 850, 1100, 1500, 2000, 2700], "Ruisseaux à 5 km (BD TOPO)", pas=12, geo="l93")

# 4. côtes et frontières de l'emprise de la carte, par région
KX = math.cos(math.radians(46)) * 111.32; KY = 110.57
def region(pays, lo, la):
    if pays == "France":
        if la > 48.9 and lo > -1.0: return "Manche et Flandres"
        if lo < -1.0 and la > 46.9: return "Bretagne"
        if la < 43.5 and lo > 2.6: return "Méditerranée (France, Espagne)"
        if la < 43.5: return "Pyrénées (frontière)"
        if lo < -0.9: return "Côte aquitaine"
        return "France intérieure (frontières E)"
    if pays == "Spain":
        if la > 42.6 and lo < -1.6: return "Galice, Asturies, Cantabrie"
        if la > 42.0 and lo > -2.0 and lo < 3.4: return "Pyrénées (frontière)"
        if lo > -1.0 or la > 39.0 and lo > -3: return "Méditerranée (France, Espagne)"
        return "Andalousie et Portugal"
    if pays == "Portugal": return "Andalousie et Portugal"
    if pays == "Ireland": return "Irlande"
    if pays == "United Kingdom":
        if lo < -5.4 and la < 55.4 and la > 54.0: return "Irlande"
        if la > 55.0: return "Écosse"
        if lo < -2.7 and la > 51.35 and la < 53.5: return "Pays de Galles"
        if la < 51.35 and lo < -2.9: return "Cornouailles et Devon"
        return "Angleterre (S et E)"
    if pays in ("Belgium", "Netherlands", "Luxembourg", "Germany"): return "Manche et Flandres"
    if pays == "Andorra": return "Pyrénées (frontière)"
    return None
LON0, LON1, LAT0, LAT1 = -11.0, 9.0, 35.5, 60.0
for ft in json.load(open(NE))["features"]:
    gg = ft["geometry"]; pays = ft["properties"]["ADMIN"]
    for poly in (gg["coordinates"] if gg["type"] == "MultiPolygon" else [gg["coordinates"]]):
        for ring in poly:
            rr = np.array(ring)[:, :2]
            ins = (rr[:, 0] >= LON0) & (rr[:, 0] <= LON1) & (rr[:, 1] >= LAT0) & (rr[:, 1] <= LAT1)
            if ins.sum() < 5: continue
            idx = np.where(ins)[0]
            for seg in np.split(idx, np.where(np.diff(idx) > 1)[0] + 1):
                if len(seg) < 5: continue
                p = rr[seg]; P = np.c_[p[:, 0] * KX, p[:, 1] * KY]
                n0 = len(W); ajoute([P], [40, 60, 90, 135, 200, 300, 450, 700], "côtes", geo="km")
                for i in range(n0, len(W)):
                    lo, la = np.array(META[i]["pts"][10]) / [KX, KY]
                    reg = region(pays, lo, la); GRP[i] = META[i]["groupe"] = reg or "autres côtes (hors carte)"
W = as_complex(np.array(W)); Z = np.array(Z); GRP = np.array(GRP)
groupes = sorted(set(GRP), key=lambda g_: (not g_.startswith("Reb"), not g_.startswith("Ruis"), g_))
print(f"{len(W)} fenêtres, {len(groupes)} cibles")

def scores(P):
    """meilleure disparité (min) et meilleure corrélation de lobes (max) par cible, et l'indice de la fenêtre."""
    dl = np.full(len(W), 9.0)
    for q in variantes(P).values():
        dl = np.minimum(dl, 1 - np.abs((np.conj(q)[None, :] * W).sum(axis=1)) ** 2)
    pf = profil(P); rc = np.maximum(np.abs(Z @ pf), np.abs(Z @ pf[::-1])) / len(pf)
    out = {}
    for g_ in groupes:
        m = np.flatnonzero(GRP == g_)
        i1, i2 = m[np.argmin(dl[m])], m[np.argmax(rc[m])]
        out[g_] = (float(dl[i1]), float(rc[i2]), int(i1), int(i2))
    return out
reel = scores(F)
sub = [scores(s) for s in SUB]

# ---------- horizon du rempart ----------
H = json.load(open(HOR))["horizon"]; az = np.array(sorted(int(a) for a in H)); el = np.array([H[str(a)][0] for a in az])
def prof_chord(P, n):
    Q = resample(P, 400); u = (Q[-1] - Q[0]) / np.hypot(*(Q[-1] - Q[0]))
    s = (Q - Q[0]) @ u; d = u[0] * (Q - Q[0])[:, 1] - u[1] * (Q - Q[0])[:, 0]; o = np.argsort(s)
    return np.interp(np.linspace(s.min(), s.max(), n), s[o], d[o])
def horizon(P):
    b = (-1, None)
    for i0 in range(len(az)):
        for i1 in range(i0 + 15, len(az) + 1):
            e = el[i0:i1]
            for rev in (False, True):
                pr = prof_chord(P[::-1] if rev else P, len(e)); c = np.corrcoef(pr, e)[0, 1]
                for sg in (1, -1):
                    if sg * c > b[0]: b = (sg * c, (i0, i1, rev, sg))
    return b
hr = horizon(F); hs = np.array([horizon(s)[0] for s in SUB])

# ---------- tableau ----------
res = {}
print(f"\n{'cible':<36}{'forme globale':>16}{'IC':>6}{'lobes |r|':>12}{'IC':>6}   meilleure fenêtre (lobes)")
for g_ in groupes:
    d0, r0, i1, i2 = reel[g_]
    ds = np.array([s[g_][0] for s in sub]); rs = np.array([s[g_][1] for s in sub])
    ic1 = 100 * np.mean(ds > d0); ic2 = 100 * np.mean(rs < r0)
    m = META[i2]; c = np.array(m["pts"][10])
    if m["geo"] == "l93": lo, la = TW.transform(*c); loc = f"{la:.4f} N {lo:.4f} E"
    else: loc = f"{c[1]/KY:.2f} N {c[0]/KX:.2f} E"
    unit = "m" if m["geo"] == "l93" else "km"
    res[g_] = dict(disparite=d0, ic_forme=ic1, r_lobes=r0, ic_lobes=ic2, fenetre_lobes=dict(L=m["L"], unite=unit, centre=loc, pts=m["pts"], geo=m["geo"]),
                   fenetre_forme=dict(L=META[i1]["L"], pts=META[i1]["pts"]), n_fenetres=int(np.sum(GRP == g_)))
    print(f"{g_:<36}{d0:>16.4f}{ic1:>6.0f}{r0:>12.2f}{ic2:>6.0f}   {m['L']:.0f} {unit}, {loc}")
ich = 100 * np.mean(hs < hr[0])
print(f"{'Horizon du rempart (90-164°)':<36}{'':>16}{'':>6}{hr[0]:>12.2f}{ich:>6.0f}   azimuts {az[hr[1][0]]}-{az[hr[1][1]-1]}°")
res["Horizon du rempart (90-164°)"] = dict(r_lobes=hr[0], ic_lobes=ich, azimuts=[int(az[hr[1][0]]), int(az[hr[1][1] - 1])])
# indice global corrigé du nombre de cibles : la meilleure des cibles pour la vraie fissure contre la meilleure pour chaque substitut
best_real = max(100 * np.mean(np.array([s[g_][1] for s in sub]) < reel[g_][1]) for g_ in groupes)
best_sub = [max(100 * np.mean(np.array([t[g_][1] for t in sub]) < s[g_][1]) for g_ in groupes) for s in sub]
icg = 100 * np.mean(np.array(best_sub) < best_real)
print(f"\nmeilleur IC (lobes) toutes cibles confondues : {best_real:.0f} ; un substitut atteint au moins ce maximum dans {100-icg:.0f} % des cas")
res["_global"] = dict(meilleur_ic_lobes=best_real, part_substituts_au_moins=100 - icg)
json.dump(res, open(OUT, "w"), ensure_ascii=False, indent=1)

# ---------- figure ----------
fig = plt.figure(figsize=(18, 11))
ax = fig.add_axes([0.05, 0.56, 0.42, 0.40])
noms = groupes + ["Horizon du rempart (90-164°)"]
ic_f = [res[n_].get("ic_forme", np.nan) for n_ in noms]; ic_l = [res[n_]["ic_lobes"] for n_ in noms]
yy = np.arange(len(noms))
ax.barh(yy - 0.2, ic_f, 0.4, color="0.6", label="forme globale"); ax.barh(yy + 0.2, ic_l, 0.4, color="tab:blue", label="motif des lobes")
ax.axvline(50, color="k", lw=0.8, ls=":"); ax.axvline(95, color="tab:red", lw=1, ls="--")
ax.text(94.5, -0.7, "95 = remarquable", color="tab:red", fontsize=8, ha="right")
ax.text(50.5, -0.7, "50 = hasard", fontsize=8)
ax.set_yticks(yy); ax.set_yticklabels(noms, fontsize=8); ax.invert_yaxis(); ax.set_xlim(0, 100)
ax.set_xlabel("indice de cohérence (part des fissures de substitution moins ressemblantes, %)"); ax.legend(fontsize=8, loc="lower right")
ax.set_title("Indice de cohérence de la fissure, cible par cible", fontsize=11)

def superpose(ax, g_, titre):
    m = res[g_]["fenetre_lobes"]; P = np.array(m["pts"]); q = as_complex(resample(P, 100))
    bestv = None
    for G in (F, F[::-1], F * [-1, 1], (F * [-1, 1])[::-1]):
        gq = as_complex(resample(G, 100)); ip = (np.conj(gq) * q).sum()
        if bestv is None or abs(ip) > abs(bestv[0]): bestv = (ip, gq)
    ga = bestv[1] * bestv[0] / abs(bestv[0])
    ax.plot(q.real, q.imag, "b-", lw=2, label=f"{g_} ({m['L']:.0f} {m['unite']})"); ax.plot(ga.real, ga.imag, "r-", lw=1.2, label="fissure, meilleur calage")
    ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([]); ax.legend(fontsize=7, loc="best")
    ax.set_title(f"{titre}\n|r| lobes {res[g_]['r_lobes']:.2f}, IC {res[g_]['ic_lobes']:.0f} ; centre {m['centre']}", fontsize=9)
cotes = [g_ for g_ in groupes if not g_.startswith(("Reb", "Ruis"))]
top_cote = max(cotes, key=lambda g_: res[g_]["ic_lobes"])
for k_, (g_, t_) in enumerate([("Rebouchet (LiDAR 2 m)", "Meilleure fenêtre du Rebouchet (LiDAR)"), ("Rebouchet (BD TOPO)", "Meilleure fenêtre du Rebouchet (BD TOPO)"),
                               ("Ruisseaux à 5 km (BD TOPO)", "Meilleur ruisseau à 5 km"), (top_cote, f"Meilleure côte : {top_cote}")]):
    superpose(fig.add_axes([0.52 + 0.24 * (k_ % 2), 0.56 - 0.47 * (k_ // 2) + (0.0 if k_ < 2 else 0.0), 0.22, 0.38]), g_, t_)
# plan du Rebouchet LiDAR avec la meilleure fenêtre
ax = fig.add_axes([0.05, 0.06, 0.20, 0.40])
ax.plot(thal[:, 0], thal[:, 1], "c-", lw=1.5, label="Rebouchet (thalweg LiDAR)")
for rb in reb: ax.plot(rb[:, 0], rb[:, 1], "b-", lw=0.6, alpha=0.6)
bw = np.array(res["Rebouchet (LiDAR 2 m)"]["fenetre_lobes"]["pts"]); ax.plot(bw[:, 0], bw[:, 1], "r-", lw=3, label="meilleure fenêtre (lobes)")
for nm, (la, lo) in {"K1": (45.42337, 6.04166), "K4": (45.41707, 6.05150), "cascade K1": (45.42364, 6.04402), "tour": (45.4291, 6.0308)}.items():
    x_, y_ = T.transform(lo, la); ax.plot(x_, y_, "k^"); ax.text(x_ + 20, y_ + 20, nm, fontsize=8)
ax.set_aspect("equal"); ax.set_xlim(X0, X0 + nx * R); ax.set_ylim(Y0, Y0 + ny * R); ax.legend(fontsize=7, loc="lower left"); ax.set_xticks([]); ax.set_yticks([])
ax.set_title("Emprise du MNT LiDAR (1,95 × 1,75 km)", fontsize=9)
# horizon
ax = fig.add_axes([0.28, 0.06, 0.20, 0.40])
i0, i1, rev, sg = hr[1]; e = el[i0:i1]; pr = sg * prof_chord(F[::-1] if rev else F, len(e))
pr = (pr - pr.mean()) / pr.std() * e.std() + e.mean()
ax.plot(az, el, "b-", lw=2, label="horizon du rempart"); ax.plot(az[i0:i1], pr, "r-", lw=1.2, label="fissure couchée, meilleur calage")
ax.set_xlabel("azimut (°)"); ax.set_ylabel("hauteur (°)"); ax.legend(fontsize=7)
ax.set_title(f"Horizon : r = {hr[0]:.2f}, IC {ich:.0f}", fontsize=9)
fig.savefig(FIG, dpi=85, bbox_inches="tight"); print("figure", FIG)
