"""A51 — ruisseau de Rebouchet autour de K7 : thalweg LiDAR sur chaque bras (aval, amont principal vers K4, amont sud,
amont est), profil du lit (points sol), ressauts >= 2 m, bosses du MNT (blocs classés sol), objets bas en derniers
retours et recherche de la souche à 7,5 m N / 7,5 m E de chaque roche.
Usage: python -I a51_stream.py <work_dir> <bdtopo_dir>"""
import sys, json, math
import numpy as np
from scipy import ndimage
from scipy.spatial import cKDTree
from pyproj import Transformer
from shapely.geometry import shape, LineString, Point
from shapely.ops import linemerge, substring

wd, bd = sys.argv[1], sys.argv[2]
TW = Transformer.from_crs("EPSG:2154", "EPSG:4326", always_xy=True)
def wgs(x, y):
    lo, la = TW.transform(x, y); return [round(la, 5), round(lo, 5)]

# ---------------- données
P = np.load(f"{wd}/pts_K7zone.npz"); ZX0, ZY0 = float(P["x0"]), float(P["y0"])
x = P["x"].astype(np.float64) + ZX0; y = P["y"].astype(np.float64) + ZY0; z = P["z"].astype(np.float64)
c, rn, nr = P["c"], P["rn"], P["nr"]
G = np.load(f"{wd}/grids_filled.npz"); X0, Y0, RES = float(G["x0"]), float(G["y0"]), float(G["res"])
i0, i1 = int((ZY0 - Y0) / RES), int((ZY0 + 800 - Y0) / RES); j0, j1 = int((ZX0 - X0) / RES), int((ZX0 + 800 - X0) / RES)
DTM = G["dtm"][i0:i1, j0:j1].astype(np.float64); GC = G["gcov"][i0:i1, j0:j1]; DSM = G["dsm"][i0:i1, j0:j1].astype(np.float64)
Hh, W = DTM.shape
def zat(Z, px, py):
    px, py = np.atleast_1d(np.asarray(px, float)), np.atleast_1d(np.asarray(py, float))
    return ndimage.map_coordinates(Z, [(py - ZY0) / RES - 0.5, (px - ZX0) / RES - 0.5], order=1, mode="nearest")
ground = (c == 2) | (c == 9)
h = z - zat(DTM, x, y)
last = rn == nr
print("points zone", len(x), "sol", int(ground.sum()), file=sys.stderr)

K7 = (938384.0, 6484506.5); FORK = (938404.5, 6484473.2)
H_ = {f["properties"]["cleabs"][-8:]: LineString([cc[:2] for cc in shape(f["geometry"]).coords]) for f in json.load(open(f"{bd}/troncon_hydrographique.json"))["features"]}
def rev(l): return LineString(list(l.coords)[::-1])
def chain(*ls): return linemerge(list(ls)) if len(ls) > 1 else ls[0]
# chaque bras est orienté vers l'AVAL ; s_fork = abscisse de la fourche sur la ligne
amK4 = chain(H_["07482228"], H_["07482222"]); amS = chain(H_["07482220"], H_["07482223"], H_["07482222"]); amE = H_["07482225"]; av = H_["07482217"]
def window_up(line, up, extra=25.0):
    """portion qui finit `extra` m après la fourche (vers l'aval) et commence `up` m en amont"""
    L = line.length
    full = linemerge([line, substring(av, 0, extra)])
    if full.geom_type != "LineString": full = LineString(list(line.coords) + list(substring(av, 0, extra).coords)[1:])
    sf = L; return substring(full, max(0, sf - up), sf + extra), min(up, sf)
arms = {}
for name, line in [("amont principal (vers K4)", amK4), ("amont sud", amS), ("amont est", amE)]:
    l, sf = window_up(line, 330.0); arms[name] = (l, sf)
arms["aval"] = (LineString(list(substring(amK4, amK4.length - 25, amK4.length).coords) + list(substring(av, 0, 300).coords)[1:]), 25.0)

# ---------------- outils
def line_normal(line, s):
    p = line.interpolate(s); q = line.interpolate(min(line.length, s + 1)); r_ = line.interpolate(max(0, s - 1))
    tx, ty = q.x - r_.x, q.y - r_.y; nn = math.hypot(tx, ty) or 1
    return p, -ty / nn, tx / nn
def thalweg(line):
    S = np.arange(0, line.length, 1.0); offs = np.arange(-22, 22.01, RES); nO = len(offs)
    Zc = np.full((len(S), nO), np.inf); PX = np.zeros((len(S), nO)); PY = np.zeros((len(S), nO))
    for i, s in enumerate(S):
        p, nx, ny = line_normal(line, s); px, py = p.x + nx * offs, p.y + ny * offs; PX[i], PY[i] = px, py
        Zc[i] = zat(DTM, px, py)
    rel = Zc - Zc.min(axis=1, keepdims=True)
    K = 3; LAM = 0.15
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
    return np.c_[S, offs[path], PX[np.arange(len(S)), path], PY[np.arange(len(S)), path], Zc[np.arange(len(S)), path]]

gi = np.where(ground)[0]; tree_g = cKDTree(np.c_[x[gi], y[gi]])
# ---------------- objets bas en derniers retours (grille 25 cm)
OR = 0.25; OW = int(800 / OR)
lowsel = (~ground) & last & (h >= 0.3) & (h <= 3.0) & (c != 6) & (c != 66) & (c != 64)
oix = ((x - ZX0) / OR).astype(int).clip(0, OW - 1); oiy = ((y - ZY0) / OR).astype(int).clip(0, OW - 1)
Hmax = np.zeros((OW, OW), np.float32); np.maximum.at(Hmax, (oiy[lowsel], oix[lowsel]), h[lowsel].astype(np.float32))
mask = ndimage.binary_closing(Hmax >= 0.5, iterations=1)
lab, nlab = ndimage.label(mask, structure=np.ones((3, 3))); sl = ndimage.find_objects(lab)
print("objets bas (composantes)", nlab, file=sys.stderr)
cell_g = np.zeros((OW, OW), np.int32); np.add.at(cell_g, (oiy[ground], oix[ground]), 1)
pt_lab = np.where((~ground) & (h >= 0.3) & (h <= 12) & (c != 6), lab[oiy, oix], 0)
order = np.argsort(pt_lab, kind="stable"); starts = np.searchsorted(pt_lab[order], np.arange(nlab + 2))
dens_loc = ndimage.uniform_filter(cell_g.astype(float), size=40)  # densité sol locale (pts/cellule) sur 10 m
tree_all = cKDTree(np.c_[x, y])
def describe(k):
    s_ = sl[k - 1]; sub = lab[s_] == k; ys, xs = np.where(sub)
    wx = np.ptp(xs) * OR + OR; wy = np.ptp(ys) * OR + OR
    pall = order[starts[k]:starts[k + 1]]
    pl = pall[lowsel[pall]]
    if len(pl) == 0: return None
    hm = float(h[pl].max())
    cxm, cym = ZX0 + (xs.mean() + s_[1].start + 0.5) * OR, ZY0 + (ys.mean() + s_[0].start + 0.5) * OR
    rr = max(wx, wy) / 2 + 0.25
    near = np.array(tree_all.query_ball_point([cxm, cym], 3.5)); dd = np.hypot(x[near] - cxm, y[near] - cym); hn = h[near]; ng_ = ground[near]
    inside = dd <= rr
    allin = int(np.sum(inside & ~ng_ & (hn >= 0.3) & (hn <= hm + 0.25))); lastin = int(np.sum(inside & ~ng_ & last[near] & (hn >= 0.3) & (hn <= hm + 0.25)))
    # continuation verticale : densité de points entre hm+0,5 et hm+6 m dans la colonne (r 0,75 m) contre l'anneau 1,5–3,5 m
    band_ = ~ng_ & (hn > hm + 0.5) & (hn <= hm + 6)
    n_col = int(np.sum(band_ & (dd <= 0.75))); d_col = n_col / (math.pi * 0.75 ** 2)
    d_ring = np.sum(band_ & (dd >= 1.5) & (dd <= 3.5)) / (math.pi * (3.5 ** 2 - 1.5 ** 2))
    ng = int(cell_g[s_][sub].sum()); exp_g = float(dens_loc[s_][sub].mean() * sub.sum())
    return dict(x=cxm, y=cym, latlon=wgs(cxm, cym), h=round(hm, 2), lx=round(wx, 2), ly=round(wy, 2), n_last=int(len(pl)), n_tous=allin,
                frac_derniers=round(lastin / max(allin, 1), 2), col_pts=n_col, col_ratio=round(d_col / max(d_ring, 0.5), 1), sol_dessous=ng, sol_attendu=round(exp_g, 1),
                classes={int(a): int(b) for a, b in zip(*np.unique(c[pl], return_counts=True))})
obj_center = np.array([[ZX0 + ((s_[1].start + s_[1].stop) / 2) * OR, ZY0 + ((s_[0].start + s_[0].stop) / 2) * OR] if s_ is not None else [np.nan, np.nan] for s_ in sl])
tree_o = cKDTree(np.nan_to_num(obj_center, nan=-1e9))
def souche_near(px, py, rad=3.0):
    out = []
    for k in tree_o.query_ball_point([px + 7.5, py + 7.5], rad + 2.0):
        d = describe(k + 1)
        if d is None: continue
        dd = math.hypot(d["x"] - (px + 7.5), d["y"] - (py + 7.5))
        if dd > rad: continue
        w = max(d["lx"], d["ly"])
        d.update(dN=round(d["y"] - py, 1), dE=round(d["x"] - px, 1), ecart_cible=round(dd, 1))
        tronc = d["col_pts"] >= 4 and d["col_ratio"] >= 2.0
        if d["n_last"] < 4: v = "indice trop faible (< 4 points)"
        elif d["h"] >= 2.8: v = "végétation (coupée au plafond de 3 m)"
        elif not (0.8 <= d["h"] <= 2.3 and 0.7 <= w <= 2.6): v = "hors dimensions"
        elif tronc: v = "arbre (continuation verticale)"
        elif d["frac_derniers"] < 0.7: v = "buisson / branches (retours multiples)"
        else: v = "objet compact aux dimensions d'une souche"
        d["verdict"] = v
        out.append(d)
    out.sort(key=lambda d: (not d["verdict"].startswith("objet compact"), d["ecart_cible"]))
    return out

# ---------------- bras
report = dict(bras={}, roches=[])
geo = {}
for name, (line, sf) in arms.items():
    th = thalweg(line); S = th[:, 0]
    bed = np.full(len(S), np.nan); nbed = np.zeros(len(S), int)
    for i in range(len(S)):
        idx = tree_g.query_ball_point(th[i, 2:4], 1.5)
        if len(idx) >= 2: bed[i] = np.percentile(z[gi[idx]], 10); nbed[i] = len(idx)
    ok = np.isfinite(bed); bedi = np.interp(S, S[ok], bed[ok])
    slope = ndimage.median_filter(-np.gradient(bedi), size=31, mode="nearest")
    g = np.r_[0, bedi[:-1] - bedi[1:]]  # chute sur le mètre précédent la station i
    steep = g > slope + 0.3
    # ressauts = séries continues de mètres « raides » ; hauteur = chute totale, excès = chute - pente médiane
    labs, nl = ndimage.label(steep); steps = []
    for k in range(1, nl + 1):
        ii = np.where(labs == k)[0]; a, b = ii[0] - 1, ii[-1]
        drop = float(bedi[a] - bedi[b]); exc = float(drop - slope[a:b + 1].mean() * (b - a))
        if drop < 2.0 or exc < 1.0: continue
        sup_a = int(nbed[max(0, a - 2):a + 1].sum()); sup_b = int(nbed[b:b + 3].sum())
        # distance au carrefour K7 et à la fourche (le long du lit ; signe + vers l'amont pour les bras amont)
        s_rel = float(S[a] - sf); s_rel = -s_rel if name != "aval" else s_rel
        top, foot = th[a, 2:4], th[b, 2:4]
        st = dict(bras=name, s_fourche=round(s_rel), haut_latlon=wgs(*top), pied_latlon=wgs(*foot), x_haut=float(top[0]), y_haut=float(top[1]),
                  x_pied=float(foot[0]), y_pied=float(foot[1]), z_haut=round(float(bedi[a]), 1), z_pied=round(float(bedi[b]), 1),
                  hauteur=round(drop, 2), exces=round(exc, 2), longueur=int(b - a), pente_loc=round(float(slope[a] * 100)),
                  pts_sol_haut=sup_a, pts_sol_pied=sup_b, decal_lat=round(float(abs(th[b, 1] - th[a, 1])), 1),
                  d_K7=round(math.hypot(top[0] - K7[0], top[1] - K7[1])), cote_lit=None)
        steps.append(st)
    # bosses du MNT sol à <= 5 m du thalweg (gros blocs classés sol)
    sm = ndimage.uniform_filter(DTM, int(5 / RES)); resid = np.where(GC, DTM - sm, 0)
    tm = np.zeros_like(GC); jx = ((th[:, 2] - ZX0) / RES).astype(int).clip(0, W - 1); jy = ((th[:, 3] - ZY0) / RES).astype(int).clip(0, Hh - 1); tm[jy, jx] = True
    near = ndimage.distance_transform_edt(~tm) * RES <= 5
    lb, nb = ndimage.label((resid >= 1.0) & near, structure=np.ones((3, 3))); bumps = []
    tree_th = cKDTree(th[:, 2:4])
    for k, s_ in enumerate(ndimage.find_objects(lb), 1):
        sub = lb[s_] == k; ys, xs = np.where(sub); w = max(np.ptp(xs), np.ptp(ys)) * RES + RES
        if sub.sum() < 2 or w > 6: continue
        bx, by = ZX0 + (xs.mean() + s_[1].start + 0.5) * RES, ZY0 + (ys.mean() + s_[0].start + 0.5) * RES
        dth, ist = tree_th.query([bx, by]); s_rel = float(S[ist] - sf); s_rel = -s_rel if name != "aval" else s_rel
        bumps.append(dict(bras=name, s_fourche=round(s_rel), latlon=wgs(bx, by), x=bx, y=by, h=round(float(resid[s_][sub].max()), 2), largeur=round(w, 2),
                          cellules_sol=int(sub.sum()), d_thalweg=round(float(dth), 1), d_K7=round(math.hypot(bx - K7[0], by - K7[1]))))
    # bornes : de 250 m en aval à 300 m en amont
    keep = (lambda s: -10 <= s <= 300) if name != "aval" else (lambda s: -10 <= s <= 250 + 45)
    steps = [s for s in steps if keep(s["s_fourche"])]; bumps = [b for b in bumps if keep(b["s_fourche"])]
    for st in steps:
        st["souches_haut"] = souche_near(st["x_haut"], st["y_haut"]); st["souches_pied"] = souche_near(st["x_pied"], st["y_pied"])
    for b in bumps: b["souches"] = souche_near(b["x"], b["y"])
    report["bras"][name] = dict(longueur=round(line.length), s_fourche_ligne=round(sf), couverture_lit=round(float(ok.mean()), 2),
                                pts_sol_m2=round(float(np.mean(nbed)) / (math.pi * 1.5 ** 2), 2), ressauts=steps, bosses=bumps,
                                profil=[(round(float(-(S[i] - sf) if name != "aval" else S[i] - sf)), round(float(bedi[i]), 2), int(nbed[i])) for i in range(len(S))])
    geo[name] = dict(th=th.tolist(), bed=bedi.tolist(), sf=sf)
    print(name, "L", round(line.length), "couv", round(float(ok.mean()), 2), "ressauts", [(s["s_fourche"], s["hauteur"], s["exces"]) for s in steps],
          "bosses", [(b["s_fourche"], b["h"], b["largeur"]) for b in bumps], file=sys.stderr)
json.dump(report, open(f"{wd}/stream.json", "w"), indent=1, ensure_ascii=False)
json.dump(geo, open(f"{wd}/stream_geo.json", "w"))
np.save(f"{wd}/Hmax_last.npy", Hmax)
