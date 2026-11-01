# Cartes sommaires : une par énigme, même style.
# En couleur ce que l'énigme produit ; en gris ce qu'elle hérite des énigmes précédentes ou ce qu'elle transmet.
# Usage : python3 cartes_sommaires.py s01 s02 …   (ou sans argument : toutes)
import sys
_argv=sys.argv; sys.argv=sys.argv[:1]
from cartes_explication import Map, P, C, G, sph, carto, ign  # noqa: F401 (réexportés pour les cartes NN)
sys.argv=_argv
GRIS='#7a7a7a'
TITRE=lambda n,t: f'Énigme {n} — {t}'

def km(x): return f'{x:,.1f}'.replace(',',' ').replace('.',',')+' km'

def s01():
    m=Map(carto,6,38.6,59.3,-12.0,13.0,256)
    m.line([P['leon'],P['montsegur']],C['e1'],9)
    m.line([P['valence'],P['urquhart']],C['e1'],7)
    x,y=m.px(*P['valence']); m.d.ellipse([x-16,y-16,x+16,y+16],fill=C['e1'],outline='white',width=3)
    m.mark(*P['leon'],'León','black',8,26,-70,14,bold=True)
    m.mark(*P['montsegur'],'Montségur','black',8,26,14,-36,bold=True)
    m.mark(*P['rlc'],'Rennes-le-Château','#555555',5,20,12,4)
    rx,ry=m.px(*P['rlc']); m.text(rx+12,ry+28,'« près de 11 lieues » : 35,5 km',20,'#555555')
    m.text(x+24,y-14,'Valence (pommeau)',26,'black',True)
    m.mark(*P['urquhart'],'Urquhart, Loch Ness (pointe)','black',8,26,16,-14,bold=True)
    m.mark(*P['croisement'],'','#c0392b',10)
    cx,cy=m.px(*P['croisement']); m.text(cx-90,cy+26,'« tombeau de Pyrène »',22,'#c0392b',True)
    m.mark(*P['stpalais'],'',GRIS,7)
    sx,sy=m.px(*P['stpalais']); tx,ty=m.px(45.2,-11.6)
    m.d.line([(sx-6,sy-4),(tx+300,ty+30)],fill=GRIS,width=2)
    m.text(tx,ty,'Saint-Palais (énigme 11),',22,GRIS,True); m.text(tx,ty+28,'à 0,2 km de la lame',22,GRIS,True)
    gx,gy=m.px(42.75,-4.6); m.text(gx-10,gy+52,'GARDE  604,9 km',28,C['e1'],True)
    lx,ly=m.px(48.6,-2.7); m.text(lx+22,ly,'LAME  2 006,4 km',28,C['e1'],True)
    m.legend([(C['e1'],'produit : la garde et la lame'),(GRIS,'transmis : Saint-Palais, sur la lame (E11)')],30,70,22,560)
    m.scale(200); m.save('carte_sommaire_01.jpg',TITRE(1,"l'épée posée sur l'Europe"))

if __name__=='__main__':
    for fn in (sys.argv[1:] or sorted(k for k in list(globals()) if k[:1]=='s' and k[1:].isdigit())):
        globals()[fn]()
