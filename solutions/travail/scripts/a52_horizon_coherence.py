"""A52 — indice de cohérence de la fissure avec la ligne d'horizon du chemin de rempart sur 360° (a52_horizon360.py).
La fissure est « couchée » : son écart à la corde devient une hauteur d'horizon. Deux façons de la dérouler :
le long de la corde (comme un profil) ou le long du tracé (abscisse curviligne). Fenêtres d'azimut de 15° à 360°,
départ tous les degrés, deux sens, signe libre (fissure retournée ou vue par l'autre face). Ressemblance = corrélation |r|.
IC = part des 300 fissures de substitution dont la meilleure corrélation avec l'horizon est moins bonne.
Usage : python -I a52_horizon_coherence.py <svg> <horizon360.json> <horizon_A50.json> <sortie.json> <figure.png>"""
import sys, json
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from a52_commun import fissure, resample, substituts
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

SVG, H360, H50, OUT, FIG = sys.argv[1:6]
rng = np.random.default_rng(52)
F = fissure(SVG)["principal"] * np.array([1, -1])
SUB = substituts(F, 300, rng)
H = json.load(open(H360))["horizon"]
az = np.arange(360); el = np.array([H[str(a)][0] for a in az])
# contrôle : accord avec le profil d'A50 (90-164°, pas de 2°)
h50 = json.load(open(H50))["horizon"]
d50 = [el[int(a)] - v[0] for a, v in h50.items()]
print(f"écart au profil A50 sur 90-164° : moyen {np.mean(d50):+.2f}°, max {np.max(np.abs(d50)):.2f}°")
N = 64
def prof_corde(P):
    Q = resample(P, 400); u = (Q[-1] - Q[0]) / np.hypot(*(Q[-1] - Q[0]))
    s = (Q - Q[0]) @ u; d = u[0] * (Q - Q[0])[:, 1] - u[1] * (Q - Q[0])[:, 0]; o = np.argsort(s)
    return np.interp(np.linspace(s.min(), s.max(), N), s[o], d[o])
def prof_trace(P):
    Q = resample(P, N); u = (Q[-1] - Q[0]) / np.hypot(*(Q[-1] - Q[0]))
    return u[0] * (Q - Q[0])[:, 1] - u[1] * (Q - Q[0])[:, 0]
def z(v): v = v - v.mean(); s = v.std(); return v / s if s > 1e-12 else v * 0

LARG = [15, 20, 30, 45, 60, 90, 120, 180, 240, 300, 360]
Wz, meta = [], []
ee = np.r_[el, el]
for w in LARG:
    for a0 in range(360 if w < 360 else 1):
        x = np.linspace(a0, a0 + w, N); Wz.append(z(np.interp(x, np.arange(720), ee))); meta.append((a0, w))
Wz = np.array(Wz)
def meilleur(P):
    best = (-1, None)
    for nom, pr in (("corde", prof_corde(P)), ("tracé", prof_trace(P))):
        for rev in (False, True):
            p = z(pr[::-1] if rev else pr); r = np.abs(Wz @ p) / N; i = int(np.argmax(r))
            if r[i] > best[0]: best = (float(r[i]), (meta[i], nom, rev, float(np.sign(Wz[i] @ p))))
    return best
br, binfo = meilleur(F)
sb = np.array([meilleur(s)[0] for s in SUB])
ic = 100 * np.mean(sb < br)
# même chose restreinte aux fenêtres qui contiennent le lever du soleil d'hiver vu du rempart (101-147°)
lev = np.array([(a0 <= 101 and a0 + w >= 147) or (a0 + w - 360 >= 147) for a0, w in meta])
def meilleur_lev(P):
    b = -1
    for pr in (prof_corde(P), prof_trace(P)):
        for rev in (False, True):
            p = z(pr[::-1] if rev else pr); b = max(b, float(np.max(np.abs(Wz[lev] @ p) / N)))
    return b
brl = meilleur_lev(F); sbl = np.array([meilleur_lev(s) for s in SUB]); icl = 100 * np.mean(sbl < brl)
(a0, w), nom, rev, sg = binfo
print(f"{len(Wz)} fenêtres d'horizon ; meilleure corrélation fissure {br:.3f} ({a0}-{a0 + w}°, déroulée {"le long de la corde" if nom == "corde" else "le long du tracé"}) ;"
      f" substituts médiane {np.median(sb):.3f} ; IC {ic:.0f}")
print(f"fenêtres contenant le secteur des levers 101-147° : fissure {brl:.3f} ; substituts médiane {np.median(sbl):.3f} ; IC {icl:.0f}")
json.dump(dict(r=br, fenetre=[a0, w], deroulement=nom, inverse=rev, ic=ic, substituts_mediane=float(np.median(sb)),
               r_levers=brl, ic_levers=icl, ecart_A50_moyen=float(np.mean(d50))), open(OUT, "w"), ensure_ascii=False, indent=1)

fig, axs = plt.subplots(2, 1, figsize=(15, 8), gridspec_kw=dict(height_ratios=[2, 1]))
ax = axs[0]
ax.plot(az, el, "b-", lw=1.8, label="horizon du chemin de rempart (EU-DEM 25 m)")
x = np.linspace(a0, a0 + w, N) % 360
pr = (prof_corde(F) if nom == "corde" else prof_trace(F)); pr = pr[::-1] if rev else pr; pr = z(pr) * sg
seg = np.interp(np.linspace(a0, a0 + w, N), np.arange(720), ee); pr = pr * seg.std() + seg.mean()
ax.plot(x, pr, "r.", ms=4, label=f"fissure couchée, meilleur calage (r = {br:.2f})")
ax.axvspan(101, 147, color="gold", alpha=0.25, label="levers du soleil, équinoxe → Noël (A50)")
for t, a in (("N", 0), ("E", 90), ("S", 180), ("O", 270)): ax.text(a, el.max() + 0.5, t, ha="center", weight="bold")
ax.set_xlim(0, 359); ax.set_xlabel("azimut (°)"); ax.set_ylabel("hauteur de l'horizon (°)"); ax.legend(fontsize=8, loc="lower left")
ax.set_title("Horizon vu du chemin de rempart (45,42977 N, 6,03118 E) et meilleure position de la fissure", fontsize=11)
ax = axs[1]
ax.hist(sb, bins=30, color="0.7", label="300 fissures de substitution"); ax.axvline(br, color="tab:red", lw=2, label=f"fissure réelle (IC {ic:.0f})")
ax.set_xlabel("meilleure corrélation |r| avec l'horizon (360°)"); ax.legend(fontsize=8)
fig.tight_layout(); fig.savefig(FIG, dpi=85); print("figure", FIG)
