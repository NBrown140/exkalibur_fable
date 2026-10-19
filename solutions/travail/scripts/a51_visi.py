"""A51 — visibilité de K7 au LiDAR HD : remplissage des grilles 50 cm, profils observateur -> K7 (MNT sol et MNS),
balayage le long de la Rue du Rempart, carte de visibilité autour de K7.
Usage: python -I a51_visi.py <work_dir> <bdtopo_dir>"""
import sys, json, math
import numpy as np
from scipy import ndimage
from pyproj import Transformer
from shapely.geometry import shape, LineString
from shapely.ops import linemerge

wd, bd = sys.argv[1], sys.argv[2]
G = np.load(f"{wd}/grids_raw.npz"); RES = float(G["res"]); X0, Y0 = float(G["x0"]), float(G["y0"])
TW = Transformer.from_crs("EPSG:2154", "EPSG:4326", always_xy=True); T = Transformer.from_crs("EPSG:4326", "EPSG:2154", always_xy=True)
def wgs(x, y):
    lo, la = TW.transform(x, y); return [round(la, 5), round(lo, 5)]

def pyr_fill(Z):
    """comble les NaN par une pyramide de moyennes (2x2) : remplissage lisse, sans triangulation"""
    if not np.isnan(Z).any(): return Z
    h, w = Z.shape; Zp = np.pad(Z, ((0, h % 2), (0, w % 2)), constant_values=np.nan)
    blk = Zp.reshape(Zp.shape[0] // 2, 2, Zp.shape[1] // 2, 2)
    with np.errstate(invalid="ignore"): C = np.nanmean(blk, axis=(1, 3))
    C = pyr_fill(C) if min(C.shape) > 1 else np.where(np.isnan(C), np.nanmean(Z), C)
    U = np.repeat(np.repeat(C, 2, 0), 2, 1)[:h, :w]
    return np.where(np.isnan(Z), U, Z)

import warnings; warnings.filterwarnings("ignore", category=RuntimeWarning)
dtm = G["dtm"].astype(np.float64); dtm[~np.isfinite(dtm)] = np.nan
gcov = np.isfinite(dtm)
def tin_fill(Z, tile=1000, pad=100):
    """comble les NaN par interpolation linéaire (triangulation de Delaunay des cellules renseignées), par dalles
    de 500 m avec 50 m de recouvrement ; ce qui reste hors enveloppe est comblé par la pyramide"""
    from scipy.interpolate import LinearNDInterpolator
    out = Z.copy(); h, w = Z.shape
    for a in range(0, h, tile):
        for b in range(0, w, tile):
            a0, a1, b0, b1 = max(0, a - pad), min(h, a + tile + pad), max(0, b - pad), min(w, b + tile + pad)
            sub = Z[a0:a1, b0:b1]; ok = np.isfinite(sub)
            miss = ~np.isfinite(Z[a:min(h, a + tile), b:min(w, b + tile)])
            if not miss.any() or ok.sum() < 10: continue
            iy, ix = np.nonzero(ok); f = LinearNDInterpolator(np.c_[iy + a0, ix + b0], sub[ok])
            my, mx = np.nonzero(miss); out[my + a, mx + b] = f(my + a, mx + b)
    return pyr_fill(out)
dtm = tin_fill(dtm)
dsm = G["dsm"].astype(np.float64); dsm[~np.isfinite(dsm)] = np.nan; dsm = pyr_fill(dsm); dsm = np.maximum(dsm, dtm)
np.savez(f"{wd}/grids_filled.npz", dtm=dtm.astype(np.float32), dsm=dsm.astype(np.float32), gcov=gcov, x0=X0, y0=Y0, res=RES)
H, W = dtm.shape
print("couverture sol (cellules 50 cm avec >=1 point sol):", round(gcov.mean(), 3), file=sys.stderr)

def zat(Z, x, y):
    x, y = np.atleast_1d(np.asarray(x, float)), np.atleast_1d(np.asarray(y, float))
    return ndimage.map_coordinates(Z, [(y - Y0) / RES - 0.5, (x - X0) / RES - 0.5], order=1, mode="nearest")

R_E, K_REF = 6371000.0, 0.13
def curv(d): return d * d * (1 - K_REF) / (2 * R_E)

def los(xo, yo, zo, xt, yt, zt, Z, step=0.25, skip_o=3.0, skip_t=3.0):
    """marge d'angle (deg) = angle vers la cible - angle max du relief entre les deux (positif = visible).
    skip_o / skip_t : distance ignorée près de l'observateur (sol sous ses pieds, parapet) et près de la cible."""
    D = math.hypot(xt - xo, yt - yo); s = np.arange(skip_o, D - skip_t, step)
    xs, ys = xo + (xt - xo) * s / D, yo + (yt - yo) * s / D; zs = zat(Z, xs, ys) - curv(s)
    ang = np.degrees(np.arctan2(zs - zo, s)); a_t = math.degrees(math.atan2(zt - curv(D) - zo, D))
    i = int(np.argmax(ang))
    # hauteur à ajouter à la cible pour la voir / hauteur dont l'obstacle dépasse la ligne de visée
    need = math.tan(math.radians(ang[i])) * D + zo + curv(D) - zt
    over = zs[i] - (zo + (zt - curv(D) - zo) * s[i] / D)
    return dict(D=round(D, 1), marge_deg=round(a_t - float(ang[i]), 3), angle_cible=round(a_t, 3), angle_obstacle=round(float(ang[i]), 3),
                obstacle_d=round(float(s[i]), 1), obstacle_latlon=wgs(xs[i], ys[i]), obstacle_z=round(float(zs[i] + curv(s[i])), 1),
                obstacle_depasse_m=round(float(over), 2), cible_a_relever_m=round(float(need), 2), _prof=(s, zs, ang))

# --- points
K7 = T.transform(6.04873, 45.41856); RUE = T.transform(6.03118, 45.42977); TOUR = T.transform(6.0308, 45.4291)
FORK = (938404.5, 6484473.2)
# sommet de la motte : max du MNT sol dans 40 m autour de la tour
yy, xx = np.mgrid[0:H, 0:W]; cxg = X0 + (xx + 0.5) * RES; cyg = Y0 + (yy + 0.5) * RES
mm = (np.hypot(cxg - TOUR[0], cyg - TOUR[1]) <= 40) & gcov
j = np.argmax(np.where(mm, dtm, -1e9)); MOTTE = (float(cxg.flat[j]), float(cyg.flat[j])); z_motte = float(dtm.flat[j])
del yy, xx, cxg, cyg
zK7 = float(zat(dtm, *K7)[0]); zRUE = float(zat(dtm, *RUE)[0]); zFORK = float(zat(dtm, *FORK)[0])
print("K7", wgs(*K7), round(zK7, 2), "RUE", wgs(*RUE), round(zRUE, 2), "MOTTE", wgs(*MOTTE), round(z_motte, 2), "TOUR sol", round(float(zat(dtm, *TOUR)[0]), 2), file=sys.stderr)

res = dict(K7=dict(xy=K7, latlon=wgs(*K7), z=round(zK7, 2)), FORK=dict(xy=FORK, latlon=wgs(*FORK), z=round(zFORK, 2)),
           RUE=dict(xy=RUE, latlon=wgs(*RUE), z=round(zRUE, 2)), MOTTE=dict(xy=MOTTE, latlon=wgs(*MOTTE), z=round(z_motte, 2)), cas=[])
profs = {}
for oname, (xo, yo), zg in [("Rue du Rempart", RUE, zRUE), ("Sommet de la motte", MOTTE, z_motte)]:
    for ho in (2.0, 10.0, 25.0):
        if oname.startswith("Rue") and ho == 25.0: continue
        for tname, (xt, yt), zt0 in [("K7", K7, zK7), ("fourche", FORK, zFORK)]:
            for ht in (0.0, 1.7):
                for sname, Z in [("MNT sol", dtm), ("MNS", dsm)]:
                    r = los(xo, yo, zg + ho, xt, yt, zt0 + ht, Z)
                    prof = r.pop("_prof")
                    if tname == "K7" and ht == 0.0: profs[(oname, ho, sname)] = prof
                    res["cas"].append(dict(observateur=oname, h_obs=ho, cible=tname, h_cible=ht, surface=sname, **r))
                    print(oname, ho, tname, ht, sname, r["marge_deg"], r["obstacle_d"], r["obstacle_latlon"], r["cible_a_relever_m"], file=sys.stderr)

# --- sensibilité : tout le long de la Rue du Rempart (BD TOPO), tous les 2 m
R = json.load(open(f"{bd}/troncon_de_route.json"))["features"]
segs = [shape(f["geometry"]) for f in R if f["properties"].get("nom_voie_ban_gauche") == "Rue du Rempart" or f["properties"].get("nom_collaboratif_gauche") == "R DU REMPART"]
street = linemerge([LineString([c[:2] for c in g.coords]) for g in segs])
if street.geom_type != "LineString": street = max(street.geoms, key=lambda g: g.length)
along = []
for s in np.arange(0, street.length + 0.01, 2.0):
    p = street.interpolate(s); zg = float(zat(dtm, p.x, p.y)[0])
    row = dict(s=round(float(s), 1), latlon=wgs(p.x, p.y), z=round(zg, 1))
    for ho in (2.0, 10.0):
        row[f"marge_{int(ho)}"] = los(p.x, p.y, zg + ho, *K7, zK7, dtm)["marge_deg"]
        row[f"marge_{int(ho)}_mns"] = los(p.x, p.y, zg + ho, *K7, zK7 + 1.7, dsm)["marge_deg"]
    along.append(row)
res["rue"] = dict(longueur=round(street.length, 1), coords=[wgs(*c) for c in street.coords], points=along)
print("rue: marge max 2 m", max(a["marge_2"] for a in along), "10 m", max(a["marge_10"] for a in along), file=sys.stderr)

# --- carte de visibilité autour de K7 (disque 350 m, pas 2 m), MNT sol, cible au sol
def viewshed(xo, yo, zo, Z, ht=0.0, zt_surf=None, rad=350.0, step=2.0, ds=1.0):
    gx = np.arange(K7[0] - rad, K7[0] + rad + 0.1, step); gy = np.arange(K7[1] - rad, K7[1] + rad + 0.1, step)
    GXm, GYm = np.meshgrid(gx, gy); inside = np.hypot(GXm - K7[0], GYm - K7[1]) <= rad
    tx, ty = GXm[inside], GYm[inside]; tz = zat(dtm if zt_surf is None else zt_surf, tx, ty) + ht
    out = np.full(len(tx), np.nan)
    D = np.hypot(tx - xo, ty - yo); s = np.arange(3.0, D.max(), ds)
    for a in range(0, len(tx), 1500):
        b = min(len(tx), a + 1500); Dd = D[a:b, None]
        frac = s[None, :] / Dd; valid = s[None, :] < Dd - 3.0
        xs = xo + (tx[a:b, None] - xo) * frac; ys = yo + (ty[a:b, None] - yo) * frac
        zs = zat(Z, xs.ravel(), ys.ravel()).reshape(xs.shape) - curv(s)[None, :]
        ang = np.where(valid, np.degrees(np.arctan2(zs - zo, s[None, :])), -90)
        at = np.degrees(np.arctan2(tz[a:b] - curv(D[a:b]) - zo, D[a:b]))
        out[a:b] = at - ang.max(axis=1)
    M = np.full(GXm.shape, np.nan); M[inside] = out
    return M, (gx[0] - step / 2, gx[-1] + step / 2, gy[0] - step / 2, gy[-1] + step / 2)
vs = {}
for oname, (xo, yo), zg in [("rue", RUE, zRUE), ("motte", MOTTE, z_motte)]:
    for ho in (2.0, 10.0):
        M, ext = viewshed(xo, yo, zg + ho, dtm); vs[f"{oname}_{int(ho)}"] = M
        print("viewshed", oname, ho, "fraction visible", round(float(np.nanmean(M > 0)), 3), file=sys.stderr)
    M, ext = viewshed(xo, yo, zg + 10.0, dsm, ht=1.7); vs[f"{oname}_10_mns"] = M
    print("viewshed MNS", oname, 10, "fraction visible", round(float(np.nanmean(M > 0)), 3), file=sys.stderr)
np.savez(f"{wd}/viewshed.npz", ext=np.array(ext), **vs)
np.savez(f"{wd}/profils.npz", **{f"{k[0][:4]}_{int(k[1])}_{'mnt' if k[2]=='MNT sol' else 'mns'}_{n}": v for k, p in profs.items() for n, v in zip("s z a".split(), p)})
json.dump(res, open(f"{wd}/visi.json", "w"), indent=1, ensure_ascii=False)
