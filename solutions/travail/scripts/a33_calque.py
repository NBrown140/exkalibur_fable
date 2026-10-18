"""A33 - 'calque' : la figure des C posée sur l'épée peinte (photo d'ensemble 1920x2560).
Deux calages : (1) cercle des 4 C sur le disque du pommeau ; (2) Saint-Palais->Avalon sur l'axe pommeau->pointe."""
import math
from pyproj import Transformer
T = Transformer.from_crs("EPSG:4326","EPSG:2154",always_xy=True)
pts = {"Clermont":(45.7787,3.0866),"Cluny":(46.4343,4.6589),"Cîteaux":(47.1285,5.0939),"Clairvaux":(48.1483,4.7885),
       "Chartres":(48.4478,1.4875),"Grande-Chartreuse":(45.3636,5.7924),"Caussade":(44.1606,1.5389),
       "Saint-Palais":(43.3292,-1.0325),"Avalon":(45.4291,6.0308),"centre4C":(47.3385,2.7977)}
XY = {k:T.transform(v[1],v[0]) for k,v in pts.items()}
# repères de l'épée peinte sur 00_parchemin_enluminures_vue_ensemble.jpg (px)
POM=(874,395); GARDE=(880,620); CALICE=(880,640); RIC_BAS=(900,900); POINTE=(1063,2128); R_POM=85
FISS=(1030,1300,1070,1700)  # boîte approx de la fissure
def place(scale_px_per_m, origin_xy, origin_px, rot_deg=0):
    out={}
    for k,(x,y) in XY.items():
        dx,dy = x-origin_xy[0], y-origin_xy[1]
        a=math.radians(rot_deg); dx,dy = dx*math.cos(a)-dy*math.sin(a), dx*math.sin(a)+dy*math.cos(a)
        out[k]=(origin_px[0]+dx*scale_px_per_m, origin_px[1]-dy*scale_px_per_m)
    return out
def part(p):
    x,y=p
    if math.hypot(x-POM[0],y-POM[1])<=R_POM: return "POMMEAU"
    if 395<y<600 and abs(x-874)<40: return "fusée"
    if 600<=y<=660 and abs(x-880)<260: return "garde" + (" (calice)" if abs(x-880)<30 else "")
    if 660<y<900 and abs(x-(880+(y-660)*0.05))<35: return "ricasso"
    if 900<=y<=2128 and abs(x-(900+(y-900)*163/1228))<35:
        return "lame" + (" (zone fissure)" if FISS[1]<y<FISS[3] and x>FISS[0]-10 else "")
    return "hors épée"
print("Calage 1 : cercle des 4 C (r=174,6 km) = disque du pommeau (r=%d px)" % R_POM)
s = R_POM/174600.0
for k,p in place(s, XY["centre4C"], POM).items(): print("  %-18s px (%5.0f,%5.0f)  -> %s" % (k,p[0],p[1],part(p)))
print("\nCalage 2 : Saint-Palais = centre du pommeau, Avalon = pointe (axe de l'épée)")
d_m = math.hypot(XY["Avalon"][0]-XY["Saint-Palais"][0], XY["Avalon"][1]-XY["Saint-Palais"][1])
d_px = math.hypot(POINTE[0]-POM[0], POINTE[1]-POM[1]); s2=d_px/d_m
az_map = math.degrees(math.atan2(XY["Avalon"][0]-XY["Saint-Palais"][0], XY["Avalon"][1]-XY["Saint-Palais"][1]))
az_img = math.degrees(math.atan2(POINTE[0]-POM[0], -(POINTE[1]-POM[1])))
rot = az_map-az_img  # rotation à appliquer (sens trigo en repère x est, y nord)
print("  échelle %.4f px/km, rotation %.1f° (azimut carte %.1f°, axe épée %.1f° depuis le haut)" % (s2*1000, rot, az_map, az_img))
for k,p in place(s2, XY["Saint-Palais"], POM, rot).items(): print("  %-18s px (%5.0f,%5.0f)  -> %s" % (k,p[0],p[1],part(p)))
print("\nCalage 3 : Saint-Palais = calice (centre de la garde), Avalon = pointe")
d_px3 = math.hypot(POINTE[0]-CALICE[0], POINTE[1]-CALICE[1]); s3=d_px3/d_m
az_img3 = math.degrees(math.atan2(POINTE[0]-CALICE[0], -(POINTE[1]-CALICE[1]))); rot3=az_map-az_img3
for k,p in place(s3, XY["Saint-Palais"], CALICE, rot3).items(): print("  %-18s px (%5.0f,%5.0f)  -> %s" % (k,p[0],p[1],part(p)))
