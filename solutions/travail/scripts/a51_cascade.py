"""A51 — zoom de la cascade de K4 (bras amont principal, ~240 m de la fourche) : plan et coupes autour de la cible souche.
Usage: python -I a51_cascade.py <work_dir> <img_dir>"""
import sys, json, math
import numpy as np
from scipy.spatial import cKDTree
from pyproj import Transformer
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
wd, img = sys.argv[1:3]
T = Transformer.from_crs("EPSG:4326", "EPSG:2154", always_xy=True); TW = Transformer.from_crs("EPSG:2154", "EPSG:4326", always_xy=True)
R = json.load(open(f"{wd}/stream.json"))
st = [s for s in R["bras"]["amont principal (vers K4)"]["ressauts"] if s["hauteur"] > 8][0]
tx, ty = st["x_haut"], st["y_haut"]; gx, gy = tx + 7.5, ty + 7.5
P = np.load(f"{wd}/pts_K7zone.npz"); ZX0, ZY0 = float(P["x0"]), float(P["y0"])
x = P["x"].astype(float) + ZX0; y = P["y"].astype(float) + ZY0; z = P["z"].astype(float); c = P["c"]; last = P["rn"] == P["nr"]
m = (np.abs(x - gx) < 16) & (np.abs(y - gy) < 16); x, y, z, c, last = x[m], y[m], z[m], c[m], last[m]
g = (c == 2) | (c == 9); tg = cKDTree(np.c_[x[g], y[g]])
# sol local = 10e percentile des points sol à <= 2,5 m (indépendant de l'interpolation du MNT)
loc = np.array([np.percentile(z[g][i], 10) if len(i) >= 3 else np.nan for i in tg.query_ball_point(np.c_[x, y], 2.5)])
h = z - loc
fig = plt.figure(figsize=(18, 13)); a1 = fig.add_subplot(2, 2, 1); a2 = fig.add_subplot(2, 2, 2); a3 = fig.add_subplot(2, 1, 2)
sel = ~g & last & (h < 4)
a1.scatter(x[g] - tx, y[g] - ty, s=5, c="0.6", label="sol")
sc = a1.scatter(x[sel] - tx, y[sel] - ty, s=12, c=h[sel], cmap="turbo", vmin=0, vmax=4)
a1.plot(0, 0, "s", ms=14, mfc="none", mec="red", mew=2); a1.annotate("haut de la cascade", (0, 0), xytext=(-60, -18), textcoords="offset points", color="red")
a1.plot(st["x_pied"] - tx, st["y_pied"] - ty, "s", ms=10, mfc="none", mec="orange", mew=2)
a1.plot(7.5, 7.5, "+", ms=18, c="k", mew=2); a1.add_patch(plt.Circle((7.5, 7.5), 3, fill=False, ls=":"))
a1.set_aspect("equal"); a1.set_xlim(-8, 22); a1.set_ylim(-8, 22); plt.colorbar(sc, ax=a1, label="hauteur sur le sol local (m)")
a1.set_xlabel("m vers l'est depuis le haut de la cascade"); a1.set_ylabel("m vers le nord"); a1.set_title(f"Cascade K4 ({st['haut_latlon'][0]}, {st['haut_latlon'][1]}) : derniers retours < 4 m\n+ = 10 pas N + 10 pas E (7,5 m / 7,5 m), cercle 3 m", fontsize=10)
for ax, axis, lab in [(a2, "x", "coupe N–S par la cible (bande ± 1 m en x)"), (a3, "y", "coupe O–E par la cible (bande ± 1 m en y)")]:
    if axis == "x": b = np.abs(x - gx) <= 1; u = y - ty
    else: b = np.abs(y - gy) <= 1; u = x - tx
    ax.scatter(u[b & g], z[b & g], s=10, c="0.3", label="sol")
    ax.scatter(u[b & ~g & last], z[b & ~g & last], s=10, c="tab:red", label="non-sol, dernier retour")
    ax.scatter(u[b & ~g & ~last], z[b & ~g & ~last], s=6, c="tab:green", alpha=0.5, label="non-sol, retour intermédiaire")
    ax.axvline(7.5, color="k", ls=":"); ax.set_title(lab, fontsize=10); ax.set_xlabel(("m vers le nord" if axis == "x" else "m vers l'est") + " depuis le haut de la cascade"); ax.set_ylabel("altitude (m)")
    zz = z[b]; ax.set_ylim(np.nanmin(zz) - 1, np.nanmin(zz) + 25); ax.set_xlim(-8, 22); ax.legend(fontsize=8); ax.set_aspect("equal")
fig.savefig(f"{img}/A51_cascade_K4_coupes.png", dpi=85, bbox_inches="tight")
# objets compacts dans le cercle de 3 m : composantes de derniers retours à 0,5–2,5 m du sol local
c3 = (np.hypot(x - gx, y - gy) <= 3.5) & ~g & last & (h >= 0.5) & (h <= 2.6)
print("derniers retours 0,5-2,6 m dans 3,5 m de la cible:", int(c3.sum()))
if c3.any():
    from scipy.sparse.csgraph import connected_components
    from scipy.sparse import coo_matrix
    pts = np.c_[x[c3], y[c3]]; pr = cKDTree(pts).query_pairs(0.6, output_type="ndarray")
    n = len(pts); A = coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(n, n)); k, lab = connected_components(A, directed=False)
    for j in range(k):
        q = lab == j
        if q.sum() < 3: continue
        px, py = pts[q, 0], pts[q, 1]; hh = h[c3][q]
        cx, cy = px.mean(), py.mean(); lo, la = TW.transform(cx, cy)
        col = (np.hypot(x - cx, y - cy) <= 0.75) & ~g & (h > hh.max() + 0.5) & (h <= hh.max() + 6)
        print(f"  comp {j}: n={q.sum()} dN={cy-ty:.1f} dE={cx-tx:.1f} h={hh.max():.2f} (med {np.median(hh):.2f}) larg={max(np.ptp(px), np.ptp(py)):.2f} col={int(col.sum())} -> {la:.5f}, {lo:.5f}")
