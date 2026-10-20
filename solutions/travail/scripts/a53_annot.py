"""A53 — image annotée du plateau de l'enluminure 7 : relevé, ordre de lecture, lettres du Pater, CLAIRVAUX."""
import os
from PIL import Image, ImageDraw, ImageFont

from a53_plateau import RELEVE, ORDRES, PATER, ILLUSTRES

ROOT = os.path.join(os.path.dirname(__file__), '..', '..', '..')
SRC = os.path.join(ROOT, 'Photos', 'non_recadrees', 'enluminure_07_r4_gauche_moulin_harold_1066.jpg')
OUT = os.path.join(ROOT, 'solutions', 'travail', 'A53_plateau_releve.png')

# Centre de chaque intersection en pixels de la photo originale (2560 x 1920), relevés au zoom.
OX, OY = 320, 486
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
JETON_5 = (1440, 896)
JETON_T = (1485, 1382)
DIX = (885, 1050)

try:
    F = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 30)
    Fs = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 22)
    Fb = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 40)
    Fm = ImageFont.truetype('/System/Library/Fonts/Menlo.ttc', 30)
except OSError:
    F = Fs = Fb = Fm = ImageFont.load_default()

ROUGE, BLEU, GRIS = (200, 20, 20), (20, 50, 190), (90, 90, 90)


def main():
    im = Image.open(SRC).convert('RGB')
    x0, y0, x1, y1 = 300, 470, 1600, 1560
    crop = im.crop((x0, y0, x1, y1))
    W = crop.width + 860
    canvas = Image.new('RGB', (W, max(crop.height + 120, 1420)), 'white')
    canvas.paste(crop, (0, 120))
    d = ImageDraw.Draw(canvas)
    d.text((20, 15), "A53 — plateau de l'enluminure 7 : relevé et lecture du Pater en lignes (gauche à droite, de haut en bas)",
           fill='black', font=Fb)
    d.text((20, 70), "Chaque intersection : n° d'ordre de lecture et lettre de PATER NOSTER QUI ES IN CAELIS posée dessus. "
           "Cadre rouge = pion rouge, bleu = pion bleu, gris = vide.", fill=(40, 40, 40), font=Fs)

    order = ORDRES['lignes G→D, haut→bas']
    for i, p in enumerate(order):
        cx, cy = PIX[p][0] - x0, PIX[p][1] - y0 + 120
        etat = RELEVE[p]
        col = ROUGE if etat == 'R' else BLEU if etat == 'B' else GRIS
        lab = f'{i + 1}·{PATER[i]}'
        bx, by = cx + 22, cy - 62
        tw = d.textlength(lab, font=F)
        d.rectangle([bx - 6, by - 4, bx + tw + 6, by + 36], fill='white', outline=col, width=4)
        d.text((bx, by), lab, fill=col, font=F)
        d.line([(cx, cy), (bx - 6, by + 36)], fill=col, width=2)
        if p in ILLUSTRES:
            tw2 = d.textlength(ILLUSTRES[p], font=Fs)
            d.rectangle([bx - 6, by + 40, bx + tw2 + 6, by + 68], fill='white')
            d.text((bx, by + 42), ILLUSTRES[p], fill=col, font=Fs)

    for (px, py), lab, col, (dx, dy) in ((JETON_5, '5 = V', ROUGE, (60, -100)), (JETON_T, 'T (jeton bleu)', BLEU, (-200, 85)),
                                         (DIX, '10 = X', (0, 0, 0), (117, 132))):
        cx, cy = px - x0, py - y0 + 120
        d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], outline=col, width=5)
        d.rectangle([cx + dx, cy + dy, cx + dx + d.textlength(lab, font=F) + 12, cy + dy + 40], fill='white', outline=col, width=3)
        d.text((cx + dx + 6, cy + dy + 2), lab, fill=col, font=F)

    # panneau de droite
    X = crop.width + 30
    y = 140
    rows = {}
    for p in RELEVE:
        rows.setdefault(p[1], []).append(p)
    lab = dict(zip(order, PATER))
    num = {p: i + 1 for i, p in enumerate(order)}
    d.text((X, y), 'Grille 7×7 (lettres du Pater)', fill='black', font=F)
    y += 50
    for r in range(7):
        x = X
        for c in range(7):
            p = (c, r)
            if p in RELEVE:
                col = ROUGE if RELEVE[p] == 'R' else BLEU if RELEVE[p] == 'B' else GRIS
                d.rectangle([x, y, x + 90, y + 56], outline=col, width=4,
                            fill=(255, 225, 225) if RELEVE[p] == 'R' else (225, 232, 255) if RELEVE[p] == 'B' else 'white')
                d.text((x + 8, y + 4), lab[p], fill=col, font=Fb)
                d.text((x + 50, y + 28), str(num[p]), fill=col, font=Fs)
            elif (c, r) == (3, 3):
                d.text((x + 18, y + 6), '10', fill='black', font=Fb)
            x += 104
        y += 66
    y += 20
    g = {'R': '', 'B': '', '.': ''}
    for p in order:
        g[RELEVE[p]] += lab[p]
    lines = [
        ('PATER NOSTER QUI ES IN CAELIS = 24 lettres', 'black', F),
        ('« Commencera le Père, et finiront les cieux »', (60, 60, 60), Fs),
        ('', 'black', F),
        (f'Rouges (ordre de lecture) : {" ".join(g["R"])}', ROUGE, F),
        ('+ jeton rouge « 5 » = V', ROUGE, F),
        ('+ « 10 » central = X', 'black', F),
        ('= A A C I L R U V X', ROUGE, Fm),
        ('= CLAIRVAUX (anagramme exacte)', ROUGE, Fb),
        ('', 'black', F),
        (f'Bleus : {" ".join(g["B"])}  (+ jeton T)', BLEU, F),
        ('aucun lieu, quelle que soit la lettre du jeton', BLEU, Fs),
        (f'Vides : {" ".join(g["."])}', GRIS, F),
        ('Q sans U : inutilisable', GRIS, Fs),
        ('', 'black', F),
        ('Hasard : 6 / C(24,7) = 1,7·10⁻⁵ pour cet ordre ;', 'black', Fs),
        ('≈ 0,14 % sur les 84 ordres × graphies testés.', 'black', Fs),
    ]
    for t, col, f in lines:
        d.text((X, y), t, fill=col, font=f)
        y += 48 if f in (Fb,) else 40
    canvas.save(OUT)
    print('écrit', OUT, canvas.size)


if __name__ == '__main__':
    main()
