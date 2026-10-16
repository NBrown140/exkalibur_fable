import numpy as np, json
from PIL import Image
S='/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/bdddf0bf-827c-4aff-b713-5a21a862a9f6/scratchpad/chantier4'
st=np.asarray(Image.open(S+'/work/band_strip.png')).astype(float)
rho=np.arange(985,815,-1)
R,G,B=st[...,0],st[...,1],st[...,2]; L=st.mean(2)
red=(R>G+40)&(R>B+35)&(R>100); dark=(L<75)&~red
rows=(rho<=936)&(rho>=844)
th=np.arange(0,360,0.1)
seps=[13.1,27.4,41.0,55.1,68.6,82.5,96.5,110.5,124.2,138.2,153.6,166.0,179.7,193.6,208.3,222.4,236.2,249.9,263.7,278.8,291.4,305.4,318.9,332.5,346.9]
names=['galahallt','launcelot deulake','gauen','pcyvale','lyonell','trystram delyens','garethe','bedwere','blubrys','lacotemale tayle','lucane','plomyd','lamorak','bors de ganys','safer','pelleus','kay','ectorde marys','dagonet','degore','brumear','lybyus dysconyus','alynore','mordrede']
cells=[]
for k in range(24):
    lo,hi=seps[k],seps[k+1]
    cs=(th>lo+0.7)&(th<hi-0.7)
    if k==23: cs=(th>lo+0.7)&(th<348.5)
    if k==0: cs=(th>lo+0.7)&(th<hi-0.7)
    cols=th[cs]; wd=dark[rows][:,cs].sum(0); wr=red[rows][:,cs].sum(0)
    ink=(cols*wd).sum()/wd.sum(); sr=(cols*wr).sum()/max(wr.sum(),1)
    nz=cols[wd>4]
    # S glyph: red mass in first 40% of cell
    first=cols<lo+0.45*(hi-lo); sS=(cols[first]*wr[first]).sum()/max(wr[first].sum(),1)
    # text only (exclude S): ink after S
    cells.append(dict(n=k+1,name=names[k],lo=lo,hi=hi,mid=(lo+hi)/2,width=hi-lo,ink=float(ink),ink_lo=float(nz.min()),ink_hi=float(nz.max()),S=float(sS)))
    print(f"{k+1:2d} {names[k]:18s} cellule {lo:6.1f}-{hi:6.1f} (larg {hi-lo:4.1f}) milieu {(lo+hi)/2:6.2f} | encre {ink:6.2f} [{nz.min():.1f}-{nz.max():.1f}] milieu encre {(nz.min()+nz.max())/2:6.2f} | S {sS:6.2f}")
w=np.diff(seps); print('largeurs: moyenne %.3f écart-type %.3f min %.1f max %.1f ; 360/moy=%.2f'%(w.mean(),w.std(),w.min(),w.max(),360/w.mean()))
print('place du roi: %.2f°'%(360-(seps[-1]-seps[0])))
json.dump(cells,open(S+'/work/cells.json','w'))
