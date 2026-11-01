"""Figures du groupe A des fils transversaux de 00_Intro (titres, planètes et couleurs, SATOR, Roman de la Rose).

Lit les photos de Photos/ et écrit dans solutions/images/fils/ (<= 1 600 px, qualité 85).
Usage : python3 solutions/travail/scripts/fils_a.py
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[3]
PHOTOS = ROOT / "Photos"
OUT = ROOT / "solutions" / "images" / "fils"
OUT.mkdir(parents=True, exist_ok=True)


def crop(name, box):
    return Image.open(PHOTOS / name).crop(box)


def save(im, name, max_w=1600):
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    im.convert("RGB").save(OUT / name, quality=85)
    print(name, im.size)


def font(size):
    for p in ("/System/Library/Fonts/Helvetica.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf"):
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            pass
    return ImageFont.load_default()


# 1. Le carré SATOR de l'enluminure 3 (en bas à gauche de l'image).
sator = crop("enluminure_03_r2_gauche_biche_pont_grille.jpg", (110, 970, 700, 1517))
save(sator, "sator_carre_enl3.jpg", max_w=900)

# 2. Les astres peints sur la planche : enl. 1, 3, 8, 10, 12.
astres = [
    ("enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg", (560, 260, 1000, 720), "Enl. 1 (texte 1) : disque rouge"),
    ("enluminure_03_r2_gauche_biche_pont_grille.jpg", (400, 80, 840, 560), "Enl. 3 (texte 3) : « lune bleue »"),
    ("enluminure_08_r4_droite_geant_trois_tetes_jupiter.jpg", (170, 90, 610, 520), "Enl. 8 (texte 9) : Jupiter"),
    ("enluminure_10_r5_droite_cheval_blanc_soleil_menhirs.jpg", (1110, 60, 1750, 700), "Enl. 10 (texte 5) : soleil d'or"),
    ("enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg", (300, 0, 1000, 420), "Enl. 12 (texte 8) : ciel rouge"),
]
H = 330
tiles = []
for name, box, label in astres:
    im = crop(name, box)
    im = im.resize((round(im.width * H / im.height), H), Image.LANCZOS)
    tiles.append((im, label))
gap, pad, lab = 8, 8, 34
W = sum(t.width for t, _ in tiles) + gap * (len(tiles) - 1) + 2 * pad
canvas = Image.new("RGB", (W, H + lab + 2 * pad), "white")
d = ImageDraw.Draw(canvas)
f = font(17)
x = pad
for im, label in tiles:
    canvas.paste(im, (x, pad))
    tw = d.textlength(label, font=f)
    d.text((x + (im.width - tw) / 2, pad + H + 8), label, fill="black", font=f)
    x += im.width + gap
save(canvas, "astres_peints.jpg")
