import math
from math import sin,cos,asin,acos,radians as r,degrees as d
def jd_from_cal(y,m,D,julian):
    if m<=2: y-=1; m+=12
    if julian: B=0
    else:
        A=y//100; B=2-A+A//4
    return int(365.25*(y+4716))+int(30.6001*(m+1))+D+B-1524.5
def sun_dec_eqt(jd):
    T=(jd-2451545.0)/36525
    L0=280.46646+36000.76983*T+0.0003032*T*T
    M=357.52911+35999.05029*T-0.0001537*T*T
    e=0.016708634-0.000042037*T
    C=(1.914602-0.004817*T-0.000014*T*T)*sin(r(M))+(0.019993-0.000101*T)*sin(r(2*M))+0.000289*sin(r(3*M))
    tl=L0+C
    om=125.04-1934.136*T
    lam=tl-0.00569-0.00478*sin(r(om))
    eps=23.439291-0.0130042*T
    dec=d(asin(sin(r(eps))*sin(r(lam))))
    return dec
def rise_az(dec,lat,h):
    # altitude h (deg) of sun centre at rising
    x=(sin(r(dec))-sin(r(h))*sin(r(lat)))/(cos(r(h))*cos(r(lat)))
    return d(acos(x))
lat=43.3292
for lab,y,m,D,jul in [('30/04/1524 julien',1524,4,30,True),('30/04/1524 grégorien proleptique',1524,4,30,False),('9 mai 1524 greg',1524,5,9,False),('10 mai 1524 greg',1524,5,10,False)]:
    jd=jd_from_cal(y,m,D,jul)+0.25  # ~6h UT
    dec=sun_dec_eqt(jd)
    out=[]
    for hn,h in [('géométrique 0°',0),('centre -0.567',-0.567),('bord sup -0.833',-0.833),('horizon +1°',1),('horizon +2°',2)]:
        out.append(f'{hn}: {rise_az(dec,lat,h):.2f}')
    print(lab,'dec=%.2f'%dec,' | '.join(out))
print()
import itertools
cands=[('Bayard mort 30/04/1524 J',1524,4,30,True),('Mézières 27/09/1521 J',1521,9,27,True),('Marignan 14/09/1515 J',1515,9,14,True),('Vendredi saint 1524: 14/04 J',1524,4,14,True),('Camlann trad. 21/05/537 J',537,5,21,True),('Pâques 1524 16/04 J',1524,4,16,True)]
for lab,y,m,D,j in cands:
    jd=jd_from_cal(y,m,D,j)+0.25; dec=sun_dec_eqt(jd)
    print(lab,'dec %.2f'%dec,' '.join(f'{h}:{rise_az(dec,43.3292,h):.2f}' for h in (0,-0.567,-0.833)))
# E12 site latitude
jd=jd_from_cal(1524,4,30,True)+0.25; dec=sun_dec_eqt(jd)
print('Avalon 45.4237',' '.join(f'{h}:{rise_az(dec,45.4237,h):.2f}' for h in (0,-0.567,-0.833)))
