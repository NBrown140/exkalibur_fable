"""A53 § 8 — la distance de 341 km désigne-t-elle à elle seule Cîteaux ou Clermont ?

Compte les communes françaises en C qui, mises à la place d'un C de la chaîne
Clermont → Cluny → Cîteaux → Clairvaux, gardent sa longueur à 1 % de Tour de Londres → Sainte-Chapelle.
Usage : uv run --with geographiclib python a53_ellipse.py communes.json
"""
import bisect, json, sys, unicodedata
from geographiclib.geodesic import Geodesic

G = Geodesic.WGS84
d = lambda a, b: G.Inverse(a[0], a[1], b[0], b[1])['s12'] / 1000
CLE, CLU, CIT, CLA = (45.7787, 3.0866), (46.4343, 4.6589), (47.1285, 5.0939), (48.1483, 4.7885)
TOUR, SC = (51.5081, -0.0759), (48.8554, 2.3450)


def nm(s):
    return unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().upper()


def main():
    L = d(TOUR, SC)
    com = json.load(open(sys.argv[1]))
    C = [(c['nom'], (c['centre']['coordinates'][1], c['centre']['coordinates'][0]))
         for c in com if nm(c['nom']).startswith('C') and c.get('centre')]
    print(f'Tour -> Sainte-Chapelle {L:.2f} km ; {len(C)} communes en C')
    base = d(CLE, CLU)
    r1 = sorted(((n, base + d(CLU, p) + d(p, CLA)) for n, p in C), key=lambda t: abs(t[1] - L))
    r1 = [t for t in r1 if abs(t[1] - L) / L < 0.01]
    print(f'\nplace de Cîteaux (Clermont -> Cluny -> X -> Clairvaux) : {len(r1)} communes')
    print(', '.join(f'{n} ({v:.1f})' for n, v in r1))
    tail = d(CLU, CIT) + d(CIT, CLA)
    r2 = sorted(((n, d(p, CLU) + tail) for n, p in C), key=lambda t: abs(t[1] - L))
    r2 = [t for t in r2 if abs(t[1] - L) / L < 0.01]
    print(f'\nplace de Clermont (X -> Cluny -> Cîteaux -> Clairvaux) : {len(r2)} communes')
    print(', '.join(f'{n} ({v:.1f})' for n, v in r2))
    bs = sorted(d(CLU, p) + d(p, CLA) for _, p in C)
    cnt = 0
    for _, p in C:
        v = d(p, CLU)
        cnt += bisect.bisect_right(bs, L * 1.01 - v) - bisect.bisect_left(bs, L * 0.99 - v)
    print(f'\nles deux inconnus : {cnt} paires compatibles à 1 %')


if __name__ == '__main__':
    main()
