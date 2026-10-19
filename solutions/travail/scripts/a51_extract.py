"""A51 — une passe sur les dalles LiDAR HD :
(1) grilles 50 cm sur le couloir rempart -> K7 : MNT sol (min des classes 2/9), MNS (max de tous les retours hors bruit/virtuels),
    nombre de points sol ;
(2) tous les points de la zone K7 (boîte 800 m) avec classe, numéro de retour, nombre de retours.
Usage: python -I a51_extract.py <dossier_laz> <out_dir>"""
import sys, glob
import numpy as np, laspy

laz_dir, out = sys.argv[1], sys.argv[2]
RES = 0.5
GX0, GX1, GY0, GY1 = 936850.0, 938800.0, 6484050.0, 6485800.0
W, H = int((GX1 - GX0) / RES), int((GY1 - GY0) / RES)
ZX0, ZX1, ZY0, ZY1 = 938000.0, 938800.0, 6484050.0, 6484850.0
dtm = np.full(W * H, np.inf, np.float32); dsm = np.full(W * H, -np.inf, np.float32); gcnt = np.zeros(W * H, np.uint16)
keep = {k: [] for k in "x y z c rn nr".split()}
classes = {}
for f in sorted(glob.glob(f"{laz_dir}/*.laz")):
    with laspy.open(f) as fh:
        hd = fh.header
        if hd.maxs[0] < GX0 or hd.mins[0] > GX1 or hd.maxs[1] < GY0 or hd.mins[1] > GY1: continue
        print(f.split("/")[-1], hd.point_count, hd.mins[:2], hd.maxs[:2], file=sys.stderr)
        for ch in fh.chunk_iterator(5_000_000):
            x, y, z = np.asarray(ch.x), np.asarray(ch.y), np.asarray(ch.z, dtype=np.float32)
            c = np.asarray(ch.classification, dtype=np.uint8)
            for a, b in zip(*np.unique(c, return_counts=True)): classes[int(a)] = classes.get(int(a), 0) + int(b)
            m = (x >= GX0) & (x < GX1) & (y >= GY0) & (y < GY1)
            if not m.any(): continue
            idx = ((y[m] - GY0) / RES).astype(np.int64) * W + ((x[m] - GX0) / RES).astype(np.int64)
            cm, zm = c[m], z[m]
            g = (cm == 2) | (cm == 9)
            np.minimum.at(dtm, idx[g], zm[g]); np.add.at(gcnt, idx[g], 1)
            s = (cm != 65) & (cm != 66) & (cm != 7) & (cm != 18)
            np.maximum.at(dsm, idx[s], zm[s])
            mz = (x >= ZX0) & (x < ZX1) & (y >= ZY0) & (y < ZY1)
            if mz.any():
                keep["x"].append((x[mz] - ZX0).astype(np.float32)); keep["y"].append((y[mz] - ZY0).astype(np.float32)); keep["z"].append(z[mz])
                keep["c"].append(c[mz]); keep["rn"].append(np.asarray(ch.return_number[mz], np.uint8)); keep["nr"].append(np.asarray(ch.number_of_returns[mz], np.uint8))
np.savez(f"{out}/grids_raw.npz", dtm=dtm.reshape(H, W), dsm=dsm.reshape(H, W), gcnt=gcnt.reshape(H, W), x0=GX0, y0=GY0, res=RES)
np.savez(f"{out}/pts_K7zone.npz", **{k: np.concatenate(v) for k, v in keep.items()}, x0=ZX0, y0=ZY0)
print("classes", classes, file=sys.stderr)
print("zone K7 points", sum(len(v) for v in keep["x"]), file=sys.stderr)
