from PIL import Image, ImageDraw, ImageFont
src='/Users/nbrown/code/personnal/exkalibur_fable/Photos/enluminure_11_zoom_00_vue_complete.jpg'
im=Image.open(src).convert('RGB'); W,H=im.size
F=lambda s,b=False: ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf' if b else '/System/Library/Fonts/Supplemental/Arial.ttf',s)
d=ImageDraw.Draw(im)
def tag(x,y,n,col='#ffdd00'):
    r=34; d.ellipse([x-r,y-r,x+r,y+r],fill=col,outline='black',width=4); f=F(40,True)
    w=d.textlength(str(n),font=f); d.text((x-w/2,y-24),str(n),font=f,fill='black')
items=[(1,954,243,'rocher orange marqué « 3 », sous le château noir (en haut du bras montant)'),
 (2,2240,832,'grande roche grise marquée « ? » : la grande roche ; « ? » = 11 si l\'on suit la numérotation de Machrie Moor (1-5 et 11)'),
 (3,2176,1370,'rocher orange marqué « 1 »'),(4,819,1024,'rocher orange marqué « 5 »'),
 (5,1472,717,'centre de la croix : la jonction des chemins (clairière)'),
 (6,1555,470,'bras montant vers le dragon et le château : la cascade / les eaux enchantées'),
 (7,1088,790,'bras de gauche (5 pierres roses) vers l\'ermite'),(8,1920,880,'bras descendant à droite (5 pierres crème) vers la roche « ? »'),
 (9,1280,1114,'bras descendant à gauche, vers les rochers 5 et au carreau'),
 (10,1510,600,'pierre R (1re du bras montant)'),(11,1344,717,'pierre R (2e du bras gauche)'),(12,2189,1050,'pierre R (dernière du bras droit)'),(13,1114,1293,'pierre R (dernière du bras bas)'),
 (14,1152,474,'roche au cœur sous la patte du dragon'),(15,1830,1382,'roche blanche au carreau'),(16,845,1178,'roche blanche à la pique'),
 (17,538,896,'l\'ermite et son livre rouge (Apocalypse, chiffre II)'),(18,1830,128,'les trois croix (Golgotha, Consummatum est)'),(19,1280,320,'dragon blanc à trois têtes (Cerbère, ultime traversée)')]
for n,x,y,t in items: tag(x,y,n)
# legend panel below
L=Image.new('RGB',(W,H+1000),'white'); L.paste(im,(0,0)); d=ImageDraw.Draw(L); f=F(34); fb=F(40,True)
d.text((40,H+20),"Enluminure 11 lue comme un plan de la clairière (lecture retenue, confiance 30 %)",font=fb,fill='black')
col=0; y0=H+90
for i,(n,x,y,t) in enumerate(items):
    cx=40 if i<10 else W//2+20; cy=y0+(i%10)*88
    d.ellipse([cx,cy,cx+50,cy+50],fill='#ffdd00',outline='black',width=3); w=d.textlength(str(n),font=F(30,True)); d.text((cx+25-w/2,cy+8),str(n),font=F(30,True),fill='black')
    # wrap
    words=t.split(); line='';lines=[]
    for wd in words:
        if d.textlength(line+' '+wd,font=f)>W//2-120: lines.append(line); line=wd
        else: line=(line+' '+wd).strip()
    lines.append(line)
    for k,ln in enumerate(lines[:2]): d.text((cx+70,cy+2+k*38),ln,font=f,fill='black')
L.save('/Users/nbrown/code/personnal/exkalibur_fable/solutions/images/enluminure_11_annotee.jpg',quality=88); print(L.size)
