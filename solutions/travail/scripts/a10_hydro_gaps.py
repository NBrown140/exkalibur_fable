import json, math, sys, os
from shapely.geometry import shape, Point, LineString
from shapely.ops import transform, unary_union
D=sys.argv[1]; T=sys.argv[2]  # dl dir, parent terrain dir
lat0,lon0=45.42908,6.03081; kx=111320*math.cos(math.radians(lat0)); ky=110950
tr=lambda g: transform(lambda x,y,z=None:((x-lon0)*kx,(y-lat0)*ky),g)
def U(x,y): return (lat0+y/ky, lon0+x/kx)
P=lambda la,lo: Point((lo-lon0)*kx,(la-lat0)*ky)
PTS={"K1":(45.42337,6.04166),"K2":(45.42204,6.04783),"K3":(45.43359,6.04490),"K4":(45.41707,6.05150),"K5":(45.42898,6.03404),"K6":(45.41428,6.03015),"F_K2":(45.42155,6.04677),"F_K1":(45.42524,6.04063)}
parc=[]
for c in ["38426","38314"]: parc+=json.load(open(f"{D}/cadastre-{c}-parcelles.json"))["features"]
PG=[(tr(shape(f["geometry"])),f["properties"]) for f in parc]
from shapely.strtree import STRtree
tree=STRtree([g for g,_ in PG])
def parcel_at(p):
    for i in tree.query(p):
        if PG[i][0].contains(p): return PG[i][1]
    return None
H=json.load(open(f"{T}/bdtopo_troncon_hydrographique.json"))["features"]
HG=[(tr(shape(f["geometry"])),f["properties"]) for f in H if f["geometry"]]
print("attributs troncon:",sorted(HG[0][1].keys()))
B=json.load(open(f"{D}/HYDROGRAPHY_BCAE_LATEST__bcae_cours_eau.json"))["features"]
BG=[(tr(shape(f["geometry"])),f["properties"]) for f in B if f["geometry"]]
print("attributs bcae:",sorted(BG[0][1].keys()) if BG else None)
R=json.load(open(f"{T}/bdtopo_troncon_de_route.json"))["features"]
RG=[(tr(shape(f["geometry"])),f["properties"]) for f in R if f["geometry"]]
for name,(la,lo) in PTS.items():
    p=P(la,lo); print(f"\n=== {name}")
    # streams within 120 m
    for g,pr in HG:
        d=g.distance(p)
        if d<120:
            keep={k:pr.get(k) for k in ("cleabs","nature","persistance","position_par_rapport_au_sol","toponyme","statut_du_toponyme","etat_de_l_objet","origine","largeur","code_du_cours_d_eau","salinite","fictif","sens_de_l_ecoulement","navigabilite","delimitation","code_hydrographique") if pr.get(k) not in (None,"")}
            print(f"  ruisseau d={d:.0f} m len={g.length:.0f} m : {keep}")
            # sample along the stream: fraction outside any parcel
            n=int(g.length//5)+1; out=0; ids=set()
            for i in range(n+1):
                q=g.interpolate(i*g.length/n); pa=parcel_at(q)
                if pa is None: out+=1
                else: ids.add(pa["id"][-8:])
            print(f"     points hors parcelle: {out}/{n+1} ({100*out/(n+1):.0f} %) ; parcelles traversées: {sorted(ids)[:30]}")
    for g,pr in BG:
        d=g.distance(p)
        if d<150: print(f"  BCAE cours d'eau d={d:.0f} m : { {k:v for k,v in pr.items() if v not in (None,'')} }"[:400])
    # roads/paths within 30 m
    for g,pr in RG:
        d=g.distance(p)
        if d<25:
            keep={k:pr.get(k) for k in ("nature","importance","nom_1_gauche","cpx_toponyme_route_nommee","cpx_numero","acces_vehicule_leger","acces_pieton","gestionnaire","private","prive","etat_de_l_objet","largeur_de_chaussee","cpx_gestionnaire","nom_collaboratif_gauche","itineraire_vert") if pr.get(k) not in (None,"")}
            # fraction of the path outside parcels
            n=int(g.length//5)+1; out=sum(1 for i in range(n+1) if parcel_at(g.interpolate(i*g.length/n)) is None)
            print(f"  voie d={d:.0f} m len={g.length:.0f} hors-parcelle {100*out/(n+1):.0f} % : {keep}")
    # Is the point itself in a gap? neighbors
    pa=parcel_at(p); print("  parcelle du point:",pa["id"] if pa else "AUCUNE (non cadastré)")
