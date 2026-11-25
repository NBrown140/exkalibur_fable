# Figure du fil 1 : l'origine des douze titres latins, et les chapitres de Jean
# qu'ils citent (les paires Jn 1 et Jn 19).
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, PathPatch, Patch
from matplotlib.lines import Line2D
from matplotlib.path import Path

OUT = 'solutions/images/fils/titres_origines.png'

JEAN, BIBLE, PROFANE = '#2b5fa8', '#7a4fa0', '#b07a1e'
FOND = {JEAN: '#dbe6f5', BIBLE: '#e9dff2', PROFANE: '#f5e9d2'}
ROUGE, BLEU1 = '#c0262d', '#2b8a8a'

TITRES = {
    1: ('In\nprincipio', JEAN), 2: ('Terra\nincognita', PROFANE), 3: ('Ecce\nhomo', JEAN),
    4: ('Rex Dei\ngratia', PROFANE), 5: ('Lux in\ntenebris', JEAN), 6: ('Libera nos\na malo', BIBLE),
    7: ('Sub\nrosa', PROFANE), 8: ('Ultima\ncena', BIBLE), 9: ('Noli me\ntangere', JEAN),
    10: ('Omnia\nvincit\namor', PROFANE), 11: ('Consummatum\nest', JEAN), 12: ('Ad vitam\naeternam', JEAN),
}
SOURCES = {  # titres qui ne citent pas Jean
    2: 'cartes issues\nde Ptolémée', 4: 'chancelleries\nroyales', 6: 'Mt 6,13\nle Pater',
    7: 'locution\nlatine', 8: 'épisode de\nla Cène', 10: 'Virgile\nBuc. X, 69',
}
# titre -> (chapitre de Jean, verset affiché, couleur du trait, style)
LIENS = {
    1: (1, '1,1', BLEU1, '-'), 5: (1, '1,5', BLEU1, '-'),
    3: (19, '19,5', ROUGE, '-'), 11: (19, '19,30', ROUGE, '-'),
    9: (20, '20,17', JEAN, '-'), 12: (6, '6,40', JEAN, (0, (5, 3))),
    8: (13, '13', '#999999', (0, (1.5, 2.5))),
}

Y_BOX, H_BOX, W_BOX = 0.0, 1.25, 0.94
Y_SRC = -0.75           # étiquettes de source sous les cases
Y_COUDE = -1.55         # fin du segment vertical
Y_REGLE = -3.6          # règle des chapitres de Jean
def xch(c):
    return 0.75 + (c - 1) * (11.5 / 20)

fig, ax = plt.subplots(figsize=(15, 6.6), dpi=130)
ax.set_xlim(0.2, 12.8)
ax.set_ylim(-4.75, 1.85)
ax.set_axis_off()

# cases des titres
for n, (t, c) in TITRES.items():
    ax.add_patch(FancyBboxPatch((n - W_BOX / 2, Y_BOX), W_BOX, H_BOX,
                                boxstyle='round,pad=0.02,rounding_size=0.08',
                                fc=FOND[c], ec=c, lw=2.2 if n in (3, 11) else 1.4))
    ax.text(n, Y_BOX + H_BOX + 0.12, str(n), ha='center', va='bottom',
            fontsize=15, fontweight='bold', color=c)
    taille = 10.5 if max(len(l) for l in t.split('\n')) <= 10 else 9.2
    ax.text(n, Y_BOX + H_BOX / 2, t, ha='center', va='center', fontsize=taille,
            style='italic', color='#222', linespacing=1.15)
    if n in (3, 11):
        ax.add_patch(FancyBboxPatch((n - W_BOX / 2 - 0.06, Y_BOX - 0.06), W_BOX + 0.12, H_BOX + 0.12,
                                    boxstyle='round,pad=0.02,rounding_size=0.1',
                                    fc='none', ec=ROUGE, lw=2.2))

# sources hors Jean
for n, s in SOURCES.items():
    c = TITRES[n][1]
    ax.text(n, Y_SRC, s, ha='center', va='center', fontsize=10, color=c,
            linespacing=1.1, bbox=dict(boxstyle='round,pad=0.3', fc='white', ec=c, lw=1))

# règle de l'Évangile de Jean
x0, x1 = xch(1) - 0.25, xch(21) + 0.25
ax.add_patch(FancyBboxPatch((x0, Y_REGLE - 0.22), x1 - x0, 0.44,
                            boxstyle='round,pad=0.02,rounding_size=0.15',
                            fc='#f2f2f2', ec='#888', lw=1))
CITES = {c for c, *_ in LIENS.values()}
for ch in range(1, 22):
    big = ch in CITES
    ax.text(xch(ch), Y_REGLE, str(ch), ha='center', va='center',
            fontsize=11 if big else 9, fontweight='bold' if big else 'normal',
            color='#222' if big else '#999')
ax.text(xch(6.5), Y_REGLE - 0.45, "Évangile de Jean, chapitres 1 à 21", ha='center', va='top',
        fontsize=11, color='#555')

# traits titre -> chapitre
for n, (ch, v, col, ls) in LIENS.items():
    xa = n
    ya = Y_SRC - 0.38 if n in SOURCES else Y_BOX - (0.08 if n in (3, 11) else 0.02)
    xb, yb = xch(ch), Y_REGLE + 0.24
    verts = [(xa, ya), (xa, Y_COUDE), (xa, Y_COUDE - 0.9), (xb, yb + 1.0), (xb, yb)]
    codes = [Path.MOVETO, Path.LINETO, Path.CURVE4, Path.CURVE4, Path.CURVE4]
    lw = 3 if n in (1, 5, 3, 11) else 2
    ax.add_patch(PathPatch(Path(verts, codes), fc='none', ec=col, lw=lw, ls=ls,
                           capstyle='round'))
    ax.text(xa + 0.07, Y_COUDE + 0.25, v, ha='left', va='center', fontsize=10,
            color=col, fontweight='bold')

# accolades sous les deux paires
def accolade(ch, texte, col):
    x = xch(ch)
    ax.plot([x - 0.3, x - 0.3, x + 0.3, x + 0.3],
            [Y_REGLE - 0.32, Y_REGLE - 0.42, Y_REGLE - 0.42, Y_REGLE - 0.32], color=col, lw=2)
    ax.text(x, Y_REGLE - 0.5, texte, ha='center', va='top', fontsize=10.5, color=col,
            fontweight='bold', linespacing=1.2)
accolade(1, "Jn 1 : titres 1 et 5\nle Verbe, la lumière", BLEU1)
accolade(19, "Jn 19 : titres 3 et 11\nle Pavé, la croix", ROUGE)
ax.text(xch(13), Y_REGLE - 0.5, "Jn 13 raconte la Cène,\nsans le mot du titre", ha='center',
        va='top', fontsize=9.5, color='#888')

# légende
leg = [Patch(fc=FOND[JEAN], ec=JEAN, label='cité de Jean (6)'),
       Patch(fc=FOND[BIBLE], ec=BIBLE, label='autre texte biblique (2)'),
       Patch(fc=FOND[PROFANE], ec=PROFANE, label='hors de la Bible (4)'),
       Line2D([], [], color=JEAN, lw=2, ls=(0, (5, 3)), label='par le sens : Jn 6,40 dit vitam aeternam')]
ax.legend(handles=leg, loc='upper center', bbox_to_anchor=(0.5, 0.0), ncol=4, fontsize=10,
          frameon=False, handlelength=2.4)

fig.savefig(OUT, facecolor='white', bbox_inches='tight', pad_inches=0.15)
print(OUT)
