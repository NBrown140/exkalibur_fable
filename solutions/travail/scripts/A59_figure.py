"""A59 - Figures : (1) la garde d'E4 décalquée en Brocéliande ; (2) les quatre poses sur la carte.

Usage : uv run --with geographiclib --with matplotlib python A59_figure.py
Axes en coordonnées Mercator (longitude, ordonnée de Mercator), comme sur l'écran MyMaps.
"""
import math
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from A59_garde_poses import (P, BROC, SC, RN, LO, T, S, W, LE, MO, VA, UR, SP, AV,
                             merc, unmerc, inv, direct, rhumb_direct, mcap, gc_inter)

OUT = os.path.join(os.path.dirname(__file__), "..")


def xy(p):
    x, y = merc(p)
    return math.degrees(x), math.degrees(y)


def gc_pts(a, b, d0, d1, n=200):
    _, az, _ = inv(a, b)
    return [direct(a, az, d0 + (d1 - d0) * i / n)[0] for i in range(n + 1)]


# translation écran Westminster -> Sainte-Chapelle
xs, ys = merc(W)
xd, yd = merc(SC)
tr = lambda p: unmerc((merc(p)[0] + xd - xs, merc(p)[1] + yd - ys))
Tp, Sp = tr(T), tr(S)
_, az_rn, _ = inv(SC, RN)
E_sph = direct(SC, az_rn, 336.4)[0]
E_scr = direct(SC, az_rn, 355.4)[0]
X7 = gc_inter(SC, RN, VA, UR, RN)

# ---------- figure 1 : Brocéliande ----------
fig, ax = plt.subplots(figsize=(9, 6.5))
line = gc_pts(SC, RN, 320, 372)
ax.plot(*zip(*[xy(p) for p in line]), color="purple", lw=2, label="nouvelle garde (Sainte-Chapelle → Rennes → Lorient)")
blade = gc_pts(VA, UR, 945, 985)
ax.plot(*zip(*[xy(p) for p in blade]), color="red", ls="--", lw=1.2, label="lame de l'énigme 1")
short = {"Val sans Retour (Siège de Merlin)": None, "Fontaine de Jouvence": None,
         "Tréhorenteuc, église du Graal": None, "Hotié de Viviane": None, "Jardin aux Moines": None}
for k, v in BROC.items():
    ax.plot(*xy(v), "o", color="darkgreen", ms=4)
    if k in short:
        continue
    lab = "Val sans Retour" if k.startswith("Val sans") else k
    ax.annotate(lab, xy(v), fontsize=7, xytext=(4, 3), textcoords="offset points", color="darkgreen")
marks = [(E_sph, "336,4 km au sol (longueur sphère du chemin royal)", "s", "orange"),
         (E_scr, "355,4 km (même longueur à l'écran)", "D", "blue"),
         (Tp, "Tintagel décalqué (Westminster ↦ Sainte-Chapelle)", "*", "black"),
         (X7, "croisement avec la lame", "x", "red")]
for p, lab, m, c in marks:
    ax.plot(*xy(p), m, color=c, ms=11 if m == "*" else 8, label=lab)
ax.set_xlim(-2.45, -1.9)
ax.set_ylim(54.76, 55.02)
ax.set_xlabel("longitude (°)")
ax.set_ylabel("ordonnée de Mercator (°)")
ax.set_title("A59 — Le chemin royal reporté depuis la Sainte-Chapelle finit en Brocéliande")
ax.legend(fontsize=7, loc="upper right")
ax.set_aspect("equal")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "A59_broceliande.png"), dpi=150)

# ---------- figure 2 : les poses ----------
fig, ax = plt.subplots(figsize=(8, 9))
segs = [((LE, MO), "E1 garde León → Montségur (87,1°)", "goldenrod"),
        ((T, W), "E4 chemin royal Tintagel → Westminster (74,05°)", "green"),
        ((SC, Tp), "E7 garde d'E4 décalquée depuis la Sainte-Chapelle", "purple"),
        ((SP, AV), "E11 Saint-Palais → tour d'Avalon (67,4° écran ; 65,0° géod.)", "black")]
for (a, b), lab, c in segs:
    d = inv(a, b)[0]
    ax.plot(*zip(*[xy(p) for p in gc_pts(a, b, 0, d)]), color=c, lw=2.5, label=lab)
ax.plot(*zip(*[xy(p) for p in gc_pts(VA, UR, -50, 2010)]), color="red", ls="--", lw=1, label="lame (Valence → Urquhart)")
ax.plot(*zip(*[xy(p) for p in gc_pts(SC, RN, 355, 445)]), color="purple", lw=1, ls=":")
for k in ["Sainte-Chapelle", "Rennes", "Lorient", "Saint-Palais", "Avalon", "León", "Montségur", "Tintagel", "Westminster"]:
    ax.plot(*xy(P[k]), "k.", ms=4)
    ax.annotate(k, xy(P[k]), fontsize=7, xytext=(3, 3), textcoords="offset points")
ax.set_aspect("equal")
ax.grid(alpha=0.3)
ax.legend(fontsize=7, loc="lower right")
ax.set_title("A59 — Les quatre poses de la garde (écran Mercator)")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "A59_quatre_poses.png"), dpi=130)
print("ok")
