"""A52 — test d'injection : la recherche de match précis (a52_toile.py) retrouve-t-elle la fissure si elle est
réellement cachée dans un cours d'eau ? On fabrique un faux ruisseau qui contient la fissure (copie exacte, ou recopiée
avec un tremblé du niveau de l'écart entre deux numérisations), prolongée de chaque côté par une ligne sinueuse, et on
applique la même grille de fenêtres, sans puis avec le recadrage continu.
Usage : python -I a52_injection.py <A52_fissure_hd.json>"""
import sys, json
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from a52_commun import resample, as_complex

d = json.load(open(sys.argv[1])); N = 120
F = np.vstack([d["tronc"], d["queue"][1:]]) * [1, -1]
Lf = np.hypot(*np.diff(F, axis=0).T).sum(); zf = resample(F, N); Rg = np.sqrt(((zf - zf.mean(0)) ** 2).sum(1).mean())
ep = lambda x: 100 * np.sqrt(max(x, 0)) * Rg / Lf
q = as_complex(resample(F, N)); m = as_complex(resample(F * [-1, 1], N)); V = np.array([q, q[::-1], m, m[::-1]])
LONG = [300, 450, 700, 1000, 1500, 2200, 3300, 5000, 7000, 10000, 15000]
def fen(P, dd, s0, w):
    S = s0[:, None] + w[:, None] * np.linspace(0, 1, N)[None, :]
    return np.stack([np.interp(S, dd, P[:, 0]), np.interp(S, dd, P[:, 1])], -1)
def affine(P, dd, s0, w):
    best = (9.0, s0, w)
    for fs, fw in ((1 / 12, 1.3), (1 / 48, 1.07), (1 / 200, 1.015)):
        A, B = np.meshgrid(best[1] + np.linspace(-fs, fs, 9) * best[2], best[2] * np.exp(np.linspace(-np.log(fw), np.log(fw), 9)))
        A, B = A.ravel(), B.ravel(); ok = (A >= 0) & (A + B <= dd[-1]); A, B = A[ok], B[ok]
        if not len(A): break
        Z = as_complex(fen(P, dd, A, B)); dl = 1 - (np.abs(Z @ np.conj(V).T) ** 2).max(1); j = int(np.argmin(dl))
        if dl[j] < best[0]: best = (float(dl[j]), A[j], B[j])
    return best[0]
rng = np.random.default_rng(0)
print("longueur   copie      grossier  affiné")
for Lm in (700, 1300, 2600, 4100):
    for bruit in (0.0, 1.0):
        G = resample(F, 600); G = (G - G[0]) * Lm / Lf
        if bruit:   # tremblé lisse d'amplitude comparable au plancher de mesure (0,8 % de la longueur)
            G = G + ndi.gaussian_filter1d(rng.normal(0, 1, G.shape), 6, axis=0) * 0.008 * Lm * 2.2
        a = G[0] + np.cumsum(rng.normal(0, 1, (200, 2)) + [0, 4], axis=0)[::-1] * Lm / 2000
        b = G[-1] + np.cumsum(rng.normal(0, 1, (200, 2)) + [0, -4], axis=0) * Lm / 2000
        P = np.vstack([a, G, b]); dd = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
        W = np.array([(s0, w) for w in LONG if w <= dd[-1] for s0 in np.arange(0, dd[-1] - w + 1e-6, w / 12)])
        Z = as_complex(fen(P, dd, W[:, 0], W[:, 1])); dl = 1 - (np.abs(Z @ np.conj(V).T) ** 2).max(1)
        r = min(affine(P, dd, *W[i]) for i in np.argsort(dl)[:100])
        print(f"{Lm:>6} m  {'tremblée' if bruit else 'exacte  '}  {ep(dl.min()):6.2f} %  {ep(r):6.2f} %")
