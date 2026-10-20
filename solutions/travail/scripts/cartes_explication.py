import math, sys, io, urllib.request, urllib.parse, time
from PIL import Image, ImageDraw, ImageFont
from geographiclib.geodesic import Geodesic
G=Geodesic.WGS84
def sph(a,b,R=6371.0088):
    # distance à vol d'oiseau sur la sphère (convention Google Maps), en km
    la1,lo1,la2,lo2=map(math.radians,(*a,*b)); d=math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 2*R*math.asin(math.sqrt(d))
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','images')+'/'
FONT='/System/Library/Fonts/Supplemental/Arial.ttf'; FONTB='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
def F(s,b=False): return ImageFont.truetype(FONTB if b else FONT,s)
def tilexy(lat,lon,z):
    n=2**z; x=(lon+180)/360*n; y=(1-math.log(math.tan(math.radians(lat))+1/math.cos(math.radians(lat)))/math.pi)/2*n
    return x,y
def get(u):
    for k in range(3):
        try:
            return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (exkalibur-doc)'}),timeout=60).read())).convert('RGB')
        except Exception as e:
            print('retry',k,u[:80],e,file=sys.stderr); time.sleep(1)
    return Image.new('RGB',(256,256),'white')
class Map:
    def __init__(s,src,z,lat0,lat1,lon0,lon1,tilesz=256):
        s.z=z; s.ts=tilesz
        x0,y0=tilexy(lat1,lon0,z); x1,y1=tilexy(lat0,lon1,z)
        s.c0,s.r0=int(x0),int(y0); c1,r1=int(x1),int(y1)
        s.im=Image.new('RGB',(tilesz*(c1-s.c0+1),tilesz*(r1-s.r0+1)))
        for r in range(s.r0,r1+1):
            for c in range(s.c0,c1+1):
                s.im.paste(get(src(z,c,r)),(tilesz*(c-s.c0),tilesz*(r-s.r0)))
        # crop to exact extent
        px0,py0=s.px(lat1,lon0); px1,py1=s.px(lat0,lon1)
        s.im=s.im.crop((int(px0),int(py0),int(px1),int(py1))); s.off=(int(px0),int(py0))
        s.d=ImageDraw.Draw(s.im)
        s.mpp=156543.03*math.cos(math.radians((lat0+lat1)/2))/2**z*256/tilesz
    def px(s,lat,lon):
        x,y=tilexy(lat,lon,s.z); p=((x-s.c0)*s.ts,(y-s.r0)*s.ts)
        if hasattr(s,'off'): p=(p[0]-s.off[0],p[1]-s.off[1])
        return p
    def line(s,pts,color,w=4,dash=None,extend=0):
        # geodesic polyline; extend = km beyond last point
        allp=[]
        for (a,b) in zip(pts[:-1],pts[1:]):
            l=G.InverseLine(a[0],a[1],b[0],b[1]); n=40
            for i in range(n+1):
                g=l.Position(l.s13*i/n); allp.append(s.px(g['lat2'],g['lon2']))
        if extend:
            a,b=pts[-2],pts[-1]; az=G.Inverse(a[0],a[1],b[0],b[1])['azi2']
            l=G.DirectLine(b[0],b[1],az,extend*1000); ext=[]
            for i in range(41):
                g=l.Position(l.s13*i/40); ext.append(s.px(g['lat2'],g['lon2']))
            s.poly(ext,color,w,dash=(14,10))
        s.poly(allp,color,w,dash)
    def poly(s,p,color,w,dash=None):
        if not dash: s.d.line(p,fill=color,width=w,joint='curve'); return
        on,off=dash; acc=0; draw=True
        for (a,b) in zip(p[:-1],p[1:]):
            L=math.hypot(b[0]-a[0],b[1]-a[1]); t=0
            while t<L:
                seg=min((on if draw else off)-acc,L-t)
                if draw: s.d.line([(a[0]+(b[0]-a[0])*t/L,a[1]+(b[1]-a[1])*t/L),(a[0]+(b[0]-a[0])*(t+seg)/L,a[1]+(b[1]-a[1])*(t+seg)/L)],fill=color,width=w)
                t+=seg; acc+=seg
                if acc>=(on if draw else off): acc=0; draw=not draw
    def mark(s,lat,lon,label,color='black',r=7,fs=22,dx=10,dy=-12,star=False,bold=False):
        x,y=s.px(lat,lon)
        if star:
            pts=[(x+r*1.9*math.cos(math.radians(-90+36*i))*(1 if i%2==0 else .45),y+r*1.9*math.sin(math.radians(-90+36*i))*(1 if i%2==0 else .45)) for i in range(10)]
            s.d.polygon(pts,fill=color,outline='white')
        else:
            s.d.ellipse([x-r,y-r,x+r,y+r],fill=color,outline='white',width=2)
        if label: s.text(x+dx,y+dy,label,fs,color,bold,halo=('black' if color.lower()=='#ffffff' else 'white'))
    def text(s,x,y,t,fs=22,color='black',bold=False,halo='white'):
        f=F(fs,bold)
        for ox in (-2,0,2):
            for oy in (-2,0,2): s.d.text((x+ox,y+oy),t,font=f,fill=halo)
        s.d.text((x,y),t,font=f,fill=color)
    def scale(s,km):
        L=km*1000/s.mpp; x,y=30,s.im.height-40
        s.d.rectangle([x-10,y-34,x+L+10,y+12],fill='white',outline='black'); s.d.line([(x,y),(x+L,y)],fill='black',width=5); s.text(x,y-32,f'{km:g} km',20)
    def legend(s,items,x,y,fs=22,w=560):
        h=fs+10; s.d.rectangle([x,y,x+w,y+h*len(items)+16],fill=(255,255,255),outline='black',width=2)
        for i,(c,t) in enumerate(items):
            yy=y+8+i*h; s.d.line([(x+12,yy+h/2),(x+52,yy+h/2)],fill=c,width=6); s.text(x+62,yy+2,t,fs,'black')
    def save(s,name,title=None):
        if title: s.text(20,16,title,34,'black',True)
        s.im.save(OUT+name,quality=88); print(name,s.im.size,f'{s.mpp:.1f} m/px')

carto=lambda z,c,r: f'https://tile.openstreetmap.org/{z}/{c}/{r}.png'
def ign(layer,fmt,style='normal'):
    return lambda z,c,r: f'https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER={layer}&STYLE={style}&TILEMATRIXSET=PM&TILEMATRIX={z}&TILEROW={r}&TILECOL={c}&FORMAT={urllib.parse.quote(fmt,safe="")}'

P=dict(leon=(42.5993,-5.5672),montsegur=(42.8756,1.8325),valence=(39.4756,-0.3753),urquhart=(57.3241,-4.4420),
 croisement=(42.828,-0.945),rlc=(42.9280,2.2630),tourlondres=(51.5081,-0.0759),tintagel=(50.6682,-4.7585),
 silchester=(51.3585,-1.0845),westminster=(51.4994,-0.1273),stonehenge=(51.1789,-1.8262),carnac=(47.5930,-3.0840),
 clermont=(45.7787,3.0866),cluny=(46.4343,4.6589),citeaux=(47.1285,5.0939),clairvaux=(48.1483,4.7885),battle=(50.9145,0.4873),
 stechapelle=(48.8554,2.3450),rennes=(48.1116,-1.6834),paimpont=(48.0213,-2.1712),lorient=(47.7515,-3.3674),camors=(47.8313,-3.0060),
 chartres=(48.4478,1.4875),lincoln=(53.2343,-0.5361),payns=(48.3831,3.9750),eilean=(57.2740,-5.5161),machrie=(55.5408,-5.3137),
 stpalais=(43.3292,-1.0325),bayard=(45.4234,6.0186),avalon=(45.4291,6.0308),winchester=(51.0627,-1.3197))
C=dict(e1='#d62728',e4='#2ca02c',e5='#17becf',e6='#1f77b4',e7='#9467bd',e8='#8c564b',e9='#e377c2',e10='#0b6e6e',e11='#000000')

def europe():
    m=Map(carto,7,38.6,58.6,-8.2,9.0,256)
    m.line([P['leon'],P['montsegur']],C['e1'],6); m.line([P['valence'],P['urquhart']],C['e1'],6)
    m.line([P['tintagel'],P['silchester'],P['westminster']],C['e4'],6)
    m.line([P['carnac'],P['stonehenge']],C['e5'],6,extend=0)
    m.line([P['clermont'],P['cluny'],P['citeaux'],P['clairvaux']],C['e6'],6); m.line([P['tourlondres'],P['battle'],P['stechapelle']],C['e6'],6,dash=(16,10))
    m.line([P['stechapelle'],P['rennes'],P['lorient']],C['e7'],6)
    m.line([P['stechapelle'],P['payns']],C['e8'],6)
    m.line([P['camors'],P['chartres']],C['e9'],6)
    m.line([P['eilean'],P['machrie']],C['e10'],6)
    m.line([P['stpalais'],P['avalon']],C['e11'],7)
    for k,l,dx,dy in [('leon','León',-70,10),('montsegur','Montségur',10,-30),('valence','Valence (pommeau)',10,0),('urquhart','Urquhart (pointe)',12,-10),
        ('croisement','naissance de la lame',-290,10),('tourlondres','Tour de Londres',14,-6),('tintagel','Tintagel',-100,10),('stonehenge','Stonehenge',-150,-30),
        ('carnac','Carnac',-100,0),('clermont','Clermont',-130,-5),('cluny','Cluny',12,-10),('citeaux','Cîteaux',12,-14),('clairvaux','Clairvaux',12,-26),
        ('stechapelle','Sainte-Chapelle',12,-4),('rennes','Rennes',-20,12),('lorient','Lorient',-110,10),('camors','croisée (E9)',-160,14),('chartres','Chartres',12,-28),
        ('lincoln','Lincoln',12,-10),('payns','Payns',12,-4),('eilean','Eilean Donan',-180,-8),('machrie','Machrie Moor',-190,0),('stpalais','Saint-Palais',-180,8),
        ('silchester','Silchester',-10,12),('westminster','Westminster',14,8)]:
        m.mark(P[k][0],P[k][1],l,'black',6,22,dx,dy)
    m.mark(P['avalon'][0],P['avalon'][1],"Tour d'Avalon",'#b8860b',10,28,16,-10,star=True,bold=True)
    m.legend([(C['e1'],"E1  L'épée : garde León–Montségur, lame Valence–Urquhart"),(C['e4'],'E4  Chemin royal Tintagel–Silchester–Westminster'),(C['e5'],'E5  Le royaume : Carnac–Stonehenge'),
      (C['e6'],'E6  Les 4 C (341 km) ; Tour de Londres–Battle–Sainte-Chapelle'),(C['e7'],'E7  Nouvelle garde Sainte-Chapelle–Rennes–Lorient'),(C['e8'],'E8  Île de la Cité → Payns (666² pieds romains)'),
      (C['e9'],'E9  Croisée garde × royaume → Chartres (341 km)'),(C['e10'],'E10 Eilean Donan → Machrie Moor (193 km)'),(C['e11'],"E11 Ultime traversée Saint-Palais → Avalon (193 × π km, cap 65°)")],m.im.width-1040,70,24,1000)
    m.scale(200); m.save('carte_01_europe_tous_traces.jpg','Exkalibur — les tracés des énigmes 1 à 11')

def detail():
    m=Map(carto,8,46.9,54.0,-6.3,5.6,256)
    m.line([P['valence'],P['urquhart']],C['e1'],5,dash=(18,12))
    m.line([P['tintagel'],P['silchester'],P['westminster']],C['e4'],6)
    m.line([P['carnac'],P['stonehenge']],C['e5'],6)
    m.line([P['clermont'],P['cluny'],P['citeaux'],P['clairvaux']],C['e6'],6); m.line([P['tourlondres'],P['battle'],P['stechapelle']],C['e6'],6,dash=(16,10))
    m.line([P['stechapelle'],P['rennes'],P['lorient']],C['e7'],6)
    m.line([P['stechapelle'],P['payns']],C['e8'],6)
    m.line([P['camors'],P['chartres']],C['e9'],6)
    for k,l,dx,dy in [('tourlondres','E2 Tour de Londres',14,-30),('tintagel','E3 Tintagel',-150,12),('silchester','Silchester (181 milia)',-20,14),('westminster','Westminster',14,6),
        ('stonehenge','Stonehenge',-160,-34),('carnac','Carnac',-110,-4),('clermont','Clermont',-130,-6),('cluny','Cluny',12,-10),('citeaux','Cîteaux',12,-12),('clairvaux','Clairvaux',12,-28),
        ('stechapelle','Sainte-Chapelle (E6)',12,-6),('rennes','Rennes',-30,12),('paimpont','Brocéliande',-60,30),('lorient','Lorient',-110,8),('camors','croisée garde × royaume (E9)',-120,-34),('chartres','Chartres (5e C)',12,-30),
        ('lincoln','E8 Lincoln',12,-10),('payns','Payns (Hugues de Payns)',12,-4),('battle','Battle (Hastings)',12,6),('winchester','Winchester (Table ronde)',12,10)]:
        m.mark(P[k][0],P[k][1],l,'black',6,22,dx,dy)
    m.legend([(C['e1'],'E1  lame Valence–Urquhart (rappel)'),(C['e4'],'E4  chemin royal'),(C['e5'],'E5  royaume Carnac–Stonehenge'),(C['e6'],'E6  4 C ; Tour de Londres → Battle → Sainte-Chapelle'),
      (C['e7'],'E7  nouvelle garde'),(C['e8'],'E8  Cité → Payns'),(C['e9'],'E9  croisée → Chartres')],30,70,22,640)
    m.scale(100); m.save('carte_02_detail_manche_bretagne_paris.jpg','Détail : Angleterre, Bretagne, bassin parisien (E2 à E9)')

def zone():
    m=Map(ign('GEOGRAPHICALGRIDSYSTEMS.PLANIGNV2','image/png'),15,45.405,45.447,6.000,6.075)
    # cap 65° line from Saint-Palais passing Bayard and Avalon
    az=G.Inverse(*P['stpalais'],*P['avalon'])['azi2']
    l=G.DirectLine(P['avalon'][0],P['avalon'][1],az+180,2500); a=l.Position(2500); l2=G.DirectLine(P['avalon'][0],P['avalon'][1],az,2500); b=l2.Position(2500)
    m.line([(a['lat2'],a['lon2']),(b['lat2'],b['lon2'])],C['e11'],5,dash=(16,10))
    # anneau du trigone (1 068 m, troisième et onzième à 120°)
    pts=[]; 
    for i in range(0,361,3):
        g=G.Direct(P['avalon'][0],P['avalon'][1],i,1068); pts.append(m.px(g['lat2'],g['lon2']))
    m.poly(pts,'#b8860b',3,dash=(10,8))
    # heures de la parabole à l'équinoxe, depuis la tour : tierce 125,5°, onzième heure 259°
    for az in (125.5,259.0):
        g=G.Direct(P['avalon'][0],P['avalon'][1],az,1300); m.line([P['avalon'],(g['lat2'],g['lon2'])],'#9467bd',4,dash=(8,8))
    # lever du soleil de la Chandeleur sur le vrai relief, depuis la Rue du Rempart (132,5°)
    g=G.Direct(45.42977,6.03118,132.5,2700); m.line([(45.42977,6.03118),(g['lat2'],g['lon2'])],'#ff8c00',4,dash=(8,8))
    K=dict(K1=(45.42337,6.04166),K2=(45.42204,6.04783),K3=(45.43359,6.04490),K4=(45.41707,6.05150),K5=(45.42898,6.03404),K6=(45.41428,6.03015),N1=(45.41630,6.05584))
    m.mark(P['bayard'][0],P['bayard'][1],'Château Bayard (maison natale)','black',8,22,-150,14)
    m.mark(P['avalon'][0],P['avalon'][1],"Tour d'Avalon (chemin de rempart)",'#b8860b',10,24,14,-34,star=True,bold=True)
    m.mark(45.42977,6.03118,'Rue du Rempart','black',5,18,-150,14)
    m.mark(45.42371,6.04419,'FOUILLE n° 1 (K1, 45.42371, 6.04419)','#d62728',9,22,14,-30,bold=True)
    m.mark(45.41685,6.05064,'FOUILLE K4 (cascade, 45.41685, 6.05064)','#d62728',9,22,-470,16,bold=True)
    m.mark(45.41646,6.05636,'FOUILLE N1 (45.41646, 6.05636)','#d62728',9,22,14,14,bold=True)
    m.mark(45.42188,6.04661,'fouille K2','#d62728',7,20,-130,10,bold=True)
    m.mark(45.41856,6.04873,'K7 (écarté : caché du rempart)','#888888',6,20,-320,-34)
    for k,(la,lo) in K.items():
        m.mark(la,lo,k+{'K1':' croisée de 3 sentiers','K2':' croisée de la piste','K3':' Tapon','K4':' forêt communale','K5':' Vivier','K6':' Perrière','N1':' parcelle communale'}[k],'#1f77b4',6,20,(10 if k not in('K5','N1') else 14),(-26 if k!='K5' else 6) if k!='N1' else -30)
    m.legend([(C['e11'],'E11 cap 65° depuis Saint-Palais (Bayard puis la tour)'),('#b8860b','anneau de 1 068 m (troisième et onzième à 120°)'),('#9467bd',"heures de la parabole à l'équinoxe (125,5° et 259°)"),('#ff8c00',"lever de la Chandeleur sur le relief (132,5°)"),('#1f77b4','carrefours candidats K1 à K6 et N1'),('#d62728','points de fouille estimés (cap plein est)')],20,m.im.height-300,20,680)
    m.scale(1); m.save('carte_03_zone_avalon.jpg',"Zone finale : la tour d'Avalon et les carrefours candidats (plan IGN)")

def lidar():
    m=Map(ign('IGNF_LIDAR-HD_MNT_ELEVATION.ELEVATIONGRIDCOVERAGE.SHADOW','image/png'),17,45.4140,45.4285,6.036,6.060)
    m.mark(45.42337,6.04166,'K1 (3 sentiers)','#1f77b4',8,24,-200,-34,bold=True)
    m.mark(45.42364,6.04402,'cascade 3,6 m (K1 amont)','#ff8c00',7,20,40,-40)
    m.mark(45.42371,6.04419,'fouille n° 1','#d62728',8,22,12,14,bold=True)
    m.mark(45.42402,6.04375,'carrefour de tête : maison à 10 m','#000000',6,18,-330,-26)
    m.mark(45.42288,6.04469,'ressaut M4 2,8 m + objet type souche','#ff8c00',7,20,12,16)
    m.mark(45.42295,6.04486,'fouille M4','#d62728',7,20,12,-30,bold=True)
    m.mark(45.42496,6.04075,'ressaut M2 3,8 m (aval, « senestre »)','#ff8c00',7,20,-250,-30)
    m.mark(45.42503,6.04092,'fouille M2','#d62728',7,20,12,-6,bold=True)
    m.mark(45.42204,6.04783,'K2 (piste)','#1f77b4',8,24,12,-30,bold=True)
    m.mark(45.42181,6.04644,'ressaut 2,8 m (K2)','#ff8c00',7,20,-220,10)
    m.mark(45.42188,6.04661,'fouille K2','#d62728',7,20,12,10,bold=True)
    m.mark(45.41707,6.05150,'K4 (forêt communale)','#1f77b4',8,24,12,-30,bold=True)
    m.mark(45.41678,6.05047,'cascade 14,7 m (K4, 87 m en aval)','#ff8c00',7,20,-360,14)
    m.mark(45.41685,6.05064,'fouille K4','#d62728',8,22,12,-30,bold=True)
    m.mark(45.41630,6.05584,'N1 (parcelle communale)','#1f77b4',8,24,-150,16,bold=True)
    m.mark(45.41639,6.05619,'ressaut 1,8 m (N1)','#ff8c00',7,20,12,-30)
    m.mark(45.41646,6.05636,'fouille N1','#d62728',8,22,12,-6,bold=True)
    m.text(40,60,"Ombrage du relief LiDAR HD (IGN) : le ravin de Rebouchet, la piste et les sentiers apparaissent sous la forêt. La tour est au nord-ouest (1 à 2,4 km).",20)
    m.scale(0.2); m.save('carte_04_lidar_K1_K2.jpg','Les carrefours retenus et les marches rocheuses des ruisseaux (relief LiDAR)')

def ortho():
    m=Map(ign('HR.ORTHOIMAGERY.ORTHOPHOTOS','image/jpeg'),19,45.4222,45.4256,6.0400,6.0458)
    m.mark(45.42337,6.04166,'K1 : croisée de 3 sentiers','#1f77b4',9,22,12,10,bold=True)
    m.line([(45.42337,6.04166),(45.42397,6.04181)],'#1f77b4',3,dash=(8,8))
    m.mark(45.42397,6.04181,'ruisseau face au carrefour (64 m)','#ffffff',6,18,12,-26)
    m.mark(45.42364,6.04402,'cascade de 3,6 m en lit rocheux : grande roche ?','#ff8c00',9,22,-300,16)
    s1=G.Direct(45.42364,6.04402,0,7.5); s1=G.Direct(s1['lat2'],s1['lon2'],90,7.5)
    m.line([(45.42364,6.04402),(G.Direct(45.42364,6.04402,0,7.5)['lat2'],6.04402),(s1['lat2'],s1['lon2'])],'#ffffff',4)
    c1=G.Direct(s1['lat2'],s1['lon2'],90,6)
    m.line([(s1['lat2'],s1['lon2']),(c1['lat2'],c1['lon2'])],'#d62728',4)
    m.mark(45.42371,6.04419,'COFFRE n° 1 (45.42371, 6.04419)','#d62728',9,22,14,-30,bold=True)
    m.mark(45.42288,6.04469,'ressaut M4 de 2,8 m','#ff8c00',8,20,-230,10)
    m.mark(45.42293,6.04481,'objet 1,4 m : souche ?','#ffffff',6,18,-230,-26)
    m.mark(45.42295,6.04486,'coffre M4','#d62728',8,20,14,6,bold=True)
    m.mark(45.42496,6.04075,'ressaut M2 de 3,8 m (aval)','#ff8c00',8,20,12,10)
    m.mark(45.42503,6.04092,'coffre M2','#d62728',8,20,14,-28,bold=True)
    m.mark(45.42402,6.04375,'carrefour de tête : maison à 10 m','#ffffff',7,20,-330,-30)
    m.text(40,60,"Le ruisseau coule du sud-est (en bas à droite) vers le nord-ouest. Face à l'eau depuis K1, « à senestre » = l'aval (M2) ; la cascade M3 et le ressaut M4 sont en amont.",20)
    m.text(40,88,"Huit pas plein est depuis la souche. Le point n° 1 est à 40-60 m de la maison du carrefour de tête (FAQ05-107 : loin de tout bâtiment).",20)
    m.scale(0.05); m.save('carte_05_ortho_K2_vecteur.jpg','Candidat n° 1 (K1) : orthophoto, cascade, vecteur roche → souche → coffre')

def schema():
    W,H=900,620; im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im); s=28  # px per metre
    ox,oy=120,520
    def p(e,n): return (ox+e*s,oy-n*s)
    R=p(0,0); S=p(7.5,7.5); dx=8*0.75*math.sin(math.radians(90)); dy=8*0.75*math.cos(math.radians(90)); Cc=p(7.5+dx,7.5+dy)
    for a,b,c,lab in [(R,p(0,7.5),'#1f77b4','10 pas au nord (7,5 m)'),(p(0,7.5),S,'#1f77b4',"10 pas à l'est (7,5 m)"),(S,Cc,'#d62728','8 pas plein est (6 m)')]:
        d.line([a,b],fill=c,width=6)
    d.polygon([(R[0]-30,R[1]+10),(R[0]+30,R[1]+10),(R[0]+38,R[1]-18),(R[0]+5,R[1]-30),(R[0]-28,R[1]-16)],fill='#888888')
    d.ellipse([S[0]-14,S[1]-14,S[0]+14,S[1]+14],fill='#8c564b'); d.ellipse([Cc[0]-12,Cc[1]-12,Cc[0]+12,Cc[1]+12],fill='#d62728')
    f=F(22); fb=F(24,True)
    d.text((R[0]+45,R[1]-10),'grande roche',font=fb,fill='black'); d.text((R[0]+45,R[1]+16),'(mouillée, barre le ruisseau)',font=f,fill='black')
    d.text((R[0]-110,(R[1]+p(0,7.5)[1])/2-12),'10 pas N',font=f,fill='#1f77b4'); d.text(((p(0,7.5)[0]+S[0])/2-40,p(0,7.5)[1]-34),'10 pas E',font=f,fill='#1f77b4')
    d.text((S[0]+18,S[1]+4),'souche-majesté',font=fb,fill='black')
    d.text((Cc[0]+18,Cc[1]-40),'COFFRE',font=fb,fill='#d62728'); d.text((Cc[0]-170,Cc[1]+30),'8 pas « suivant le jour dernier » :',font=f,fill='black'); d.text((Cc[0]-170,Cc[1]+54),"plein est (équinoxe), 90° vrai",font=f,fill='black'); d.text((Cc[0]-170,Cc[1]+78),'7,5 m N et 13,5 m E de la roche',font=f,fill='black'); d.text((Cc[0]-170,Cc[1]+102),'creuser à 40 cm ; pas de détecteur',font=f,fill='black')
    # north arrow and scale
    d.line([(W-80,160),(W-80,80)],fill='black',width=4); d.polygon([(W-80,70),(W-92,95),(W-68,95)],fill='black'); d.text((W-90,165),'N',font=fb,fill='black')
    d.line([(W-220,H-40),(W-220+5*s,H-40)],fill='black',width=4); d.text((W-220,H-70),'5 m',font=f,fill='black')
    d.text((20,16),"De la grande roche au coffre (E12), pas de 0,75 m (doubler si pas romain de 1,48 m)",font=F(22,True),fill='black')
    im.save(OUT+'schema_06_pas_roche_souche_coffre.png'); print('schema ok')

def epee():
    # E1 : l'épée posée sur l'Europe
    m=Map(carto,6,38.6,59.3,-12.0,13.0,256)
    m.line([P['leon'],P['montsegur']],C['e1'],9)
    m.line([P['valence'],P['urquhart']],C['e1'],7)
    x,y=m.px(*P['valence']); m.d.ellipse([x-16,y-16,x+16,y+16],fill=C['e1'],outline='white',width=3)
    m.mark(*P['leon'],'León','black',8,26,-70,14,bold=True)
    m.mark(*P['montsegur'],'Montségur','black',8,26,14,-36,bold=True)
    m.mark(*P['rlc'],'Rennes-le-Château','#555555',5,20,12,4)
    m.text(x+24,y-14,'Valence (pommeau)',26,'black',True)
    m.mark(*P['urquhart'],'Urquhart, Loch Ness (pointe)','black',8,26,16,-14,bold=True)
    m.mark(*P['croisement'],'','#c0392b',10)
    cx,cy=m.px(*P['croisement']); m.text(cx-40,cy+26,'« tombeau de Pyrène »',22,'#c0392b',True)
    gx,gy=m.px(42.75,-4.6); m.text(gx-20,gy-52,'GARDE',30,C['e1'],True)
    lx,ly=m.px(48.6,-2.7); m.text(lx+22,ly,'LAME',30,C['e1'],True)
    m.scale(200); m.save('carte_e1_epee.jpg',"E1 — l'épée posée sur l'Europe")
def royaume():
    # E5 : le royaume Carnac -> Stonehenge, et son usage en E9 (croisée avec la garde d'E7, puis 341 km vers l'est)
    m=Map(carto,8,46.9,51.8,-5.6,2.9,256)
    g=G.Inverse(*P['carnac'],*P['stonehenge'])
    m.line([P['stechapelle'],P['rennes'],P['lorient']],C['e7'],6,dash=(18,10))
    m.line([P['carnac'],P['stonehenge']],C['e5'],8)
    m.line([P['camors'],P['chartres']],C['e9'],6)
    x1,y1=m.px(*P['chartres']); m.d.polygon([(x1+4,y1),(x1-22,y1-11),(x1-22,y1+11)],fill=C['e9'])
    m.mark(*P['carnac'],'Carnac','black',9,26,-120,4,bold=True)
    m.mark(*P['stonehenge'],'Stonehenge','black',9,26,14,-38,bold=True)
    m.mark(*P['winchester'],'Winchester (Table ronde)','#555555',6,20,12,4)
    m.mark(*P['stechapelle'],'Sainte-Chapelle','black',7,22,-80,-36)
    m.mark(*P['rennes'],'Rennes','black',6,22,-10,-34)
    m.mark(*P['lorient'],'Lorient','black',6,22,-100,-30)
    m.mark(*P['camors'],'croisée (forêt de Camors)','#c0392b',10,24,16,-6,bold=True)
    m.mark(*P['chartres'],'Chartres, 5e C','black',8,24,-60,-40,bold=True)
    mid=G.Direct(*P['carnac'],g['azi1'],g['s12']*0.55)
    x,y=m.px(mid['lat2'],mid['lon2'])
    m.text(x+30,y-10,f"le royaume ({g['s12']/1000:.0f} km)",26,C['e5'],True)
    cx,cy=m.px(*P['camors']); hx,hy=m.px(*P['chartres'])
    m.text((cx+hx)/2-140,(cy+hy)/2+40,'341 km vers l\'est (distance des 4 C)',22,C['e9'],True)
    for t,(la,lo) in [('ARMORIQUE',(48.35,-4.9)),('BRETAGNE',(51.55,-3.4))]:
        a_,b_=m.px(la,lo); m.text(a_,b_,t,30,'#444444',True)
    m.legend([(C['e5'],'E5  le royaume : Carnac → Stonehenge'),(C['e7'],'E7  la nouvelle garde : Sainte-Chapelle → Rennes → Lorient'),
      (C['e9'],'E9  depuis la croisée, 341 km vers l\'est → Chartres')],m.im.width-850,400,22,780)
    m.scale(100); m.save('carte_e5_royaume_carnac_stonehenge.jpg','E5 — le royaume, et à quoi il sert (énigme 9)')

def traversee():
    # E11 : l'ultime traversée Saint-Palais -> château Bayard -> tour d'Avalon, avec encart local
    m=Map(carto,8,42.3,47.6,-3.2,8.2,256)
    g=G.Inverse(*P['stpalais'],*P['bayard'])
    m.line([P['valence'],P['urquhart']],C['e1'],5,dash=(16,10))
    m.line([P['stpalais'],P['avalon']],C['e11'],7)
    chart=(45.3647,5.7930)
    m.mark(*P['stpalais'],'Saint-Palais = Montsalvage','black',9,26,-120,16,bold=True)
    m.mark(*chart,'Grande-Chartreuse (6e C, à 0,4 km de la droite)','#555555',6,20,-200,22)
    m.mark(*P['avalon'],"château Bayard et tour d'Avalon",'#b8860b',10,26,-150,-62,star=True,bold=True)
    mid=G.Direct(*P['stpalais'],g['azi1'],g['s12']*0.45)
    x,y=m.px(mid['lat2'],mid['lon2']); m.text(x-10,y+18,'193,1 km × π = 606,7 km',26,'black',True)
    # angle de 65° au départ
    x0,y0=m.px(*P['stpalais']); R=90
    m.d.line([(x0,y0),(x0,y0-R-40)],fill='#555555',width=3)
    m.d.arc([x0-R,y0-R,x0+R,y0+R],start=-90,end=-90+65,fill='#b8860b',width=5)
    m.text(x0+18,y0-R-50,'cap 65° depuis le nord',22,'#b8860b',True)
    lx,ly=m.px(43.9,-1.0); m.text(lx-300,ly,"lame de l'épée (énigme 1)",20,C['e1'])
    # encart local : château Bayard -> tour d'Avalon
    z=Map(ign('GEOGRAPHICALGRIDSYSTEMS.PLANIGNV2','image/png'),15,45.415,45.438,6.003,6.045)
    gz=G.Inverse(*P['stpalais'],*P['avalon'])
    a=G.Direct(*P['avalon'],gz['azi2']+180,4000); b=G.Direct(*P['avalon'],gz['azi2'],1500)
    z.line([(a['lat2'],a['lon2']),(b['lat2'],b['lon2'])],C['e11'],6)
    z.mark(*P['bayard'],'château Bayard : 606,6 km','black',9,24,14,4,bold=True)
    z.mark(*P['avalon'],"tour d'Avalon (+1,1 km)",'#b8860b',11,24,16,-36,star=True,bold=True)
    z.text(14,10,"Encart : l'arrivée",26,'black',True)
    W=int(m.im.width*0.30); H=int(z.im.height*W/z.im.width)
    inset=z.im.resize((W,H)); ox,oy=700,40
    sx,sy=m.px(*P['avalon'])
    m.d.line([(ox+W,oy+H),(sx,sy)],fill='black',width=3)
    m.d.rectangle([ox-4,oy-4,ox+W+4,oy+H+4],fill='black'); m.im.paste(inset,(ox,oy))
    m.legend([(C['e11'],"E11  ultime traversée : Saint-Palais → Avalon"),(C['e1'],"E1  lame de l'épée (contrôle de Saint-Palais)")],30,70,22,620)
    m.scale(100); m.save('carte_e11_ultime_traversee.jpg',"E11 — l'ultime traversée")

def quatre_c():
    # E6 : les 4 C reliés une à une, distances et caps de chaque segment, longueur totale
    m=Map(carto,9,45.45,48.55,2.45,6.2,256)
    names=[('clermont','Clermont'),('cluny','Cluny'),('citeaux','Cîteaux'),('clairvaux','Clairvaux')]
    how={'clermont':'mitre MXCV, appel de 1095','cluny':'les trois clochers','citeaux':'abbaye-mère de Clairvaux','clairvaux':'le plateau : CLAIRVAUX'}
    off={'clermont':(-60,22),'cluny':(-250,18),'citeaux':(18,-6),'clairvaux':(18,-40)}
    pts=[P[k] for k,_ in names]
    m.line(pts,C['e6'],8)
    rows=[]; tot=0
    for i,((ka,na),(kb,nb)) in enumerate(zip(names,names[1:])):
        g=G.Inverse(*P[ka],*P[kb]); km=sph(P[ka],P[kb]); tot+=km; az=g['azi1']%360
        rows.append((f'{na} → {nb}',f'{km:.1f} km'.replace('.',','),f'{az:.1f}°'.replace('.',',')))
        mid=G.Direct(*P[ka],g['azi1'],g['s12']/2); x,y=m.px(mid['lat2'],mid['lon2'])
        # flèche au milieu du segment
        a2=math.radians(G.Direct(*P[ka],g['azi1'],g['s12']/2)['azi2'])
        dx,dy=math.sin(a2),-math.cos(a2)
        m.d.polygon([(x+dx*18,y+dy*18),(x-dx*10+dy*12,y-dy*10-dx*12),(x-dx*10-dy*12,y-dy*10+dx*12)],fill=C['e6'])
        lab=f'{rows[-1][1]}  ·  cap {rows[-1][2]}'
        lx={0:-40,1:26,2:26}[i]; ly={0:26,1:-20,2:-14}[i]
        m.text(x+lx,y+ly,lab,26,C['e6'],True)
    for n,(k,nm) in enumerate(names):
        dx,dy=off[k]
        m.mark(*P[k],f'{n+1}. {nm}','black',11,30,dx,dy,bold=True)
        x,y=m.px(*P[k]); m.text(x+dx,y+dy+34,how[k],22,'#333333')
    # tableau
    x0,y0=40,90; w=640; h=48
    m.d.rectangle([x0,y0,x0+w,y0+h*(len(rows)+3)+20],fill='white',outline='black',width=2)
    m.text(x0+14,y0+10,'Segment',24,'black',True); m.text(x0+370,y0+10,'Distance',24,'black',True); m.text(x0+515,y0+10,'Cap',24,'black',True)
    for i,(a,b,c) in enumerate(rows):
        yy=y0+10+h*(i+1); m.text(x0+14,yy,a,24); m.text(x0+370,yy,b,24); m.text(x0+515,yy,c,24)
    yy=y0+10+h*(len(rows)+1); m.d.line([(x0+10,yy-6),(x0+w-10,yy-6)],fill='black',width=2)
    m.text(x0+14,yy,'Total',26,C['e6'],True); m.text(x0+370,yy,f'{tot:.2f} km'.replace('.',','),26,C['e6'],True)
    ref=sph(P['tourlondres'],P['stechapelle'])
    m.text(x0+14,yy+h,f'Tour de Londres → Sainte-Chapelle : {ref:.2f} km'.replace('.',','),22,'#333333')
    m.text(x0+14,yy+h+28,f'écart {100*(tot-ref)/ref:+.2f} %   (caps : depuis le nord, au départ)'.replace('.',','),20,'#333333')
    m.scale(50); m.save('carte_e6_quatre_c.jpg','E6 — les 4 C, reliés une à une')

def noli():
    # E9 : croisée garde (E7) × royaume (E5) en forêt de Camors, puis 341 km (distance des 4 C) vers l'est → Chartres
    m=Map(carto,8,46.6,49.6,-4.4,4.3,256)
    chambord=(47.6161,1.5170)
    d4c=sph(P['clermont'],P['cluny'])+sph(P['cluny'],P['citeaux'])+sph(P['citeaux'],P['clairvaux'])
    # arc des points à 341 km de la croisée, côté est
    arc=[]
    for az in range(20,161):
        g=G.Direct(*P['camors'],az,d4c*1000); arc.append(m.px(g['lat2'],g['lon2']))
    m.poly(arc,'#888888',3,dash=(10,8))
    m.line([P['stechapelle'],P['rennes'],P['lorient']],C['e7'],6,dash=(18,10))
    m.line([P['carnac'],P['stonehenge']],C['e5'],7)
    m.line([P['camors'],P['chartres']],C['e9'],7)
    x1,y1=m.px(*P['chartres']); m.d.polygon([(x1+4,y1),(x1-22,y1-11),(x1-22,y1+11)],fill=C['e9'])
    m.mark(*P['carnac'],'Carnac','black',8,24,-90,10,bold=True)
    m.mark(*P['stechapelle'],'Sainte-Chapelle','black',7,22,12,-30)
    m.mark(*P['rennes'],'Rennes','black',6,22,-10,-34)
    m.mark(*P['lorient'],'Lorient','black',6,22,-100,-30)
    m.mark(*P['camors'],'la croisée : forêt de Camors','#c0392b',11,26,24,14,bold=True)
    kc=sph(P['camors'],P['chartres']); kb=sph(P['camors'],chambord)
    m.mark(*P['chartres'],f'Chartres, 5e C : {kc:.1f} km ({100*(kc-d4c)/d4c:+.1f} %)'.replace('.',','),'black',9,24,16,8,bold=True)
    m.mark(*chambord,f'Chambord : {kb:.1f} km ({100*(kb-d4c)/d4c:+.1f} %)'.replace('.',','),'#555555',7,22,14,-4)
    cx,cy=m.px(*P['camors']); hx,hy=m.px(*P['chartres'])
    m.text((cx+hx)/2-150,(cy+hy)/2+30,"vers l'est, même distance que les 4 C",24,C['e9'],True)
    a_,b_=m.px(48.45,-4.3); m.text(a_,b_,'ARMORIQUE',28,'#444444',True)
    m.legend([(C['e7'],'la garde (E7) : Sainte-Chapelle → Rennes → Lorient'),(C['e5'],'le royaume (E5) : Carnac → Stonehenge'),
      (C['e9'],'E9 : de la croisée, 341 km vers l\'est'),('#888888','points à 341 km de la croisée')],30,70,22,640)
    m.scale(100); m.save('carte_e9_croisee_chartres.jpg','E9 — la croisée des chemins et le cinquième C')

for fn in sys.argv[1:]: globals()[fn]()
