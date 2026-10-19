"""A57 — figure : le plateau de l'enluminure 7 posé sur la Table de Winchester (correspondance du Pater, case i = siège i)."""
import math, os
from PIL import Image, ImageDraw, ImageFont

from A57_table_plateau import RELEVE, SEQ, NUM, PATER, NOM, CELL, ILLUSTRES

OUT = os.path.join(os.path.dirname(__file__), '..', 'A57_table_plateau.png')
F = lambda s: ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', s)
COL = {'R': (200, 20, 20), 'B': (20, 50, 190), '.': (110, 110, 110)}
FILL = {'R': (255, 222, 222), 'B': (222, 230, 255), '.': (245, 245, 245)}

W, H = 2200, 1200
im = Image.new('RGB', (W, H), 'white')
d = ImageDraw.Draw(im)
d.text((30, 20), "A57 — plateau de l'enluminure 7 et Table de Winchester : case i du Pater = siège i", fill='black', font=F(40))
d.text((30, 72), "Ordre de lecture (A53). Couleur = pion posé sur la case ; lettre du Pater ; chevalier du siège de même numéro.",
       fill=(60, 60, 60), font=F(24))

# grille 7x7
X0, Y0, S = 40, 140, 142
for p in SEQ:
    c, r = p
    x, y = X0 + c * S, Y0 + r * S
    e = RELEVE[p]
    d.rectangle([x, y, x + S - 10, y + S - 10], fill=FILL[e], outline=COL[e], width=4)
    n = NUM[p]
    d.text((x + 8, y + 4), f'{n}', fill=COL[e], font=F(22))
    d.text((x + 50, y + 2), PATER[n - 1], fill=COL[e], font=F(44))
    nm = NOM[n]
    words = nm.split(' ')
    lines = [' '.join(words[:2]), ' '.join(words[2:])] if len(nm) > 12 else [nm]
    for k, ln in enumerate(lines):
        d.text((x + 8, y + 58 + 24 * k), ln, fill='black', font=F(19))
    if p in ILLUSTRES:
        d.text((x + 8, y + S - 36), ILLUSTRES[p], fill=COL[e], font=F(16))
d.text((X0 + 3 * S + 30, Y0 + 3 * S + 40), '10', fill='black', font=F(48))

# roue de la table réelle (A21)
CX, CY, R1, R0 = 1560, 640, 430, 170
d.ellipse([CX - R1, CY - R1, CX + R1, CY + R1], outline='black', width=2)
for s in range(1, 25):
    a, b = CELL[s]
    p = SEQ[s - 1]
    e = RELEVE[p]
    pts = [(CX, CY)]
    for t in [a + (b - a) * k / 20 for k in range(21)]:
        pts.append((CX + R1 * math.sin(math.radians(t)), CY - R1 * math.cos(math.radians(t))))
    d.polygon(pts, fill=FILL[e], outline=COL[e])
    m = (a + b) / 2
    rr = R1 - 105
    tx, ty = CX + rr * math.sin(math.radians(m)), CY - rr * math.cos(math.radians(m))
    d.text((tx - 30, ty - 22), f'{s} {PATER[s-1]}', fill=COL[e], font=F(24))
    d.text((tx - 40, ty + 6), NOM[s][:12], fill='black', font=F(15))
# roi
pts = [(CX, CY)] + [(CX + R1 * math.sin(math.radians(t)), CY - R1 * math.cos(math.radians(t))) for t in range(-13, 14)]
d.polygon(pts, fill=(250, 235, 180), outline='black')
d.text((CX - 25, CY - R1 + 20), 'ROI', fill='black', font=F(24))
d.ellipse([CX - R0, CY - R0, CX + R0, CY + R0], fill='white', outline='black', width=2)
# rayons 65 et 67,4
for t, lab, col in ((64.97, '65°', (0, 130, 0)), (67.41, '67,4°', (200, 120, 0))):
    x2, y2 = CX + (R1 + 40) * math.sin(math.radians(t)), CY - (R1 + 40) * math.cos(math.radians(t))
    x1, y1 = CX + R0 * math.sin(math.radians(t)), CY - R0 * math.cos(math.radians(t))
    d.line([(x1, y1), (x2, y2)], fill=col, width=3)
    d.text((x2 + 5, y2 - 30 if t < 66 else y2 + 2), lab, fill=col, font=F(24))
d.text((CX - 150, CY - 40), 'Table réelle (A21)', fill='black', font=F(22))
d.text((CX - 150, CY - 10), 'cellules mesurées', fill='black', font=F(22))
d.text((CX - 150, CY + 20), 'horaire depuis le roi', fill='black', font=F(22))

d.text((40, 1150), "Résultat : rouges = Lancelot, Lucan, Lamorak, Dagonet, Degaré, Bel Inconnu, Alynore ; bleus = Galaad, Gauvain, Perceval, "
       "Lionel, Bliobéris, Bohort, Brumear ; Mordred (24) sur une case vide. Aucun angle (65° ou 67,4°) n'en sort au-delà du hasard.",
       fill='black', font=F(19))
im.save(OUT)
print(OUT)
