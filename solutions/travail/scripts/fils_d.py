"""Figures des fils transversaux du groupe D (narrateur, préambule, deux chronologies).

Lit les photos de `Photos/` et écrit dans `solutions/images/fils/` (JPEG, 1 600 px au plus, qualité 85) :
- narrateur_judas_coup_mortel.jpg : le coup mortel et Judas en jaune, la gourde et les pains (enluminure 8) ;
- preambule_pommier_or.jpg : le pommier aux pommes d'or (enluminure 9) ;
- chronologies_cygnes_tour.jpg : les deux cygnes au pied de la tour sur sa motte (enluminure 9) ;
- chronologies_deux_sens.jpg : schéma des deux chronologies (Arthur dans l'ordre, Hugues à rebours).

Usage : python3 fils_d.py
"""
import io, pathlib
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

ROOT = pathlib.Path(__file__).resolve().parents[3]
PHOTOS = ROOT / "Photos"
OUT = ROOT / "solutions" / "images" / "fils"
OUT.mkdir(parents=True, exist_ok=True)
MAXW = 1600


def save_jpg(img, name):
    img = img.convert("RGB")
    if img.width > MAXW:
        img = img.resize((MAXW, round(img.height * MAXW / img.width)), Image.LANCZOS)
    img.save(OUT / name, "JPEG", quality=85, optimize=True)
    print(name, img.size)


def crop(photo, box, name):
    with Image.open(PHOTOS / photo) as im:
        save_jpg(im.crop(box), name)


# 1. Le coup mortel et Judas en jaune (enluminure 8, 2304 x 1670)
crop("enluminure_08_r4_droite_geant_trois_tetes_jupiter.jpg", (880, 560, 2300, 1660), "narrateur_judas_coup_mortel.jpg")
# 2. Le pommier aux pommes d'or (enluminure 9, 2242 x 1440)
crop("enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg", (1700, 240, 2200, 800), "preambule_pommier_or.jpg")
# 3. Les deux cygnes au pied de la tour sur sa motte (enluminure 9)
crop("enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg", (600, 390, 1760, 900), "chronologies_cygnes_tour.jpg")

# 4. Schéma des deux chronologies
INK, MUTED, LAPIS, GOLD, RED, GREEN, WASH, SOFT = "#1B2033", "#586078", "#2C47A0", "#9A6E12", "#B03A28", "#2F7D4F", "#E6EAF4", "#F1E3C2"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK})

fig, ax = plt.subplots(figsize=(12, 5.6))
ax.set_xlim(0.2, 14.3); ax.set_ylim(-3.1, 3.0); ax.axis("off")

# l'axe des douze énigmes
for n in range(1, 13):
    last = n == 12
    ax.add_patch(FancyBboxPatch((n - 0.36, -0.3), 0.72, 0.6, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=SOFT if last else WASH, ec=GOLD if last else MUTED, lw=1.8 if last else 1))
    ax.text(n, 0, str(n), ha="center", va="center", fontsize=12, fontweight="bold", color=GOLD if last else INK)
ax.text(0.45, 0, "énigme", ha="right", va="center", fontsize=9, color=MUTED)

# Arthur, dans l'ordre (au-dessus) ; étiquettes en quinconce
arthur = [(1, "l'épée\nforgée", 0.75), (3, "conçu à\nTintagel", 0.75), (4, "sacré", 1.35), (5, "la Table\nronde", 0.75),
          (9, "mort à\nCamlann", 0.75), (11, "l'ultime\ntraversée", 0.75), (12, "Avalon", 1.35)]
ax.add_patch(FancyArrowPatch((0.6, 2.25), (12.5, 2.25), arrowstyle="-|>", mutation_scale=18, color=GREEN, lw=2.2))
ax.text(0.6, 2.7, "Arthur, dans l'ordre : de l'épée forgée à Avalon", fontsize=11, fontweight="bold", color=GREEN, va="center")
for n, lab, y in arthur:
    ax.plot([n, n], [0.33, y - 0.05], color=GREEN, lw=1.2)
    ax.add_patch(Circle((n, 2.25), 0.11, fc=GREEN, ec=GREEN))
    ax.text(n, y, lab, ha="center", va="bottom", fontsize=9, color=INK, linespacing=1.15)

# Hugues, à rebours (en dessous) ; étiquettes en quinconce
hugues = [(2, "mort à Londres\n16 nov. 1200", -0.75), (4, "sacré à\nWestminster\n1186", -0.75), (6, "Cluny et\nCîteaux\n1199-1200", -0.75),
          (8, "Lincoln,\nla cathédrale", -0.75), (11, "la Grande-\nChartreuse", -1.45), (12, "né à Avalon\nvers 1140", -0.75)]
ax.add_patch(FancyArrowPatch((12.5, -2.45), (1.5, -2.45), arrowstyle="-|>", mutation_scale=18, color=LAPIS, lw=2.2))
ax.text(1.5, -2.9, "Saint Hugues d'Avalon, à rebours : de sa mort à sa naissance", fontsize=11, fontweight="bold", color=LAPIS, va="center")
for n, lab, y in hugues:
    ax.plot([n, n], [-0.33, y + 0.05], color=LAPIS, lw=1.2)
    ax.add_patch(Circle((n, -2.45), 0.11, fc=LAPIS, ec=LAPIS))
    ax.text(n, y, lab, ha="center", va="top", fontsize=9, color=INK, linespacing=1.15)

# l'entorse : le sacre de 1186 (4) vient avant le voyage de 1200 (6)
ax.annotate("", xy=(5.98, -2.45), xytext=(4.1, -2.45), arrowprops=dict(arrowstyle="-", color=RED, lw=5, alpha=0.35))
ax.text(5.0, -2.22, "entorse : 1186 avant 1200", ha="center", va="bottom", fontsize=8.5, color=RED, style="italic")

# Avalon, point de croisement
ax.add_patch(FancyBboxPatch((12.75, -1.0), 1.4, 2.0, boxstyle="round,pad=0.02,rounding_size=0.1", fc="white", ec=GOLD, lw=1.5))
ax.text(13.45, 0.45, "Avalon", ha="center", va="center", fontsize=11.5, fontweight="bold", color=GOLD)
ax.text(13.45, -0.2, "la fin d'Arthur,\nle début de Hugues :\n« Tout commence\net tout s'achève »", ha="center", va="center", fontsize=8.5, color=MUTED, linespacing=1.2)

buf = io.BytesIO()
fig.savefig(buf, format="png", dpi=150, bbox_inches="tight", facecolor="white")
plt.close(fig)
buf.seek(0)
with Image.open(buf) as im:
    save_jpg(im, "chronologies_deux_sens.jpg")
