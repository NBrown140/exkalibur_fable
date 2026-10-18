"""A33 - figure des six C : géodésie, cercle des 4 C, candidats du 6e C sur la droite Saint-Palais -> Avalon."""
import math, itertools, json, sys
from pyproj import Geod
g = Geod(ellps="WGS84")

C = {
 "Clermont":  (45.7787, 3.0866),
 "Cluny":     (46.4343, 4.6589),
 "Citeaux":   (47.1285, 5.0939),
 "Clairvaux": (48.1483, 4.7885),
 "Chartres":  (48.4478, 1.4875),
}
SP  = (43.3292, -1.0325)   # Saint-Palais (Montsalvage)
AV  = (45.4291, 6.0308)    # tour d'Avalon
BAY = (45.4336, 6.0188)    # château Bayard (approx)
CAND = {
 "Grande-Chartreuse (monastère)": (45.3636, 5.7924),
 "Saint-Pierre-de-Chartreuse": (45.3419, 5.8142),
 "Chambéry": (45.5646, 5.9178),
 "Crozes-Hermitage": (45.0847, 4.8544),
 "Caussade": (44.1606, 1.5389),
 "Caylus": (44.2367, 1.7719),
 "Castelsarrasin": (44.0403, 1.1075),
 "Chalais (Charente)": (45.2706, 0.0417),
 "Cahors": (44.4475, 1.4406),
 "Condom": (43.9583, 0.3719),
 "Cluis": (46.5, 1.7),
 "Chapelle-en-Vercors": (44.9686, 5.4186),
 "Crémieu": (45.7236, 5.2497),
 "Cordes-sur-Ciel": (44.0639, 1.9533),
 "Chartreuse de Portes": (45.9211, 5.5000),
 "Col du Coq": (45.3303, 5.8369),
 "Chamrousse": (45.1203, 5.8900),
 "Corenc": (45.2200, 5.7650),
 "Crolles": (45.2833, 5.8833),
 "Chapareillan": (45.4667, 5.9833),
 "Cognin": (45.5600, 5.8900),
 "Chignin": (45.5200, 6.0000),
}

def inv(a,b):
    az,baz,d = g.inv(a[1],a[0],b[1],b[0]); return az%360, d/1000

def crosstrack(p, a, b):
    """distance signée (km) de p à la géodésique a->b, et abscisse le long de a->b (km)"""
    az_ab, d_ab = inv(a,b)
    az_ap, d_ap = inv(a,p)
    R=6371.0088
    d13 = d_ap/R
    dxt = math.asin(math.sin(d13)*math.sin(math.radians(az_ap-az_ab)))*R
    dat = math.acos(max(-1,min(1,math.cos(d13)/math.cos(dxt/R))))*R
    return dxt, dat, d_ab

print("== Chaîne des C (ordre Clermont->Cluny->Citeaux->Clairvaux) ==")
names=list(C)
tot=0
for a,b in zip(names[:3],names[1:4]):
    az,d=inv(C[a],C[b]); tot+=d; print(f"{a:10s}->{b:10s} {d:7.1f} km  az {az:6.1f}")
print(f"total 4 C : {tot:.1f} km")
az,d=inv(C["Clairvaux"],C["Chartres"]); print(f"Clairvaux->Chartres {d:.1f} km az {az:.1f}")

# cercle des 4 C : centre tel que les 4 distances géodésiques soient égales (moindres carrés)
import numpy as np
def fit_circle(pts):
    best=None
    lat0=np.mean([p[0] for p in pts]); lon0=np.mean([p[1] for p in pts])
    from scipy.optimize import minimize
    def f(x):
        ds=[inv((x[0],x[1]),p)[1] for p in pts]; return np.var(ds)
    r=minimize(f,[lat0,lon0],method="Nelder-Mead",options={"xatol":1e-7,"fatol":1e-9})
    ds=[inv((r.x[0],r.x[1]),p)[1] for p in pts]
    return r.x, np.mean(ds), np.std(ds), ds
try:
    import scipy
    ctr,R,sd,ds = fit_circle([C[n] for n in names[:4]])
    print(f"\n== Cercle des 4 C : centre {ctr[0]:.4f},{ctr[1]:.4f} rayon {R:.1f} km, écart-type {sd:.2f} km ; distances {['%.1f'%x for x in ds]}")
    dch=inv((ctr[0],ctr[1]),C['Chartres'])[1]; print(f"Chartres au centre : {dch:.1f} km (écart {dch-R:+.1f} km, {100*(dch-R)/R:+.1f} %)")
    for n,p in {**CAND,'Saint-Palais':SP,'Avalon':AV}.items():
        d=inv((ctr[0],ctr[1]),p)[1]; print(f"  {n:32s} {d:7.1f} km  écart {d-R:+7.1f}")
    ctr5,R5,sd5,ds5 = fit_circle([C[n] for n in names])
    print(f"Cercle des 5 C : centre {ctr5[0]:.4f},{ctr5[1]:.4f} rayon {R5:.1f} sd {sd5:.2f} ; {['%.1f'%x for x in ds5]}")
    # azimuts depuis le centre (pour la forme en C)
    print("Azimuts depuis le centre des 4 C :")
    for n in names: print(f"  {n:10s} {inv((ctr[0],ctr[1]),C[n])[0]:6.1f}")
except ImportError:
    print("scipy absent")

print("\n== Droite Saint-Palais -> Avalon ==")
az,d=inv(SP,AV); print(f"az {az:.2f}  d {d:.1f} km ; 193.1*pi = {193.1*math.pi:.1f}")
rows=[]
for n,p in CAND.items():
    dxt,dat,_=crosstrack(p,SP,AV)
    rows.append((abs(dxt),n,dxt,dat))
for a,n,dxt,dat in sorted(rows):
    print(f"  {n:32s} écart latéral {dxt:+7.2f} km  abscisse {dat:6.1f} km")

# distances de chaque C aux autres et angles de la figure
print("\n== Figure des 5 C + candidat : angles aux sommets (ordre de découverte) ==")
def angle_at(p,a,b):
    az1=inv(p,a)[0]; az2=inv(p,b)[0]; x=abs(az1-az2)%360; return min(x,360-x)
for cand in ["Grande-Chartreuse (monastère)","Crozes-Hermitage","Caussade"]:
    seq=[C[n] for n in names]+[CAND[cand]]
    labs=names+[cand]
    print(cand)
    for i in range(1,len(seq)-1):
        print(f"   angle en {labs[i]:10s} : {angle_at(seq[i],seq[i-1],seq[i+1]):6.1f}")
    print(f"   fermeture {labs[-1]}->{labs[0]} : {inv(seq[-1],seq[0])[1]:.1f} km")
