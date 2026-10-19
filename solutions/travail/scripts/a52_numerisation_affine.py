"""A52 — affinage de la numérisation (après relecture de l'utilisateur, 19 octobre 2026) : la première version suivait
le bord intérieur du trait peint dans les virages (le chemin le plus court coupe les coins d'un trait large de 8-10 px).
Ici le chemin est contraint à l'axe du trait : masque du trait (luminosité / fond local < seuil), coût minimal sur la
ligne médiane (inverse du carré de la distance au bord du masque), couloir de ± 14 px autour de la version 1,
mêmes extrémités (départ, fourche, fin, bout de la branche, extrémités de la boucle).
Usage : python -I a52_numerisation_affine.py <photo> <fissure_v1.json> <sortie.json> <controle.png> [seuil=0.72]"""
import sys, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

PHOTO, V1, OUT, CTRL = sys.argv[1:5]
SEUIL = float(sys.argv[5]) if len(sys.argv) > 5 else 0.72
rgb = np.asarray(Image.open(PHOTO).convert("RGB")).astype(float); g = rgb.min(axis=2)
gs = ndi.gaussian_filter(g, 1.0); ratio = gs / np.maximum(ndi.grey_closing(gs, size=(25, 25)), 1)
H, W = g.shape
v1 = json.load(open(V1))

def chemin(L, r=14):
    L = np.array(L, float)
    m = np.zeros((H, W), bool)
    for (x0, y0), (x1, y1) in zip(L[:-1], L[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for t in np.linspace(0, 1, n): m[int(round(y0 + (y1 - y0) * t)), int(round(x0 + (x1 - x0) * t))] = True
    cor = ndi.binary_dilation(m, iterations=r)
    trait = (ratio < SEUIL) & cor
    trait = ndi.binary_closing(trait, iterations=1) & cor
    dt = ndi.distance_transform_edt(trait)
    ys, xs = np.nonzero(cor); idx = -np.ones((H, W), np.int64); idx[ys, xs] = np.arange(len(ys))
    c = np.where(trait[ys, xs], 0.05 + 1.0 / (1.0 + dt[ys, xs]) ** 2, 4.0 + 4 * ratio[ys, xs])
    rows, cols, w = [], [], []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        y2, x2 = ys + dy, xs + dx; ok = (y2 < H) & (x2 >= 0) & (x2 < W)
        j = np.where(ok, idx[np.clip(y2, 0, H - 1), np.clip(x2, 0, W - 1)], -1); ok &= j >= 0
        rows.append(np.flatnonzero(ok)); cols.append(j[ok]); w.append((c[ok] + c[j[ok]]) / 2 * np.hypot(dy, dx))
    G = coo_matrix((np.concatenate(w), (np.concatenate(rows), np.concatenate(cols))), shape=(len(ys), len(ys))).tocsr()
    def snap(p):   # extrémité : le point du trait le plus central à moins de 5 px
        x, y = int(round(p[0])), int(round(p[1])); win = np.where(cor[y - 5:y + 6, x - 5:x + 6], dt[y - 5:y + 6, x - 5:x + 6], -1)
        if win.max() <= 0: return idx[y, x]
        dy, dx = np.unravel_index(np.argmax(win), win.shape); return idx[y - 5 + dy, x - 5 + dx]
    ia, ib = snap(L[0]), snap(L[-1])
    _, pred = dijkstra(G, directed=False, indices=ia, return_predecessors=True)
    out = [ib]
    while out[-1] != ia: out.append(pred[out[-1]])
    P = np.c_[xs[out[::-1]], ys[out[::-1]]].astype(float)
    return ndi.uniform_filter1d(P, 3, axis=0, mode="nearest"), float(np.mean(trait[ys[out], xs[out]]))
# points de passage imposés après relecture (pointes en V que le plus court chemin couperait) : (partie, x, y)
PASSAGES = [("tronc", 750, 1474), ("tronc", 761, 1480), ("tronc", 772, 1486)]   # pointe du petit triangle au bas du 3e lobe et son côté bas (zone 5)
def chemin_par(L, pts, r):
    L = np.array(L, float); cut = sorted(((int(np.argmin(np.hypot(*(L - p).T))), j, p) for j, p in enumerate(pts)), key=lambda t: (t[0], t[1]))
    cut = [(i, p) for i, _, p in cut]
    morceaux, i0, a_ = [], 0, None
    for i, p in cut:
        seg = np.vstack([L[i0:i + 1], [p]]) if a_ is None else np.vstack([[a_], L[i0:i + 1], [p]])
        morceaux.append(seg); i0, a_ = i, np.array(p, float)
    morceaux.append(np.vstack([[a_], L[i0:]]) if a_ is not None else L)
    res_ = [chemin(m, r) for m in morceaux]
    return np.vstack([m[0] if j == 0 else m[0][1:] for j, m in enumerate(res_)]), float(np.mean([m[1] for m in res_]))
res = dict(v1); res["seuil"] = SEUIL; res["methode"] = "axe du trait (a52_numerisation_affine.py)"; res["passages_imposes"] = PASSAGES; res["boucle_points"] = [(782, 1022), (800, 1025), (820, 1016), (838, 1006), (848, 999), (843, 986), (838, 977)]
# la boucle (relecture de l'utilisateur) : côté bas du parallélogramme, de la jonction en bas à gauche jusqu'au bord de
# la gouttière, puis remontée le long de ce bord jusqu'au tronc ; points relevés sur un agrandissement x 5
BOUCLE = [(782, 1022), (800, 1025), (820, 1016), (838, 1006), (848, 999), (843, 986), (838, 977)]
for k in ("tronc", "queue", "verte", "bleue"):
    pts = [np.array([x, y], float) for kk, x, y in PASSAGES if kk == k]
    if k == "bleue": P, part = chemin_par(BOUCLE, [np.array(p_, float) for p_ in BOUCLE[1:-1]], r=5)
    else: P, part = chemin_par(v1[k], pts, r=14 if k in ("tronc", "queue") else 8)
    res[k] = P.tolist()
    d_ = np.hypot(*(np.array(v1[k])[None, :, :] - P[::max(1, len(P) // 300), None, :]).transpose(2, 0, 1)).min(axis=1)
    print(f"{k:<6} {np.hypot(*np.diff(P, axis=0).T).sum():6.0f} px ; {100*part:.0f} % du chemin sur le trait ; écart à la v1 : médiane {np.median(d_):.1f} px, max {d_.max():.1f} px")
json.dump(res, open(OUT, "w"))
# planche : photo | v1 | v2
x0, y0, x1, y1 = 580, 110, 990, 1900
a = Image.open(PHOTO).convert("RGB").crop((x0, y0, x1, y1)); panels = [a]
for src in (v1, res):
    b = a.copy(); dr = ImageDraw.Draw(b)
    for k, col in (("tronc", (255, 0, 0)), ("queue", (255, 0, 0)), ("verte", (0, 230, 0)), ("bleue", (0, 170, 255))):
        dr.line([(x - x0, y - y0) for x, y in src[k]], fill=col, width=2)
    panels.append(b)
out = Image.new("RGB", (a.width * 3 + 40, a.height), "white")
for i, p in enumerate(panels): out.paste(p, (i * (a.width + 20), 0))
out.save(CTRL); print("contrôle", CTRL)
