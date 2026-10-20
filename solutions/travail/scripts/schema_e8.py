"""Schéma de l'énigme 8 pour 00_SOLUTION_FINALE.md : Lincoln, le calcul 666, Payns, puis Hugues d'Avalon.

Usage : uv run --with matplotlib python schema_e8.py <dossier images>
"""
import math, sys, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

OUT = pathlib.Path(sys.argv[1])
INK, MUTED, LAPIS, GOLD, RED, GREEN, WASH, SOFT = "#1B2033", "#586078", "#2C47A0", "#9A6E12", "#B03A28", "#2F7D4F", "#E6EAF4", "#F1E3C2"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK})

fig, ax = plt.subplots(figsize=(12, 6.4))
ax.set_xlim(0, 12); ax.set_ylim(0, 6.4); ax.axis("off")


def box(x, y, w, h, title, sub, ec, fc="white", tsize=11.0):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc=fc, ec=ec, lw=1.8))
    ax.text(x + w / 2, y + h - 0.22, title, ha="center", va="top", fontsize=tsize, fontweight="bold")
    if sub:
        ax.text(x + w / 2, y + h - 0.58, sub, ha="center", va="top", fontsize=8.6, color=MUTED, linespacing=1.3)


def arrow(a, b, c=GOLD, rad=0.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=15, color=c, lw=1.6, connectionstyle=f"arc3,rad={rad}"))


# Bandeaux : ce que donne l'image, ce que donne le texte
ax.text(0.1, 6.2, "DANS L'IMAGE", fontsize=9, color=LAPIS, fontweight="bold")
ax.text(0.1, 4.08, "DANS LE TEXTE", fontsize=9, color=RED, fontweight="bold")

# Ligne 1 : l'enluminure → Lincoln
box(0.1, 4.75, 3.4, 1.3, "Enluminure 12", "une tour en construction, deux yeux :\nrouge au nord (l'enfer), vert au sud", LAPIS)
arrow((3.55, 5.4), (4.25, 5.4), LAPIS)
box(4.3, 4.75, 3.9, 1.3, "Cathédrale de Lincoln", "plus haute tour du monde de 1311 à 1548 ;\nrosaces Dean's Eye et Bishop's Eye", LAPIS)

# Ligne 2 : deux nombres → 666 → distance
box(0.1, 1.2, 2.9, 2.75, "18 pétales", "« fleur de Patmos » : la rose\nde l'Apocalypse, Sainte-Chapelle", RED)
rose = plt.imread(OUT / "rose_patmos_vignette.png")
rh = 1.32; rw = rh * rose.shape[1] / rose.shape[0]
ax.imshow(rose, extent=(1.55 - rw / 2, 1.55 + rw / 2, 1.6, 1.6 + rh), zorder=3)
ax.text(1.55, 1.42, "6 pétales (or) + 12 (rouge)", ha="center", va="center", fontsize=8.6, color=MUTED)
box(0.1, 0.05, 2.9, 1.0, "37", "« le numéro 1 » : Tibère,\nen tête de Luc 3,1, mort en 37", RED)
ax.add_patch(Circle((3.75, 1.9), 0.5, fc=SOFT, ec=GOLD, lw=2))
ax.text(3.75, 1.98, "18 × 37", ha="center", va="center", fontsize=8.5, color=MUTED)
ax.text(3.75, 1.72, "666", ha="center", va="center", fontsize=13, fontweight="bold")
arrow((3.05, 2.55), (3.4, 2.2)); arrow((3.05, 0.6), (3.45, 1.52))
arrow((4.27, 1.9), (4.42, 1.9))
box(4.45, 1.05, 2.5, 1.7, "131,2 km", "« au carré, deux monstres » :\n666² = 443 556\n« mesure de pèlerin » :\npieds romains", RED)
arrow((6.98, 1.9), (7.16, 1.9))

# Mini-carte : île de la Cité → cap 112° → Payns
mx, my, mw, mh = 7.2, 0.4, 2.4, 3.0
ax.add_patch(FancyBboxPatch((mx, my), mw, mh, boxstyle="round,pad=0.02,rounding_size=0.08", fc=WASH, ec=RED, lw=1.8))
lat0 = 48.3
def proj(lat, lon):
    return mx + 0.25 + (lon - 2.2) * math.cos(math.radians(lat0)) * 0.95, my + 0.55 + (lat - 48.15) * 0.95 * 1.0 * 1.0 / 0.53
pts = {"Île de la Cité": (48.8554, 2.3450), "Payns": (48.3830, 3.9750), "Troyes": (48.2973, 4.0744)}
cx, cy = proj(*pts["Île de la Cité"]); px, py = proj(48.3918, 3.9891)
ax.plot([cx, px], [cy, py], color=RED, lw=2)
ax.plot(cx, cy, "o", color=INK, ms=6); ax.text(cx + 0.05, cy + 0.12, "île de la Cité", fontsize=8.5, ha="left")
ax.plot(px, py, "o", color=RED, ms=8); ax.text(px - 0.12, py - 0.06, "Payns", fontsize=10, fontweight="bold", ha="right", va="top", color=RED)
tx, ty = proj(*pts["Troyes"]); ax.plot(tx, ty, "o", color=MUTED, ms=4); ax.text(tx + 0.08, ty, "Troyes", fontsize=7.5, color=MUTED, ha="left", va="center")
ax.text(mx + mw / 2, my + mh - 0.2, "vers Jérusalem (cap 112°)", ha="center", va="top", fontsize=8.6, color=MUTED)
ax.text(mx + mw / 2, my + 0.12, "arrivée à 1,4 km du musée\nHugues-de-Payns", ha="center", va="bottom", fontsize=8, color=MUTED, linespacing=1.2)
arrow((9.65, 1.9), (10.0, 1.9))
box(10.05, 1.2, 1.85, 1.4, "Hugues", "de Payns,\nfondateur des\nTempliers", RED, tsize=12)

# Concaténation : Hugues + Lincoln → Hugues d'Avalon
arrow((8.25, 5.4), (9.5, 5.4), LAPIS)
arrow((10.97, 2.65), (10.97, 4.4), RED)
box(9.55, 4.45, 2.4, 1.85, "Hugues d'Avalon", "Hugues + Lincoln =\nsaint Hugues de Lincoln,\nné au donjon d'Avalon\n(Isère)", GOLD, fc=SOFT, tsize=11.5)
ax.plot(10.75, 4.65, marker="*", ms=16, color=GOLD)

save = OUT / "schema_e8_hugues_avalon.png"
fig.savefig(save, dpi=200, bbox_inches="tight", facecolor="white")
print(save)
