"""A51 — figures : carte ombrage + points autour de K7, profils de visibilité, zooms des ressauts.
Usage: python -I a51_fig.py <work_dir> <bdtopo_dir> <img_dir>"""
import sys, json, math
import numpy as np
from scipy import ndimage
from scipy.spatial import cKDTree
from shapely.geometry import shape
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

wd, bd, img = sys.argv[1:4]
G = np.load(f"{wd}/grids_filled.npz"); X0, Y0, RES = float(G["x0"]), float(G["y0"]), float(G["res"]); DTMb = G["dtm"].astype(float); DSMb = G["dsm"].astype(float)
V = json.load(open(f"{wd}/visi.json")); R = json.load(open(f"{wd}/stream.json")); GEO = json.load(open(f"{wd}/stream_geo.json"))
VS = np.load(f"{wd}/viewshed.npz")
K7 = V["K7"]["xy"]; FORK = V["FORK"]["xy"]; K4 = (938606.9, 6484349.6)
def hillshade(Z, res, az=315, alt=40):
    gy, gx = np.gradient(Z, res); slope = np.arctan(np.hypot(gx, gy)); aspect = np.arctan2(-gx, gy)
    a, hh = math.radians(az), math.radians(alt)
    return np.clip(np.sin(hh) * np.cos(slope) + np.cos(hh) * np.sin(slope) * np.cos(a - aspect), 0, 1)

# ------------------------------------------------ 1. carte
rad = 340
i0, i1 = int((K7[1] - rad - Y0) / RES), int((K7[1] + rad - Y0) / RES); j0, j1 = int((K7[0] - rad - X0) / RES), int((K7[0] + rad - X0) / RES)
Z = DTMb[i0:i1, j0:j1]; ext = [X0 + j0 * RES, X0 + j1 * RES, Y0 + i0 * RES, Y0 + i1 * RES]
fig, ax = plt.subplots(figsize=(15, 15))
ax.imshow(hillshade(Z, RES), cmap="gray", origin="lower", extent=ext, vmin=0, vmax=1)
cs = ax.contour(np.linspace(ext[0], ext[1], Z.shape[1]), np.linspace(ext[2], ext[3], Z.shape[0]), ndimage.zoom(Z, 1)[:, :], levels=np.arange(560, 900, 10), colors="sienna", linewidths=0.3, alpha=0.6)
ax.clabel(cs, levels=np.arange(600, 900, 50), fontsize=7, fmt="%d")
vext = VS["ext"]; M = VS["motte_10"]
ax.imshow(np.where(M > 0, 1.0, np.nan), cmap=ListedColormap(["#ff3fb4"]), alpha=0.35, origin="lower", extent=vext, interpolation="nearest")
for f in json.load(open(f"{bd}/troncon_de_route.json"))["features"]:
    g = shape(f["geometry"]); xs, ys = zip(*[cc[:2] for cc in g.coords]); ax.plot(xs, ys, color="white", lw=1.4, ls="--", alpha=0.9)
for f in json.load(open(f"{bd}/troncon_hydrographique.json"))["features"]:
    g = shape(f["geometry"]); xs, ys = zip(*[cc[:2] for cc in g.coords]); ax.plot(xs, ys, color="royalblue", lw=0.8, alpha=0.6)
for name, gg in GEO.items():
    th = np.array(gg["th"]); ax.plot(th[:, 2], th[:, 3], color="cyan", lw=1.6)
    sf = gg["sf"]; S = th[:, 0]
    for d in range(50, 351, 50):
        s_line = sf - d if name != "aval" else sf + d
        i = int(np.argmin(np.abs(S - s_line)))
        if 0 < i < len(S) - 1: ax.annotate(f"{d}", (th[i, 2], th[i, 3]), color="cyan", fontsize=8, xytext=(3, 3), textcoords="offset points")
lab_short = {"amont principal (vers K4)": "P", "amont sud": "S", "amont est": "E", "aval": "A"}
ARTEFACT = {"A44"}
seen = set(); nlab = 0
for name, b in R["bras"].items():
    for st in b["ressauts"]:
        key = (round(st["x_haut"]), round(st["y_haut"]))
        if key in seen: continue
        seen.add(key); nlab += 1
        sid = f"{lab_short[name]}{st['s_fourche']}"
        art = sid in ARTEFACT
        ax.plot(st["x_haut"], st["y_haut"], "s", ms=10 + min(st["hauteur"], 10), mfc="none", mec="0.6" if art else "yellow", mew=2.2)
        off = [(8, -4), (8, 8), (-38, 8), (-38, -12)][nlab % 4]
        ax.annotate(sid + (" (plate-forme)" if art else ""), (st["x_haut"], st["y_haut"]), color="0.75" if art else "yellow", fontsize=9, fontweight="bold", xytext=off, textcoords="offset points")
        if not art: ax.plot(st["x_haut"] + 7.5, st["y_haut"] + 7.5, "+", ms=9, c="lime", mew=1.5)
        for d in st["souches_haut"] + st["souches_pied"]:
            if d["verdict"].startswith("objet compact"):
                ax.plot(d["x"], d["y"], "^", ms=13, mfc="lime", mec="k")
    for bm in b["bosses"]:
        if bm["h"] >= 1.5: ax.plot(bm["x"], bm["y"], "o", ms=7, mfc="orange", mec="k")
ax.plot(*K7, "*", ms=24, c="white", mec="k"); ax.annotate("K7 (carrefour)", K7, fontsize=12, fontweight="bold", color="white", xytext=(-110, 10), textcoords="offset points")
ax.plot(*FORK, "D", ms=8, c="deepskyblue", mec="k"); ax.annotate("fourche", FORK, fontsize=10, color="deepskyblue", xytext=(8, -12), textcoords="offset points")
ax.plot(*K4, "*", ms=18, c="silver", mec="k"); ax.annotate("K4", K4, fontsize=11, color="black", xytext=(8, 6), textcoords="offset points")
# direction du rempart
dx, dy = V["RUE"]["xy"][0] - K7[0], V["RUE"]["xy"][1] - K7[1]; n = math.hypot(dx, dy)
ax.annotate("", xy=(K7[0] + dx / n * 300, K7[1] + dy / n * 300), xytext=(K7[0] + dx / n * 120, K7[1] + dy / n * 120), arrowprops=dict(arrowstyle="->", color="red", lw=2))
ax.annotate("vers la Rue du Rempart (1,85 km)", (K7[0] + dx / n * 210, K7[1] + dy / n * 210), color="red", fontsize=10, rotation=-40)
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
ax.legend(handles=[Line2D([], [], color="cyan", lw=2, label="thalweg LiDAR (graduations : m depuis la fourche)"), Line2D([], [], color="royalblue", label="ruisseaux BD TOPO"),
                   Line2D([], [], color="white", ls="--", label="chemins BD TOPO"), Line2D([], [], marker="s", ls="", mfc="none", mec="yellow", mew=2, ms=10, label="ressaut ≥ 2 m (haut ; taille ∝ hauteur) — P/S/E/A = bras, m depuis la fourche"),
                   Line2D([], [], marker="+", ls="", c="lime", ms=10, label="cible souche : 7,5 m N + 7,5 m E du haut du ressaut"),
                   Line2D([], [], marker="^", ls="", mfc="lime", mec="k", ms=11, label="objet compact 1–2 m (derniers retours)"),
                   Line2D([], [], marker="o", ls="", mfc="orange", mec="k", label="bloc classé sol (bosse ≥ 1,5 m du MNT)"),
                   Patch(color="#ff3fb4", alpha=0.35, label="sol visible depuis le sommet de la motte (+10 m), MNT nu")], loc="lower left", fontsize=9, framealpha=0.85)
ax.set_xlim(ext[0], ext[1]); ax.set_ylim(ext[2], ext[3]); ax.set_aspect("equal")
ax.set_title("A51 — K7 (45.41856 N, 6.04873 E) : ombrage du MNT LiDAR HD 50 cm (sol, classe 2), ruisseau de Rebouchet, ressauts et souches candidates", fontsize=11)
ax.ticklabel_format(useOffset=False, style="plain"); ax.set_xlabel("X Lambert 93 (m)"); ax.set_ylabel("Y Lambert 93 (m)")
fig.savefig(f"{img}/A51_K7_ombrage.png", dpi=90, bbox_inches="tight"); plt.close(fig)

gx_ = np.linspace(vext[0] + 1, vext[1] - 1, VS["motte_10"].shape[1]); gy_ = np.linspace(vext[2] + 1, vext[3] - 1, VS["motte_10"].shape[0]); GXv, GYv = np.meshgrid(gx_, gy_)
near = {}
for key in ["rue_2", "rue_10", "motte_2", "motte_10", "rue_10_mns", "motte_10_mns"]:
    Mv = VS[key]; vis = Mv > 0
    for pname, pp in [("K7", K7), ("fourche", FORK)]:
        d = np.hypot(GXv - pp[0], GYv - pp[1]); near[f"{key}_{pname}"] = round(float(d[vis].min()), 0) if vis.any() else None
    near[f"{key}_fraction"] = round(float(np.nanmean(np.where(np.isnan(Mv), np.nan, vis))), 3)
json.dump(near, open(f"{wd}/visible_proche.json", "w"), indent=1); print(near, file=sys.stderr)
# ------------------------------------------------ 2. profils de visibilité
def zat(Zg, px, py):
    return ndimage.map_coordinates(Zg, [(np.asarray(py) - Y0) / RES - 0.5, (np.asarray(px) - X0) / RES - 0.5], order=1, mode="nearest")
fig, axs = plt.subplots(2, 1, figsize=(15, 10))
for ax, (obs, lab_o) in zip(axs, [("RUE", "Rue du Rempart (45.42977, 6.03118)"), ("MOTTE", "sommet de la motte de la tour (%.5f, %.5f)" % tuple(V["MOTTE"]["latlon"]))]):
    xo, yo = V[obs]["xy"]; zo = V[obs]["z"]; xt, yt = K7; D = math.hypot(xt - xo, yt - yo); s = np.arange(0, D, 0.5)
    xs, ys = xo + (xt - xo) * s / D, yo + (yt - yo) * s / D
    c = s * s * 0.87 / (2 * 6371000)
    zt = zat(DTMb, xs, ys) - c; zs = zat(DSMb, xs, ys) - c
    ax.fill_between(s, zs, zt, color="forestgreen", alpha=0.35, label="sursol (MNS – MNT : arbres, bâti)")
    ax.plot(s, zt, color="saddlebrown", lw=1.2, label="sol LiDAR (MNT 50 cm), corrigé de la courbure (k = 0,13)")
    zK = V["K7"]["z"] - D * D * 0.87 / (2 * 6371000)
    for ho, col in [(2, "tab:blue"), (10, "tab:red")]:
        ax.plot([0, D], [zo + ho, zK], color=col, lw=1, ls="--", label=f"visée observateur +{ho} m → sol de K7")
        cas = [cc for cc in V["cas"] if cc["observateur"].startswith("Rue" if obs == "RUE" else "Sommet") and cc["h_obs"] == ho and cc["cible"] == "K7" and cc["h_cible"] == 0 and cc["surface"] == "MNT sol"][0]
        a = math.radians(cas["angle_obstacle"]); ax.plot([0, D], [zo + ho, zo + ho + math.tan(a) * D], color=col, lw=0.8, alpha=0.6)
        ax.annotate(f"+{ho} m : marge {cas['marge_deg']:+.2f}° (obstacle à {cas['obstacle_d']:.0f} m, {cas['obstacle_latlon'][0]}, {cas['obstacle_latlon'][1]} ; il faudrait K7 {cas['cible_a_relever_m']:.0f} m plus haut)",
                    (20, zo + 270 - 22 * ho / 2), color=col, fontsize=9)
    ax.plot(D, zK, "*", ms=14, c="gold", mec="k"); ax.annotate("K7", (D, zK), xytext=(-25, 10), textcoords="offset points")
    ax.set_title(f"Coupe {lab_o} → K7 ({D:.0f} m)", fontsize=11); ax.set_ylabel("altitude IGN69 (m)"); ax.legend(loc="lower right", fontsize=8); ax.set_xlim(0, D + 20)
axs[1].set_xlabel("distance depuis l'observateur (m)")
fig.savefig(f"{img}/A51_K7_visibilite.png", dpi=90, bbox_inches="tight"); plt.close(fig)

# ------------------------------------------------ 3. zooms des ressauts (plan + vue de côté)
P = np.load(f"{wd}/pts_K7zone.npz"); ZX0, ZY0 = float(P["x0"]), float(P["y0"])
x = P["x"].astype(float) + ZX0; y = P["y"].astype(float) + ZY0; z = P["z"].astype(float); c = P["c"]; rn, nr = P["rn"], P["nr"]
ground = (c == 2) | (c == 9); h = z - zat(DTMb, x, y)
k = 0; seen = set()
for name, b in R["bras"].items():
    th = np.array(GEO[name]["th"]); bed = np.array(GEO[name]["bed"]); S = th[:, 0]; tree_th = cKDTree(th[:, 2:4])
    for st in b["ressauts"]:
        key = (round(st["x_haut"]), round(st["y_haut"]))
        if key in seen: continue
        seen.add(key); k += 1
        cx_, cy_ = st["x_haut"], st["y_haut"]; Rz = 16
        m = (np.abs(x - cx_ - 4) < Rz) & (np.abs(y - cy_ - 4) < Rz)
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(18, 8))
        mm = m & (h < 4.5)
        a1.scatter(x[mm & ground], y[mm & ground], s=4, c="0.55")
        lr = mm & ~ground & (rn == nr)
        sc = a1.scatter(x[lr], y[lr], s=9, c=h[lr], cmap="turbo", vmin=0, vmax=4)
        a1.plot(th[:, 2], th[:, 3], color="deepskyblue", lw=1.5)
        a1.plot(cx_, cy_, "s", ms=13, mfc="none", mec="red", mew=2); a1.plot(st["x_pied"], st["y_pied"], "s", ms=9, mfc="none", mec="orange", mew=2)
        a1.plot(cx_ + 7.5, cy_ + 7.5, "+", ms=16, c="k", mew=2); a1.add_patch(plt.Circle((cx_ + 7.5, cy_ + 7.5), 3.0, fill=False, ls=":", color="k"))
        for d in st["souches_haut"] + st["souches_pied"]:
            if d["n_last"] >= 4: a1.annotate(f"{d['verdict'][:22]}\nh {d['h']} l {max(d['lx'], d['ly'])} n {d['n_last']}", (d["x"], d["y"]), fontsize=8, color="darkgreen")
        a1.set_xlim(cx_ + 4 - Rz, cx_ + 4 + Rz); a1.set_ylim(cy_ + 4 - Rz, cy_ + 4 + Rz); a1.set_aspect("equal"); plt.colorbar(sc, ax=a1, label="hauteur sur le MNT (m)")
        a1.set_title(f"{name} {st['s_fourche']:+d} m — ressaut {st['hauteur']} m ({st['haut_latlon'][0]}, {st['haut_latlon'][1]})\ngris = sol ; couleur = derniers retours non-sol < 4,5 m ; carré rouge = haut, orange = pied ; + = 7,5 N / 7,5 E (cercle 3 m)", fontsize=9)
        ist = int(tree_th.query([cx_, cy_])[1])
        m2 = (np.abs(x - cx_) < 20) & (np.abs(y - cy_) < 20)
        dd, ii = tree_th.query(np.c_[x[m2], y[m2]]); sa = S[ii] - S[ist]
        keep = (np.abs(sa) <= 15) & (dd <= 3) & (h[m2] < 6)
        gg = ground[m2][keep]
        a2.scatter(sa[keep][gg], z[m2][keep][gg], s=8, c="0.35", label="sol (classe 2)")
        a2.scatter(sa[keep][~gg], z[m2][keep][~gg], s=6, c="tab:green", alpha=0.5, label="non-sol < 6 m")
        w_ = np.abs(S - S[ist]) <= 15; a2.plot(S[w_] - S[ist], bed[w_], color="deepskyblue", lw=2, label="profil du lit (10e pct.)")
        a2.axvline(0, color="red", alpha=0.5); a2.set_aspect("equal"); a2.legend(fontsize=8)
        a2.set_xlabel("abscisse le long de la ligne guide (m, aval → droite)"); a2.set_ylabel("altitude (m)"); a2.set_title("vue de côté : points à ≤ 3 m du thalweg", fontsize=9)
        tag = {"amont principal (vers K4)": "P", "amont sud": "S", "amont est": "E", "aval": "A"}[name]
        fig.savefig(f"{img}/zoom_{tag}{st['s_fourche']}.png", dpi=80, bbox_inches="tight"); plt.close(fig)
print("zooms", k, file=sys.stderr)
