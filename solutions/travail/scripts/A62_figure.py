"""A62 — figure : la position du plateau lue comme une partie (menaces de moulin, cases clés, moulin double bleu)."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = os.path.dirname(HERE)
# photo lue dans le dépôt principal (lecture seule) ; repli sur la copie du worktree
CANDS = [os.path.join(TRAVAIL, '..', '..', 'Photos', 'non_recadrees', 'enluminure_07_r4_gauche_moulin_harold_1066.jpg'),
         '/Users/nbrown/code/personnal/exkalibur_fable/Photos/non_recadrees/enluminure_07_r4_gauche_moulin_harold_1066.jpg']
SRC = next(p for p in CANDS if os.path.exists(p))
OUT = os.path.join(TRAVAIL, 'A62_plateau_partie.png')

PATER = 'PATERNOSTERQUIESINCAELIS'
OX, OY = 320, 486          # mêmes centres d'intersections qu'A53 (a53_annot.py)
PIX = {
    (0, 0): (90, 95), (3, 0): (570, 95), (6, 0): (1050, 140),
    (1, 1): (265, 245), (3, 1): (565, 255), (5, 1): (895, 262),
    (2, 2): (443, 445), (3, 2): (565, 452), (4, 2): (710, 425),
    (0, 3): (108, 550), (1, 3): (268, 550), (2, 3): (445, 555), (4, 3): (680, 575), (5, 3): (880, 575), (6, 3): (1030, 575),
    (2, 4): (445, 685), (3, 4): (565, 688), (4, 4): (685, 688),
    (1, 5): (265, 815), (3, 5): (560, 825), (5, 5): (873, 835),
    (0, 6): (110, 968), (3, 6): (557, 985), (6, 6): (1020, 1005),
}
PIX = {k: (x + OX, y + OY) for k, (x, y) in PIX.items()}
LECT = sorted(PIX, key=lambda p: (p[1], p[0]))
NUM = {p: i + 1 for i, p in enumerate(LECT)}
LET = {p: PATER[i] for i, p in enumerate(LECT)}

try:
    F = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 30)
    Fs = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 24)
    Fb = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 38)
except OSError:
    F = Fs = Fb = ImageFont.load_default()
ROUGE, BLEU, NOIR, VERT = (210, 20, 20), (20, 60, 220), (0, 0, 0), (0, 140, 60)


def main():
    im = Image.open(SRC).convert('RGB')
    x0, y0, x1, y1 = 300, 470, 1600, 1560
    crop = im.crop((x0, y0, x1, y1))
    W = crop.width + 900
    can = Image.new('RGB', (W, max(crop.height + 110, 1300)), 'white')
    can.paste(crop, (0, 110))
    d = ImageDraw.Draw(can)

    def P(p):
        return PIX[p][0] - x0, PIX[p][1] - y0 + 110

    d.text((20, 15), "A62 — la position lue comme une partie de jeu du moulin", fill=NOIR, font=Fb)
    d.text((20, 62), "Traits pleins : deux pions + une case vide sur une ligne (menace de moulin). Cercles : cases clés.",
           fill=(60, 60, 60), font=Fs)
    for ligne, c in (([(1, 1), (3, 1), (5, 1)], BLEU), ([(5, 1), (5, 3), (5, 5)], BLEU),
                     ([(0, 6), (3, 6), (6, 6)], ROUGE), ([(3, 4), (3, 5), (3, 6)], ROUGE)):
        d.line([P(ligne[0]), P(ligne[2])], fill=c, width=9)
    for p, c, t in (((5, 1), BLEU, 'n°6 N : double moulin bleu'), ((3, 4), ROUGE, 'n°17 I'), ((6, 6), ROUGE, 'n°24 S')):
        x, y = P(p)
        d.ellipse([x - 38, y - 38, x + 38, y + 38], outline=c, width=7)
        d.rectangle([x + 40, y - 18, x + 40 + 14 * len(t), y + 16], fill='white')
        d.text((x + 44, y - 16), t, fill=c, font=Fs)
    # moulin à bascule du jeu parfait (phase de déplacement, trait aux bleus)
    a, b = P((3, 0)), P((3, 1))
    d.line([(a[0] + 55, a[1]), (b[0] + 55, b[1])], fill=VERT, width=6)
    d.polygon([(a[0] + 45, a[1] + 12), (a[0] + 65, a[1] + 12), (a[0] + 55, a[1] - 6)], fill=VERT)
    d.polygon([(b[0] + 45, b[1] - 12), (b[0] + 65, b[1] - 12), (b[0] + 55, b[1] + 6)], fill=VERT)
    d.text((a[0] + 70, (a[1] + b[1]) // 2 - 14), 'bascule', fill=VERT, font=Fs)

    X, Y = crop.width + 30, 130
    lignes = [
        ("Constat (« observe la partie »)", NOIR, F),
        ("• aucun moulin formé ; 7 rouges, 7 bleus, 10 vides", NOIR, Fs),
        ("• bleus : la case n°6 (N) ferme DEUX moulins", BLEU, Fs),
        ("  d'un coup (E-R-N et N-I-E)", BLEU, Fs),
        ("• rouges : deux menaces, n°17 (I) et n°24 (S)", ROUGE, Fs),
        ("  (I-A-I et L-I-S)", ROUGE, Fs),
        ("• chaque camp a donc un moulin imparable", NOIR, Fs),
        ("  au coup suivant (40 % des positions au hasard)", NOIR, Fs),
        ("", NOIR, Fs),
        ("Jeu parfait (profondeur 9 demi-coups)", NOIR, F),
        ("• jetons T et 5 = pions en main : partie égale", NOIR, Fs),
        ("• jetons = pions déjà pris (déplacement) :", NOIR, Fs),
        ("  trait aux bleus, gain forcé des bleus par", BLEU, Fs),
        ("  14 -> 6 puis bascule 5 <-> 2 (P-A-T / E-R-N)", BLEU, Fs),
        ("• trait aux rouges : avantage bleu (1 pion)", NOIR, Fs),
        ("", NOIR, Fs),
        ("Lettres", NOIR, F),
        ("• bleus P T E R T I E, + T = TRIPETTE", BLEU, Fs),
        ("• vides N O S E Q E S I N S : Q sans U, illisible", (90, 90, 90), Fs),
        ("• aucun dieu, lieu ni nom ciblé au-dessus du bruit", NOIR, Fs),
        ("  (21 ordres sur 84 donnent un nom ; 18 attendus)", NOIR, Fs),
        ("• BERNARD, HUGUES, PAYNS, TEMPLE : impossibles", NOIR, Fs),
        ("  (ni B, D, H, G, Y ni M dans le Pater)", NOIR, Fs),
    ]
    for t, c, f in lignes:
        d.text((X, Y), t, fill=c, font=f)
        Y += 44 if f is F else 36
    can.save(OUT)
    print('écrit', OUT)


if __name__ == '__main__':
    main()
