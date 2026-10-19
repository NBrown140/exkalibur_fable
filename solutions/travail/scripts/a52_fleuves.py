"""A52 — indice de cohérence de la fissure avec les grands fleuves et rivières (données hydrographiques, pas de LiDAR).
France : BD TOPO, tronçons hydrographiques en pleine résolution des 68 fleuves et grandes rivières de métropole
(importances 1 et 2 de la couche cours_d_eau ; a52_fleuves_dl.py), bras principal seulement, tronçons raboutés
(écart toléré 1 km). Hors de France : Natural Earth 10 m (rivers_lake_centerlines + rivers_europe), dans l'emprise de
la carte du jeu (11° O - 9° E, 35,5 - 60° N), sans les lignes dont plus de la moitié des sommets est en France.
Mêmes mesures qu'au § 9 : forme globale (Procrustes) et motif des lobes (|r| de l'écart à la corde) ; IC = part des
300 fissures de substitution moins ressemblantes, cours d'eau par cours d'eau ; correction pour le nombre de cours d'eau.
Usage : python -I a52_fleuves.py <svg> <dossier_données> <ne_10m_countries.geojson> <sortie.json> <figure.png>"""
import sys, json, math, os
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from a52_commun import fissure, resample, as_complex, variantes, substituts
from pyproj import Transformer
from shapely.geometry import shape, MultiLineString, Point
from shapely.ops import linemerge, transform as stransform
from shapely.prepared import prep
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

SVG, DD, NE_PAYS, OUT, FIG = sys.argv[1:6]
rng = np.random.default_rng(52)
T = Transformer.from_crs("EPSG:4326", "EPSG:3035", always_xy=True)       # Lambert azimutal égale aire Europe (m)
T93 = Transformer.from_crs("EPSG:2154", "EPSG:3035", always_xy=True)
TB = Transformer.from_crs("EPSG:3035", "EPSG:4326", always_xy=True)
F = fissure(SVG)["principal"] * np.array([1, -1])
SUB = substituts(F, 300, rng)

def profil(P, n=100):
    Q = resample(P, n); u = Q[-1] - Q[0]; L = np.hypot(*u)
    if L == 0: return np.zeros(n)
    u = u / L; d = u[0] * (Q - Q[0])[:, 1] - u[1] * (Q - Q[0])[:, 0]
    s = d.std(); return (d - d.mean()) / s if s > 1e-9 else np.zeros(n)

def fusion(geom):
    m = linemerge(geom) if geom.geom_type == "MultiLineString" else geom
    return [np.array(l.coords)[:, :2] for l in (m.geoms if hasattr(m, "geoms") else [m])]

def rabouter(parts, tol=1000.0):
    """assemble des morceaux de ligne bout à bout (le plus proche d'abord), tant que l'écart reste <= tol mètres."""
    parts = [p for p in parts if len(p) >= 2]; chaines = []
    while parts:
        parts.sort(key=lambda p: -np.hypot(*np.diff(p, axis=0).T).sum())
        ch = parts.pop(0)
        while parts:
            ends = np.array([[p[0], p[-1]] for p in parts])           # (n, 2, 2)
            best = None
            for side, pt in (("fin", ch[-1]), ("début", ch[0])):
                d = np.hypot(*(ends - pt).transpose(2, 0, 1))         # (n, 2)
                i, j = np.unravel_index(np.argmin(d), d.shape)
                if best is None or d[i, j] < best[0]: best = (d[i, j], side, i, j)
            dist, side, i, j = best
            if dist > tol: break
            p = parts.pop(i)
            if side == "fin": ch = np.vstack([ch, p if j == 0 else p[::-1]])
            else: ch = np.vstack([p[::-1] if j == 0 else p, ch])
        chaines.append(ch)
    return chaines

rivieres = []   # (nom, source, [lignes en m EPSG:3035])
for fn in sorted(os.listdir(os.path.join(DD, "troncons"))):
    fs = json.load(open(os.path.join(DD, "troncons", fn)))["features"]
    if not fs: continue
    nom = fs[0]["properties"]["cpx_toponyme_de_cours_d_eau"]
    princ = [f for f in fs if f["properties"].get("type_de_bras") == "Principal"] or fs
    morceaux = [l for f in princ for l in fusion(shape(f["geometry"]))]
    m = linemerge(MultiLineString([p for p in morceaux if len(p) >= 2]))
    morceaux = [np.array(l.coords)[:, :2] for l in (m.geoms if hasattr(m, "geoms") else [m])]
    lignes = [np.c_[T93.transform(c[:, 0], c[:, 1])] for c in rabouter(morceaux) if np.hypot(*np.diff(c, axis=0).T).sum() >= 3300]
    if lignes: rivieres.append((nom, "BD TOPO", lignes))
france = [shape(f["geometry"]) for f in json.load(open(NE_PAYS))["features"] if f["properties"]["ADMIN"] == "France"][0]
france = prep(france)
vus = {}
for fn in ("ne_10m_rivers_lake_centerlines.geojson", "ne_10m_rivers_europe.geojson"):
    for f in json.load(open(os.path.join(DD, fn)))["features"]:
        if f["geometry"] is None: continue
        g = shape(f["geometry"]); pts = [p for l in fusion(g) for p in l]
        if not any(-11 <= x <= 9 and 35.5 <= y <= 60 for x, y in pts): continue
        enf = np.mean([france.contains(Point(x, y)) for x, y in pts[:: max(1, len(pts) // 50)]])
        if enf > 0.5: continue
        nom = f["properties"].get("name") or f["properties"].get("name_en") or "?"
        lignes = [np.c_[T.transform(l[:, 0], l[:, 1])] for l in fusion(g)]
        vus.setdefault(nom, []).extend(lignes)
for nom, lignes in vus.items(): rivieres.append((nom, "Natural Earth", lignes))
print(f"{sum(1 for r in rivieres if r[1].startswith('BD'))} cours d'eau BD TOPO, {len(vus)} hors de France (Natural Earth)")
for nom, src, lignes in rivieres:
    if nom in ("l'Isère", "le Rhône", "la Loire", "la Seine"): print(f"  {nom} : {len(lignes)} chaîne(s), {sum(np.hypot(*np.diff(l, axis=0).T).sum() for l in lignes)/1000:.0f} km")

LONG = [3.3, 5, 7, 10, 15, 22, 33, 50, 75, 110, 165, 250, 375, 560]          # km
W, Z, G, META = [], [], [], []
km_tot = {}
for gi, (nom, src, lignes) in enumerate(rivieres):
    lmin = 3.3 if src.startswith("BD") else 33
    for k, p in enumerate(lignes):
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))] / 1000
        km_tot[gi] = km_tot.get(gi, 0) + d[-1]
        for w in LONG:
            if w < lmin or w > d[-1]: continue
            for s0 in np.arange(0, d[-1] - w + 1e-9, w / 10):
                s = np.linspace(s0, s0 + w, 100)
                q = np.c_[np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])]
                W.append(resample(q, 60)); Z.append(profil(q)); G.append(gi); META.append((w, q[50, 0], q[50, 1], k, s0))
W = as_complex(np.array(W)).astype(np.complex64); Z = np.array(Z, dtype=np.float32); G = np.array(G)
groupes = sorted(set(G.tolist()))
print(f"{len(W)} fenêtres de 3,3 à 560 km sur {len(groupes)} cours d'eau ({sum(km_tot.values()):,.0f} km)")
order = np.argsort(G, kind="stable"); Gs = G[order]; starts = np.r_[0, np.flatnonzero(np.diff(Gs)) + 1]; gid = Gs[starts]

def scores(P):
    dl = np.full(len(W), 9.0)
    for q in variantes(P).values():
        dl = np.minimum(dl, 1 - np.abs((np.conj(q)[None, :] * W).sum(axis=1)) ** 2)
    pf = profil(P); rc = np.maximum(np.abs(Z @ pf), np.abs(Z @ pf[::-1])) / len(pf)
    return np.minimum.reduceat(dl[order], starts), np.maximum.reduceat(rc[order], starts), dl, rc
d0, r0, dl0, rc0 = scores(F)
S = [scores(s)[:2] for s in SUB]
Sd = np.array([s[0] for s in S]); Sr = np.array([s[1] for s in S])
ic_f = 100 * np.mean(Sd > d0[None, :], axis=0); ic_l = 100 * np.mean(Sr < r0[None, :], axis=0)

res = []
for j, gi in enumerate(gid):
    nom, src, _ = rivieres[gi]
    m = np.flatnonzero(G == gi); i2 = m[np.argmax(rc0[m])]
    lo, la = TB.transform(META[i2][1], META[i2][2])
    res.append(dict(gi=int(gi), nom=nom, source=src, km=round(km_tot[gi]), disparite=float(d0[j]), ic_forme=float(ic_f[j]), r_lobes=float(r0[j]),
                    ic_lobes=float(ic_l[j]), meilleure_fenetre=dict(L_km=META[i2][0], centre=[round(la, 4), round(lo, 4)], idx=int(i2))))
res.sort(key=lambda r: -max(r["ic_lobes"], r["ic_forme"]))
print(f"\n{'cours d eau':<28}{'source':<15}{'km':>6}{'forme':>9}{'IC':>5}{'lobes':>8}{'IC':>5}   meilleure fenêtre (lobes)")
cibles = {"l'Isère", "le Rhône", "la Loire", "la Seine", "la Garonne", "Thames", "Severn", "Shannon", "le Rhin", "la Durance", "la Saône"}
for r in res[:15] + [r for r in res[15:] if r["nom"] in cibles]:
    mf = r["meilleure_fenetre"]
    print(f"{r['nom'][:27]:<28}{r['source']:<15}{r['km']:>6}{r['disparite']:>9.4f}{r['ic_forme']:>5.0f}{r['r_lobes']:>8.2f}{r['ic_lobes']:>5.0f}   {mf['L_km']} km, {mf['centre'][0]} N {mf['centre'][1]} E")
# correction pour le nombre de cours d'eau : max des IC (deux mesures) de la vraie fissure contre celui de chaque substitut
def ic_de(ds, rs): return np.maximum(100 * np.mean(Sd > ds[None, :], axis=0), 100 * np.mean(Sr < rs[None, :], axis=0))
mx_reel = float(ic_de(d0, r0).max())
mx_sub = np.array([ic_de(Sd[k], Sr[k]).max() for k in range(len(SUB))])
p_glob = float(np.mean(mx_sub >= mx_reel))
n95 = int(np.sum(np.maximum(ic_f, ic_l) >= 95)); n95_sub = np.mean([np.sum(ic_de(Sd[k], Sr[k]) >= 95) for k in range(len(SUB))])
print(f"\nmeilleur IC sur {len(groupes)} cours d'eau : {mx_reel:.0f} ; un substitut fait au moins aussi bien dans {100*p_glob:.0f} % des cas")
print(f"cours d'eau à IC >= 95 : {n95} pour la fissure, {n95_sub:.1f} en moyenne pour un substitut")
json.dump(dict(n_cours_eau=len(groupes), n_fenetres=len(W), meilleur_ic=mx_reel, p_global=p_glob, n_ic95=n95, n_ic95_substitut=float(n95_sub),
               resultats=[{k: v for k, v in r.items()} for r in res]), open(OUT, "w"), ensure_ascii=False, indent=1)

# ---------- figure ----------
fig = plt.figure(figsize=(18, 10))
ax = fig.add_axes([0.03, 0.05, 0.45, 0.9])
cm = plt.get_cmap("RdYlBu_r")
for f in json.load(open(NE_PAYS))["features"]:
    if f["properties"]["ADMIN"] not in ("France", "Spain", "Portugal", "United Kingdom", "Ireland", "Belgium", "Netherlands", "Germany", "Switzerland", "Italy", "Luxembourg", "Andorra"): continue
    gg = f["geometry"]
    for poly in (gg["coordinates"] if gg["type"] == "MultiPolygon" else [gg["coordinates"]]):
        r_ = np.array(poly[0])[:, :2]
        if not ((r_[:, 0] > -11) & (r_[:, 0] < 9) & (r_[:, 1] > 35.5) & (r_[:, 1] < 60)).any(): continue
        x_, y_ = T.transform(r_[:, 0], r_[:, 1]); ax.plot(np.array(x_) / 1e3, np.array(y_) / 1e3, color="0.75", lw=0.5)
for j, gi in enumerate(gid):
    icm = max(ic_f[j], ic_l[j])
    for p in rivieres[gi][2]:
        ax.plot(p[:, 0] / 1e3, p[:, 1] / 1e3, color=cm(icm / 100), lw=0.6 + 1.6 * (icm >= 90))
tx, ty = T.transform(6.0308, 45.4291); ax.plot(tx / 1e3, ty / 1e3, "k*", ms=12); ax.text(tx / 1e3 + 15, ty / 1e3, "tour d'Avalon", fontsize=8)
xs_ = np.concatenate([p[:, 0] for _, _, ls in rivieres for p in ls]) / 1e3; ys_ = np.concatenate([p[:, 1] for _, _, ls in rivieres for p in ls]) / 1e3
ax.set_xlim(xs_.min() - 50, xs_.max() + 50); ax.set_ylim(ys_.min() - 50, ys_.max() + 50)
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
sm = plt.cm.ScalarMappable(cmap=cm, norm=plt.Normalize(0, 100)); plt.colorbar(sm, ax=ax, shrink=0.6, label="indice de cohérence (le meilleur des deux mesures)")
ax.set_title(f"{len(groupes)} fleuves et rivières : indice de cohérence de la fissure\n(50 = hasard, 95 = remarquable ; traits épais : IC ≥ 90)", fontsize=10)
def superpose(ax, r, titre):
    w_, cx, cy, k, s0 = META[r["meilleure_fenetre"]["idx"]]
    gi = r["gi"]
    p = rivieres[gi][2][k]; d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))] / 1000
    s = np.linspace(s0, s0 + w_, 100); q = as_complex(np.c_[np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])])
    best = None
    for Gq in (F, F[::-1], F * [-1, 1], (F * [-1, 1])[::-1]):
        g_ = as_complex(resample(Gq, 100)); ip = (np.conj(g_) * q).sum()
        if best is None or abs(ip) > abs(best[0]): best = (ip, g_)
    ga = best[1] * best[0] / abs(best[0])
    ax.plot(q.real, q.imag, "b-", lw=2, label=f"{r['nom']} ({w_} km)"); ax.plot(ga.real, ga.imag, "r-", lw=1.1, label="fissure, meilleur calage")
    ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([]); ax.legend(fontsize=7)
    ax.set_title(f"{titre}\n|r| lobes {r['r_lobes']:.2f} (IC {r['ic_lobes']:.0f}) ; forme IC {r['ic_forme']:.0f}", fontsize=9)
isere = [r for r in res if r["nom"] == "l'Isère"][0]
superpose(fig.add_axes([0.52, 0.55, 0.22, 0.38]), isere, "L'Isère, meilleure fenêtre")
superpose(fig.add_axes([0.76, 0.55, 0.22, 0.38]), res[0], f"Meilleur cours d'eau : {res[0]['nom']}")
ax = fig.add_axes([0.55, 0.08, 0.42, 0.36])
best_sub = mx_sub
ax.hist(best_sub, bins=20, color="0.7", label="meilleur IC parmi les cours d'eau, pour chaque substitut")
ax.axvline(mx_reel, color="tab:red", lw=2, label=f"fissure réelle ({mx_reel:.0f})")
ax.set_xlabel("meilleur indice de cohérence obtenu sur l'ensemble des cours d'eau"); ax.legend(fontsize=8)
ax.set_title(f"Correction pour le nombre de cours d'eau : un substitut fait au moins aussi bien dans {100*p_glob:.0f} % des cas", fontsize=10)
fig.savefig(FIG, dpi=85, bbox_inches="tight"); print("figure", FIG)
