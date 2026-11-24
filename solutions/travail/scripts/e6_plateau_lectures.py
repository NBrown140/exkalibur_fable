"""Énigme 6 — les deux lectures du plateau de l'enluminure 7.

- Rouges : PATER NOSTER QUI ES IN CAELIS en ordre de lecture ; rouges + « 5 » (V) + « 10 » (X) = CLAIRVAUX.
- Bleus : les trois pions dessinés sont trois Preux (Alexandre, Joyeuse de Charlemagne, David) dont les
  initiales A, C, D tombent sur les cases 1, 3, 4 : on pose l'alphabet en ordre de lecture ;
  bleus + jeton « T » + « 10 » (X) = N.-D. CITEAUX.

Écrit images/e6_plateau_clairvaux.jpg et images/e6_plateau_citeaux.jpg.
"""
import os
from PIL import Image, ImageDraw

from a53_plateau import RELEVE, ORDRES, PATER
from a53_annot import PIX, JETON_5, JETON_T, DIX, F, Fs, Fb, Fm, ROUGE, BLEU, GRIS, ROOT

SRC = os.path.join(ROOT, 'Photos', 'non_recadrees', 'enluminure_07_r4_gauche_moulin_harold_1066.jpg')
IMG = os.path.join(ROOT, 'solutions', 'images')
ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWX'
PREUX = {(0, 0): 'Alexandre, le nœud gordien', (6, 0): 'Joyeuse, épée de Charlemagne', (1, 1): 'David et Goliath'}


def dessiner(texte, camp, titre, sous_titre, lignes, sortie):
    im = Image.open(SRC).convert('RGB')
    x0, y0, x1, y1 = 300, 470, 1600, 1560
    crop = im.crop((x0, y0, x1, y1))
    W = crop.width + 860
    canvas = Image.new('RGB', (W, max(crop.height + 120, 1420)), 'white')
    canvas.paste(crop, (0, 120))
    d = ImageDraw.Draw(canvas)
    d.text((20, 15), titre, fill='black', font=Fb)
    d.text((20, 70), sous_titre, fill=(40, 40, 40), font=Fs)

    order = ORDRES['lignes G→D, haut→bas']
    for i, p in enumerate(order):
        etat = RELEVE[p]
        if etat != camp and not (camp == 'B' and p in PREUX):
            # on ne marque que le camp lu ; les autres cases restent en gris discret
            col = GRIS
            lab = f'{i + 1}·{texte[i]}'
            cx, cy = PIX[p][0] - x0, PIX[p][1] - y0 + 120
            bx, by = cx + 22, cy - 50
            d.text((bx, by), lab, fill=col, font=Fs)
            continue
        col = ROUGE if etat == 'R' else BLEU
        cx, cy = PIX[p][0] - x0, PIX[p][1] - y0 + 120
        lab = f'{i + 1}·{texte[i]}'
        bx, by = cx + 22, cy - 62
        tw = d.textlength(lab, font=F)
        d.rectangle([bx - 6, by - 4, bx + tw + 6, by + 36], fill='white', outline=col, width=4)
        d.text((bx, by), lab, fill=col, font=F)
        d.line([(cx, cy), (bx - 6, by + 36)], fill=col, width=2)
        if camp == 'B' and p in PREUX:
            tw2 = d.textlength(PREUX[p], font=Fs)
            d.rectangle([bx - 6, by + 40, bx + tw2 + 6, by + 68], fill='white')
            d.text((bx, by + 42), PREUX[p], fill=col, font=Fs)

    jetons: list = [(DIX, '10 = X', (0, 0, 0), (117, 132))]
    if camp == 'R':
        jetons.append((JETON_5, '5 = V', ROUGE, (60, -100)))
    else:
        jetons.append((JETON_T, 'T', BLEU, (-120, 85)))
    for (px, py), lab, col, (dx, dy) in jetons:
        cx, cy = px - x0, py - y0 + 120
        d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], outline=col, width=5)
        d.rectangle([cx + dx, cy + dy, cx + dx + d.textlength(lab, font=F) + 12, cy + dy + 40], fill='white', outline=col, width=3)
        d.text((cx + dx + 6, cy + dy + 2), lab, fill=col, font=F)

    X = crop.width + 30
    y = 140
    lab = dict(zip(order, texte))
    num = {p: i + 1 for i, p in enumerate(order)}
    d.text((X, y), 'Grille 7×7', fill='black', font=F)
    y += 50
    for r in range(7):
        x = X
        for c in range(7):
            p = (c, r)
            if p in RELEVE:
                etat = RELEVE[p]
                lu = etat == camp
                col = (ROUGE if etat == 'R' else BLEU) if lu else GRIS
                fond = ((255, 225, 225) if etat == 'R' else (225, 232, 255)) if lu else 'white'
                d.rectangle([x, y, x + 90, y + 56], outline=col, width=4 if lu else 2, fill=fond)
                d.text((x + 8, y + 4), lab[p], fill=col, font=Fb)
                d.text((x + 50, y + 28), str(num[p]), fill=col, font=Fs)
            elif (c, r) == (3, 3):
                d.text((x + 18, y + 6), '10', fill='black', font=Fb)
            x += 104
        y += 66
    y += 20
    for t, col, f in lignes:
        d.text((X, y), t, fill=col, font=f)
        y += 48 if f is Fb else 40
    canvas.convert('RGB').save(sortie, quality=88)
    print('écrit', sortie, canvas.size)


def main():
    order = ORDRES['lignes G→D, haut→bas']
    lu = lambda texte, camp: ' '.join(texte[i] for i, p in enumerate(order) if RELEVE[p] == camp)
    dessiner(PATER, 'R',
             "Énigme 6 — les rouges : le Pater posé en lignes (gauche à droite, de haut en bas)",
             "Chaque intersection : n° d'ordre de lecture et lettre de PATER NOSTER QUI ES IN CAELIS. "
             "Cadre rouge = pion rouge.",
             [('PATER NOSTER QUI ES IN CAELIS = 24 lettres', 'black', F),
              ('« Commencera le Père, et finiront les cieux »', (60, 60, 60), Fs),
              ('', 'black', F),
              (f'Rouges : {lu(PATER, "R")}', ROUGE, F),
              ('+ jeton rouge « 5 » = V', ROUGE, F),
              ('+ « 10 » central = X', 'black', F),
              ('= A A C I L R U V X', ROUGE, Fm),
              ('= CLAIRVAUX (anagramme exacte)', ROUGE, Fb)],
             os.path.join(IMG, 'e6_plateau_clairvaux.jpg'))
    dessiner(ALPHABET, 'B',
             "Énigme 6 — les bleus : l'alphabet posé en lignes, guidé par trois Preux",
             "Alexandre, Charlemagne (Joyeuse) et David sont sur les cases 1, 3 et 4 : A, C, D. "
             "Cadre bleu = pion bleu.",
             [('Alphabet de A à X = 24 lettres', 'black', F),
              ('« Observe la partie, preux contre dieux »', (60, 60, 60), Fs),
              ('', 'black', F),
              (f'Bleus : {lu(ALPHABET, "B")}', BLEU, F),
              ('+ jeton bleu « T »', BLEU, F),
              ('+ « 10 » central = X', 'black', F),
              ('= A C D E I N T U X', BLEU, Fm),
              ('= N.-D. CITEAUX (anagramme exacte)', BLEU, Fb),
              ('Notre-Dame de Cîteaux', (60, 60, 60), Fs)],
             os.path.join(IMG, 'e6_plateau_citeaux.jpg'))


if __name__ == '__main__':
    main()
