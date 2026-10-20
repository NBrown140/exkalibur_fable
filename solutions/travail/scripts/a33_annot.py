"""A33 - planche annotée de l'épée peinte (A33_epee.png) : pommeau, garde (calice + pattes), ricasso (dragon), fissure, pointe, et la face visible de l'épée réelle."""
from PIL import Image, ImageDraw, ImageFont
P='/Users/nbrown/code/personnal/exkalibur_fable/Photos/'
D='/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/53ff3800-7e62-4489-a628-6ea999160d18/scratchpad/community/exkalibur/images_travail/'
OUT='/Users/nbrown/code/personnal/exkalibur_fable/solutions/travail/A33_epee.png'
try: F=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",22); Fb=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",26)
except: F=Fb=None
def fit(im,w,h):
    r=min(w/im.width,h/im.height); return im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
e1=Image.open(P+'non_recadrees/enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg')
e3=Image.open(P+'non_recadrees/enluminure_03_r2_gauche_biche_pont_grille.jpg')
e4=Image.open(P+'non_recadrees/enluminure_04_r2_droite_serpent_couronne_saint.jpg')
e12=Image.open(P+'non_recadrees/enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg')
q1=Image.open(D+'planche_q1.jpg'); gu=Image.open(D+'rayure_photo_guilhem.jpg'); svg=Image.open(D+'rayure_svg_render.png').convert('RGB')
reel=Image.open(P+'epee_reelle_puydufou_grand_plan.jpg')
panels=[
 ("A. Pommeau (enl. 1) : octogone a 8 faces striees (53-55 traits), disque rouge, TROIS losanges blancs en triangle pointe en bas", e1.crop((1830,1060,2230,1440))),
 ("B. Garde (planche HD) : tetes de dragons aux deux bouts des quillons, anneau + chainons a droite", q1.crop((370,120,780,300))),
 ("C. Centre de la garde (enl. 4) : le 'calice' trapezoidal (3 bandes, 2 ocelles, stries) enserre par deux pattes a trois griffes", e4.crop((0,1050,420,1400))),
 ("D. Ricasso (enl. 3) : dragon dore (tete a droite, oeil, gueule) dans des rinceaux ; pas de croix celtique", e3.crop((2100,1380,2420,1920))),
 ("E. Fissure de la lame (photo communautaire) : tronc en zigzag sur la moitie droite, 3 branches ; longe les enl. 7-8", gu.crop((320,150,600,1130))),
 ("F. Trace communautaire de la fissure (rayure_svg_render) : noir = tronc, couleurs = branches", svg),
 ("G. Pointe (enl. 12) : lame a arete mediane, pointe sur la tour rouge, couronne en dessous", e12.crop((560,0,860,330))),
 ("H. Epee reelle, face photographiee (Puy du Fou) : triquetra au centre de la garde, croix celtique + lauriers sur le ricasso, 'Arthurus Pendragon' sur la lame", reel.crop((550,780,1250,1000))),
]
W=1800; cols=4; cw=W//cols; ch=620; rows=(len(panels)+cols-1)//cols
im=Image.new('RGB',(W,rows*(ch+70)+60),'white'); d=ImageDraw.Draw(im)
d.text((15,15),"A33 - L'epee peinte au centre de la planche des enluminures (face 'dragon/calice') et l'epee reelle (face 'croix celtique')",fill='black',font=Fb)
import textwrap
for i,(cap,p) in enumerate(panels):
    r,c=divmod(i,cols); x0=c*cw+10; y0=60+r*(ch+70)
    t=fit(p,cw-20,ch-90); im.paste(t,(x0,y0))
    y=y0+t.height+4
    for line in textwrap.wrap(cap,46): d.text((x0,y),line,fill=(20,20,20),font=F); y+=24
im.save(OUT); print(OUT, im.size)
