#!/usr/bin/env python3
"""A34 — tableau macro : séries des titres, des lettrines et cryptos légères du préambule.

Usage : python3 -I a34_tableau_macro.py   (stdlib uniquement)
Sortie : texte sur stdout (repris dans A34_tableau_macro_titres_lettrines_preambule.md).
"""
import itertools
import re
import unicodedata
from collections import Counter

# ----------------------------------------------------------------------------
# 1. Données : une ligne par énigme (ordre du parchemin des textes)
# ----------------------------------------------------------------------------
TITRES = [
    (1, "In principio", "Jn 1,1 (et Gn 1,1)", "Jean"),
    (2, "Terra incognita", "formule cartographique", "—"),
    (3, "Ecce homo", "Jn 19,5 (Pilate)", "Jean"),
    (4, "Rex dei gratia", "formule de chancellerie royale", "—"),
    (5, "Lux in tenebris", "Jn 1,5 (lux in tenebris lucet)", "Jean"),
    (6, "Libera nos a malo", "Mt 6,13 (Pater noster)", "Matthieu"),
    (7, "Sub rosa", "locution latine (secret)", "—"),
    (8, "Ultima cena", "la Cène (Jn 13 ; Mt 26 ; Lc 22)", "—"),
    (9, "Noli me tangere", "Jn 20,17", "Jean"),
    (10, "Omnia vincit amor", "Virgile, Bucoliques X, 69", "Virgile"),
    (11, "Consummatum est", "Jn 19,30", "Jean"),
    (12, "Ad vitam aeternam", "Ac 13,48 ; Jn 'in vitam aeternam' (4,14 ; 6,27 ; 12,25) ; liturgie", "Jean (sens)"),
]

# Lettrines : lettre, émail (relevé A8 + vérification A34 sur photos), image
LETTRINES = [
    (0, "A", "or (fond sinople)", "— (préambule)"),
    (1, "I", "gueules", "Dame blonde à l'épée (Dame du Lac)"),
    (2, "T", "sinople", "Guerrier casqué, panache rouge"),
    (3, "E", "argent", "Château en ruine"),
    (4, "R", "argent", "Jeune roi couronné"),
    (5, "L", "or", "Menhirs"),
    (6, "L", "argent", "Vieille femme voilée à l'épée"),
    (7, "S", "sinople", "Rose rouge"),
    (8, "U", "gueules", "Dragon vert"),
    (9, "N", "pourpre/azur (bleu royal → violet)", "Labyrinthe circulaire"),
    (10, "O", "sable", "Femme couronnée, ciel étoilé"),
    (11, "C", "sable", "Tour-château à long rempart (Montsalvage)"),
    (12, "A", "arc-en-ciel (tous)", "Colonnade et calice"),
]

EMAIL_PLANETE_JOUR = {
    "or": ("Soleil", "dimanche"),
    "argent": ("Lune", "lundi"),
    "gueules": ("Mars", "mardi"),
    "pourpre": ("Mercure", "mercredi"),
    "azur": ("Jupiter", "jeudi"),
    "sinople": ("Vénus", "vendredi"),
    "sable": ("Saturne", "samedi"),
}

PREAMBULE_LIGNES = [
    "Amis aventuriers,",
    "Que j'ai aimé voir le soleil mourir à l'horizon ! Le pleurer,",
    "chaque soir, et me lever dans l'espoir de le voir renaître. Quand",
    "l'aube arrive, la devinant sous les hêtres, lui murmurer. Elle",
    "nous invite, et je ne connais pas plus grand bonheur au monde",
    "que de sentir tous les matins le miracle de l'univers s'accomplir",
    "sous nos yeux. J'ai tant appris des fées et des mystères des",
    "bois. Je sais qu'il reviendra, et le merveilleux pourra fleurir",
    "à nouveau, sous l'astre immortel qui réveille les fleurs, la lune",
    "qui berce la mer, et les chants d'oiseaux qui narguent les",
    "hommes.",
    "Il est tard, et la quête, sans doute, est à confier à d'autres que",
    "moi. Ce n'est plus ma croix. Quand tout t'apparaîtra, comme",
    "dernier d'entre eux, je te céderai le siège, et l'épée s'offrira à ton",
    "bras. Ce jour-là, il fera beau, j'irai croquer la pomme au bord",
    "de l'eau. Ce qui jadis fut meurtri rayonnera d'un trait glorieux.",
    "Je monterai haut dans le ciel, où le soleil ne me quittera plus.",
    "Pour d'autres aventures.",
]


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def letters_only(s):
    return re.sub(r"[^A-Z]", "", strip_accents(s).upper())


def words(s):
    return re.findall(r"[A-Za-zÀ-ÿ'’]+", s)


def chronogram(s):
    vals = {"M": 1000, "D": 500, "C": 100, "L": 50, "X": 10, "V": 5, "I": 1}
    L = letters_only(s)
    tot_u = sum(vals.get(c, 0) + (5 if c == "U" else 0) for c in L)
    tot = sum(vals.get(c, 0) for c in L)
    return tot, tot_u


# ----------------------------------------------------------------------------
# 2. Titres
# ----------------------------------------------------------------------------
print("=== 2. TITRES ===")
tot_w = tot_l = 0
for n, t, src, auteur in TITRES:
    w = words(t)
    L = letters_only(t)
    tot_w += len(w)
    tot_l += len(L)
    print(f"{n:2d} | {t:18s} | mots {len(w)} | lettres {len(L):2d} | initiale {t[0]} | finale {L[-1]} | {src} | {auteur}")
print("Total mots :", tot_w, "| total lettres :", tot_l)
initiales = "".join(t[0] for _, t, _, _ in TITRES)
print("Initiales 1-12 :", initiales)
print("Initiales ordre par rangées (1,7,2,8,...) :", "".join(initiales[i] + initiales[i + 6] for i in range(6)))
print("Finales :", "".join(letters_only(t)[-1] for _, t, _, _ in TITRES))
jean = [n for n, _, _, a in TITRES if a.startswith("Jean")]
print("Titres johanniques :", jean, "→ initiales", "".join(TITRES[n - 1][1][0] for n in jean))
non_jean = [n for n, _, _, a in TITRES if not a.startswith("Jean")]
print("Titres non johanniques :", non_jean, "→ initiales", "".join(TITRES[n - 1][1][0] for n in non_jean))
print("Lettres de rang 3 et 11 dans chaque titre (quand il existe) :")
for n, t, _, _ in TITRES:
    L = letters_only(t)
    print(f"   {n:2d} {t:18s} 3e={L[2] if len(L) >= 3 else '-'} 11e={L[10] if len(L) >= 11 else '-'}")
# chiffres romains dans les titres
print("Valeur chronogramme de chaque titre (I V X L C D M ; U=V entre parenthèses) :")
for n, t, _, _ in TITRES:
    print(f"   {n:2d} {t:18s} {chronogram(t)}")
print("Somme des 12 chronogrammes :", sum(chronogram(t)[0] for _, t, _, _ in TITRES),
      "(avec U=V :", sum(chronogram(t)[1] for _, t, _, _ in TITRES), ")")

# ----------------------------------------------------------------------------
# 3. Lettrines
# ----------------------------------------------------------------------------
print("\n=== 3. LETTRINES ===")
seq_lettres = "".join(l for n, l, _, _ in LETTRINES if n > 0)
print("Lettres 1-12 :", seq_lettres, "| avec préambule : A" + seq_lettres)
print("Lettres à valeur romaine :", [(n, l) for n, l, _, _ in LETTRINES if l in "IVXLCDM"])
for n, l, em, img in LETTRINES:
    key = em.split()[0].split("/")[0]
    pj = EMAIL_PLANETE_JOUR.get(key, ("—", "—"))
    print(f"{n:2d} | {l} | {em:34s} | {pj[0]:8s} {pj[1]:9s} | {img}")
seq_jours = [EMAIL_PLANETE_JOUR.get(em.split()[0].split("/")[0], ("—", "—"))[1] for n, em in
             ((n, em) for n, _, em, _ in LETTRINES) if n > 0]
print("Jours 1-12 :", seq_jours)
cnt = Counter(em.split()[0].split("/")[0] for n, _, em, _ in LETTRINES if n > 0)
print("Comptage des émaux (1-12) :", dict(cnt))
print("Émaux en rangées (gauche/droite) :", [(LETTRINES[i][2].split()[0], LETTRINES[i + 6][2].split()[0]) for i in range(1, 7)])

# anagrammes des 12 (ou 13) lettres contre une liste de mots du jeu
VOC = """lancelot arthur artus galaad galahad perceval tristan iseult iseut lac dame roi graal calice coupe
avalon avallon merlin viviane morgane excalibur epee lame garde pommeau table ronde chevalier siege croix
soleil lune astre etoile ciel terre eau feu bois foret hetre chene source ruisseau roche souche clairiere
saint sainte tour chateau rempart mur porte pont ile mer lion cheval dragon serpent loup ane ancre
nord sud est ouest orient occident levant couchant jour nuit aube matin soir dernier premier
rome troie carnac urquhart londres lincoln chartres cluny citeaux clairvaux clermont saintpalais bayard
isere alpes savoie dauphine grenoble pontcharra montsalvage corbenic camelot tintagel winchester stonehenge
uriel roncal norcia castel castellum ultra lucas luce lux lex crux nolite colline alios rustica
scotia anglia cambria armorica francia aquitania asturia legio castella lusitania andalusia hiberia aragonia
onc lis lys rose nulla tolle urne cos salut lucie luna sol sal nil""".split()


def can_make(word, pool):
    c = Counter(pool)
    w = Counter(word.upper())
    return all(c[k] >= v for k, v in w.items())


for pool_name, pool in (("ITERLLSUNOCA", "ITERLLSUNOCA"), ("AITERLLSUNOCA", "AITERLLSUNOCA")):
    fit = sorted({w for w in VOC if can_make(w, pool)}, key=len, reverse=True)
    print(f"Mots du vocabulaire contenus dans {pool_name} : {fit[:40]}")
    # anagrammes exactes en 2 mots
    exact = []
    for a, b in itertools.combinations(fit, 2):
        if Counter((a + b).upper()) == Counter(pool):
            exact.append((a, b))
    print(f"   anagrammes exactes en 2 mots : {exact}")
    exact3 = []
    for a, b, c in itertools.combinations(fit, 3):
        if Counter((a + b + c).upper()) == Counter(pool):
            exact3.append((a, b, c))
    print(f"   anagrammes exactes en 3 mots : {exact3[:30]} ({len(exact3)})")

# ----------------------------------------------------------------------------
# 4. Préambule
# ----------------------------------------------------------------------------
print("\n=== 4. PRÉAMBULE ===")
txt = " ".join(PREAMBULE_LIGNES)
W = words(txt)
print("Lignes :", len(PREAMBULE_LIGNES), "| mots :", len(W), "| lettres :", len(letters_only(txt)))
print("Acrostiche (initiales de lignes) :", "".join(l[0] for l in PREAMBULE_LIGNES))
print("Télestiche (dernières lettres de lignes) :", "".join(letters_only(l)[-1] for l in PREAMBULE_LIGNES))
sent = [s.strip() for s in re.split(r"(?<=[.!?])\s+", txt) if s.strip()]
print("Phrases :", len(sent))
print("Initiales de phrases :", "".join(s[0] for s in sent))
print("Premiers mots de phrases :", [words(s)[0] for s in sent])
print("3e et 11e mots de chaque ligne :")
for i, l in enumerate(PREAMBULE_LIGNES):
    w = words(l)
    print(f"   L{i+1:2d} ({len(w):2d} mots) 3e={w[2] if len(w) >= 3 else '-':12s} 11e={w[10] if len(w) >= 11 else '-'}")
print("3e et 11e mots du texte entier :", W[2], W[10])
print("3e et 11e lettres de chaque ligne :", "".join(letters_only(l)[2] if len(letters_only(l)) > 2 else '-' for l in PREAMBULE_LIGNES),
      "|", "".join(letters_only(l)[10] if len(letters_only(l)) > 10 else '-' for l in PREAMBULE_LIGNES))
print("Chronogramme du préambule (I V X L C D M) :", chronogram(txt))
print("Majuscules dans l'ordre :", "".join(c for c in strip_accents(txt) if c.isupper()))
cnt_w = Counter(strip_accents(w).lower() for w in W)
print("Mots répétés (≥2) :", {k: v for k, v in cnt_w.items() if v >= 2 and len(k) > 2})
# mots-clés et leur rang
for kw in ("soleil", "lune", "astre", "hêtres", "fées", "bois", "croix", "siège", "épée", "pomme", "eau", "meurtri", "glorieux", "ciel"):
    idx = [i + 1 for i, w in enumerate(W) if strip_accents(w).lower().strip("'") == strip_accents(kw).lower()]
    print(f"   rang du mot « {kw} » :", idx)

# ----------------------------------------------------------------------------
# 5. « Dieu sut se montrer favorable »
# ----------------------------------------------------------------------------
print("\n=== 5. DIEU SUT SE MONTRER FAVORABLE ===")
phrase = "Dieu sut se montrer favorable"
L = letters_only(phrase)
print("Lettres :", len(L), "| 3e :", L[2], "| 11e :", L[10], "| chronogramme :", chronogram(phrase))
print("Sens du prénom Jean (hébreu Yôḥānān) : « YHWH a fait grâce / s'est montré favorable » → la phrase traduit JEAN.")
print("Titres tirés de l'Évangile de Jean :", jean, "(six titres, dont les 3e et 11e = Jn 19,5 et Jn 19,30, avec 1 et 5 = Jn 1,1 et 1,5 : deux paires d'un même chapitre)")
