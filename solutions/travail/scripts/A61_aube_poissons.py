"""A61 — Si l'aube de la « dernière veille » tombe pendant les Poissons (signe d'E12, enluminure 9),
où le soleil apparaît-il, vu de la Rue du Rempart, au-dessus du vrai relief ?

Le signe est défini par la longitude écliptique du Soleil (330° à 360° = Poissons, 300° à 330° = Verseau),
ce qui ne dépend ni du calendrier (julien ou grégorien) ni du siècle. Horizon : profil du rapport A50
(MNT européen 25 m, Rue du Rempart, azimuts 90-164°, tous les 2°).
Usage : python -I A61_aube_poissons.py <horizon.json>
"""
import sys, json, math
import numpy as np

H = json.load(open(sys.argv[1]))["horizon"]
az_h = np.array(sorted(int(k) for k in H)); el_h = np.array([H[str(a)][0] for a in az_h])
def horizon(az): return float(np.interp(az, az_h, el_h, left=np.nan, right=np.nan))
PHI = math.radians(45.42977); EPS = math.radians(23.44)

def apparition(lam_deg):
    d = math.asin(math.sin(EPS) * math.sin(math.radians(lam_deg)))
    for Hdeg in np.arange(-150, 0, 0.02):  # angle horaire du matin
        Hh = math.radians(Hdeg)
        sh = math.sin(PHI) * math.sin(d) + math.cos(PHI) * math.cos(d) * math.cos(Hh); h = math.degrees(math.asin(sh))
        az = math.degrees(math.atan2(-math.cos(d) * math.sin(Hh), math.sin(d) * math.cos(PHI) - math.cos(d) * math.sin(PHI) * math.cos(Hh))) % 360
        hz = horizon(az)
        if not np.isnan(hz) and h + 0.27 >= hz:  # bord supérieur du disque
            return az, h, 12 + Hdeg / 15
    return None

# date grégorienne approximative (2026) pour chaque longitude : équinoxe = 20 mars, 0,9856° par jour
import datetime
def date_of(lam):
    days = ((lam - 360) % 360 - 360) / 0.98565 if lam != 360 else 0
    return (datetime.date(2026, 3, 20) + datetime.timedelta(days=days)).strftime("%d %b")

cands = {"K1": 130.9, "N1": 127.8, "K4": 131.6, "K2": 123.4, "cascade K1": 124.1, "cascade K4": None}
print("Azimut d'apparition du Soleil vu de la Rue du Rempart (bord supérieur sur le relief)")
print(" signe      longitude  date (2026)  azimut   hauteur  heure solaire")
rows = []
for lam in (300, 305, 310, 313.5, 315, 320, 325, 330, 335, 340, 345, 350, 355, 360):
    r = apparition(lam); sign = "Verseau" if lam < 330 else "Poissons"
    if lam == 360: sign = "équinoxe"
    if r: rows.append((lam, r[0])); print(f" {sign:<10} {lam:7.1f}°  {date_of(lam):>10}  {r[0]:6.1f}°  {r[1]:5.1f}°  {r[2]:5.2f} h")
pis = [a for l, a in rows if 330 <= l <= 360]
print(f"\nPendant les Poissons, le Soleil apparaît entre {min(pis):.1f}° et {max(pis):.1f}°.")
for k, a in cands.items():
    if a is None: continue
    print(f"  {k:<11} (azimut {a:5.1f}° depuis la Rue du Rempart) : {'dans' if min(pis) <= a <= max(pis) else 'hors de'} la plage des Poissons")
