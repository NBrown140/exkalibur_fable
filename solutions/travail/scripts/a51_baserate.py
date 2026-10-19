"""A51 — taux de base : objets bas compacts (derniers retours, 0,8–2,3 m de haut, 0,7–2,6 m de large, >= 4 cellules) à <= 30 m des thalwegs.
Usage: python -I a51_baserate.py <work_dir>"""
import sys, json, math
import numpy as np
from scipy import ndimage
wd = sys.argv[1]; OR = 0.25; ZX0, ZY0 = 938000.0, 6484050.0
H = np.load(f"{wd}/Hmax_last.npy"); GEO = json.load(open(f"{wd}/stream_geo.json"))
tm = np.zeros(H.shape, bool)
for g in GEO.values():
    th = np.array(g["th"]); jx = ((th[:, 2] - ZX0) / OR).astype(int).clip(0, H.shape[1] - 1); jy = ((th[:, 3] - ZY0) / OR).astype(int).clip(0, H.shape[0] - 1); tm[jy, jx] = True
near = ndimage.distance_transform_edt(~tm) * OR <= 30
lab, n = ndimage.label(ndimage.binary_closing(H >= 0.5), structure=np.ones((3, 3)))
idx = np.arange(1, n + 1)
hmax = ndimage.maximum(H, lab, idx); cnt = ndimage.sum(np.ones_like(H), lab, idx)
sl = ndimage.find_objects(lab)
w = np.array([max(s[0].stop - s[0].start, s[1].stop - s[1].start) * OR for s in sl])
cy = np.array([(s[0].start + s[0].stop) // 2 for s in sl]); cx = np.array([(s[1].start + s[1].stop) // 2 for s in sl])
ok = (hmax >= 0.8) & (hmax <= 2.3) & (w >= 0.7) & (w <= 2.6) & (cnt >= 4) & near[cy, cx]
area_ha = near.sum() * OR * OR / 1e4
print(f"bande 30 m : {area_ha:.1f} ha ; objets de taille souche : {ok.sum()} ; densité {ok.sum()/area_ha:.1f} /ha ; "
      f"espérance dans un cercle de 3 m : {ok.sum()/area_ha*math.pi*9/1e4:.2f} ; P(>=1) = {1-math.exp(-ok.sum()/area_ha*math.pi*9/1e4):.2f}")
