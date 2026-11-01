# Carte sommaire de l'énigme 2 : la Tour de Londres, au centre de Troia Nova.
from cartes_sommaires import Map, P, C, G, sph, carto, ign, GRIS, TITRE, km  # noqa: F401
E2='#e67e22'

def boite(m,x,y,lignes,fs=22,color='black'):
    w=max(m.d.textlength(t,font=__import__('cartes_explication').F(fs,True)) for t in lignes)+24; h=(fs+8)*len(lignes)+14
    m.d.rectangle([x,y,x+w,y+h],fill='white',outline=color,width=2)
    for i,t in enumerate(lignes): m.d.text((x+12,y+7+i*(fs+8)),t,font=__import__('cartes_explication').F(fs,True),fill=color)

def s02():
    m=Map(carto,14,51.478,51.530,-0.152,-0.028,256)
    tour=P['tourlondres']
    # départ du tracé de l'énigme 6 : vers Battle, puis la Sainte-Chapelle
    az=G.Inverse(*tour,*P['battle'])['azi1']; b=G.Direct(*tour,az,6000)
    m.line([tour,(b['lat2'],b['lon2'])],'#555555',8,dash=(20,10))
    bx,by=m.px(b['lat2'],b['lon2'])
    t=G.Direct(*tour,az,2600); x,y=m.px(t['lat2'],t['lon2'])
    boite(m,x-450,y+40,["énigme 6 : depuis la tour-Krak,",f"vers Battle ({km(sph(tour,P['battle']))})",f"puis la Sainte-Chapelle ({km(sph(tour,P['stechapelle']))})"],22,'#555555')
    m.mark(*P['westminster'],'',GRIS,9)
    wx,wy=m.px(*P['westminster']); boite(m,wx-120,wy+16,['Westminster (énigme 4)'],22,'#555555')
    m.mark(*tour,'',E2,13,star=True)
    tx,ty=m.px(*tour); boite(m,tx+22,ty-70,['Tour de Londres (White Tower)','la « Tour-Krak » de Guillaume','51.5081 N, 0.0759 O'],24,E2)
    lx,ly=m.px(51.5175,-0.124); m.text(lx,ly,'LONDRES — TROIA NOVA',34,'#444444',True)
    m.legend([(E2,'produit : la Tour de Londres, au centre de Troia Nova'),(GRIS,"transmis : départ du tracé de l'énigme 6")],30,70,22,660)
    m.scale(1); m.save('carte_sommaire_02.jpg',TITRE(2,'la Tour de Londres'))

if __name__=='__main__':
    s02()
