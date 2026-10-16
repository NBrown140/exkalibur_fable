import csv, json, math, sys, collections, numpy as np
from shapely.geometry import shape, Point
from shapely.ops import transform
from shapely.strtree import STRtree
D=sys.argv[1]; T=sys.argv[2]
m=json.load(open(f"{T}/dem20.json")); Z=np.load(f"{T}/dem20.npy")
lat0,lon0,R,step,n=m["lat0"],m["lon0"],m["R"],m["step"],m["n"]
kx=111320*math.cos(math.radians(lat0)); ky=110950
def z(lat,lon):
    i=(lat-lat0)*ky/step+R/step; j=(lon-lon0)*kx/step+R/step; i0,j0=int(i),int(j); fi,fj=i-i0,j-j0
    if i0<0 or j0<0 or i0+1>=n or j0+1>=n: return float('nan')
    return (Z[i0,j0]*(1-fi)*(1-fj)+Z[i0+1,j0]*fi*(1-fj)+Z[i0,j0+1]*(1-fi)*fj+Z[i0+1,j0+1]*fi*fj)
zt=z(lat0,lon0)
def visible(lat,lon,hobs,htgt=1.5):
    d=math.hypot((lat-lat0)*ky,(lon-lon0)*kx); N=max(2,int(d/5)); z0=zt+hobs; z1=z(lat,lon)+htgt; worst=-1e9
    for k in range(1,N):
        t=k/N; zz=z(lat0+(lat-lat0)*t,lon0+(lon-lon0)*t); worst=max(worst,zz-(z0+(z1-z0)*t))
    return worst<0, round(worst,1)
tr=lambda g: transform(lambda x,y,zz=None:((x-lon0)*kx,(y-lat0)*ky),g)
P=lambda la,lo: Point((lo-lon0)*kx,(la-lat0)*ky)
rows=list(csv.reader(open(f'{D}/pm/pm38_sel.csv',encoding='utf-8',errors='replace'),delimiter=';'))
pm=collections.defaultdict(list)
for r in rows:
    pid=f"38{r[2]}{(r[4] or '000').zfill(3)}{r[5].strip().rjust(2,'0')}{r[6].zfill(4)}"
    pm[pid].append({"nature":r[15],"denom":r[23].strip(),"lieu":r[12].strip()})
parc=[]
for c in ["38426","38314"]: parc+=json.load(open(f"{D}/cadastre-{c}-parcelles.json"))["features"]
PG=[(tr(shape(f["geometry"])),f["properties"]) for f in parc]; tree=STRtree([g for g,_ in PG])
def parcel_at(p):
    for i in tree.query(p):
        if PG[i][0].contains(p): return PG[i][1]
    return None
onf=[(tr(shape(f["geometry"])),f["properties"]) for f in json.load(open(f"{D}/ONF_FORETS_PUBLIQUES__ONF_FORETS_PUBLIQUES.json"))["features"]]
zu=[(tr(shape(f["geometry"])),f["properties"]) for f in json.load(open(f"{D}/wfs_du__zone_urba.json"))["features"]]
PUB=("COMMUNE","DEPARTEMENT","ETAT","COMMUNAUTE","SYNDICAT","REGION","CONSERVATOIRE","OFFICE")
def owner(pid):
    e=pm.get(pid)
    if not e: return "privé (pers. physique)"
    d=e[0]["denom"]
    if d.startswith("PROPRIETAIRES DU BND"): return "BND (indivision)"
    return d
J=json.load(open(f"{T}/junctions.json"))
print("Carrefours (BD TOPO, 397) classés par statut foncier ; d_tour<2400, ruisseau<120 m")
res=[]
for j in J:
    if j["d_tour"]>2400 or j["d_hyd"]>120: continue
    p=P(j["lat"],j["lon"]); pa=parcel_at(p)
    pid=pa["id"] if pa else None; own=owner(pid) if pid else "NON CADASTRÉ (voie)"
    # neighbouring parcels within 15 m
    neigh=set()
    for i in tree.query(p.buffer(15)):
        if PG[i][0].distance(p)<15: neigh.add(owner(PG[i][1]["id"]))
    inonf=[pr["llib_frt"] for g,pr in onf if g.contains(p)]
    zone=[pr["libelle"] for g,pr in zu if g.contains(p)]
    v10=visible(j["lat"],j["lon"],10); v25=visible(j["lat"],j["lon"],25)
    pub = own.startswith(PUB) or any(o.startswith(PUB) for o in neigh) or bool(inonf)
    res.append((pub,j,pid,own,neigh,inonf,zone,v10,v25))
res.sort(key=lambda r:(not r[0],r[1]["d_tour"]))
for pub,j,pid,own,neigh,inonf,zone,v10,v25 in res:
    if not pub: continue
    nat=sorted(set(e["nature"][:2].strip() for e in pm.get(pid,[])))
    print(f"{'PUB' if pub else '   '} {j['lat']:.5f},{j['lon']:.5f} d={j['d_tour']:.0f} az={j['az_tour']:.0f} deg={j['deg']} {'/'.join(j['nat'])[:28]:28s} bat={j['d_bat_full']:.0f} hyd={j['d_hyd']:.0f} | {pid} {own[:28]} {nat} voisins={sorted(neigh)} ONF={inonf} PLU={zone} vis10={v10} vis25={v25}")
print("\nNombre de carrefours privés (non listés):",sum(1 for r in res if not r[0]))
