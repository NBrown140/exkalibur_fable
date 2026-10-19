"""A52 — recherche d'un MATCH PRÉCIS de la fissure (nouvelle numérisation) parmi les eaux et côtes de la « toile » de la chasse :
ruisseaux, rivières, côtes et contours de plans d'eau dans un rayon de 8 km autour de chacun des 27 lieux de la solution
(12 km pour la zone finale ; a52_toile_dl.py).

Méthode, changée à la demande de l'utilisateur (on cherche un accord précis parmi des cibles liées entre elles, pas un accord
meilleur que le hasard dans un grand ensemble) :
  1. cibles a priori : seulement les eaux et côtes voisines des lieux de la chaîne, lieu par lieu ;
  2. précision absolue : écart moyen (RMS) entre la fissure calée et la fenêtre, en % de la longueur de la fissure,
     comparé au « plancher » de mesure, c'est-à-dire l'écart entre deux numérisations indépendantes de la même fissure
     (SVG communautaire et numérisation A52) ; un tracé copié d'une carte devrait tomber près de ce plancher ;
  3. détails secondaires : une copie d'un vrai cours d'eau doit aussi reproduire la fourche (un affluent qui rejoint au
     même endroit, dans la même direction) ; on teste si une autre ligne de la cible passe à moins de 3 % de la longueur
     de la fissure du bout de la branche et de la fourche calés ;
  4. cadrage fin : les 100 meilleures fenêtres de chaque lieu sont recadrées en continu (début, longueur) ; une copie
     exacte injectée est retrouvée à 0,05 % près (sans recadrage : 1,2 à 2,8 %, le niveau des meilleurs accords) ;
  5. hasard, lieu par lieu : part des 150 fissures de substitution qui obtiennent un meilleur accord sur les mêmes cibles.
Usage : python -I a52_toile.py <A52_fissure_hd.json> <dossier_toile> <sortie.json> <figure.png> <svg_communautaire>"""
import sys, os, json
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from a52_commun import fissure as fissure_svg, resample, as_complex, substituts
from pyproj import Transformer
from shapely.geometry import LineString, MultiLineString
from shapely.ops import linemerge
from scipy.spatial import cKDTree
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

FJ, DD, OUT, FIG, SVG = sys.argv[1:6]
rng = np.random.default_rng(52)
T = Transformer.from_crs("EPSG:4326", "EPSG:3035", always_xy=True)
N = 120
d = json.load(open(FJ))
tronc, queue, verte = np.array(d["tronc"]), np.array(d["queue"]), np.array(d["verte"])
F = np.vstack([tronc, queue[1:]]) * [1, -1]                      # y vers le haut
FOURCHE = tronc[-1] * [1, -1]; BOUT = verte[-1] * [1, -1]
Lf = np.hypot(*np.diff(F, axis=0).T).sum()
zf = resample(F, N); Rg = np.sqrt(((zf - zf.mean(0)) ** 2).sum(1).mean())
def ecart_pct(disp): return 100 * np.sqrt(np.maximum(disp, 0)) * Rg / Lf    # RMS en % de la longueur de la fissure
# plancher de mesure : deux numérisations indépendantes
O = fissure_svg(SVG)["principal"] * [1, -1]
qo = as_complex(resample(O, N)); qn = as_complex(resample(F, N))
plancher = min(1 - abs((np.conj(qn) * v).sum()) ** 2 for v in (qo, as_complex(resample(O * [-1, 1], N))))
print(f"fissure : {Lf:.0f} px ; plancher de mesure (SVG contre numérisation A52) : disparité {plancher:.4f} = écart RMS {ecart_pct(plancher):.2f} % de la longueur")
SUB = substituts(F, 300, rng)

def var4(P):
    q = as_complex(resample(P, N)); m = as_complex(resample(P * [-1, 1], N))
    return np.array([q, q[::-1], m, m[::-1]])
VF = var4(F); VS = [var4(s) for s in SUB]
LONG = [300, 450, 700, 1000, 1500, 2200, 3300, 5000, 7000, 10000, 15000]

def charger(fn):
    o = json.load(open(fn)); lignes = {"eau": [], "côte": [], "contour": []}
    for ob in o["objets"]:
        c = np.array(ob["coords"], float)
        if len(c) < 2: continue
        x, y = T.transform(c[:, 0], c[:, 1]); lignes[ob["type"]].append(np.c_[x, y])
    out = []
    for typ in ("eau", "côte"):
        if not lignes[typ]: continue
        m = linemerge(MultiLineString([LineString(l) for l in lignes[typ] if len(l) >= 2]))
        out += [(typ, np.array(g.coords)) for g in (m.geoms if hasattr(m, "geoms") else [m])]
    out += [("contour", l) for l in lignes["contour"]]
    return o, out

res = {}
for fn in sorted(os.listdir(DD)):
    if not fn.endswith(".json"): continue
    meta, lignes = charger(os.path.join(DD, fn))
    W, info = [], []
    for k, (typ, p) in enumerate(lignes):
        dd = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
        if dd[-1] < LONG[0]: continue
        for w in LONG:
            if w > dd[-1]: continue
            for s0 in np.arange(0, dd[-1] - w + 1e-6, w / 12):
                s = np.linspace(s0, s0 + w, N); W.append(np.c_[np.interp(s, dd, p[:, 0]), np.interp(s, dd, p[:, 1])]); info.append((typ, k, w, s0))
    if not W: print(meta["lieu"], "aucune ligne"); continue
    Wa = np.array(W); Wc = as_complex(Wa).astype(np.complex64)
    LIG = {k: (p, np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]) for k, (_, p) in enumerate(lignes)}
    def fen(P, dd, s0, w):
        S = s0[:, None] + w[:, None] * np.linspace(0, 1, N)[None, :]
        return np.stack([np.interp(S, dd, P[:, 0]), np.interp(S, dd, P[:, 1])], -1)
    def affine(V, i):
        """cadrage continu de la fenêtre i (début et longueur), trois grilles emboîtées : retrouve une copie exacte à 0,05 % près."""
        typ, k, w, s0 = info[i]; P, dd = LIG[k]; best = (9.0, s0, w)
        for fs, fw in ((1 / 12, 1.3), (1 / 48, 1.07), (1 / 200, 1.015)):
            A, B = np.meshgrid(best[1] + np.linspace(-fs, fs, 9) * best[2], best[2] * np.exp(np.linspace(-np.log(fw), np.log(fw), 9)))
            A, B = A.ravel(), B.ravel(); ok = (A >= 0) & (A + B <= dd[-1]); A, B = A[ok], B[ok]
            if not len(A): break
            Z = as_complex(fen(P, dd, A, B)); dlz = 1 - (np.abs(Z @ np.conj(V).T) ** 2).max(1); j = int(np.argmin(dlz))
            if dlz[j] < best[0]: best = (float(dlz[j]), A[j], B[j])
        return best[0], i, fen(P, dd, np.array([best[1]]), np.array([best[2]]))[0], best[2]
    def meilleur(V, K=100):
        dlc = 1 - (np.abs(Wc @ np.conj(V).T) ** 2).max(axis=1)
        return sorted((affine(V, i) for i in np.argsort(dlc)[:K]), key=lambda t: t[0])
    R = meilleur(VF)
    dl = np.array([r_[0] for r_ in R]); ib = 0
    sub = np.array([meilleur(v)[0][0] for v in VS[:150]])
    ic = 100 * np.mean(sub > dl[0])
    # détails : fourche et branche, pour les 5 meilleures fenêtres
    arbre = cKDTree(np.vstack([p for _, p in lignes]))
    details = []
    for rr in R[:5]:
        i = rr[1]; tgt = rr[2]; best = None
        for mir in (1, -1):
            for rev in (False, True):
                G = F * [mir, 1]; G = G[::-1] if rev else G
                g = resample(G, N); gc = g - g.mean(0); tc = tgt - tgt.mean(0)
                zg = gc[:, 0] + 1j * gc[:, 1]; zt = tc[:, 0] + 1j * tc[:, 1]
                coef = (np.conj(zg) * zt).sum() / (np.abs(zg) ** 2).sum()  # similitude complexe optimale
                err = np.abs(zt - coef * zg).mean()
                if best is None or err < best[0]: best = (err, coef, mir, g.mean(0), tgt.mean(0))
        err, coef, mir, cg, ct = best
        def place(pt):
            z = complex(pt[0] * mir - cg[0], pt[1] - cg[1]) * coef; return np.array([z.real + ct[0], z.imag + ct[1]])
        tol = 0.03 * abs(coef) * Lf
        fk, bt = place(FOURCHE), place(BOUT)
        # une ligne autre que la fenêtre passe-t-elle près du bout de la branche, et rejoint-elle la fourche ?
        typ, k, w, s0 = info[i]
        autres = np.vstack([p for j, (_, p) in enumerate(lignes) if j != k]) if len(lignes) > 1 else np.zeros((1, 2)) + 1e12
        da = cKDTree(autres)
        branche_ok = bool(da.query(bt)[0] <= tol and da.query(fk)[0] <= 2 * tol)
        # hasard pour ce critère : mêmes tests en des points tirés au hasard dans le cadre de la fenêtre
        lo_, hi_ = tgt.min(0), tgt.max(0); rp = rng.uniform(lo_, hi_, size=(300, 2)); rq = rng.uniform(lo_, hi_, size=(300, 2))
        p_branche = float(np.mean((da.query(rp)[0] <= tol) & (da.query(rq)[0] <= 2 * tol)))
        details.append(dict(disparite=float(rr[0]), ecart_pct=float(ecart_pct(rr[0])), type=typ, L_m=round(float(rr[3])), branche=branche_ok, p_branche_hasard=p_branche,
                            centre=[float(v) for v in Transformer.from_crs("EPSG:3035", "EPSG:4326", always_xy=True).transform(*tgt[N // 2])[::-1]]))
    res[meta["lieu"]] = dict(enigme=meta["enigme"], n_fenetres=len(W), km=float(sum(np.hypot(*np.diff(p, axis=0).T).sum() for _, p in lignes) / 1000),
                             disparite=float(dl[0]), ecart_pct=float(ecart_pct(dl[0])), ic=float(ic), substituts_mediane=float(np.median(sub)),
                             n_precis=int(np.sum(dl <= 2 * plancher)), meilleures=details, sub=sub.tolist())
    r = res[meta["lieu"]]
    print(f"{meta['lieu']:<18} {meta['enigme']:<7} {r['km']:>6.0f} km {len(W):>7} fen.  meilleur écart {r['ecart_pct']:.2f} % ({details[0]['type']}, {details[0]['L_m']} m)"
          f"  IC {ic:>3.0f}  fenêtres « précises » {r['n_precis']}  branche reproduite : {sum(x['branche'] for x in details)}/5 (hasard {np.mean([x['p_branche_hasard'] for x in details])*5:.1f}/5)", flush=True)
    res[meta["lieu"]]["_fen"] = R[0][2].tolist()

# synthèse sur la toile : meilleur IC de la vraie fissure contre le meilleur IC de chaque substitut
lieux = list(res)
S = np.array([res[l]["sub"] for l in lieux])                     # (lieux, substituts)
reel = np.array([res[l]["disparite"] for l in lieux])
ic_reel = 100 * np.mean(S > reel[:, None], axis=1)
ic_sub = np.array([[100 * np.mean(np.delete(S[i], k) > S[i, k]) for k in range(S.shape[1])] for i in range(len(lieux))])
p_glob = float(np.mean(ic_sub.max(axis=0) >= ic_reel.max()))
prec_reel = float(reel.min()); prec_sub = S.min(axis=0)
print(f"\nmeilleur IC sur {len(lieux)} lieux : {ic_reel.max():.0f} ({lieux[int(np.argmax(ic_reel))]}) ; un substitut fait au moins aussi bien dans {100*p_glob:.0f} % des cas")
print(f"meilleure précision de la fissure sur toute la toile : écart {ecart_pct(prec_reel):.2f} % ; substituts : médiane {ecart_pct(np.median(prec_sub)):.2f} %, "
      f"part au moins aussi précis {100*np.mean(prec_sub <= prec_reel):.0f} % ; plancher de mesure {ecart_pct(plancher):.2f} %")
for l in lieux: res[l].pop("sub")
json.dump(dict(plancher=plancher, plancher_pct=ecart_pct(plancher), p_global=p_glob, meilleure_precision_pct=ecart_pct(prec_reel),
               part_substituts_aussi_precis=float(np.mean(prec_sub <= prec_reel)), lieux=res), open(OUT, "w"), ensure_ascii=False, indent=1)

# figure : les 6 meilleurs lieux (par précision), fissure calée sur la meilleure fenêtre
ordre = sorted(lieux, key=lambda l: res[l]["disparite"])[:6]
fig, axs = plt.subplots(2, 4, figsize=(20, 10)); axs = axs.ravel()
for ax, l in zip(axs, ordre):
    tgt = np.array(res[l]["_fen"]); q = as_complex(tgt); best = None
    for v in VF:
        ip = (np.conj(v) * q).sum()
        if best is None or abs(ip) > abs(best[0]): best = (ip, v)
    ga = best[1] * best[0] / abs(best[0])
    ax.plot(q.real, q.imag, "b-", lw=2, label=f"{res[l]['meilleures'][0]['type']} ({res[l]['meilleures'][0]['L_m']} m)"); ax.plot(ga.real, ga.imag, "r-", lw=1, label="fissure calée")
    ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([]); ax.legend(fontsize=7)
    ax.set_title(f"{l} ({res[l]['enigme']}) : écart {res[l]['ecart_pct']:.2f} %, IC {res[l]['ic']:.0f}", fontsize=9)
ax = axs[6]
ax.barh(range(len(lieux)), [res[l]["ic"] for l in lieux], color="tab:blue"); ax.set_yticks(range(len(lieux))); ax.set_yticklabels(lieux, fontsize=7)
ax.axvline(50, ls=":", c="k"); ax.axvline(95, ls="--", c="tab:red"); ax.set_xlim(0, 100); ax.invert_yaxis(); ax.set_title("IC lieu par lieu (95 = remarquable)", fontsize=9)
ax = axs[7]
ax.hist(ecart_pct(prec_sub), bins=25, color="0.7", label="substituts : meilleure précision sur la toile")
ax.axvline(ecart_pct(prec_reel), c="tab:red", lw=2, label="fissure réelle"); ax.axvline(ecart_pct(plancher), c="k", ls="--", label="plancher de mesure")
ax.set_xlabel("écart RMS au meilleur accord (% de la longueur)"); ax.legend(fontsize=7)
fig.tight_layout(); fig.savefig(FIG, dpi=80); print("figure", FIG)
