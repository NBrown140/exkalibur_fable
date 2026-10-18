# A41 — constructions des 3e/11e heures (équinoxe, lat 47,49 : tierce 126,4°, 11e heure 258,8°) depuis chaque chemin de rempart d'Avallon ;
# visibilité des ruisseaux ; carrefours dans l'anneau de 10 stades ; distance aux sites classés
import json, math, sys, numpy as np
from shapely.geometry import shape, Point, LineString
import shapely
D=sys.argv[1]; J=json.load(open(sys.argv[2]))
m=json.load(open(f"{D}/dem25.json")); Z=np.load(f"{D}/dem25.npy")
lat0,lon0,R,step,n=m["lat0"],m["lon0"],m["R"],m["step"],m["n"]
kx=111320*math.cos(math.radians(lat0)); ky=110950
def P(la,lo): return ((lo-lon0)*kx,(la-lat0)*ky)
def U(x,y): return (lat0+y/ky, lon0+x/kx)
def proj(g): return shapely.transform(g, lambda a: np.column_stack([(a[:,0]-lon0)*kx,(a[:,1]-lat0)*ky]))
def z(la,lo):
    i=(la-lat0)*ky/step+R/step; j=(lo-lon0)*kx/step+R/step; i0,j0=int(i),int(j); fi,fj=i-i0,j-j0
    if i0<0 or j0<0 or i0+1>=n or j0+1>=n: return float('nan')
    return Z[i0,j0]*(1-fi)*(1-fj)+Z[i0+1,j0]*fi*(1-fj)+Z[i0,j0+1]*(1-fi)*fj+Z[i0+1,j0+1]*fi*fj
def visible(obs,hobs,tgt,htgt=1.5):
    (la0,lo0),(la1,lo1)=obs,tgt; d=math.hypot((la1-la0)*ky,(lo1-lo0)*kx); N=max(2,int(d/5))
    z0=z(la0,lo0)+hobs; z1=z(la1,lo1)+htgt; worst=-1e9
    for k in range(1,N):
        t=k/N; zz=z(la0+(la1-la0)*t,lo0+(lo1-lo0)*t); worst=max(worst,zz-(z0+(z1-z0)*t))
    return worst<0, worst
def flat(c):
    if isinstance(c[0],(int,float)): return [c]
    o=[]
    for x in c: o+=flat(x)
    return o
SC=json.load(open(f"{D}/foncier/patrinat_sc__sc.json"))["features"]
OBS={}
for f in SC:
    nm=f["properties"]["nom_site"]
    if "Promenade" in nm:
        key={"Promenade Des Capucins A Avallon":"CAP","Promenade Des Terreaux Vauban A Avallon":"TV","Promenade De La Petite Porte A Avallon":"PP"}[nm]
        g=proj(shape(f["geometry"])); b=g.boundary
        OBS[key]=[U(p.x,p.y) for p in [b.interpolate(k) for k in np.arange(0,b.length,12)]]
    if "Rochers" in nm: ROCH=proj(shape(f["geometry"]))
OBS["TH"]=[(47.48677,3.90708)]; OBS["T1"]=[(47.48731,3.90839)]; OBS["T3"]=[(47.48471,3.90718)]
HOBS={"CAP":3,"TV":3,"PP":3,"TH":25,"T1":9,"T3":6}
AZ3,AZ11=126.4,258.8
def dest(o,az,d):
    x,y=P(*o); return U(x+d*math.sin(math.radians(az)), y+d*math.cos(math.radians(az)))
def dist(a,b): return math.hypot((a[0]-b[0])*ky,(a[1]-b[1])*kx)
print("=== Points de tierce (126,4°) et de la 11e heure (258,8°) depuis chaque rempart ; carrefour le plus proche ===")
for k,pts in OBS.items():
    # observer = centroid of the promenade (and the extreme points) 
    c=(sum(p[0] for p in pts)/len(pts), sum(p[1] for p in pts)/len(pts))
    for r in (1005,1068):
        t3=dest(c,AZ3,r); t11=dest(c,AZ11,r)
        near=sorted(J,key=lambda j:dist((j["lat"],j["lon"]),t3))[:2]
        v=visible(c,HOBS[k],t3)
        print(f"{k:3s} r={r} tierce -> {t3[0]:.5f},{t3[1]:.5f} z={z(*t3):.0f} vis={v[0]}({v[1]:+.0f}) | 11e -> {t11[0]:.5f},{t11[1]:.5f} z={z(*t11):.0f} | carrefours proches: "+"; ".join(f"{j['lat']:.5f},{j['lon']:.5f} à {dist((j['lat'],j['lon']),t3):.0f} m (ruis {j['d_hyd']} m, bât {j['d_bat']} m, vis {j['vis'][k][0]})" for j in near))
print("\n=== Carrefours dans l'anneau 950-1120 m d'un rempart et dans le secteur 90-140° (soleil du matin) ===")
for k,pts in OBS.items():
    for j in J:
        best=min(((dist((j["lat"],j["lon"]),o),o) for o in pts),key=lambda t:t[0])
        d,o=best; az=math.degrees(math.atan2(P(j["lat"],j["lon"])[0]-P(*o)[0],P(j["lat"],j["lon"])[1]-P(*o)[1]))%360
        if 950<=d<=1120 and 90<=az<=140:
            print(f"{k:3s} d={d:.0f} az={az:.0f} {j['lat']:.5f},{j['lon']:.5f} {'/'.join(x[:4] for x in j['nat'])} ruis={j['d_hyd']}({j['hyd']}) bât={j['d_bat']} forêt={'in' if j['inforest'] else j['d_forest']} vis={j['vis'][k][0]}({j['vis'][k][1]:+.0f}) sc_roch={ROCH.distance(Point(P(j['lat'],j['lon']))):.0f}m plu={j['plu'][:1]}")
print("\n=== Visibilité des ruisseaux depuis PP (3 m) et TH (25 m) : tronçons avec points visibles ===")
H=json.load(open(f"{D}/bdtopo_troncon_hydrographique.json"))["features"]
cde=[(f["properties"].get("toponyme"),proj(shape(f["geometry"]))) for f in json.load(open(f"{D}/bdtopo_cours_d_eau.json"))["features"]]
vis_pts=[]
cPP=OBS["PP"]; cTH=OBS["TH"][0]
for f in H:
    if f["properties"].get("nature")!="Ecoulement naturel": continue
    g=proj(shape(f["geometry"])); nm=next((nmm for nmm,cg in cde if cg.distance(g)<3),None)
    nn=max(2,int(g.length/15)); seg=[]
    for q in range(nn+1):
        p=g.interpolate(q/nn,normalized=True); la,lo=U(p.x,p.y)
        d=dist((la,lo),cTH)
        if d>2600 or d<80: continue
        vPP=any(visible(o,3,(la,lo))[0] for o in cPP[::4]); vTH=visible(cTH,25,(la,lo))[0]
        if vPP or vTH:
            az=math.degrees(math.atan2(p.x-P(*cTH)[0],p.y-P(*cTH)[1]))%360
            seg.append((round(la,5),round(lo,5),round(d),round(az),vPP,vTH)); vis_pts.append(((la,lo),nm))
    if seg:
        print(f"{nm or '-'} {f['properties'].get('persistance')} visibles={len(seg)}/{nn+1} d={min(s[2] for s in seg)}-{max(s[2] for s in seg)} az={min(s[3] for s in seg)}-{max(s[3] for s in seg)} PP={sum(s[4] for s in seg)} TH={sum(s[5] for s in seg)} ex={seg[0][:2]}")
print("\n=== Carrefours à <100 m d'un point de ruisseau visible (bât>60 m) ===")
for j in J:
    if j["d_bat"]<60: continue
    b=min((dist((j["lat"],j["lon"]),p) for p,_ in vis_pts),default=9e9)
    if b<100: print(f"{j['lat']:.5f},{j['lon']:.5f} dTH={j['d_TH']} azTH={j['az_TH']} {'/'.join(x[:4] for x in j['nat'])} ruis={j['d_hyd']}({j['hyd']}) bât={j['d_bat']} vis_jonction={ {k:v[0] for k,v in j['vis'].items()} } ruisseau_visible_à={b:.0f} m sc_roch={ROCH.distance(Point(P(j['lat'],j['lon']))):.0f}m")
