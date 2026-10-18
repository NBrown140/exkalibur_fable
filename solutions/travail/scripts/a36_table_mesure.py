"""A36 - Mesure des secteurs de la Table ronde de Winchester sur une photo frontale.

Photo : Wikimedia Commons "Winchester Round Table.jpg" (Martin Kraft, CC BY-SA 3.0),
redimensionnee a 1920 px. On estime le centre et le rayon de la table, on echantillonne
un anneau et on repere les transitions vert/blanc pour mesurer la largeur angulaire
des secteurs, en particulier celle du panneau du roi.
Usage : uv run --with pillow --with numpy python -I a36_table_mesure.py <photo>
"""
import sys, math
import numpy as np
from PIL import Image

im = Image.open(sys.argv[1]).convert('RGB')
a = np.asarray(im).astype(float)
H, W, _ = a.shape

# Ellipse de la table relevee a la main sur la photo 1920x1280 (bords du plateau)
cx, cy, Rx, Ry = [float(v) for v in sys.argv[2:6]] if len(sys.argv) >= 6 else (975, 660, 555, 540)
print(f"ellipse: centre ({cx:.0f},{cy:.0f}) Rx={Rx:.0f} Ry={Ry:.0f}")

def sample(frac):
    out = []
    for deg10 in range(0, 3600):
        t = math.radians(deg10 / 10.0)  # angle horaire depuis le haut
        x = cx + Rx * frac * math.sin(t)
        y = cy - Ry * frac * math.cos(t)
        xi, yi = int(round(x)), int(round(y))
        if 0 <= xi < W and 0 <= yi < H:
            px = a[yi, xi]
            out.append(1 if (px[1] > px[0] + 8 and px[1] > px[2] + 8 and px[0] < 120) else 0)
        else:
            out.append(-1)
    return np.array(out)

for frac in (0.60, 0.70, 0.80):
    s = sample(frac)
    # lissage
    k = 7
    ss = np.convolve(np.r_[s[-k:], s, s[:k]], np.ones(2 * k + 1) / (2 * k + 1), 'same')[k:-k]
    binv = (ss > 0.5).astype(int)
    trans = np.nonzero(np.diff(np.r_[binv, binv[0]]))[0]
    angs = trans / 10.0
    print(f"\n-- anneau a {frac:.2f} R : {len(trans)} transitions")
    widths = np.diff(np.r_[angs, angs[0] + 360])
    for ang, w in zip(angs, widths):
        print(f"  limite a {ang:6.1f} deg, secteur suivant largeur {w:5.1f} deg")
    print("  largeur mediane des secteurs :", np.median(widths), " ; 360/25 =", 360 / 25, " 360/24 =", 15)
