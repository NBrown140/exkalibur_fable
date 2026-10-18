"""A39 — extrait de Canmore_Points.shp (HES, BNG) les sites de l'ouest de l'Écosse au format GeoNames-like.
uv run --with pyproj --with pyshp python -I a39_canmore_extract.py <dossier canmore> <sortie>
"""
import sys, io, shapefile
from pyproj import Transformer
tr = Transformer.from_crs('EPSG:27700', 'EPSG:4326', always_xy=True)
D, OUT = sys.argv[1], sys.argv[2]
sf = shapefile.Reader(f'{D}/Canmore_Points')
fields = [f[0] for f in sf.fields[1:]]
print(fields, file=sys.stderr)
iname = fields.index('NAME') if 'NAME' in fields else [i for i, f in enumerate(fields) if 'NAME' in f.upper()][0]
itype = [i for i, f in enumerate(fields) if 'TYPE' in f.upper() or 'CLASS' in f.upper()]
n = 0
with io.open(OUT, 'w', encoding='utf-8') as out:
    for sr in sf.iterShapeRecords():
        x, y = sr.shape.points[0]
        if not (60000 <= x <= 290000 and 480000 <= y <= 900000): continue
        lon, lat = tr.transform(x, y)
        if not (53.9 <= lat <= 58.0 and -7.3 <= lon <= -4.2): continue
        r = sr.record
        name = str(r[iname]).replace('\t', ' ').replace('\n', ' ').replace('\r', ' '); typ = str(r[itype[0]]).replace('\t', ' ').replace('\n', ' ') if itype else ''
        out.write(f'CM\t{name}\t{name}\t\t{lat:.5f}\t{lon:.5f}\tS\t{typ}\n'); n += 1
print('écrits', n, file=sys.stderr)
