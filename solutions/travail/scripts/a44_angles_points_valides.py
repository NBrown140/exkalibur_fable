import numpy as np, itertools, sys
from geographiclib.geodesic import Geodesic
G=Geodesic.WGS84
P={
'SaintPalais':(43.3292,-1.0325),'Winchester':(51.0627,-1.3197),
'Tintagel':(50.6683,-4.7598),'Silchester':(51.3547,-1.0903),'Westminster':(51.4994,-0.1273),
'TourLondres':(51.5081,-0.0759),'Battle':(50.9145,0.4873),'SteChapelle':(48.85539,2.34499),
'Payns':(48.3831,3.9750),'Chartres':(48.4478,1.4875),'EileanDonan':(57.2740,-5.5161),
'MachrieMoor':(55.5408,-5.3137),'Urquhart':(57.3243,-4.4425),'Leon':(42.5993,-5.5668),
'RenneslCh':(42.9280,2.2630),'Foix':(42.9653,1.6054),'Montsegur':(42.8756,1.8325),'Valence':(39.4753,-0.3753),
'Stonehenge':(51.1789,-1.8262),'Carnac':(47.5838,-3.0780),'Clairvaux':(48.1483,4.7885),
'Citeaux':(47.1285,5.0939),'Cluny':(46.4343,4.6589),'Clermont':(45.7787,3.0866),
'Lincoln':(53.2340,-0.5360),'Lorient':(47.7515,-3.3674),'Rennes':(48.1116,-1.6834),
'Paimpont':(48.0190,-2.1710),'Camors':(47.8313,-3.0060),'Chartreuse':(45.3636,5.7924),
'Pyrene':(42.83,-0.94),
}
SP='SaintPalais'
names=list(P); N=len(names)
TG=[65,25,115]
def azm(pts):
    n=len(pts); A=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            if i!=j: A[i,j]=G.Inverse(*pts[i],*pts[j],Geodesic.AZIMUTH)['azi1']%360
    return A
def ang(x): # unsigned angle 0..180 from azimuth difference
    d=np.abs((x+180)%360-180); return d
def hit(a,tol): return np.min([np.abs(a-t) for t in TG],axis=0)<=tol
def stats(A,names_,si,wi,tol=0.3):
    n=len(A); res={}
    # (a) separations seen from SP and from Winchester
    for key,v in (('a_SP',si),('a_Win',wi)):
        o=[k for k in range(n) if k!=v]
        h=0;L=[]
        for x,y in itertools.combinations(o,2):
            a=ang(A[v,x]-A[v,y])
            if hit(a,tol): h+=1; L.append((names_[x],names_[y],round(float(a),3)))
        res[key]=(h,L, len(o)*(len(o)-1)//2)
    # (b) all triple vertex angles
    h=0;L=[];tot=0
    for v in range(n):
        o=[k for k in range(n) if k!=v]
        for x,y in itertools.combinations(o,2):
            tot+=1
            a=ang(A[v,x]-A[v,y])
            if hit(a,tol): h+=1; L.append((names_[v],names_[x],names_[y],round(float(a),3)))
    res['b_all']=(h,L,tot)
    # (c) line azimuth folded vs meridian
    h=0;L=[];tot=0
    for x in range(n):
        for y in range(n):
            if x==y: continue
            tot+=1
            f=A[x,y]%180; f=min(f,180-f)  # angle to meridian 0..90
            if min(abs(f-65),abs(f-25))<=tol: h+=1; L.append((names_[x],names_[y],round(float(A[x,y]),3)))
    res['c_az']=(h,L,tot)
    return res
if __name__=='__main__':
    pts=[P[k] for k in names]; A=azm(pts)
    si=names.index(SP); wi=names.index('Winchester')
    R=stats(A,names,si,wi,0.3)
    for k,(h,L,t) in R.items():
        print(k,h,'/',t)
        if k!='b_all' and k!='c_az':
            for l in L: print('  ',l)
    # tight listings
    for k in ('b_all','c_az'):
        print(k,'tol0.1')
        for l in R[k][1]:
            if min(abs(l[-1]%180 if k=='c_az' else l[-1]-t) for t in ([65,25,115,155,25,65] if k=='c_az' else TG))<=0.1 and (SP in l or 'Winchester' in l): print('  ',l)
    # vantage SP only from b_all and c_az
    print('b with vertex SP/Winchester:',[l for l in R['b_all'][1] if l[0] in (SP,'Winchester')])
    print('c from SP:',[l for l in R['c_az'][1] if l[0]==SP or l[1]==SP])
    # (d) E10 subtended
    e=names.index('EileanDonan'); m=names.index('MachrieMoor')
    print('E10 subtended:')
    for k in names:
        i=names.index(k)
        if i in (e,m): continue
        print('  %-12s %.3f'%(k,ang(A[i,e]-A[i,m])))
    print('E10 own azimuth E->M',A[e,m],'M->E',A[m,e])
    np.save('A.npy',A)
    # null
    rng=np.random.default_rng(44)
    lats=[p[0] for p in pts]; lons=[p[1] for p in pts]
    box=(min(lats),max(lats),min(lons),max(lons))
    NS=int(sys.argv[1]) if len(sys.argv)>1 else 1000
    obs={k:R[k][0] for k in R}
    null={k:[] for k in R}
    for s in range(NS):
        q=[pts[si],pts[wi]]+[(rng.uniform(box[0],box[1]),rng.uniform(box[2],box[3])) for _ in range(N-2)]
        Aq=azm(q); r=stats(Aq,[str(i) for i in range(N)],0,1,0.3)
        for k in r: null[k].append(r[k][0])
    for k in R:
        a=np.array(null[k]); print(k,'obs',obs[k],'null mean %.1f sd %.1f max %d  P(null>=obs)=%.3f'%(a.mean(),a.std(),a.max(),(a>=obs[k]).mean()))
