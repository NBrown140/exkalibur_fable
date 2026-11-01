"""Schéma de l'énigme 5 pour 05_lux_in_tenebris.md : les deux décodages (Table de Winchester → STANENGES, décimales de π → CARNAC).

Usage : uv run --with matplotlib python schema_e5.py <dossier images>
"""
import sys, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = pathlib.Path(sys.argv[1])
INK, MUTED, LAPIS, GOLD, RED, WASH, SOFT = "#1B2033", "#586078", "#2C47A0", "#9A6E12", "#B03A28", "#E6EAF4", "#F1E3C2"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK})

W, H = 12, 5.2
fig, ax = plt.subplots(figsize=(W, H))
ax.set_xlim(0, W); ax.set_ylim(0, H); ax.set_aspect("equal"); ax.axis("off")


def panel(x, w, title, sub, ec):
    ax.add_patch(FancyBboxPatch((x, 0.05), w, H - 0.15, boxstyle="round,pad=0.02,rounding_size=0.08", fc="white", ec=ec, lw=1.8))
    ax.text(x + w / 2, H - 0.3, title, ha="center", va="top", fontsize=12, fontweight="bold")
    ax.text(x + w / 2, H - 0.68, sub, ha="center", va="top", fontsize=8.8, color=MUTED)


# Panneau 1 : la Table de Winchester
panel(0.1, 5.75, "6.4 - 2.9 - 1.2 … : la Table de Winchester", "chevalier n° . lettre n° ; Galaad = 1, à la droite du roi", LAPIS)
rows = [("6.4", "TRYSTRAM", 4), ("2.9", "LAUNCELOT DEULAKE", 9), ("1.2", "GALAHALLT", 2), ("5.4", "LYONELL", 4),
        ("23.7", "ALYNORE", 7), ("14.9", "BORS DE GANYS", 9), ("1.1", "GALAHALLT", 1), ("24.6", "MORDREDE", 6), ("9.7", "BLUBRYS", 7)]
y0 = H - 1.2
for i, (code, name, k) in enumerate(rows):
    y = y0 - i * 0.39
    ax.text(0.35, y, code, fontsize=9.5, fontweight="bold", color=LAPIS, va="center", family="DejaVu Sans Mono")
    # le nom avec la k-ième lettre (sans compter les espaces) mise en évidence
    x = 1.05; n = 0
    for ch in name:
        if ch != " ":
            n += 1
        hit = ch != " " and n == k
        ax.text(x, y, ch, fontsize=9.5, va="center", family="DejaVu Sans Mono", fontweight="bold" if hit else "normal",
                color="white" if hit else MUTED,
                bbox=dict(boxstyle="square,pad=0.08", fc=LAPIS, ec="none") if hit else None)
        x += 0.15
    letter = [c for c in name if c != " "][k - 1]
    ax.text(4.55, y, "→", fontsize=10, va="center", color=MUTED)
    ax.text(4.9, y, letter, fontsize=11, fontweight="bold", va="center", color=LAPIS)
ax.text(2.98, 0.32, "STANENGES : le nom médiéval de Stonehenge", ha="center", fontsize=10, fontweight="bold", color=LAPIS)

# Panneau 2 : les décimales de π
x2 = 6.15
panel(x2, 5.75, "9 - 1 - 7x9 - 1&2 - 3 - C : les décimales de π", "« à la décimale près » + « eurêka » ; A = 1, B = 2…", RED)
dec = "1415926535"
ax.text(x2 + 0.35, H - 1.25, "π = 3,", fontsize=12, va="center", fontweight="bold")
for i, d in enumerate(dec[:9]):
    xx = x2 + 1.35 + i * 0.42
    ax.text(xx, H - 1.25, d, fontsize=12, va="center", ha="center", fontweight="bold")
    ax.text(xx, H - 1.62, f"d{i + 1}", fontsize=7.5, va="center", ha="center", color=MUTED)
rows = [("9", "d9 = 3", "C"), ("1", "d1 = 1", "A"), ("7x9", "d7 × d9 = 6 × 3 = 18", "R"), ("1&2", "d1 d2 = « 14 »", "N"),
        ("3", "d3 = 1", "A"), ("C", "en clair", "C")]
for i, (code, calc, letter) in enumerate(rows):
    y = H - 2.1 - i * 0.4
    ax.text(x2 + 0.35, y, code, fontsize=9.5, fontweight="bold", color=RED, va="center", family="DejaVu Sans Mono")
    ax.text(x2 + 1.25, y, calc, fontsize=9.5, va="center", color=MUTED)
    ax.text(x2 + 4.55, y, "→", fontsize=10, va="center", color=MUTED)
    ax.text(x2 + 4.9, y, letter, fontsize=11, fontweight="bold", va="center", color=RED)
ax.text(x2 + 2.88, 0.32, "CARNAC", ha="center", fontsize=10, fontweight="bold", color=RED)

fig.savefig(OUT / "schema_e5_decodages.png", dpi=200, bbox_inches="tight", facecolor="white")
print(OUT / "schema_e5_decodages.png")
