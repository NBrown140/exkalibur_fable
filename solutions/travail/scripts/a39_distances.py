"""A39 — distances Eilean Donan -> candidats « elles » sur les îles au sud, et compatibilité avec 16 x D.
uv run --with pyproj --with numpy python -I a39_distances.py
"""
from pyproj import Transformer, Geod
geod = Geod(ellps='WGS84')
osgb = Transformer.from_crs('EPSG:27700', 'EPSG:4326', always_xy=True)
EILEAN = (57.27397, -5.51617)   # Eilean Donan castle (WGS84)

def ngr(e, n):
    lon, lat = osgb.transform(e, n); return (lat, lon)

cands = {
 # Machrie Moor (Arran) — NGR Canmore
 'Machrie Moor 5 Fingal\'s Cauldron Seat (NR 90878 32353)': ngr(190878, 632353),
 'Machrie Moor 1 (NR 9120 3239)': ngr(191200, 632390),
 'Machrie Moor 2 (NR 9113 3243)': ngr(191130, 632430),
 'Machrie Moor 3 (NR 9105 3242)': ngr(191050, 632420),
 'Machrie Moor 4 (NR 9101 3245)': ngr(191010, 632450),
 'Machrie Moor 11 (NR 9114 3238)': ngr(191140, 632380),
 'Machrie Moor (Wikipedia 55.540829,-5.313655)': (55.540829, -5.313655),
 'Moss Farm Road cairn (NR 9004 3259)': ngr(190040, 632590),
 # Arran autres
 'King\'s Cave Arran (55.5190,-5.3610)': (55.519, -5.361),
 'Auchagallon stone circle (NR 8928 3464)': ngr(189280, 634640),
 # Bute
 'Kingarth / St Blane\'s Bute (55.7520,-5.0520)': (55.752, -5.052),
 # Iona
 'Reilig Odhrain Iona (56.3344,-6.3925)': (56.3344, -6.3925),
 # Staffa
 'Fingal\'s Cave Staffa (56.4310,-6.3395)': (56.431, -6.3395),
 # Mull
 'Lochbuie stone circle Mull (NM 6177 2512)': ngr(161770, 725120),
 # Lismore
 'Tirefour broch Lismore (56.5180,-5.4940)': (56.518, -5.494),
 # Islay / Jura / Colonsay
 'Cultoon stone circle Islay (NR 1955 5692)': ngr(119550, 656920),
 'Finlaggan Islay (55.8610,-6.1600)': (55.861, -6.16),
 'Kildalton Cross Islay (55.6940,-6.0490)': (55.694, -6.049),
 'Oronsay Priory (56.0130,-6.2450)': (56.013, -6.245),
 # Small Isles / Skye
 'Kildonnan Eigg (56.8860,-6.1270)': (56.886, -6.127),
 'Dunvegan Skye (57.4480,-6.5900)': (57.448, -6.59),
 'Clach Ard / Kilmuir Skye Flora MacDonald (57.6420,-6.3330)': (57.642, -6.333),
 # Man
 'King Orry\'s Grave Laxey Man (54.2320,-4.4160)': (54.232, -4.416),
 'Tynwald Hill Man (54.1810,-4.6330)': (54.181, -4.633),
 'Meayll Circle Man (54.0760,-4.7460)': (54.076, -4.746),
 # Rathlin
 'Rathlin Island (55.2950,-6.1950)': (55.295, -6.195),
}
print(f'{"candidat":62s} {"lat":>9s} {"lon":>9s} {"D km":>8s} {"16D":>8s} {"D/16":>7s} {"6D":>8s} {"10D":>8s}')
for k, (lat, lon) in cands.items():
    _, _, d = geod.inv(EILEAN[1], EILEAN[0], lon, lat)
    d /= 1000
    print(f'{k:62s} {lat:9.5f} {lon:9.5f} {d:8.2f} {16*d:8.0f} {d/16:7.2f} {6*d:8.0f} {10*d:8.0f}')

# Étendue de la carte : cordes maximales entre points des six pays (approx. enveloppe)
pts = {
 'Cap St-Vincent PT': (37.02, -8.99), 'Cabo da Roca PT': (38.78, -9.50), 'Tarifa ES': (36.01, -5.61),
 'Cap de Creus ES': (42.32, 3.32), 'Nice FR': (43.70, 7.27), 'Strasbourg FR': (48.58, 7.75),
 'Dunkerque FR': (51.03, 2.37), 'Lowestoft UK': (52.48, 1.75), 'Cap Wrath UK': (58.63, -5.00),
 'John o Groats UK': (58.64, -3.07), 'Malin Head IE': (55.38, -7.37), 'Mizen Head IE': (51.45, -9.82),
 'Andorre': (42.51, 1.52), 'Perpignan FR': (42.70, 2.90),
}
import itertools
print('\nCordes maximales dans la zone des six pays :')
best = sorted(((geod.inv(a[1], a[0], b[1], b[0])[2]/1000, na, nb) for (na, a), (nb, b) in itertools.combinations(pts.items(), 2)), reverse=True)[:8]
for d, na, nb in best: print(f'  {d:7.0f} km  {na} -> {nb}')
