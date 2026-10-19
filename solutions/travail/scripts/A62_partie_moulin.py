"""A62 — la position du plateau de l'enluminure 7 lue comme une partie de jeu du moulin.

Relevé repris d'A53 (identique à A3 § 1.5). On cherche :
  1. les moulins déjà formés et les menaces (deux pions d'un camp + une case vide sur une ligne) ;
  2. les cases « clés » et les lettres du Pater (ordre de lecture d'A53) qui s'y trouvent ;
  3. la suite de la partie avec un jeu parfait (alpha-bêta) selon plusieurs hypothèses :
     qui a le trait, combien de pions restent en main (2 chacun = jeu à neuf sans prise ;
     1 chacun = le jeton hors plateau est le seul pion en main).
Règles : moulin = 3 pions alignés sur une des 16 lignes ; former un moulin permet d'ôter un pion adverse
qui n'est pas dans un moulin (sauf si tous le sont) ; phase de pose puis de déplacement ; un camp réduit
à 2 pions ou bloqué a perdu ; « vol » à 3 pions (variante courante ; testé avec et sans).
Usage : python3 A62_partie_moulin.py
"""
import sys
from functools import lru_cache

PATER = 'PATERNOSTERQUIESINCAELIS'
RELEVE = {
    (0, 0): 'B', (3, 0): 'R', (6, 0): 'B',
    (1, 1): 'B', (3, 1): 'B', (5, 1): '.',
    (2, 2): '.', (3, 2): '.', (4, 2): 'B',
    (0, 3): '.', (1, 3): 'R', (2, 3): '.', (4, 3): 'R', (5, 3): 'B', (6, 3): '.',
    (2, 4): '.', (3, 4): '.', (4, 4): '.',
    (1, 5): 'R', (3, 5): 'R', (5, 5): 'B',
    (0, 6): 'R', (3, 6): 'R', (6, 6): '.',
}
PTS = sorted(RELEVE, key=lambda p: (p[1], p[0]))          # ordre de lecture = numéros 1..24
NUM = {p: i + 1 for i, p in enumerate(PTS)}
LET = {p: PATER[i] for i, p in enumerate(PTS)}
IDX = {p: i for i, p in enumerate(PTS)}

# 16 lignes : 4 côtés de chaque carré + 4 rayons
LIGNES = []
for n in range(3):
    a, b = n, 6 - n
    LIGNES += [[(a, a), (3, a), (b, a)], [(a, b), (3, b), (b, b)], [(a, a), (a, 3), (a, b)], [(b, a), (b, 3), (b, b)]]
LIGNES += [[(3, 0), (3, 1), (3, 2)], [(3, 4), (3, 5), (3, 6)], [(0, 3), (1, 3), (2, 3)], [(4, 3), (5, 3), (6, 3)]]
assert len(LIGNES) == 16
ADJ = {p: set() for p in PTS}
for l in LIGNES:
    for u, v in ((l[0], l[1]), (l[1], l[2])):
        ADJ[u].add(v); ADJ[v].add(u)
MILLS = [tuple(IDX[p] for p in l) for l in LIGNES]
MILLS_OF = [[m for m in MILLS if i in m] for i in range(24)]
ADJI = [tuple(IDX[q] for q in ADJ[p]) for p in PTS]


def fmt(p):
    return f'n°{NUM[p]} {LET[p]} {p}'


def analyse_statique():
    print('=== Lignes du plateau (16 moulins possibles) ===')
    for l in LIGNES:
        c = ''.join(RELEVE[p] for p in l)
        etat = ''
        if c.count('R') == 3 or c.count('B') == 3:
            etat = 'MOULIN FORMÉ'
        elif c.count('.') == 1 and (c.count('R') == 2 or c.count('B') == 2):
            camp = 'rouge' if c.count('R') == 2 else 'bleu'
            vide = [p for p in l if RELEVE[p] == '.'][0]
            etat = f'MENACE {camp} : case {fmt(vide)}'
        print(f'  {" - ".join(fmt(p) for p in l):60s} {c}  {etat}')
    # cases clés
    print('\n=== Cases vides qui complètent un moulin ===')
    for p in PTS:
        if RELEVE[p] != '.':
            continue
        r = sum(1 for l in LIGNES if p in l and sum(RELEVE[q] == 'R' for q in l) == 2)
        b = sum(1 for l in LIGNES if p in l and sum(RELEVE[q] == 'B' for q in l) == 2)
        if r or b:
            print(f'  {fmt(p)} : moulins rouges {r}, moulins bleus {b}')


# ---------------- moteur ----------------
WIN = 1000


def in_mill(board, i, c):
    return any(all(board[j] == c for j in m) for m in MILLS_OF[i])


def removals(board, opp):
    pieces = [i for i in range(24) if board[i] == opp]
    free = [i for i in pieces if not in_mill(board, i, opp)]
    return free if free else pieces


def gen(board, hand, side, flying):
    """Coups légaux : liste de nouveaux (board, hand)."""
    opp = 'B' if side == 'R' else 'R'
    res = []
    si = 0 if side == 'R' else 1
    moves = []
    if hand[si] > 0:
        for i in range(24):
            if board[i] == '.':
                moves.append((None, i))
    else:
        mine = [i for i in range(24) if board[i] == side]
        fly = flying and len(mine) == 3
        for i in mine:
            targets = range(24) if fly else ADJI[i]
            for j in targets:
                if board[j] == '.':
                    moves.append((i, j))
    for src, dst in moves:
        b = list(board)
        if src is not None:
            b[src] = '.'
        b[dst] = side
        h = list(hand)
        if src is None:
            h[si] -= 1
        if in_mill(b, dst, side):
            for k in removals(b, opp):
                b2 = list(b); b2[k] = '.'
                res.append(((src, dst, k), ''.join(b2), tuple(h)))
        else:
            res.append(((src, dst, None), ''.join(b), tuple(h)))
    return res


def count(board, hand, c):
    return board.count(c) + hand[0 if c == 'R' else 1]


def evaluate(board, hand):
    return (count(board, hand, 'R') - count(board, hand, 'B')) * 10


def make_solver(flying):
    @lru_cache(maxsize=None)
    def ab(board, hand, side, depth, alpha, beta):
        # score du point de vue des rouges
        for c in 'RB':
            if count(board, hand, c) < 3:
                return -WIN if c == 'R' else WIN
        if depth == 0:
            return evaluate(board, hand)
        moves = gen(board, hand, side, flying)
        if not moves:
            return -WIN if side == 'R' else WIN
        nxt = 'B' if side == 'R' else 'R'
        if side == 'R':
            v = -10 ** 9
            for _, b, h in moves:
                v = max(v, ab(b, h, nxt, depth - 1, alpha, beta))
                alpha = max(alpha, v)
                if alpha >= beta:
                    break
            return v
        v = 10 ** 9
        for _, b, h in moves:
            v = min(v, ab(b, h, nxt, depth - 1, alpha, beta))
            beta = min(beta, v)
            if alpha >= beta:
                break
        return v
    return ab


def best_line(ab, board, hand, side, depth, flying, n=4):
    """Meilleurs premiers coups (score) pour le camp au trait."""
    out = []
    nxt = 'B' if side == 'R' else 'R'
    for mv, b, h in gen(board, hand, side, flying):
        s = ab(b, h, nxt, depth - 1, -10 ** 9, 10 ** 9)
        out.append((s, mv))
    out.sort(key=lambda t: -t[0] if side == 'R' else t[0])
    return out[:n]


def mv_str(mv):
    src, dst, k = mv
    s = f'pose en {fmt(PTS[dst])}' if src is None else f'{fmt(PTS[src])} -> {fmt(PTS[dst])}'
    if k is not None:
        s += f', prend {fmt(PTS[k])}'
    return s


def variante(ab, board, hand, side, depth, flying):
    """Suite principale (jeu parfait à l'horizon donné)."""
    out = []
    while depth > 0:
        best = best_line(ab, board, hand, side, depth, flying, n=1)
        if not best:
            break
        s, mv = best[0]
        for m, b, h in gen(board, hand, side, flying):
            if m == mv:
                board, hand = b, h
                break
        out.append(('R' if side == 'R' else 'B') + ' : ' + mv_str(mv))
        side = 'B' if side == 'R' else 'R'
        depth -= 1
        if board.count('R') + hand[0] < 3 or board.count('B') + hand[1] < 3:
            break
    return out


def main():
    analyse_statique()
    board0 = ''.join(RELEVE[p] for p in PTS)
    depth = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    print(f'\n=== Jeu parfait, profondeur {depth} demi-coups (score > 0 : avantage rouge ; ±{WIN} = gain forcé) ===')
    for flying in (True, False):
        ab = make_solver(flying)
        for hand in ((2, 2), (1, 1), (0, 0)):
            for side in ('R', 'B'):
                ab.cache_clear()
                v = ab(board0, hand, side, depth, -10 ** 9, 10 ** 9)
                bl = best_line(ab, board0, hand, side, depth, flying, n=3)
                camp = 'rouges (preux)' if side == 'R' else 'bleus (dieux)'
                print(f'\n[vol à 3 : {"oui" if flying else "non"}] en main R={hand[0]} B={hand[1]}, trait aux {camp} : score {v}')
                for s, mv in bl:
                    print(f'    {s:6d}  {mv_str(mv)}')
                if hand == (0, 0) and side == 'B' and not flying:
                    print('    suite principale :')
                    for x in variante(ab, board0, hand, side, depth, flying):
                        print('      ' + x)


if __name__ == '__main__':
    main()
