# Figures de 00_Intro : les vues d'ensemble entières, le parchemin des textes et la planche des enluminures
# annotés du même signe du zodiaque (même couleur sur les deux), et les douze signes recadrés dans les enluminures.
# Usage : python3 intro_zodiaque.py   (depuis n'importe où)
import pathlib, glob
from PIL import Image, ImageDraw, ImageFont
RACINE=pathlib.Path(__file__).resolve().parents[3]
IMG=RACINE/'solutions'/'images'; PHOTOS=RACINE/'Photos'
SYM=lambda s: ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Unicode.ttf',s)
BOLD=lambda s: ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',s)

# texte n : (glyphe, nom, enluminure, couleur, boîte du signe dans l'enluminure)
Z={1:('♈','belier',1,'#c0392b',(1150,1200,1480,1531)),2:('♉','taureau',2,'#1e8449',(120,780,600,1187)),
   3:('♊','gemeaux',3,'#2471a3',(950,100,1350,520)),4:('♋','cancer',4,'#7d3c98',(880,770,1220,1000)),
   5:('♌','lion',10,'#b9770e',(900,40,1380,560)),6:('♍','vierge',7,'#117a65',(1060,340,1600,1110)),
   7:('♎','balance',6,'#34495e',(330,380,710,670)),8:('♏','scorpion',12,'#ad1457',(200,0,950,380)),
   9:('♐','sagittaire',8,'#6e2c00',(100,60,520,640)),10:('♑','capricorne',5,'#283593',(1240,420,1600,1090)),
   11:('♒','verseau',11,'#00838f',(950,40,1560,410)),12:('♓','poissons',9,'#d35400',(830,640,1330,920))}

def badge(d,x,y,glyphe,ligne1,ligne2,couleur,droite=False,s=1.0):
    g,f1,f2=SYM(int(44*s)),BOLD(int(40*s)),BOLD(int(22*s))
    w=max(d.textlength(glyphe,font=g)+d.textlength(' '+ligne1,font=f1),d.textlength(ligne2,font=f2) if ligne2 else 0)+int(20*s)
    h=int((58 if not ligne2 else 84)*s)
    if droite: x=x-w
    d.rounded_rectangle([x,y,x+w,y+h],radius=int(10*s),fill=couleur,outline='white',width=3)
    d.text((x+int(10*s),y+int(4*s)),glyphe,font=g,fill='white')
    d.text((x+int(10*s)+d.textlength(glyphe,font=g),y+int(8*s)),' '+ligne1,font=f1,fill='white')
    if ligne2: d.text((x+int(10*s),y+int(54*s)),ligne2,font=f2,fill='white')

def entieres():
    for src,dst in [('00_parchemin_textes_vue_ensemble.jpg','intro_entier_parchemin_textes.jpg'),
                    ('00_parchemin_enluminures_vue_ensemble.jpg','intro_entier_planche_enluminures.jpg'),
                    ('00_carte_generale_excalibur.jpg','intro_entier_carte.jpg'),
                    ('00_preambule_amis_aventuriers.jpg','intro_entier_preambule.jpg'),
                    ('epee_reelle_puydufou_grand_plan.jpg','intro_epee_reelle.jpg'),
                    ('epee_reelle_pommeau_zoom_faces.png','intro_epee_pommeau.jpg')]:
        Image.open(PHOTOS/src).convert('RGB').save(IMG/dst,quality=85); print(dst)

def textes_annotes():
    im=Image.open(PHOTOS/'00_parchemin_textes_vue_ensemble.jpg').convert('RGB'); d=ImageDraw.Draw(im); W=im.width
    haut={1:449,2:984,3:1323,4:1667,5:1944,6:55,7:412,8:689,9:1052,10:1335,11:1655,12:1871}   # haut de chaque lettrine
    for n,(g,_,_,c,_) in Z.items():
        if n<=5: badge(d,8,haut[n],g,str(n),None,c)
        else: badge(d,W-8,haut[n],g,str(n),None,c,droite=True)
    d.rounded_rectangle([8,55,8+150,55+40],radius=8,fill='#555555',outline='white',width=3)
    d.text((18,61),'préambule',font=BOLD(24),fill='white')
    im.save(IMG/'intro_textes_annotes.jpg',quality=85); print('intro_textes_annotes.jpg')

def planche_annotee():
    im=Image.open(PHOTOS/'00_parchemin_enluminures_vue_ensemble.jpg').convert('RGB'); d=ImageDraw.Draw(im); W=im.width
    rangs=[30,480,868,1250,1632,2026]   # haut des six rangées d'enluminures
    par_enl={e:(n,g,c) for n,(g,_,e,c,_) in Z.items()}
    for e in range(1,13):
        n,g,c=par_enl[e]; r=(e-1)//2; gauche=(e%2==1)
        badge(d,12 if gauche else W-12,rangs[r]+(60 if r==0 else 12),g,f'texte {n}',f'enluminure {e}',c,droite=not gauche,s=0.9)
    im.save(IMG/'intro_planche_annotee.jpg',quality=85); print('intro_planche_annotee.jpg')

def signes():
    (IMG/'zodiaque').mkdir(exist_ok=True)
    enl={int(pathlib.Path(f).name.split('_')[1]):f for f in glob.glob(str(IMG/'enluminures'/'*.jpg'))}
    for n,(_,nom,e,_,b) in Z.items():
        c=Image.open(enl[e]).convert('RGB').crop(b); H=420
        c.resize((int(c.width*H/c.height),H),Image.Resampling.LANCZOS).save(IMG/'zodiaque'/f'signe_{n:02d}_{nom}.jpg',quality=88)
    print('zodiaque/ : 12 signes')

if __name__=='__main__':
    entieres(); textes_annotes(); planche_annotee(); signes()
