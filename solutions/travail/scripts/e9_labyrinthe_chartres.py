"""Énigme 9 — le labyrinthe de la lettrine N et celui de la nef de Chartres.

Deux panneaux de même hauteur : la lettrine, recadrée sur la photo du texte 9, et le pavement de Chartres vu
depuis l'ouest (photo de Wikimedia Commons, crédit en pied d'image).

Écrit images/e9_labyrinthe_chartres.jpg.
"""
import os
from PIL import Image, ImageDraw, ImageFont

FONT = '/System/Library/Fonts/Supplemental/Arial.ttf'
FONTB = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'


def F(s, b=False):
    return ImageFont.truetype(FONTB if b else FONT, s)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
IMG = os.path.join(ROOT, 'solutions', 'images')
H = 640
PANNEAUX = [
    (os.path.join(IMG, 'textes', 'indice_09_texte_noli_me_tangere.jpg'), (28, 72, 608, 645),
     "Lettrine 9 : le N", "un tambour en relief, l'entrée en bas, le centre creux"),
    (os.path.join(IMG, 'photos_chartres', 'chartres_labyrinthe_ouest_patrick_compiegne_ccbysa20.jpg'),
     (0, 0, 1920, 1396),
     "Chartres, le labyrinthe de la nef (vers 1200)", "pavement plat, onze circuits, entrée à l'ouest"),
]
CREDITS = "Photo : Patrick from Compiègne, CC BY-SA 2.0 (Wikimedia Commons)."


def main():
    ims = []
    for chemin, boite, titre, sous in PANNEAUX:
        im = Image.open(chemin).convert('RGB').crop(boite)
        im = im.resize((round(im.width * H / im.height), H), Image.Resampling.LANCZOS)
        ims.append((im, titre, sous))
    marge, haut, bas = 24, 92, 56
    W = sum(i.width for i, _, _ in ims) + marge * (len(ims) + 1)
    out = Image.new('RGB', (W, H + haut + bas), 'white')
    d = ImageDraw.Draw(out)
    x = marge
    for im, titre, sous in ims:
        out.paste(im, (x, haut))
        d.text((x, 12), titre, fill='black', font=F(28, True))
        d.text((x, 50), sous, fill=(70, 70, 70), font=F(24))
        x += im.width + marge
    d.text((marge, haut + H + 14), CREDITS, fill=(90, 90, 90), font=F(20))
    sortie = os.path.join(IMG, 'e9_labyrinthe_chartres.jpg')
    out.save(sortie, quality=88)
    print('écrit', sortie, out.size)


if __name__ == '__main__':
    main()
