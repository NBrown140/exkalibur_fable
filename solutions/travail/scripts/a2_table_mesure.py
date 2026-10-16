"""Mesure des secteurs peints de la Table ronde de Winchester sur une photo frontale.
Télécharge (si absent) la photo Wikimedia Commons « Winchester Round Table 2014-09-02.jpg » (3840 px)
dans le dossier passé en argument, puis relève les transitions vert/blanc le long d'une ellipse
(centre et aplatissement 0,95 ajustés pour minimiser la variance des écarts).
Usage : python3 -I a2_table_mesure.py /chemin/vers/dossier_temp
"""
import math, os, sys, urllib.request
from PIL import Image
d = sys.argv[1] if len(sys.argv) > 1 else "."
f = os.path.join(d, "Winchester_Round_Table_2014-09-02.jpg")
URL = ("https://upload.wikimedia.org/wikipedia/commons/thumb/5/55/Winchester_Round_Table_2014-09-02.jpg/"
       "3840px-Winchester_Round_Table_2014-09-02.jpg")
if not os.path.exists(f):
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 research"})
    open(f, "wb").write(urllib.request.urlopen(req).read())
im = Image.open(f).convert("RGB")
k = im.size[0] / 1600                       # coordonnées ci-dessous en repère 1600 px de large
CX, CY, SY = 792.5, 530, 0.95
def cls(p):
    r, g, b = p
    return "G" if (g > r and r < 130) else ("W" if r > 150 and g > 150 else ".")
for R in (300, 330):  # rayons hors du panneau royal et du bandeau des noms
    prev, out = None, []
    for t10 in range(3600):
        t = math.radians(t10 / 10)
        s = cls(im.getpixel((int((CX + R * math.sin(t)) * k), int((CY - SY * R * math.cos(t)) * k))))
        if s in "GW":
            if prev and s != prev and (not out or t10 / 10 - out[-1] > 9):
                out.append(t10 / 10)
            prev = s
    vis = [a for a in out if 10 < a < 335]
    n = len(vis) - 1
    m = (vis[-1] - vis[0]) / n
    print(f"R={R}: transitions {[round(a,1) for a in vis]}")
    print(f"   {n} secteurs visibles entre {vis[0]:.1f}° et {vis[-1]:.1f}° : {m:.2f}° chacun -> 360/{m:.2f} = {360/m:.2f}")
    print(f"   arc restant sous le panneau du roi (incl. secteur de Mordred) : {360 - (vis[-1]-vis[0]):.1f}°")
