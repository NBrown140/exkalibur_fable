# Carte sommaire de l'énigme 4 : le chemin royal Tintagel → Silchester → Westminster, la garde redéployée,
# et ce qui en sort : la translation de 341 km vers la nouvelle garde de l'énigme 7 (et le piège de Dol).
from cartes_sommaires import Map, P, C, G, sph, carto, ign, GRIS, TITRE, km  # noqa: F401
from cartes_explication import F
GF='#555555'
X4=(51.0709,-2.6620); X7=(48.0526,-1.9691); DOL=(48.5497,-1.7546)

def boite(m,x,y,lignes,fs=22,color='black'):
    f=F(fs,True); w=max(m.d.textlength(t,font=f) for t in lignes)+24; h=(fs+8)*len(lignes)+14
    m.d.rectangle([x,y,x+w,y+h],fill='white',outline=color,width=2)
    for i,t in enumerate(lignes): m.d.text((x+12,y+7+i*(fs+8)),t,font=f,fill=color)

def fleche(m,a,b,color,w=4,dash=(12,8)):
    m.line([a,b],color,w,dash=dash)
    x,y=m.px(*b); g=G.Inverse(*a,*b); import math
    t=math.radians(g['azi2']); dx,dy=math.sin(t),-math.cos(t)
    m.d.polygon([(x,y),(x-dx*20+dy*9,y-dy*20-dx*9),(x-dx*20-dy*9,y-dy*20+dx*9)],fill=color)

def mid(a,b,f=0.5):
    g=G.Inverse(*a,*b); d=G.Direct(*a,g['azi1'],g['s12']*f); return d['lat2'],d['lon2']

def s04():
    m=Map(carto,8,47.35,52.05,-5.9,3.1,256)
    # hérité : la lame de l'énigme 1
    m.line([P['valence'],P['urquhart']],'#9a9a9a',4,dash=(26,10))
    # transmis : la nouvelle garde (E7) et le piège de Dol
    m.line([P['stechapelle'],P['rennes'],P['lorient']],GF,6)
    m.line([P['stechapelle'],DOL],'#8a8a8a',4,dash=(6,8))
    # translations de 341 km (côtés du parallélogramme)
    fleche(m,P['tourlondres'],P['stechapelle'],GF)
    fleche(m,P['stonehenge'],P['rennes'],GF)
    fleche(m,P['tintagel'],P['lorient'],GF)
    # produit : le chemin royal, sur lequel la garde est redéployée
    m.line([P['tintagel'],P['silchester'],P['westminster']],C['e4'],9)
    m.mark(*P['tintagel'],'Tintagel (énigme 3)',C['e4'],9,24,-150,-46,bold=True)
    m.mark(*P['silchester'],'Silchester',C['e4'],9,24,-60,14,bold=True)
    m.mark(*P['westminster'],'Westminster (Thorn Ey)',C['e4'],9,24,-120,-46,bold=True)
    x,y=m.px(*mid(P['tintagel'],P['silchester'],0.5)); m.text(x-150,y-58,'181 milia = 268,2 km',24,C['e4'],True)
    x,y=m.px(*mid(P['silchester'],P['westminster'],0.5)); m.text(x-30,y+16,'68,2 km',22,C['e4'],True)
    # points gris
    for k,lab,dx,dy in [('tourlondres','Tour de Londres',14,4),('stechapelle','Sainte-Chapelle',-90,14),('rennes','Rennes',14,-30),
                        ('lorient','Lorient',-100,14),('stonehenge','Stonehenge',-80,10)]:
        m.mark(*P[k],lab,GF,6,20,dx,dy)
    m.mark(*X4,'X4',GF,6,20,12,4,bold=True); m.mark(*X7,'X7',GF,6,20,12,4,bold=True)
    m.mark(*DOL,'Dol : le piège (85,1°)','#888888',6,20,12,-26)
    x,y=m.px(*mid(P['tourlondres'],P['stechapelle'],0.55)); m.text(x+14,y,'341,6 km',22,GF,True)
    x,y=m.px(*mid(P['stonehenge'],P['rennes'],0.5)); m.text(x+14,y,'341,2 km',22,GF,True)
    x,y=m.px(*mid(P['tintagel'],P['lorient'],0.45)); m.text(x-130,y,'339,7 km',22,GF,True)
    x,y=m.px(*mid(P['stechapelle'],P['rennes'],0.35)); m.text(x-140,y+10,'nouvelle garde (énigme 7)',22,GF,True)
    x,y=m.px(49.6,-2.95); m.text(x+8,y,"lame (énigme 1)",20,GF)
    boite(m,m.im.width-650,m.im.height-150,['La garde redéployée : cap 74,05° à l\'écran,','longueur 340,1 km (Tintagel → Tour de Londres),','la distance des 4 C (341,1 km).'],22,C['e4'])
    m.legend([(C['e4'],'produit : le chemin royal, où la garde est redéployée'),(GF,"transmis : translations de 341 km et nouvelle garde (E7)"),
              ('#9a9a9a',"hérité : la lame de l'énigme 1 (tirets)")],30,70,22,720)
    m.scale(100); m.save('carte_sommaire_04.jpg',TITRE(4,'le chemin royal'))

if __name__=='__main__':
    s04()
