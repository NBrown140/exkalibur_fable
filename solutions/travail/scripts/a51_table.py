"""A51 — tableau final des ressauts et des cibles souche (points sol / derniers retours bas dans le cercle de 3 m).
Usage: python -I a51_table.py <work_dir>"""
import sys, json, math
import numpy as np
from scipy.spatial import cKDTree
from pyproj import Transformer
wd = sys.argv[1]
TW = Transformer.from_crs("EPSG:2154", "EPSG:4326", always_xy=True)
R = json.load(open(f"{wd}/stream.json"))
P = np.load(f"{wd}/pts_K7zone.npz"); ZX0, ZY0 = float(P["x0"]), float(P["y0"])
x = P["x"].astype(float) + ZX0; y = P["y"].astype(float) + ZY0; z = P["z"].astype(float); c = P["c"]; last = P["rn"] == P["nr"]
g = (c == 2) | (c == 9); tg = cKDTree(np.c_[x[g], y[g]]); ta = cKDTree(np.c_[x, y])
K7 = (938384.0, 6484506.5)
short = {"amont principal (vers K4)": "P", "amont sud": "S", "amont est": "E", "aval": "A"}
rows = []; seen = set()
for name, b in R["bras"].items():
    for st in b["ressauts"]:
        key = (round(st["x_haut"]), round(st["y_haut"]))
        if key in seen: continue
        seen.add(key)
        tx, ty = st["x_haut"] + 7.5, st["y_haut"] + 7.5
        ig = tg.query_ball_point([tx, ty], 3.0); ia = np.array(ta.query_ball_point([tx, ty], 3.0))
        zg = z[g][ig] if len(ig) else np.array([np.nan])
        zloc = np.nanpercentile(zg, 10) if len(ig) >= 2 else np.nan
        hb = z[ia] - zloc if len(ia) else np.array([])
        low_last = int(np.sum(last[ia] & ~g[ia] & (hb >= 0.5) & (hb <= 2.5))) if np.isfinite(zloc) else None
        # pente du terrain dans le cercle (plan ajusté aux points sol)
        if len(ig) >= 5:
            A = np.c_[x[g][ig] - tx, y[g][ig] - ty, np.ones(len(ig))]; co = np.linalg.lstsq(A, zg, rcond=None)[0]; pente = round(math.degrees(math.atan(math.hypot(co[0], co[1]))))
        else: pente = None
        lo, la = TW.transform(tx, ty)
        best = [d for d in st["souches_haut"] + st["souches_pied"] if d["n_last"] >= 4]
        rows.append(dict(id=f"{short[name]}{st['s_fourche']}", bras=name, s=st["s_fourche"], haut=st["haut_latlon"], pied=st["pied_latlon"], h=st["hauteur"], exc=st["exces"], L=st["longueur"],
                         z=(st["z_haut"], st["z_pied"]), appui=(st["pts_sol_haut"], st["pts_sol_pied"]), dK7=st["d_K7"], cible=[round(la, 5), round(lo, 5)],
                         sol_cercle=len(ig), dens_sol=round(len(ig) / (math.pi * 9), 2), derniers_bas=low_last, pente_cible=pente,
                         objets=[(d["verdict"], d["dN"], d["dE"], d["h"], max(d["lx"], d["ly"]), d["n_last"]) for d in best]))
for r in rows: print(json.dumps(r, ensure_ascii=False))
json.dump(rows, open(f"{wd}/table.json", "w"), indent=1, ensure_ascii=False)
