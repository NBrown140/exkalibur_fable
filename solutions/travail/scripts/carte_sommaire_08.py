# Carte sommaire de l'énigme 8 : Lincoln (l'image), le pèlerinage de 666² pieds romains vers Jérusalem (le texte), Payns,
# et la concaténation Hugues + Lincoln = Hugues d'Avalon.
from cartes_sommaires import Map, P, C, G, sph, carto, GRIS, TITRE, km

def s08():
    m=Map(carto,7,44.6,55.3,-6.6,8.6,256)
    jer=(31.7784,35.2354); arrivee=(48.3918,3.9891)
    d=666**2*0.2957/1000
    az=G.Inverse(*P['stechapelle'],*jer)['azi1']
    # direction de Jérusalem, prolongée en gris au-delà de l'arrivée
    fin=G.Direct(*P['stechapelle'],az,330000)
    m.line([arrivee,(fin['lat2'],fin['lon2'])],GRIS,3,dash=(10,8))
    m.line([P['stechapelle'],arrivee],C['e8'],7)
    x1,y1=m.px(*arrivee); x0,y0=m.px(*P['stechapelle'])
    m.mark(*P['stechapelle'],'',GRIS,8)
    m.text(x0-330,y0-40,'île de la Cité, Sainte-Chapelle',22,GRIS,True)
    m.text(x0-330,y0-14,'(énigme 6) : départ',22,GRIS,True)
    m.text((x0+x1)/2-24,(y0+y1)/2-46,f'666² pieds romains = {km(d)}',22,C['e8'],True)
    m.text((x0+x1)/2-24,(y0+y1)/2-20,f'cap {az:.1f}° (Jérusalem)'.replace('.',','),22,C['e8'],True)
    fx,fy=m.px(fin['lat2'],fin['lon2']); m.text(fx-300,fy+4,'vers Jérusalem',20,GRIS,True)
    m.mark(*P['payns'],'',C['e8'],8)
    px,py=m.px(*P['payns'])
    m.text(px-250,py+14,'Payns : musée Hugues-de-Payns',22,'black',True)
    m.text(px-250,py+40,"(à 1,4 km de l'arrivée)",20,'#333333')
    # Lincoln
    m.mark(*P['lincoln'],'',C['e8'],11)
    lx,ly=m.px(*P['lincoln'])
    m.text(lx+18,ly-34,'Lincoln : la plus haute tour',24,'black',True)
    m.text(lx+18,ly-6,'et ses deux yeux (l\'image)',22,'#333333')
    # Avalon
    m.mark(*P['avalon'],'',"#b8860b",12,star=True)
    ax,ay=m.px(*P['avalon'])
    m.text(ax-330,ay+20,"tour d'Avalon (Saint-Maximin, Isère)",24,'#8a6508',True)
    m.text(ax-330,ay+48,'où naît saint Hugues vers 1140',22,'#8a6508')
    # encadré de la concaténation, relié à Lincoln, Payns et Avalon
    bx,by=m.px(55.0,1.6); bw,bh=520,150
    m.d.rectangle([bx,by,bx+bw,by+bh],fill='white',outline='#8a6508',width=3)
    m.text(bx+16,by+12,'Hugues (le texte, Payns)',24,'black',True)
    m.text(bx+16,by+44,'+ Lincoln (l\'image)',24,'black',True)
    m.text(bx+16,by+80,"= saint Hugues de Lincoln,",24,'#8a6508',True)
    m.text(bx+16,by+108,"   Hugues d'Avalon",24,'#8a6508',True)
    m.poly([(lx+12,ly+4),(bx,by+bh/2)],'#8a6508',3,dash=(10,7))
    m.poly([(bx+bw-10,by+bh),(ax+4,ay-18)],'#8a6508',3,dash=(10,7))
    m.legend([(C['e8'],"produit : Lincoln et le pèlerinage jusqu'à Payns"),
              ('#b8860b','produit : le nom, Hugues d\'Avalon (concaténation)'),
              (GRIS,'hérité : la Sainte-Chapelle (énigme 6)')],20,m.px(47.6,0)[1],22,600)
    m.scale(100); m.save('carte_sommaire_08.jpg',TITRE(8,"Lincoln, Payns, et le nom d'Avalon"))

if __name__=='__main__':
    s08()
