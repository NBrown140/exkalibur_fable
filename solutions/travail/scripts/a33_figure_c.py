"""A33 - trace la figure des six C (projection Lambert-93 approx. par pyproj) + cercle des 4 C + droite SP->Avalon + épée E1."""
import math
from pyproj import Transformer
from PIL import Image, ImageDraw, ImageFont
T = Transformer.from_crs("EPSG:4326","EPSG:2154",always_xy=True)
C = [("Clermont",45.7787,3.0866),("Cluny",46.4343,4.6589),("Cîteaux",47.1285,5.0939),("Clairvaux",48.1483,4.7885),("Chartres",48.4478,1.4875)]
SIX = [("Grande-Chartreuse",45.3636,5.7924),("Caussade",44.1606,1.5389),("Caylus",44.2367,1.7719),("Crozes-Hermitage",45.0847,4.8544)]
SP=(43.3292,-1.0325); AV=(45.4291,6.0308)
E1 = {"León":(42.5987,-5.5671),"Montségur":(42.8756,1.8325),"Valence":(39.4699,-0.3763),"Urquhart":(57.3241,-4.4423)}
ctr=(47.3385,2.7977); R=174.6e3
def P(lat,lon): return T.transform(lon,lat)
xs=[];ys=[]
pts={n:P(la,lo) for n,la,lo in C}; pts.update({n:P(la,lo) for n,la,lo in SIX}); pts["Saint-Palais"]=P(*SP); pts["Avalon"]=P(*AV)
pts.update({k:P(*v) for k,v in E1.items()})
allp=list(pts.values())+[P(*ctr)]
minx=min(p[0] for p in allp)-60e3; maxx=max(p[0] for p in allp)+60e3; miny=min(p[1] for p in allp)-60e3; maxy=max(p[1] for p in allp)+60e3
W=1400; s=W/(maxx-minx); H=int((maxy-miny)*s)
im=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(im)
def px(p): return (int((p[0]-minx)*s), int((maxy-p[1])*s))
try: f=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",20)
except: f=None
# épée E1
d.line([px(pts["Valence"]),px(pts["Urquhart"])],fill=(180,180,180),width=4)
d.line([px(pts["León"]),px(pts["Montségur"])],fill=(180,180,180),width=4)
# cercle 4 C
cx,cy=px(P(*ctr)); r=R*s; d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=(120,160,255),width=2)
d.ellipse([cx-4,cy-4,cx+4,cy+4],fill=(120,160,255))
# droite SP->Avalon (en projection, quasi géodésique à cette échelle)
d.line([px(pts["Saint-Palais"]),px(pts["Avalon"])],fill=(255,150,0),width=2)
# chaîne des 5 C
seq=[pts[n] for n,_,_ in C]
d.line([px(p) for p in seq],fill=(200,0,0),width=4)
for n,_,_ in C:
    x,y=px(pts[n]); d.ellipse([x-7,y-7,x+7,y+7],fill=(200,0,0)); d.text((x+10,y-10),n,fill=(120,0,0),font=f)
# 6e C candidats
for n,_,_ in SIX:
    x,y=px(pts[n]); d.ellipse([x-6,y-6,x+6,y+6],outline=(0,120,0),width=3); d.text((x+10,y-10),n,fill=(0,100,0),font=f)
d.line([px(pts["Chartres"]),px(pts["Grande-Chartreuse"])],fill=(0,150,0),width=3)
for n in ["Saint-Palais","Avalon"]:
    x,y=px(pts[n]); d.ellipse([x-6,y-6,x+6,y+6],fill=(255,150,0)); d.text((x+10,y-10),n,fill=(150,80,0),font=f)
d.text((20,20),"A33 - Figure des C (Lambert-93). Rouge : 5 C reliés dans l'ordre ; bleu : cercle des 4 C (r=174,6 km) ; vert : 6e C candidats, Chartres->Grande-Chartreuse ; orange : Saint-Palais->Avalon ; gris : épée E1",fill=(0,0,0),font=f)
im.save("/Users/nbrown/code/personnal/exkalibur_fable/solutions/travail/A33_six_C_figure.png")
print(W,H)
