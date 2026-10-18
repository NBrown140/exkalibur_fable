# A41 — grille RGE ALTI (service altimétrie, pas 5 m) autour d'un point : recherche de thalwegs / ruisseaux non cartographiés et de ressauts
import json, urllib.request, math, sys, numpy as np
lat0,lon0=float(sys.argv[1]),float(sys.argv[2]); R=int(sys.argv[3]); step=5
kx=111320*math.cos(math.radians(lat0)); ky=110950
n=int(2*R/step)+1
lats=[lat0+(i*step-R)/ky for i in range(n)]; lons=[lon0+(j*step-R)/kx for j in range(n)]
pts=[(la,lo) for la in lats for lo in lons]
Z=np.full(len(pts),np.nan); B=140
for s in range(0,len(pts),B):
    ch=pts[s:s+B]
    q="lon="+"|".join(f"{lo:.6f}" for la,lo in ch)+"&lat="+"|".join(f"{la:.6f}" for la,lo in ch)+"&resource=ign_rge_alti_wld&zonly=true"
    for a in range(5):
        try:
            with urllib.request.urlopen("https://data.geopf.fr/altimetrie/1.0/calcul/alti/rest/elevation.json?"+q,timeout=120) as r: Z[s:s+len(ch)]=json.loads(r.read())["elevations"]; break
        except Exception as e: pass
Z=Z.reshape(n,n)
np.save(sys.argv[4],Z)
# flow accumulation D8 (simple)
acc=np.ones((n,n)); order=np.dstack(np.unravel_index(np.argsort(-Z,axis=None),Z.shape))[0]
for i,j in order:
    best=None;bd=0
    for di in (-1,0,1):
        for dj in (-1,0,1):
            if di==dj==0: continue
            ii,jj=i+di,j+dj
            if 0<=ii<n and 0<=jj<n:
                drop=(Z[i,j]-Z[ii,jj])/math.hypot(di,dj)
                if drop>bd: bd=drop; best=(ii,jj)
    if best: acc[best]+=acc[i,j]
print(f"centre z={Z[n//2,n//2]:.1f} ; min {np.nanmin(Z):.1f} max {np.nanmax(Z):.1f}")
# cells with accumulation > threshold = drainage lines
th=int(sys.argv[5]) if len(sys.argv)>5 else 150
cells=[(acc[i,j],i,j) for i in range(n) for j in range(n) if acc[i,j]>th]
cells.sort(reverse=True)
print("cellules de drainage (acc>",th,"):",len(cells))
for a,i,j in cells[:25]:
    print(f"  acc={a:.0f} z={Z[i,j]:.1f} {lats[i]:.5f},{lons[j]:.5f} dist centre={math.hypot((i-n//2)*step,(j-n//2)*step):.0f} m")
# distance from centre to nearest drainage cell with acc>th
if cells:
    dmin=min(math.hypot((i-n//2)*step,(j-n//2)*step) for a,i,j in cells); print("thalweg le plus proche du centre :",round(dmin),"m")
