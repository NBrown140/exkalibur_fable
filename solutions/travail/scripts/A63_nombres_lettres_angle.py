#!/usr/bin/env python3
"""A63 — La règle « nombre <-> lettre » appliquée à l'angle de l'énigme 11 (65°).

Usage :
    python3 -I A63_nombres_lettres_angle.py <fr_words.json> [n_tirages]

fr_words.json : liste de mots français (dépôt public words/an-array-of-french-words),
                sert de population de référence pour le taux de hasard.

Familles testées (toutes définies AVANT de regarder les résultats, cf. rapport § 1) :
  A. valeur numérique d'un nom (« gématrie ») : latin 26 (A = 1, clé d'E5), latin 24,
     latin 23, inversé (contrôle), table latine d'Agrippa (valeurs hébraïques),
     isopséphie grecque (translittération, 8 variantes), rang grec (alpha = 1),
     hébreu consonantique (variantes) ; quatre lectures en cap
     (nord horaire, nord antihoraire, est antihoraire = convention mathématique,
     rapporteur lu depuis l'autre bord = 180 - v).
  B. une lettre placée sur un cercle ou un rapporteur : alphabets 23, 24, 26 et grec 24 ;
     cercle 360° ou rapporteur 180° ; graduation au bord du secteur (k), au bord
     précédent (k - 1), au centre (k - 1/2), rapporteur à N - 1 intervalles (A à 0°,
     dernière lettre à 180°) ; lettre initiale ou dernière lettre du nom ;
     sens horaire ou antihoraire.
  C. la gématrie des groupes de 1 à 4 mots du texte de l'énigme 11 (et du parchemin),
     sous les quatre lectures de cap, comparée à un texte mélangé.
  D. les « troisième et onzième » (E12) : lettres 3 et 11 placées sur un cercle,
     comparées aux azimuts déjà calculés depuis la tour (A35).

Cibles : cap géodésique 64,97° (tour d'Avalon) / 65,00° (château Bayard), tolérance
± 0,2° ; cap « écran » Mercator 67,41°, tolérance ± 0,3° (A30).
"""
import itertools
import json
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict

random.seed(63)

GEO, GEO_TOL = 64.97, 0.20      # Saint-Palais -> tour d'Avalon (Bayard 64,995)
SCR, SCR_TOL = 67.41, 0.30      # segment droit sur l'écran MyMaps (Web Mercator)


def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.upper().replace("Œ", "OE").replace("Æ", "AE")
    return "".join(c for c in s if "A" <= c <= "Z")


def angdiff(a, b):
    d = (a - b) % 360.0
    return min(d, 360.0 - d)


def hit(bearing):
    """Renvoie 'geo', 'ecran' ou None."""
    if angdiff(bearing, GEO) <= GEO_TOL:
        return "geo"
    if angdiff(bearing, SCR) <= SCR_TOL:
        return "ecran"
    return None


# ------------------------------------------------------------------ alphabets
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A24 = "ABCDEFGHIKLMNOPQRSTVWXYZ"   # I = J, U = V (alphabet élisabéthain, avec W)
A23 = "ABCDEFGHIKLMNOPQRSTVXYZ"    # latin classique
GR = "αβγδεζηθικλμνξοπρστυφχψω"
GR_NUM = dict(zip(GR, [1, 2, 3, 4, 5, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 100,
                       200, 300, 400, 500, 600, 700, 800]))
GR_RANK = {c: i + 1 for i, c in enumerate(GR)}
# Table latine d'Agrippa (De occulta philosophia II, 20), calquée sur l'hébreu
AGRIPPA = dict(A=1, B=2, C=3, D=4, E=5, F=6, G=7, H=8, I=9, K=10, L=20, M=30, N=40,
               O=50, P=60, Q=70, R=80, S=90, T=100, U=200, X=300, Y=400, Z=500,
               J=600, V=700, W=900)


def rank_val(word, alpha):
    w = word
    if alpha is not A26:
        w = w.replace("J", "I").replace("U", "V")
        if alpha is A23:
            w = w.replace("W", "VV")
    return sum(alpha.index(c) + 1 for c in w)


def rev26(word):
    return sum(26 - A26.index(c) for c in word)


def agrippa(word):
    return sum(AGRIPPA[c] for c in word)


def to_greek(word, long_vowels=False, c_sigma=False, h_eta=False):
    """Translittération latin -> grec, à une variante près."""
    w = word
    rep = [("PH", "φ"), ("TH", "θ"), ("CH", "χ"), ("PS", "ψ"), ("QU", "κ"), ("OU", "ου")]
    for a, b in rep:
        w = w.replace(a, b)
    m = {"A": "α", "B": "β", "C": "σ" if c_sigma else "κ", "D": "δ",
         "E": "η" if long_vowels else "ε", "F": "φ", "G": "γ", "H": "η" if h_eta else "",
         "I": "ι", "J": "ι", "K": "κ", "L": "λ", "M": "μ", "N": "ν",
         "O": "ω" if long_vowels else "ο", "P": "π", "Q": "κ", "R": "ρ", "S": "σ",
         "T": "τ", "U": "υ", "V": "β", "W": "ου", "X": "ξ", "Y": "υ", "Z": "ζ"}
    return "".join(m.get(c, c) for c in w)


def greek_variants(word):
    out = set()
    for lv, cs, he in itertools.product([False, True], repeat=3):
        out.add(to_greek(word, lv, cs, he))
    return sorted(out)


HEB = {"B": [2], "G": [3], "D": [4], "H": [5], "V": [6], "W": [6], "Z": [7], "T": [9, 400],
       "Y": [10], "I": [10], "J": [10], "K": [20], "C": [20, 100], "L": [30], "M": [40],
       "N": [50], "S": [60, 300], "F": [80], "P": [80], "Q": [100], "R": [200], "X": [80],
       "O": [6], "U": [6]}


def hebrew_values(word):
    """Hébreu consonantique : A et E muets sauf A initial (aleph = 1) ;
    I, Y, J = yod ; O, U, V, W = vav ; T = tet ou tav ; S = samekh ou shin ;
    C = kaf ou qof. Renvoie l'ensemble des valeurs possibles."""
    w = word.replace("CH", "Ḥ").replace("SH", "Š").replace("TS", "Ṣ")
    choices = []
    for i, c in enumerate(w):
        if c in "AE":
            choices.append([1] if (i == 0 and c == "A") else [0])
        elif c == "Ḥ":
            choices.append([8])
        elif c == "Š":
            choices.append([300])
        elif c == "Ṣ":
            choices.append([90])
        else:
            choices.append(HEB.get(c, [0]))
    vals = set()
    for combo in itertools.product(*choices):
        vals.add(sum(combo))
        if len(vals) > 64:
            break
    return sorted(vals)


ROMAN = dict(I=1, V=5, X=10, L=50, C=100, D=500, M=1000)


def value_sets(word):
    """Famille A : dictionnaire clé -> liste de valeurs (plusieurs si variantes)."""
    g = greek_variants(word)
    return {
        "latin26 (A=1, clé E5)": [rank_val(word, A26)],
        "latin24": [rank_val(word, A24)],
        "latin23": [rank_val(word, A23)],
        "inverse Z=1 (contrôle)": [rev26(word)],
        "Agrippa (latin-hébreu)": [agrippa(word)],
        "isopséphie grecque": sorted({sum(GR_NUM.get(c, 0) for c in v) for v in g}),
        "rang grec (α=1, clé E11)": sorted({sum(GR_RANK.get(c, 0) for c in v) for v in g}),
        "hébreu consonantique": hebrew_values(word),
        "chronogramme (I V X L C D M)": [sum(ROMAN.get(c, 0) for c in word.replace("U", "V").replace("J", "I"))],
    }


READINGS = {
    "nord horaire (v)": lambda v: v % 360,
    "nord antihoraire (360-v)": lambda v: (-v) % 360,
    "est antihoraire (90-v)": lambda v: (90 - v) % 360,
    "rapporteur inversé (180-v)": lambda v: (180 - v) % 360,
}

# ------------------------------------------------------------------ candidats
PREMIERS = {   # désignés d'avance : les cinq lectures défendues dans 00 / A38 / A42
    "Ogier": ["OGIER", "HOGIER"],
    "Lancelot": ["LANCELOT"],
    "Bayard": ["BAYARD"],
    "Roland": ["ROLAND", "ROLANT"],
    "Hector": ["HECTOR"],
    "« dernier chevalier »": ["DERNIERCHEVALIER", "LEDERNIERCHEVALIER"],
}
AUTRES = {
    "Ogier le Danois": ["OGIERLEDANOIS"], "Lancelot du Lac": ["LANCELOTDULAC"],
    "Perceval": ["PERCEVAL", "PARZIVAL", "PARSIFAL", "PERCEVALLEGALLOIS"],
    "Mordred": ["MORDRED", "MORDRET"], "Galaad": ["GALAAD", "GALAHAD"],
    "Bédivère": ["BEDIVERE", "BEDOIER", "BEDUIER"], "Girflet": ["GIRFLET", "GRIFLET"],
    "Hector de Mares": ["HECTORDEMARES", "ECTOR", "ECTORDEMARIS"],
    "La Hire": ["LAHIRE", "ETIENNEDEVIGNOLLES"],
    "Bayard (noms)": ["PIERRETERRAIL", "TERRAIL", "CHEVALIERBAYARD", "PIERREDUTERRAIL"],
    "Lohengrin": ["LOHENGRIN"], "Arthur": ["ARTHUR"], "Gauvain": ["GAUVAIN"],
    "Bohort": ["BOHORT"], "Du Guesclin": ["DUGUESCLIN"],
    "Maximilien (« der letzte Ritter »)": ["MAXIMILIEN", "MAXIMILIAN"],
    "Joinville": ["JOINVILLE"], "Crillon": ["CRILLON"],
    "mots": ["CHEVALIER", "DERNIER", "VALET", "CAVALIER", "LASTKNIGHT", "ULTIMUSEQUES",
             "DERLETZTERITTER", "ANGLE", "LANGLEDUDERNIERCHEVALIER"],
}
WINCH = ["GALAHALLT", "LAUNCELOTDEULAKE", "GAUEN", "PCYVALE", "LYONELL",
         "TRYSTRAMDELYENS", "GARETHE", "BEDWERE", "BLUBRYS", "LACOTEMALETAYLE",
         "LUCANE", "PLOMYD", "LAMORAK", "BORSDEGANYS", "SAFER", "PELLEUS", "KAY",
         "ECTORDEMARYS", "DAGONET", "DEGORE", "BRUMEAR", "LYBYUSDYSCONYUS",
         "ALYNORE", "MORDREDE"]
WINCH_FR = ["GALAAD", "LANCELOT", "GAUVAIN", "PERCEVAL", "LIONEL", "TRISTAN", "GARETH",
            "BEDIVERE", "BLIOBERIS", "LACOTEMALE", "LUCAN", "PALAMEDE", "LAMORAT",
            "BOHORT", "SAFIR", "PELLEAS", "KEU", "HECTOR", "DAGONET", "DEGARE",
            "BRUMANT", "GUINGLAIN", "ALYNORE", "MORDRED"]
AUTRES["Winchester (graphie de la table)"] = WINCH
AUTRES["Winchester (graphie française)"] = WINCH_FR


# ------------------------------------------------------------------ famille A
def famille_A(lex_by_len, n_draw):
    rows, trials, hits, expected = [], 0, [], 0.0
    # probabilité de hasard par (clé, lecture, longueur) : mots français de même longueur
    cache = {}

    def p_hit(key, reading, L):
        k = (key, reading, L)
        if k not in cache:
            pool = lex_by_len.get(L) or lex_by_len[max(lex_by_len)]
            sample = random.sample(pool, min(n_draw, len(pool)))
            c = 0
            for w in sample:
                vs = value_sets(w)[key]
                if any(hit(READINGS[reading](v)) for v in vs):
                    c += 1
            cache[k] = c / len(sample)
        return cache[k]

    groups = [("premier", PREMIERS), ("autre", AUTRES)]
    seen = set()
    for status, dic in groups:
        for label, words in dic.items():
            for w in words:
                if w in seen:
                    continue
                seen.add(w)
                vs = value_sets(w)
                for key, vals in vs.items():
                    for reading, f in READINGS.items():
                        trials += 1
                        p = p_hit(key, reading, len(w))
                        expected += p
                        h = [(v, round(f(v), 2), hit(f(v))) for v in vals if hit(f(v))]
                        if h:
                            hits.append((status, label, w, key, reading, h, p))
                rows.append((status, label, w, vs))
    return rows, trials, hits, expected


# ------------------------------------------------------------------ famille B
ALPHAS = {"latin26": A26, "latin24": A24, "latin23": A23, "grec24": GR}


def circle_angles(k, N):
    return {
        "cercle, bord k·360/N": k * 360 / N,
        "cercle, bord (k-1)·360/N": (k - 1) * 360 / N,
        "cercle, centre (k-½)·360/N": (k - 0.5) * 360 / N,
        "rapporteur, k·180/N": k * 180 / N,
        "rapporteur, (k-1)·180/(N-1)": (k - 1) * 180 / (N - 1),
        "rapporteur, centre (k-½)·180/N": (k - 0.5) * 180 / N,
    }


def famille_B():
    """Pour chaque (alphabet, graduation, sens), quelles lettres tombent sur une cible ?"""
    table = []
    for an, alpha in ALPHAS.items():
        N = len(alpha)
        for k, letter in enumerate(alpha, start=1):
            for conv, a in circle_angles(k, N).items():
                for sens, b in (("horaire", a % 360), ("antihoraire", (-a) % 360)):
                    h = hit(b)
                    if h:
                        table.append((an, conv, sens, letter, k, round(b, 2), h))
    n_conv = len(ALPHAS) * 6 * 2
    return table, n_conv


def letter_rank(c, an):
    alpha = ALPHAS[an]
    if an == "grec24":
        return None
    c = c if an == "latin26" else c.replace("J", "I").replace("U", "V")
    if an == "latin23" and c == "W":
        c = "V"
    return alpha.index(c) + 1


def famille_B_candidats(table):
    """Initiales et dernières lettres des candidats désignés d'avance qui touchent."""
    hitset = defaultdict(set)
    for an, conv, sens, letter, k, b, h in table:
        hitset[(an, conv, sens)].add(k)
    out = []
    names = {lab: ws for lab, ws in PREMIERS.items()}
    n_tests = 0
    p_sum = 0.0
    for lab, ws in names.items():
        for w in ws:
            for pos, c in (("initiale", w[0]), ("dernière lettre", w[-1])):
                for an in ALPHAS:
                    N = len(ALPHAS[an])
                    if an == "grec24":
                        g = to_greek(w)
                        g = g if pos == "initiale" else g
                        cc = g[0] if pos == "initiale" else g[-1]
                        k = GR_RANK.get(cc)
                    else:
                        k = letter_rank(c, an)
                    if k is None:
                        continue
                    for conv in circle_angles(1, N):
                        for sens in ("horaire", "antihoraire"):
                            n_tests += 1
                            hs = hitset.get((an, conv, sens), set())
                            p_sum += len(hs) / N
                            if k in hs:
                                out.append((lab, w, pos, an, conv, sens, k))
    return out, n_tests, p_sum


# ------------------------------------------------------------------ famille C
E11 = ("La Table Ronde n'est plus. Il est temps de suivre l'angle du dernier chevalier, "
       "et de jeter l'ancre, depuis Montsalvage, en laissant le palais s'éloigner à "
       "l'horizon. Monte à bord de la barque, parcours la même distance, fois très "
       "parfaitement, et prépare l'obole pour ton ultime traversée.")


def words_of(text):
    raw = re.split(r"[\s'’]+", text)
    return [norm(w) for w in raw if norm(w)]


def famille_C(n_shuffle):
    ws = words_of(E11)
    keys = ["latin26 (A=1, clé E5)", "rang grec (α=1, clé E11)", "isopséphie grecque",
            "Agrippa (latin-hébreu)"]

    def scan(seq):
        found = []
        for i in range(len(seq)):
            for L in range(1, 5):
                if i + L > len(seq):
                    break
                grp = "".join(seq[i:i + L])
                vs = value_sets(grp)
                for key in keys:
                    for reading, f in READINGS.items():
                        for v in vs[key]:
                            if hit(f(v)):
                                found.append((" ".join(seq[i:i + L]), key, reading, v))
                                break
        return found

    obs = scan(ws)
    # hasard : lettres du texte redistribuées au hasard dans des mots de même longueur
    letters = list("".join(ws))
    lens = [len(w) for w in ws]
    counts = []
    for _ in range(n_shuffle):
        random.shuffle(letters)
        seq, pos = [], 0
        for L in lens:
            seq.append("".join(letters[pos:pos + L]))
            pos += L
        counts.append(len(scan(seq)))
    return obs, counts


# ------------------------------------------------------------------ famille D
def famille_D():
    """Lettres 3 et 11 sur un cercle / une horloge, comparées aux azimuts depuis la tour."""
    cibles = {"K1 (carrefour retenu, A35)": 126.8, "rayon de tierce (A35)": 125.5,
              "rayon de la onzième heure (A35)": 259.2, "K3": 65.7,
              "château Bayard depuis la tour": 236.4}
    out = []
    for an, alpha in ALPHAS.items():
        N = len(alpha)
        for k in (3, 11):
            for conv, a in circle_angles(k, N).items():
                for sens, b in (("horaire", a % 360), ("antihoraire", (-a) % 360)):
                    best = min(cibles.items(), key=lambda kv: angdiff(b, kv[1]))
                    out.append((an, k, alpha[k - 1], conv, sens, round(b, 1),
                                best[0], round(angdiff(b, best[1]), 1)))
    # horloges
    for nom, n in (("horloge 12 h", 12), ("horloge 24 h", 24)):
        for k in (3, 11):
            b = k * 360 / n
            best = min(cibles.items(), key=lambda kv: angdiff(b, kv[1]))
            out.append((nom, k, "-", "k·360/n", "horaire", round(b, 1), best[0],
                        round(angdiff(b, best[1]), 1)))
    return out, cibles


# ------------------------------------------------------------------ principal
def main():
    lex = json.load(open(sys.argv[1]))
    n_draw = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    lex_by_len = defaultdict(list)
    for w in lex:
        n = norm(w)
        if 3 <= len(n) <= 24:
            lex_by_len[len(n)].append(n)

    print("=" * 78)
    print("FAMILLE A — valeur numérique des noms")
    rows, trials, hits, expected = famille_A(lex_by_len, n_draw)
    print("\nValeurs des candidats désignés d'avance :")
    for status, label, w, vs in rows:
        if status != "premier":
            continue
        print(f"  {label:24s} {w:20s} " + " | ".join(
            f"{k.split(' ')[0]}={'/'.join(map(str, v[:4]))}{'…' if len(v) > 4 else ''}"
            for k, v in vs.items()))
    print(f"\nEssais (nom × clé × lecture) : {trials} ; touches attendues par hasard : "
          f"{expected:.1f} ; observées : {len(hits)}")
    prem = [h for h in hits if h[0] == "premier"]
    trials_p = sum(1 for r in rows if r[0] == "premier") * 9 * 4
    exp_p = 0.0
    print(f"\nTouches sur les candidats désignés d'avance ({trials_p} essais) :")
    for h in prem:
        print("  ", h[1], h[2], "|", h[3], "|", h[4], "|", h[5], f"| p_essai={h[6]:.3f}")
    print("\nToutes les touches (autres candidats) :")
    for h in hits:
        if h[0] != "premier":
            print("  ", h[1], h[2], "|", h[3], "|", h[4], "|", h[5], f"| p={h[6]:.3f}")
    # attendu sur les seuls candidats désignés d'avance
    exp_p, n_p, exp_p1, n_p1 = 0.0, 0, 0.0, 0
    pool = {}
    for status, label, w, vs in rows:
        if status != "premier":
            continue
        L = len(w)
        if L not in pool:
            pool[L] = random.sample(lex_by_len[L], min(n_draw, len(lex_by_len[L])))
        for key in vs:
            for reading, f in READINGS.items():
                c = sum(1 for x in pool[L]
                        if any(hit(f(v)) for v in value_sets(x)[key]))
                exp_p += c / len(pool[L]); n_p += 1
                if key.startswith(("latin26", "rang grec")) and reading.startswith("nord horaire"):
                    exp_p1 += c / len(pool[L]); n_p1 += 1
    print(f"\nCandidats désignés d'avance : {n_p} essais, {exp_p:.2f} touches attendues, "
          f"{len(prem)} observée(s)")
    print(f"  dont clés E5/E11 en lecture directe : {n_p1} essais, {exp_p1:.2f} attendues, "
          f"{sum(1 for h in prem if h[3].startswith(('latin26','rang grec')) and h[4].startswith('nord horaire'))} observée(s)")
    print("\nValeurs de quelques expressions :")
    for w in ["CHEVALIER", "DERNIER", "VALET", "CAVALIER", "ULTIMUSEQUES", "LASTKNIGHT",
              "DERLETZTERITTER", "MAXIMILIEN", "ECTOR", "AVALON", "ADONAI"]:
        print("  ", w, {k.split(' ')[0]: v[:4] for k, v in value_sets(w).items()})
    gr = {"ἔσχατος (eschatos)": "εσχατος", "ἔσχατος ἱππεύς": "εσχατοσιππευσ",
          "Ἕκτωρ (Hector)": "εκτωρ", "Ὀγιέρ": "ογιερ"}
    for lab, g in gr.items():
        g = g.replace("ς", "σ")
        print("  ", lab, "isopséphie", sum(GR_NUM.get(c, 0) for c in g),
              "rang", sum(GR_RANK.get(c, 0) for c in g))
    print("   hébreu אדני (Adonaï) = 1 + 4 + 50 + 10 =", 1 + 4 + 50 + 10)
    print("\nTaux de hasard par clé (mots français de 6 lettres, lecture directe) :")
    pool6 = random.sample(lex_by_len[6], min(n_draw, len(lex_by_len[6])))
    for key in value_sets("A"):
        c = sum(1 for w in pool6 if any(hit(v % 360) for v in value_sets(w)[key]))
        print(f"  {key:30s} {100 * c / len(pool6):5.2f} %")

    print("=" * 78)
    print("FAMILLE B — une lettre placée sur un cercle ou un rapporteur")
    table, n_conv = famille_B()
    print(f"{n_conv} graduations (4 alphabets × 6 placements × 2 sens) ; lettres qui touchent :")
    for t in table:
        print("  ", t)
    cand, n_tests, p_sum = famille_B_candidats(table)
    print(f"\nCandidats désignés d'avance (initiale ou dernière lettre) : {n_tests} essais, "
          f"{p_sum:.1f} touches attendues, {len(cand)} observées")
    for c in cand:
        print("  ", c)

    print("=" * 78)
    print("FAMILLE C — gématrie des groupes de mots du texte d'E11 (cibles, 4 lectures)")
    obs, counts = famille_C(300)
    for o in obs:
        print("  ", o)
    m = sum(counts) / len(counts)
    pge = sum(1 for c in counts if c >= len(obs)) / len(counts)
    print(f"Observé {len(obs)} ; texte mélangé : moyenne {m:.1f}, P(≥ observé) = {pge:.2f}")

    print("=" * 78)
    print("FAMILLE D — troisième et onzième (E12) placés sur un cercle")
    out, cibles = famille_D()
    best = sorted(out, key=lambda r: r[-1])[:12]
    for r in best:
        print("  ", r)
    print(f"  ({len(out)} placements ; écart médian à la cible la plus proche : "
          f"{sorted(r[-1] for r in out)[len(out) // 2]}°)")


if __name__ == "__main__":
    main()
