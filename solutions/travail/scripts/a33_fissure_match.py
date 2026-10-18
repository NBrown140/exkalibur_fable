"""A33 - la fissure de la lame est-elle le tracé d'un ruisseau ou d'un chemin du vallon (BD TOPO) ?
Procrustes (centrage, échelle, rotation) entre la polyligne de la fissure et des fenêtres glissantes
sur le réseau hydrographique et les chemins/sentiers. Hasard chiffré par des fissures synthétiques."""
import json, sys, math, numpy as np
from pyproj import Transformer
from shapely.geometry import LineString, MultiLineString, shape
from shapely.ops import linemerge
rng = np.random.default_rng(1)
TER = sys.argv[1]; FIS = sys.argv[2]
T = Transformer.from_crs("EPSG:4326","EPSG:2154",always_xy=True)
fis = json.load(open(FIS))
trunk = np.array(fis["main"]["pts"], float)
# image : y vers le bas ; on passe en repère "nord en haut" (pommeau en haut de page = nord) : y -> -y
trunk[:,1] *= -1
N = 60
def resample(P, n=N):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    if d[-1] == 0: return None
    s = np.linspace(0, d[-1], n)
    return np.c_[np.interp(s, d, P[:,0]), np.interp(s, d, P[:,1])]
def norm(P):
    P = P - P.mean(0); f = np.sqrt((P**2).sum())
    return P/f if f>0 else None
Q = norm(resample(trunk))
print("fissure : %d points, longueur %.0f px, extension %.0f x %.0f px" % (len(trunk), fis["main"]["len_px"], np.ptp(trunk[:,0]), np.ptp(trunk[:,1])))

def load_lines(fn, filt=None):
    d = json.load(open(fn)); out=[]
    for f in d["features"]:
        if filt and not filt(f["properties"]): continue
        g = shape(f["geometry"])
        geoms = g.geoms if hasattr(g,"geoms") else [g]
        for l in geoms:
            xy = [T.transform(x,y) for x,y,*_ in l.coords]
            if len(xy)>1: out.append(LineString(xy))
    return out
hyd = load_lines(TER+"/bdtopo_troncon_hydrographique.json")
rte = load_lines(TER+"/bdtopo_troncon_de_route.json", lambda p: p.get("nature") in ("Chemin","Sentier","Route empierrée"))
def merged(lines):
    m = linemerge(MultiLineString(lines))
    return list(m.geoms) if hasattr(m,"geoms") else [m]
H = merged(hyd); R = merged(rte)
print("hydro : %d tronçons -> %d lignes fusionnées, %.1f km ; chemins : %d -> %d, %.1f km" % (len(hyd),len(H),sum(l.length for l in H)/1e3,len(rte),len(R),sum(l.length for l in R)/1e3))

# fenêtres glissantes
WIN = [150,200,270,360,480,640,850,1100,1500,2000,2700]
def windows(lines, tag):
    W=[]; meta=[]
    for li,l in enumerate(lines):
        L=l.length
        for w in WIN:
            if w>L*1.05: continue
            step=max(20, w*0.08); s=0.0
            while s+w <= L+1e-6:
                pts=np.array([l.interpolate(s+w*t/(N-1)).coords[0] for t in range(N)])
                q=norm(pts)
                if q is not None:
                    W.append(q); meta.append((tag,li,w,s,pts[0],pts[-1]))
                s+=step
    return np.array(W), meta
WH,MH = windows(H,"hydro"); WR,MR = windows(R,"chemin")
W = np.concatenate([WH,WR]); META = MH+MR
print("fenêtres : hydro %d, chemins %d" % (len(WH),len(WR)))

def scores(q, W):
    # H_i = q^T W_i  (2x2)
    Hm = np.einsum("nk,mnl->mkl", q, W)
    a,b,c,d = Hm[:,0,0],Hm[:,0,1],Hm[:,1,0],Hm[:,1,1]
    fro = a*a+b*b+c*c+d*d; det = a*d-b*c
    s_rot = np.sqrt(np.maximum(fro+2*det,0))          # rotation libre, sans miroir
    s_ref = np.sqrt(np.maximum(fro+2*np.abs(det),0))  # rotation + miroir (l'autre face)
    phi = np.degrees(np.arctan2(b-c, a+d))             # angle de rotation optimal (deg)
    s_0 = np.abs(a+d)                                  # rotation 0 ou 180 seulement
    return 1-s_rot**2, 1-s_ref**2, phi, 1-s_0**2
D_rot, D_ref, PHI, D_0 = scores(Q, W)
def show(title, D, k=8, extra=None):
    print("\n== %s ==" % title)
    for i in np.argsort(D)[:k]:
        tag,li,w,s,p0,p1 = META[i]
        lon0,lat0 = Transformer.from_crs("EPSG:2154","EPSG:4326",always_xy=True).transform(*p0)
        lon1,lat1 = Transformer.from_crs("EPSG:2154","EPSG:4326",always_xy=True).transform(*p1)
        print("  disp %.3f  %-6s ligne %3d  fenêtre %4d m  de %.5f,%.5f à %.5f,%.5f  rot %+6.1f°" % (D[i],tag,li,w,lat0,lon0,lat1,lon1,PHI[i]))
show("rotation libre (sans miroir)", D_rot)
show("rotation libre + miroir", D_ref)
show("page nord en haut : rotation 0/180° seulement", D_0)
mask = (np.abs(((PHI+90)%180)-90) < 15)
Dc = np.where(mask, D_rot, 9); show("rotation libre mais à ±15° de 0/180°", Dc)
best_real = D_rot.min(); best_real_ref = D_ref.min()

# hasard : fissures synthétiques (pas et angles de virage rééchantillonnés de la vraie fissure, ordre aléatoire)
seg = np.diff(resample(trunk, 80), axis=0)
lens = np.hypot(*seg.T); ang = np.arctan2(seg[:,1],seg[:,0]); turns = np.diff(ang)
turns = (turns+np.pi)%(2*np.pi)-np.pi
NS = 300; bests=[]; bests_ref=[]
for k in range(NS):
    t = rng.choice(turns, len(turns)) * rng.choice([-1,1], len(turns))
    l = rng.choice(lens, len(lens))
    a0 = ang[0]; A = a0 + np.r_[0, np.cumsum(t)]
    P = np.r_[[[0,0]], np.cumsum(np.c_[l*np.cos(A), l*np.sin(A)], axis=0)]
    q = norm(resample(P)); 
    if q is None: continue
    dr, df, _, _ = scores(q, W); bests.append(dr.min()); bests_ref.append(df.min())
bests=np.array(bests); bests_ref=np.array(bests_ref)
print("\n== Hasard (%d fissures synthétiques) ==" % len(bests))
print("meilleure disparité réelle (rot. libre) %.3f ; synthétiques : médiane %.3f, 5e centile %.3f ; fraction <= réelle : %.2f" % (best_real, np.median(bests), np.percentile(bests,5), (bests<=best_real).mean()))
print("avec miroir : réelle %.3f ; synthétiques médiane %.3f, 5e centile %.3f ; fraction <= réelle : %.2f" % (best_real_ref, np.median(bests_ref), np.percentile(bests_ref,5), (bests_ref<=best_real_ref).mean()))
# même test avec un segment droit et une sinusoïde (témoins)
for name,P in [("droite", np.c_[np.linspace(0,1,80), np.zeros(80)]), ("sinus", np.c_[np.linspace(0,1,80), 0.2*np.sin(np.linspace(0,4*np.pi,80))])]:
    dr,_,_,_ = scores(norm(resample(P)), W); print("témoin %s : meilleure disparité %.3f" % (name, dr.min()))
