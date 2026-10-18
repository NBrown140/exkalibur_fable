"""A33 - polyligne de la fissure à partir du rendu vectoriel communautaire (rayure_svg_render.png, 420x900) :
noir = tronc principal, bleu/rouge/vert = trois branches. Vérifié à l'oeil contre rayure_photo_guilhem.jpg."""
import json, sys, numpy as np
from PIL import Image
from skimage.morphology import skeletonize
import networkx as nx
SRC, OUT = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(SRC).convert("RGB")).astype(int)
r,g,b = a[...,0],a[...,1],a[...,2]
black = (r<200)|(g<200)|(b<200)   # tout trait (noir + couleurs) : tronc continu
blue  = (b>150)&(r<100)&(g<100)
red   = (r>150)&(g<100)&(b<100)
green = (g>100)&(r<100)&(b<100)
def longest_path(mask):
    sk = skeletonize(mask); ys,xs = np.nonzero(sk)
    idx={(y,x):i for i,(y,x) in enumerate(zip(ys,xs))}; G=nx.Graph()
    for (y,x),i in idx.items():
        G.add_node(i)
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                if (dy or dx) and (y+dy,x+dx) in idx: G.add_edge(i,idx[(y+dy,x+dx)],weight=(dy*dy+dx*dx)**.5)
    c=max(nx.connected_components(G),key=len); H=G.subgraph(c)
    n0=next(iter(c)); d0=nx.single_source_dijkstra_path_length(H,n0); A=max(d0,key=d0.get)
    dA=nx.single_source_dijkstra_path_length(H,A); B=max(dA,key=dA.get)
    p=nx.dijkstra_path(H,A,B); pts=[(int(xs[i]),int(ys[i])) for i in p]
    if pts[0][1]>pts[-1][1]: pts=pts[::-1]
    return pts, dA[B], len(c)
out={}
for name,m in [("main",black),("blue",blue),("red",red),("green",green)]:
    if m.sum()<20: print(name,"vide"); continue
    pts,L,n=longest_path(m); out[name]={"pts":pts,"len_px":round(L,1)}
    print(f"{name}: {n} px squelette, chemin {L:.0f} px, {len(pts)} pts, de {pts[0]} à {pts[-1]}")
# texte 'start' exclu ? les labels sont en noir aussi : on nettoie en gardant la composante principale (fait par longest_path)
json.dump(out,open(OUT,"w"))
