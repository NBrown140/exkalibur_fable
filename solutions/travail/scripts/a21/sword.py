import numpy as np, math
from PIL import Image
S='/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/bdddf0bf-827c-4aff-b713-5a21a862a9f6/scratchpad/chantier4'
a=np.asarray(Image.open(S+'/work/table_redressee.png')).astype(float)
L=a.mean(2); G=a[...,1]
x0,y0,x1,y1=882,192,1002,450
P=[]
for y in range(205,440):
    xp=x0+(x1-x0)*(y-y0)/(y1-y0)
    xs=np.arange(int(xp-14),int(xp+15))
    v=G[y,xs]-0.5*a[y,xs,0]   # blade greenish-grey vs purple background
    w=np.clip(v-np.percentile(v,60),0,None)
    if w.sum()==0: continue
    P.append(((xs*w).sum()/w.sum(),y))
P=np.array(P)
for it in range(3):
    A=np.vstack([P[:,1],np.ones(len(P))]).T; co,*_=np.linalg.lstsq(A,P[:,0],rcond=None)
    r=P[:,0]-A@co; P=P[np.abs(r)<2.5*r.std()+0.5]
A=np.vstack([P[:,1],np.ones(len(P))]).T; co,*_=np.linalg.lstsq(A,P[:,0],rcond=None); r=P[:,0]-A@co
ang=math.degrees(math.atan(co[0]))  # dx/dy
print('points',len(P),'pente dx/dy',co[0].round(4),'angle à la verticale',round(ang,2),'=> angle à l horizontale',round(90-ang,2),'rms',r.std().round(2))
# halves
for lo,hi in ((205,320),(320,440)):
    m=(P[:,1]>=lo)&(P[:,1]<hi); A=np.vstack([P[m,1],np.ones(m.sum())]).T; c2,*_=np.linalg.lstsq(A,P[m,0],rcond=None)
    print(' moitie',lo,hi,round(math.degrees(math.atan(c2[0])),2))
np.save(S+'/work/sword_line.npy',np.array([co[0],co[1]]))
