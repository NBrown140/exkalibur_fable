"""A39 — test d'anagrammes ROMA/AMOR + lettre du 10e père + 3 lettres de Dieu
contre les toponymes GeoNames des îles au sud d'Eilean Donan.
Usage: uv run --with pyproj --with numpy python -I a39_anagrammes_iles.py <dir GeoNames> [sortie]
"""
import sys, csv, unicodedata, itertools, math, collections, io

D = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else None
EILEAN = (57.2740, -5.5161)

# boîtes approximatives (lat_min, lat_max, lon_min, lon_max)
ILES = {
 'Skye':        (57.00, 57.72, -6.80, -5.66),
 'Raasay':      (57.34, 57.52, -6.12, -5.94),
 'Soay':        (57.13, 57.17, -6.25, -6.17),
 'Canna':       (57.03, 57.10, -6.58, -6.42),
 'Rum':         (56.95, 57.07, -6.45, -6.22),
 'Eigg':        (56.86, 56.94, -6.20, -6.10),
 'Muck':        (56.82, 56.85, -6.28, -6.20),
 'Coll':        (56.57, 56.70, -6.72, -6.50),
 'Tiree':       (56.46, 56.56, -7.00, -6.78),
 'Mull':        (56.27, 56.68, -6.40, -5.64),
 'Iona':        (56.30, 56.36, -6.46, -6.37),
 'Staffa':      (56.42, 56.44, -6.35, -6.33),
 'Ulva':        (56.45, 56.50, -6.27, -6.10),
 'Lismore':     (56.45, 56.57, -5.56, -5.42),
 'Kerrera':     (56.37, 56.42, -5.56, -5.49),
 'Luing_Seil':  (56.19, 56.33, -5.68, -5.58),
 'Colonsay':    (56.02, 56.14, -6.27, -6.13),
 'Jura':        (55.80, 56.14, -6.06, -5.68),
 'Islay':       (55.57, 55.94, -6.56, -5.95),
 'Gigha':       (55.63, 55.71, -5.78, -5.71),
 'Arran':       (55.43, 55.73, -5.40, -5.07),
 'Bute':        (55.72, 55.94, -5.13, -4.96),
 'Cumbrae':     (55.73, 55.80, -4.96, -4.88),
 'Ailsa_Craig': (55.24, 55.26, -5.13, -5.10),
 'Man':         (54.04, 54.42, -4.85, -4.30),
 'Rathlin':     (55.27, 55.32, -6.30, -6.15),
}

def fold(s):
    s = unicodedata.normalize('NFKD', s)
    return ''.join(c for c in s if c.isalpha() and c.isascii()).upper()

def hav(a, b):
    R = 6371.0088
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp, dl = p2 - p1, math.radians(b[1] - a[1])
    h = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2*R*math.asin(math.sqrt(h))

rows = []
for fn in ('GB.txt', 'IM.txt', 'IE.txt', 'GB_OS.txt', 'GB_CANMORE.txt'):
    for line in io.open(f'{D}/{fn}', encoding='utf-8'):
        f = line.rstrip('\n').split('\t')
        name, alts, lat, lon, fcl, fcode = f[1], f[3], float(f[4]), float(f[5]), f[6], f[7]
        for ile, (a, b, c, d) in ILES.items():
            if a <= lat <= b and c <= lon <= d:
                names = {name} | {x for x in alts.split(',') if x}
                # variantes : partie après la virgule (Canmore : « ARRAN, MACHRIE MOOR 5 »), sans chiffres
                import re as _re
                for x in list(names):
                    if ',' in x: names.add(x.split(',', 1)[1].strip())
                names |= {_re.sub(r'[\d]+', '', x).strip() for x in names}
                for n in names:
                    rows.append((ile, n, lat, lon, fcode))
                break
print('toponymes retenus :', len(rows), file=sys.stderr)

# noyaux "Rome et Amour"
NOYAUX = {
 'ROMAMOR (palindrome, A commun)': 'ROMAMOR',
 'ROMA+AMOR': 'ROMAAMOR',
 'ROME+AMOUR': 'ROMEAMOUR',
 'ROMA+AMOUR': 'ROMAAMOUR',
 'ROME+AMOR': 'ROMEAMOR',
 'ROMA+EROS': 'ROMAEROS',
 'ROMA+VENUS': 'ROMAVENUS',
 'ROMA+CUPIDO': 'ROMACUPIDO',
 'ROME+LOVE': 'ROMELOVE',
}
# 1re lettre de la terre du 10e père : C (Chaalons, texte français), M (Meaux, si décalage), + toutes lettres en test large
L1_STRICT = ['C', 'M']
# 3 premières lettres du nom de Dieu dans diverses langues
DIEU = ['IEH','JEH','YAH','JAH','YHW','IHV','JHV','ELO','ELI','ELA','ADO','DEU','DEO','DIO','DIE','DIU','DEE','DIA','DUW','DEW','DOU',
        'GOD','GOT','GUD','GUT','THE','ZEU','DIV','BOG','BOH','ALL','ILA','JUP','IOV','IUP','DOM','SEN','HER','KYR','KUR','PAN','AHU','ORM','TEN','TIW','TYR','ODI','WOD','OSI','AMO','AMU','ISI','IAO','IAH','ABB','ABA','AVI','PAT','AGI','AGN','HAS','KAM','ARD','ATU']

def sig(s): return ''.join(sorted(s))

hits = []
for nk, noyau in NOYAUX.items():
    for l1 in L1_STRICT:
        for g in DIEU:
            target = sig(fold(noyau + l1 + g))
            for ile, n, lat, lon, fc in rows:
                if sig(fold(n)) == target:
                    hits.append((nk, l1, g, ile, n, lat, lon, fc, hav(EILEAN, (lat, lon))))
# test large : noyau + n'importe quelle lettre + n'importe quel trigramme (= toponymes contenant le multiset du noyau + 4 lettres)
large = []
for nk, noyau in NOYAUX.items():
    cn = collections.Counter(fold(noyau)); L = len(fold(noyau)) + 4
    for ile, n, lat, lon, fc in rows:
        fn_ = fold(n)
        if len(fn_) == L and not (cn - collections.Counter(fn_)):
            reste = ''.join(sorted((collections.Counter(fn_) - cn).elements()))
            large.append((nk, reste, ile, n, lat, lon, fc, hav(EILEAN, (lat, lon))))

out = []
out.append('# Anagrammes strictes (noyau + C/M + trigramme de Dieu)')
for h in sorted(set(hits), key=lambda x: x[-1]):
    out.append(' | '.join(str(x) for x in h))
out.append('\n# Anagrammes larges (noyau + 4 lettres quelconques) : reste = lettres hors noyau')
for h in sorted(set(large), key=lambda x: x[-1]):
    out.append(' | '.join(str(x) for x in h))
txt = '\n'.join(out)
print(txt)
if OUT: io.open(OUT, 'w', encoding='utf-8').write(txt)
