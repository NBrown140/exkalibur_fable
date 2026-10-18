# A41 — profils de visée (service altimétrie IGN, RGE ALTI, 1 point tous les ~5 m) entre les chemins de rempart et les candidats
import json, urllib.request, urllib.parse, math, sys
obs={"PP_sud":(47.48440,3.90715),"PP_est":(47.48500,3.90790),"T3_remparts":(47.48471,3.90718),"TH":(47.48677,3.90708),"TV":(47.48970,3.90650),"CAP":(47.49110,3.90950)}
hobs={"PP_sud":3,"PP_est":3,"T3_remparts":6,"TH":25,"TV":3,"CAP":3}
cands={"G1":(47.47590,3.91653),"R1":(47.47868,3.91876),"R2":(47.47982,3.91740),"C1_PontClaireau":(47.47959,3.91118),"RocherCousin":(47.48094,3.91263),"W1":(47.48302,3.89634),"Minimes_j1":(47.48650,3.91132),"Cousin_laRoche_j":(47.47949,3.91322)}
ky=110950
def line(a,b):
    d=math.hypot((b[0]-a[0])*ky,(b[1]-a[1])*111320*math.cos(math.radians(a[0]))); n=max(10,min(300,int(d/5)))
    q=urllib.parse.urlencode({"lon":f"{a[1]}|{b[1]}","lat":f"{a[0]}|{b[0]}","resource":"ign_rge_alti_wld","sampling":str(n),"zonly":"false"})
    for k in range(4):
        try:
            with urllib.request.urlopen("https://data.geopf.fr/altimetrie/1.0/calcul/alti/rest/elevationLine.json?"+q,timeout=120) as r: return d,json.loads(r.read())["elevations"]
        except Exception as e: err=e
    print("ERR",err); return d,None
for on,o in obs.items():
    for cn,c in cands.items():
        d,el=line(o,c)
        if not el: continue
        zs=[e["z"] for e in el]; z0=zs[0]+hobs[on]; z1=zs[-1]+1.5; N=len(zs)-1; worst=-1e9; wi=0
        for i in range(1,N):
            t=i/N; m=zs[i]-(z0+(z1-z0)*t)
            if m>worst: worst=m; wi=i
        print(f"{on:12s} -> {cn:16s} d={d:.0f} m  z_obs={zs[0]:.0f} z_cible={zs[-1]:.0f}  {'VISIBLE' if worst<0 else 'CACHÉ '} marge={-worst:+.1f} m (bloqueur à {wi*d/N:.0f} m, z={zs[wi]:.0f})")
