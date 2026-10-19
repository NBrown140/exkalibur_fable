"""A49 — taux de hasard du résultat CLAIRVAUX.

Hypothèse nulle : la disposition des pions est indépendante du Pater ; sous un ordre de pose donné,
les 7 lettres « rouges » sont alors un tirage de 7 positions parmi 24 (idem bleus, vides).
Usage : python3 a49_hasard.py communes.json fr_words.json [N]
"""
import json, random, sys
from collections import Counter
from math import comb

from a49_plateau import PATER, VARIANTES, norm

random.seed(49)


def key(s):
    return ''.join(sorted(norm(s)))


CIBLES_LIEUX = ['Clermont', 'Cluny', 'Citeaux', 'Clairvaux', 'Sainte-Chapelle', 'Sainte Chapelle', 'Paris', 'Cite',
                'Ile de la Cite', 'Lutece', 'Notre-Dame', 'Battle', 'Hastings', 'Senlac', 'Londres', 'Tour de Londres',
                'Jerusalem', 'Sepulcre', 'Saint-Sepulcre', 'Acre', 'Antioche', 'Nicee', 'Edesse', 'Tripoli', 'Troyes',
                'Vezelay', 'Chartres', 'Grande-Chartreuse', 'Conques', 'Canterbury', 'Caen', 'Cravant', 'Molesme',
                'Fontenay', 'Pontigny', 'Morimond', 'La Ferte', 'Vauclair', 'Latran', 'Rome', 'Saint-Pierre',
                'Temple', 'Avalon', 'Glastonbury', 'Camelot', 'Tintagel', 'Winchester', 'Westminster', 'Carnac',
                'Stonehenge', 'Rennes', 'Paimpont', 'Broceliande', 'Lorient', 'Dol', 'Montsalvage', 'Valence',
                'Urquhart', 'Jupiter', 'Saturne', 'Mars', 'Mercure', 'Venus', 'Apollon', 'Neptune', 'Junon', 'Minerve',
                'Diane', 'Ceres', 'Vulcain', 'Caelus', 'Uranus', 'Bernard', 'Urbain', 'Templiers', 'Graal', 'Arthur',
                'Excalibur', 'Charlemagne', 'Godefroy', 'Hector', 'Cesar', 'Josue', 'David', 'Alexandre']
assert len(PATER) == 24


def tirage_sets(perm):
    """Une affectation aléatoire = 7 rouges, 7 bleus, 10 vides tirés dans les 24 lettres."""
    return {'R': ''.join(perm[:7]), 'B': ''.join(perm[7:14]), '.': ''.join(perm[14:])}


def succes(sets, cles, variantes=VARIANTES):
    for nom, (grp, extra) in variantes.items():
        if ''.join(sorted(sets[grp] + extra)) in cles:
            return nom
    return None


def main():
    communes = json.load(open(sys.argv[1]))
    frw = json.load(open(sys.argv[2]))
    N = int(sys.argv[3]) if len(sys.argv) > 3 else 200000

    # 1) probabilité exacte de CLAIRVAUX pour un ordre donné
    cnt = Counter(PATER)
    cible = Counter('ARUCALI')  # CLAIRVAUX moins V et X
    favorables = 1
    for l, k in cible.items():
        favorables *= comb(cnt[l], k)
    total = comb(24, 7)
    print(f'P(rouges+V+X = CLAIRVAUX) = {favorables}/{total} = {favorables / total:.2e}')

    cles_lieux = {key(c) for c in CIBLES_LIEUX if len(norm(c)) >= 4}
    cles_4c = {key(c) for c in ['Clermont', 'Cluny', 'Citeaux', 'Clairvaux']}
    cles_communes = set()
    for d in communes:
        cles_communes.add(key(d['nom']))
        for part in d['nom'].replace("'", ' ').replace('-', ' ').split():
            if len(norm(part)) >= 5:
                cles_communes.add(key(part))
    cles_fr = {key(w) for w in frw if len(norm(w)) >= 6}

    tests = {
        '4 C (11 variantes)': (cles_4c, VARIANTES),
        f'{len(cles_lieux)} lieux/noms du jeu (11 variantes)': (cles_lieux, VARIANTES),
        'communes FR (rouges+V+X seul)': (cles_communes, {'rouges+V+X': VARIANTES['rouges+V+X']}),
        'communes FR (11 variantes)': (cles_communes, VARIANTES),
        'mots FR >= 6 lettres (bleus+T seul)': (cles_fr, {'bleus+T': VARIANTES['bleus+T']}),
        'mots FR >= 6 lettres (11 variantes)': (cles_fr, VARIANTES),
    }
    letters = list(PATER)
    hits = {k: Counter() for k in tests}
    for _ in range(N):
        random.shuffle(letters)
        sets = tirage_sets(letters)
        for name, (cles, var) in tests.items():
            v = succes(sets, cles, var)
            if v:
                hits[name][v] += 1
    print(f'\nMonte-Carlo, {N} affectations aléatoires (un ordre de pose) :')
    for name in tests:
        n = sum(hits[name].values())
        p = n / N
        fw = 1 - (1 - p) ** 84
        print(f'  {name:45s} p1 = {p:.2e}  ({n})   sur 84 ordres x textes : {fw:.1%}   {dict(hits[name].most_common(4))}')


if __name__ == '__main__':
    main()
