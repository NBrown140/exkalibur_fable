import json, math, urllib.request, sys, numpy as np
from shapely.geometry import shape, LineString, Point
T=sys.argv[1]; OUT=sys.argv[2]
lat0,lon0=45.42908,6.03081; kx=111320*math.cos(math.radians(lat0)); ky=110950
def P(la,lo): return ((lo-lon0)*kx,(la-lat0)*ky)
def U(x,y): return (lat0+y/ky, lon0+x/kx)
H=json.load(open(f'{T}/bdtopo_troncon_hydrographique.json'))['features']
K4=Point(P(45.41707,6.05150))
seg=[f for f in H if f['properties']['cleabs']=='TRON_EAU0000000007482228'][0]
L=LineString([P(c[1],c[0]) for c in shape(seg['geometry']).coords])
cs=list(L.coords); print("troncon K4 len=",round(L.length),"de",U(*cs[0]),"à",U(*cs[-1]),file=sys.stderr)
s0=L.project(K4); print("s0 (projection K4) =",round(s0),file=sys.stderr)
step=2.0; offs=list(range(-24,25,2)); pts=[]; ks=np.arange(0,L.length,step)
for k in ks:
    p=L.interpolate(k); q=L.interpolate(min(L.length,k+2)); tx,ty=q.x-p.x,q.y-p.y; nr=math.hypot(tx,ty) or 1; nx,ny=-ty/nr,tx/nr
    for off in offs: pts.append((k,off,p.x+nx*off,p.y+ny*off))
print("points",len(pts),file=sys.stderr)
Z=np.full(len(pts),np.nan); B=140
for s in range(0,len(pts),B):
    ch=pts[s:s+B]
    q="lon="+"|".join(f"{U(x,y)[1]:.6f}" for _,_,x,y in ch)+"&lat="+"|".join(f"{U(x,y)[0]:.6f}" for _,_,x,y in ch)+"&resource=ign_rge_alti_wld&zonly=true"
    for att in range(6):
        try:
            with urllib.request.urlopen("https://data.geopf.fr/altimetrie/1.0/calcul/alti/rest/elevation.json?"+q,timeout=120) as r: Z[s:s+len(ch)]=json.loads(r.read())["elevations"]; break
        except Exception as e: print("retry",s,e,file=sys.stderr)
    if s%2800==0: print("done",s,file=sys.stderr)
W=len(offs); Zm=Z.reshape(len(ks),W); th=[]
for i,k in enumerate(ks):
    row=Zm[i]
    if np.all(np.isnan(row)): continue
    j=int(np.nanargmin(row)); x,y=pts[i*W+j][2],pts[i*W+j][3]; th.append((float(k-s0),offs[j],float(row[j]),*U(x,y)))
json.dump(th,open(OUT,"w"))
prof=np.array([t[2] for t in th]); sm=np.convolve(prof,np.ones(9)/9,mode='same'); res=prof-sm
print("sens d'écoulement BD TOPO: du début (s=%d) vers la fin ; z début=%.1f z fin=%.1f"%(-s0,prof[0],prof[-1]))
print("profil (s=0 au point du ruisseau le plus proche de K4 ; s<0 = amont dans le sens du tracé) :")
for i in range(0,len(th),10): print(f"  s={th[i][0]:+.0f} off={th[i][1]:+d} z={th[i][2]:.1f} {th[i][3]:.5f},{th[i][4]:.5f}")
print("ressauts (résidu>0.5 m, fenêtre 18 m):")
for i in range(5,len(th)-5):
    if res[i]>0.5 and res[i]==max(res[i-4:i+5]): print(f"  s={th[i][0]:+.0f} +{res[i]:.2f} z={th[i][2]:.1f} {th[i][3]:.5f},{th[i][4]:.5f}")
g=[(th[i][0],abs(prof[i-2]-prof[i+3])/((th[i+3][0]-th[i-2][0]) or 1),th[i][3],th[i][4],prof[i]) for i in range(2,len(th)-3)]
g.sort(key=lambda t:-t[1]); print("pentes max sur 10 m:"); [print(f"  s={s:+.0f} {p*100:.0f}% z={z:.1f} {la:.5f},{lo:.5f}") for s,p,la,lo,z in g[:8]]
