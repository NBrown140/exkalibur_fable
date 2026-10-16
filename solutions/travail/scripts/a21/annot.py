# Image annotée : table redressée (photo Commons 2014-09-02), axe d'Arthur en haut, angles horaires
import json, math, numpy as np
from PIL import Image, ImageDraw, ImageFont
S='/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/bdddf0bf-827c-4aff-b713-5a21a862a9f6/scratchpad/chantier4'
OUT='/Users/nbrown/code/personnal/exkalibur_fable/solutions/travail/A21_table_winchester_angles.png'
base=Image.open(S+'/work/table_redressee.png').convert('RGB')
M=330; W=base.size[0]+2*M
im=Image.new('RGB',(W,W+120),(250,248,242))
mask=Image.new('L',base.size,0); ImageDraw.Draw(mask).ellipse([1050-978,1050-978,1050+978,1050+978],fill=255)
im.paste(base,(M,M),mask)
d=ImageDraw.Draw(im,'RGBA')
F='/System/Library/Fonts/Supplemental/Arial.ttf'; FB='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
f18=ImageFont.truetype(F,22); f24=ImageFont.truetype(FB,26); f30=ImageFont.truetype(FB,34); f20=ImageFont.truetype(F,24)
C=(M+1050,M+1050)
def P(t,r): return (C[0]+r*math.sin(math.radians(t)),C[1]-r*math.cos(math.radians(t)))
cells=json.load(open(S+'/work/cells.json'))
seps=[13.1]+[c['hi'] for c in cells]
# limites de secteurs
for i,s in enumerate(seps):
    hidden=(i==len(seps)-1)
    col=(255,230,0,230) if not hidden else (255,230,0,120)
    if hidden:
        for k in range(345,960,30): d.line([P(s,k),P(s,k+15)],fill=col,width=3)
    else: d.line([P(s,345),P(s,960)],fill=col,width=3)
    x,y=P(s,1005); d.text((x,y),f'{s:.1f}°',font=f18,fill=(120,90,0),anchor='mm')
# noms
cand={'galahallt':(0,160,255),'launcelot deulake':(0,170,0),'pcyvale':(200,0,200),'ectorde marys':(255,120,0),'mordrede':(220,0,0)}
for c in cells:
    x,y=P(c['mid'],1085)
    nm=c['name'].split()[0]
    colr=cand.get(c['name'],(60,60,60))
    d.text((x,y),f"{c['n']}. {nm}",font=f24 if c['name'] in cand else f20,fill=colr,anchor='mm')
    x2,y2=x,y+30; d.text((x2,y2),f"{c['mid']:.1f}°",font=f18,fill=colr,anchor='mm')
    if c['name'] in cand:
        bb=[C[0]-975,C[1]-975,C[0]+975,C[1]+975]
        d.arc(bb,c['lo']-90,c['hi']-90,fill=colr+(255,),width=14)
# roi
x,y=P(0,1080); d.text((x,y),'ARTHUR (axe 0°)',font=f30,fill=(0,0,0),anchor='mm')
d.line([P(0,0),P(0,960)],fill=(255,255,255,200),width=2)
# rayons de référence
for t,colr,lab in ((64.995,(0,230,255,255),'cap 65,0° cherché'),(295.005,(0,230,255,150),'295°'),(25,(0,230,255,150),'25°'),(335,(0,230,255,150),'335°'),(115,(0,230,255,150),'115°')):
    w=7 if t==64.995 else 3
    d.line([C,P(t,1170)],fill=colr,width=w)
    x,y=P(t,1200) if w==3 else P(t,1235); d.text((x,y),lab,font=f24 if w==7 else f20,fill=(0,140,170),anchor='mm')
# épée
co=np.load(S+'/work/sword_line.npy')
ya,yb=150,520; d.line([(M+co[0]*ya+co[1],M+ya),(M+co[0]*yb+co[1],M+yb)],fill=(255,0,255,255),width=6)
x,y=(M+co[0]*150+co[1]-20,M+120); d.text((x,y),"épée : 25,8° à gauche de l'axe = 64,2° sur l'horizontale",font=f24,fill=(200,0,200),anchor='rm')
# sépale de la rose
d.line([C,P(66.4,250)],fill=(0,200,0,255),width=4); x,y=P(66.4,285); d.text((x,y),'sépale 66,4°',font=f18,fill=(0,120,0),anchor='lm')
d.ellipse([C[0]-8,C[1]-8,C[0]+8,C[1]+8],fill=(255,0,0))
# légende
L0=W-140
txt=["A21 — Table ronde de Winchester, photo Wikimedia Commons « Winchester Round Table 2014-09-02.jpg » (CC BY 4.0), redressée :",
"centre = intersection des 23 filets rouges ; ellipse intérieure → cercle (aplatissement 0,974) ; axe 0° = axe de symétrie (Arthur), angles horaires.",
"Jaune : limites de secteurs mesurées (pointillé : limite cachée sous le panneau, supposée symétrique). 26 divisions de 13,9° (roi = 2), écart-type 0,3°.",
"Couleurs : candidats « dernier chevalier » (Galahallt, Launcelot, Pcyvale, Ectorde = Hector, Mordrede). Cyan : cap 65° cherché et ses symétriques.",
"Magenta : lame de l'épée d'Arthur. Aucune limite ni aucun centre de secteur ne tombe à moins de 1° de 65°, 25°, 115°, 295° ou 335°."]
for i,t in enumerate(txt): d.text((40,L0+i*44),t,font=f20,fill=(0,0,0))
im=im.resize((im.size[0]*2//3,im.size[1]*2//3),Image.LANCZOS)
im.save(OUT,optimize=True); print(OUT,im.size)
