"""Rose de l'Apocalypse de la Sainte-Chapelle annotée : 6 pétales autour du centre, puis 12 pétales (énigme 8).

Photo : Thomon, Wikimedia Commons (« Rose occidentale Sainte-Chapelle.jpg »), CC BY-SA 4.0.
Produit la grande image annotée et une vignette (points sans numéros) pour la figure de l'énigme 8.
Usage : uv run --with matplotlib --with pillow python annoter_rose_patmos.py <dossier images>
"""
import math, sys, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

OUT = pathlib.Path(sys.argv[1])
GOLD, RED = "#F2C14E", "#E8553F"
SRC = Image.open(OUT / "rose_sainte_chapelle_thomon.jpg")
cx, cy = 542, 337  # centre de l'oculus, en pixels du recadrage (60, 170)


def pos(deg, rx, ry_haut, ry_bas):
    a = math.radians(deg)
    ry = ry_haut if math.sin(a) > 0 else ry_bas  # la photo est prise d'en bas : le bas de la rose paraît plus grand
    return cx + rx * math.cos(a), cy - ry * math.sin(a)


INTERNES = [pos(90 - 60 * k, 165, 150, 140) for k in range(6)]  # 1er tour : 6 grands pétales, tous les 60° à partir du haut
EXTERNES = [pos(105 - 30 * k, 360, 235, 265) for k in range(12)]  # 2e tour : deux pétales au-dessus de chaque pétale du 1er tour

# Grande image : pétales numérotés et légende
X0, Y0, X1, Y1 = 60, 170, 1180, 905
fig, ax = plt.subplots(figsize=(8, 8 * (Y1 - Y0) / (X1 - X0)))
ax.imshow(SRC.crop((X0, Y0, X1, Y1))); ax.axis("off"); fig.subplots_adjust(0, 0, 1, 1)
for k, (x, y) in enumerate(INTERNES, 1):
    ax.text(x, y, str(k), ha="center", va="center", fontsize=13, fontweight="bold", color="black",
            bbox=dict(boxstyle="circle,pad=0.25", fc=GOLD, ec="black", lw=1.2))
for k, (x, y) in enumerate(EXTERNES, 1):
    ax.text(x, y, str(k), ha="center", va="center", fontsize=12, fontweight="bold", color="white",
            bbox=dict(boxstyle="circle,pad=0.25", fc=RED, ec="white", lw=1.2))
ax.text(15, 20, "1er tour : 6 pétales", color=GOLD, fontsize=13, fontweight="bold", va="top",
        bbox=dict(fc="black", alpha=0.6, ec="none"))
ax.text(15, 60, "2e tour : 12 pétales", color="white", fontsize=13, fontweight="bold", va="top",
        bbox=dict(fc=RED, alpha=0.85, ec="none"))
ax.text(15, 100, "6 + 12 = 18", color="white", fontsize=14, fontweight="bold", va="top",
        bbox=dict(fc="black", alpha=0.6, ec="none"))
fig.savefig(OUT / "rose_patmos_annotee.jpg", dpi=160, pil_kwargs={"quality": 88})
plt.close(fig)

# Vignette : la rose seule, gros points sans numéros, lisible à 4 cm de large
V0, W0, V1, W1 = 120, 185, 1075, 905  # en pixels de la photo source
fig, ax = plt.subplots(figsize=(3.2, 3.2 * (W1 - W0) / (V1 - V0)))
ax.imshow(SRC.crop((V0, W0, V1, W1))); ax.axis("off"); fig.subplots_adjust(0, 0, 1, 1)
dx, dy = X0 - V0, Y0 - W0
for (x, y) in INTERNES:
    ax.plot(x + dx, y + dy, "o", ms=11, mfc=GOLD, mec="black", mew=1.2)
for (x, y) in EXTERNES:
    ax.plot(x + dx, y + dy, "o", ms=10, mfc=RED, mec="white", mew=1.2)
fig.savefig(OUT / "rose_patmos_vignette.png", dpi=200)
print(OUT / "rose_patmos_annotee.jpg", OUT / "rose_patmos_vignette.png")
