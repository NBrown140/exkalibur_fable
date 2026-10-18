# A41 — carrefours de chemins autour d'Avallon (Yonne) : ruisseau, bâtiments, forêt, visibilité depuis les chemins de rempart, foncier, protections
import json, math, sys, collections, numpy as np
from shapely.geometry import shape, Point, LineString, Polygon, MultiPolygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
import shapely
D=sys.argv[1]; OUT=sys.argv[2]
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
    (la0,lo0),(la1,lo1)=obs,tgt
    d=math.hypot((la1-la0)*ky,(lo1-lo0)*kx); N=max(2,int(d/5))
    z0=z(la0,lo0)+hobs; z1=z(la1,lo1)+htgt; worst=-1e9
    for k in range(1,N):
        t=k/N; zz=z(la0+(la1-la0)*t,lo0+(lo1-lo0)*t); los=z0+(z1-z0)*t
        if zz-los>worst: worst=zz-los
    return bool(worst<0), float(round(worst,1)), int(round(d)), float(round(z(la1,lo1),1))
L=lambda nm: json.load(open(f"{D}/bdtopo_{nm}.json"))["features"]
# --- observateurs : chemins de rempart (sites classés des promenades + tours)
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
        pts=[b.interpolate(k) for k in np.arange(0,b.length,12)]
        OBS[key]=[U(p.x,p.y) for p in pts]
OBS["TH"]=[(47.48677,3.90708)]            # Tour de l'Horloge (Wikidata 47.48677,3.90708 ; BD TOPO 17 m ; sommet +25 m)
OBS["T1"]=[(47.48731,3.90839)]            # tour de 9 m rue Bocquillot (ancienne attribution TH du brief)
OBS["T2"]=[(47.48607,3.90645)]            # tour (ouest)
OBS["T3"]=[(47.48471,3.90718)]            # tour (sud, Petite Porte)
HOBS={"CAP":3,"TV":3,"PP":3,"TH":25,"T1":9,"T2":6,"T3":6}
for k,v in OBS.items(): print(k,len(v),"points, z sol=",[round(z(*p)) for p in v[:1]], file=sys.stderr)
# --- couches
roads=[f for f in L("troncon_de_route")]
paths=[f for f in roads if f["properties"].get("nature") in ("Sentier","Chemin","Route empierrée","Escalier")]
veg=L("zone_de_vegetation")
forestnat=("Forêt fermée de feuillus","Forêt fermée de conifères","Forêt fermée mixte","Forêt ouverte","Bois","Lande ligneuse","Peupleraie")
forest=unary_union([proj(shape(f["geometry"])) for f in veg if f["properties"].get("nature") in forestnat])
bats=[proj(shape(f["geometry"])) for f in L("batiment")]; btree=STRtree(bats)
hyd=[(f,proj(shape(f["geometry"]))) for f in L("troncon_hydrographique") if f["properties"].get("nature") in ("Ecoulement naturel","Ecoulement canalisé")]
hg=[h[1] for h in hyd]; htree=STRtree(hg)
cde=[(f["properties"].get("toponyme"),proj(shape(f["geometry"]))) for f in L("cours_d_eau")]
def hydname(g):
    best=None
    for nm,cg in cde:
        if cg.distance(g)<3: return nm
    return None
# foncier
parc=[]
for c in ["89025","89011","89159","89235","89306","89378","89203","89433"]:
    parc+=json.load(open(f"{D}/foncier/cadastre-{c}-parcelles.json"))["features"]
PG=[(proj(shape(f["geometry"])),f["properties"]) for f in parc]; ptree=STRtree([g for g,_ in PG])
def parcel_at(p):
    for i in ptree.query(p):
        if PG[i][0].contains(p): return PG[i][1]
    return None
def layer(nm,field):
    try: return [(proj(shape(f["geometry"])),f["properties"].get(field)) for f in json.load(open(f"{D}/foncier/{nm}.json"))["features"]]
    except Exception as e: return []
onf=layer("ONF_FORETS_PUBLIQUES__ONF_FORETS_PUBLIQUES","llib_frt"); sc=layer("patrinat_sc__sc","nom_site"); zn1=layer("patrinat_znieff1__znieff1","nom_site")
sic=layer("patrinat_sic__sic","nom_site"); zu=layer("wfs_du__zone_urba","libelle"); psc=layer("wfs_du__prescription_surf","libelle"); fp=[(proj(shape(f["geometry"])),f["properties"].get("toponyme")) for f in L("foret_publique")]
def inside(lay,p): return [nm for g,nm in lay if g.contains(p)]
# --- graphe des chemins
deg=collections.defaultdict(list)
def key(c): return (round(c[0],6),round(c[1],6))
for f in roads:
    gm=f["geometry"]; lines=gm["coordinates"] if gm["type"]=="MultiLineString" else [gm["coordinates"]]
    for cs in lines:
        for e in (cs[0],cs[-1]): deg[key(e)].append(f["properties"].get("nature"))
PATHN=("Sentier","Chemin","Route empierrée","Escalier")
TH=(47.48677,3.90708)
out=[]
for (lo,la),nats in deg.items():
    npath=sum(1 for x in nats if x in PATHN)
    if len(nats)<3 or npath<2: continue
    x,y=P(la,lo); p=Point(x,y); dT=math.hypot(x-P(*TH)[0],y-P(*TH)[1])
    if dT>2700: continue
    i=btree.nearest(p); db=bats[i].distance(p)
    j=htree.nearest(p); dh=hg[j].distance(p); hf=hyd[j][0]["properties"]; hn=hydname(hg[j])
    rec=dict(lat=round(la,5),lon=round(lo,5),deg=len(nats),nat=nats,d_TH=round(dT),az_TH=round(math.degrees(math.atan2(x-P(*TH)[0],y-P(*TH)[1]))%360),
             inforest=bool(forest.contains(p)),d_forest=round(forest.distance(p)),d_bat=round(db),d_hyd=round(dh),hyd=hn,hyd_pers=hf.get("persistance"),z=round(z(la,lo),1))
    vis={}
    for k,pts in OBS.items():
        best=None
        for o in pts:
            v=visible(o,HOBS[k],(la,lo))
            az=math.degrees(math.atan2(x-P(*o)[0],y-P(*o)[1]))%360
            if best is None or v[1]<best[1]: best=(v[0],v[1],v[2],round(az),o)
        vis[k]=best
    rec["vis"]=vis
    pa=parcel_at(p); rec["parcelle"]=(pa["id"] if pa else None); rec["commune"]=(pa["commune"] if pa else None)
    rec["onf"]=inside(onf,p)+inside(fp,p); rec["site_classe"]=inside(sc,p); rec["znieff1"]=inside(zn1,p); rec["natura"]=inside(sic,p); rec["plu"]=inside(zu,p); rec["presc"]=inside(psc,p)
    out.append(rec)
out.sort(key=lambda r:r["d_TH"])
json.dump(out,open(OUT,"w"),ensure_ascii=False)
print("jonctions (>=3 branches, >=2 chemins/sentiers, <2,7 km):",len(out))
