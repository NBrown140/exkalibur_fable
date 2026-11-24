# Image explicative de l'énigme 11 : les pierres chiffrées de l'enluminure 11
# et le plan de Machrie Moor (coordonnées Canmore relevées dans le rapport A47).
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
from PIL import Image

ENL = 'solutions/images/enluminures/enluminure_11_r6_gauche_dragon_blanc_pierres_mage.jpg'
OUT = 'solutions/images/e11_plan_machrie_moor.png'

# Canmore (A47), WGS84
C = {
    1: (55.540490, -5.310915), 2: (55.540650, -5.311975), 3: (55.540929, -5.313965),
    4: (55.540012, -5.313967), 5: (55.539941, -5.315911), 11: (55.540739, -5.310667),
}
PIERRES = {1: 11, 2: 8, 3: 9, 4: 4, 5: 23, 11: 10}
lat0, lon0 = C[4]
def xy(p):
    la, lo = p
    return ((lo - lon0) * 111320 * math.cos(math.radians(lat0)), (la - lat0) * 111200)

COUL = {3: '#1f5fbf', 5: '#2e8b3a', 1: '#d9801a', 11: '#c0262d'}
# repères sur l'enluminure (pixels de l'image 1600 x 988)
ENL_PTS = {3: (628, 152, '3'), 5: (583, 625, '5'), 1: (1497, 797, '1'), 11: (1488, 515, '?')}

fig = plt.figure(figsize=(15, 5.4), dpi=130)
ax1 = fig.add_axes([0.0, 0.0, 0.54, 0.92])
ax2 = fig.add_axes([0.55, 0.05, 0.45, 0.87])

im = Image.open(ENL)
ax1.imshow(im)
ax1.set_axis_off()
for k, (x, y, t) in ENL_PTS.items():
    ax1.add_patch(Circle((x, y), 55, fill=False, lw=3.5, ec=COUL[k]))
    ax1.text(x + (-70 if k in (3, 5) else -70), y - 70, t if t != '?' else '? = 11',
             color='white', fontsize=15, fontweight='bold', ha='right', va='bottom',
             bbox=dict(boxstyle='round,pad=0.25', fc=COUL[k], ec='none'))
ax1.set_title("Enluminure 11 : les quatre pierres chiffrées", fontsize=15, pad=6)

# plan
for k, p in C.items():
    x, y = xy(p)
    if k in COUL:
        ax2.add_patch(Circle((x, y), 11, fc=COUL[k], ec='black', lw=1, zorder=3))
        lab = f"cercle {k}\n{PIERRES[k]} pierres"
        col = COUL[k]
    else:
        ax2.add_patch(Circle((x, y), 9, fc='#bdbdbd', ec='#555', lw=1, ls='--', zorder=3))
        lab = f"cercle {k}\n{PIERRES[k]} pierres\n(absent du dessin)"
        col = '#555'
    off = {1: (6, -16, 'left', 'top'), 2: (0, 14, 'center', 'bottom'), 3: (0, 14, 'center', 'bottom'),
           4: (0, -14, 'center', 'top'), 5: (0, -14, 'center', 'top'), 11: (6, 14, 'left', 'bottom')}[k]
    ax2.text(x + off[0], y + off[1], lab, color=col, fontsize=14, fontweight='bold',
             ha=off[2], va=off[3], zorder=4)
ax2.set_xlim(-185, 330); ax2.set_ylim(-85, 165)
ax2.set_aspect('equal')
ax2.set_xticks([]); ax2.set_yticks([])
for s in ax2.spines.values():
    s.set_color('#999')
# nord et échelle
ax2.add_patch(FancyArrowPatch((-150, 105), (-150, 145), arrowstyle='-|>', mutation_scale=18, color='black'))
ax2.text(-150, 148, 'N', ha='center', va='bottom', fontsize=12, fontweight='bold')
ax2.plot([210, 310], [-62, -62], color='black', lw=3)
ax2.text(260, -57, '100 m', ha='center', va='bottom', fontsize=10)
ax2.set_title("Machrie Moor : les six cercles (nord en haut)", fontsize=15, pad=6)
fig.text(0.775, 0.005, "Positions : Canmore (Historic Environment Scotland), rapport A47",
         ha='center', fontsize=9, color='#555')
fig.savefig(OUT, facecolor='white')
print(OUT)
