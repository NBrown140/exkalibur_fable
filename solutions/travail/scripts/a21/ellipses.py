# Étape B : trois cercles noirs (bord intérieur des secteurs, bord extérieur des secteurs, bord du plateau) -> ellipses
import numpy as np, math, json
from PIL import Image
S='/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/bdddf0bf-827c-4aff-b713-5a21a862a9f6/scratchpad/chantier4'
a=np.asarray(Image.open(S+'/work/w2014_half.png')).astype(float)
L=a.mean(axis=2)
cx,cy=1827,1224.5
def fit_ellipse(x,y):
    D=np.vstack([x*x,x*y,y*y,x,y,np.ones_like(x)]).T
    Sm=D.T@D; C=np.zeros((6,6)); C[0,2]=C[2,0]=2; C[1,1]=-1
    w,v=np.linalg.eig(np.linalg.solve(Sm,C))
    # pick the eigenvector with 4ac-b^2>0
    for i in range(6):
        p=np.real(v[:,i])
        if 4*p[0]*p[2]-p[1]**2>0: return p/np.linalg.norm(p)
def params(p):
    A,B,Cc,Dd,E,F=p
    M=np.array([[A,B/2],[B/2,Cc]]); c=np.linalg.solve(2*M,[-Dd,-E])
    Fc=F+ (Dd*c[0]+E*c[1])/2
    w,v=np.linalg.eigh(M)
    axes=np.sqrt(-Fc/w)
    ang=math.degrees(math.atan2(v[1,0],v[0,0]))
    return c,axes,ang,v
def conic(p):
    A,B,Cc,Dd,E,F=p
    return np.array([[A,B/2,Dd/2],[B/2,Cc,E/2],[Dd/2,E/2,F]])
res={}
for name,(r0,r1,thr) in dict(inner=(343,368,30),outer=(815,850,25),rim=(940,966,20)).items():
    P=[]
    for t in np.arange(0,360,0.25):
        if t>338 or t<22: continue   # panneau du roi
        tr=math.radians(t)
        rs=np.arange(r0,r1,0.5)
        xs=cx+rs*math.sin(tr); ys=cy-rs*math.cos(tr)
        v=L[np.round(ys).astype(int),np.round(xs).astype(int)]
        idx=np.where(v<thr)[0]
        if len(idx)==0: continue
        # first contiguous run
        run=[idx[0]]
        for k in idx[1:]:
            if k==run[-1]+1: run.append(k)
            else: break
        rr=rs[run].mean()
        P.append((cx+rr*math.sin(tr),cy-rr*math.cos(tr)))
    P=np.array(P)
    for it in range(4):
        p=fit_ellipse(P[:,0],P[:,1])
        c,axes,ang,_=params(p)
        # algebraic residual -> approximate geometric via radial
        Q=conic(p); h=np.c_[P,np.ones(len(P))]
        alg=np.einsum('ij,jk,ik->i',h,Q,h)
        grad=2*(h@Q)[:,:2]; geo=alg/np.linalg.norm(grad,axis=1)
        keep=np.abs(geo)<max(1.5,3*np.median(np.abs(geo)))
        P=P[keep]
    print(name,len(P),'centre',c.round(2),'demi-axes',axes.round(2),'aplat',round(axes.min()/axes.max(),4),'angle',round(ang,1),'rms',round(float(np.sqrt((geo[keep]**2).mean())),2))
    res[name]=dict(p=p.tolist(),c=c.tolist(),axes=axes.tolist(),ang=ang,pts=P.tolist())
json.dump(res,open(S+'/work/ellipses.json','w'))
