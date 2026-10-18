"""A27 — tests de lecture du crypto des chaînons.
Inventaire (comptage A27, voir rapport). Usage : uv run --with pillow --with numpy python -I a27_lectures.py"""
from itertools import permutations
from collections import Counter

# (étiquette, enluminure, n maillons d'or, noms candidats FR / LA / EN)
INV = [
 ("cadre HG (rinceau sous Gauvain?)", 1, 3, ["RINCEAU","CADRE","GAUVAIN","GAWAIN"], ["GALVAGINUS"], ["SCROLL","FRAME"]),
 ("cheval noir", 1, 5, ["CHEVAL","CHEVALNOIR","ETALON","DESTRIER"], ["EQUUS","CABALLUS"], ["HORSE","BLACKHORSE","STEED"]),
 ("cadre HD (rinceau sous médaillon)", 2, 3, ["RINCEAU","CADRE"], [], ["SCROLL"]),
 ("clé de saint Pierre", 1, 2, ["CLE","CLEF","PIERRE","SAINTPIERRE"], ["CLAVIS","PETRUS"], ["KEY","PETER"]),
 ("quillon / anneau du sacre", 4, 2, ["ANNEAU","QUILLON","BAGUE","EPEE","SACRE"], ["ANULUS","GLADIUS"], ["RING","SWORD","QUILLON"]),
 ("biche", 3, 3, ["BICHE","COLLIER"], ["CERVA"], ["HIND","DOE","DEER"]),
 ("poignée de porte", 4, 2, ["PORTE","POIGNEE","ECURIE"], ["PORTA","IANUA"], ["DOOR","HANDLE","STABLE"]),
 ("barque (pendentif ouvert)", 5, 1, ["BARQUE","FENETRE","BATEAU"], ["NAVIS","CYMBA"], ["BOAT","WINDOW"]),
 ("Mercure", 7, 2, ["MERCURE","HERMES"], ["MERCURIUS"], ["MERCURY"]),
 ("Vierge", 7, 2, ["VIERGE","MARIE","DAME"], ["VIRGO","MARIA"], ["VIRGIN","MARY"]),
 ("géant tricéphale", 8, 3, ["GEANT","CEINTURE"], ["GIGAS"], ["GIANT","BELT"]),
 ("soldat romain", 9, 2, ["SOLDAT","ROMAIN","CENTURION","LEGIONNAIRE"], ["MILES"], ["SOLDIER","ROMAN"]),
 ("dragon blanc", 11, 2, ["DRAGON","GRIFFE","PATTE"], ["DRACO"], ["DRAGON","CLAW"]),
 ("couronne (bas)", 12, 9, ["COURONNE"], ["CORONA"], ["CROWN"]),
]
counts = [r[2] for r in INV]
print("Comptes (ordre de lecture) :", counts, " total =", sum(counts))
print("Sans les deux rinceaux du cadre :", sum(counts)-6)
print("Avec bague du quillon + anneau gris de la clé :", sum(counts)+2)
print("Couronne à 10 :", sum(counts)+1, " / couronne à 8 :", sum(counts)-1)
print("A1Z26 des comptes :", "".join(chr(64+c) for c in counts))
print("Multiset :", sorted(Counter(counts).items()))

print("\n--- (b) N-ième lettre du nom du porteur ---")
for lang, idx in (("FR",3),("LA",4),("EN",5)):
    out=[]
    for r in INV:
        n=r[2]; letters=set()
        for w in r[idx]:
            if n<=len(w): letters.add(w[n-1])
        out.append((r[0][:12], n, "".join(sorted(letters)) or "-"))
    print(lang, [(a,n,l) for a,n,l in out])

# Recherche d'anagrammes de mots cibles dans les choix de lettres (une lettre par porteur, porteur optionnel)
TARGETS = ["AVALON","BAYARD","ISERE","PONTCHARRA","NAVARRE","MONTSALVAGE","SAINTPALAIS","REMPART","CHEMIN","PONT",
 "PASSERELLE","SOUCHE","ROCHE","PIERRE","BORNE","CROIX","CHENE","SAPIN","PIN","ARBRE","SENTIER","GUE","CLAIRIERE",
 "GALAAD","GAUVAIN","LUCAN","LANCELOT","PERCEVAL","TRISTAN","MORDRED","ANGLE","RAYON","SOLEIL","LUNE","NORD","EST","SUD","OUEST",
 "HUIT","DIX","TROIS","ONZE","PALAIS","CORBENIC","GRAAL","BARQUE","TOUR","DONJON","HUGUES","MAILLON","CHAINE","ANNEAU"]
def letter_options(idx):
    return [set(w[r[2]-1] for w in r[idx] if r[2]<=len(w)) for r in INV]
for lang, idx in (("FR",3),("LA",4),("EN",5)):
    opts = letter_options(idx)
    pool = Counter()
    for s in opts:
        for ch in s: pool[ch]+=1
    hits=[]
    for t in TARGETS:
        need=Counter(t)
        # faisable si chaque lettre dispo chez assez de porteurs distincts (borne supérieure laxiste)
        if all(pool[ch]>=k for ch,k in need.items()) and len(t)<=len(INV):
            hits.append(t)
    print(lang, "cibles potentiellement formables (borne laxiste) :", hits)

print("\n--- (c) ordre par position : 3e et 11e porteurs ---")
print("3e :", INV[2][0], INV[2][2], "| 11e :", INV[10][0], INV[10][2])
print("Ordre par nombre croissant (stable) :", [ (r[0][:10], r[2]) for r in sorted(INV, key=lambda r:r[2]) ])

print("\n--- Table de Winchester : siège N (Galaad=1, horaire) ---")
W = ["Galahallt","Launcelot","Gauen","Percyvale","Lyonell","Trystram","Garethe","Bedwere","Blubrys","Lacotemale",
     "Lucane","Plomyde","Lamorak","Bors","Safer","Pelleus","Kay","Ectorde","Dagonet","Degore","Brumear","Lybyus","Alynore","Mordrede"]
for c in sorted(set(counts)): print(c, "->", W[c-1], f"(secteur {c*15-15}-{c*15}° si 24 secteurs de 15°)")

print("\n--- Totaux et nombres utiles ---")
for T in range(35,46):
    notes=[]
    if T==41: notes.append("compte A27 nominal")
    if T in (64,65,66): notes.append("angle E11")
    if T in (45,): notes.append("latitude 45°N de la zone")
    if T in (36,): notes.append("36 = 360/10")
    print(T, " ".join(notes))
