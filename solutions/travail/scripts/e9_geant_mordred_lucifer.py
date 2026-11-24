"""Énigme 9 — le combat de l'enluminure 8, la mort d'Arthur et de Mordred, et le Lucifer à trois visages de Dante.

Trois panneaux de même hauteur : le géant et le chevalier qui se frappent l'un l'autre, Judas à droite (enluminure 8) ;
Arthur et Mordred à Camlann (N. C. Wyeth, 1922, domaine public) ; Lucifer broyant Judas au chant XXXIV de l'Enfer
(Codex Altonensis, XIVe siècle, domaine public).

Écrit images/e9_geant_mordred_lucifer.jpg.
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
    (os.path.join(IMG, 'enluminures', 'enluminure_08_r4_droite_geant_trois_tetes_jupiter.jpg'), (615, 585, 1215, 1150),
     "Enluminure 8 (texte 9)", "le géant et le roi se frappent l'un l'autre"),
    (os.path.join(IMG, 'mordred', 'arthur_mordred_wyeth_1922_pd.jpg'), (0, 1040, 1590, 1978),
     "Arthur et Mordred (N. C. Wyeth, 1922)", "Camlann : chacun porte à l'autre un coup mortel"),
    (os.path.join(IMG, 'dante', 'lucifer_trois_visages_codex_altonensis_f48r_pd.jpg'), (20, 0, 1200, 1170),
     "Dante, Enfer XXXIV (Codex Altonensis, XIVe s.)", "Lucifer à trois visages broie Judas, Brutus et Cassius"),
]
CREDITS = ("N. C. Wyeth, The Boy's King Arthur, 1922, p. 306 ; Codex Altonensis, folio 48r, Bibliotheca Gymnasii "
           "Altonani (Hambourg) ; domaine public (Wikimedia Commons).")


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
    sortie = os.path.join(IMG, 'e9_geant_mordred_lucifer.jpg')
    out.save(sortie, quality=88)
    print('écrit', sortie, out.size)


if __name__ == '__main__':
    main()
