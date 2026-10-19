import sys, json, math, numpy as np
from scipy import ndimage
wd=sys.argv[1]; G=np.load(f"{wd}/grids_filled.npz"); R=np.load(f"{wd}/grids_raw.npz")
dtm, gcov = G["dtm"].astype(float), G["gcov"]; raw = R["dtm"].astype(float); X0,Y0,RES=float(G["x0"]),float(G["y0"]),float(G["res"])
V=json.load(open(f"{wd}/visi.json"))
def run(obs, ho):
    xo,yo=V[obs]["xy"]; zo=V[obs]["z"]+ho; xt,yt=V["K7"]["xy"]; zt=V["K7"]["z"]
    D=math.hypot(xt-xo,yt-yo); s=np.arange(3,D-3,0.25); xs=xo+(xt-xo)*s/D; ys=yo+(yt-yo)*s/D
    iy=((ys-Y0)/RES).astype(int); ix=((xs-X0)/RES).astype(int)
    # (a) seulement les cellules traversées qui ont un vrai point sol (min), voisinage 3x3 pour ne pas tout perdre
    z_raw = raw[iy,ix]; ok = np.isfinite(z_raw)
    c = s*s*0.87/(2*6371000)
    a_t = math.degrees(math.atan2(zt - D*D*0.87/(2*6371000) - zo, D))
    ang = np.degrees(np.arctan2(z_raw[ok]-c[ok]-zo, s[ok])); i=np.argmax(ang)
    print(obs, ho, "D", round(D), "cells with ground on line", ok.sum(), "/", len(s), "| raw-only margin", round(a_t-ang[i],3), "at d", round(s[ok][i],1), "z", round(z_raw[ok][i],1))
    # quantité de points sol réels dans 10 m autour de l'obstacle
    j = np.argmax(np.degrees(np.arctan2(dtm[iy,ix]-c-zo, s)))
    m = (np.abs(np.arange(dtm.shape[1])[None,:]*RES+X0-xs[j])<10) 
    sub = gcov[iy[j]-20:iy[j]+21, ix[j]-20:ix[j]+21]
    print("   filled-DTM obstacle at d", round(s[j],1), "cells with ground within 10 m:", int(sub.sum()), "/", sub.size)
    # profil grossier
    for d in range(100, int(D), 100):
        k=np.argmin(np.abs(s-d)); los = zo + (zt - D*D*0.87/(2*6371000) - zo)*s[k]/D + c[k]
        print(f"   d={d:5d} terrain={dtm[iy[k],ix[k]]:7.1f} visee={los:7.1f} ecart={dtm[iy[k],ix[k]]-los:6.1f}")
run("RUE",10); run("MOTTE",10)
