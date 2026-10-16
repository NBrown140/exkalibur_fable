import csv, json, math, sys, collections
from shapely.geometry import shape, Point
from shapely.ops import transform, unary_union
D=sys.argv[1]; T=sys.argv[2]
lat0,lon0=45.42908,6.03081; kx=111320*math.cos(math.radians(lat0)); ky=110950
tr=lambda g: transform(lambda x,y,z=None:((x-lon0)*kx,(y-lat0)*ky),g)
U=lambda x,y:(lat0+y/ky, lon0+x/kx)
P=lambda la,lo: Point((lo-lon0)*kx,(la-lat0)*ky)
rows=list(csv.reader(open(f'{D}/pm/pm38_sel.csv',encoding='utf-8',errors='replace'),delimiter=';'))
pm=collections.defaultdict(list)
for r in rows:
    pid=f"38{r[2]}{(r[4] or '000').zfill(3)}{r[5].strip().rjust(2,'0')}{r[6].zfill(4)}"
    pm[pid].append({"nature":r[15],"suf":r[16],"denom":r[23].strip(),"lieu":r[12].strip()})
parc=[]
for c in ["38426","38314"]: parc+=json.load(open(f"{D}/cadastre-{c}-parcelles.json"))["features"]
PG={f["properties"]["id"]:(tr(shape(f["geometry"])),f["properties"]) for f in parc}
onf=json.load(open(f"{D}/ONF_FORETS_PUBLIQUES__ONF_FORETS_PUBLIQUES.json"))["features"]
tour=P(45.4291,6.0308)
for f in onf:
    g=tr(shape(f["geometry"])); pr=f["properties"]
    print(f"\nONF {pr.get('llib_frt')} {pr.get('iidtn_frt')} domaniale={pr.get('cdom_frt')} surface={g.area/1e4:.1f} ha dist tour={g.distance(tour):.0f} m centroid={U(g.centroid.x,g.centroid.y)}")
    for pid,(pg,pp) in PG.items():
        if pg.intersects(g):
            inter=pg.intersection(g).area
            if inter/pg.area>0.3:
                own=pm.get(pid); den=sorted(set(e['denom'] for e in own)) if own else ["(personne physique)"]
                nat=sorted(set(e['nature'][:14] for e in own)) if own else []
                print(f"   {pid} {pp['contenance']:7d} m2 {inter/pg.area*100:3.0f}% in ONF | {den} {nat} {own[0]['lieu'] if own else ''}")
print("\n== Parcelles de la COMMUNE DE PONTCHARRA situées à Saint-Maximin (426):")
for pid,ents in pm.items():
    if pid.startswith("38426") and ents[0]['denom']=="COMMUNE DE PONTCHARRA":
        g,pp=PG.get(pid,(None,None)); c=g.centroid if g else None
        print(f"   {pid} {pp['contenance'] if pp else '?'} m2 {sorted(set(e['nature'] for e in ents))} {ents[0]['lieu']} {U(c.x,c.y) if c else ''} dist tour {g.distance(tour) if g else 0:.0f} m")
print("\n== Parcelles publiques boisées/landes/eaux > 500 m2, 300 m < d < 2300 m de la tour:")
PUB=("COMMUNE","DEPARTEMENT","ETAT","COMMUNAUTE","SYNDICAT","REGION","CONSERVATOIRE","OFFICE")
H=json.load(open(f"{T}/bdtopo_troncon_hydrographique.json"))["features"]
HG=[tr(shape(f["geometry"])) for f in H if f["geometry"] and f["properties"].get("nature")=="Ecoulement naturel"]
for pid,ents in pm.items():
    den=ents[0]['denom']
    if not den.startswith(PUB) or pid not in PG: continue
    g,pp=PG[pid]; d=g.distance(tour)
    nats=set(e['nature'][:2].strip() for e in ents)
    if 300<d<2300 and pp['contenance']>500 and nats & {"B","BS","BT","BR","L","E","BO","BF","BM","BP"}:
        c=g.centroid; ds=min(g.distance(h) for h in HG)
        print(f"   {d:5.0f} m {pid} {den[:34]:34s} {pp['contenance']:7d} m2 {sorted(set(e['nature'] for e in ents))} ruisseau {ds:4.0f} m {U(c.x,c.y)[0]:.5f},{U(c.x,c.y)[1]:.5f} {ents[0]['lieu']}")
