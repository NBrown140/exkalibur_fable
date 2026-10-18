"""A36 - Detail du candidat Mordred (siege 24, roi au nord, azimut 345,6 deg) a 3 x D depuis Winchester :
distance et ecart angulaire des sites du mur d'Antonin / Forth, ecart lateral a la droite (cross-track),
et villes en C survolees. Usage : uv run --with pyproj --with numpy python -I a36_mordred_forth.py
"""
import math
import numpy as np
from pyproj import Geod
geod = Geod(ellps='WGS84')
WIN = (51.06275, -1.31967); D = 193.25; AZ = 345.6; SECT = (338.4, 352.8)
SITES = {
    'Old Kilpatrick (extremite ouest du mur)': (55.9250, -4.4593),
    'Bar Hill fort': (55.9590, -4.0720), 'Croy Hill': (55.9651, -4.0308), 'Castlecary': (55.9790, -3.9490),
    'Seabegs Wood (rempart + Military Way)': (55.9924, -3.8995),
    'Rough Castle (fort le mieux conserve)': (55.9978, -3.8560),
    'Camelon (Camlann ecossais ?)': (56.0046, -3.8175), "Arthur's O'on (Stenhousemuir)": (56.0245, -3.7992),
    'Watling Lodge (fosse)': (55.9976, -3.8253), 'Falkirk': (55.9994, -3.7847),
    'Callendar Park (rempart dans le parc)': (55.9946, -3.7671), 'Mumrills fort': (55.9956, -3.7353),
    'Polmont Woods (rempart)': (55.9908, -3.7064), 'Kinneil House / fortlet': (56.0071, -3.6342),
    "Bo'ness / Carriden (extremite est)": (56.0168, -3.6089), 'Blackness Castle': (56.0061, -3.5161),
    'Linlithgow Palace': (55.9785, -3.6011), 'Culross (bourg royal, Fife)': (56.0554, -3.6293),
    'Dunfermline Abbey (ancienne capitale)': (56.0699, -3.4636), 'Stirling Castle': (56.1239, -3.9478),
    'Castle Campbell (Dollar Glen)': (56.1748, -3.6748), 'Edinburgh Castle': (55.9486, -3.2008),
    'Carlisle Castle (Carduel)': (54.8973, -2.9419), 'Birdoswald (Camboglanna, mur d Hadrien)': (54.9897, -2.6032),
    "Bowness-on-Solway (bout ouest mur d'Hadrien)": (54.9530, -3.2140), 'Burgh by Sands': (54.9240, -3.0500),
    'Congleton': (53.1620, -2.2170), 'Cannock': (52.6910, -2.0300), 'Carterton': (51.7590, -1.5930),
    'Chipping Campden': (52.0500, -1.7800), 'Lancaster Castle': (54.0500, -2.8050), 'Kendal Castle': (54.3250, -2.7350),
    'Penrith': (54.6650, -2.7550), 'Lockerbie': (55.1220, -3.3550), 'Moffat': (55.3330, -3.4420),
    'Cumbernauld': (55.9450, -3.9940), 'Grangemouth': (56.0120, -3.7230), 'Lanark': (55.6740, -3.7770),
}
print(f"{'site':45s} {'az':>6s} {'dist':>6s} {'/D':>5s} {'dans secteur':>12s} {'ecart lateral a la droite 345.6':>12s}")
for name, (la, lo) in SITES.items():
    az, _, d = geod.inv(WIN[1], WIN[0], lo, la); az %= 360; d /= 1000
    insec = SECT[0] <= az <= SECT[1]
    xt = d * math.sin(math.radians(az - AZ))  # ecart lateral approx (km), + = est
    print(f"{name:45s} {az:6.1f} {d:6.1f} {d/D:5.2f} {'oui' if insec else 'non':>12s} {xt:+8.1f} km")
lon, lat, _ = geod.fwd(WIN[1], WIN[0], AZ, 3 * D * 1000)
print(f"\nPoint a exactement 3 D sur le rayon central : ({lat:.4f}, {lon:.4f})")
for k in (2.95, 2.97, 3.0, 3.05):
    lon, lat, _ = geod.fwd(WIN[1], WIN[0], AZ, k * D * 1000); print(f"  k={k}: ({lat:.4f}, {lon:.4f})")
