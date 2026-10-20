# Cartes de terrain de l'énigme 12 en PDF géoréférencé (GeoPDF) pour Avenza Maps, plus les repères en KML.
# Usage : python3 carte_avenza_e12.py  → solutions/carte_terrain/E12_*.pdf et E12_reperes.kml
import math, os, io, subprocess, sys, time, urllib.request, urllib.parse
from PIL import Image, ImageDraw, ImageFont, ImageChops
from geographiclib.geodesic import Geodesic
G=Geodesic.WGS84
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','carte_terrain')
TMP=os.environ.get('TMPDIR','/tmp')
FONT='/System/Library/Fonts/Supplemental/Arial.ttf'; FONTB='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
def F(s,b=False): return ImageFont.truetype(FONTB if b else FONT,s)
R=20037508.342789244

def ign(layer,fmt):
    return lambda z,c,r: f'https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER={layer}&STYLE=normal&TILEMATRIXSET=PM&TILEMATRIX={z}&TILEROW={r}&TILECOL={c}&FORMAT={urllib.parse.quote(fmt,safe="")}'
PLAN=ign('GEOGRAPHICALGRIDSYSTEMS.PLANIGNV2','image/png')
ORTHO=ign('HR.ORTHOIMAGERY.ORTHOPHOTOS','image/jpeg')
OMBRE=ign('IGNF_LIDAR-HD_MNT_ELEVATION.ELEVATIONGRIDCOVERAGE.SHADOW','image/png')

def get(u):
    for k in range(4):
        try:
            return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (exkalibur-doc)'}),timeout=60).read())).convert('RGB')
        except Exception as e:
            print('retry',k,u[-60:],e,file=sys.stderr); time.sleep(1+k)
    raise RuntimeError('tuile introuvable : '+u)

def gpx(lat,lon,z):
    # pixel global (tuiles de 256 px) au zoom z
    n=256*2**z
    return (lon+180)/360*n,(1-math.log(math.tan(math.radians(lat))+1/math.cos(math.radians(lat)))/math.pi)/2*n

def mosaic(src,z,x0,y0,x1,y1,size):
    # assemble les tuiles couvrant [x0,x1]×[y0,y1] (pixels globaux au zoom z) et rééchantillonne à `size`
    c0,r0,c1,r1=int(x0//256),int(y0//256),int(x1//256),int(y1//256)
    im=Image.new('RGB',(256*(c1-c0+1),256*(r1-r0+1)))
    for r in range(r0,r1+1):
        for c in range(c0,c1+1): im.paste(get(src(z,c,r)),(256*(c-c0),256*(r-r0)))
    box=(x0-256*c0,y0-256*r0,x1-256*c0,y1-256*r0)
    return im.resize(size,Image.LANCZOS,box=box)

class Carte:
    def __init__(s,lat0,lat1,lon0,lon1,z,fond,ombre_z,ombre_poids):
        s.z=z
        x0,y0=gpx(lat1,lon0,z); x1,y1=gpx(lat0,lon1,z)
        s.x0,s.y0=math.floor(x0),math.floor(y0); s.x1,s.y1=math.ceil(x1),math.ceil(y1)
        size=(s.x1-s.x0,s.y1-s.y0)
        s.im=mosaic(fond,z,s.x0,s.y0,s.x1,s.y1,size)
        if ombre_poids:
            k=2**(z-ombre_z)
            sh=mosaic(OMBRE,ombre_z,s.x0/k,s.y0/k,s.x1/k,s.y1/k,size)
            # ombrage multiplié : le relief du LiDAR apparaît sous la forêt
            sh=Image.blend(Image.new('RGB',size,'white'),sh,ombre_poids)
            s.im=ImageChops.multiply(s.im,sh)
        s.d=ImageDraw.Draw(s.im)
        s.mpp=2*R/(256*2**z)*math.cos(math.radians((lat0+lat1)/2))
    def px(s,lat,lon):
        x,y=gpx(lat,lon,s.z); return x-s.x0,y-s.y0
    def ullr(s):
        res=2*R/(256*2**s.z)
        return s.x0*res-R, R-s.y0*res, s.x1*res-R, R-s.y1*res
    def text(s,x,y,t,fs,color='black',bold=False,halo='white',hw=3):
        f=F(fs,bold)
        s.d.text((x,y),t,font=f,fill=color,stroke_width=hw,stroke_fill=halo)
    def ligne(s,pts,color,w,dash=None,halo=None):
        p=[s.px(*q) for q in pts]
        if halo: s._poly(p,halo,w+4,dash)
        s._poly(p,color,w,dash)
    def _poly(s,p,color,w,dash):
        if not dash: s.d.line(p,fill=color,width=w,joint='curve'); return
        on,off=dash
        for a,b in zip(p[:-1],p[1:]):
            L=math.hypot(b[0]-a[0],b[1]-a[1]); t=0
            while t<L:
                e=min(t+on,L); s.d.line([(a[0]+(b[0]-a[0])*t/L,a[1]+(b[1]-a[1])*t/L),(a[0]+(b[0]-a[0])*e/L,a[1]+(b[1]-a[1])*e/L)],fill=color,width=w); t+=on+off
    def point(s,lat,lon,label,color,r,fs,dx,dy,forme='rond',bold=False,halo='white'):
        x,y=s.px(lat,lon)
        if forme=='etoile':
            pts=[(x+r*1.9*math.cos(math.radians(-90+36*i))*(1 if i%2==0 else .45),y+r*1.9*math.sin(math.radians(-90+36*i))*(1 if i%2==0 else .45)) for i in range(10)]
            s.d.polygon(pts,fill=color,outline='white',width=2)
        elif forme=='croix':
            s.d.ellipse([x-r-3,y-r-3,x+r+3,y+r+3],fill='white')
            s.d.line([(x-r,y-r),(x+r,y+r)],fill=color,width=max(3,r//2)); s.d.line([(x-r,y+r),(x+r,y-r)],fill=color,width=max(3,r//2))
        elif forme=='carre':
            s.d.rectangle([x-r,y-r,x+r,y+r],fill=color,outline='white',width=2)
        else:
            s.d.ellipse([x-r,y-r,x+r,y+r],fill=color,outline='white',width=3)
        if label: s.text(x+dx,y+dy,label,fs,color,bold,halo)
    def echelle(s,m,x,y,fs):
        L=m/s.mpp
        s.d.rectangle([x-12,y-fs-16,x+L+12,y+16],fill='white',outline='black',width=2)
        s.d.line([(x,y),(x+L,y)],fill='black',width=6); s.d.line([(x,y-10),(x,y+6)],fill='black',width=3); s.d.line([(x+L,y-10),(x+L,y+6)],fill='black',width=3)
        s.text(x,y-fs-12,f'{m:g} m',fs,'black',True,hw=0)
    def nord(s,x,y,h):
        s.d.polygon([(x,y-h),(x-h*.35,y+h*.3),(x,y+h*.1),(x+h*.35,y+h*.3)],fill='black',outline='white')
        s.text(x-h*.22,y+h*.35,'N',int(h*.55),'black',True)
    def cartouche(s,x,y,lignes,fs,w):
        h=int(fs*1.35)
        s.d.rectangle([x,y,x+w,y+h*len(lignes)+20],fill=(255,255,255),outline='black',width=3)
        for i,(t,c,b) in enumerate(lignes): s.text(x+16,y+10+i*h,t,fs,c,b,hw=0)
    def geopdf(s,nom,titre):
        os.makedirs(OUT,exist_ok=True)
        png=os.path.join(TMP,nom+'.png'); tif=os.path.join(TMP,nom+'.tif'); pdf=os.path.join(OUT,nom+'.pdf')
        s.im.save(png)
        ulx,uly,lrx,lry=s.ullr()
        subprocess.run(['gdal_translate','-q','-of','GTiff','-a_srs','EPSG:3857','-a_ullr',str(ulx),str(uly),str(lrx),str(lry),png,tif],check=True)
        if os.path.exists(pdf): os.remove(pdf)
        subprocess.run(['gdal_translate','-q','-of','PDF','-co','GEO_ENCODING=ISO32000','-co','COMPRESS=JPEG','-co','JPEG_QUALITY=88',
                        '-co','DPI=300','-co','TILED=YES','-co',f'TITLE={titre}','-co','CREATOR=exkalibur_fable',tif,pdf],check=True)
        print(nom, s.im.size, f'{s.mpp:.2f} m/px', f'{os.path.getsize(pdf)/1e6:.1f} Mo')

# --- repères (coordonnées de 00_SOLUTION_FINALE.md et 12_ad_vitam_aeternam.md) ---
TOUR=(45.4291,6.0308); RUE=(45.42977,6.03118); BAYARD=(45.42341,6.01857)
K1=(45.42337,6.04166); RUIS=(45.42380,6.04230); MAISON=(45.42402,6.04375)
M1=(45.42397,6.04181); M2=(45.42496,6.04075); M3=(45.42364,6.04402); M4=(45.42288,6.04469); M7=(45.42523,6.04052)
SOUCHE_LIDAR=(45.42293,6.04481)
F1A=(45.42503,6.04092); F1B=(45.42295,6.04486); F2=(45.42404,6.04198); F_M3=(45.42371,6.04419)
K4=(45.41707,6.05150); K4R=(45.41678,6.05047); F3=(45.41685,6.05064)
N1=(45.41630,6.05584); N1R=(45.41639,6.05619); F4=(45.41646,6.05636)
K2=(45.42204,6.04783)
ROUGE='#d0021b'; BLEU='#1f5fbf'; ORANGE='#e67e00'; OR='#b8860b'; GRIS='#555555'

def dep(p,az,m): g=G.Direct(p[0],p[1],az,m); return (g['lat2'],g['lon2'])

def vecteur(c,roche,fs):
    # 10 pas N, 10 pas E (souche), 8 pas plein est (coffre), pas de 0,75 m
    a=dep(roche,0,7.5); b=dep(a,90,7.5); f=dep(b,90,6)
    c.ligne([roche,a,b],'#ffffff',5,halo='black'); c.ligne([b,f],ROUGE,5,halo='white')
    c.point(*b,'','#ffffff',6,fs,0,0)

def vue_ensemble():
    c=Carte(45.4130,45.4325,6.0135,6.0605,17,PLAN,17,0.45)
    fs=30
    c.ligne([BAYARD,RUIS],'#7a3fbf',4,dash=(22,14),halo='white')
    x,y=c.px(*dep(BAYARD,90,900)); c.text(x-200,y+14,'10 stades plein est du château Bayard (1 850 m)',24,'#7a3fbf',True)
    c.ligne([TOUR,K1],OR,4,dash=(12,10),halo='white')
    x,y=c.px(*dep(TOUR,127,560)); c.text(x+16,y-6,'1 060 m, cap 127°',24,OR,True)
    c.point(*TOUR,"Tour d'Avalon (chemin de rempart)",OR,13,fs+2,-430,-50,'etoile',True)
    c.point(*RUE,'Rue du Rempart','black',7,24,14,-30)
    c.point(*BAYARD,'Château Bayard','black',10,fs,-110,24,'carre',True)
    c.point(*K1,'K1 clairière','#1f5fbf',11,fs,-215,8,bold=True)
    c.point(*K2,'K2','#1f5fbf',8,24,14,-34)
    c.point(*MAISON,'maison','black',6,22,-40,-36)
    c.point(*F1A,'1A','#d0021b',10,fs,-56,-40,'croix',True)
    c.point(*F1B,'1B','#d0021b',10,fs,16,0,'croix',True)
    c.point(*K4,'K4 (forêt communale)','#1f5fbf',10,fs,16,-44,bold=True)
    c.point(*F3,'3','#d0021b',10,fs,-36,6,'croix',True)
    c.point(*N1,'N1 (parcelle communale)','#1f5fbf',10,fs,-120,24,bold=True)
    c.point(*F4,'4','#d0021b',10,fs,16,-30,'croix',True)
    W,H=c.im.size
    c.cartouche(24,24,[("Énigme 12 — zone finale (plan IGN + relief LiDAR HD)",'black',True),
        ("étoile : tour d'Avalon, départ ; bleu : carrefours candidats",'black',False),
        ("croix rouges : points de fouille (pas 0,75 m, 8 pas plein est)",ROUGE,False),
        ("1A M2 aval 45.42503, 6.04092   1B M4 amont 45.42295, 6.04486",ROUGE,True),
        ("3 K4 45.41685, 6.05064   4 N1 45.41646, 6.05636",ROUGE,False),
        ("Détail du ravin de K1 : carte E12_detail_ravin_K1",GRIS,False)],26,900)
    c.echelle(500,40,H-40,26); c.nord(W-70,110,70)
    c.geopdf('E12_vue_ensemble',"Exkalibur E12 - zone finale (tour d'Avalon)")

def detail():
    c=Carte(45.4219,45.4262,6.0392,6.0470,19,ORTHO,18,0.55)
    fs=34; H='black'
    c.ligne([K1,RUIS],'#7fb2ff',5,dash=(16,10),halo='black')
    c.point(*K1,'K1 : croisée de 3 sentiers','#7fb2ff',14,fs,-430,18,bold=True,halo=H)
    c.point(*RUIS,'ruisseau face à K1','#ffffff',8,26,16,4,halo=H)
    c.point(*M1,'M1','#ffb347',10,28,-60,-40,halo=H)
    for roche,nom,dx,dy in [(M2,'M2 ressaut 3,8 m (aval, « à senestre »)',-560,22),(M4,'M4 ressaut 2,8 m (amont)',-370,22)]:
        c.point(*roche,nom,'#ffb347',12,30,dx,dy,'carre',True,halo=H)
        vecteur(c,roche,fs)
    c.point(*M7,'M7 2,2 m','#ffb347',9,26,-150,-16,halo=H)
    c.point(*M3,'M3 cascade 3,6 m (maison à 51 m)','#ffb347',11,28,-200,-60,'carre',halo=H)
    c.point(*MAISON,'maison','#ffffff',10,28,16,-40,'carre',halo=H)
    c.point(*SOUCHE_LIDAR,'objet LiDAR 1,4 m (souche ?)','#ffffff',7,26,-420,-46,halo=H)
    c.point(*F1A,'1A  45.42503, 6.04092','#ff3b3b',13,fs,24,-20,'croix',True,halo=H)
    c.point(*F1B,'1B  45.42295, 6.04486','#ff3b3b',13,fs,24,-6,'croix',True,halo=H)
    c.point(*F2,'2','#ff3b3b',10,30,22,-18,'croix',True,halo=H)
    c.point(*F_M3,'5','#ff3b3b',9,28,20,-40,'croix',True,halo=H)
    W,Hh=c.im.size
    c.cartouche(24,24,[("Énigme 12 — ravin de K1 (orthophoto + relief LiDAR HD)",'black',True),
        ("Le ruisseau coule du sud-est vers le nord-ouest.",'black',False),
        ("Trait blanc : 10 pas N + 10 pas E (souche) ; rouge : 8 pas plein est",'black',False),
        ("Pas de 0,75 m : coffre 7,5 m N et 13,5 m E de la roche",'black',False),
        ("1A, 1B ex aequo ; 2 face à K1 ; 5 cascade M3 (rétrogradée)",ROUGE,True),
        ("Creuser 40 cm, sans détecteur.",'black',False)],30,1000)
    c.echelle(50,40,Hh-40,30); c.nord(W-80,120,80)
    c.geopdf('E12_detail_ravin_K1','Exkalibur E12 - ravin de K1')

REPERES=[("Tour d'Avalon (chemin de rempart)",TOUR,'départ'),("Rue du Rempart",RUE,''),("Château Bayard",BAYARD,''),
 ("K1 clairière (3 sentiers)",K1,'clairière n° 1'),("Ruisseau face à K1",RUIS,''),("Maison du carrefour de tête",MAISON,'à éviter'),
 ("M1 ressaut face à K1",M1,''),("M2 ressaut aval 3,8 m",M2,'grande roche 1A'),("M7 ressaut 2,2 m",M7,''),("M3 cascade 3,6 m",M3,'rétrogradée'),
 ("M4 ressaut amont 2,8 m",M4,'grande roche 1B'),("Objet LiDAR 1,4 m (souche ?)",SOUCHE_LIDAR,''),
 ("FOUILLE 1A (M2)",F1A,'7,5 m N, 13,5 m E de M2'),("FOUILLE 1B (M4)",F1B,'7,5 m N, 13,5 m E de M4'),("FOUILLE 2 (M1)",F2,''),
 ("FOUILLE 5 (M3)",F_M3,'rétrogradée'),("K2 croisée de la piste",K2,''),("K4 forêt communale",K4,''),("Cascade K4 14,7 m",K4R,''),("FOUILLE 3 (K4)",F3,''),
 ("N1 parcelle communale",N1,''),("Ressaut N1 1,8 m",N1R,''),("FOUILLE 4 (N1)",F4,'')]

def kml():
    os.makedirs(OUT,exist_ok=True)
    pm=''.join(f'<Placemark><name>{n}</name><description>{d} ({p[0]:.5f}, {p[1]:.5f})</description><Point><coordinates>{p[1]},{p[0]},0</coordinates></Point></Placemark>\n' for n,p,d in REPERES)
    with open(os.path.join(OUT,'E12_reperes.kml'),'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>Exkalibur E12</name>\n'+pm+'</Document></kml>\n')
    print('E12_reperes.kml',len(REPERES),'repères')

if __name__=='__main__':
    for fn in (sys.argv[1:] or ['vue_ensemble','detail','kml']): globals()[fn]()
