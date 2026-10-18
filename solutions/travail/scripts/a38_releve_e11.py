"""A38 — relevé coté de l'enluminure 11 (pierres, enseignes, chiffres, bras de la croix).

Usage : uv run --with pillow --with numpy python -I solutions/travail/scripts/a38_releve_e11.py
Sortie : solutions/travail/A38_enluminure11_releve.png + impression des gisements image.

Les coordonnées sont celles de Photos/enluminure_11_zoom_00_vue_complete.jpg (2560x1920),
relevées à la loupe (grille 100 px). Gisement image : 0° = haut de l'image, sens horaire.
"""
import math
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Users/nbrown/code/personnal/exkalibur_fable"
SRC = f"{ROOT}/Photos/enluminure_11_zoom_00_vue_complete.jpg"
OUT = f"{ROOT}/solutions/travail/A38_enluminure11_releve.png"

# Croisement des quatre bras du chemin de pierres (centre de la "rose")
CENTER = (1460, 700)

# Extrémités des bras et pierres R (nom, x, y)
ARMS = {
    "bras haut (vers dragon/croix)": (1660, 230),
    "bras droit": (2170, 1050),
    "bras bas": (1230, 1300),
    "bras gauche": (830, 800),
}
R_STONES = {"R haut": (1500, 600), "R gauche": (1300, 720), "R droit (bout)": (2170, 1050), "R bas (bout)": (1230, 1300)}

# Huit pierres isolées : (étiquette, x, y, couleur)
STONES = [
    ("3 (roche sombre, près du château)", 1000, 340, "white"),
    ("coeur + D (roche d'or sous la patte du dragon)", 1100, 450, "red"),
    ("trèfle + C (roche d'or, droite)", 2050, 550, "lime"),
    ("? (roche grise, droite)", 2250, 850, "white"),
    ("1 (roche orange, bas droite)", 2200, 1400, "white"),
    ("carreau (roche blanche, bas centre-droit)", 1850, 1400, "orange"),
    ("pique (roche blanche, gauche)", 900, 1150, "cyan"),
    ("5 (roche orange, gauche)", 900, 1000, "white"),
]
OTHER = {
    "ermite (livre rouge)": (560, 900),
    "dragon blanc 3 têtes": (1400, 300),
    "château noir": (780, 240),
    "trois croix": (1850, 130),
    "souche": (1950, 1050),
    "chiffre 3 (texte)": (954, 237),
    "chiffre 5 (texte)": (870, 940),
    "chiffre 1 (texte)": (2260, 1270),
    "chiffre ? (texte)": (2330, 860),
}


def bearing(p):
    dx, dy = p[0] - CENTER[0], p[1] - CENTER[1]
    return (math.degrees(math.atan2(dx, -dy)) + 360) % 360


def main():
    im = Image.open(SRC).convert("RGB")
    d = ImageDraw.Draw(im)
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 34)
        small = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 26)
    except Exception:
        font = small = ImageFont.load_default()

    # bras
    print("Gisements image (0° = haut, horaire) depuis le centre", CENTER)
    for name, p in ARMS.items():
        d.line([CENTER, p], fill="yellow", width=5)
        b = bearing(p)
        d.text((p[0] + 8, p[1] - 30), f"{name.split(' ')[1]} {b:.0f}°", fill="yellow", font=small)
        print(f"  {name:32s} {b:6.1f}°")
    d.ellipse([CENTER[0] - 14, CENTER[1] - 14, CENTER[0] + 14, CENTER[1] + 14], fill="yellow")
    for name, p in R_STONES.items():
        d.ellipse([p[0] - 18, p[1] - 18, p[0] + 18, p[1] + 18], outline="yellow", width=4)

    arms_b = sorted(bearing(p) for p in ARMS.values())
    sectors = []
    for i in range(4):
        a0, a1 = arms_b[i], arms_b[(i + 1) % 4]
        sectors.append((a0, a1 if a1 > a0 else a1 + 360))

    print("Pierres isolées :")
    for lab, x, y, col in STONES:
        d.ellipse([x - 40, y - 40, x + 40, y + 40], outline=col, width=5)
        b = bearing(x, y) if False else bearing((x, y))
        sec = [i for i, (a0, a1) in enumerate(sectors) if a0 <= b < a1 or a0 <= b + 360 < a1][0]
        d.text((x - 40, y + 44), f"{lab.split(' ')[0]} {b:.0f}°", fill=col, font=font)
        print(f"  {lab:48s} gisement {b:6.1f}°  secteur {sec} [{sectors[sec][0]:.0f}°–{sectors[sec][1] % 360:.0f}°]")
    for name, p in OTHER.items():
        d.text((p[0], p[1]), name, fill="white", font=small)

    # cartouche
    txt = [
        "A38 — relevé enluminure 11 (gisements image, 0° = haut)",
        "Croix : 4 bras, pierres R ; 8 pierres isolées en 4 secteurs :",
        "N : 3 + coeur(D) | E : trèfle(C) + ? | S : 1 + carreau | O : pique + 5",
    ]
    y0 = 1500
    d.rectangle([20, y0 - 10, 1500, y0 + 44 * len(txt) + 10], fill=(0, 0, 0))
    for i, t in enumerate(txt):
        d.text((30, y0 + 44 * i), t, fill="white", font=font)
    im = im.resize((1600, 1200), Image.LANCZOS)
    im.save(OUT)
    print("écrit", OUT)


if __name__ == "__main__":
    main()
