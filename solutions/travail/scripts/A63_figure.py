#!/usr/bin/env python3
"""A63 — Figure : alphabets placés sur un cercle et sur un rapporteur, avec les deux
caps cibles de l'énigme 11 (64,97° géodésique, 67,41° écran Mercator).

Usage : python3 -I A63_figure.py <sortie.png>
"""
import math
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
GR = "αβγδεζηθικλμνξοπρστυφχψω"
GEO, SCR = 64.97, 67.41


def pol(r, az):
    a = math.radians(90 - az)          # cap : 0° = haut, sens horaire
    return r * math.cos(a), r * math.sin(a)


fig, axes = plt.subplots(1, 2, figsize=(13, 6.6))

# ---------------- cercle : latin 26 (anneau extérieur) et grec 24 (anneau intérieur)
ax = axes[0]
for ring, alpha, r0, r1 in (("latin 26", A26, 0.78, 1.0), ("grec 24", GR, 0.52, 0.76)):
    N = len(alpha)
    for k in range(N):
        az0 = k * 360 / N
        x0, y0 = pol(r0, az0)
        x1, y1 = pol(r1, az0)
        ax.plot([x0, x1], [y0, y1], color="0.6", lw=0.6)
        xm, ym = pol((r0 + r1) / 2, az0 + 180 / N)
        hl = (alpha[k] in "Eε")
        ax.text(xm, ym, alpha[k], ha="center", va="center", fontsize=9,
                color="#b03030" if hl else "0.15", weight="bold" if hl else "normal")
    for r in (r0, r1):
        ax.add_patch(plt.Circle((0, 0), r, fill=False, color="0.6", lw=0.6))
for az, col, lab in ((GEO, "#1f5fa8", "64,97° (géodésique)"), (SCR, "#d08000", "67,41° (écran)")):
    x, y = pol(1.12, az)
    ax.plot([0, x], [0, y], color=col, lw=1.6)
    ax.text(*pol(1.2, az), lab, color=col, fontsize=9, ha="left",
            va="bottom" if az < 66 else "top")
ax.text(0, -1.3, "Les deux caps tombent dans le 5e secteur (E / ε) de tous les alphabets.\n"
        "Centre du 5e secteur sur 24 : 67,5° (cap écran) ; sur 26 : 62,3°.",
        ha="center", fontsize=9)
ax.set_title("Lettre au centre d'un secteur (nord = 0°, sens horaire)", fontsize=11)
ax.set_xlim(-1.45, 1.45); ax.set_ylim(-1.45, 1.4); ax.set_aspect("equal"); ax.axis("off")

# ---------------- rapporteur : latin 26, A à 0°, Z à 180°
ax = axes[1]
N = 26
for k, c in enumerate(A26):
    az = k * 180 / (N - 1)
    x0, y0 = pol(0.92, az)
    x1, y1 = pol(1.0, az)
    ax.plot([x0, x1], [y0, y1], color="0.4", lw=0.8)
    hl = c == "J"
    ax.text(*pol(1.08, az), c, ha="center", va="center", fontsize=9,
            color="#b03030" if hl else "0.15", weight="bold" if hl else "normal")
th = [i for i in range(0, 181)]
ax.plot([pol(1.0, t)[0] for t in th], [pol(1.0, t)[1] for t in th], color="0.4", lw=0.8)
ax.plot([0, 0], [-1.0, 1.0], color="0.4", lw=0.8)
for az, col in ((GEO, "#1f5fa8"), (SCR, "#d08000")):
    x, y = pol(0.9, az)
    ax.plot([0, x], [0, y], color=col, lw=1.6)
ax.text(0.15, -1.3, "Rapporteur à 25 intervalles de 7,2° : J (10e lettre) = 64,8°, à 0,17° du cap géodésique.\n"
        "Aucun candidat désigné d'avance ne commence par J.", ha="left", fontsize=9)
ax.set_title("Lettre sur un rapporteur (A = 0°, Z = 180°)", fontsize=11)
ax.set_xlim(-0.3, 1.45); ax.set_ylim(-1.45, 1.4); ax.set_aspect("equal"); ax.axis("off")

fig.suptitle("A63 — Une lettre convertie en degrés : où tombent 65° et 67,4° ?", fontsize=12)
fig.tight_layout()
fig.savefig(sys.argv[1], dpi=130)
print("écrit", sys.argv[1])
