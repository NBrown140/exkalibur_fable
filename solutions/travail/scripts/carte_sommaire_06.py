# Carte sommaire de l'énigme 6 : les 4 C reliés, puis la même distance de la Tour de Londres à la Sainte-Chapelle.
from cartes_sommaires import Map, P, C, G, sph, carto, GRIS, TITRE, km

def s06():
    m=Map(carto,8,45.35,52.1,-1.6,6.4,256)
    cs=['clermont','cluny','citeaux','clairvaux']
    tot=sum(sph(P[a],P[b]) for a,b in zip(cs,cs[1:]))
    # produit : la chaîne des 4 C
    m.line([P[k] for k in cs],C['e6'],8)
    for a,b in zip(cs,cs[1:]):
        g=G.Inverse(*P[a],*P[b]); mid=G.Direct(*P[a],g['azi1'],g['s12']/2); x,y=m.px(mid['lat2'],mid['lon2'])
        dx={'clermont':-190,'cluny':16,'citeaux':16}[a]; dy={'clermont':10,'cluny':-8,'citeaux':-14}[a]
        m.text(x+dx,y+dy,km(sph(P[a],P[b])),22,C['e6'],True)
    lab={'clermont':('1. Clermont',-180,6),'cluny':('2. Cluny',16,-6),'citeaux':('3. Cîteaux',16,-20),'clairvaux':('4. Clairvaux',16,-30)}
    for k in cs:
        t,dx,dy=lab[k]; m.mark(*P[k],t,'black',9,26,dx,dy,bold=True)
    # produit : Tour de Londres -> Battle -> Sainte-Chapelle (la même distance)
    m.line([P['tourlondres'],P['battle'],P['stechapelle']],C['e6'],6,dash=(18,10))
    x1,y1=m.px(*P['stechapelle'])
    m.mark(*P['tourlondres'],'Tour de Londres (énigme 2)',GRIS,10,24,18,-8,bold=True)
    m.mark(*P['battle'],'Battle, Hastings 1066','black',8,24,16,-6,bold=True)
    m.mark(*P['stechapelle'],'Sainte-Chapelle','#1f4e8c',13,30,18,-14,star=True,bold=True)
    g=G.Inverse(*P['battle'],*P['stechapelle']); mid=G.Direct(*P['battle'],g['azi1'],g['s12']*0.45); x,y=m.px(mid['lat2'],mid['lon2'])
    m.text(x+18,y-6,f"la même distance : {km(sph(P['tourlondres'],P['stechapelle']))}",24,C['e6'],True)
    # encadré des chiffres
    ref=sph(P['tourlondres'],P['stechapelle'])
    x0,y0=30,m.im.height-250; w=600
    m.d.rectangle([x0,y0,x0+w,y0+150],fill='white',outline='black',width=2)
    m.text(x0+14,y0+12,f'4 C reliés un à un : {km(tot)}',24,C['e6'],True)
    m.text(x0+14,y0+48,f'Tour de Londres → Sainte-Chapelle : {km(ref)}',24,'black')
    m.text(x0+14,y0+84,f'écart : {100*(ref-tot)/tot:+.2f} %'.replace('.',','),24,'black')
    m.text(x0+14,y0+116,'Battle à 0,4 km de la droite',22,'#333333')
    m.legend([(C['e6'],'produit : les 4 C, puis la même distance'),(GRIS,'hérité : la Tour de Londres (énigme 2)')],m.im.width-590,420,22,560)
    m.scale(50); m.save('carte_sommaire_06.jpg',TITRE(6,'les 4 C et le lieu très Sainte'))

if __name__=='__main__':
    s06()
