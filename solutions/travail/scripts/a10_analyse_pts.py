import json, math, sys, os
from shapely.geometry import shape, Point, MultiPolygon
D=sys.argv[1]
PTS={"K1":(45.42337,6.04166),"K2":(45.42204,6.04783),"K3":(45.43359,6.04490),"K4":(45.41707,6.05150),"K5":(45.42898,6.03404),"K6":(45.41428,6.03015),
"F_K2":(45.42155,6.04677),"F_K1":(45.42524,6.04063),"Roche_K1":(45.42515,6.04046),"F_K1var":(45.42422,6.04215),"Tour":(45.4291,6.0308)}
lat0,lon0=45.42908,6.03081; kx=111320*math.cos(math.radians(lat0)); ky=110950
def P(la,lo): return Point((lo-lon0)*kx,(la-lat0)*ky)
def L(fn):
    try: return json.load(open(os.path.join(D,fn)))["features"]
    except Exception as e: print("load fail",fn,e); return []
def geo(f):
    from shapely.ops import transform
    g=shape(f["geometry"]); return transform(lambda x,y,z=None:((x-lon0)*kx,(y-lat0)*ky),g)
def ispoly(f):
    return f["geometry"] and f["geometry"]["type"] in ("Polygon","MultiPolygon")
# cadastre etalab
parc=[]; 
for c in ["38426","38314"]:
    parc+=L(f"cadastre-{c}-parcelles.json")
PG=[(geo(f),f["properties"]) for f in parc]
lieux=[]
for c in ["38426","38314"]: lieux+=L(f"cadastre-{c}-lieux_dits.json")
LG=[(geo(f),f["properties"]) for f in lieux]
layers={}
for fn in sorted(os.listdir(D)):
    if fn.startswith(("ONF","patrinat","PROTECTED","wfs_du","BDTOPO_V3__foret","MESURES","CADASTRALPARCELS__PARCELLAIRE_EXPRESS__parcelle")):
        fs=L(fn); layers[fn]=[(geo(f),f["properties"]) for f in fs if ispoly(f)]
for name,(la,lo) in PTS.items():
    p=P(la,lo); print(f"\n=== {name} {la},{lo}")
    hits=[(g,pr) for g,pr in PG if g.contains(p)]
    if not hits:
        near=sorted(PG,key=lambda t:t[0].distance(p))[:4]
        print("  HORS PARCELLE (domaine non cadastré : voie / cours d'eau) ; parcelles voisines :")
        for g,pr in near: print(f"    {pr['id']} sect {pr['section']} n°{pr['numero']} {pr['contenance']} m2 d={g.distance(p):.1f} m")
    for g,pr in hits:
        ld=[q['nom'] for lg,q in LG if lg.contains(p)]
        print(f"  parcelle {pr['id']} section {pr['section']} n°{pr['numero']} contenance {pr['contenance']} m2 ({pr['contenance']/10000:.2f} ha) lieu-dit {ld} dist bord {g.exterior.distance(p) if g.geom_type=='Polygon' else min(gg.exterior.distance(p) for gg in g.geoms):.1f} m")
    for fn,items in layers.items():
        for g,pr in items:
            if g.contains(p):
                keep={k:v for k,v in pr.items() if v not in (None,"") and k not in ("geometry",)}
                s=json.dumps(keep,ensure_ascii=False); print(f"  IN {fn}: {s[:400]}")
        # nearest within 500 m
        dmin=min([(g.distance(p),pr) for g,pr in items],key=lambda t:t[0],default=None)
        if dmin and 0<dmin[0]<600:
            pr=dmin[1]; lab=pr.get('nom') or pr.get('libelle') or pr.get('typezone') or pr.get('llib_frt') or pr.get('NOM_FRT') or pr.get('nom_site') or ''
            print(f"  near {fn}: {dmin[0]:.0f} m  {lab} {pr.get('typezone','')} {pr.get('libelong','') or ''}"[:300])
