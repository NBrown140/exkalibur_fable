# Carte sommaire de l'énigme 5 : le royaume Carnac -> Stonehenge, et son usage à l'énigme 9.
from cartes_sommaires import Map, P, C, G, sph, carto, GRIS, TITRE, km

def s05():
    m=Map(carto,8,46.9,51.8,-5.6,2.9,256)
    g=G.Inverse(*P['carnac'],*P['stonehenge'])
    # transmis (gris) : la garde d'E7, la croisée et le report de 341 km vers Chartres (E9)
    m.line([P['stechapelle'],P['rennes'],P['lorient']],GRIS,5,dash=(18,10))
    m.line([P['camors'],P['chartres']],GRIS,5,dash=(14,10))
    x1,y1=m.px(*P['chartres']); m.d.polygon([(x1+4,y1),(x1-22,y1-11),(x1-22,y1+11)],fill=GRIS)
    # produit : le royaume
    m.line([P['carnac'],P['stonehenge']],C['e5'],9)
    m.mark(*P['carnac'],'Carnac (CARNAC)','black',10,28,-250,6,bold=True)
    m.mark(*P['stonehenge'],'Stonehenge (STANENGES)','black',10,28,16,-40,bold=True)
    m.mark(*P['winchester'],'Winchester, la Table ronde','#333333',7,22,14,0)
    m.mark(*P['camors'],'croisée (énigme 9)',GRIS,8,22,16,-4,bold=True)
    m.mark(*P['chartres'],'Chartres (énigme 9)',GRIS,7,22,-70,-42,bold=True)
    m.mark(*P['stechapelle'],'Sainte-Chapelle',GRIS,6,20,-60,-34)
    mid=G.Direct(*P['carnac'],g['azi1'],g['s12']*0.55); x,y=m.px(mid['lat2'],mid['lon2'])
    m.text(x+30,y-10,f"le royaume : {km(sph(P['carnac'],P['stonehenge']))}, cap {g['azi1']:.1f}°".replace('.',','),26,C['e5'],True)
    cx,cy=m.px(*P['camors']); hx,hy=m.px(*P['chartres'])
    m.text((cx+hx)/2-120,(cy+hy)/2+34,"341 km vers l'est",22,GRIS,True)
    gx,gy=m.px(48.62,0.35); m.text(gx-40,gy-44,'nouvelle garde (énigme 7)',22,GRIS,True)
    for t,(la,lo) in [('ARMORIQUE',(48.35,-4.9)),('BRETAGNE',(51.3,-4.3))]:
        a_,b_=m.px(la,lo); m.text(a_,b_,t,30,'#444444',True)
    m.legend([(C['e5'],'produit : le royaume, Carnac → Stonehenge'),
              (GRIS,'transmis : croisée avec la garde (E7), puis Chartres (E9)')],m.im.width-760,380,22,730)
    m.scale(100); m.save('carte_sommaire_05.jpg',TITRE(5,'le royaume, de l\'Armorique à la Bretagne'))

if __name__=='__main__':
    s05()
