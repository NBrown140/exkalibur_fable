"""Annote la nappe de l'enluminure 5 et le vitrail du Zodiaque de Chartres : cercles sur les huit intrus (sabliers = mois, étoiles = signes)."""
from PIL import Image, ImageDraw, ImageFont
F=lambda s: ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',s)
MOIS,SIGNE='#e8441f','#ffd21a'
# (rangée, rang depuis la gauche, type, lettre, nom) ; rangée : h = haut, q = quadrilobes, b = bas
INTRUS=[('h',4,'m','A','Avril'),('q',4,'m','O','Octobre'),('h',8,'m','N','Novembre'),('h',9,'m','D','Décembre'),
        ('b',4,'s','T','Taureau'),('b',5,'s','C','Cancer'),('q',3,'s','L','Lion'),('b',8,'s','S','Sagittaire')]
def annotate(src,dst,pos,r,fs,label):
    im=Image.open(src).convert('RGB'); d=ImageDraw.Draw(im); f=F(fs)
    lab=[]
    for row,k,t,l,nom in INTRUS:
        x,y=pos[row][k-1]; c=MOIS if t=='m' else SIGNE; rr=r*(1.2 if row=='q' else 1)
        d.ellipse([x-rr,y-rr,x+rr,y+rr],outline=c,width=max(5,int(r/9)))
        txt=label(l,nom,t); tw=d.textlength(txt,font=f)
        ty=y+rr+6 if row=='b' else y-rr-fs-10
        lab.append((x-tw/2,ty,tw,txt,c))
    for bx,ty,tw,txt,c in lab:
        d.rectangle([bx-6,ty-3,bx+tw+6,ty+fs+5],fill='white',outline=c,width=3); d.text((bx,ty),txt,font=f,fill='black')
    im.save(dst,quality=88); print(dst,im.size)
# Nappe (gros plan 1740 x 550)
top=[185,345,490,665,810,980,1120,1285,1420]; quad=[265,590,905,1195,1530]
annotate('images/enluminure_05_nappe_crop.jpg','images/enluminure_05_nappe_annotee.jpg',
  {'h':[(x,240) for x in top],'q':[(x,330) for x in quad],'b':[(x,430) for x in top]},62,26,
  lambda l,nom,t: f"{l} ({'sablier' if t=='m' else 'étoile'})")
# Vitrail couché (3464 x 960)
s=1.732; vt=[160,370,550,765,945,1170,1355,1575,1765]; vq=[265,660,1060,1470,1880]
annotate('images/vitrail_chartres_zodiaque_couche.jpg','images/vitrail_chartres_zodiaque_annote.jpg',
  {'h':[(x*s,150*s) for x in vt],'q':[(x*s,275*s) for x in vq],'b':[(x*s,410*s) for x in vt]},140,44,
  lambda l,nom,t: nom)
