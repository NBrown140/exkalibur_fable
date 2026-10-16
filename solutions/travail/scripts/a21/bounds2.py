# Étape A bis : lignes rouges de séparation des secteurs -> droites ; centre image = intersection robuste
import numpy as np, math, json
from PIL import Image
S='/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/bdddf0bf-827c-4aff-b713-5a21a862a9f6/scratchpad/chantier4'
a=np.asarray(Image.open(S+'/work/w2014_half.png')).astype(float)
R,G,B=a[...,0],a[...,1],a[...,2]
red=(R>G+35)&(R>B+30)&(R>90)
cx,cy=1826,1225
obs=[]  # (r, angle, x, y)
for r in range(390,826,6):
    th=np.arange(0,360,0.02)
    xs=cx+r*np.sin(np.radians(th)); ys=cy-r*np.cos(np.radians(th))
    v=red[np.round(ys).astype(int),np.round(xs).astype(int)]
    # runs of red
    i=0;n=len(v)
    while i<n:
        if v[i]:
            j=i
            while j<n and v[j]: j+=1
            w=(j-i)*0.02*math.radians(1)*r  # width px
            if 2<=w<=25:
                tm=th[(i+j-1)//2]
                obs.append((r,tm,cx+r*math.sin(math.radians(tm)),cy-r*math.cos(math.radians(tm))))
            i=j
        else: i+=1
obs=np.array(obs)
# cluster by angle at mid radius: histogram of angles
h,edges=np.histogram(obs[:,1],bins=3600,range=(0,360))
# find peaks: angles where many radii have red
peaks=[]
hs=np.convolve(h,np.ones(5),mode='same')
for i in range(3600):
    if hs[i]>=30 and hs[i]==hs[max(0,i-20):i+21].max():
        if not peaks or i/10-peaks[-1]>3: peaks.append(i/10)
print(len(peaks),peaks)
lines=[]
for p in peaks:
    sel=obs[np.abs(((obs[:,1]-p+180)%360)-180)<1.5]
    P=sel[:,2:4]
    for it in range(3):
        m=P.mean(0); u,s,vt=np.linalg.svd(P-m); nrm=vt[1]
        res=(P-m)@nrm
        keep=np.abs(res)<max(2.5,2.5*np.std(res))
        P=P[keep]
    m=P.mean(0); u,s,vt=np.linalg.svd(P-m); nrm=vt[1]; res=(P-m)@nrm
    rr=sel[:,0]
    lines.append(dict(peak=p,m=m.tolist(),n=nrm.tolist(),cnt=len(P),rms=float(np.sqrt((res**2).mean())),rmin=float(rr.min()),rmax=float(rr.max())))
def inter(lines):
    A=np.zeros((2,2)); b=np.zeros(2)
    for l in lines:
        n=np.array(l['n']); A+=np.outer(n,n); b+=np.outer(n,n)@np.array(l['m'])
    return np.linalg.solve(A,b)
good=[l for l in lines if l['cnt']>40 and l['rms']<2]
c=inter(good)
for it in range(3):
    for l in good: l['dc']=float((c-np.array(l['m']))@np.array(l['n']))
    sd=np.std([l['dc'] for l in good])
    good2=[l for l in good if abs(l['dc'])<2.5*sd+1]
    c=inter(good2)
print('centre',c,'n lignes',len(good2))
for l in lines:
    l['dc']=float((c-np.array(l['m']))@np.array(l['n']))
    print(l['peak'],l['cnt'],round(l['rms'],2),round(l['dc'],2),l['rmin'],l['rmax'])
json.dump(dict(center=c.tolist(),lines=lines),open(S+'/work/lines2.json','w'))
