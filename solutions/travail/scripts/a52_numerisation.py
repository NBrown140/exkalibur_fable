"""A52 — renumérisation de la fissure sur la photo fournie par l'utilisateur le 19 octobre 2026
(Photos/epee_lame_fissure_hd.jpg, 1 500 x 2 000 px, lame large d'environ 330 px, soit 2 fois la photo HD communautaire).
Méthode : (1) recalage du tracé SVG communautaire sur la photo (chanfrein), pour avoir un couloir de recherche ;
(2) carte du trait sombre (chapeau haut-de-forme noir sur le minimum des canaux RVB) ; (3) chemin de coût minimal
(Dijkstra) dans un couloir de 22 px autour du tracé recalé, entre les nœuds de la fissure (départ, fourche, fin,
bout de la branche, extrémités de la boucle), ce qui suit le milieu du trait peint au pixel près.
Sorties : fissure_hd.json (polylignes en px de la photo, y vers le bas) et une planche de contrôle.
Ajustements : recalage local du couloir (± 30 px), couloir de 22 px, coût = (luminosité / fond local)^10, qui suit le cœur le plus sombre du trait, départ prolongé vers le haut ; le haut du tronc
(jusqu'à y = 626) et la fourche sont imposés par des points de passage relevés à l'œil (zoom x 3), voir HAUT, BRANCHE.
Usage : python -I a52_numerisation.py <photo> <svg> <sortie.json> <controle.png>"""
import sys, json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.optimize import minimize
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from a52_commun import parse_svg, transform, resample

PHOTO, SVG, OUT, CTRL = sys.argv[1:5]
rgb = np.asarray(Image.open(PHOTO).convert("RGB")).astype(float)
g = rgb.min(axis=2)
bh13 = ndi.grey_closing(g, size=(13, 13)) - g                    # pour le recalage (trait et son ombre)
gs = ndi.gaussian_filter(g, 1.0); fond = ndi.grey_closing(gs, size=(25, 25))
ratio = np.clip(gs / np.maximum(fond, 1), 0, 1)                    # 1 = fond clair, ~0,5 = cœur du trait
bh = ndi.gaussian_filter(ndi.grey_closing(g, size=(17, 17)) - g, 1.2)
subs = parse_svg(SVG); P = np.vstack(subs)
dist = ndi.distance_transform_edt(~(bh13 > 35))
def cout(p):
    q = transform(P, p); return np.mean(np.minimum(ndi.map_coordinates(dist, [q[:, 1], q[:, 0]], order=1, mode="nearest"), 15) ** 2)
best = None
for tx in range(640, 690, 8):
    for ty in range(150, 230, 8):
        for sc in (1.85, 1.95, 2.05):
            r = minimize(cout, [tx, ty, sc, 0.05], method="Nelder-Mead", options=dict(xatol=0.05, fatol=1e-4, maxiter=1500))
            if best is None or r.fun < best.fun: best = r
reg = best.x
print(f"recalage du SVG : échelle {reg[2]:.3f}, rotation {np.degrees(reg[3]):.2f}°")
queue, verte, tronc, bleue = [transform(resample(s, max(20, int(len(s) * 6))), reg) for s in subs]
# recalage local : les deux photos ne sont pas prises sous le même angle ; chaque portion du tracé (± 40 sommets) est
# décalée de la translation (± 30 px) qui la pose au mieux sur les traits sombres, puis les décalages sont lissés
dloc = ndi.distance_transform_edt(~(ndi.gaussian_filter(ndi.grey_closing(g, size=(11, 11)) - g, 1.0) > 22))
def local(L):
    sh = []
    for i in range(len(L)):
        seg = L[max(0, i - 40):i + 41]; best_ = (1e9, 0, 0)
        for dx in range(-30, 31, 2):
            for dy in range(-30, 31, 2):
                v = np.mean(np.minimum(ndi.map_coordinates(dloc, [seg[:, 1] + dy, seg[:, 0] + dx], order=0, mode="nearest"), 8) ** 2)
                if v < best_[0]: best_ = (v, dx, dy)
        sh.append(best_[1:])
    sh = ndi.uniform_filter1d(np.array(sh, float), 31, axis=0, mode="nearest")
    return L + sh
t0 = tronc.copy(); tronc = local(tronc); queue = local(queue)
dec = tronc[-1] - t0[-1]; verte = verte + dec                       # la branche suit la fourche
from scipy.spatial import cKDTree as _K
bleue = bleue + (tronc - t0)[_K(t0).query(bleue.mean(0))[1]]        # la boucle suit le tronc voisin

H, Wd = g.shape
def couloir(lignes, r=22):
    m = np.zeros((H, Wd), bool)
    for L in lignes:
        for x, y in resample(L, int(np.hypot(*np.diff(L, axis=0).T).sum())):
            m[max(0, int(y) - 1):int(y) + 2, max(0, int(x) - 1):int(x) + 2] = True
    return ndi.binary_dilation(m, iterations=r)
def chemin(mask, a, b):
    ys, xs = np.nonzero(mask); idx = -np.ones((H, Wd), np.int64); idx[ys, xs] = np.arange(len(ys))
    c = 0.02 + ratio[ys, xs] ** 10                                # coût faible au cœur (le plus sombre) du trait
    rows, cols, w = [], [], []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        y2, x2 = ys + dy, xs + dx; ok = (y2 < H) & (x2 >= 0) & (x2 < Wd)
        j = np.where(ok, idx[np.clip(y2, 0, H - 1), np.clip(x2, 0, Wd - 1)], -1); ok &= j >= 0
        rows.append(np.flatnonzero(ok)); cols.append(j[ok]); w.append((c[ok] + c[j[ok]]) / 2 * np.hypot(dy, dx))
    G = coo_matrix((np.concatenate(w), (np.concatenate(rows), np.concatenate(cols))), shape=(len(ys), len(ys))).tocsr()
    def snap(p):
        x, y = p; win = np.where(mask[int(y) - 6:int(y) + 7, int(x) - 6:int(x) + 7], bh[int(y) - 6:int(y) + 7, int(x) - 6:int(x) + 7], -1)
        dy, dx = np.unravel_index(np.argmax(win), win.shape)
        return idx[int(y) - 6 + dy, int(x) - 6 + dx]
    ia, ib = snap(a), snap(b)
    _, pred = dijkstra(G, directed=False, indices=ia, return_predecessors=True)
    out = [ib]
    while out[-1] != ia: out.append(pred[out[-1]])
    pts = np.c_[xs[out[::-1]], ys[out[::-1]]].astype(float)
    return ndi.uniform_filter1d(pts, 5, axis=0, mode="nearest")      # lissage de 5 px (épaisseur du trait)
fourche = tronc[-1]
# départ : on remonte le trait au-dessus du départ recalé tant qu'il reste visible (trous de 8 lignes au plus)
x, y = tronc[0]; y0_ = y; trou = 0; depart = (x, y)
while trou <= 6 and y > y0_ - 120:
    y -= 1; win = ratio[int(y), int(x) - 8:int(x) + 9]
    if win.min() <= 0.86: x = int(x) - 8 + int(np.argmin(win)); depart = (x, y); trou = 0
    else: trou += 1
print(f"départ du trait : ({depart[0]:.0f}, {depart[1]:.0f}) ; départ du SVG recalé : ({tronc[0][0]:.0f}, {tronc[0][1]:.0f})")
tronc = np.vstack([[depart], tronc])
T_ = chemin(couloir([tronc]), depart, fourche)
Q_ = chemin(couloir([queue]), fourche, queue[0])
V_ = chemin(couloir([verte], 10), fourche, verte[-1])
B_ = chemin(couloir([bleue], 8), bleue[0], bleue[-1])
# corrections par points de passage relevés à l'œil sur des agrandissements x 3 (précision ~2 px) :
# le haut du tronc (zigzags fins, loin du couloir recalé) et la fourche (où la fissure longe le bord de la gouttière)
HAUT = [(660, 160), (661, 193), (682, 210), (705, 224), (716, 232), (712, 245), (703, 253), (706, 268), (714, 282), (710, 295),
        (704, 305), (712, 320), (718, 330), (712, 343), (705, 355), (703, 370), (700, 385), (690, 405), (685, 420), (690, 445),
        (700, 460), (712, 490), (720, 515), (733, 523), (740, 538), (730, 550), (721, 556), (720, 575), (725, 600), (730, 615), (742, 626)]
FOURCHE = (835, 1560)
BRANCHE = [FOURCHE, (848, 1564), (862, 1569), (872, 1566), (882, 1561), (900, 1563), (920, 1562), (934, 1558)]
DEBUT_QUEUE = [FOURCHE, (836, 1595), (850, 1612), (862, 1630)]
def par_points(W_):
    W_ = np.array(W_, float); out = [W_[:1]]
    for a_, b_ in zip(W_[:-1], W_[1:]):
        m = couloir([np.vstack([a_, b_])], 6); seg = chemin(m, a_, b_); out.append(seg[1:])
    return np.vstack(out)
def coupe(A, p, apres=True):
    i = int(np.argmin(np.hypot(*(A - p).T))); return A[i:] if apres else A[:i + 1]
FIN_TRONC = [(793, 1517), (808, 1532), (823, 1547), FOURCHE]
T_ = np.vstack([par_points(HAUT), coupe(coupe(T_, HAUT[-1]), FIN_TRONC[0], apres=False)[1:-1], par_points(FIN_TRONC)])
Q_ = np.vstack([par_points(DEBUT_QUEUE), coupe(Q_, DEBUT_QUEUE[-1])[1:]])
V_ = par_points(BRANCHE)
res = dict(photo=PHOTO, recalage_svg=reg.tolist(), points_de_passage=dict(haut=HAUT, fin_tronc=FIN_TRONC, fourche=FOURCHE, branche=BRANCHE, debut_queue=DEBUT_QUEUE),
           tronc=T_.tolist(), queue=Q_.tolist(), verte=V_.tolist(), bleue=B_.tolist())
json.dump(res, open(OUT, "w"))
L = lambda A: np.hypot(*np.diff(A, axis=0).T).sum()
print(f"tronc {L(T_):.0f} px, queue {L(Q_):.0f}, branche {L(V_):.0f}, boucle {L(B_):.0f}")
# écart à l'ancien tracé recalé
from scipy.spatial import cKDTree
old = np.vstack([tronc, queue]); d, _ = cKDTree(old).query(np.vstack([T_, Q_]))
print(f"écart nouveau / ancien tracé recalé : médiane {np.median(d):.1f} px, 90e centile {np.percentile(d, 90):.1f} px, max {d.max():.1f} px")
fig, axs = plt.subplots(1, 2, figsize=(14, 14))
x0, x1, y0, y1 = 560, 1000, 120, 1900
for ax, trace in zip(axs, (False, True)):
    ax.imshow(rgb.astype(np.uint8)[y0:y1, x0:x1], extent=(x0, x1, y1, y0))
    if trace:
        for A, c in ((T_, "red"), (Q_, "red"), (V_, "lime"), (B_, "deepskyblue")): ax.plot(A[:, 0], A[:, 1], c=c, lw=0.9)
    ax.axis("off")
axs[0].set_title("photo"); axs[1].set_title("numérisation (chemin de coût minimal sur le trait)")
fig.tight_layout(); fig.savefig(CTRL, dpi=80); print("contrôle", CTRL)
