"""A61 — Masque binaire de l'étang peint de l'enluminure 9 (eau bleue + partie ombrée grise à gauche).
Usage : python -I A61_masque_etang_peint.py <image_enluminure_9> <dossier_sortie>
Sortie : pond_mask2.npy (recadrage x 1152-1856, y 819-1472 de l'image 2560 x 1920), utilisé par A61_forme_etang.py.
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

img, out = sys.argv[1], sys.argv[2]
im = np.asarray(Image.open(img).convert("RGB")).astype(float)
s = 1.28; x0, y0, x1, y1 = int(900 * s), int(640 * s), int(1450 * s), int(1150 * s)
sub = im[y0:y1, x0:x1]; r, g, b = sub[..., 0], sub[..., 1], sub[..., 2]

def biggest(m):
    lab, n = ndimage.label(m); sz = ndimage.sum(m, lab, range(1, n + 1)); return lab == (np.argmax(sz) + 1)

m1 = (b > 120) & (b > r + 40) & (b > g + 15)                      # eau bleue
m1 = biggest(ndimage.binary_fill_holes(ndimage.binary_closing(m1, iterations=6)))
m1 = ndimage.binary_fill_holes(ndimage.binary_opening(m1, iterations=3))
yy, xx = np.mgrid[0:sub.shape[0], 0:sub.shape[1]]
grey = (b >= r - 8) & (b >= g - 5) & (b > 70) & (r < 200) & (xx > 90) & (xx < 230) & (yy > 330) & (yy < 560)  # ombre à gauche
m = biggest(ndimage.binary_fill_holes(ndimage.binary_closing(m1 | grey, iterations=5)))
m = ndimage.binary_fill_holes(ndimage.binary_opening(m, iterations=4))
np.save(f"{out}/pond_mask2.npy", m)
ys, xs = np.nonzero(m)
print(f"masque : {m.sum()} px, emprise x {xs.min() + x0}-{xs.max() + x0}, y {ys.min() + y0}-{ys.max() + y0}")
