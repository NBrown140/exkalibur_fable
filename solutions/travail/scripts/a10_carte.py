# Carte du statut foncier des candidats (A10). Fond IGN Plan v2 (WMTS géoplateforme).
import sys, os, json, csv, math, collections, io, urllib.request, urllib.parse, time
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import shape
D=sys.argv[1]; T=sys.argv[2]; OUTFILE=sys.argv[3]
sys.path.insert(0,os.path.dirname(__file__))
src=open(os.path.join(os.path.dirname(__file__),'cartes_explication.py')).read().split('def europe()')[0]
src=src.replace('from geographiclib.geodesic import Geodesic','Geodesic=None').replace('G=Geodesic.WGS84','G=None'); exec(src)
DETAIL=len(sys.argv)>4 and sys.argv[4]=='detail'
if DETAIL: lat0,lat1,lon0,lon1=45.4135,45.4205,6.044,6.0605; Z=18
else: lat0,lat1,lon0,lon1=45.4075,45.4385,6.015,6.068; Z=16
m=Map(ign('ORTHOIMAGERY.ORTHOPHOTOS','image/jpeg') if DETAIL else ign('GEOGRAPHICALGRIDSYSTEMS.PLANIGNV2','image/png'),Z,lat0,lat1,lon0,lon1)
A=70 if DETAIL else 110
im=m.im.convert('RGBA'); ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
def ring(coords): return [m.px(c[1],c[0]) for c in coords]
def fillpoly(g,fill,outline=None,w=2):
    polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
    for p in polys:
        d.polygon(ring(p.exterior.coords),fill=fill,outline=outline,width=w)
        for i in p.interiors: d.polygon(ring(i.coords),fill=(0,0,0,0))
# ownership
rows=list(csv.reader(open(f'{D}/pm/pm38_sel.csv',encoding='utf-8',errors='replace'),delimiter=';'))
pm={}
for r in rows:
    pid=f"38{r[2]}{(r[4] or '000').zfill(3)}{r[5].strip().rjust(2,'0')}{r[6].zfill(4)}"; pm.setdefault(pid,r[23].strip())
parc=[]
for c in ["38426","38314"]: parc+=json.load(open(f"{D}/cadastre-{c}-parcelles.json"))["features"]
PUB=("COMMUNE","DEPARTEMENT","ETAT","COMMUNAUTE","SYNDICAT","REGION")
for f in parc:
    g=shape(f["geometry"]); b=g.bounds
    if b[2]<lon0 or b[0]>lon1 or b[3]<lat0 or b[1]>lat1: continue
    o=pm.get(f["properties"]["id"])
    if o and o.startswith(PUB): fillpoly(g,(30,120,255,A),(0,60,200,255),3 if DETAIL else 1)
    elif o and o.startswith("PROPRIETAIRES DU BND"): fillpoly(g,(255,170,0,A),(200,120,0,255),3 if DETAIL else 1)
    elif o: fillpoly(g,(160,60,200,70),None,1)   # autres personnes morales
# ONF
for f in json.load(open(f"{D}/ONF_FORETS_PUBLIQUES__ONF_FORETS_PUBLIQUES.json"))["features"]:
    g=shape(f["geometry"]); polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
    for p in polys: d.line(ring(p.exterior.coords)+[ring(p.exterior.coords)[0]],fill=(0,110,0,255),width=5)
# ZNIEFF 1, ENS, MH
for f in json.load(open(f"{D}/patrinat_znieff1__znieff1.json"))["features"]:
    if f["properties"]["nom_site"]=="Marais d'Avallon": fillpoly(shape(f["geometry"]),(0,0,0,0),(200,0,120,255),4)
for f in json.load(open(f"{D}/ens/ens_locaux_obs.geojson"))["features"]:
    if f["properties"]["id"]=="SL151": fillpoly(shape(f["geometry"]),(255,0,0,50),(220,0,0,255),4)
for f in json.load(open(f"{D}/wfs_du__prescription_surf.json"))["features"]:
    if f["properties"].get("txt")=="AC1" and f["geometry"]:
        g=shape(f["geometry"]); polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
        for p in polys: m.poly(ring(p.exterior.coords),(120,60,0),3,dash=(12,8)) if False else d.line(ring(p.exterior.coords),fill=(120,60,0,255),width=3)
# streams
for f in json.load(open(f"{T}/bdtopo_troncon_hydrographique.json"))["features"]:
    if f["geometry"] and f["properties"].get("nature")=="Ecoulement naturel":
        d.line(ring(shape(f["geometry"]).coords),fill=(0,140,255,255),width=3)
im=Image.alpha_composite(im,ov).convert('RGB'); m.im=im; m.d=ImageDraw.Draw(im)
# candidates
C=[("K1",45.42337,6.04166,'#d40000'),("K2",45.42204,6.04783,'#d40000'),("K3",45.43359,6.04490,'#d40000'),("K4",45.41707,6.05150,'#d40000'),("K5",45.42898,6.03404,'#d40000'),("K6",45.41428,6.03015,'#d40000'),("N1",45.41630,6.05584,'#006400')]
for n,la,lo,c in C: m.mark(la,lo,n,c,r=9,fs=26,bold=True,dx=(-60 if n=="N1" else 10),dy=(-40 if n=="N1" else -12))
for n,la,lo in [("fouille K1",45.42524,6.04063),("fouille K2",45.42155,6.04677),("fouille K4",45.41692,6.05068),("fouille N1",45.41648,6.05636)]:
    m.mark(la,lo,n,'#ffffff',r=6,fs=22 if DETAIL else 18,dx=8,dy=-28 if DETAIL else 4)
m.mark(45.4291,6.0308,"Tour d'Avalon",'#000000',r=10,fs=26,star=True,bold=True,dx=14,dy=-30)
if DETAIL:
    th=json.load(open(f'{D}/k4_thalweg.json'))
    for t in th:
        x,y=m.px(t[3],t[4]); m.d.ellipse([x-3,y-3,x+3,y+3],fill=(0,40,160))
    for sname,la,lo,txt,dx,dy in [('r81',45.41683,6.05051,'ressaut +1,9 m (s=+81)',-120,30),('r1',45.41682,6.05150,'ressaut +0,6 m (s=+1)',10,30),('r371',45.41639,6.05619,'ressaut +1,8 m, pente 97 % (s=-371)',10,30)]:
        m.mark(la,lo,txt,'#ff8c00',r=8,fs=22,bold=True,dx=dx,dy=dy)
    m.text(20,im.height-140,'Trait bleu foncé : thalweg réel (RGE ALTI 1 m) du ruisseau de Rebouchet ; orange : ressauts rocheux candidats pour la grande roche.',18)
m.legend([('#1e78ff','Parcelle communale / publique (DGFiP 2025)'),('#ffaa00','Bien non délimité (indivision privée)'),('#a03cc8','Autre personne morale (EDF, GF, SCI...)'),('#006e00','Forêt relevant du régime forestier (ONF)'),('#dc0000','ENS local « Marais d\'Avallon » (CD38)'),('#c80078','ZNIEFF 1 « Marais d\'Avallon »'),('#783c00','Abords du monument historique (500 m)'),('#008cff','Ruisseaux (BD TOPO)')],20,20,fs=20,w=620)
m.text(20,im.height-110,"Sans couleur : parcelles de personnes physiques (privé). Fond : "+("orthophoto IGN." if DETAIL else "IGN Plan v2."),18)
m.scale(0.2 if DETAIL else 0.5)
im.save(OUTFILE,quality=92); print("saved",OUTFILE,im.size)
