"""A28 - geometrie du ciel de l'enluminure 9.

Positions (pixels, photo 2560 x 1920 `enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg`)
des six symboles, relevees a la main sur une reduction x0,5 puis doublees.
Verifie que les symboles sont disposes sur un arc de cercle (centre sous l'image)
et imprime les ecarts au cercle passant par le loup, l'arc-en-ciel et le croissant.
"""
import math
pts = {'loup': (400, 580), 'mercure': (400, 690), 'etoile': (732, 392), 'arc_en_ciel': (1126, 330),
       'emeraude': (1600, 320), 'ane': (1600, 450), 'diamant': (1936, 410), 'ancre': (1932, 500),
       'croissant': (2180, 660)}

def circle(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    ux = ((x1 ** 2 + y1 ** 2) * (y2 - y3) + (x2 ** 2 + y2 ** 2) * (y3 - y1) + (x3 ** 2 + y3 ** 2) * (y1 - y2)) / d
    uy = ((x1 ** 2 + y1 ** 2) * (x3 - x2) + (x2 ** 2 + y2 ** 2) * (x1 - x3) + (x3 ** 2 + y3 ** 2) * (x2 - x1)) / d
    return ux, uy, math.hypot(x1 - ux, y1 - uy)

cx, cy, r = circle(pts['loup'], pts['arc_en_ciel'], pts['croissant'])
print(f"cercle loup / arc-en-ciel / croissant : centre ({cx:.0f}, {cy:.0f}) px, rayon {r:.0f} px")
for k, (x, y) in pts.items():
    print(f"  {k:12s} ecart radial {math.hypot(x - cx, y - cy) - r:+6.0f} px")
# angle sous-tendu par les six symboles vus du centre
a1 = math.degrees(math.atan2(pts['loup'][1] - cy, pts['loup'][0] - cx))
a2 = math.degrees(math.atan2(pts['croissant'][1] - cy, pts['croissant'][0] - cx))
print(f"ouverture de l'arc loup -> croissant : {abs(a2 - a1):.0f} degres")
