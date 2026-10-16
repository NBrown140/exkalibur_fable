"""Analyse v4 : MNT 25 cm masqué à la bande, thalweg, profil du lit à partir des points sol,
marches du lit, objets solides (roche / souche) avec critères de forme. Usage: python -I analyse4.py <out_dir> <img_dir>"""
import sys, json, math
import numpy as np
from scipy import ndimage
from scipy.spatial import cKDTree
from pyproj import Transformer
from shapely.geometry import LineString, Point
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

out_dir, img_dir = sys.argv[1], sys.argv[2]
RES = 0.25; BUF = 40.0
TW = Transformer.from_crs("EPSG:2154", "EPSG:4326", always_xy=True)
meta = json.load(open(f"{out_dir}/ravins.json"))
def wgs(x, y):
    lo, la = TW.transform(x, y); return [round(la, 5), round(lo, 5)]
def hillshade(Z, res, az=315, alt=45):
    gy, gx = np.gradient(Z, res); slope = np.arctan(np.hypot(gx, gy)); aspect = np.arctan2(-gx, gy)
    a, h = math.radians(az), math.radians(alt)
    return np.clip(np.sin(h) * np.cos(slope) + np.cos(h) * np.sin(slope) * np.cos(a - aspect), 0, 1)
def line_normal(line, s):
    p = line.interpolate(s); q = line.interpolate(min(line.length, s + 1)); tx, ty = q.x - p.x, q.y - p.y; nn = math.hypot(tx, ty) or 1
    return p, -ty / nn, tx / nn
CLS = {1: "non classé", 3: "vég. basse", 4: "vég. moyenne", 5: "vég. haute", 2: "sol", 6: "bâti", 64: "sursol pérenne"}

report = {}
for name, M in meta.items():
    P = np.load(f"{out_dir}/pts_{name}.npz")
    x, y, z, c, rn, nr, it = (P[k] for k in ["x", "y", "z", "c", "rn", "nr", "i"])
    line = LineString(M["line"]); s_j = M["s_junction"]
    G = np.load(f"{out_dir}/grid_{name}.npz"); DTM0, dens, x0, y0 = G["DTM"], G["dens"], float(G["x0"]), float(G["y0"])
    Hh, W = DTM0.shape; ix = ((x - x0) / RES).astype(int); iy = ((y - y0) / RES).astype(int)
    gy, gx = np.mgrid[0:Hh, 0:W]; cx = x0 + (gx + 0.5) * RES; cy = y0 + (gy + 0.5) * RES
    ground = c == 2
    lm = np.zeros((Hh, W), bool)
    for s in np.arange(0, line.length, 0.2):
        p = line.interpolate(s); jx, jy = int((p.x - x0) / RES), int((p.y - y0) / RES)
        if 0 <= jx < W and 0 <= jy < Hh: lm[jy, jx] = True
    band = ndimage.distance_transform_edt(~lm) * RES <= BUF - 1
    DTM = np.where(band, DTM0, np.nan)
    DTMs = ndimage.uniform_filter(np.nan_to_num(DTM0), size=int(5 / RES)); resid = DTM - DTMs
    # --- thalweg : chemin de coût minimal sur les sections perpendiculaires (±22 m), déplacement latéral ≤ 1,5 m par mètre
    S = np.arange(0, line.length, 1.0); offs = np.arange(-22, 22.01, RES); nO = len(offs)
    Zc = np.full((len(S), nO), np.inf); PX = np.zeros((len(S), nO)); PY = np.zeros((len(S), nO))
    for i, s in enumerate(S):
        p, nx, ny = line_normal(line, s); px, py = p.x + nx * offs, p.y + ny * offs; PX[i], PY[i] = px, py
        jx = ((px - x0) / RES).astype(int); jy = ((py - y0) / RES).astype(int); ok = (jx >= 0) & (jx < W) & (jy >= 0) & (jy < Hh)
        Zc[i, ok] = np.nan_to_num(DTM[jy[ok], jx[ok]], nan=np.inf)
    # coût relatif : altitude moins le minimum de la section (on suit le creux, pas la pente générale)
    rel = Zc - np.min(np.where(np.isfinite(Zc), Zc, np.inf), axis=1, keepdims=True)
    K = 6; LAM = 0.15  # 6 cellules = 1,5 m ; pénalité 0,15 m par mètre de déplacement latéral
    C = rel.copy(); back = np.zeros((len(S), nO), int)
    for i in range(1, len(S)):
        best = np.full(nO, np.inf); arg = np.zeros(nO, int)
        for d in range(-K, K + 1):
            sh = np.roll(C[i - 1], d) + LAM * abs(d) * RES
            if d > 0: sh[:d] = np.inf
            elif d < 0: sh[d:] = np.inf
            m = sh < best; best[m] = sh[m]; arg[m] = (np.arange(nO) - d)[m]
        C[i] = rel[i] + best; back[i] = arg
    j = int(np.argmin(C[-1])); path = np.zeros(len(S), int)
    for i in range(len(S) - 1, -1, -1):
        path[i] = j; j = back[i, j]
    th = np.zeros((len(S), 5))
    for i in range(len(S)):
        th[i] = (S[i], offs[path[i]], PX[i, path[i]], PY[i, path[i]], Zc[i, path[i]])
    lat_jump = np.abs(np.gradient(th[:, 1]))  # déplacement latéral par station (m)
    thal = LineString(th[:, 2:4]); tree_th = cKDTree(th[:, 2:4])
    def station(px, py):  # index de station (abscisse S) du point le plus proche du thalweg
        d, i = tree_th.query(np.c_[np.atleast_1d(px), np.atleast_1d(py)])
        return (int(i[0]), float(d[0])) if np.ndim(px) == 0 else (i, d)
    tmask = np.zeros((Hh, W), bool); jx = ((th[:, 2] - x0) / RES).astype(int).clip(0, W - 1); jy = ((th[:, 3] - y0) / RES).astype(int).clip(0, Hh - 1); tmask[jy, jx] = True
    dist_th = ndimage.distance_transform_edt(~tmask) * RES
    dens_loc = ndimage.uniform_filter(dens, size=int(10 / RES)) / (RES * RES)
    # --- profil du lit à partir des points sol : 10e percentile des points sol à ≤ 1,5 m de chaque station
    gi = np.where(ground)[0]; tree_g = cKDTree(np.c_[x[gi], y[gi]])
    bed = np.full(len(S), np.nan); nbed = np.zeros(len(S), int)
    for i in range(len(S)):
        idx = tree_g.query_ball_point(th[i, 2:4], 1.5)
        if len(idx) >= 2: bed[i] = np.percentile(z[gi[idx]], 10); nbed[i] = len(idx)
    ok = np.isfinite(bed); bedi = np.interp(S, S[ok], bed[ok])
    slope30 = ndimage.median_filter(-np.gradient(bedi), size=31)  # pente médiane locale (m/m, positive vers l'aval)
    # marche : chute sur 3 m (z[i-1]-z[i+2]) moins la chute attendue (3 × pente médiane) ≥ 0,8 m, appuyée par des points sol de part et d'autre
    excess = np.full(len(S), np.nan)
    for i in range(2, len(S) - 3):
        excess[i] = (bedi[i - 1] - bedi[i + 2]) - 3 * slope30[i]
    steps = []
    for i in range(3, len(S) - 4):
        if excess[i] >= 0.8 and excess[i] == np.nanmax(excess[i - 3:i + 4]) and nbed[i - 2:i].sum() >= 2 and nbed[i + 2:i + 4].sum() >= 2:
            steps.append(dict(s=int(round(S[i] - s_j)), i=i, chute3m=round(float(bedi[i - 1] - bedi[i + 2]), 2), exces=round(float(excess[i]), 2), pente_loc=round(float(slope30[i] * 100)),
                              z=round(float(bedi[i]), 1), latlon=wgs(th[i, 2], th[i, 3]), x=float(th[i, 2]), y=float(th[i, 3]), n_sol=int(nbed[i - 2:i + 4].sum()),
                              n_sol_amont=int(nbed[i - 2:i].sum()), n_sol_aval=int(nbed[i + 2:i + 4].sum()), deplacement_lateral=round(float(np.abs(th[i + 2, 1] - th[i - 1, 1])), 1)))
    steps.sort(key=lambda s: -s["exces"])
    # --- objets bas (0,3–3,5 m au-dessus du MNT lissé), hors sol / bâti / virtuels
    zg = DTMs[iy, ix]; h = z - zg
    low = (~ground) & (h >= 0.3) & (h <= 3.5) & (c != 6) & (c != 66) & (c != 64)
    allpt = (~ground) & (h >= 0.3) & (h <= 12) & (c != 6) & (c != 66)
    Hmax = np.zeros((Hh, W)); np.maximum.at(Hmax, (iy[low], ix[low]), h[low])
    Hmin = np.full((Hh, W), np.inf); np.minimum.at(Hmin, (iy[low], ix[low]), h[low])
    cnt = np.zeros((Hh, W)); np.add.at(cnt, (iy[low], ix[low]), 1)
    mask = ndimage.binary_closing(Hmax >= 0.4, iterations=1) & band
    lab, nlab = ndimage.label(mask, structure=np.ones((3, 3))); sl = ndimage.find_objects(lab)
    last = rn == nr; lab_pt = np.where(allpt, lab[iy, ix], 0)
    order = np.argsort(lab_pt, kind="stable"); lab_sorted = lab_pt[order]; starts = np.searchsorted(lab_sorted, np.arange(nlab + 2))
    objs = []
    for k in range(1, nlab + 1):
        s_ = sl[k - 1]; sub = lab[s_] == k; n = int(sub.sum())
        if n < 4: continue
        ys, xs = np.where(sub); wid = max(np.ptp(xs), np.ptp(ys)) * RES + RES; wmin = min(np.ptp(xs), np.ptp(ys)) * RES + RES
        if wid > 6: continue
        pall = order[starts[k]:starts[k + 1]]; pidx = pall[low[pall]]; npts = len(pidx)
        if npts < 3: continue
        hm = float(h[pidx].max())
        cap = float(np.mean(h[pidx] >= hm - 0.7))                       # fraction des points dans les 70 cm du sommet (calotte)
        fl = float(last[pidx].mean())                                   # fraction de derniers retours
        topa = Hmax[iy[pall], ix[pall]]; above = int(np.sum((h[pall] > topa + 0.5) & (h[pall] <= topa + 3.5))) / npts
        vs = Hmax[s_][sub] - Hmin[s_][sub]; multi = cnt[s_][sub] >= 2; vspread = float(vs[multi].mean()) if multi.any() else 0.0
        ng = float(dens[s_][sub].sum()); exp_g = float(dens_loc[s_][sub].mean() * n * RES * RES)
        cxm, cym = x0 + (xs.mean() + s_[1].start + 0.5) * RES, y0 + (ys.mean() + s_[0].start + 0.5) * RES
        dth = float(dist_th[s_][sub].min()); fcls = {int(a): int(b) for a, b in zip(*np.unique(c[pidx], return_counts=True))}
        ist, _ = station(cxm, cym)
        objs.append(dict(id=k, x=cxm, y=cym, h=round(hm, 2), w=round(wid, 2), wmin=round(wmin, 2), npts=npts, last=round(fl, 2), cap=round(cap, 2), above=round(above, 2), vspread=round(vspread, 2),
                         ground_in=int(ng), ground_exp=round(exp_g, 1), cls=fcls, d_thalweg=round(dth, 1), s=int(round(S[int(ist)] - s_j)), ist=int(ist),
                         inten=int(it[pidx].mean()), z=round(float(DTM0[int((cym - y0) / RES), int((cxm - x0) / RES)]), 1)))
    def solid(o):
        gr = o["ground_in"] / max(o["ground_exp"], 1.0)
        return o["last"] >= 0.8 and o["cap"] >= 0.6 and o["vspread"] <= 0.7 and o["above"] <= 0.35 and (gr <= 0.4 or o["ground_exp"] < 2)
    for o in objs: o["solid"] = solid(o)
    # bosses du MNT sol (roche classée sol)
    bm = np.nan_to_num(resid) >= 0.7; labb, nb = ndimage.label(bm, structure=np.ones((3, 3))); slb = ndimage.find_objects(labb); bumps = []
    for k in range(1, nb + 1):
        s_ = slb[k - 1]; sub = labb[s_] == k; ys, xs = np.where(sub); wid = max(np.ptp(xs), np.ptp(ys)) * RES + RES
        if sub.sum() < 3 or wid > 5 or dens[s_][sub].sum() < 3: continue
        cxm, cym = x0 + (xs.mean() + s_[1].start + 0.5) * RES, y0 + (ys.mean() + s_[0].start + 0.5) * RES; ist, _ = station(cxm, cym)
        bumps.append(dict(id=-k, x=cxm, y=cym, h=round(float(resid[s_][sub].max()), 2), w=round(wid, 2), d_thalweg=round(float(dist_th[s_][sub].min()), 1), above=0.0, cap=1.0, vspread=0.0,
                          s=int(round(S[int(ist)] - s_j)), ist=int(ist), npts=int(dens[s_][sub].sum()), last=1.0, ground_in=int(dens[s_][sub].sum()), ground_exp=0, cls={2: int(dens[s_][sub].sum())}, solid=True,
                          z=round(float(DTM0[int((cym - y0) / RES), int((cxm - x0) / RES)]), 1), inten=None, wmin=None))
    rocks = [dict(o, type="objet") for o in objs if o["solid"] and o["npts"] >= 8 and 0.8 <= o["h"] <= 3.3 and 0.75 <= o["w"] <= 4 and o["d_thalweg"] <= 3]
    weak = [dict(o, type="objet (indice faible)") for o in objs if o["solid"] and 3 <= o["npts"] < 8 and 0.8 <= o["h"] <= 3.3 and 0.75 <= o["w"] <= 4 and o["d_thalweg"] <= 3]
    rocks += [dict(b, type="bosse MNT") for b in bumps if b["d_thalweg"] <= 3 and b["h"] >= 0.8]
    def enrich(r):
        p, nx, ny = line_normal(thal, thal.project(Point(r["x"], r["y"])))
        sel = (lab == r["id"]) if r["id"] > 0 else (labb == -r["id"])
        offs_ = (cx[sel] - p.x) * nx + (cy[sel] - p.y) * ny
        r["perp"] = [round(float(offs_.min()), 1), round(float(offs_.max()), 1)]; r["barre"] = bool(offs_.min() <= -0.5 and offs_.max() >= 0.5)
        r["latlon"] = wgs(r["x"], r["y"]); r["souche"] = []
        for dn, de, tol, lab_ in [(7.5, 7.5, 3.5, "0,75"), (14.8, 14.8, 4.5, "1,48")]:
            for o in objs:
                if o["solid"] and 0.3 <= o["h"] <= 1.6 and 0.5 <= o["w"] <= 3 and math.hypot(o["x"] - (r["x"] + de), o["y"] - (r["y"] + dn)) <= tol:
                    r["souche"].append(dict(pas=lab_, h=o["h"], w=o["w"], last=o["last"], npts=o["npts"], dN=round(o["y"] - r["y"], 1), dE=round(o["x"] - r["x"], 1), latlon=wgs(o["x"], o["y"])))
        r["coffre"] = wgs(r["x"] + 12.9, r["y"] + 10.2); r["coffre_148"] = wgs(r["x"] + 25.4, r["y"] + 20.1)
        # marche du lit à ≤ 6 m ?
        r["marche"] = [dict(s=st["s"], exces=st["exces"]) for st in steps if abs(st["i"] - r["ist"]) <= 6]
        r["score"] = round(min(r["h"], 2.5) + (1.0 if r["barre"] else 0) + 0.5 * min(len(r["souche"]), 2) + (0.5 if r["type"] == "objet" else 0) + (1.0 if r["marche"] else 0), 2)
    for r in rocks + weak: enrich(r)
    rocks.sort(key=lambda r: -r["score"]); weak.sort(key=lambda r: -r["score"])
    for st in steps:  # souche près d'une marche (la roche = la marche elle-même)
        st["souche"] = []
        for dn, de, tol, lab_ in [(7.5, 7.5, 3.5, "0,75"), (14.8, 14.8, 4.5, "1,48")]:
            for o in objs:
                if o["solid"] and 0.3 <= o["h"] <= 1.6 and 0.5 <= o["w"] <= 3 and math.hypot(o["x"] - (st["x"] + de), o["y"] - (st["y"] + dn)) <= tol:
                    st["souche"].append(dict(pas=lab_, h=o["h"], w=o["w"], npts=o["npts"], dN=round(o["y"] - st["y"], 1), dE=round(o["x"] - st["x"], 1), latlon=wgs(o["x"], o["y"])))
        st["coffre"] = wgs(st["x"] + 12.9, st["y"] + 10.2); st["coffre_148"] = wgs(st["x"] + 25.4, st["y"] + 20.1)
    report[name] = dict(n_pts=int(len(x)), n_ground=int(ground.sum()), area_m2=int(band.sum() * RES * RES), length=round(float(line.length)), s_junction=round(float(s_j)),
                        bed_cover=round(float(ok.mean()), 2), rocks=rocks, weak=weak, steps=steps, n_objs=len(objs), n_solid=int(sum(o["solid"] for o in objs)),
                        solid_near=[o for o in objs if o["solid"] and o["d_thalweg"] <= 8], bumps=bumps,
                        solid_all=[dict(x=o["x"], y=o["y"], h=o["h"], w=o["w"], npts=o["npts"], last=o["last"], cls=o["cls"], d_thalweg=o["d_thalweg"], s=o["s"]) for o in objs if o["solid"]],
                        thalweg=[(int(round(S[i] - s_j)), *wgs(th[i, 2], th[i, 3]), round(float(bedi[i]), 1)) for i in range(0, len(S), 10)])
    np.savez_compressed(f"{out_dir}/grid4_{name}.npz", DTM=DTM, Hmax=Hmax, x0=x0, y0=y0, th=th, bed=bedi, S=S)
    # ---------- images
    HS = np.where(band, hillshade(np.nan_to_num(DTM0), RES), np.nan); ext = [x0, x0 + W * RES, y0, y0 + Hh * RES]
    fig, ax = plt.subplots(figsize=(16, 16 * Hh / W if W > Hh else 16))
    ax.imshow(HS, cmap="gray", origin="lower", extent=ext, vmin=0, vmax=1)
    ax.plot(th[:, 2], th[:, 3], color="deepskyblue", lw=1.2, label="thalweg LiDAR")
    for i in range(0, len(S), 50): ax.annotate(f"{S[i]-s_j:+.0f}", (th[i, 2], th[i, 3]), color="deepskyblue", fontsize=7)
    jx_, jy_ = M["junction"]; ax.plot(jx_, jy_, "w*", ms=18, mec="k", label=f"carrefour {name}")
    so = [o for o in objs if o["solid"] and o["d_thalweg"] <= 8]
    ax.scatter([o["x"] for o in so], [o["y"] for o in so], s=12, c="orange", label="objet solide ≤ 8 m du thalweg")
    for j, st in enumerate(steps[:10]):
        ax.plot(st["x"], st["y"], "s", ms=9, mfc="none", mec="yellow", mew=2); ax.annotate(f"M{j+1} s={st['s']:+d} ({st['exces']} m)", (st["x"], st["y"]), color="yellow", fontsize=8, xytext=(4, -10), textcoords="offset points")
    ax.plot([], [], "s", mfc="none", mec="yellow", label="marche du lit ≥ 0,8 m (10 plus fortes)")
    for j, r in enumerate(rocks[:10]):
        ax.plot(r["x"], r["y"], "o", ms=12, mfc="none", mec="red", mew=2); ax.annotate(f"R{j+1} s={r['s']:+d} h={r['h']}", (r["x"], r["y"]), color="red", fontsize=9, xytext=(5, 5), textcoords="offset points")
    ax.plot([], [], "o", mfc="none", mec="red", label="objet candidat roche (10 meilleurs)")
    ax.set_title(f"{name} — ombrage du MNT sol 25 cm (LiDAR HD classe 2) ; abscisses le long du thalweg depuis le carrefour (aval > 0)")
    ax.legend(loc="upper left"); ax.set_aspect("equal"); ax.set_xlabel("X Lambert 93 (m)"); ax.set_ylabel("Y Lambert 93 (m)")
    fig.savefig(f"{img_dir}/lidar_{name}_ombrage.png", dpi=100, bbox_inches="tight"); plt.close(fig)
    fig, ax = plt.subplots(2, 1, figsize=(14, 7), sharex=True)
    ax[0].plot(S - s_j, bedi, lw=1, label="lit (10e pct. des points sol à ≤ 1,5 m du thalweg)"); ax[0].set_ylabel("altitude (m)"); ax[0].axvline(0, color="k", ls="--", label="carrefour")
    for j, st in enumerate(steps[:10]): ax[0].axvline(st["s"], color="gold", alpha=0.8); ax[0].annotate(f"M{j+1}", (st["s"], bedi[st["i"]]), fontsize=8, color="darkgoldenrod")
    for j, r in enumerate(rocks[:10]): ax[0].axvline(r["s"], color="red", alpha=0.4); ax[0].annotate(f"R{j+1}", (r["s"], bedi[r["ist"]] + 3), fontsize=8, color="red")
    ax[0].plot([], [], color="gold", label="marche du lit"); ax[0].plot([], [], color="red", alpha=0.4, label="objet candidat roche"); ax[0].legend(fontsize=8)
    ax[1].plot(S - s_j, excess, lw=1); ax[1].set_ylabel("chute sur 3 m en excès\nsur la pente locale (m)"); ax[1].axhline(0.8, color="orange", ls=":")
    ax[1].set_xlabel("abscisse le long du thalweg depuis le carrefour (m, aval > 0)"); ax[0].set_title(f"{name} — profil en long du lit (LiDAR HD, points sol)")
    fig.savefig(f"{img_dir}/lidar_{name}_profil.png", dpi=110, bbox_inches="tight"); plt.close(fig)
    # zooms : objets (R) et marches (M)
    def zoom(r, tag, title):
        R = 18; m = (np.abs(x - r["x"]) < R) & (np.abs(y - r["y"]) < R) & (h < 4.5)
        fig, (ax, ax2) = plt.subplots(1, 2, figsize=(17, 8))
        ax.scatter(x[m & ground], y[m & ground], s=3, c="0.6")
        sc = ax.scatter(x[m & ~ground], y[m & ~ground], s=6, c=h[m & ~ground], cmap="turbo", vmin=0, vmax=4)
        ax.plot(th[:, 2], th[:, 3], color="deepskyblue", lw=1.5); ax.plot(r["x"], r["y"], "o", ms=14, mfc="none", mec="red", mew=2)
        for dn, de, lab_ in [(7.5, 7.5, "souche (0,75)"), (14.8, 14.8, "souche (1,48)")]: ax.plot(r["x"] + de, r["y"] + dn, "^", ms=10, mfc="none", mec="k"); ax.annotate(lab_, (r["x"] + de, r["y"] + dn), fontsize=8)
        for dn, de, lab_ in [(10.2, 12.9, "coffre (0,75)"), (20.1, 25.4, "coffre (1,48)")]: ax.plot(r["x"] + de, r["y"] + dn, "X", ms=12, c="magenta"); ax.annotate(lab_, (r["x"] + de, r["y"] + dn), fontsize=8, color="magenta")
        ax.set_xlim(r["x"] - R, r["x"] + R); ax.set_ylim(r["y"] - R, r["y"] + R); ax.set_aspect("equal"); plt.colorbar(sc, ax=ax, label="hauteur sur le MNT lissé (m)")
        ax.set_title(title + "\ngris = points sol ; couleur = points non-sol < 4,5 m ; bleu = thalweg", fontsize=10)
        mm = (np.abs(x - r["x"]) < 14) & (np.abs(y - r["y"]) < 14); ist_all, dd = station(x[mm], y[mm]); sa = S[ist_all] - S[r["ist"]]
        keep = (np.abs(sa) <= 8) & (dd <= 4) & (z[mm] <= bedi[r["ist"]] + 8)
        g2 = ground[mm][keep]; ax2.scatter(sa[keep][g2], z[mm][keep][g2], s=8, c="0.4", label="sol (classe 2)")
        cc = c[mm][keep][~g2]; cols = {1: "tab:blue", 3: "tab:red", 4: "tab:purple", 5: "tab:brown", 6: "k", 64: "tab:green"}
        for cl in np.unique(cc): ax2.scatter(sa[keep][~g2][cc == cl], z[mm][keep][~g2][cc == cl], s=8, c=cols.get(int(cl), "k"), label=f"{cl} = {CLS.get(int(cl), cl)}")
        w_ = (np.abs(S - S[r["ist"]]) <= 8); ax2.plot(S[w_] - S[r["ist"]], bedi[w_], color="deepskyblue", lw=2, label="profil du lit")
        ax2.axvline(0, color="red", alpha=0.5); ax2.set_xlabel("abscisse le long du thalweg (m, aval → droite)"); ax2.set_ylabel("altitude (m)"); ax2.legend(fontsize=8)
        ax2.set_title("vue de côté : points à ≤ 4 m du thalweg", fontsize=10); ax2.set_aspect("equal")
        fig.savefig(f"{img_dir}/lidar_{name}_{tag}.png", dpi=100, bbox_inches="tight"); plt.close(fig)
    for j, r in enumerate(rocks[:4]): zoom(r, f"R{j+1}", f"{name} objet R{j+1} : s={r['s']:+d} m, h={r['h']} m, l={r['w']} m, {r['npts']} pts, {r['latlon']}")
    for j, st in enumerate(steps[:8]): zoom(dict(st, ist=st["i"]), f"M{j+1}", f"{name} marche M{j+1} : s={st['s']:+d} m, chute {st['chute3m']} m sur 3 m (excès {st['exces']} m), {st['latlon']}")
    print(name, "objets", len(objs), "solides", report[name]["n_solid"], "roches", len(rocks), "faibles", len(weak), "bosses", len(bumps), "marches", len(steps), "couv. lit", report[name]["bed_cover"], file=sys.stderr)
json.dump(report, open(f"{out_dir}/report4.json", "w"), indent=1, ensure_ascii=False)
