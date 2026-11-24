"""Énigme 8 — la tour aux deux yeux de l'enluminure 12 et les deux rosaces de la cathédrale de Lincoln.

Trois panneaux de même hauteur : la tour peinte (œil rouge, œil vert), la rose nord (Dean's Eye) et la rose
sud (Bishop's Eye), chacune sous la tour centrale. Photos de Wikimedia Commons, crédits en pied d'image.

Écrit images/e8_lincoln_deux_yeux.jpg.
"""
import os
from PIL import Image, ImageDraw, ImageFont

FONT = '/System/Library/Fonts/Supplemental/Arial.ttf'
FONTB = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'


def F(s, b=False):
    return ImageFont.truetype(FONTB if b else FONT, s)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
IMG = os.path.join(ROOT, 'solutions', 'images')
H = 700
PANNEAUX = [
    (os.path.join(IMG, 'enluminures', 'enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg'), (300, 225, 690, 690),
     "Enluminure 12", "la tour en chantier, l'œil rouge et l'œil vert"),
    (os.path.join(IMG, 'photos_lincoln', 'lincoln_deans_eye_nord_julesjenny_ccby20.jpg'), (0, 0, 960, 1554),
     "Lincoln, rose nord : Dean's Eye", "vers le diable (le Styx)"),
    (os.path.join(IMG, 'photos_lincoln', 'lincoln_bishops_eye_sud_croft_ccbysa20.jpg'), (0, 0, 426, 640),
     "Lincoln, rose sud : Bishop's Eye", "vers le Saint-Esprit (Saint-Pierre)"),
]
CREDITS = ("Photos : rose nord, Jules & Jenny, CC BY 2.0 ; rose sud et tour centrale, Richard Croft, CC BY-SA 2.0 "
           "(Wikimedia Commons).")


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
    sortie = os.path.join(IMG, 'e8_lincoln_deux_yeux.jpg')
    out.save(sortie, quality=88)
    print('écrit', sortie, out.size)


if __name__ == '__main__':
    main()
