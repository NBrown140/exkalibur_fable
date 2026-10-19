"""A53 § 9 — quels lieux notables en C peuvent compléter la chaîne des 4 C (341,95 km à 1 %) ?

Candidats : abbayes, prieurés, monastères, chartreuses, cathédrales de France (Wikidata, >= 2 Wikipédias)
dont un mot du nom commence par C, et communes en C de plus de 10 000 habitants (geo.api.gouv.fr).
Ordre retenu pour chaque quartet : le plus court chemin passant par les 4 points (« sans aller-retour »).
Usage : uv run --with geographiclib python a53_alternatives.py wd_rel.json communes_pop.json
"""
import itertools, json, re, sys, unicodedata
from geographiclib.geodesic import Geodesic

G = Geodesic.WGS84
d = lambda a, b: G.Inverse(a[0], a[1], b[0], b[1])['s12'] / 1000
TOUR, SC = (51.5081, -0.0759), (48.8554, 2.3450)
L = d(TOUR, SC)
CLE, CLU, CLA = ('Clermont (cathédrale)', (45.7787, 3.0866)), ('Cluny (abbaye)', (46.4343, 4.6589)), ('Clairvaux (abbaye)', (48.1483, 4.7885))
MOTS_TYPE = {'CATHEDRALE', 'CHARTREUSE', 'CHAPELLE', 'COLLEGIALE', 'CLUNISIEN', 'CISTERCIENNE', 'CHAMPS'}


def nm(s):
    return unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().upper()


def candidats(wd_path, com_path):
    out = {}
    for b in json.load(open(wd_path))['results']['bindings']:
        lab = b['label']['value']
        mots = [nm(w) for w in re.split(r"[\s'\-]+", lab)[1:]]
        if not any(w.startswith('C') and w not in MOTS_TYPE for w in mots):
            continue
        lon, lat = map(float, re.findall(r'-?\d+\.?\d*', b['coord']['value'])[:2])
        out[lab] = ((lat, lon), int(b['sl']['value']))
    for c in json.load(open(com_path)):
        if nm(c['nom']).startswith('C') and (c.get('population') or 0) >= 10000 and c.get('centre'):
            lon, lat = c['centre']['coordinates']
            out.setdefault(c['nom'] + ' (commune)', ((lat, lon), 0))
    return out


def meilleur_chemin(pts):
    best = None
    for perm in itertools.permutations(range(len(pts))):
        if perm[0] > perm[-1]:
            continue
        s = sum(d(pts[perm[i]], pts[perm[i + 1]]) for i in range(len(perm) - 1))
        if best is None or s < best[0]:
            best = (s, perm)
    return best


def main():
    cands = candidats(sys.argv[1], sys.argv[2])
    print(f'Tour -> Sainte-Chapelle = {L:.2f} km ; {len(cands)} candidats en C')
    # (a) Clermont, Cluny, Clairvaux fixés ; un 4e C libre
    res = []
    for name, (p, sl) in cands.items():
        if d(p, CLU[1]) < 3 or d(p, CLA[1]) < 3 or d(p, CLE[1]) < 3:
            continue
        pts = [CLE[1], CLU[1], CLA[1], p]
        s, perm = meilleur_chemin(pts)
        if abs(s - L) / L < 0.01:
            noms = [CLE[0], CLU[0], CLA[0], name]
            res.append((sl, name, s, ' -> '.join(noms[i] for i in perm)))
    print(f'\n(a) Clermont + Cluny + Clairvaux + X, chemin le plus court à 1 % : {len(res)}')
    for sl, name, s, path in sorted(res, reverse=True):
        print(f'  [{sl:2d} wiki] {name:45s} {s:7.2f} km ({100 * (s - L) / L:+.2f} %)  {path}')
    # (b) Cluny, Clairvaux fixés ; deux C libres parmi les candidats notables (>= 5 Wikipédias ou communes)
    nota = {k: v for k, v in cands.items() if v[1] >= 5 or k.endswith('(commune)')}
    res = []
    for (n1, (p1, s1)), (n2, (p2, s2)) in itertools.combinations(nota.items(), 2):
        if min(d(p1, CLU[1]), d(p1, CLA[1]), d(p2, CLU[1]), d(p2, CLA[1]), d(p1, p2)) < 3:
            continue
        pts = [CLU[1], CLA[1], p1, p2]
        s, perm = meilleur_chemin(pts)
        if abs(s - L) / L < 0.005:
            noms = [CLU[0], CLA[0], n1, n2]
            res.append((s1 + s2, n1, n2, s, ' -> '.join(noms[i] for i in perm)))
    print(f'\n(b) Cluny + Clairvaux + 2 C notables, chemin le plus court à 0,5 % : {len(res)} (les 25 plus connus)')
    for sc, n1, n2, s, path in sorted(res, reverse=True)[:25]:
        print(f'  [{sc:2d}] {s:7.2f} km ({100 * (s - L) / L:+.2f} %)  {path}')


if __name__ == '__main__':
    main()
