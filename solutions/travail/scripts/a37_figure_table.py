"""A37 — figure : la Table de Winchester (photo Commons) avec le secteur d'Ector de Maris (18e siège)
et les azimuts d'Okehampton Castle (260,0°) et de St Michael's Mount (251,9°) depuis Winchester.
Usage : uv run --with pillow python -I a37_figure_table.py <table.png> <sortie.png>
"""
import sys, math
from PIL import Image, ImageDraw, ImageFont
im = Image.open(sys.argv[1]).convert('RGBA'); W, H = im.size
cx, cy, R = 774.3, 773.6, 748.5
ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
u = 360/26
def pt(az, r): return (cx + r*math.sin(math.radians(az)), cy - r*math.cos(math.radians(az)))
# secteur Ector (26 unités) : [249.2, 263.1]
a1, a2 = u*18, u*19
d.pieslice([cx-R, cy-R, cx+R, cy+R], start=a1-90, end=a2-90, fill=(255, 0, 0, 70), outline=(255, 0, 0, 255), width=4)
# secteur 25 unités : [252.0, 266.4]
u25 = 360/25; b1, b2 = u25*17.5, u25*18.5
d.pieslice([cx-R, cy-R, cx+R, cy+R], start=b1-90, end=b2-90, fill=(0, 0, 255, 40), outline=(0, 0, 255, 255), width=2)
for az, col, lab in ((260.0, (255, 0, 0, 255), 'Okehampton 260,0° (x1)'), (251.9, (0, 120, 0, 255), "St Michael's Mount 251,9° (xφ)"), (256.2, (0, 0, 0, 255), 'centre 26u 256,2°'), (259.2, (0, 0, 255, 255), 'centre 25u 259,2°')):
    d.line([ (cx, cy), pt(az, R*1.02)], fill=col, width=5)
try: f = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 34)
except Exception: f = ImageFont.load_default()
out = Image.alpha_composite(im, ov).convert('RGB'); dd = ImageDraw.Draw(out)
y = 20
for t, c in (("Table de Winchester, roi en haut = nord ; 24 sièges de 360/26 = 13,85°", (0, 0, 0)),
             ("rouge : secteur d'Ector de Maris (18e), modèle 26 u [249,2°-263,1°]", (200, 0, 0)),
             ("bleu : même secteur, modèle 25 u [252,0°-266,4°]", (0, 0, 200)),
             ("trait rouge : Winchester -> Okehampton Castle 260,0°, 192,7 km = 0,997 x d(E10)", (200, 0, 0)),
             ("trait vert : Winchester -> St Michael's Mount 251,9°, 312,6 km = 1,618 x d(E10)", (0, 120, 0))):
    dd.rectangle([10, y-4, 1540, y+40], fill=(255, 255, 255)); dd.text((16, y), t, fill=c, font=f); y += 44
out.save(sys.argv[2]); print('ok', sys.argv[2])
