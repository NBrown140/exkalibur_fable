"""A36 - Croise les arrivees (CSV de a36_geometrie.py) avec les fortifications GeoNames
(codes S.CSTL chateau, S.FT fort, S.WALL/WALLA murs, S.TOWR tour, S.HSTS site historique,
S.RUIN ruine, S.PAL palais, S.GATE porte) et Wikidata (citywall Q16748868, defwall Q57346, castle Q23413,
fort Q1785071), fichier normalise nom/lat/lon/code/source : pour chaque arrivee dans les six pays, liste les
objets a moins de R km. Affiche aussi une base de hasard : fraction des arrivees qui ont au moins
un chateau/fort/mur a moins de R km.
Usage : uv run --with numpy python -I a36_fortifs.py <combos.csv> <fortifs.tsv> <montsalvage> <R_km> [orient]
"""
import sys, csv, math
import numpy as np

SIX = ('Portugal', 'Spain', 'Andorra', 'France', 'United Kingdom', 'Ireland')
STRONG = {'CSTL', 'FT', 'WALL', 'WALLA', 'GATE', 'citywall', 'defwall', 'castle', 'fort'}
WALLS = {'WALL', 'WALLA', 'GATE', 'citywall', 'defwall'}

def main():
    combos, fort_path, mont, R = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
    orient = sys.argv[5] if len(sys.argv) > 5 and sys.argv[5] != '-' else None
    only_strong = len(sys.argv) > 6 and sys.argv[6] == 'strong'
    forts = []  # fichier normalise : nom, lat, lon, code, source (GeoNames S.* ou Wikidata citywall/defwall/castle/fort)
    for line in open(fort_path, encoding='utf-8'):
        p = line.rstrip('\n').split('\t')
        try:
            forts.append((p[0], float(p[1]), float(p[2]), p[3], p[4]))
        except ValueError:
            pass
    flat = np.array([f[1] for f in forts]); flon = np.array([f[2] for f in forts])
    rows = [r for r in csv.DictReader(open(combos, encoding='utf-8'))
            if r['montsalvage'] == mont and r['pays'] in SIX and (orient is None or r['orient'] == orient)]
    n_strong = n_walls = 0
    print(f'{len(rows)} arrivees dans les six pays pour {mont} (rayon {R} km)\n')
    for r in rows:
        la, lo = float(r['lat']), float(r['lon'])
        d = np.hypot((flon - lo) * math.cos(math.radians(la)) * 111.32, (flat - la) * 111.32)
        idx = np.nonzero(d <= R)[0]
        near = sorted(((d[i], forts[i]) for i in idx), key=lambda x: x[0])
        strong = [x for x in near if x[1][3] in STRONG]
        walls = [x for x in near if x[1][3] in WALLS]
        if strong:
            n_strong += 1
        if walls:
            n_walls += 1
        tag = '##' if walls else ('**' if strong else '  ')
        if only_strong and not strong: continue
        desc = '; '.join(f"{f[0]} [{f[3]}, {dd:.1f} km]" for dd, f in near[:5])
        print(f"{tag} {r['orient']:5s} s{r['siege']:>2} {r['chevalier']:16s} k={r['k']:4s} d={r['dist_km']:>6} ({r['lat']},{r['lon']}) {r['pays'][:7]:7s} {r['ville_proche'][:22]:22s} | {desc}")
    print(f'\nArrivees avec chateau/fort/mur/porte a moins de {R} km : {n_strong}/{len(rows)} = {100*n_strong/len(rows):.0f} %')
    print(f'Arrivees avec mur de ville / rempart / porte (WALL, WALLA, GATE, citywall, defwall) a moins de {R} km : {n_walls}/{len(rows)} = {100*n_walls/len(rows):.0f} %')

if __name__ == '__main__':
    main()
