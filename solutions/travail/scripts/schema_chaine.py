from PIL import Image, ImageDraw, ImageFont
import math
F=lambda s,b=False: ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf' if b else '/System/Library/Fonts/Supplemental/Arial.ttf',s)
W,H=2000,1150; im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
BW,BH=345,86
nodes={ # name:(x,y,title,sub,color)
 'E1':(200,120,'E1 In principio',"l'épée : lame + garde",'#fde0dd'),
 'E3':(580,120,'E3 Ecce homo','Tintagel','#fde0dd'),
 'E2':(960,120,'E2 Terra incognita','Tour de Londres','#fde0dd'),
 'E5':(1340,120,'E5 Lux in tenebris','Carnac–Stonehenge = royaume','#fde0dd'),
 'E10':(1760,120,'E10 Omnia vincit amor','Eilean Donan → Machrie : 193 km','#fde0dd'),
 'E4':(390,330,'E4 Rex Dei gratia','chemin royal, quillons déplacés','#e0ecf4'),
 'E6':(960,330,'E6 Libera nos a malo','4 C = 341 km ; Sainte-Chapelle','#e0ecf4'),
 'E7':(1340,330,'E7 Sub rosa','nouvelle garde → Lorient','#e0ecf4'),
 'E8':(700,540,'E8 Ultima cena','Cité → Payns ; Hugues de Payns','#e0ecf4'),
 'E9':(1340,540,'E9 Noli me tangere','croisée + 341 km → Chartres ; Bayard','#e0ecf4'),
 'E11':(1760,540,'E11 Consummatum est','Saint-Palais, 193 × π km, cap 65°','#e0ecf4'),
 'AV':(1340,760,"TOUR D'AVALON",'Hugues d\'Avalon ; arrivée du cap 65°','#ffe9a8'),
 'E12':(1340,980,'E12 Ad vitam aeternam','rempart → clairière → roche → souche → coffre','#d9f2d9'),
}
edges=[('E1','E4'),('E3','E4'),('E2','E6'),('E6','E7'),('E6','E8'),('E5','E9'),('E7','E9'),('E10','E11'),('E9','E11'),('E5','E11'),('E8','AV'),('E11','AV'),('AV','E12'),('E9','E12')]
def box(n):
    x,y,t,s,c=nodes[n]; d.rounded_rectangle([x-BW/2,y-BH/2,x+BW/2,y+BH/2],radius=14,fill=c,outline='black',width=3)
    f=F(24,True); w=d.textlength(t,font=f); d.text((x-w/2,y-34),t,font=f,fill='black')
    f=F(18); w=d.textlength(s,font=f); d.text((x-w/2,y+2),s,font=f,fill='#333333')
def arrow(a,b):
    (x1,y1),(x2,y2)=nodes[a][:2],nodes[b][:2]
    # start at bottom of a, end at top of b
    sx,sy=x1,y1+BH/2; ex,ey=x2,y2-BH/2
    if abs(x2-x1)>BW and abs(y2-y1)<BH: sx,sy=x1+BW/2*(1 if x2>x1 else -1),y1; ex,ey=x2-BW/2*(1 if x2>x1 else -1),y2
    d.line([(sx,sy),(ex,ey)],fill='#444444',width=4)
    ang=math.atan2(ey-sy,ex-sx); L=18
    d.polygon([(ex,ey),(ex-L*math.cos(ang-0.4),ey-L*math.sin(ang-0.4)),(ex-L*math.cos(ang+0.4),ey-L*math.sin(ang+0.4))],fill='#444444')
for a,b in edges: arrow(a,b)
for n in nodes: box(n)
d.text((20,16),"Enchaînement des énigmes (flèche = « est nécessaire pour »)",font=F(28,True),fill='black')
d.text((20,H-40),"rose : lieux et tracés de base · bleu : constructions dérivées · jaune : le monument · vert : l'itinéraire local",font=F(20),fill='#333333')
im.save('images/schema_00_chaine_enigmes.png'); print('ok')
