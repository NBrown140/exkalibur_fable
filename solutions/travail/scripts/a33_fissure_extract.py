"""A33 - extraction de la fissure de la lame peinte (photo HD communautaire rayure_photo_guilhem.jpg) :
seuillage des pixels noirs sur la lame, squelette, graphe, chemin principal + branches. Sortie JSON (pixels) + image de contrôle."""
import json, sys, numpy as np
from PIL import Image, ImageDraw
from skimage.morphology import skeletonize, remove_small_objects, binary_closing, disk
from skimage.measure import label
from scipy import ndimage as ndi
import networkx as nx

SRC = sys.argv[1]; OUT = sys.argv[2]
im = Image.open(SRC).convert("RGB"); a = np.asarray(im).astype(float)
lum = a.mean(axis=2)
# zone de la lame (relevée à l'oeil sur la photo 960x1280) ; on exclut la bordure gauche sombre du biseau (x<345)
x0,x1,y0,y1 = 345,600,150,1130
m = np.zeros(lum.shape,bool); m[y0:y1,x0:x1] = lum[y0:y1,x0:x1] < 60
m = binary_closing(m, disk(1))
m = remove_small_objects(m, 40)
lab = label(m)
sizes = ndi.sum(m, lab, range(1, lab.max()+1))
print("composantes :", len(sizes), "tailles max :", sorted(sizes)[-6:])
keep = np.isin(lab, [i+1 for i,s in enumerate(sizes) if s >= 150])
sk = skeletonize(keep)
ys,xs = np.nonzero(sk)
G = nx.Graph()
idx = {(y,x):i for i,(y,x) in enumerate(zip(ys,xs))}
for (y,x),i in idx.items():
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            if (dy or dx) and (y+dy,x+dx) in idx:
                G.add_edge(i, idx[(y+dy,x+dx)], weight=(dy*dy+dx*dx)**0.5)
comps = sorted(nx.connected_components(G), key=len, reverse=True)
print("composantes squelette :", [len(c) for c in comps[:8]])
result = {"source": SRC, "components": []}
ctrl = im.copy(); d = ImageDraw.Draw(ctrl)
colors = [(255,0,0),(0,160,0),(0,0,255),(255,140,0),(160,0,160)]
for k,c in enumerate(comps[:5]):
    H = G.subgraph(c)
    # chemin le plus long (diamètre approx.) : deux BFS pondérés
    n0 = next(iter(c))
    d0 = nx.single_source_dijkstra_path_length(H, n0); a_ = max(d0, key=d0.get)
    da = nx.single_source_dijkstra_path_length(H, a_); b_ = max(da, key=da.get)
    path = nx.dijkstra_path(H, a_, b_)
    pts = [(int(xs[i]), int(ys[i])) for i in path]
    # ordonner du haut vers le bas
    if pts[0][1] > pts[-1][1]: pts = pts[::-1]
    # branches : noeuds de degré>=3 et extrémités hors chemin
    ends = [n for n in c if H.degree(n)==1 and n not in set(path)]
    branches = []
    pset=set(path)
    for e in ends:
        # chemin de l'extrémité au chemin principal
        dist, p = nx.single_source_dijkstra(H, e)
        tgt = min((n for n in pset if n in dist), key=lambda n: dist[n], default=None)
        if tgt is None: continue
        bp = p[tgt]
        if len(bp) >= 12:
            branches.append([(int(xs[i]), int(ys[i])) for i in bp])
    L = da[b_]
    result["components"].append({"n_skel": len(c), "main_len_px": round(L,1), "main": pts, "branches": branches})
    col = colors[k%len(colors)]
    d.line(pts, fill=col, width=2)
    for b in branches: d.line(b, fill=(0,200,255), width=2)
    print(f"comp {k}: squelette {len(c)} px, chemin principal {L:.0f} px, {len(pts)} points, {len(branches)} branches, de {pts[0]} à {pts[-1]}")
ctrl.crop((300,100,640,1180)).save(OUT.replace(".json","_ctrl.png"))
Image.fromarray((keep*255).astype(np.uint8)).crop((300,100,640,1180)).save(OUT.replace(".json","_mask.png"))
json.dump(result, open(OUT,"w"))
