# Carte sommaire de l'énigme 9 : la croisée garde (E7) × royaume (E5) en forêt de Camors, la distance des 4 C vers l'est
# jusqu'à Chartres, et en encart la maison natale du narrateur, à côté de la tour d'Avalon.
from cartes_sommaires import Map, P, C, G, sph, carto, ign, GRIS, TITRE, km

def s09():
    m=Map(carto,8,46.2,49.7,-4.6,5.9,256)
    chambord=(47.6161,1.5170)
    d4c=sph(P['clermont'],P['cluny'])+sph(P['cluny'],P['citeaux'])+sph(P['citeaux'],P['clairvaux'])
    arc=[]
    for az in range(20,161):
        g=G.Direct(*P['camors'],az,d4c*1000); arc.append(m.px(g['lat2'],g['lon2']))
    m.poly(arc,'#aaaaaa',3,dash=(10,8))
    m.line([P['stechapelle'],P['rennes'],P['lorient']],GRIS,6,dash=(18,10))
    m.line([P['carnac'],P['stonehenge']],GRIS,6)
    m.line([P['camors'],P['chartres']],C['e9'],8)
    x1,y1=m.px(*P['chartres']); m.d.polygon([(x1+4,y1),(x1-24,y1-12),(x1-24,y1+12)],fill=C['e9'])
    m.mark(*P['carnac'],'Carnac','#555555',7,22,-90,10)
    m.mark(*P['stechapelle'],'Sainte-Chapelle','#555555',7,22,12,-30)
    m.mark(*P['rennes'],'Rennes','#555555',6,22,-10,-34)
    m.mark(*P['lorient'],'Lorient','#555555',6,22,-100,-30)
    m.mark(*P['camors'],'la croisée : forêt de Camors','#c0392b',12,26,24,14,bold=True)
    kc=sph(P['camors'],P['chartres']); kb=sph(P['camors'],chambord)
    m.mark(*P['chartres'],'','black',10)
    m.text(x1+18,y1+6,'Chartres, 5e C',26,'black',True)
    m.text(x1+18,y1+36,f'{km(kc)} ({100*(kc-d4c)/d4c:+.1f} %)'.replace('.',','),22,'black',True)
    m.mark(*chambord,f'Chambord : {km(kb)} ({100*(kb-d4c)/d4c:+.1f} %)'.replace('.',','),'#666666',7,20,-330,-4)
    cx,cy=m.px(*P['camors'])
    m.text((cx+x1)/2-200,(cy+y1)/2+34,f"vers l'est, la distance des 4 C : {km(d4c)}",24,C['e9'],True)
    gx,gy=m.px(48.95,-0.2); m.text(gx,gy,'la garde (énigme 7)',22,GRIS,True)
    rx,ry=m.px(49.35,-3.0); m.text(rx+14,ry,'le royaume (énigme 5)',22,GRIS,True)
    a_,b_=m.px(48.45,-4.5); m.text(a_,b_,'ARMORIQUE',28,'#444444',True)
    # encart : le narrateur, né au château Bayard, à côté de la tour d'Avalon
    z=Map(ign('GEOGRAPHICALGRIDSYSTEMS.PLANIGNV2','image/png'),15,45.4155,45.4335,6.0075,6.0405)
    z.mark(*P['bayard'],'','#c0392b',13)
    bx_,by_=z.px(*P['bayard']); z.text(bx_-170,by_+22,'château Bayard',34,'#c0392b',True)
    z.text(bx_-170,by_+62,'(le narrateur)',30,'#c0392b',True)
    z.mark(*P['avalon'],'','#b8860b',16,star=True)
    ax,ay=z.px(*P['avalon']); z.text(ax-120,ay-70,"tour d'Avalon",34,'#8a6508',True)
    z.poly([(bx_,by_),(ax,ay)],'#8a6508',3,dash=(8,6))
    z.text((bx_+ax)/2+4,(by_+ay)/2+10,km(sph(P['bayard'],P['avalon'])),32,'#8a6508',True)
    z.text(14,10,'Encart : Pontcharra (Isère)',34,'black',True)
    W=int(m.im.width*0.27); H=int(z.im.height*W/z.im.width)
    inset=z.im.resize((W,H)); ox,oy=m.im.width-W-24,m.im.height-H-24
    m.d.rectangle([ox-4,oy-4,ox+W+4,oy+H+4],fill='black'); m.im.paste(inset,(ox,oy))
    m.text(ox,oy-92,'Le narrateur est né « auprès d\'ung',22,'#8a6508',True)
    m.text(ox,oy-64,'chasteau royal dict Avalon » (Champier,',22,'#8a6508',True)
    m.text(ox,oy-36,'1525), à 480 km au sud-est de Chartres',22,'#8a6508',True)
    m.legend([(C['e9'],"produit : de la croisée, 341 km vers l'est → Chartres"),
              ('#c0392b','produit : la croisée ; le narrateur Bayard'),
              (GRIS,'hérité : la garde (E7) et le royaume (E5)'),
              ('#aaaaaa','points à 341 km de la croisée')],30,70,22,640)
    m.scale(100); m.save('carte_sommaire_09.jpg',TITRE(9,'la croisée, le cinquième C et le narrateur'))

if __name__=='__main__':
    s09()
