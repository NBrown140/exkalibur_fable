# Carte sommaire de l'énigme 11 : l'ultime traversée Saint-Palais → château Bayard → tour d'Avalon.
# Couleur : ce que l'énigme produit ; gris : ce qu'elle hérite (lame d'E1, distance et pierres d'E10).
from cartes_sommaires import Map, P, C, G, sph, carto, ign, GRIS, TITRE, km

def s11():
    m=Map(carto,8,42.3,47.6,-3.2,8.2,256)
    sp,ba,av=P['stpalais'],P['bayard'],P['avalon']
    chart=(45.3647,5.7930)
    # hérité : la lame de l'épée (E1)
    m.line([P['valence'],P['urquhart']],GRIS,5,dash=(16,10))
    lx,ly=m.px(44.35,-1.0); m.text(lx-330,ly,"lame de l'épée (énigme 1)",22,GRIS,True)
    # produit : l'ultime traversée
    m.line([sp,av],C['e11'],7)
    m.mark(*sp,'Saint-Palais = Montsalvage','black',9,26,-150,18,bold=True)
    m.text(*[a+b for a,b in zip(m.px(*sp),(-150,48))],'à 0,2 km de la lame',20,GRIS,True)
    m.mark(*chart,'','#333333',7)
    cx,cy=m.px(*chart); m.d.line([(cx-6,cy-6),(cx-110,cy-62)],fill='#333333',width=2)
    m.text(cx-370,cy-96,'Grande-Chartreuse (6e C),',22,'#333333',True); m.text(cx-370,cy-68,'à 0,3 km de la droite',22,'#333333',True)
    m.mark(*av,"château Bayard et tour d'Avalon",'#b8860b',10,26,-220,-140,star=True,bold=True)
    g=G.Inverse(*sp,*ba)
    mid=G.Direct(*sp,g['azi1'],g['s12']*0.42)
    x,y=m.px(mid['lat2'],mid['lon2']); m.text(x-40,y+20,'193,1 km × π = 606,7 km',28,'black',True)
    # le cap de 65° au départ
    x0,y0=m.px(*sp); R=95
    m.d.line([(x0,y0),(x0,y0-R-40)],fill='#555555',width=3)
    m.d.arc([x0-R,y0-R,x0+R,y0+R],start=-90,end=-90+65,fill='#b8860b',width=5)
    m.text(x0+14,y0-R-76,'cap 65° depuis le nord',24,'#b8860b',True)
    # encart 1 (gris, hérité) : la distance et les pierres de l'énigme 10
    e=Map(carto,8,55.30,57.55,-6.9,-3.9,256)
    e.line([P['eilean'],P['machrie']],GRIS,6)
    e.mark(*P['eilean'],'Eilean Donan','black',8,24,14,-14,bold=True)
    e.mark(*P['machrie'],'Machrie Moor','black',8,24,14,-6,bold=True)
    mx,my=e.px(56.45,-5.5); e.text(mx+14,my-10,'193,1 km',26,'#444444',True)
    e.text(14,10,'Hérité de l\'énigme 10',24,'black',True)
    e.text(14,40,'six cercles : 65 pierres',22,'#444444',True)
    W1=360; H1=int(e.im.height*W1/e.im.width)
    i1=e.im.resize((W1,H1)); ox1,oy1=24,420
    m.d.rectangle([ox1-4,oy1-4,ox1+W1+4,oy1+H1+4],fill=GRIS); m.im.paste(i1,(ox1,oy1))
    # encart 2 : l'arrivée, château Bayard → tour d'Avalon, sur le plan IGN
    z=Map(ign('GEOGRAPHICALGRIDSYSTEMS.PLANIGNV2','image/png'),15,45.415,45.438,6.003,6.045)
    gz=G.Inverse(*sp,*av)
    a=G.Direct(*av,gz['azi2']+180,4000); b=G.Direct(*av,gz['azi2'],1500)
    z.line([(a['lat2'],a['lon2']),(b['lat2'],b['lon2'])],C['e11'],6)
    z.mark(*ba,f'château Bayard : {km(sph(sp,ba))}','black',9,24,14,4,bold=True)
    z.mark(*av,f"tour d'Avalon : {km(sph(sp,av))}",'#b8860b',11,24,16,-36,star=True,bold=True)
    z.text(14,10,"L'arrivée",26,'black',True)
    W=int(m.im.width*0.30); H=int(z.im.height*W/z.im.width)
    inset=z.im.resize((W,H)); ox,oy=m.im.width-W-30,m.im.height-H-30
    sx,sy=m.px(*av)
    m.d.line([(ox,oy),(sx,sy)],fill='black',width=3)
    m.d.rectangle([ox-4,oy-4,ox+W+4,oy+H+4],fill='black'); m.im.paste(inset,(ox,oy))
    m.legend([(C['e11'],"produit : l'ultime traversée, Saint-Palais → Avalon"),
              (GRIS,"hérité : la lame (E1), la distance et les pierres (E10)")],30,70,22,640)
    m.scale(100); m.save('carte_sommaire_11.jpg',TITRE(11,"l'ultime traversée vers Avalon"))

if __name__=='__main__':
    s11()
