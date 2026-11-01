# Carte sommaire de l'énigme 12 : de la tour d'Avalon au carrefour K7, puis la fin du parcours.
# Usage (depuis travail/scripts/) : python3 carte_sommaire_12.py
import math
from PIL import Image, ImageDraw
from cartes_sommaires import Map, P, C, G, sph, carto, ign, GRIS, TITRE, km  # noqa: F401
from cartes_explication import F

E12='#c0392b'; ANNEAU=(230,126,34); ROCHE='#1f4e9c'
TOUR=(45.4291,6.0308); RACHESTIA=(45.42928,6.03071); DREYTAZ=(45.42987,6.03239)
K7=(45.41856,6.04873); ETANG=(45.42838,6.03282); TAPON=(45.42907,6.05576)
ROCHES={'A':((45.41937,6.04731),'A  double ressaut 6,1 m (aval)'),
        'B':((45.41843,6.05065),'B  ressaut 3,6 m (bras est)'),
        'C':((45.41678,6.05047),'C  cascade 14,7 m'),
        'D':((45.41825,6.04899),'D  fourche')}

def anneau(m,centre,r,a0,a1,alpha=95):
    # bande de r ± 1 % entre les azimuts a0 et a1, translucide
    ext=[]; inn=[]
    for i in range(0,int((a1-a0)*4)+1):
        az=a0+i/4
        g=G.Direct(*centre,az,r*1.01); ext.append(m.px(g['lat2'],g['lon2']))
        g=G.Direct(*centre,az,r*0.99); inn.append(m.px(g['lat2'],g['lon2']))
    ov=Image.new('RGBA',m.im.size,(0,0,0,0)); od=ImageDraw.Draw(ov)
    od.polygon(ext+inn[::-1],fill=ANNEAU+(alpha,),outline=ANNEAU+(230,))
    m.im=Image.alpha_composite(m.im.convert('RGBA'),ov).convert('RGB'); m.d=ImageDraw.Draw(m.im)

def fleche(m,a,b,color,w=8,tete=28):
    m.d.line([a,b],fill=color,width=w)
    ang=math.atan2(b[1]-a[1],b[0]-a[0])
    p1=(b[0]-tete*math.cos(ang-0.4),b[1]-tete*math.sin(ang-0.4)); p2=(b[0]-tete*math.cos(ang+0.4),b[1]-tete*math.sin(ang+0.4))
    m.d.polygon([b,p1,p2],fill=color)

S=1.6   # la carte est deux fois plus large que les cartes d'Europe : textes et repères agrandis d'autant
def T(m,x,y,t,fs,color='black',bold=True): m.text(x,y,t,int(fs*S),color,bold)

def encart_fin(m,ox,oy,k=1.35):
    # schéma de la fin du parcours, sans échelle géographique
    W,H=int(560*k),int(430*k); u=16*k   # u = pixels par pas
    f=lambda fs: int(fs*k)
    m.d.rectangle([ox,oy,ox+W,oy+H],fill='white',outline='black',width=3)
    m.text(ox+16,oy+10,'La fin du parcours (schéma)',f(26),'black',True)
    r=(ox+90*k,oy+H-70*k)                         # la grande roche
    q=(r[0],r[1]-10*u)                            # dix pas nord
    s=(r[0]+10*u,q[1])                            # dix pas est : la souche
    c=(s[0]+8*u,s[1])                             # huit pas est
    n=(s[0],s[1]-8*u)                             # variante : huit pas nord
    m.d.rectangle([r[0]-16*k,r[1]-12*k,r[0]+16*k,r[1]+12*k],fill='#8a8a8a',outline='black',width=2)
    m.text(r[0]-60*k,r[1]+18*k,'grande roche',f(22),'black',True)
    fleche(m,r,q,E12); m.text(r[0]-82*k,(r[1]+q[1])/2-12*k,'10 pas N',f(22),E12,True)
    fleche(m,q,s,E12); m.text((q[0]+s[0])/2-40*k,q[1]-34*k,'10 pas E',f(22),E12,True)
    m.d.ellipse([s[0]-15*k,s[1]-15*k,s[0]+15*k,s[1]+15*k],fill='#7b4a12',outline='black',width=2)
    m.text(s[0]-70*k,s[1]+20*k,'souche-majesté',f(22),'#7b4a12',True)
    fleche(m,(s[0]+16*k,s[1]),c,E12); m.text((s[0]+c[0])/2-36*k,s[1]-34*k,'8 pas E',f(22),E12,True)
    m.text(c[0]-4*k,s[1]+20*k,'55 %',f(20),E12,True)
    m.poly([(s[0],s[1]-16*k),n],GRIS,5,dash=(12,8)); m.text(n[0]+10*k,n[1]-4*k,'8 pas N (25 %)',f(20),GRIS,True)
    d=12*k
    m.d.line([(c[0]-d,c[1]-d),(c[0]+d,c[1]+d)],fill='#b8860b',width=8); m.d.line([(c[0]-d,c[1]+d),(c[0]+d,c[1]-d)],fill='#b8860b',width=8)
    m.text(c[0]+16*k,c[1]-12*k,'coffre, 40 cm',f(22),'#b8860b',True)
    m.text(ox+16,oy+H-32*k,'pas de 0,75 m : 10 pas = 7,5 m ; 8 pas = 6 m',f(19),'#333333')

def s12():
    m=Map(ign('GEOGRAPHICALGRIDSYSTEMS.PLANIGNV2','image/png'),16,45.4125,45.4345,6.0125,6.0615)
    # hérité : l'ultime traversée (énigme 11), qui arrive au cap 65° par le château Bayard
    gt=G.Inverse(*P['stpalais'],*TOUR); a=G.Direct(*TOUR,gt['azi2']+180,2400)
    m.line([(a['lat2'],a['lon2']),TOUR],GRIS,8)
    # hérité : la droite Tintagel → Avalon (énigmes 3 et 11), prolongée au-delà de la tour
    gk=G.Inverse(*P['tintagel'],*TOUR); b=G.Direct(*TOUR,gk['azi2'],2300)
    m.line([TOUR,(b['lat2'],b['lon2'])],GRIS,5,dash=(18,12))
    # produit : l'anneau de dix stades autour de la porte Rachestia, côté matin
    anneau(m,RACHESTIA,1850,59,149)
    m.line([RACHESTIA,K7],E12,8)
    # repères
    m.mark(*P['bayard'],'',GRIS,12); x,y=m.px(*P['bayard']); T(m,x-110,y+20,'château Bayard',24,GRIS)
    ga=G.Direct(*TOUR,gt['azi2']+180,1500); xa,ya=m.px(ga['lat2'],ga['lon2'])
    T(m,max(10,xa-260),ya-118,'ultime traversée (E11)',22,GRIS); T(m,max(10,xa-260),ya-80,'cap 65°',22,GRIS)
    m.mark(*ETANG,'',ROCHE,11); ex,ey=m.px(*ETANG); T(m,ex+16,ey+2,"étang d'Avalon",22,ROCHE)
    m.mark(*DREYTAZ,'',E12,12); dx_,dy_=m.px(*DREYTAZ); T(m,dx_+14,dy_-50,'porte Dreytaz',22,E12)
    m.mark(*RACHESTIA,'',E12,15); rx,ry=m.px(*RACHESTIA); T(m,rx-560,ry-78,'porte Rachestia',26,E12); T(m,rx-560,ry-34,'(le troisième)',22,E12)
    m.mark(*TOUR,'','#b8860b',18,star=True); tx,ty=m.px(*TOUR); T(m,tx-420,ty+26,"tour d'Avalon",26,'#8a6508')
    m.mark(*TAPON,'',GRIS,9); px_,py_=m.px(*TAPON); T(m,px_-430,py_-50,'jonction du Tapon',20,GRIS)
    # la droite du roi : étiquette
    gm=G.Direct(*TOUR,gk['azi2'],1250); xm,ym=m.px(gm['lat2'],gm['lon2'])
    T(m,xm+40,ym-80,'droite Tintagel → Avalon,',20,GRIS); T(m,xm+40,ym-46,'129,8°',20,GRIS)
    # la distance porte → K7
    gpk=G.Inverse(*RACHESTIA,*K7); gm=G.Direct(*RACHESTIA,gpk['azi1'],gpk['s12']*0.45); xm,ym=m.px(gm['lat2'],gm['lon2'])
    T(m,xm-380,ym+20,f"{sph(RACHESTIA,K7)*1000:,.0f} m, cap {gpk['azi1']%360:.0f}°".replace(',',' '),26,E12)
    # l'anneau : étiquette
    ga=G.Direct(*RACHESTIA,97,1850); xa,ya=m.px(ga['lat2'],ga['lon2'])
    T(m,xa-500,ya-40,'dix stades : 1 850 m ± 1 %',22,(170,80,0)); T(m,xa-500,ya-4,'côté matin (59-149°)',22,(170,80,0))
    # K7 et les roches
    for k,((la,lo),lab) in ROCHES.items():
        x,y=m.px(la,lo); m.d.polygon([(x,y-16),(x-14,y+11),(x+14,y+11)],fill=ROCHE,outline='white')
    lab_off={'A':(-30,-60),'B':(20,-30),'C':(20,-10),'D':(-30,24)}
    for k,((la,lo),lab) in ROCHES.items():
        x,y=m.px(la,lo); ox,oy=lab_off[k]; T(m,x+ox,y+oy,k,22,ROCHE)
    m.mark(*K7,'',E12,16); kx,ky=m.px(*K7); T(m,kx-420,ky-10,'K7, la clairière',28,E12)
    T(m,kx-420,ky+38,'45.41856 N, 6.04873 E',18,E12)
    m.legend([(E12,'produit : porte Rachestia → K7 (le onzième)'),((230,126,34),'produit : anneau de dix stades, côté matin'),
              (ROCHE,'la grande roche : branches A à D'),(GRIS,'hérité : ultime traversée, droite du roi')],m.im.width-int(560*S)-24,24,int(20*S),int(560*S))
    encart_fin(m,470,m.im.height-610)
    m.scale(0.5)
    T(m,20,14,TITRE(12,'de la tour au coffre'),30,'black')
    m.save('carte_sommaire_12.jpg')

if __name__=='__main__':
    s12()
