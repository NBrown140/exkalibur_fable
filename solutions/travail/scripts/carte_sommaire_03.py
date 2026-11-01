# Carte sommaire de l'énigme 3 : Tintagel sur son promontoire, et le départ du chemin royal (énigme 4).
from cartes_sommaires import Map, P, C, G, sph, carto, ign, GRIS, TITRE, km  # noqa: F401
from cartes_explication import F
E3='#2e86c1'
TINTAGEL=P['tintagel']   # château de Tintagel, point des tracés (énigmes 3, 4)

def boite(m,x,y,lignes,fs=22,color='black'):
    f=F(fs,True); w=max(m.d.textlength(t,font=f) for t in lignes)+24; h=(fs+8)*len(lignes)+14
    m.d.rectangle([x,y,x+w,y+h],fill='white',outline=color,width=2)
    for i,t in enumerate(lignes): m.d.text((x+12,y+7+i*(fs+8)),t,font=f,fill=color)

def s03():
    m=Map(carto,16,50.6600,50.6735,-4.7745,-4.7360,256)
    az=G.Inverse(*TINTAGEL,*P['silchester'])['azi1']; b=G.Direct(*TINTAGEL,az,6000)
    m.line([TINTAGEL,(b['lat2'],b['lon2'])],'#555555',8,dash=(20,10))
    t=G.Direct(*TINTAGEL,az,1100); x,y=m.px(t['lat2'],t['lon2'])
    boite(m,x-40,y+50,["énigme 4 : le chemin royal,",f"181 milia vers l'orient (cap {az:.1f}°)".replace('.',','),f"vers Silchester ({km(sph(P['tintagel'],P['silchester']))})"],22,'#555555')
    m.mark(*TINTAGEL,'',E3,13,star=True)
    tx,ty=m.px(*TINTAGEL); boite(m,tx-470,ty+40,['Château de Tintagel','« ici, Pendragon conçut son garçon »','50.6682 N, 4.7585 O'],24,E3)
    lx,ly=m.px(50.6712,-4.7735); m.text(lx,ly,'promontoire des Cornouailles',26,'#444444',True)
    # encart : la Grande-Bretagne du sud, Tintagel et le chemin royal
    z=Map(carto,7,49.7,52.6,-6.2,1.2,256)
    z.line([P['tintagel'],P['silchester'],P['westminster']],'#555555',6,dash=(16,8))
    z.mark(*P['tintagel'],'Tintagel',E3,9,24,-40,14,star=True,bold=True)
    z.mark(*P['silchester'],'Silchester','#555555',6,20,-60,10)
    z.mark(*P['westminster'],'Westminster','#555555',6,20,-60,-34)
    z.text(12,8,'Encart : le chemin royal (énigme 4)',22,'black',True)
    W=int(m.im.width*0.36); H=int(z.im.height*W/z.im.width); inset=z.im.resize((W,H))
    ox,oy=m.im.width-W-24,m.im.height-H-24
    m.d.rectangle([ox-4,oy-4,ox+W+4,oy+H+4],fill='black'); m.im.paste(inset,(ox,oy))
    m.legend([(E3,'produit : la place forte, Tintagel'),('#555555',"transmis : départ du chemin royal (énigme 4)")],30,70,22,620)
    L=500/m.mpp; x0,y0=30,m.im.height-40
    m.d.rectangle([x0-10,y0-34,x0+L+10,y0+12],fill='white',outline='black'); m.d.line([(x0,y0),(x0+L,y0)],fill='black',width=5); m.text(x0,y0-32,'500 m',20)
    m.save('carte_sommaire_03.jpg',TITRE(3,'Tintagel'))

if __name__=='__main__':
    s03()
