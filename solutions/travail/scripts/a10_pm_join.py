import csv, json, math, sys, collections
from shapely.geometry import shape, Point
from shapely.ops import transform
D=sys.argv[1]; T=sys.argv[2]
lat0,lon0=45.42908,6.03081; kx=111320*math.cos(math.radians(lat0)); ky=110950
tr=lambda g: transform(lambda x,y,z=None:((x-lon0)*kx,(y-lat0)*ky),g)
U=lambda x,y:(lat0+y/ky, lon0+x/kx)
P=lambda la,lo: Point((lo-lon0)*kx,(la-lat0)*ky)
rows=list(csv.reader(open(f'{D}/pm/pm38_sel.csv',encoding='utf-8',errors='replace'),delimiter=';'))
pm=collections.defaultdict(list)
for r in rows:
    pid=f"38{r[2]}{(r[4] or '000').zfill(3)}{r[5].strip().rjust(2,'0')}{r[6].zfill(4)}"
    pm[pid].append({"nature":r[15],"suf_m2":r[16],"cont":r[13],"droit":r[17],"groupe":r[20].strip(),"forme":r[22],"denom":r[23].strip(),"lieu":r[12].strip()})
print("parcelles PM:",len(pm))
cands={"K1":"384260000B0594","K2":"384260000B0106","K3 voisines":["384260000B0728","384260000B0955","384260000B0956"],"K4":"384260000B0163","K5 voisines":["384260000B1173","384260000B2738","384260000B1969","384260000B1172"],"K6":"38314000AW0111","F_K2":"384260000B0171","F_K1":"384260000B0668","Roche_K1":"384260000B0546","F_K1var":"384260000B0636","Tour":"384260000B1505"}
for k,v in cands.items():
    for pid in (v if isinstance(v,list) else [v]):
        print(k,pid,"->",pm.get(pid,"ABSENT du fichier PM => propriétaire personne physique (privé)"))
# all parcels geometry
parc=[]
for c in ["38426","38314"]: parc+=json.load(open(f"{D}/cadastre-{c}-parcelles.json"))["features"]
PG={f["properties"]["id"]:(tr(shape(f["geometry"])),f["properties"]) for f in parc}
H=json.load(open(f"{T}/bdtopo_troncon_hydrographique.json"))["features"]
HG=[tr(shape(f["geometry"])) for f in H if f["geometry"] and f["properties"].get("nature")=="Ecoulement naturel"]
J=json.load(open(f"{T}/junctions.json"))
print("junctions sample:",J[:2] if isinstance(J,list) else list(J.items())[:2])
tour=P(45.4291,6.0308)
PUB=("COMMUNE","DEPARTEMENT","ETAT","COMMUNAUTE","SYNDICAT","REGION","CONSERVATOIRE","OFFICE")
out=[]
for pid,ents in pm.items():
    if pid not in PG: continue
    g,pr=PG[pid]
    den=ents[0]["denom"]
    if not den.startswith(PUB): continue
    d=g.distance(tour)
    if d>2300: continue
    ds=min(g.distance(h) for h in HG)
    c=g.centroid; natures=sorted(set(e["nature"] for e in ents))
    out.append((d,pid,den,pr["contenance"],natures,ds,U(c.x,c.y),ents[0]["lieu"]))
out.sort()
print("\nParcelles PUBLIQUES à moins de 2,3 km de la tour (dist tour, id, propriétaire, m2, natures, dist ruisseau, centroïde, lieu-dit):")
for o in out: print(f"  {o[0]:5.0f} m {o[1]} {o[2][:38]:38s} {o[3]:7d} m2 {','.join(n[:14] for n in o[4]):40s} ruiss {o[5]:4.0f} m {o[6][0]:.5f},{o[6][1]:.5f} {o[7]}")
json.dump([dict(d=o[0],id=o[1],owner=o[2],m2=o[3],natures=o[4],dstream=o[5],lat=o[6][0],lon=o[6][1],lieu=o[7]) for o in out],open(f"{D}/public_parcels.json","w"),ensure_ascii=False,indent=0)
