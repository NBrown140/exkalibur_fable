"""A36 - Analyse par arcs : pour chaque siege (secteur de 14,4 deg) et chaque facteur k, liste les
remparts/murs de ville/portes (Wikidata citywall/defwall, GeoNames WALL/WALLA/GATE) situes dans le
secteur angulaire du siege et a une distance D*k a +/- tol % de Montsalvage. Donne aussi la base
de hasard (nombre moyen de remparts par arc, toutes orientations et sieges confondus).
Usage : uv run --with pyproj --with numpy python -I a36_arcs.py <fortifs_norm.tsv> [tol_pct] [lat lon]
"""
import sys, math
import numpy as np
from pyproj import Geod

geod = Geod(ellps='WGS84')
PHI = (1 + 5 ** 0.5) / 2
D = 193.25
KNIGHTS = ['Roi', 'Galahallt', 'Launcelot', 'Gauen', 'Percyvale', 'Lyonell', 'Trystram', 'Garethe',
           'Bedwere', 'Blubrys', 'LacotemaleTayle', 'Lucane', 'Plomyde', 'Lamorak', 'Bors', 'Safer',
           'Pelleus', 'Kay', 'EctordeMarys', 'Dagonet', 'Degore', 'Brumear', 'LybyusDysconyus',
           'Alynore', 'Mordrede']
KS = {'1': 1.0, '1.6': 1.6, 'phi': PHI, '2': 2.0, '3': 3.0, 'pi': math.pi, '4': 4.0}
WALLS = {'WALL', 'WALLA', 'GATE', 'citywall', 'defwall'}
ORIENT = {'N': 0.0, 'E': 90.0, 'S': 180.0, 'W': 270.0}

def main():
    tol = float(sys.argv[2]) / 100 if len(sys.argv) > 2 else 0.015
    lat0, lon0 = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (51.06275, -1.31967)
    pts = []
    for line in open(sys.argv[1], encoding='utf-8'):
        p = line.rstrip('\n').split('\t')
        try:
            if p[3] in WALLS:
                pts.append((p[0], float(p[1]), float(p[2]), p[3], p[4]))
        except ValueError:
            pass
    lat = np.array([p[1] for p in pts]); lon = np.array([p[2] for p in pts])
    az, _, dist = geod.inv(np.full(len(pts), lon0), np.full(len(pts), lat0), lon, lat)
    az = np.mod(az, 360); dist = dist / 1000
    print(f'{len(pts)} remparts/murs/portes (Wikidata+GeoNames) ; centre ({lat0},{lon0}) ; tolerance radiale +/-{tol*100:.1f} %\n')
    counts = []
    for oname, o in ORIENT.items():
        for s in range(25):
            c = (o + s * 14.4) % 360
            dang = np.abs(((az - c) + 180) % 360 - 180)
            in_sector = dang <= 7.2
            for kname, k in KS.items():
                r = D * k
                sel = in_sector & (np.abs(dist - r) <= tol * r)
                idx = np.nonzero(sel)[0]
                counts.append(len(idx))
                if len(idx):
                    names = {}
                    for i in idx:
                        key = pts[i][0]
                        if key not in names:
                            names[key] = (dist[i], az[i], pts[i][3], pts[i][4])
                    desc = '; '.join(f'{n} ({d:.0f} km, az {a:.1f}, {t}/{src})' for n, (d, a, t, src) in sorted(names.items(), key=lambda x: x[1][0])[:8])
                    print(f'roi_{oname} s{s:2d} {KNIGHTS[s]:16s} az {c:5.1f} k={kname:4s} r={r:6.1f} : {desc}')
    counts = np.array(counts)
    print(f'\nBase de hasard : {len(counts)} arcs ; remparts par arc = {counts.mean():.2f} en moyenne ; '
          f'{(counts > 0).mean()*100:.0f} % des arcs contiennent au moins un rempart')

if __name__ == '__main__':
    main()
