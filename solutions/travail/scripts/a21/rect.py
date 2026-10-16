# Redressement affine (centre = intersection des rayons, aplatissement de l'ellipse intérieure) et mesure des bords
import numpy as np, math, json, sys
S='/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/bdddf0bf-827c-4aff-b713-5a21a862a9f6/scratchpad/chantier4'
E=json.load(open(S+'/work/ellipses.json')); Ln=json.load(open(S+'/work/lines2.json'))
c0=np.array(Ln['center'])
def ell_axes(p):
    A,B,C,D,Ee,F=p
    M=np.array([[A,B/2],[B/2,C]]); w,v=np.linalg.eigh(M)
    if w[0]<0: w=-w
    # larger eigenvalue -> shorter axis
    i_short=int(np.argmax(w))
    return v[:,i_short], math.sqrt(w.min()/w.max())
def make_T(which='inner',k=None):
    u,kk=ell_axes(E[which]['p'])
    if k is None: k=kk
    # stretch along u (short axis) by 1/k
    U=np.outer(u,u); return np.eye(2)+(1/k-1)*U, u, k
def az(v):  # clockwise from up (image y down)
    return math.degrees(math.atan2(v[0],-v[1]))%360
def measure(T):
    out=[]
    for l in Ln['lines']:
        m=np.array(l['m']); n=np.array(l['n']); d=np.array([n[1],-n[0]])
        # points on the line at image radius 450 and 780 from c0
        pts=[]
        for r in (450,615,780):
            # solve |m + s d - c0| = r
            q=m-c0; b=q@d; cc=q@q-r*r; s=-b+math.copysign(math.sqrt(b*b-cc),1)
            s2=-b-math.sqrt(b*b-cc)
            p1=m+s*d; p2=m+s2*d
            # choose the one in direction of peak angle
            pk=l['peak']
            p=p1 if abs(((az(p1-c0)-pk+180)%360)-180)<abs(((az(p2-c0)-pk+180)%360)-180) else p2
            pts.append(T@(p-c0))
        pos=az(pts[1]); dirn=az(pts[2]-pts[0])
        out.append((l['peak'],pos,dirn))
    return out
if __name__=='__main__':
    for which in ('inner','outer','rim'):
        T,u,k=make_T(which)
        print(which,'axe court',u.round(4),'k',round(k,4),'orientation axe court (deg from x)',round(math.degrees(math.atan2(u[1],u[0])),1))
    T,u,k=make_T('inner')
    res=measure(T)
    pos=np.array([r[1] for r in res]); dr=np.array([r[2] for r in res])
    # unwrap relative to 0 = up: values in (-180,180)
    pu=(pos+180)%360-180
    # model: boundaries at theta0 + j*Delta, j = 2..24 (Galahallt start j=1? see) -> fit index from sorted
    order=np.argsort(pos); P=pos[order]; D_=dr[order]
    j=np.round((P-P[0])/13.85).astype(int)
    for arr,name in ((P,'position r~615'),(D_,'direction')):
        A=np.vstack([np.ones_like(j),j]).T; coef,*_=np.linalg.lstsq(A,arr,rcond=None)
        resid=arr-A@coef
        print(name,'theta0',coef[0].round(3),'pas',coef[1].round(4),'=> 360/pas',(360/coef[1]).round(3),'resid rms',resid.std().round(3),'max',np.abs(resid).max().round(2))
        print('  ', ' '.join(f"{a:.2f}({e:+.2f})" for a,e in zip(arr,resid)))
    json.dump(dict(pos=P.tolist(),dir=D_.tolist()),open(S+'/work/bounds_rect.json','w'))
