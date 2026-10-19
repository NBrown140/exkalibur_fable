# A46 : annotation geometrique de l'enluminure 11 (pixels de la vue complete 2560x1920)
import math
from PIL import Image, ImageDraw
im=Image.open('Photos/enluminure_11_zoom_00_vue_complete.jpg').convert('RGB')
d=ImageDraw.Draw(im)
c=(1570,690)
st={'3':(1000,340),'D':(1100,450),'C':(2050,550),'?':(2280,850),'1':(2200,1400),'carreau':(1850,1400),'pique':(900,1150),'5':(900,1000)}
def brg(p): return math.degrees(math.atan2(p[0]-c[0],-(p[1]-c[1])))%360
d.ellipse([c[0]-12,c[1]-12,c[0]+12,c[1]+12],outline=(255,255,0),width=5)
d.line([c,(c[0],c[1]-700)],fill=(255,255,255),width=3)  # haut = 0
for k,p in st.items():
    d.line([c,p],fill=(0,255,255),width=3); d.text((p[0]+10,p[1]-30),f'{k} {brg(p):.0f}',fill=(255,255,0),font_size=34) if hasattr(d,'text') else None
t=math.radians(65); e=(c[0]+1000*math.sin(t),c[1]-1000*math.cos(t))
d.line([c,e],fill=(255,0,255),width=6); d.text((e[0]-330,e[1]-10),'65 deg (cible)',fill=(255,0,255),font_size=40)
# halo ermite et medaillon (cercles identifies)
d.ellipse([500-110,505-110,500+110,505+110],outline=(0,255,0),width=5)
d.ellipse([320-143,1693-143,320+143,1693+143],outline=(0,255,0),width=5)
d.line([(320,1693),c],fill=(0,255,0),width=3); d.text((340,1480),f'medaillon->centre {brg((320,1693)) if False else math.degrees(math.atan2(c[0]-320,-(c[1]-1693))):.0f}',fill=(0,255,0),font_size=34)
im.resize((1920,1440)).save('solutions/travail/A46_enluminure11_geometrie.png')
