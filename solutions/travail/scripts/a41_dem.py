# A41 — MNT RGE ALTI (service altimétrie géoplateforme), pas 25 m, rayon 3 km autour de la Tour de l'Horloge d'Avallon
import json, urllib.request, math, time, sys
import numpy as np
out=sys.argv[1]
lat0,lon0=47.4895,3.9080
R=3000; step=25
kx=111320*math.cos(math.radians(lat0)); ky=110950
n=int(2*R/step)+1
lats=[lat0+(i*step-R)/ky for i in range(n)]
lons=[lon0+(j*step-R)/kx for j in range(n)]
pts=[(la,lo) for la in lats for lo in lons]
print("points:",len(pts),file=sys.stderr)
Z=np.full(len(pts),np.nan)
B=140
for s in range(0,len(pts),B):
    chunk=pts[s:s+B]
    q="lon="+"|".join(f"{lo:.5f}" for la,lo in chunk)+"&lat="+"|".join(f"{la:.5f}" for la,lo in chunk)+"&resource=ign_rge_alti_wld&zonly=true"
    url="https://data.geopf.fr/altimetrie/1.0/calcul/alti/rest/elevation.json?"+q
    for attempt in range(5):
        try:
            with urllib.request.urlopen(url,timeout=120) as r: d=json.loads(r.read())
            Z[s:s+len(chunk)]=d["elevations"]; break
        except Exception as e:
            print("retry",s,e,file=sys.stderr); time.sleep(3)
    if s%7000==0: print("done",s,file=sys.stderr,flush=True)
Z=Z.reshape(n,n)
np.save(f"{out}/dem25.npy",Z); json.dump({"lat0":lat0,"lon0":lon0,"R":R,"step":step,"n":n},open(f"{out}/dem25.json","w"))
print("saved",Z.shape,np.nanmin(Z),np.nanmax(Z),"nan:",int(np.isnan(Z).sum()))
