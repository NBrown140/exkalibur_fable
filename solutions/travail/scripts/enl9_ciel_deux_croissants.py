# Le ciel de l'enluminure 9 (texte 12), de gauche à droite, avec les deux croissants
# possibles : celui caché dans le feuillage et celui peint en or dans la marge droite.
# Source : la photo non recadrée (la marge droite y est entière).
# Les étiquettes sont hors de l'image : elles ne couvrent aucun symbole.
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from PIL import Image
import numpy as np

SRC = 'Photos/non_recadrees/enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'solutions/images/a66_enluminure9_ciel.png'

im = np.asarray(Image.open(SRC).convert('RGB'))
X0, Y0, X1, Y1 = 130, 200, 2380, 1000          # bande du ciel, marge droite comprise
ciel = im[Y0:Y1, X0:X1]

# éléments : (centre x, y), demi-axes du cercle (rx, ry), couleur, étiquette, côté, x de l'étiquette
E = [
    ('1', (405, 630), (95, 140), '#c0392b', "1. Loup et glyphe\nle loup : animal de Mars", 'haut', 330),
    ('2', (734, 396), (55, 55), '#555555', "2. Étoile\nhors des tables", 'haut', 760),
    ('3', (1134, 334), (150, 75), '#1f5fbf', "3. Arc-en-ciel\nhors des tables", 'haut', 1070),
    ('4', (1604, 385), (85, 140), '#1e7a3c', "4. Âne sous l'émeraude\nsinople : Vénus, vendredi", 'haut', 1560),
    ('5', (1930, 440), (70, 115), '#5b3a8c', "5. Ancre noire sous le diamant\nsable : Saturne, samedi", 'haut', 2090),
    ('6', (2090, 790), (0, 0), '#b07a1e', "6. Arbre aux pommes d'or\nor : Soleil, dimanche", 'droite', 790),
    ('7a', (2180, 580), (50, 60), '#0e8a8a', "7a. Croissant dans le feuillage\nargent bleuté : la Lune", 'droite', 560),
    ('7b', (2300, 890), (55, 75), '#d4a017', "7b. Croissant d'or en marge\nforme : la Lune ; émail : or", 'droite', 900),
]

fig = plt.figure(figsize=(18, 10.2), dpi=110)
ax = fig.add_axes((0.02, 0.37, 0.74, 0.50))
ax.imshow(ciel, extent=(X0, X1, Y1, Y0))
ax.set_xlim(X0, X1); ax.set_ylim(Y1, Y0)
ax.set_axis_off()

for k, (cx, cy), (rx, ry), col, lab, cote, lx in E:
    if rx:
        ax.add_patch(Ellipse((cx, cy), 2 * rx, 2 * ry, fill=False, ec=col, lw=3))
    else:
        ax.plot(cx, cy, 'o', ms=9, mfc=col, mec='white', mew=1.5)
    if cote == 'haut':
        xy_txt = (lx, Y0 - 70)
        depart = (cx, cy - ry)
        ha, va = 'center', 'bottom'
    else:
        xy_txt = (X1 + 60, lx)
        depart = (cx + rx, cy)
        ha, va = 'left', 'center'
    ax.annotate(lab, xy=depart, xytext=xy_txt, textcoords='data', annotation_clip=False,
                ha=ha, va=va, fontsize=12, fontweight='bold', color=col,
                bbox=dict(boxstyle='round,pad=0.35', fc='white', ec=col, lw=1.6),
                arrowprops=dict(arrowstyle='-', color=col, lw=1.8,
                                shrinkA=0, shrinkB=0))

fig.text(0.42, 0.985, "Le ciel de l'enluminure 9, de gauche à droite (FAQ05-019) : deux croissants possibles",
         ha='center', va='top', fontsize=17, fontweight='bold')

# zooms
Z = [
    ("1. Loup et glyphe", (300, 470, 520, 760), None),
    ("2. Étoile", (660, 320, 810, 470), None),
    ("3. Arc-en-ciel", (990, 240, 1280, 430), None),
    ("4. Âne, émeraude", (1500, 250, 1710, 560), None),
    ("5. Ancre, diamant", (1840, 320, 2020, 560), None),
    ("6. Arbre d'or", (1850, 420, 2350, 960), None),
    ("7a. Croissant\ndans le feuillage", (2100, 490, 2260, 670), (2180, 580, 50, 60, '#0e8a8a')),
    ("7b. Croissant d'or\nen marge", (2210, 770, 2390, 1010), (2300, 890, 55, 75, '#d4a017')),
]
n = len(Z)
w = 0.96 / n
for i, (t, (a, b, c, d), ring) in enumerate(Z):
    axz = fig.add_axes((0.02 + i * w, 0.02, w - 0.008, 0.29))
    axz.imshow(im[b:d, a:c], extent=(a, c, d, b))
    if ring:
        x, y, rx, ry, col = ring
        axz.add_patch(Ellipse((x, y), 2 * rx, 2 * ry, fill=False, ec=col, lw=3))
    axz.set_title(t, fontsize=12, fontweight='bold')
    axz.set_axis_off()

fig.savefig(OUT, facecolor='white')
print(OUT)
