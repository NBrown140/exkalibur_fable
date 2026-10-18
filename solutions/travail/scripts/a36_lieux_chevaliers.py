"""A36 - Azimut et distance depuis Winchester (Great Hall) vers les lieux associes aux candidats
'dernier chevalier', et secteur de la Table ronde (roi au nord, 25 secteurs de 14,4 deg) dans lequel
tombe chaque lieu. Sert a tester l'affirmation de l'auteur : "le lieu du dernier chevalier, par son
emplacement, est un confirmateur de la methode de decryptage de l'angle".
Usage : uv run --with pyproj python -I a36_lieux_chevaliers.py
"""
from pyproj import Geod
geod = Geod(ellps='WGS84')
WIN = (51.06275, -1.31967)
KNIGHTS = ['Roi', 'Galahallt', 'Launcelot', 'Gauen', 'Percyvale', 'Lyonell', 'Trystram', 'Garethe',
           'Bedwere', 'Blubrys', 'LacotemaleTayle', 'Lucane', 'Plomyde', 'Lamorak', 'Bors', 'Safer',
           'Pelleus', 'Kay', 'EctordeMarys', 'Dagonet', 'Degore', 'Brumear', 'LybyusDysconyus',
           'Alynore', 'Mordrede']
LIEUX = {
    # Lancelot (valet de trefle)
    'Bamburgh (Joyous Gard, Malory)': (55.6090, -1.7100),
    'Alnwick (Joyous Gard, Malory)': (55.4155, -1.7060),
    'Glastonbury (mort de Lancelot, tombe d\'Arthur)': (51.1460, -2.7140),
    'Lac de Diane / Trebes (Lancelot du Lac, Vulgate)': (43.2090, 2.4440),
    # Bedivere
    'Dozmary Pool (Excalibur rendue)': (50.5410, -4.5580),
    'Loe Pool (Excalibur rendue, variante)': (50.0750, -5.2900),
    'Slaughterbridge / Camlann (Cornouailles)': (50.6300, -4.6800),
    # Mordred
    'Camlann = Camboglanna / Birdoswald (mur d\'Hadrien)': (54.9890, -2.6030),
    'Camelford (Camlann)': (50.6220, -4.6820),
    # Galahad / Perceval
    'Corbenic ?= Castell Dinas Bran (Llangollen)': (52.9780, -3.1570),
    # Ogier le Danois (valet de pique)
    'Meaux Saint-Faron (tombeau legendaire d\'Ogier)': (48.9600, 2.8880),
    # La Hire (valet de coeur)
    'Prechacq-les-Bains (naissance La Hire)': (43.7500, -0.9170),
    'Vignolles / Bergerac? (fief La Hire)': (44.8500, 0.4800),
    'Montauban (mort de La Hire 1443)': (44.0170, 1.3550),
    'Montmorillon (seigneurie de La Hire)': (46.4260, 0.8710),
    'Orleans (siege 1429, La Hire)': (47.9020, 1.9090),
    'Vouvray / Vignoles': (47.4110, 0.7990),
    # Hector de Maris (valet de carreau)
    'Tintagel': (50.6680, -4.7600),
    'Caerleon': (51.6118, -2.9566),
    'Cadbury Castle (Camelot ?)': (51.0240, -2.5310),
    'Carnac': (47.5840, -3.0780),
    'Stonehenge': (51.1789, -1.8262),
    'Eilean Donan': (57.2740, -5.5161),
    'Machrie Moor': (55.5408, -5.3137),
    'Mont-Saint-Michel': (48.6360, -1.5110),
    'Bayeux': (49.2764, -0.7030),
    'Caen': (49.1829, -0.3707),
    'Cherbourg': (49.6390, -1.6160),
    'Saint-Malo': (48.6490, -2.0260),
    'Rennes': (48.1173, -1.6778),
    'Jersey (Mont Orgueil)': (49.2140, -2.0220),
    'Guernesey (Castle Cornet)': (49.4510, -2.5340),
    'Lorient': (47.7480, -3.3700),
    'Chartres': (48.4480, 1.4890),
    'Londres (Tour)': (51.5081, -0.0759),
    'Battle': (50.9140, 0.4870),
    'Lincoln': (53.2340, -0.5370),
    'Windsor': (51.4839, -0.6044),
    'Montsegur': (42.8750, 1.8320),
    'Leon': (42.5993, -5.5668),
    'Valence (Espagne)': (39.4750, -0.3760),
    'Urquhart': (57.3240, -4.4420),
    'Saint-David\'s (Pays de Galles)': (51.8820, -5.2680),
    'Avalon = Ile d\'Aval (Pleumeur-Bodou)': (48.7960, -3.5090),
    'Broceliande / Paimpont': (48.0190, -2.1710),
    'Dol-de-Bretagne': (48.5490, -1.7500),
    'Dinan': (48.4550, -2.0500),
    'Fougeres': (48.3520, -1.2040),
    'Vitre': (48.1240, -1.2080),
    'Concarneau': (47.8740, -3.9190),
    'Guerande': (47.3280, -2.4290),
    'Vannes': (47.6580, -2.7600),
    'Carcassonne': (43.2060, 2.3640),
    'Provins': (48.5590, 3.2990),
    'Conwy': (53.2800, -3.8300),
    'Caernarfon': (53.1390, -4.2770),
    'Chester': (53.1900, -2.8900),
    'Carlisle': (54.8950, -2.9380),
    'York': (53.9600, -1.0800),
    'Berwick-upon-Tweed': (55.7710, -2.0070),
    'Edimbourg': (55.9486, -3.1999),
    'Stirling': (56.1240, -3.9370),
    'Dumbarton': (55.9370, -4.5620),
    'Cardiff': (51.4820, -3.1790),
    'Pembroke': (51.6750, -4.9160),
    'Canterbury': (51.2800, 1.0800),
    'Calais': (50.9510, 1.8580),
    'Boulogne': (50.7260, 1.6140),
    'Saint-Jacques-de-Compostelle': (42.8806, -8.5456),
    'Pampelune': (42.8170, -1.6430),
    'Bordeaux': (44.8378, -0.5792),
    'Nantes': (47.2184, -1.5536),
    'Angers': (47.4784, -0.5632),
    'Tours': (47.3941, 0.6848),
    'Poitiers': (46.5802, 0.3404),
    'Chinon': (47.1670, 0.2410),
    'Loches': (47.1290, 0.9960),
    'Limoges': (45.8336, 1.2611),
    'Clisson': (47.0870, -1.2810),
    'La Rochelle': (46.1603, -1.1511),
}
ORIENT = {'N': 0.0, 'E': 90.0, 'S': 180.0, 'W': 270.0}
print(f"{'lieu':52s} {'az':>6s} {'dist km':>8s} {'D/193':>6s} | siege/chevalier selon le roi au N, E, S, W")
for name, (lat, lon) in LIEUX.items():
    az, _, d = geod.inv(WIN[1], WIN[0], lon, lat)
    az %= 360
    cells = []
    for o, odeg in ORIENT.items():
        s = int((((az - odeg) + 7.2) % 360) // 14.4)
        cells.append(f"{o}:{s:2d} {KNIGHTS[s][:9]:9s}")
    print(f"{name:52s} {az:6.1f} {d/1000:8.1f} {d/1000/193.25:6.2f} | " + ' | '.join(cells))
