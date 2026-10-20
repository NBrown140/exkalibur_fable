import json, urllib.request, math, time, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
lat0,lon0=45.4291,6.0308; R=3500; step=25
kx=111320*math.cos(math.radians(lat0)); ky=110950
n=int(2*R/step)+1
lats=[lat0+(i*step-R)/ky for i in range(n)]; lons=[lon0+(j*step-R)/kx for j in range(n)]
pts=[(la,lo) for la in lats for lo in lons]
Z=np.full(len(pts),np.nan); B=140
def job(s):
    chunk=pts[s:s+B]
    q="lon="+"|".join(f"{lo:.6f}" for la,lo in chunk)+"&lat="+"|".join(f"{la:.6f}" for la,lo in chunk)+"&resource=ign_rge_alti_wld&zonly=true"
    url="https://data.geopf.fr/altimetrie/1.0/calcul/alti/rest/elevation.json?"+q
    for a in range(6):
        try:
            with urllib.request.urlopen(url,timeout=120) as r: d=json.loads(r.read())
            Z[s:s+len(chunk)]=d["elevations"]; return
        except Exception as e: time.sleep(2+a*2)
with ThreadPoolExecutor(8) as ex: list(ex.map(job,range(0,len(pts),B)))
Z=Z.reshape(n,n); Z[Z<-100]=np.nan
np.save("dem25.npy",Z); json.dump({"lat0":lat0,"lon0":lon0,"R":R,"step":step,"n":n,"kx":kx,"ky":ky},open("dem25.json","w"))
print("saved",Z.shape,np.nanmin(Z),np.nanmax(Z),"nan:",int(np.isnan(Z).sum()))
