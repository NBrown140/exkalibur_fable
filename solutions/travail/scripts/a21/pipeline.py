# Pipeline générique (photo -> centre par rayons rouges -> ellipse intérieure -> redressement -> axe -> bords, épée, S de Mordred)
import numpy as np, math, json, sys
from PIL import Image
S='/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/bdddf0bf-827c-4aff-b713-5a21a862a9f6/scratchpad/chantier4'
name=sys.argv[1]; cx,cy,s=float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])
im=Image.open(S+f'/img/{name}.jpg').convert('RGB'); im=im.resize((im.size[0]//2,im.size[1]//2),Image.LANCZOS)
a=np.asarray(im).astype(float); R,G,B=a[...,0],a[...,1],a[...,2]; L=a.mean(2)
H,W=L.shape
def samp(arr,xs,ys): return arr[np.clip(np.round(ys).astype(int),0,H-1),np.clip(np.round(xs).astype(int),0,W-1)]
red=(R>G+35)&(R>B+30)&(R>90)
# 1. red divider lines
obs=[]
th=np.arange(0,360,0.02)
for r in np.arange(390,826,6)*s:
    v=samp(red,cx+r*np.sin(np.radians(th)),cy-r*np.cos(np.radians(th)))
    d=np.diff(np.r_[0,v.astype(int),0]); st=np.where(d==1)[0]; en=np.where(d==-1)[0]
    for i,j in zip(st,en):
        w=(j-i)*0.02*math.pi/180*r
        if 2*s<=w<=25*s:
            tm=th[(i+j-1)//2]; obs.append((r,tm,cx+r*math.sin(math.radians(tm)),cy-r*math.cos(math.radians(tm))))
obs=np.array(obs)
h,_=np.histogram(obs[:,1],bins=3600,range=(0,360)); hs=np.convolve(h,np.ones(5),'same')
peaks=[]
for i in range(20,3580):
    if hs[i]>=30 and hs[i]==hs[i-20:i+21].max():
        if not peaks or i/10-peaks[-1]>3: peaks.append(i/10)
lines=[]
for p in peaks:
    P=obs[np.abs(((obs[:,1]-p+180)%360)-180)<1.5][:,2:4]
    for it in range(3):
        m=P.mean(0); _,_,vt=np.linalg.svd(P-m); res=(P-m)@vt[1]; P=P[np.abs(res)<max(2.5,2.5*res.std())]
    m=P.mean(0); _,_,vt=np.linalg.svd(P-m); res=(P-m)@vt[1]
    if len(P)>40 and res.std()<2.5*s: lines.append((p,m,vt[1]))
def inter(ls):
    A=np.zeros((2,2)); b=np.zeros(2)
    for _,m,n in ls: A+=np.outer(n,n); b+=np.outer(n,n)@m
    return np.linalg.solve(A,b)
c0=inter(lines)
for it in range(3):
    dc=np.array([(c0-m)@n for _,m,n in lines]); keep=np.abs(dc)<2.5*dc.std()+1
    c0=inter([l for l,k in zip(lines,keep) if k])
print('lignes',len(lines),'centre',c0.round(1))
# 2. inner black circle -> ellipse
def fit_ellipse(x,y):
    D=np.vstack([x*x,x*y,y*y,x,y,np.ones_like(x)]).T; Sm=D.T@D; C=np.zeros((6,6)); C[0,2]=C[2,0]=2; C[1,1]=-1
    w,v=np.linalg.eig(np.linalg.solve(Sm,C))
    for i in range(6):
        p=np.real(v[:,i])
        if 4*p[0]*p[2]-p[1]**2>0: return p
res={}
for nm,(r0,r1,thr) in dict(inner=(338,372,float(sys.argv[6]) if len(sys.argv)>6 else 30),outer=(800,852,float(sys.argv[7]) if len(sys.argv)>7 else 25)).items():
    P=[]
    for t in np.arange(22,338,0.25):
        tr=math.radians(t); rs=np.arange(r0*s,r1*s,0.5)
        v=samp(L,c0[0]+rs*math.sin(tr),c0[1]-rs*math.cos(tr)); idx=np.where(v<thr)[0]
        if len(idx)==0: continue
        run=[idx[0]]
        for k in idx[1:]:
            if k==run[-1]+1: run.append(k)
            else: break
        rr=rs[run].mean(); P.append((c0[0]+rr*math.sin(tr),c0[1]-rr*math.cos(tr)))
    P=np.array(P)
    for it in range(4):
        p=fit_ellipse(P[:,0],P[:,1]); A_,B_,C_,D_,E_,F_=p
        Q=np.array([[A_,B_/2,D_/2],[B_/2,C_,E_/2],[D_/2,E_/2,F_]]); hh=np.c_[P,np.ones(len(P))]
        geo=np.einsum('ij,jk,ik->i',hh,Q,hh)/np.linalg.norm(2*(hh@Q)[:,:2],axis=1)
        P=P[np.abs(geo)<max(1.5,3*np.median(np.abs(geo)))]
    M=np.array([[A_,B_/2],[B_/2,C_]]); w,v=np.linalg.eigh(M)
    if w[0]<0: w=-w
    u=v[:,int(np.argmax(w))]; k=math.sqrt(w.min()/w.max()); res[nm]=(u,k)
    print(nm,'k',round(k,4),'axe court',round(math.degrees(math.atan2(u[1],u[0])),1),'n',len(P))
u,k=res[sys.argv[5] if len(sys.argv)>5 else 'inner']
T=np.eye(2)+(1/k-1)*np.outer(u,u); Ti=np.linalg.inv(T)
def az(v): return math.degrees(math.atan2(v[0],-v[1]))%360
bd=[]
for p,m,n in lines:
    d=np.array([n[1],-n[0]]); q=m-c0; b=q@d; r=615*s
    pts=[m+(-b+sg*math.sqrt(b*b-(q@q-r*r)))*d for sg in (1,-1)]
    pt=min(pts,key=lambda P_:abs(((az(P_-c0)-p+180)%360)-180)); bd.append(az(T@(pt-c0)))
bd=np.sort(np.array(bd)); first,last=bd[0],bd[-1]
rot=((first+last-360)/2)
print('bords redressés',bd.round(2)); print('axe (symétrie premier/dernier bord) =',round(rot,2))
rel=(bd-rot)%360; print('bords relatifs à l axe',rel.round(2))
j=np.round((rel-rel[0])/13.9); A=np.vstack([np.ones_like(j),j]).T; co,*_=np.linalg.lstsq(A,rel,rcond=None)
print('pas',co[1].round(4),'rms',(rel-A@co).std().round(3))
# rectified render
N=int(2100*s); xs=np.arange(N)-N/2; X2,Y2=np.meshgrid(xs,xs); rr=math.radians(rot)
vx=X2*math.cos(rr)-Y2*math.sin(rr); vy=X2*math.sin(rr)+Y2*math.cos(rr)
X=c0[0]+Ti[0,0]*vx+Ti[0,1]*vy; Y=c0[1]+Ti[1,0]*vx+Ti[1,1]*vy
img=np.asarray(im)[np.clip(np.round(Y).astype(int),0,H-1),np.clip(np.round(X).astype(int),0,W-1)]
Image.fromarray(img).save(S+f'/work/{name}_rect.png')
# sword
ar=img.astype(float); Gg=ar[...,1]
x0,y0,x1,y1=N/2-168*s,N/2-858*s,N/2-48*s,N/2-600*s
P=[]
for y in range(int(N/2-845*s),int(N/2-610*s)):
    xp=x0+(x1-x0)*(y-y0)/(y1-y0); xx=np.arange(int(xp-14*s),int(xp+15*s))
    v=Gg[y,xx]-0.5*ar[y,xx,0]; w_=np.clip(v-np.percentile(v,60),0,None)
    if w_.sum()>0: P.append(((xx*w_).sum()/w_.sum(),y))
P=np.array(P)
for it in range(3):
    A=np.vstack([P[:,1],np.ones(len(P))]).T; co,*_=np.linalg.lstsq(A,P[:,0],rcond=None); r_=P[:,0]-A@co; P=P[np.abs(r_)<2.5*r_.std()+0.5]
A=np.vstack([P[:,1],np.ones(len(P))]).T; co,*_=np.linalg.lstsq(A,P[:,0],rcond=None)
sa=math.degrees(math.atan(co[0])); print('épée : angle à l axe d Arthur',round(sa,2),' -> à l horizontale',round(90-sa,2),'n',len(P))
