# Carte sommaire de l'énigme 7 : la nouvelle garde, les quillons de l'énigme 4 déplacés de 341 km, le piège de Dol.
import math
from cartes_sommaires import Map, P, C, G, sph, carto, GRIS, TITRE, km

DOL=(48.5506,-1.7577)
ROUGE='#c0392b'

def fleche(m,a,b,color,w=4):
    m.line([a,b],color,w,dash=(12,9))
    g=G.Inverse(*a,*b); az=math.radians(g['azi2'])
    x,y=m.px(*b); dx,dy=math.sin(az),-math.cos(az)
    m.d.polygon([(x+dx*6,y+dy*6),(x-dx*20+dy*10,y-dy*20-dx*10),(x-dx*20-dy*10,y-dy*20+dx*10)],fill=color)

def s07():
    m=Map(carto,8,47.15,51.9,-5.7,3.5,256)
    # hérité (gris) : les quillons de l'énigme 4 sur le chemin royal, et leur déplacement de 341 km
    m.line([P['tintagel'],P['silchester'],P['westminster']],GRIS,7)
    for a,b in [('tourlondres','stechapelle'),('stonehenge','rennes'),('tintagel','lorient')]:
        fleche(m,P[a],P[b],GRIS,4)
    # le piège : Sainte-Chapelle -> Dol, prolongé vers l'ouest
    g=G.Inverse(*P['stechapelle'],*DOL); far=G.Direct(*DOL,g['azi2'],230000)
    m.line([P['stechapelle'],DOL,(far['lat2'],far['lon2'])],ROUGE,4,dash=(10,10))
    # produit : la nouvelle garde
    g=G.Inverse(*P['rennes'],*P['lorient']); fin=G.Direct(*P['lorient'],g['azi2'],8000)
    m.line([P['stechapelle'],P['rennes'],P['lorient'],(fin['lat2'],fin['lon2'])],C['e7'],9)
    m.mark(*P['stechapelle'],'Sainte-Chapelle, « le lieu très saint »','black',10,24,-470,-46,bold=True)
    m.mark(*P['rennes'],'Rennes (REDNES)','black',9,26,-60,14,bold=True)
    m.mark(*P['paimpont'],'Brocéliande (Paimpont)','#4b2a7a',8,24,-160,18,bold=True)
    m.mark(*P['lorient'],'Lorient, « l\'Orient »','black',9,26,-150,18,bold=True)
    m.mark(*DOL,'Dol','#8a1f1f',7,24,10,-34,bold=True)
    m.mark(*P['tintagel'],'Tintagel',GRIS,7,22,-30,14,bold=True)
    m.mark(*P['westminster'],'Westminster',GRIS,7,22,-150,-30,bold=True)
    m.mark(*P['tourlondres'],'Tour de Londres',GRIS,6,20,14,-6)
    m.mark(*P['stonehenge'],'Stonehenge',GRIS,6,20,12,-4)
    # étiquettes
    x,y=m.px(50.95,-3.9); m.text(x,y+14,'quillons de l\'énigme 4 (chemin royal)',22,GRIS,True)
    for a,b,dx,dy in [('tourlondres','stechapelle',14,-10),('stonehenge','rennes',14,-10),('tintagel','lorient',-150,0)]:
        gg=G.Inverse(*P[a],*P[b]); mid=G.Direct(*P[a],gg['azi1'],gg['s12']*0.5); x,y=m.px(mid['lat2'],mid['lon2'])
        m.text(x+dx,y+dy,km(sph(P[a],P[b])),22,GRIS,True)
    x,y=m.px(48.42,-4.2); m.text(x-40,y-40,'piège : vers Dol, 85,1°',22,ROUGE,True)
    x,y=m.px(48.30,-0.3); m.text(x-60,y+16,'nouvelle garde',28,C['e7'],True)
    m.legend([(C['e7'],'produit : la nouvelle garde, Sainte-Chapelle → Lorient'),
              (GRIS,'hérité : les quillons de l\'énigme 4, déplacés de 341 km'),
              (ROUGE,'piège : la parallèle à la garde de l\'énigme 1, vers Dol')],m.im.width-790,m.im.height-150,22,760)
    m.scale(100); m.save('carte_sommaire_07.jpg',TITRE(7,'la nouvelle garde'))

if __name__=='__main__':
    s07()
