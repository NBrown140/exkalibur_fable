"""A39 — extrait d'OS Open Names (CSV par tuile NR/NM/NG/NS/NF/NL/SC) les noms des îles de l'ouest de l'Écosse,
converti BNG -> WGS84, et écrit un fichier au format GeoNames (colonnes 1,3,4,5,7) lu par a39_anagrammes_iles.py.
uv run --with pyproj python -I a39_osnames_extract.py <dossier Data> <sortie GB_OS.txt>
"""
import sys, csv, glob, io
from pyproj import Transformer
tr = Transformer.from_crs('EPSG:27700', 'EPSG:4326', always_xy=True)
D, OUT = sys.argv[1], sys.argv[2]
tiles = ('NR', 'NM', 'NG', 'NS', 'NF', 'NL', 'SC', 'NX', 'NB', 'NC', 'NH', 'NN', 'NW')
n = 0
with io.open(OUT, 'w', encoding='utf-8') as out:
    for f in sorted(glob.glob(f'{D}/*.csv')):
        if not f.split('/')[-1][:2] in tiles: continue
        for r in csv.reader(io.open(f, encoding='utf-8')):
            name1, name2 = r[2], r[4]
            x, y = float(r[8]), float(r[9])
            lon, lat = tr.transform(x, y)
            if not (53.9 <= lat <= 58.0 and -7.3 <= lon <= -4.2): continue
            alts = name2 if name2 else ''
            out.write(f'OS\t{name1}\t{name1}\t{alts}\t{lat:.5f}\t{lon:.5f}\t{r[6]}\t{r[7]}\n')
            n += 1
print('écrits', n, file=sys.stderr)
