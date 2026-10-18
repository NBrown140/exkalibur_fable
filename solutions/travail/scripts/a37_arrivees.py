"""A37 — arrivées de l'ultime traversée : depuis chaque candidat Montsalvage, suivre l'azimut
de chaque siège de la Table de Winchester (modèle 26 unités, et 25 unités) sur d_E10 x multiplicateur.
Usage : uv run --with pyproj --with numpy python -I a37_arrivees.py [--all]
"""
import sys, math, json
from pyproj import Geod
G = Geod(ellps='WGS84')
PHI = (1+5**0.5)/2
D_E10 = 193.2  # km, Eilean Donan -> Machrie Moor (brief : 193,1-193,4)

MONTS = {  # candidats Montsalvage (lat, lon)
 'Winchester (Great Hall)': (51.0628, -1.3197),
 'Pampelune (cathédrale)':  (42.8190, -1.6400),
 'León (cathédrale)':       (42.5993, -5.5671),
 'Olite (palais royal)':    (42.4814, -1.6502),
 'Caen (château)':          (49.1860, -0.3620),
 'Jaca (cathédrale)':       (42.5710, -0.5500),
 'Tolède':                  (39.8570, -4.0240),
 'Oviedo':                  (43.3620, -5.8450),
 'Burgos':                  (42.3410, -3.7040),
 'Dijon':                   (47.3220, 5.0410),
 'Rouen':                   (49.4400, 1.0940),
 'Rennes':                  (48.1110, -1.6800),
 'Nantes':                  (47.2180, -1.5530),
 'York':                    (53.9620, -1.0820),
 'Tamworth':                (52.6340, -1.6950),
 'Bamburgh':                (55.6090, -1.7100),
 'Dunfermline':             (56.0700, -3.4590),
 'Scone':                   (56.4200, -3.4400),
 'Stirling':                (56.1240, -3.9470),
 'Dunadd':                  (56.0860, -5.4790),
 'Cashel':                  (52.5200, -7.8900),
 'Tara':                    (53.5790, -6.6120),
 'Guimarães':               (41.4450, -8.2910),
 'Coimbra':                 (40.2090, -8.4290),
 'Toulouse':                (43.6040, 1.4440),
 'Aix-en-Provence':         (43.5290, 5.4470),
 'Bourges':                 (47.0820, 2.3980),
 'Poitiers':                (46.5800, 0.3400),
 'Laon':                    (49.5640, 3.6200),
 'Soissons':                (49.3820, 3.3230),
 'Caernarfon':              (53.1390, -4.2770),
 'Dumbarton':               (55.9370, -4.5630),
 'Saragosse':               (41.6560, -0.8780),
 'Valence (Esp.)':          (39.4760, -0.3760),
}
KNIGHTS = ["Galahallt","Launcelot","Gauen","Percyvale","Lyonell","Trystram","Garethe","Bedwere",
           "Blubrys","Lacotemale Tayle","Lucane","Plomyde","Lamorak","Bors","Safer","Pelleus","Kay",
           "Ectorde Marys","Dagonet","Degore","Brumear","Lybyus Dysconyus","Alynore","Mordrede"]
def angles(model):
    if model == 26:
        u = 360/26; return {n: (u + (k)*u + u/2) % 360 for k, n in enumerate(KNIGHTS)}
    u = 360/25;  return {n: (u/2 + k*u + u/2) % 360 for k, n in enumerate(KNIGHTS)}

MULT = {'1': 1.0, 'pi': math.pi, '16': 16.0, '31': 31.0, '1,6': 1.6, 'phi': PHI, 'phi2': PHI**2,
        '2': 2.0, '3': 3.0, '0,5': 0.5, 'e': math.e, 'rac2': 2**0.5}

# lieux « dernier chevalier » / confirmateurs (lat, lon)
LIEUX = {
 'Bamburgh (Joyous Gard, Lancelot)': (55.6090, -1.7100),
 'Alnwick (Joyous Gard alt.)':       (55.4155, -1.7063),
 'Slaughterbridge/Camlann (Mordred)':(50.6330, -4.6780),
 'Salisbury Plain (Mort Artu)':      (51.1789, -1.8262),
 'Dover Castle (tombe de Gauvain)':  (51.1290, 1.3210),
 'Glastonbury (Avalon)':             (51.1430, -2.7140),
 'Tintagel':                         (50.6680, -4.7590),
 'Meaux St-Faron (Ogier)':           (48.9600, 2.8790),
 'Montmorillon (La Hire)':           (46.4260, 0.8710),
 'Montauban (La Hire †)':            (44.0180, 1.3550),
 'Grenoble St-André (Bayard)':       (45.1930, 5.7290),
 'Pontcharra château Bayard':        (45.4330, 6.0160),
 'Bayonne (Benwick ?)':              (43.4930, -1.4750),
 'Beaune (Benoic ?)':                (47.0240, 4.8400),
 'Trèbes (Trebe, Lancelot)':         (43.2110, 2.4440),
 'Carlisle (Carduel)':               (54.8950, -2.9380),
 'Caerleon':                         (51.6120, -2.9560),
 'Cadbury Castle (Camelot)':         (51.0240, -2.5300),
 'Stirling (Round Table)':           (56.1240, -3.9470),
 'Dinas Bran':                       (52.9800, -3.1600),
 'Stonehenge':                       (51.1789, -1.8262),
 'Carnac':                           (47.5830, -3.0780),
 'Eilean Donan':                     (57.2740, -5.5161),
 'Machrie Moor':                     (55.5408, -5.3137),
 'Londres (White Tower)':            (51.5081, -0.0759),
 'Battle (Hastings)':                (50.9120, 0.4870),
 'Lincoln':                          (53.2340, -0.5360),
 'Rennes-le-Château':                (42.9280, 2.2630),
 'Montségur':                        (42.8760, 1.8330),
}
def main():
    allm = '--all' in sys.argv
    monts = MONTS if allm else {k: MONTS[k] for k in ['Winchester (Great Hall)','Pampelune (cathédrale)','León (cathédrale)']}
    out = []
    for mname, (mlat, mlon) in monts.items():
        for model in (26, 25):
            for kn, az in angles(model).items():
                for mk, m in MULT.items():
                    d = D_E10*m*1000
                    lon, lat, _ = G.fwd(mlon, mlat, az, d)
                    # proximité d'un lieu
                    near = []
                    for ln, (llat, llon) in LIEUX.items():
                        _, _, dd = G.inv(lon, lat, llon, llat)
                        if dd < 25000: near.append((ln, round(dd/1000, 1)))
                    out.append(dict(mont=mname, model=model, knight=kn, az=round(az, 1), mult=mk, dist_km=round(d/1000, 1), lat=round(lat, 4), lon=round(lon, 4), near=near))
    json.dump(out, open('a37_arrivees.json', 'w'), ensure_ascii=False, indent=0)
    # résumé : points sur terre dans l'emprise carte et proches d'un lieu
    for o in out:
        if o['near']:
            print(f"{o['mont'][:12]:12s} M{o['model']} {o['knight']:16s} az={o['az']:6.1f} x{o['mult']:4s} {o['dist_km']:7.1f} km -> ({o['lat']},{o['lon']}) près de {o['near']}")
if __name__ == '__main__':
    main()
