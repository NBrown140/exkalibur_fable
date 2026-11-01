# Carte sommaire de l'énigme 10 : Eilean Donan → Machrie Moor (193,1 km) et, en encart, les six cercles et leurs pierres (65).
from cartes_sommaires import Map, P, C, G, sph, carto, GRIS, TITRE, km

# cercles de Machrie Moor : position (Canmore, OSGB → WGS84) et nombre de pierres d'origine
CERCLES=[('1',(55.540488,-5.310884),11),('2',(55.540648,-5.311943),8),('3',(55.540927,-5.313933),9),
         ('4',(55.540009,-5.313935),4),('5',(55.539939,-5.315879),23),('11',(55.540737,-5.310635),10)]

def s10():
    m=Map(carto,9,55.15,57.75,-7.9,-3.6,256)
    d=sph(P['eilean'],P['machrie']); az=G.Inverse(*P['eilean'],*P['machrie'])['azi1']%360
    m.line([P['eilean'],P['machrie']],C['e10'],8)
    m.mark(*P['eilean'],'','black',11)
    ex,ey=m.px(*P['eilean'])
    m.text(ex+18,ey-34,'Eilean Donan',30,'black',True)
    m.text(ex+18,ey,'le château de la gardienne',24,'#333333',True)
    m.text(ex+18,ey+28,'(bannière FAC ET SPERA, clan Matheson)',22,'#333333')
    m.mark(*P['machrie'],'',C['e10'],12)
    mx,my=m.px(*P['machrie'])
    m.text(mx+20,my-30,'Machrie Moor, île d\'Arran',28,'black',True)
    m.text(mx+20,my+2,'l\'île au sud : six cercles de pierres',22,'#333333',True)
    mid=G.Direct(*P['eilean'],az,d*500)
    x,y=m.px(mid['lat2'],mid['lon2'])
    m.text(x+22,y-40,'Mesure-les :',26,C['e10'],True)
    m.text(x+22,y-8,f'{km(d)}, cap {az:.0f}°',26,C['e10'],True)
    m.text(x+22,y+26,'× π = 606,7 km (énigme 11)',22,GRIS,True)
    # encart : les six cercles
    z=Map(carto,17,55.5391,55.5416,-5.3180,-5.3070)
    for n,(la,lo),k in CERCLES:
        z.mark(la,lo,'',C['e10'],14)
        px_,py_=z.px(la,lo)
        dx={'1':-60,'2':-120,'3':-40,'4':-20,'5':-40,'11':-30}[n]; dy={'1':24,'2':-62,'3':-62,'4':22,'5':22,'11':-62}[n]
        z.text(px_+dx,py_+dy,f'cercle {n} : {k}',30,'black',True)
    z.text(14,10,'Encart : les cercles de Machrie Moor',30,'black',True)
    z.text(14,z.im.height-46,'Compte-les : 11 + 8 + 9 + 4 + 23 + 10 = 65',30,C['e10'],True)
    W=int(m.im.width*0.50); H=int(z.im.height*W/z.im.width)
    inset=z.im.resize((W,H)); ox,oy=24,m.im.height-H-90
    m.d.rectangle([ox-4,oy-4,ox+W+4,oy+H+4],fill='black'); m.im.paste(inset,(ox,oy))
    m.poly([(ox+W+4,oy+H/2),(mx-10,my)],'black',3)
    m.text(ox,oy-34,'65 → l\'angle de l\'ultime traversée (énigme 11)',24,GRIS,True)
    m.legend([(C['e10'],'produit : la distance et le compte des pierres'),
              (GRIS,'transmis : × π et l\'angle de 65° (énigme 11)')],30,70,22,600)
    m.text(30,190,'La nappe de l\'enluminure copie le vitrail de Chartres (énigme 9).',20,GRIS,True)
    m.scale(50); m.save('carte_sommaire_10.jpg',TITRE(10,"l'Écosse, une distance et un nombre"))

if __name__=='__main__':
    s10()
