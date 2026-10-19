"""A49 — plateau de l'enluminure 7 : relevé, ordres de pose du Pater, anagrammes, taux de hasard.

Usage : python3 a49_plateau.py [communes.json]
communes.json = https://geo.api.gouv.fr/communes?fields=nom,code,centre&format=json (facultatif).
"""
import json, sys, unicodedata
from collections import Counter


# --- Relevé (colonne, ligne) sur la grille 7x7 du jeu du moulin, origine en haut à gauche ---
# R = pion rouge (boule), B = pion bleu (pyramide tronquée), . = intersection vide
RELEVE = {
    (0, 0): 'B', (3, 0): 'R', (6, 0): 'B',          # carré extérieur, haut
    (1, 1): 'B', (3, 1): 'B', (5, 1): '.',          # carré médian, haut
    (2, 2): '.', (3, 2): '.', (4, 2): 'B',          # carré intérieur, haut
    (0, 3): '.', (1, 3): 'R', (2, 3): '.', (4, 3): 'R', (5, 3): 'B', (6, 3): '.',
    (2, 4): '.', (3, 4): '.', (4, 4): '.',          # carré intérieur, bas
    (1, 5): 'R', (3, 5): 'R', (5, 5): 'B',          # carré médian, bas
    (0, 6): 'R', (3, 6): 'R', (6, 6): '.',          # carré extérieur, bas
}
ILLUSTRES = {(0, 0): 'oiseau', (6, 0): "garde d'épée", (1, 1): 'personnage debout'}
assert len(RELEVE) == 24
assert Counter(RELEVE.values()) == {'R': 7, 'B': 7, '.': 10}

PATER = 'PATERNOSTERQUIESINCAELIS'
TEXTES = {'caelis': PATER, 'coelis': 'PATERNOSTERQUIESINCOELIS'}
assert len(PATER) == 24

POINTS = sorted(RELEVE)


def norm(s):
    s = unicodedata.normalize('NFD', s)
    return ''.join(c for c in s.upper() if 'A' <= c <= 'Z')


def key(s):
    return ''.join(sorted(norm(s)))


# --- Familles d'ordres de pose ---
def symetries(p):
    x, y = p
    return [(x, y), (6 - x, y), (x, 6 - y), (6 - x, 6 - y), (y, x), (6 - y, x), (y, 6 - x), (6 - y, 6 - x)]


def ordres():
    out = {}
    # 1) lecture « en lignes » (ligne par ligne, gauche à droite) et ses 8 images par symétrie du carré
    noms_sym = ['lignes G→D, haut→bas', 'lignes D→G, haut→bas', 'lignes G→D, bas→haut', 'lignes D→G, bas→haut',
                'colonnes haut→bas, G→D', 'colonnes bas→haut, G→D', 'colonnes haut→bas, D→G', 'colonnes bas→haut, D→G']
    for i, nom in enumerate(noms_sym):
        out[nom] = sorted(POINTS, key=lambda p: (symetries(p)[i][1], symetries(p)[i][0]))
    # 1b) boustrophédon (serpentin) en lignes et en colonnes
    rows = {}
    for p in POINTS:
        rows.setdefault(p[1], []).append(p)
    seq = []
    for k, y in enumerate(sorted(rows)):
        r = sorted(rows[y])
        seq += r if k % 2 == 0 else r[::-1]
    out['serpentin en lignes'] = seq
    cols = {}
    for p in POINTS:
        cols.setdefault(p[0], []).append(p)
    seq = []
    for k, x in enumerate(sorted(cols)):
        c = sorted(cols[x], key=lambda p: p[1])
        seq += c if k % 2 == 0 else c[::-1]
    out['serpentin en colonnes'] = seq
    # 2) par carrés (extérieur→intérieur ou l'inverse), sens horaire ou antihoraire, 8 départs
    def ring(n):  # n = 0 ext, 1 médian, 2 int ; sens horaire depuis le coin haut-gauche
        a, b, m = n, 6 - n, 3
        return [(a, a), (m, a), (b, a), (b, m), (b, b), (m, b), (a, b), (a, m)]
    depart_nom = ['coin HG', 'milieu H', 'coin HD', 'milieu D', 'coin BD', 'milieu B', 'coin BG', 'milieu G']
    for sens in ('horaire', 'antihoraire'):
        for s in range(8):
            for ordre_carres, nom_c in (((0, 1, 2), 'ext→int'), ((2, 1, 0), 'int→ext')):
                seq = []
                for n in ordre_carres:
                    r = ring(n)
                    r = r[s:] + r[:s]
                    if sens == 'antihoraire':
                        r = [r[0]] + r[1:][::-1]
                    seq += r
                out[f'carrés {nom_c}, {sens}, départ {depart_nom[s]}'] = seq
    # 3) rayons : les 4 rayons (milieux) puis les coins ? -> on ajoute l'ordre « par rayons » ext→int
    #    (haut, droite, bas, gauche) suivis des coins de chaque carré
    return out


ORDRES = ordres()
for k, v in ORDRES.items():
    assert sorted(v) == POINTS, k


def lettres(order, texte):
    lab = dict(zip(order, texte))
    g = {'R': [], 'B': [], '.': []}
    for p in order:
        g[RELEVE[p]].append(lab[p])
    return {k: ''.join(v) for k, v in g.items()}, lab


VARIANTES = {
    'rouges': ('R', ''), 'rouges+V': ('R', 'V'), 'rouges+V+X': ('R', 'VX'), 'rouges+S': ('R', 'S'), 'rouges+S+X': ('R', 'SX'),
    'bleus': ('B', ''), 'bleus+T': ('B', 'T'), 'bleus+T+X': ('B', 'TX'),
    'vides': ('.', ''), 'vides+X': ('.', 'X'), 'vides+T': ('.', 'T'),
}


def charger_lexique(path_communes=None):
    lex = {}

    def add(mot, src):
        k = key(mot)
        if len(k) >= 4:
            lex.setdefault(k, set()).add(f'{mot} [{src}]')
    cibles = ['Clermont', 'Cluny', 'Citeaux', 'Clairvaux', 'Cravant', 'Sainte-Chapelle', 'Sainte Chapelle', 'Paris',
              'Battle', 'Hastings', 'Senlac', 'Londres', 'Jerusalem', 'Saint-Sepulcre', 'Sepulcre', 'Acre', 'Antioche',
              'Nicee', 'Edesse', 'Tripoli', 'Troyes', 'Vezelay', 'Chartres', 'Conques', 'Canterbury', 'Caen',
              'Grande-Chartreuse', 'Chartreuse', 'Clairvaux', 'Molesme', 'Fontenay', 'Pontigny', 'Morimond', 'La Ferte',
              'Saint-Pierre', 'Saint Pierre', 'Petri', 'Latran', 'Rome', 'Lutece', 'Cite', 'Ile de la Cite',
              'Notre-Dame', 'Temple', 'Templiers', 'Bernard', 'Urbain', 'Odon', 'Pierre l Ermite', 'Godefroy',
              'Bouillon', 'Jupiter', 'Saturne', 'Mars', 'Mercure', 'Venus', 'Apollon', 'Neptune', 'Pluton', 'Junon',
              'Minerve', 'Diane', 'Ceres', 'Vulcain', 'Bacchus', 'Caelus', 'Uranus', 'Ouranos', 'Zeus', 'Odin',
              'Thor', 'Tyr', 'Hector', 'Alexandre', 'Cesar', 'Josue', 'David', 'Judas Maccabee', 'Arthur',
              'Charlemagne', 'Excalibur', 'Graal', 'Avalon', 'Amen', 'Pater', 'Saint Esprit', 'Esprit', 'Vauclair']
    for c in cibles:
        add(c, 'liste')
    if path_communes:
        for d in json.load(open(path_communes)):
            add(d['nom'], 'commune ' + d['code'])
            # noms composés : chaque morceau significatif aussi (ex. Clairvaux-les-Lacs -> Clairvaux)
            for part in d['nom'].replace("'", ' ').replace('-', ' ').split():
                if len(norm(part)) >= 5:
                    add(part, 'morceau de commune ' + d['code'])
    try:
        for w in open('/usr/share/dict/words'):
            w = w.strip()
            if w.islower() and len(w) >= 6:
                add(w, 'anglais')
    except OSError:
        pass
    return lex


def analyse(order, texte, lex):
    g, _ = lettres(order, texte)
    hits = {}
    for nom, (grp, extra) in VARIANTES.items():
        k = ''.join(sorted(g[grp] + extra))
        if k in lex:
            hits[nom] = sorted(lex[k])
    return g, hits


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else None
    lex = charger_lexique(path)
    print(f'lexique : {len(lex)} clés')
    print(f'{len(ORDRES)} ordres de pose x {len(TEXTES)} textes x {len(VARIANTES)} variantes')
    total_hits = 0
    for tn, texte in TEXTES.items():
        for on, order in ORDRES.items():
            g, hits = analyse(order, texte, lex)
            if hits:
                total_hits += 1
                print(f'\n[{tn}] {on}\n  rouges={g["R"]} bleus={g["B"]} vides={g["."]}')
                for h, v in hits.items():
                    print(f'   {h:12s} -> {", ".join(v[:6])}{" …" if len(v) > 6 else ""}')
    print('\nordres avec au moins un résultat :', total_hits)


if __name__ == '__main__':
    main()
