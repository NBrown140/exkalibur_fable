from PIL import Image, ImageDraw, ImageFont
import math
F=lambda s,b=False: ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf' if b else '/System/Library/Fonts/Supplemental/Arial.ttf',s)
W,H=2000,1420; im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
BW,BH=345,86
GREY='#444444'
nodes={ # name:(x,y,title,sub,color)
 'E1':(200,170,'E1 In principio',"l'épée : lame + garde",'#fde0dd'),
 'E3':(580,170,'E3 Ecce homo','Tintagel','#fde0dd'),
 'E2':(960,170,'E2 Terra incognita','Tour de Londres','#fde0dd'),
 'E5':(1340,170,'E5 Lux in tenebris','Carnac–Stonehenge = royaume ; π','#fde0dd'),
 'E4':(390,380,'E4 Rex Dei gratia','chemin royal (sans suite connue)','#eeeeee'),
 'E6':(960,380,'E6 Libera nos a malo','4 C = 341 km ; Sainte-Chapelle','#e0ecf4'),
 'E7':(1340,380,'E7 Sub rosa','nouvelle garde → Lorient','#e0ecf4'),
 'E8':(700,590,'E8 Ultima cena','Payns ; Hugues + Lincoln','#e0ecf4'),
 'E9':(1340,590,'E9 Noli me tangere','croisée + 341 km → Chartres ; Bayard','#e0ecf4'),
 'E10':(1760,700,'E10 Omnia vincit amor','vitrail de Chartres ; 193 km','#e0ecf4'),
 'E11':(1760,920,'E11 Consummatum est','Saint-Palais, 193 × π km, cap 65°','#e0ecf4'),
 'AV':(1340,1060,"TOUR D'AVALON",'Hugues d\'Avalon ; arrivée du cap 65°','#ffe9a8'),
 'E12':(1340,1260,'E12 Ad vitam aeternam','rempart, clairière, roche, souche, coffre','#d9f2d9'),
}
def head(ex,ey,sx,sy,c):
    ang=math.atan2(ey-sy,ex-sx); L=18
    d.polygon([(ex,ey),(ex-L*math.cos(ang-0.4),ey-L*math.sin(ang-0.4)),(ex-L*math.cos(ang+0.4),ey-L*math.sin(ang+0.4))],fill=c)
def dashed(p,c,w):
    for (a,b) in zip(p[:-1],p[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); n=int(L//22)+1
        for i in range(n):
            t0=i/n; t1=min((i+0.6)/n,1)
            d.line([(a[0]+(b[0]-a[0])*t0,a[1]+(b[1]-a[1])*t0),(a[0]+(b[0]-a[0])*t1,a[1]+(b[1]-a[1])*t1)],fill=c,width=w)
def path(p,c=GREY,w=4,dash=False):
    (dashed if dash else (lambda q,c,w: d.line(q,fill=c,width=w)))(p,c,w); head(*p[-1],*p[-2],c)
def arrow(a,b):
    (x1,y1),(x2,y2)=nodes[a][:2],nodes[b][:2]
    sx,sy=x1,y1+BH/2; ex,ey=x2,y2-BH/2
    if abs(x2-x1)>BW and abs(y2-y1)<BH: sx,sy=x1+BW/2*(1 if x2>x1 else -1),y1; ex,ey=x2-BW/2*(1 if x2>x1 else -1),y2
    path([(sx,sy),(ex,ey)])
def box(n):
    x,y,t,s,c=nodes[n]; d.rounded_rectangle([x-BW/2,y-BH/2,x+BW/2,y+BH/2],radius=14,fill=c,outline='black',width=3)
    f=F(24,True); w=d.textlength(t,font=f); d.text((x-w/2,y-34),t,font=f,fill='black')
    f=F(18); w=d.textlength(s,font=f); d.text((x-w/2,y+2),s,font=f,fill='#333333')
def label(x,y,t,c='#1f5fa8'):
    f=F(17); w=d.textlength(t,font=f); d.rectangle([x-3,y-2,x+w+3,y+20],fill='white'); d.text((x,y),t,font=f,fill=c)

edges=[('E1','E4'),('E3','E4'),('E2','E6'),('E6','E7'),('E6','E8'),('E7','E9'),('E10','E11'),
       ('E8','AV'),('E11','AV'),('AV','E12'),('E9','E12')]
for a,b in edges: arrow(a,b)
BLUE='#1f5fa8'
# E6 -> E9 : la distance de 341 km
path([(960+BW/2-40,380+BH/2),(1340-BW/2+40,590-BH/2)],BLUE)
label(1110,470,'341 km')
# E5 -> E9 : le royaume, contourne E7 par la droite
path([(1480,170+BH/2),(1540,250),(1540,520),(1480,590-BH/2)])
label(1548,300,'royaume',GREY)
# E9 -> E10 : Chartres (vitrail)
path([(1340+BW/2,620),(1760-BW/2,690)],BLUE)
label(1470,672,'Chartres')
# E9 -> E11 : le narrateur (lieu du dernier chevalier)
path([(1340+BW/2,570),(1560,570),(1560,905),(1760-BW/2,905)],BLUE)
label(1568,780,'Bayard')
# E5 -> E11 : pi
path([(1340+BW/2,170),(1940,170),(1940,920-BH/2-60),(1760+BW/2-30,920-BH/2)],BLUE)
label(1530,140,'π')
# E1 -> E7 : la garde d'E1 sert de référence (parallèle)
path([(200,170-BH/2),(200,92),(1150,92),(1150,380),(1340-BW/2,380)],BLUE,dash=True)
label(520,70,"garde d'E1 = référence de la nouvelle garde (parallèle)")
# E1 -> E11 : la lame contrôle Saint-Palais
path([(200-BW/2,170),(18,170),(18,1150),(1575,1150),(1575,940),(1760-BW/2,940)],BLUE,dash=True)
label(40,1124,'lame d\'E1 : passe à 0,2 km de Saint-Palais (contrôle de Montsalvage)')
for n in nodes: box(n)
d.text((20,16),"Enchaînement des énigmes (flèche = « est nécessaire pour »)",font=F(28,True),fill='black')
d.text((20,H-40),"rose : lieux et tracés de base · bleu : constructions dérivées · gris : sans suite connue · jaune : le monument · vert : l'itinéraire local · pointillés : contrôle",font=F(19),fill='#333333')
im.save('images/schema_00_chaine_enigmes.png'); print('ok')
