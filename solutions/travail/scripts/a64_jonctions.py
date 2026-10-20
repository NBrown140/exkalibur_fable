import json, math, collections
import numpy as np
from shapely.geometry import shape, Point
from shapely.strtree import STRtree
from shapely.ops import transform as stransform
from scipy import ndimage
M=json.load(open("dem25.json")); Z=np.load("dem25.npy")
lat0,lon0,kx,ky=M["lat0"],M["lon0"],M["kx"],M["ky"]; R,step=M["R"],M["step"]
def xy(lo,la,*a): return ((np.asarray(lo)-lon0)*kx,(np.asarray(la)-lat0)*ky)
def ll(x,y): return lat0+y/ky, lon0+x/kx
def load(n): return [(f["properties"],stransform(xy,shape(f["geometry"]))) for f in json.load(open(n))["features"] if f["geometry"]]
roads=load("troncon_de_route.json"); hydro=load("troncon_hydrographique.json"); bat=load("batiment.json")
onf=[g for p,g in load("ONF_FORETS_PUBLIQUES.json")]+[g for p,g in load("foret_publique.json")]
veg=load("zone_de_vegetation.json"); forest=[g for p,g in veg if p["nature"] in ("Bois","Forêt fermée de feuillus","Forêt fermée mixte","Forêt fermée de conifères","Forêt ouverte")]
# nœuds
deg=collections.defaultdict(list)
for p,g in roads:
    if p.get("fictif"): continue
    for line in (g.geoms if g.geom_type.startswith("Multi") else [g]):
        cs=list(line.coords)
        for c in (cs[0],cs[-1]): deg[(round(c[0]/1.0),round(c[1]/1.0))].append(p["nature"])
J=[(k,v) for k,v in deg.items() if len(v)>=3]
hyd=[g for p,g in hydro if p.get("nature") in ("Ecoulement naturel",)]; th=STRtree(hyd)
hydp=[(p,g) for p,g in hydro if p.get("nature")=="Ecoulement naturel"]
bg=[g for p,g in bat]; tb=STRtree(bg); tf=STRtree(forest)
def zat(x,y):
    i=(np.asarray(y)+R)/step; j=(np.asarray(x)+R)/step
    return ndimage.map_coordinates(Z,[np.atleast_1d(i),np.atleast_1d(j)],order=1,mode="nearest")
RE,K=6371000.0,0.13
def margin(xo,yo,zo,xt,yt,zt=0.0):
    D=math.hypot(xt-xo,yt-yo); s=np.arange(30,D-25,12.5)
    if len(s)==0: return 90
    px=xo+(xt-xo)*s/D; py=yo+(yt-yo)*s/D
    zz=zat(px,py)-s*s*(1-K)/(2*RE)
    zT=zat(xt,yt)[0]-D*D*(1-K)/(2*RE)+zt
    a_t=math.degrees(math.atan2(zT-zo,D)); a_r=np.degrees(np.arctan2(zz-zo,s)).max()
    return a_t-a_r
OBS={"tour":xy(6.0308,45.4291),"rue":xy(6.03118,45.42977)}
OBSZ={k:(float(v[0]),float(v[1]),float(zat(*v)[0])+(10.0 if k=="tour" else 1.7)) for k,v in OBS.items()}
rows=[]
for (x,y),nat in J:
    if math.hypot(x,y)>3400: continue
    P=Point(x,y)
    dh=min(P.distance(hyd[i]) for i in th.query(P.buffer(400))) if len(th.query(P.buffer(400))) else 999
    near=[hydp[i][0].get("persistance") for i in th.query(P.buffer(dh+1))] if dh<999 else []
    qb=tb.query(P.buffer(600)); db=min((P.distance(bg[i]) for i in qb),default=999)
    pub=any(g.contains(P) for g in onf)
    inF=any(forest[i].contains(P) for i in tf.query(P))
    ring=[Point(x+100*math.cos(a),y+100*math.sin(a)) for a in np.linspace(0,2*math.pi,24,endpoint=False)]
    fr=np.mean([any(forest[i].contains(q) for i in tf.query(q)) for q in ring])
    m={k:margin(o[0],o[1],o[2],x,y) for k,o in OBSZ.items()}
    d={k:math.hypot(x-o[0],y-o[1]) for k,o in OBSZ.items()}
    az={k:(math.degrees(math.atan2(x-o[0],y-o[1]))+360)%360 for k,o in OBSZ.items()}
    la,lo=ll(x,y)
    rows.append(dict(lat=round(la,5),lon=round(lo,5),x=x,y=y,nat=sorted(collections.Counter(nat).items()),d_hydro=round(dh),perm=("Permanent" in near),d_bat=round(db),public=pub,in_forest=inF,forest_ring=round(fr,2),
        vis_tour=round(m["tour"],2),vis_rue=round(m["rue"],2),d_tour=round(d["tour"]),d_rue=round(d["rue"]),az_tour=round(az["tour"],1),az_rue=round(az["rue"],1)))
json.dump(rows,open("junctions.json","w"),ensure_ascii=False)
print("jonctions (<=3,4 km):",len(rows))
f=lambda r: (r["vis_tour"]>0 or r["vis_rue"]>0) and r["d_hydro"]<=100 and r["public"] and r["d_bat"]>=100
ok=[r for r in rows if f(r)]
print("visibles:",sum(r["vis_tour"]>0 or r["vis_rue"]>0 for r in rows)," ruisseau<=100m:",sum(r["d_hydro"]<=100 for r in rows)," public:",sum(r["public"] for r in rows)," bat>=100m:",sum(r["d_bat"]>=100 for r in rows))
print("PASSENT LES 4 FILTRES:",len(ok))
for r in sorted(ok,key=lambda r:r["d_tour"]): print(r["lat"],r["lon"],"d_tour",r["d_tour"],"az",r["az_tour"],"| rue",r["d_rue"],r["az_rue"],"| vis",r["vis_tour"],r["vis_rue"],"| eau",r["d_hydro"],"perm" if r["perm"] else "interm","| bat",r["d_bat"],"| foret",r["in_forest"],r["forest_ring"],"|",r["nat"])
