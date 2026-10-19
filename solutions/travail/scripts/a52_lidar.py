"""A52 — la fissure est-elle le plan de l'itinéraire final d'E12 (jonction -> ruisseau remonté -> grande roche ->
10 pas N -> 10 pas E -> souche -> 8 pas), ou le ruisseau d'un des ravins de K1/K4/N1/K2, à l'échelle du LiDAR ?
Réseau d'écoulement D8 sur le MNT LiDAR HD (grille 0,5 m d'A51 ramenée à 2 m), comblement des cuvettes par
« priority flood », seuil 1 ha. Itinéraires construits pour chaque couple carrefour / grande roche de la solution
(le lit est suivi de la roche vers l'aval jusqu'au point le plus proche du carrefour) ; témoin 1 : la même
construction depuis 2 000 « roches » tirées au hasard sur le réseau ; témoin 2 : 300 fissures de substitution.
Usage : python -I a52_lidar.py <grids_filled.npz> <rayure_epee_guilhem.svg> <sortie.json>"""
import sys, json, heapq, math
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from a52_commun import fissure, resample, as_complex, disparites, variantes, substituts
from pyproj import Transformer

GR, SVG, OUT = sys.argv[1:4]
rng = np.random.default_rng(52)
T = Transformer.from_crs("EPSG:4326", "EPSG:2154", always_xy=True)
TW = Transformer.from_crs("EPSG:2154", "EPSG:4326", always_xy=True)
g = np.load(GR); z05 = g["dtm"]; X0, Y0, R0 = float(g["x0"]), float(g["y0"]), float(g["res"])
k = 4; R = R0 * k
z = z05[: z05.shape[0] // k * k, : z05.shape[1] // k * k].reshape(z05.shape[0] // k, k, z05.shape[1] // k, k).mean(axis=(1, 3))
ny, nx = z.shape                                  # ligne 0 = sud
print(f"MNT {nx} x {ny} à {R} m")

# --- comblement des cuvettes (priority flood, Barnes 2014) ---
f = z.copy(); done = np.zeros(z.shape, bool); h = []
for i in range(ny):
    for j in (0, nx - 1):
        heapq.heappush(h, (f[i, j], i, j)); done[i, j] = True
for j in range(1, nx - 1):
    for i in (0, ny - 1):
        heapq.heappush(h, (f[i, j], i, j)); done[i, j] = True
NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
while h:
    e, i, j = heapq.heappop(h)
    for di, dj in NB:
        a, b = i + di, j + dj
        if 0 <= a < ny and 0 <= b < nx and not done[a, b]:
            done[a, b] = True
            if f[a, b] <= e: f[a, b] = e + 1e-4
            heapq.heappush(h, (f[a, b], a, b))
# --- D8 ---
rec = -np.ones((ny, nx), np.int64); best = np.zeros((ny, nx))
for di, dj in NB:
    sh = np.full((ny, nx), np.inf)
    ys0, ys1 = max(0, -di), ny - max(0, di); xs0, xs1 = max(0, -dj), nx - max(0, dj)
    sh[ys0:ys1, xs0:xs1] = f[ys0 + di:ys1 + di, xs0 + dj:xs1 + dj]
    slope = (f - sh) / math.hypot(di, dj)
    upd = slope > best
    best[upd] = slope[upd]
    ii, jj = np.nonzero(upd); rec[ii, jj] = (ii + di) * nx + (jj + dj)
acc = np.ones(ny * nx); order = np.argsort(-f.ravel()); r = rec.ravel()
for c in order:
    if r[c] >= 0: acc[r[c]] += acc[c]
acc = acc.reshape(ny, nx) * R * R               # m²
stream = acc >= 1e4                              # 1 ha
print(f"cellules de réseau : {stream.sum()} ({stream.sum()*R:.0f} m de lit environ)")

def xy(c): i, j = divmod(c, nx); return X0 + (j + 0.5) * R, Y0 + (i + 0.5) * R
def cell(x, y): return int((y - Y0) / R) * nx + int((x - X0) / R)
# amont : voisin de réseau qui s'écoule vers c avec la plus grande surface drainée
up = {}
for c in np.flatnonzero(stream.ravel()):
    d = r[c]
    if d >= 0 and stream.ravel()[d]:
        if d not in up or acc.ravel()[c] > acc.ravel()[up[d]]: up[d] = c

def descend(c, L=None, cible=None):
    """chemin vers l'aval depuis c ; s'arrête après L m, ou au point le plus proche de cible=(x, y)."""
    pts, cs, s = [xy(c)], [c], 0.0
    while r[c] >= 0 and (L is None or s < L):
        c = r[c]; p = xy(c); s += math.hypot(p[0] - pts[-1][0], p[1] - pts[-1][1]); pts.append(p); cs.append(c)
        if cible is not None and s > 1500: break
    pts = np.array(pts)
    if cible is not None:
        k_ = int(np.argmin(np.hypot(pts[:, 0] - cible[0], pts[:, 1] - cible[1]))); pts = pts[: k_ + 1]
    return pts

def itineraire(jx, jy, lit, cap8=90):
    """jonction -> lit remonté (lit = chemin aval->amont, finissant à la roche) -> 7,5 m N -> 7,5 m E -> 6 m au cap cap8."""
    e = lit[-1]; n1 = e + [0, 7.5]; e1 = n1 + [7.5, 0]
    a = math.radians(cap8); e2 = e1 + [6 * math.sin(a), 6 * math.cos(a)]
    return np.vstack([[jx, jy], lit, n1, e1, e2])

F = fissure(SVG)["principal"] * np.array([1, -1])
V = variantes(F)
def score(P):
    q = as_complex(resample(P))
    dl = min(disparites(v, q[None, :])[0][0] for v in V.values())
    df = min(disparites(v, q[None, :])[1][0] for v in V.values())
    return dl, df

# carrefours et grandes roches retenus par la solution (00, § IV.3-IV.5 ; A11, A51)
cands = {"K1 cascade": ((45.42337, 6.04166), (45.42364, 6.04402)),
         "K1 ressaut amont": ((45.42337, 6.04166), (45.42288, 6.04469)),
         "K1 ressaut aval": ((45.42337, 6.04166), (45.42496, 6.04075)),
         "K2 ressaut": ((45.42204, 6.04783), (45.42146, 6.04660)),
         "K4 cascade": ((45.41707, 6.05150), (45.41678, 6.05047))}
res, chemins = {}, {}
for nom, ((la, lo), (rla, rlo)) in cands.items():
    jx, jy = T.transform(lo, la); rx, ry = T.transform(rlo, rla)
    ii, jj = np.nonzero(stream); X = X0 + (jj + 0.5) * R; Y = Y0 + (ii + 0.5) * R
    m = np.argmin(np.hypot(X - rx, Y - ry)); c_roche = ii[m] * nx + jj[m]
    lit = descend(c_roche, cible=(jx, jy))[::-1]
    Lm = np.hypot(*np.diff(lit, axis=0).T).sum()
    for cap in (90, 0, 63.5):
        P = itineraire(jx, jy, lit, cap)
        res[f"{nom} cap{cap}"] = score(P) + (float(Lm), float(np.hypot(lit[0][0] - jx, lit[0][1] - jy)))
    chemins[nom] = itineraire(jx, jy, lit, 90).tolist()
for kk, v in sorted(res.items(), key=lambda t: t[1][0]):
    print(f"  {kk:<26} libre {v[0]:.4f}  0/180° {v[1]:.4f}  (lit suivi {v[2]:.0f} m, jonction à {v[3]:.0f} m du lit)")

# témoin 1 : même construction depuis 2 000 « roches » tirées au hasard sur le réseau
cells = np.flatnonzero(stream.ravel()); null = []
for c0 in rng.choice(cells, 2000, replace=False):
    L = rng.uniform(80, 420); lit = descend(c0, L)
    if np.hypot(*np.diff(lit, axis=0).T).sum() < 0.8 * L: continue
    a = rng.uniform(0, 2 * math.pi); dj = rng.uniform(10, 70); x, y = lit[-1]
    null.append(score(itineraire(x + dj * math.cos(a), y + dj * math.sin(a), lit[::-1], 90)))
null = np.array(null)
print(f"témoin 1 ({len(null)} itinéraires au hasard) : médiane libre {np.median(null[:,0]):.4f}, 5e centile {np.percentile(null[:,0],5):.4f} ; 0/180° médiane {np.median(null[:,1]):.4f}")
rang = {kk: (float(np.mean(null[:, 0] <= v[0])), float(np.mean(null[:, 1] <= v[1]))) for kk, v in res.items()}
for kk in sorted(rang, key=lambda t: rang[t][0])[:5]: print(f"  rang de {kk:<26} : part des itinéraires au hasard au moins aussi bons {rang[kk][0]:.2f} (libre), {rang[kk][1]:.2f} (0/180°)")

# témoin 2 : la fissure est-elle plus proche de ces itinéraires que des fissures de substitution ?
SUB = substituts(F, 300, rng)
out, subs_all = {}, {}
for nom, P in chemins.items():
    q = as_complex(resample(np.array(P)))
    sub = [min(disparites(as_complex(resample(S_ * m_)), q[None, :])[0][0] for m_ in (np.array([1, 1]), np.array([-1, 1])) for S_ in (S, S[::-1])) for S in SUB]
    out[nom] = float(np.mean(np.array(sub) <= res[nom + " cap90"][0])); subs_all[nom] = [float(v) for v in sub]
    print(f"  {nom:<18} fissure {res[nom + ' cap90'][0]:.4f} ; substituts médiane {np.median(sub):.4f} ; part au moins aussi bons {out[nom]:.2f}")
json.dump(dict(candidats=res, temoin1_mediane=float(np.median(null[:, 0])), rang_vs_hasard=rang, p_substituts=out, chemins=chemins, substituts=subs_all, temoin1=null.tolist()),
          open(OUT, "w"), ensure_ascii=False, indent=1)
