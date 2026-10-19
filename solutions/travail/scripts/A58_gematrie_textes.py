#!/usr/bin/env python3
"""A58 — Gématrie A = 1 sur tous les groupes de mots du parchemin, avec taux de hasard.

Usage : python3 -I A58_gematrie_textes.py <liste_12_indices_excalibur.md> [n_tirages]

Pour chaque texte (12 énigmes + préambule), on calcule la somme des rangs (A = 1 ... Z = 26)
de chaque groupe de 1 à 4 mots consécutifs. On compte les groupes dont la somme égale un
nombre « local » de la même énigme (nombre écrit ou produit par la solution, >= 20 pour
éviter les petits nombres que tout mot court atteint). Hypothèse nulle : chaque nombre local
est remplacé par un entier tiré uniformément dans [0,75 n ; 1,25 n] ; on recompte.
"""
import random
import re
import sys
import unicodedata

random.seed(58)


def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.upper().replace("Œ", "OE").replace("Æ", "AE")
    return "".join(c for c in s if "A" <= c <= "Z")


def gem(w):
    return sum(ord(c) - 64 for c in norm(w))


def load_texts(path):
    md = open(path, encoding="utf-8").read()
    texts = {}
    # 12 énigmes : bloc ```text qui suit « **Texte :** » dans chaque section ### NN.
    for m in re.finditer(r"### (\d\d)\. .*?\*\*Texte :\*\*\s*```text\n(.*?)```", md, re.S):
        texts[f"E{int(m.group(1))}"] = m.group(2)
    m = re.search(r"## Préambule.*?```text\n(.*?)```", md, re.S)
    if m:
        texts["Préambule"] = m.group(1)
    return texts


# nombres « locaux » (>= 20) : écrits dans le texte ou produits par la solution retenue
LOCAL = {
    "E1": [606, 607],              # garde León -> Montségur 606,5 km
    "E4": [181],                   # 181 milia
    "E5": [24, 409],               # 24 chevaliers ; royaume Carnac -> Stonehenge 409 km
    "E6": [24, 341, 342, 1066, 1095],
    "E8": [37, 666, 131],          # Tibère 37 ; 666 ; 131 km
    "E9": [30, 341],               # 30 deniers ; 341 km
    "E10": [193],                  # Eilean Donan -> Machrie Moor
    "E11": [65, 193, 606, 607],    # angle ; distance ; × π
    "E12": [185, 1850, 40],        # 10 stades ; profondeur 40 cm
}


def spans(text, maxlen=4):
    words = [w for w in re.split(r"[^A-Za-zÀ-ÿœŒæÆ']+", text.replace("'", " ")) if norm(w)]
    for i in range(len(words)):
        for L in range(1, maxlen + 1):
            if i + L <= len(words):
                yield " ".join(words[i:i + L]), gem("".join(words[i:i + L]))


def count_local(texts, local):
    out = []
    for e, nums in local.items():
        if e not in texts:
            continue
        s = set(nums)
        for phrase, g in spans(texts[e]):
            if g in s:
                out.append((e, phrase, g))
    return out


def main():
    texts = load_texts(sys.argv[1])
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    print("Textes lus :", ", ".join(f"{k} ({len(v.split())} mots)" for k, v in texts.items()))
    obs = count_local(texts, LOCAL)
    print(f"\nCorrespondances locales observées : {len(obs)}")
    for e, ph, g in obs:
        print(f"   {e:4s} {g:5d}  « {ph} »")
    # hasard
    counts = []
    for _ in range(n):
        fake = {e: [random.randint(int(0.75 * x), int(1.25 * x)) for x in nums]
                for e, nums in LOCAL.items()}
        counts.append(len(count_local(texts, fake)))
    mean = sum(counts) / n
    p = sum(1 for c in counts if c >= len(obs)) / n
    print(f"\nSous le hasard : moyenne {mean:.2f} correspondances ; P(>= {len(obs)}) = {p:.3f}")
    # E11 seul (la question posée)
    e11 = [o for o in obs if o[0] == "E11"]
    c11 = []
    for _ in range(n):
        fake = {"E11": [random.randint(int(0.75 * x), int(1.25 * x)) for x in LOCAL["E11"]]}
        c11.append(len(count_local(texts, fake)))
    print(f"E11 seul : observé {len(e11)} ; moyenne sous le hasard {sum(c11) / n:.2f} ; "
          f"P(>= {len(e11)}) = {sum(1 for c in c11 if c >= len(e11)) / n:.3f}")
    # mots isolés : AVALON, GRAAL et le reste du lexique du parchemin
    allw = {}
    for e, t in texts.items():
        for ph, g in spans(t, maxlen=1):
            allw.setdefault(norm(ph), g)
    for target in (65, 39, 193, 24, 37, 666):
        ws = sorted(w for w, g in allw.items() if g == target)
        print(f"Mots du parchemin de somme {target} : {ws}")


if __name__ == "__main__":
    main()
