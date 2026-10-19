"""A57 — plateau de l'enluminure 7 (E6) <-> Table ronde de Winchester (E5, E11).

Teste les correspondances intersections du plateau <-> sièges 1-24 de Winchester,
la lecture « preux contre dieux » et les angles qui pourraient en sortir.
Autonome : le relevé, les ordres de pose et les pixels sont recopiés de a53_plateau.py / a53_annot.py.
Usage : python3 A57_table_plateau.py      (numpy requis)
"""
import itertools, math, random
from collections import Counter

import numpy as np

# --- Relevé A53 (colonne, ligne), R = rouge, B = bleu, . = vide ---
RELEVE = {
    (0, 0): 'B', (3, 0): 'R', (6, 0): 'B',
    (1, 1): 'B', (3, 1): 'B', (5, 1): '.',
    (2, 2): '.', (3, 2): '.', (4, 2): 'B',
    (0, 3): '.', (1, 3): 'R', (2, 3): '.', (4, 3): 'R', (5, 3): 'B', (6, 3): '.',
    (2, 4): '.', (3, 4): '.', (4, 4): '.',
    (1, 5): 'R', (3, 5): 'R', (5, 5): 'B',
    (0, 6): 'R', (3, 6): 'R', (6, 6): '.',
}
ILLUSTRES = {(0, 0): 'oiseau', (6, 0): "garde d'épée", (1, 1): 'personnage debout'}
PATER = 'PATERNOSTERQUIESINCAELIS'
POINTS = sorted(RELEVE)
assert Counter(RELEVE.values()) == {'R': 7, 'B': 7, '.': 10}

# pixels de la photo 2560 x 1920 (a53_annot.py)
OX, OY = 320, 486
PIX = {
    (0, 0): (90, 95), (3, 0): (570, 95), (6, 0): (1050, 140),
    (1, 1): (265, 245), (3, 1): (565, 255), (5, 1): (895, 262),
    (2, 2): (443, 445), (3, 2): (565, 452), (4, 2): (710, 425),
    (0, 3): (108, 550), (1, 3): (268, 550), (2, 3): (445, 555), (4, 3): (680, 575), (5, 3): (880, 575), (6, 3): (1030, 575),
    (2, 4): (445, 685), (3, 4): (565, 688), (4, 4): (685, 688),
    (1, 5): (265, 815), (3, 5): (560, 825), (5, 5): (873, 835),
    (0, 6): (110, 968), (3, 6): (557, 985), (6, 6): (1020, 1005),
}
PIX = {k: (x + OX, y + OY) for k, (x, y) in PIX.items()}
JETON_5, JETON_T, DIX = (1440, 896), (1485, 1382), (885, 1050)


# --- Ordres de pose : les 42 d'A53 + 32 ordres « par rayons » (direction puis carré) ---
def symetries(p):
    x, y = p
    return [(x, y), (6 - x, y), (x, 6 - y), (6 - x, 6 - y), (y, x), (6 - y, x), (y, 6 - x), (6 - y, 6 - x)]


def ring(n):
    a, b, m = n, 6 - n, 3
    return [(a, a), (m, a), (b, a), (b, m), (b, b), (m, b), (a, b), (a, m)]


DEPARTS = ['coin HG', 'milieu H', 'coin HD', 'milieu D', 'coin BD', 'milieu B', 'coin BG', 'milieu G']


def ordres():
    out = {}
    noms_sym = ['lignes G→D, haut→bas', 'lignes D→G, haut→bas', 'lignes G→D, bas→haut', 'lignes D→G, bas→haut',
                'colonnes haut→bas, G→D', 'colonnes bas→haut, G→D', 'colonnes haut→bas, D→G', 'colonnes bas→haut, D→G']
    for i, nom in enumerate(noms_sym):
        out[nom] = sorted(POINTS, key=lambda p: (symetries(p)[i][1], symetries(p)[i][0]))
    rows, cols = {}, {}
    for p in POINTS:
        rows.setdefault(p[1], []).append(p)
        cols.setdefault(p[0], []).append(p)
    seq = []
    for k, y in enumerate(sorted(rows)):
        r = sorted(rows[y])
        seq += r if k % 2 == 0 else r[::-1]
    out['serpentin en lignes'] = seq
    seq = []
    for k, x in enumerate(sorted(cols)):
        c = sorted(cols[x], key=lambda p: p[1])
        seq += c if k % 2 == 0 else c[::-1]
    out['serpentin en colonnes'] = seq
    for sens in ('horaire', 'antihoraire'):
        for s in range(8):
            for rc, nc in (((0, 1, 2), 'ext→int'), ((2, 1, 0), 'int→ext')):
                seq = []
                for n in rc:
                    r = ring(n)
                    r = r[s:] + r[:s]
                    if sens == 'antihoraire':
                        r = [r[0]] + r[1:][::-1]
                    seq += r
                out[f'carrés {nc}, {sens}, départ {DEPARTS[s]}'] = seq
                dirs = list(range(8))
                dirs = dirs[s:] + dirs[:s]
                if sens == 'antihoraire':
                    dirs = [dirs[0]] + dirs[1:][::-1]
                out[f'rayons {nc}, {sens}, départ {DEPARTS[s]}'] = [ring(r)[d] for d in dirs for r in rc]
    return out


ORD = ordres()
for k, v in ORD.items():
    assert sorted(v) == POINTS, k
PATER_ORDRE = 'lignes G→D, haut→bas'
SEQ = ORD[PATER_ORDRE]
NUM = {p: i + 1 for i, p in enumerate(SEQ)}

# --- Table de Winchester (A21 : noms peints, cellules mesurées, horaire depuis Arthur) ---
CHEV = [
    (1, 'galahallt', 'Galaad', (13.1, 27.4)), (2, 'launcelot deulake', 'Lancelot', (27.4, 41.0)),
    (3, 'gauen', 'Gauvain', (41.0, 55.1)), (4, 'pcyvale', 'Perceval', (55.1, 68.6)),
    (5, 'lyonell', 'Lionel', (68.6, 82.5)), (6, 'trystram delyens', 'Tristan', (82.5, 96.5)),
    (7, 'garethe', 'Gareth', (96.5, 110.5)), (8, 'bedwere', 'Bedivere', (110.5, 124.2)),
    (9, 'blubrys', 'Bliobéris', (124.2, 138.2)), (10, 'lacotemale tayle', 'La Cote Mal Taillée', (138.2, 153.6)),
    (11, 'lucane', 'Lucan', (153.6, 166.0)), (12, 'plomyd', 'Palamède', (166.0, 179.7)),
    (13, 'lamorak', 'Lamorak', (179.7, 193.6)), (14, 'bors de ganys', 'Bohort', (193.6, 208.3)),
    (15, 'safer', 'Safir', (208.3, 222.4)), (16, 'pelleus', 'Pelléas', (222.4, 236.2)),
    (17, 'kay', 'Keu', (236.2, 249.9)), (18, 'ectorde marys', 'Hector des Mares', (249.9, 263.7)),
    (19, 'dagonet', 'Dagonet', (263.7, 278.8)), (20, 'degore', 'Degaré', (278.8, 291.4)),
    (21, 'brumear', 'Brumear', (291.4, 305.4)), (22, 'lybyus dysconyus', 'le Bel Inconnu', (305.4, 318.9)),
    (23, 'alynore', 'Alynore', (318.9, 332.5)), (24, 'mordrede', 'Mordred', (332.5, 346.9)),
]
NOM = {n: u for n, _, u, _ in CHEV}
PEINT = {n: p for n, p, _, _ in CHEV}
CELL = {n: c for n, _, _, c in CHEV}

# Ensembles thématiques fixés avant de calculer les fréquences
THEMES = {
    'vainqueurs du Graal (Galaad, Perceval, Bohort)': {1, 4, 14},
    'valets des cartes (Lancelot, Hector)': {2, 18},
    'lignage de Ganis (Lancelot, Lionel, Bliobéris, Bohort, Hector)': {2, 5, 9, 14, 18},
    "lignage d'Orcanie (Gauvain, Gareth, Bel Inconnu, Mordred)": {3, 7, 22, 24},
    'Sarrasins (Palamède, Safir)': {12, 15},
    'premiers compagnons (Bedivere, Lucan, Keu)': {8, 11, 17},
}
CIBLES = {'géo 64,97°': 64.97, 'écran 67,41°': 67.41}


def ecart(a, b):
    return abs((a - b + 180) % 360 - 180)


def correspondances():
    for nom, seq in ORD.items():
        for k in range(24):
            for d in (1, -1):
                yield (nom, k, d), {p: (d * i + k) % 24 + 1 for i, p in enumerate(seq)}


def classes(m):
    g = {'R': set(), 'B': set(), '.': set()}
    for p, s in m.items():
        g[RELEVE[p]].add(s)
    return g


def angles_siege(s):
    a, b = CELL[s]
    return {
        '24 sect., centre': (s - 0.5) * 15, '24 sect., bord bas': (s - 1) * 15, '24 sect., bord haut': s * 15.0,
        '25 sect., roi centré': s * 14.4, '26 div., roi = 2': (s + 0.5) * 360 / 26,
        'réelle, centre': (a + b) / 2, 'réelle, bord bas': a, 'réelle, bord haut': b,
    }


def diedre(t):
    return {'θ': t, '360−θ': -t, 'θ+90': t + 90, 'θ−90': t - 90, '90−θ': 90 - t, '180+θ': 180 + t,
            '180−θ': 180 - t, '270−θ': 270 - t}


def section(t):
    print('=' * 100)
    print(t)


def main():
    section('1. Correspondance du Pater (ordre de lecture, case i = lettre i = siège i)')
    for c, lab in (('R', 'rouges'), ('B', 'bleus'), ('.', 'vides')):
        lst = [p for p in SEQ if RELEVE[p] == c]
        print(f'  {lab:7s}:', ' ; '.join(f'{NUM[p]} {PATER[NUM[p]-1]} {NOM[NUM[p]]}' +
                                         (f' [{ILLUSTRES[p]}]' if p in ILLUSTRES else '') for p in lst))
    ini = {c: ''.join(PEINT[NUM[p]][0].upper() for p in SEQ if RELEVE[p] == c) for c in 'RB.'}
    print('  initiales des noms peints :', ini)

    section('2. Ensembles thématiques réunis sous une même classe')
    maps = list(correspondances())
    n = len(maps)
    print(f'  {len(ORD)} ordres x 24 décalages x 2 sens = {n} correspondances')
    cl0 = classes({p: NUM[p] for p in POINTS})
    for th, S in THEMES.items():
        cnt = Counter()
        for _, m in maps:
            cl = classes(m)
            for c in 'RB.':
                if S <= cl[c]:
                    cnt[c] += 1
        mm = [c for c in 'RB.' if S <= cl0[c]]
        tot = sum(cnt.values()) / n
        print(f'  {th:62s} R {cnt["R"]/n:6.2%} B {cnt["B"]/n:6.2%} vide {cnt["."]/n:6.2%} (total {tot:6.2%})'
              f'  Pater : {"".join(mm) or "dispersé"}')
    p_free = math.comb(21, 4) / math.comb(24, 7)
    p_cond = math.comb(14, 4) / math.comb(17, 7)
    print(f'  Graal sous les bleus, plateau quelconque : C(21,4)/C(24,7) = {p_free:.4f}')
    print(f'  idem, rouges imposés par CLAIRVAUX (7 bleus parmi 17 cases restantes) : C(14,4)/C(17,7) = {p_cond:.4f}')
    # hasard global : plateau aléatoire (7 R, 7 B, 10 vides), Pater fixé, au moins un thème réuni sous R ou B
    random.seed(57)
    cases = list(range(1, 25))
    hits = 0
    N = 200000
    for _ in range(N):
        random.shuffle(cases)
        R, B = set(cases[:7]), set(cases[7:14])
        if any(S <= R or S <= B for S in THEMES.values()):
            hits += 1
    print(f'  plateau aléatoire, Pater fixé : P(au moins un des 6 thèmes réuni sous R ou B) = {hits/N:.3f}')

    section('3. Mordred (siège 24), le « dernier »')
    cnt = Counter()
    for _, m in maps:
        cnt[RELEVE[[q for q, s in m.items() if s == 24][0]]] += 1
    print('  ', {k: f'{v/n:.1%}' for k, v in sorted(cnt.items())}, ' (proportions attendues : R 29 %, B 29 %, vide 42 %)')
    print(f'   Pater : Mordred sur la case {SEQ[23]} ({RELEVE[SEQ[23]]}), lettre {PATER[23]} (dernière de CAELIS)')

    section("4. Angles tirés d'un pion distingué -> siège -> angle")
    dist = {'oiseau': (0, 0), "garde d'épée": (6, 0), 'personnage': (1, 1)}
    vals = []
    for (nom, k, d), m in maps:
        seqo = ORD[nom]
        cand = dict(dist)
        cand['dernier rouge'] = [p for p in seqo if RELEVE[p] == 'R'][-1]
        cand['dernier bleu'] = [p for p in seqo if RELEVE[p] == 'B'][-1]
        cand['dernier pion'] = [p for p in seqo if RELEVE[p] != '.'][-1]
        for lab, p in cand.items():
            for mod, t in angles_siege(m[p]).items():
                for conv, v in diedre(t).items():
                    vals.append((nom, k, d, lab, m[p], mod, conv, v % 360))
    distinct = {round(v[-1], 2) for v in vals}
    print(f'  {len(vals)} lectures, {len(distinct)} valeurs distinctes')
    for cn, ct in CIBLES.items():
        h = sorted(v for v in distinct if ecart(v, ct) <= 0.5)
        print(f'  valeurs à ±0,5° de {cn} : {h}  (attendu si uniforme : {len(distinct)/360:.1f})')
    print('  Pater (k = 0, sens +) :')
    for lab, p in list(dist.items()) + [('dernier rouge', [p for p in SEQ if RELEVE[p] == 'R'][-1]),
                                         ('dernier bleu', [p for p in SEQ if RELEVE[p] == 'B'][-1])]:
        s = NUM[p]
        best = min(((mod, conv, v % 360) for mod, t in angles_siege(s).items() for conv, v in diedre(t).items()),
                   key=lambda x: min(ecart(x[2], c) for c in CIBLES.values()))
        print(f'    {lab:14s} siège {s:2d} {NOM[s]:10s} meilleur : {best[0]} {best[1]} = {best[2]:.1f}°')
    print('  Mordred (24), meilleure convention par modèle :')
    for mod, t in angles_siege(24).items():
        conv, v = min(((c, v % 360) for c, v in diedre(t).items()), key=lambda cv: min(ecart(cv[1], c) for c in CIBLES.values()))
        print(f'    {mod:22s} θ = {t % 360:6.1f}°  -> {conv:6s} {v:6.1f}°')

    section('5. Géométrie peinte : caps depuis le « 10 », photo et grille redressée')
    src = np.array([PIX[p] for p in POINTS], float)
    dst = np.array(POINTS, float)
    A = []
    for (x, y), (u, v) in zip(src, dst):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y, -u], [0, 0, 0, x, y, 1, -v * x, -v * y, -v]]
    H = np.linalg.svd(np.array(A))[2][-1].reshape(3, 3)

    def proj(pt):
        q = H @ np.array([pt[0], pt[1], 1.0])
        return q[:2] / q[2]
    res = np.array([proj(p) for p in src]) - dst
    print(f'  redressement projectif : rms {np.sqrt((res ** 2).sum(1).mean()):.3f} case ; « 10 » redressé en {np.round(proj(DIX), 2)}')

    def cap(dx, dy):
        return math.degrees(math.atan2(dx, -dy)) % 360
    obj = {f'{RELEVE[p]}{NUM[p]}': PIX[p] for p in POINTS}
    obj.update({'jeton5': JETON_5, 'jetonT': JETON_T, 'dix': DIX})
    g = {k: proj(v) for k, v in obj.items()}
    g['dix'] = np.array([3.0, 3.0])
    for k in ('jeton5', 'jetonT'):
        print(f'  {k} : cap depuis le « 10 » photo {cap(obj[k][0]-DIX[0], obj[k][1]-DIX[1]):6.1f}°, '
              f'redressé {cap(g[k][0]-3, g[k][1]-3):6.1f}° (grille {g[k][0]:.2f}, {g[k][1]:.2f})')
    print(f'  jeton5 -> jetonT : photo {cap(JETON_T[0]-JETON_5[0], JETON_T[1]-JETON_5[1]):.1f}°, '
          f'redressé {cap(*(g["jetonT"]-g["jeton5"])):.1f}°')
    nd, hits = 0, []
    for a, b in itertools.permutations(obj, 2):
        for lab, pa, pb in (('photo', obj[a], obj[b]), ('redressé', g[a], g[b])):
            c = cap(pb[0] - pa[0], pb[1] - pa[1])
            nd += 1
            for cn, ct in CIBLES.items():
                if ecart(c, ct) <= 0.5:
                    hits.append(f'{lab}:{a}->{b}={c:.2f}')
    print(f'  {nd} directions orientées entre 27 objets ; attendu à ±0,5° des deux cibles : {2*nd/360:.1f} ; trouvé : {len(hits)}')
    print('   ', ' ; '.join(hits))
    ideal = sorted({round(cap(b[0] - a[0], b[1] - a[1]), 2) for a, b in itertools.permutations(POINTS, 2)})
    near = [v for v in ideal if 60 <= v <= 72]
    print(f'  grille idéale : {len(ideal)} caps distincts entre intersections ; entre 60 et 72° : {near}')

    section('6. « Preux contre dieux »')
    r9 = Counter('ARUCALIVX')
    for k, L in {'Neuf Preux (fr.)': ['Hector', 'Alexandre', 'César', 'Josué', 'David', 'Judas', 'Arthur', 'Charlemagne', 'Godefroy'],
                 'Neuf Preux (lat.)': ['Hector', 'Alexander', 'Iulius', 'Iosue', 'David', 'Iudas', 'Arturus', 'Carolus', 'Godefridus']}.items():
        c = Counter(x[0].upper() for x in L)
        print(f'  {k:20s} initiales {"".join(sorted(c.elements()))} ; communes avec A A C I L R U V X : {sum((c & r9).values())}/9')
    b7 = Counter('PTERTIE')
    dieux = {
        'planètes (fr.)': ['Jupiter', 'Mars', 'Soleil', 'Vénus', 'Mercure', 'Lune', 'Saturne'],
        'dieux (lat.)': ['Iuppiter', 'Mars', 'Sol', 'Venus', 'Mercurius', 'Luna', 'Saturnus'],
        'dieux (gr.)': ['Zeus', 'Ares', 'Helios', 'Aphrodite', 'Hermes', 'Selene', 'Kronos'],
        'planètes (gr. anc.)': ['Phaethon', 'Pyroeis', 'Helios', 'Phosphoros', 'Stilbon', 'Selene', 'Phainon'],
        'dieux des jours (v. angl.)': ['Thunor', 'Tiw', 'Sunne', 'Frige', 'Woden', 'Mona', 'Saturn'],
        'jours (fr.)': ['jeudi', 'mardi', 'dimanche', 'vendredi', 'mercredi', 'lundi', 'samedi'],
    }
    for k, L in dieux.items():
        c = Counter(x[0].upper() for x in L)
        print(f'  {k:27s} initiales {"".join(sorted(c.elements()))} ; communes avec P T E R T I E : {sum((c & b7).values())}/7')
    random.seed(57)
    alpha = 'ABCDEFGHIJLMNOPRSTUVZ'
    sims = [sum((Counter(random.choice(alpha) for _ in range(7)) & b7).values()) for _ in range(20000)]
    print('  hasard (7 initiales uniformes sur 21 lettres) : P(>= 2 communes) =', f'{sum(s >= 2 for s in sims)/len(sims):.2f}')
    print('  bleus en ordre de lecture :', ', '.join(f'{NUM[p]} {ILLUSTRES.get(p, "nu")} = {NOM[NUM[p]]}' for p in SEQ if RELEVE[p] == 'B'))


if __name__ == '__main__':
    main()
