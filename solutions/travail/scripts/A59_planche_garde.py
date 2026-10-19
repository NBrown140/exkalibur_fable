"""A59 - Mesure de la garde peinte sur la planche des enluminures.

Usage : python3 A59_planche_garde.py
Points relevés à la main sur Photos/00_parchemin_enluminures_vue_ensemble.jpg (1141 x 2461 px),
sur des agrandissements x3-x4 avec règle en pixels. Précision estimée : ±3 px.
Les bordures horizontales des panneaux varient de ±2 px sur 800 px : photo de niveau à 0,2° près.
"""
import math

pommeau = (485, 333)       # centre du pommeau
pointe = (666, 2068)       # pointe de la lame
quillon_g = (348, 736)     # bout du quillon gauche (gueule du dragon, côté enluminure 3)
quillon_d = (710, 711)     # bout du quillon droit (côté enluminure 4)
anneau = (622, 712)        # point d'accroche de l'anneau (axe de l'anneau sur le quillon droit)

bx, by = pointe[0] - pommeau[0], pointe[1] - pommeau[1]
gx, gy = quillon_d[0] - quillon_g[0], quillon_d[1] - quillon_g[1]
tilt_lame = math.degrees(math.atan2(bx, by))
pente_garde = -math.degrees(math.atan2(gy, gx))
ang = math.degrees(math.acos((bx * gx + by * gy) / math.hypot(bx, by) / math.hypot(gx, gy)))
# croisement garde x axe de la lame
t = ((pommeau[0] - quillon_g[0]) * by - (pommeau[1] - quillon_g[1]) * bx) / (gx * by - gy * bx)
X = (quillon_g[0] + t * gx, quillon_g[1] + t * gy)
Lg = math.hypot(gx, gy)
fa = ((anneau[0] - quillon_g[0]) * gx + (anneau[1] - quillon_g[1]) * gy) / Lg ** 2
lame_sous_garde = math.hypot(pointe[0] - X[0], pointe[1] - X[1])
pommeau_garde = math.hypot(X[0] - pommeau[0], X[1] - pommeau[1])
print(f"lame inclinée de {tilt_lame:.2f}° sur la verticale (haut vers la gauche)")
print(f"garde : monte de {pente_garde:.2f}° vers la droite ; angle garde/lame {ang:.1f}°")
print(f"croisement à {100 * t:.1f} % depuis le quillon gauche ; anneau à {100 * fa:.1f} %")
print(f"longueurs : garde {Lg:.0f} px, croisement -> pointe {lame_sous_garde:.0f} px, pommeau -> croisement {pommeau_garde:.0f} px")
print(f"rapports : garde / lame sous la garde {Lg / lame_sous_garde:.3f} ; garde / (pommeau-croisement) {Lg / pommeau_garde:.3f}")
