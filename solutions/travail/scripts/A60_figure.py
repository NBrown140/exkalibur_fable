"""A60 — figure : rayons tirés de l'épée depuis la tour, carrefours éligibles, ruisseaux, candidats."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import A60_commun as C
J, H, B, th, tb = C.charge(); O = C.TOUR; xo, yo = C.l93(*O)
for j in J: j["d"], j["az"] = C.polar(j["lat"], j["lon"], O)
E = C.eligibles(J, vis=False)
gam = (O[1] - 3.0) * math.sin(math.radians(46.519943))
fig, ax = plt.subplots(figsize=(10, 10))
Hs = H[::2] - [xo, yo]; ax.scatter(Hs[:, 0], Hs[:, 1], s=0.3, c="#5aa0d8", label="ruisseaux (BD TOPO)")
Bs = B[::3] - [xo, yo]; ax.scatter(Bs[:, 0], Bs[:, 1], s=0.2, c="#bbbbbb", label="bâtiments")
ax.scatter([j["x"] - xo for j in J], [j["y"] - yo for j in J], s=2, c="#999999", label="carrefours (tous)")
ax.scatter([j["x"] - xo for j in E], [j["y"] - yo for j in E], s=18, c="k", label="carrefours éligibles (ruisseau ≤ 80 m, bâti ≥ 150 m)")
for n, (la, lo) in C.CAND.items():
    x, y = C.l93(la, lo); ax.annotate(n, (x - xo, y - yo), fontsize=9, color="darkgreen", weight="bold"); ax.plot(x - xo, y - yo, "o", mfc="none", mec="darkgreen", ms=9)
R = {"lame E1 352,9° / 172,9°": ((352.88, 172.88), "tab:red"), "garde E1 84,6° / 264,6°": ((84.59, 264.59), "tab:orange"),
     "garde E7 74° / 254°": ((74.05, 254.05), "tab:brown"), "ultime traversée prolongée 70°": ((69.98,), "tab:purple"),
     "pommeau N-E-S-O et intercardinaux": ((0, 45, 90, 135, 180, 225, 270, 315), "tab:gray"),
     "épée peinte 174° / 354°": ((174, 354), "magenta"), "ombres de l'épée-gnomon 305,5° / 79°": ((305.5, 79), "gold"),
     "référence 00 : soleil 3e heure 125,5°": ((125.5,), "tab:blue")}
for lb, (azs, col) in R.items():
    for i, az in enumerate(azs):
        a = math.radians(az - gam); ax.plot([0, 2600 * math.sin(a)], [0, 2600 * math.cos(a)], color=col, lw=1.4 if col != "tab:blue" else 2.2,
                                          ls="--" if col == "tab:blue" else "-", label=lb if i == 0 else None, alpha=0.85)
th_ = np.linspace(0, 2 * np.pi, 400)
for r in (300, 1000, 2000, 2600): ax.plot(r * np.sin(th_), r * np.cos(th_), color="#dddddd", lw=0.6)
ax.plot(0, 0, "*", ms=16, c="crimson"); ax.annotate("tour d'Avalon", (40, 40), fontsize=9, color="crimson")
ax.set_xlim(-2800, 2800); ax.set_ylim(-2800, 2800); ax.set_aspect("equal"); ax.set_xlabel("est (m)"); ax.set_ylabel("nord (m)")
ax.set_title("A60 — directions tirées de l'épée depuis la tour d'Avalon (cercles 0,3 / 1 / 2 / 2,6 km)")
ax.legend(loc="lower left", fontsize=7.5, framealpha=0.9)
out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "A60_rayons_epee.png")
fig.savefig(out, dpi=130, bbox_inches="tight"); print(out)
