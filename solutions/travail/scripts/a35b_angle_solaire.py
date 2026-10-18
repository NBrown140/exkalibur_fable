"""Azimuts solaires a Saint-Palais (lever, 3e, 11e heure, coucher) pour plusieurs jours : l'un vaut-il 65 (geodesique) ou 67,4 (ecran) ?"""
import math
lat=math.radians(43.3292)
def az(dec,ha):
    d=math.radians(dec);h=math.radians(ha)
    a=math.atan2(math.sin(h), math.cos(h)*math.sin(lat)-math.tan(d)*math.cos(lat)); return (math.degrees(a)+180)%360
def H0(dec): return math.degrees(math.acos(-math.tan(lat)*math.tan(math.radians(dec))))
def temporal(dec,hour,frac): h0=H0(dec); return -h0+(hour-1+frac)*(2*h0/12)
days={"equinoxe":0.0,"30 avril 1524 (jul.)":14.9,"27 sept 1521 (jul., Mezieres)":-2.5,"14 sept 1515 (jul., Marignan)":2.6,"25 mars 1524 (jul.)":5.6,"solstice ete":23.44,"solstice hiver":-23.44}
for n,dec in days.items():
    rows=[("lever",az(dec,-H0(dec))),("coucher",az(dec,H0(dec)))]
    for hr in (1,3,11,12):
        for f,fl in (("debut",0.0),("fin",1.0)): rows.append((f"h{hr} {f}",az(dec,temporal(dec,hr,fl))))
    hits=[(k,round(v,1)) for k,v in rows if min(abs(v-65.0),abs(v-67.4))<1.0]
    print(f"{n:32s} lever {rows[0][1]:6.1f} coucher {rows[1][1]:6.1f} | proches de 65/67,4 : {hits}")
