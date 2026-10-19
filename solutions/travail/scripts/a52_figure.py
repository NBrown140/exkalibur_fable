"""A52 — figure des essais de forme (A52_essais_formes.png) : fissure réelle contre fissures de substitution pour la carte
du jeu, la BD TOPO et l'itinéraire LiDAR de K1, et superposition de la fissure sur l'itinéraire de K1 (meilleur calage).
Usage : python -I a52_figure.py <svg> <carte.json> <bdtopo.json> <lidar.json> <sortie.png>"""
import sys, json
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from a52_commun import fissure, resample, as_complex

SVG, CJ, BJ, LJ, OUT = sys.argv[1:6]
C, B, L = (json.load(open(f)) for f in (CJ, BJ, LJ))
fig, axs = plt.subplots(1, 4, figsize=(19, 4.8))
def hist(ax, sub, reel, titre, p):
    ax.hist(sub, bins=30, color="0.7", label="300 fissures de substitution")
    ax.axvline(reel, color="tab:red", lw=2, label=f"fissure réelle ({reel:.4f})")
    ax.set_title(f"{titre}\npart des substituts au moins aussi bons : {p:.0%}", fontsize=10)
    ax.set_xlabel("meilleure disparité Procrustes (0 = forme identique)"); ax.legend(fontsize=8)
hist(axs[0], np.array(C["substituts"])[:, 0], C["reel_libre"], f"côtes et frontières de la carte du jeu\n({C['fenetres']} fenêtres de 40 à 700 km)", C["p_libre"])
hist(axs[1], np.array(B["substituts"])[:, 0], B["reel"][0], f"ruisseaux et chemins autour d'Avalon\n({B['fenetres']} fenêtres de 150 m à 2,7 km)", B["p"][0])
nom = "K1 cascade"
hist(axs[2], L["substituts"][nom], L["candidats"][nom + " cap90"][0], "itinéraire d'E12 depuis K1 (LiDAR)\nK1 -> lit -> cascade -> 10 N -> 10 E -> 8 E", L["p_substituts"][nom])
# superposition fissure / itinéraire K1 au meilleur calage (similitude, miroir et sens admis)
P = np.array(L["chemins"][nom]); q = as_complex(resample(P, 120))
F = fissure(SVG)["principal"] * np.array([1, -1]); best = None
for m in (1, -1):
    for rev in (False, True):
        G = F * np.array([m, 1]); G = G[::-1] if rev else G
        g = as_complex(resample(G, 120)); ip = (np.conj(g) * q).sum()
        if best is None or abs(ip) > abs(best[0]): best = (ip, g)
ip, g = best; ga = g * ip / abs(ip)
ax = axs[3]
ax.plot(q.real, q.imag, "b-", lw=2, label="itinéraire K1 (nord en haut)"); ax.plot(q.real[0], q.imag[0], "bo")
ax.plot(ga.real, ga.imag, "r-", lw=1.2, label="fissure, meilleur calage")
ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([]); ax.legend(fontsize=8, loc="lower left")
ax.set_title(f"K1 : disparité {L['candidats'][nom + ' cap90'][0]:.3f}\n(médiane des itinéraires tirés au hasard {L['temoin1_mediane']:.3f})", fontsize=10)
fig.tight_layout(); fig.savefig(OUT, dpi=90)
print("figure", OUT)
