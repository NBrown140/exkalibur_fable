# A41 — carte des candidats autour d'Avallon (WMTS géoplateforme : Plan IGN v2 et orthophoto), sites classés en rouge
import math, sys, json, urllib.request, urllib.parse, io
from PIL import Image, ImageDraw
D=sys.argv[1]; OUT=sys.argv[2]
def tile(lat,lon,z):
    n=2**z; x=(lon+180)/360*n; y=(1-math.log(math.tan(math.radians(lat))+1/math.cos(math.radians(lat)))/math.pi)/2*n; return x,y
def fetch(layer,fmt,z,col,row):
    u=f"https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER={layer}&STYLE=normal&TILEMATRIXSET=PM&TILEMATRIX={z}&TILEROW={row}&TILECOL={col}&FORMAT={urllib.parse.quote(fmt,safe='')}"
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60); return Image.open(io.BytesIO(r.read())).convert('RGB')
def flat(c):
    if isinstance(c[0],(int,float)): return [c]
    o=[]
    for x in c: o+=flat(x)
    return o
SC=json.load(open(f"{D}/foncier/patrinat_sc__sc.json"))["features"]
def mosaic(layer,fmt,z,lat,lon,halfx,halfy,out,marks,polys):
    x,y=tile(lat,lon,z); c0,r0=int(x)-halfx,int(y)-halfy; NX,NY=2*halfx+1,2*halfy+1
    im=Image.new('RGB',(256*NX,256*NY))
    for i in range(NY):
        for j in range(NX):
            try: im.paste(fetch(layer,fmt,z,c0+j,r0+i),(256*j,256*i))
            except Exception as e: print('tile err',e,file=sys.stderr)
    d=ImageDraw.Draw(im)
    def px(la,lo):
        tx,ty=tile(la,lo,z); return (tx-c0)*256,(ty-r0)*256
    for f in polys:
        rings=f["geometry"]["coordinates"]
        if f["geometry"]["type"]=="Polygon": rings=[rings]
        for poly in rings:
            pts=[px(p[1],p[0]) for p in poly[0]]
            d.line(pts+[pts[0]],fill=(255,0,0),width=3)
    for (la,lo,lab,col) in marks:
        X,Y=px(la,lo); d.ellipse([X-7,Y-7,X+7,Y+7],outline=col,width=3); d.text((X+9,Y-7),lab,fill=col)
    mpp=156543.03*math.cos(math.radians(lat))/2**z
    d.line([(10,im.height-10),(10+500/mpp,im.height-10)],fill='yellow',width=4); d.text((12,im.height-26),'500 m',fill='yellow')
    im.save(out); print(out,im.size,f"{mpp:.2f} m/px")
marks=[(47.48677,3.90708,"TH Tour de l'Horloge",(255,0,0)),(47.4851,3.9070,"PP Petite Porte",(255,0,0)),(47.4897,3.9066,"TV Terreaux Vauban",(255,0,0)),(47.4911,3.9095,"CAP Capucins",(255,0,0)),
 (47.47590,3.91653,"G1 Grenetiere",(0,0,255)),(47.47868,3.91876,"R1 tierce PP",(0,0,255)),(47.47982,3.91740,"R2",(0,0,255)),(47.47959,3.91118,"C1 Pont Claireau",(0,0,255)),
 (47.48094,3.91263,"Rocher du Cousin",(0,160,0)),(47.48302,3.89634,"W1 foret communale",(0,0,255)),(47.48351,3.91350,"ru intermittent",(0,160,0)),(47.47559,3.91847,"la Rochette",(0,160,0))]
polys=[f for f in SC if "Rochers" in f["properties"]["nom_site"] or "Promenade" in f["properties"]["nom_site"]]
mosaic("GEOGRAPHICALGRIDSYSTEMS.PLANIGNV2","image/png",16,47.4830,3.9090,3,3,OUT+"_plan.png",marks,polys)
mosaic("ORTHOIMAGERY.ORTHOPHOTOS","image/jpeg",17,47.4790,3.9150,3,3,OUT+"_ortho.png",marks,polys)
