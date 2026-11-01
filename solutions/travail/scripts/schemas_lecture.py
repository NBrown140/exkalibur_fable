"""Schémas pédagogiques (dont les trois chemins vers Avalon de 11_consummatum_est.md) : zoom des échelles, trois chemins vers Avalon, heures de la parabole.

Usage : uv run --with matplotlib python schemas_lecture.py <dossier images>
"""
import math, sys, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, FancyArrowPatch, Rectangle

OUT = pathlib.Path(sys.argv[1])
INK, MUTED, LAPIS, GOLD, RED, GREEN, WASH, SOFT = "#1B2033", "#586078", "#2C47A0", "#9A6E12", "#B03A28", "#2F7D4F", "#E6EAF4", "#F1E3C2"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK})


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# 1. Le zoom : cinq échelles successives
fig, ax = plt.subplots(figsize=(11, 3.4))
ax.set_xlim(0, 11); ax.set_ylim(-1.55, 1.35); ax.set_aspect("equal"); ax.axis("off")
stages = [
    (1.0, 0.95, "L'Europe", "~ 3 000 km", "énigmes 1 à 11 :\ntracés sur la carte"),
    (3.55, 0.68, "Une tour", "Avalon", "arrivée de l'énigme 11"),
    (5.8, 0.58, "Un vallon", "~ 2 km", "vu du rempart,\nle matin"),
    (7.8, 0.45, "Clairière", "~ 100 m", "carrefour\nde chemins"),
    (9.65, 0.2, "", "", "roche, souche,\n8 pas : ~ 1 m"),
]
for i, (x, r, t, s, cap) in enumerate(stages):
    last = i == len(stages) - 1
    ax.add_patch(Circle((x, 0.2), r, fc=SOFT if last else WASH, ec=RED if last else LAPIS, lw=2))
    if t:
        ax.text(x, 0.28, t, ha="center", va="center", fontsize=12 if r > 0.6 else 10, fontweight="bold")
        ax.text(x, 0.02, s, ha="center", va="center", fontsize=9, color=MUTED)
    else:
        ax.plot([x - 0.09, x + 0.09], [0.11, 0.29], color=RED, lw=2.5); ax.plot([x - 0.09, x + 0.09], [0.29, 0.11], color=RED, lw=2.5)
    ax.text(x, -1.05, cap, ha="center", va="center", fontsize=10, color=MUTED)
    if i < len(stages) - 1:
        nx, nr = stages[i + 1][0], stages[i + 1][1]
        ax.add_patch(FancyArrowPatch((x + r + 0.08, 0.2), (nx - nr - 0.08, 0.2), arrowstyle="-|>", mutation_scale=16, color=GOLD, lw=1.6))
ax.text(5.5, 1.3, "Chaque étape divise la zone de recherche par dix à cent", ha="center", fontsize=12, fontweight="bold")
save(fig, "schema_zoom_echelles.png")

# 2. Trois chemins vers la tour d'Avalon
fig, ax = plt.subplots(figsize=(11, 4.4))
ax.set_xlim(0, 11); ax.set_ylim(0, 4.4); ax.axis("off")
paths = [
    (3.6, "1 · Énigme 9 : par le narrateur", "Bayard, né « auprès d'ung chasteau royal\ndict Avalon » (Champier, 1525)", GREEN),
    (2.2, "2 · Énigme 8 : par un nom", "Hugues de Payns + Lincoln =\nsaint Hugues d'Avalon, né dans ce donjon", LAPIS),
    (0.8, "3 · Énigme 11 : par la géométrie", "Saint-Palais, 193,1 km × π, cap 65° :\nchâteau Bayard, puis la tour", RED),
]
tx, ty = 8.6, 2.2
for y, title, sub, c in paths:
    ax.add_patch(FancyBboxPatch((0.1, y - 0.55), 4.6, 1.1, boxstyle="round,pad=0.02,rounding_size=0.08", fc="white", ec=c, lw=1.8))
    ax.text(0.3, y + 0.25, title, fontsize=11.5, fontweight="bold", va="center")
    ax.text(0.3, y - 0.18, sub, fontsize=9.5, color=MUTED, va="center", linespacing=1.3)
    ax.add_patch(FancyArrowPatch((4.75, y), (tx - 0.42, ty + (y - ty) * 0.12), connectionstyle="arc3,rad=%.2f" % (-0.18 if y > ty else (0.18 if y < ty else 0)), arrowstyle="-|>", mutation_scale=18, color=c, lw=2.2))
ax.add_patch(Circle((tx, ty), 0.38, fc=SOFT, ec=GOLD, lw=2))
ax.plot(tx, ty, marker="*", ms=26, color=GOLD)
ax.text(tx, ty - 0.68, "Tour d'Avalon", ha="center", fontsize=13, fontweight="bold")
ax.text(tx, ty - 1.02, "Saint-Maximin (Isère)\n45.4291 N, 6.0308 E", ha="center", fontsize=9, color=MUTED, va="top")
save(fig, "schema_trois_chemins_avalon.png")

# 3. Les heures de la parabole vues du rempart (équinoxe)
fig, ax = plt.subplots(figsize=(9, 6.6))
ax.set_aspect("equal"); ax.axis("off")
def p(az, d):
    t = math.radians(az); return d * math.sin(t), d * math.cos(t)
R = 1007
ax.add_patch(Circle((0, 0), R, fill=False, ec=MUTED, ls=(0, (3, 4)), lw=1.2))
ax.add_patch(Circle((0, 0), 1068, fill=False, ec="#C9CED9", lw=10, alpha=0.5))
for az, lab, ha in [(125.5, "3e heure (9 h)\nazimut 125,5°", "left"), (259, "11e heure (17 h)\nazimut 259°", "right")]:
    x, y = p(az, 1550); ax.plot([0, x], [0, y], color=GOLD, lw=2.5)
    ax.plot(x, y, "o", ms=16, color=GOLD); ax.text(x + (60 if ha == "left" else -60), y - 120, lab, ha=ha, va="top", fontsize=10, fontweight="bold")
x, y = p(90, 1500); ax.annotate("", (x, y), (0, 0), arrowprops=dict(arrowstyle="-|>", color=GOLD, ls="--", lw=1.4))
ax.text(x, y + 60, "plein est : lever du soleil à l'équinoxe", ha="right", va="bottom", fontsize=9, color=GOLD)
a, b = p(125.5, R), p(259, R)
ax.plot([a[0], b[0]], [a[1], b[1]], color=GREEN, lw=2, ls=(0, (6, 3)))
ax.plot(*a, "o", color=GREEN, ms=8); ax.plot(*b, "o", color=GREEN, ms=8)
mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
ax.text(mx, my - 70, "10 stades = 1 850 m", color=GREEN, ha="center", va="top", fontsize=10.5, rotation=math.degrees(math.atan2(a[1] - b[1], a[0] - b[0])))
k = p(126.8, 1062); ax.plot(*k, "o", mfc="none", mec=LAPIS, mew=2.5, ms=14)
ax.text(k[0] - 110, k[1] - 90, "K1\n1 062 m, cap 126,8°", color=LAPIS, fontsize=10.5, fontweight="bold", va="top", ha="right")
bx = p(245, 1150); ax.plot(*bx, "o", color=INK, ms=7); ax.text(bx[0], bx[1] - 90, "château Bayard", ha="center", va="top", fontsize=9.5)
ax.add_patch(Rectangle((-55, -55), 110, 110, color=INK)); ax.text(0, 110, "rempart", ha="center", fontsize=11, fontweight="bold")
ax.text(780, 870, "anneau ≈ 1 000-1 070 m", fontsize=9, color=MUTED)
ax.annotate("N", (-1500, 1000), (-1500, 700), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.5), ha="center", fontsize=11)
ax.plot([-1550, -1050], [500, 500], color=INK, lw=2); ax.text(-1300, 430, "500 m", ha="center", va="top", fontsize=9)
ax.set_xlim(-1750, 1700); ax.set_ylim(-1300, 1100)
save(fig, "schema_parabole_heures.png")
print("ok")
