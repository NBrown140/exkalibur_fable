#!/usr/bin/env python3
"""A58 — Conversions nombres <-> lettres appliquées aux nombres de la chasse Exkalibur.

Usage :
    python3 -I A58_conversions.py <fr_words.json> <communes.json> [n_tirages]

fr_words.json : liste de mots français (dépôt public words/an-array-of-french-words)
communes.json : communes françaises (geo.api.gouv.fr), champ "nom"
Le dictionnaire anglais du système (/usr/share/dict/words) est lu s'il existe.

Le script :
  1. définit 10 clés « nombre -> lettre » (rang latin 26/24/23, alphabet inversé, grec,
     décimales de π, chiffres romains, clé du Pater (E6), clé du carré SATOR (E3),
     clé de la Table de Winchester (E5)) ;
  2. les applique à 36 jeux de nombres de la chasse ;
  3. cherche si le multiensemble de lettres obtenu est l'anagramme exacte d'un nom
     de la liste ciblée, d'un mot français, d'une commune ou d'un mot anglais ;
  4. calcule, par tirages aléatoires de nombres comparables, la probabilité d'un tel
     succès par hasard (même clé, même taille, même plage) ;
  5. fait le chemin inverse (lettres -> nombre, « gématrie » A = 1) pour des paires
     nombre/mots fixées d'avance, avec un taux de hasard par mots tirés au hasard.
"""
import itertools
import json
import os
import random
import sys
import unicodedata
from collections import Counter

random.seed(58)

# ---------------------------------------------------------------- outils

def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.upper().replace("Œ", "OE").replace("Æ", "AE")
    return "".join(c for c in s if "A" <= c <= "Z")


def key_of(letters):
    return "".join(sorted(letters))


PI_DEC = ("14159265358979323846264338327950288419716939937510"
          "58209749445923078164062862089986280348253421170679")

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A24 = "ABCDEFGHIKLMNOPQRSTVWXYZ"   # alphabet élisabéthain : I=J, U=V, avec W
A23 = "ABCDEFGHIKLMNOPQRSTVXYZ"    # latin classique : I=J, U=V, sans W
GREEK = ["alpha", "beta", "gamma", "delta", "epsilon", "zeta", "eta", "theta",
         "iota", "kappa", "lambda", "mu", "nu", "xi", "omicron", "pi", "rho",
         "sigma", "tau", "upsilon", "phi", "chi", "psi", "omega"]
GREEK_TR = "ABGDEZETIKLMNXOPRSTUFCSO"  # translittération à une lettre (approchée)
PATER = "PATERNOSTERQUIESINCAELIS"     # clé d'E6 (24 lettres)
SATOR = "SATORAREPOTENETOPERAROTAS"    # carré de l'enluminure 3 (25 lettres)
WINCH = ["galahallt", "launcelot deulake", "gauen", "pcyvale", "lyonell",
         "trystram delyens", "garethe", "bedwere", "blubrys", "lacotemale tayle",
         "lucane", "plomyd", "lamorak", "bors de ganys", "safer", "pelleus", "kay",
         "ectorde marys", "dagonet", "degore", "brumear", "lybyus dysconyus",
         "alynore", "mordrede"]          # clé d'E5 (Galaad = 1, sens horaire)


def roman(n):
    vals = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
            (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out


def k_rank(alpha):
    return lambda n: alpha[n - 1] if 1 <= n <= len(alpha) else None


KEYS = {
    "rang latin 26 (A=1, clé d'E5)": k_rank(A26),
    "rang latin 24 (I=J, U=V)": k_rank(A24),
    "rang latin 23 (classique)": k_rank(A23),
    "alphabet inversé (Z=1)": k_rank(A26[::-1]),
    "rang grec (alpha=1)": k_rank(GREEK_TR),
    "décimale de π n° n, puis A=1": lambda n: (A26[int(PI_DEC[n - 1]) - 1]
                                           if 1 <= n <= len(PI_DEC) and PI_DEC[n - 1] != "0"
                                           else None),
    "chiffres romains (I V X L C D M)": lambda n: roman(n) if n >= 1 else None,
    "n-ième lettre du Pater (clé d'E6)": k_rank(PATER),
    "n-ième lettre du carré SATOR": k_rank(SATOR),
    "initiale du chevalier n de Winchester": lambda n: (WINCH[n - 1][0].upper()
                                                         if 1 <= n <= 24 else None),
}


def convert(nums, key):
    f = KEYS[key]
    out = []
    for n in nums:
        r = f(n)
        if r is None:
            return None
        out.append(r)
    return "".join(out)


# ---------------------------------------------------------------- lexiques

CIBLES_TXT = """
AVALON AVALLON CARNAC STANENGES STONEHENGE CLAIRVAUX CLUNY CITEAUX CLERMONT CHARTRES
CHARTREUSE PAYNS LINCOLN TROYES TINTAGEL LONDRES LONDON TROIANOVA WINCHESTER WESTMINSTER
THORNEY SILCHESTER BATTLE HASTINGS SENLAC PARIS CITE RENNES LORIENT CAMORS LEON MONTSEGUR
VALENCE URQUHART ARRAN MACHRIE FINGAL EILEANDONAN SCOTLAND ECOSSE MONTSALVAGE MONTSALVAT
PALAIS SAINTPALAIS NAVARRE PONTCHARRA BAYARD MAXIMIN GRESIVAUDAN ISERE REBOUCHET PERRIERE
MERLIN BREDA GRENOBLE CHAMBERY PATMOS JERUSALEM ROMA AMOR TROIE CHALONS MEAUX GLASTONBURY
CAMLANN CAMELOT CORBENIC BROCELIANDE CARDUEL CAERLEON RONCEVAUX IONA ATHENES ARTHUR ARTUS
LANCELOT GALAAD GALAHAD PERCEVAL GAUVAIN GAWAIN TRISTAN YSEULT GUENIEVRE MORDRED MORGANE
VIVIANE KEU KAY BEDIVERE LUCAN BOHORT BORS HECTOR OGIER LAHIRE ROLAND OLIVIER TURPIN
CHARLEMAGNE TERRAIL BOURBON HUGUES BERNARD URBAIN TIBERE JUDAS PIERRE PETRUS JEAN LUC MARC
JOSEPH PILATE AUGUSTE CESAR ARCHIMEDE PENDRAGON UTHER IGRAINE GORLOIS PELLES LAMORAK
DAGONET YVAIN EREC GARETH LIONEL NIMUE ELAINE PARZIVAL COLOMBA GRAAL GRAIL EXCALIBUR
EXKALIBUR EPEE COUPE CALICE CALIX PATENE PATENA LANCE TABLE RONDE ROCHER ROCHE SOUCHE
CLAIRIERE RUISSEAU CASCADE ETOILE SOLEIL LUNE CROIX CRUX ROSE AIGLE LION DRAGON OBOLE
BARQUE ANCRE TOUR REMPART CHEMIN COFFRE TRESOR ORIENT NORD SUD EST OUEST LEVANT COUCHANT
AURORE MATIN AUBE HEURE TIERCE SEXTE NONE VEPRES LAUDES PRIME COMPLIES EQUINOXE PAQUES
DIMANCHE LUNDI SAMEDI AMEN PATER NOSTER PAX LUX REX LEX DEUS DIEU CHRIST ALPHA OMEGA PI PHI
TAU SATOR AREPO TENET OPERA ROTAS VALET CAVALIER DAME ROI AS TREFLE PIQUE CARREAU COEUR TAROT
APOCALYPSE EVANGILE BIBLE PSAUME CENE VIGNE OUVRIER STADE MILLE LIEUE PAS PIED COUDEE
"""
CIBLES = sorted(set(CIBLES_TXT.split()))


def load_lex(fr_path, com_path):
    fr = json.load(open(fr_path, encoding="utf-8"))
    com = json.load(open(com_path, encoding="utf-8"))
    lex = {"cible": {}, "fr": {}, "commune": {}, "en": {}}
    for w in CIBLES:
        lex["cible"].setdefault(key_of(w), set()).add(w)
    for w in fr:
        n = norm(w)
        if len(n) >= 4:
            lex["fr"].setdefault(key_of(n), set()).add(n)
    for c in com:
        nom = c["nom"]
        whole = norm(nom)
        if len(whole) >= 4:
            lex["commune"].setdefault(key_of(whole), set()).add(nom)
        for part in nom.replace("'", "-").replace(" ", "-").split("-"):
            p = norm(part)
            if len(p) >= 5:
                lex["commune"].setdefault(key_of(p), set()).add(nom)
    if os.path.exists("/usr/share/dict/words"):
        for w in open("/usr/share/dict/words", encoding="utf-8", errors="ignore"):
            n = norm(w.strip())
            if len(n) >= 4 and w[:1].islower():
                lex["en"].setdefault(key_of(n), set()).add(n)
    return lex


def hits(letters, lex, minlen=4):
    if letters is None or len(letters) < minlen:
        return {}
    k = key_of(letters)
    return {name: sorted(d[k])[:6] for name, d in lex.items() if k in d}


# ---------------------------------------------------------------- jeux de nombres
# (nom, nombres, générateur du tirage nul)

def g_distinct(k, lo, hi):
    return lambda: random.sample(range(lo, hi + 1), k)


def g_repeat(k, lo, hi):
    return lambda: [random.randint(lo, hi) for _ in range(k)]


SETS = [
    ("E11 pierres 1, 3, 5, ? = 11 (Machrie Moor)", [1, 3, 5, 11], g_distinct(4, 1, 12)),
    ("E11 pierres 1, 3, 5, ? = 2", [1, 3, 5, 2], g_distinct(4, 1, 12)),
    ("E11 pierres 1, 3, 5, ? = 7", [1, 3, 5, 7], g_distinct(4, 1, 12)),
    ("E11 pierres 1, 3, 5, ? = 8", [1, 3, 5, 8], g_distinct(4, 1, 12)),
    ("E11 pierres 1, 3, 5, ? = 9", [1, 3, 5, 9], g_distinct(4, 1, 12)),
    ("E11 pierres 1, 3, 5 seules", [1, 3, 5], g_distinct(3, 1, 12)),
    ("Livres I, II, II, III, VI, X (A24)", [1, 2, 2, 3, 6, 10], g_repeat(6, 1, 12)),
    ("Livres I, II, XII, III, VI, X", [1, 2, 12, 3, 6, 10], g_repeat(6, 1, 12)),
    ("Livres I, II, VIII, III, VI, X", [1, 2, 8, 3, 6, 10], g_repeat(6, 1, 12)),
    ("Livres I, II, II, III, VI (sans Judas)", [1, 2, 2, 3, 6], g_repeat(5, 1, 12)),
    ("Livres I, II, XII, III, VI (sans Judas)", [1, 2, 12, 3, 6], g_repeat(5, 1, 12)),
    ("Livres sûrs I, II, III, VI", [1, 2, 3, 6], g_repeat(4, 1, 12)),
    ("E12 troisième et onzième + 10 stades", [3, 11, 10], g_repeat(3, 1, 12)),
    ("E12 pas 10, 10, 8", [10, 10, 8], g_repeat(3, 1, 12)),
    ("E12 3, 11, 10, 10, 10, 8 (tous les nombres d'E12)", [3, 11, 10, 10, 10, 8], g_repeat(6, 1, 12)),
    ("E12 « par trois fois » + 3, 11", [3, 3, 11], g_repeat(3, 1, 12)),
    ("E10 10e père, 3 lettres", [10, 3], g_repeat(2, 1, 12)),
    ("E10 compte-les = 6 cercles + 10, 3", [6, 10, 3], g_repeat(3, 1, 12)),
    ("E8 18, 37 -> 18 et 3, 7", [18, 3, 7], g_repeat(3, 1, 26)),
    ("E8 666 (6, 6, 6)", [6, 6, 6], g_repeat(3, 1, 9)),
    ("E4 181 (1, 8, 1)", [1, 8, 1], g_repeat(3, 1, 9)),
    ("E4 181 (18, 1)", [18, 1], g_repeat(2, 1, 26)),
    ("E10 193,1 (19, 3, 1)", [19, 3, 1], g_repeat(3, 1, 26)),
    ("E10 193,1 (1, 9, 3, 1)", [1, 9, 3, 1], g_repeat(4, 1, 9)),
    ("E11 angle 65 (6, 5)", [6, 5], g_repeat(2, 1, 9)),
    ("E11 « 1F » (1, 6)", [1, 6], g_repeat(2, 1, 9)),
    ("E1 11 lieues + E5 24", [11, 24], g_repeat(2, 1, 24)),
    ("E6 jetons 5 et 10 + 7, 7, 10", [5, 10, 7, 7, 10], g_repeat(5, 1, 12)),
    ("E6 positions des 7 pions bleus", [1, 3, 4, 5, 9, 14, 21], g_distinct(7, 1, 24)),
    ("E6 positions des 7 pions bleus + jeton T (=20)", [1, 3, 4, 5, 9, 14, 21, 20], g_repeat(8, 1, 24)),
    ("E6 positions des 7 pions rouges", [2, 11, 13, 19, 20, 22, 23], g_distinct(7, 1, 24)),
    ("E6 positions des 10 cases vides", [6, 7, 8, 10, 12, 15, 16, 17, 18, 24], g_distinct(10, 1, 24)),
    ("E6 lettres bleues P T E R T I E -> rangs A=1", [16, 20, 5, 18, 20, 9, 5], g_repeat(7, 1, 26)),
    ("E6 lettres bleues + jeton T -> rangs A=1", [16, 20, 5, 18, 20, 9, 5, 20], g_repeat(8, 1, 26)),
    ("E11 lettres des pierres R R R R D C -> rangs A=1", [18, 18, 18, 18, 4, 3], g_repeat(6, 1, 26)),
    ("Chaînons d'or par groupe (A27, 14 groupes)", [2, 5, 2, 2, 2, 3, 2, 1, 2, 2, 3, 2, 2, 9], g_repeat(14, 1, 9)),
]


def mc_rate(gen, key, lex, n, lexnames):
    ok = tot = 0
    for _ in range(n):
        nums = gen()
        s = convert(nums, key)
        if s is None:
            continue
        tot += 1
        h = hits(s, lex)
        if any(name in h for name in lexnames):
            ok += 1
    return ok, tot


# ---------------------------------------------------------------- gématrie (lettres -> nombre)

def gem(word, alpha=A26):
    w = norm(word)
    if alpha is A26:
        return sum(A26.index(c) + 1 for c in w)
    t = {"J": "I", "U": "V"}
    tot = 0
    for c in w:
        c = t.get(c, c)
        if c not in alpha:
            return None
        tot += alpha.index(c) + 1
    return tot


# paires fixées AVANT calcul : nombre resté sans rôle -> mots « naturels » qu'il pourrait coder
PAIRES = {
    "65 (angle d'E11)": (65, ["AVALON", "BAYARD", "OGIER", "LANCELOT", "ROLAND", "LAHIRE",
                               "HECTOR", "PERCEVAL", "MORDRED", "ARTHUR", "TERRAIL",
                               "MONTSALVAGE", "SAINT PALAIS", "PALAIS", "GALAAD"]),
    "39 (maillons d'or)": (39, ["NAVARRE", "MONTSALVAGE", "SAINT PALAIS", "PALAIS", "GRAAL",
                                 "CHAINE", "CHAINES", "EMERAUDE", "OR", "GUEULES", "NAVARRA"]),
    "24 (chevaliers / intersections)": (24, ["TABLE", "RONDE", "PATER", "ARTHUR", "MORDRED",
                                             "GALAAD", "CHEVALIERS", "PREUX"]),
    "10 (stades / pas / père)": (10, ["STADE", "PAS", "CHALONS", "PERE"]),
    "8 (pas plein est)": (8, ["EST", "ORIENT", "EQUINOXE", "SOUCHE"]),
    "193 (distance d'E10)": (193, ["MACHRIE MOOR", "EILEAN DONAN", "FINGAL", "ARRAN"]),
    "6 (compte-les : cercles)": (6, ["CERCLES", "PIERRES", "AIEUX"]),
    "3 (troisième, E12)": (3, ["TIERCE", "TROISIEME"]),
}


def gem_null(lengths_words, target, by_len, n=4000):
    """Probabilité qu'au moins un mot tiré au hasard (mêmes longueurs) ait la somme cible."""
    ok = 0
    for _ in range(n):
        for L in lengths_words:
            pool = by_len.get(L) or by_len[min(by_len, key=lambda x: abs(x - L))]
            if gem(random.choice(pool)) == target:
                ok += 1
                break
    return ok / n


# ---------------------------------------------------------------- programme

def main():
    fr_path, com_path = sys.argv[1], sys.argv[2]
    ntir = int(sys.argv[3]) if len(sys.argv) > 3 else 3000
    lex = load_lex(fr_path, com_path)
    print(f"Lexiques : cible {len(CIBLES)}, fr {len(lex['fr'])} clés, communes "
          f"{len(lex['commune'])} clés, en {len(lex['en'])} clés\n")

    print("=" * 100)
    print("PARTIE 1 — nombres -> lettres, anagrammes et taux de hasard")
    print("=" * 100)
    resume = []
    n_essais = 0
    for name, nums, gen in SETS:
        print(f"\n## {name} : {nums}")
        for key in KEYS:
            s = convert(nums, key)
            if s is None:
                print(f"  {key:44s} : (hors clé)")
                continue
            if len(s) >= 4:
                n_essais += 1
            h = hits(s, lex)
            mark = ""
            if h:
                rate_c, tot_c = mc_rate(gen, key, lex, ntir, ["cible"])
                rate_a, tot_a = mc_rate(gen, key, lex, ntir, ["cible", "fr", "commune", "en"])
                pc = rate_c / tot_c if tot_c else float("nan")
                pa = rate_a / tot_a if tot_a else float("nan")
                mark = f"  -> {h}   [hasard : cible {pc:.3f}, tout lexique {pa:.3f}]"
                resume.append((name, key, s, h, round(pc, 3), round(pa, 3)))
            print(f"  {key:44s} : {s}{mark}")

    print("\n" + "=" * 100)
    print("RÉSUMÉ des succès d'anagramme (nom, clé, lettres, lexiques, p_cible, p_tout)")
    print("=" * 100)
    for r in resume:
        print(" | ".join(str(x) for x in r))
    n_cible = sum(1 for r in resume if "cible" in r[3])
    # espérance du nombre de succès « cible » sur TOUS les essais (pas seulement ceux qui ont réussi)
    esp_c = esp_a = 0.0
    for name, nums, gen in SETS:
        for key in KEYS:
            s0 = convert(nums, key)
            if s0 is None or len(s0) < 4:
                continue
            rc, tc = mc_rate(gen, key, lex, max(300, ntir // 4), ["cible"])
            ra, ta = mc_rate(gen, key, lex, max(300, ntir // 4), ["cible", "fr", "commune", "en"])
            esp_c += rc / tc if tc else 0
            esp_a += ra / ta if ta else 0
    print(f"Espérance sous le hasard, sur tous les essais : {esp_c:.2f} succès « cible », "
          f"{esp_a:.1f} succès « tout lexique »")
    print(f"\nEssais avec au moins 4 lettres : {n_essais} ; succès sur la liste ciblée : {n_cible} ; "
          f"succès sur un lexique quelconque : {len(resume)}")

    print("\n" + "=" * 100)
    print("PARTIE 2 — chemin inverse : gématrie A = 1 (somme des rangs)")
    print("=" * 100)
    fr = [norm(w) for w in json.load(open(fr_path, encoding="utf-8"))]
    fr = [w for w in fr if 2 <= len(w) <= 14]
    by_len = {}
    for w in fr:
        by_len.setdefault(len(w), []).append(w)
    total_hits = 0
    expected = 0.0
    for label, (target, words) in PAIRES.items():
        found = []
        for w in words:
            g26, g23, g24 = gem(w), gem(w, A23), gem(w, A24)
            tag = [lab for lab, g in (("26", g26), ("23", g23), ("24", g24)) if g == target]
            print(f"  {label:32s} {w:14s} A26={g26:4d}  A23={g23}  A24={g24}  "
                  f"{'<== ' + ','.join(tag) if tag else ''}")
            if "26" in tag:
                found.append(w)
        p = gem_null([len(norm(w)) for w in words], target, by_len)
        expected += p
        total_hits += bool(found)
        print(f"  -> succès (A26) : {found or 'aucun'} ; P(>= 1 succès avec {len(words)} mots "
              f"de mêmes longueurs tirés au hasard) = {p:.3f}\n")
    print(f"Nombres pour lesquels au moins un mot « naturel » tombe juste : {total_hits} / {len(PAIRES)} "
          f"(espérance sous le hasard : {expected:.2f})")
    # probabilité d'au moins autant de nombres touchés (approximation de Poisson-binomiale)
    ps = [gem_null([len(norm(w)) for w in ws], t, by_len, n=4000) for t, ws in PAIRES.values()]
    dist = [1.0]
    for p in ps:
        new = [0.0] * (len(dist) + 1)
        for k, q in enumerate(dist):
            new[k] += q * (1 - p)
            new[k + 1] += q * p
        dist = new
    print("Loi du nombre de nombres touchés sous le hasard :",
          ", ".join(f"P({k})={q:.3f}" for k, q in enumerate(dist[:5])))
    print(f"P(>= {total_hits}) = {sum(dist[total_hits:]):.3f}")

    print("\n" + "=" * 100)
    print("PARTIE 3 — vérifications ponctuelles")
    print("=" * 100)
    print("Rang 16 : grec =", GREEK[15], "; latin 26 =", A26[15], "; latin 24 =", A24[15],
          "; latin 23 =", A23[15])
    print("Rang 24 : grec =", GREEK[23], "; latin 26 =", A26[23])
    print("Rangs 3 et 11 : grec =", GREEK[2], GREEK[10], "; latin 26 =", A26[2], A26[10],
          "; latin 23 =", A23[2], A23[10])
    print("Décimales de π n° 1 à 14 :", PI_DEC[:14])
    print("Gématrie A26 de quelques mots :")
    for w in ["AVALON", "GRAAL", "ROLAND", "GARETHE", "DAGONET", "LIONEL", "BAYART", "KAY", "KEU",
              "OGIER", "HOGIER", "LANCELOT", "BAYARD", "AVALLON", "SAINT PALAIS", "MONTSALVAGE",
              "NAVARRE", "DERNIER CHEVALIER", "ULTIME TRAVERSEE", "TOUR DAVALON", "EXCALIBUR",
              "PATENA", "CARNAC", "CLAIRVAUX", "STANENGES", "GRAIL", "CALICE", "COUPE"]:
        print(f"   {w:20s} {gem(w)}")
    for L, t in ((6, 65), (5, 39), (4, 39)):
        pool = by_len[L]
        c = Counter(gem(w) for w in pool)
        print(f"Mots français de {L} lettres : {len(pool)} ; part dont la somme vaut {t} : "
              f"{c[t] / len(pool):.4f} ; somme la plus fréquente : {c.most_common(1)}")
    print("\nNombres romains formables avec D (ou CD) et C + sous-ensembles de {I, III, V, XI} :")
    parts = {"I": 1, "III": 3, "V": 5, "XI": 11}
    vals = set()
    for r in range(0, 5):
        for comb in itertools.combinations(parts, r):
            s = sum(parts[p] for p in comb)
            vals.add(600 + s)
            vals.add(400 + s)
    print("   ", sorted(vals))


if __name__ == "__main__":
    main()
