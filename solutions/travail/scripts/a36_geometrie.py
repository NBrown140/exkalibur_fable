"""A36 - Geometrie litterale de l'enigme 11 : Table ronde de Winchester posee sur Montsalvage.

Pour chaque candidat Montsalvage, chaque orientation de la Table (roi au N/E/S/W),
chaque siege (roi + 24 chevaliers, centre du secteur de 14,4 deg) et chaque facteur k,
on calcule l'arrivee a D*k (D = distance d'Omnia), le pays d'arrivee (Natural Earth 50m),
la ville GeoNames la plus proche, et les villes en C survolees par la droite.

Usage :
  uv run --with pyproj --with numpy --with shapely python -I a36_geometrie.py \
      <ne_50m_countries.geojson> <cities1000.txt> <sortie.csv>
"""
import sys, csv, json, math
import numpy as np
from pyproj import Geod
from shapely.geometry import shape, Point
from shapely.strtree import STRtree

geod = Geod(ellps='WGS84')
PHI = (1 + 5 ** 0.5) / 2
D_OMNIA = 193.25  # km, moyenne 193.1-193.4 (brief)

MONTSALVAGE = {
    'Winchester_GreatHall': (51.06275, -1.31967),
    'Winchester_Cathedrale': (51.06070, -1.31310),
    'Londres_Tour': (51.50811, -0.07594),
    'Leon_Cathedrale': (42.59930, -5.56680),
    'Tolede': (39.85810, -4.02260),
    'Coimbra': (40.21110, -8.42910),
    'Oviedo': (43.36190, -5.84940),
    'Dunfermline': (56.07190, -3.43930),
    'Scone': (56.42150, -3.42780),
    'Tara': (53.57960, -6.61170),
    'Caerleon': (51.61180, -2.95660),
}
KNIGHTS = ['Roi', 'Galahallt', 'Launcelot', 'Gauen', 'Percyvale', 'Lyonell', 'Trystram', 'Garethe',
           'Bedwere', 'Blubrys', 'LacotemaleTayle', 'Lucane', 'Plomyde', 'Lamorak', 'Bors', 'Safer',
           'Pelleus', 'Kay', 'EctordeMarys', 'Dagonet', 'Degore', 'Brumear', 'LybyusDysconyus',
           'Alynore', 'Mordrede']
SECTOR = 360.0 / 25
ORIENT = {'roi_N': 0.0, 'roi_E': 90.0, 'roi_S': 180.0, 'roi_W': 270.0}
KS = {'1': 1.0, '1.6': 1.6, 'phi': PHI, '2': 2.0, '3': 3.0, 'pi': math.pi, '16': 16.0, '31': 31.0,
      '1/16': 1 / 16, '1/31': 1 / 31, '1/pi': 1 / math.pi}
SIX = {'Portugal', 'Spain', 'Andorra', 'France', 'United Kingdom', 'Ireland'}
ISO6 = {'PT', 'ES', 'AD', 'FR', 'GB', 'IE'}

def load_countries(path):
    gj = json.load(open(path, encoding='utf-8'))
    geoms, names = [], []
    for f in gj['features']:
        geoms.append(shape(f['geometry'])); names.append(f['properties']['ADMIN'])
    return STRtree(geoms), geoms, names

def load_cities(path):
    rows = []
    with open(path, encoding='utf-8') as fh:
        for line in fh:
            p = line.rstrip('\n').split('\t')
            if p[8] in ISO6:
                rows.append((p[1], float(p[4]), float(p[5]), p[8], int(p[14] or 0)))
    names = [r[0] for r in rows]
    lat = np.array([r[1] for r in rows]); lon = np.array([r[2] for r in rows])
    return rows, names, lat, lon

def country_of(tree, geoms, names, lat, lon):
    pt = Point(lon, lat)
    for i in tree.query(pt):
        if geoms[i].contains(pt):
            return names[i]
    return 'MER/hors'

def nearest_city(rows, lat_a, lon_a, lat, lon, minpop=0):
    dx = (lon_a - lon) * np.cos(np.radians(lat)) * 111.32
    dy = (lat_a - lat) * 111.32
    d = np.hypot(dx, dy)
    if minpop:
        d = np.where(np.array([r[4] for r in rows]) >= minpop, d, 1e9)
    i = int(np.argmin(d))
    return rows[i][0], rows[i][3], d[i]

def c_towns_on_line(rows, lat_a, lon_a, lat, lon, lat1, lon1, lat2, lon2, dist_km, tol_km=5.0, minpop=2000):
    """Villes en C (pop >= minpop) a moins de tol_km de la droite geodesique (hors extremites)."""
    n = max(20, int(dist_km / 2))
    pts = geod.npts(lon1, lat1, lon2, lat2, n)
    out = {}
    for plon, plat in pts:
        dx = (plon - lon) * np.cos(np.radians(lat)) * 111.32
        dy = (plat - lat) * 111.32
        d = np.hypot(dx, dy)
        for i in np.nonzero(d < tol_km)[0]:
            r = rows[i]
            if r[0][0].upper() == 'C' and r[4] >= minpop:
                if r[0] not in out or out[r[0]] > d[i]:
                    out[r[0]] = d[i]
    return out

def main():
    tree, geoms, cnames = load_countries(sys.argv[1])
    rows, names, lat, lon = load_cities(sys.argv[2])
    out = csv.writer(open(sys.argv[3], 'w', newline='', encoding='utf-8'))
    out.writerow(['montsalvage', 'orient', 'siege', 'chevalier', 'azimut', 'k', 'dist_km', 'lat', 'lon',
                  'pays', 'ville_proche', 'pays_ville', 'd_ville_km', 'villes_C_survolees'])
    n_tot = n_six = 0
    for mname, (mlat, mlon) in MONTSALVAGE.items():
        for oname, o in ORIENT.items():
            for s, kn in enumerate(KNIGHTS):
                az = (o + s * SECTOR) % 360
                for kname, k in KS.items():
                    dist = D_OMNIA * k
                    if dist > 2500:  # hors carte quoi qu'il arrive
                        plon, plat = None, None
                        out.writerow([mname, oname, s, kn, round(az, 1), kname, round(dist, 1), '', '', 'HORS CARTE', '', '', '', ''])
                        n_tot += 1
                        continue
                    plon, plat, _ = geod.fwd(mlon, mlat, az, dist * 1000)
                    pays = country_of(tree, geoms, cnames, plat, plon)
                    n_tot += 1
                    if pays in SIX:
                        n_six += 1
                        cn, cc, cd = nearest_city(rows, plat, plon, lat, lon)
                        cs = c_towns_on_line(rows, plat, plon, lat, lon, mlat, mlon, plat, plon, dist)
                        cs_txt = '; '.join(f'{k_} ({v:.1f} km)' for k_, v in sorted(cs.items(), key=lambda x: x[1]))
                    else:
                        cn = cc = cd = cs_txt = ''
                    out.writerow([mname, oname, s, kn, round(az, 1), kname, round(dist, 1), round(plat, 5), round(plon, 5),
                                  pays, cn, cc, round(cd, 1) if cd != '' else '', cs_txt])
    print(f'combinaisons calculees : {n_tot} ; arrivees dans les six pays : {n_six}')

if __name__ == '__main__':
    main()
