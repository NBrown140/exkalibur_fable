"""Décodage des deux codes de Lux in tenebris (Exkalibur, E5).
Usage : python3 a2_lux_decode.py
"""
import itertools, math

# Ordre des 24 noms de la Table ronde de Winchester (Wikipedia « Winchester Round Table »,
# liste qui commence à gauche (sens horaire) du siège d'Arthur, par Galahad).
# Variantes orthographiques relevées selon les sources.
WIN = [
    ["galahallt"], ["launcelot deulake", "launcelot", "lancelot deulake"], ["gauen"],
    ["percyvale", "pcyvale"], ["lyonell"], ["trystram delyens", "trystram"], ["garethe"],
    ["bedwere"], ["blubrys"], ["lacotemale tayle", "lacotemale taile"], ["lucane"],
    ["plomyd", "plomyde"], ["lamorak"], ["bors de ganys"], ["safer"], ["pelleus"], ["kay"],
    ["ectorde marys", "ector de marys", "ector de maris"], ["dagonet"], ["degore"], ["brumear"],
    ["lybyus dyscovy", "lybyus dysconyus", "lybyus disconyus"], ["alynore"], ["mordrede"],
]
CODE1 = [(6,4),(2,9),(1,2),(5,4),(23,7),(14,9),(1,1),(24,6),(9,7)]

def letter(name, k, spaces=False):
    s = name if spaces else name.replace(" ", "")
    return s[k-1] if 0 < k <= len(s) else "_"

def decode(order, spaces=False):
    return "".join(letter(order[n-1], k, spaces) for n, k in CODE1)

base = [v[0] for v in WIN]
print("Galaad=1, sens horaire (ordre Wikipedia)        :", decode(base))
print("  idem en comptant les espaces                   :", decode(base, True))
# variantes orthographiques : quelles lettres changent ?
for n, k in CODE1:
    lets = {letter(v, k) for v in WIN[n-1]}
    print(f"  {n:>2}.{k}  {WIN[n-1][0]:<18} -> {sorted(lets)}")
# sens antihoraire depuis Galaad (Galaad=1, puis Mordred=2, ...)
anti = [base[0]] + base[:0:-1]
print("Galaad=1, sens antihoraire                        :", decode(anti))
# départ Mordred = 1 en antihoraire (i.e. ordre inversé)
print("Ordre inversé (Mordred=1)                         :", decode(base[::-1]))
# avec Arthur comme n°1 (25 places)
withA = ["arthur"] + base
print("Arthur=1 puis Galaad=2 (horaire)                  :", decode(withA))

# ---- code 2 : décimales de pi (« parfaitement ronde, à la décimale près » ; ηὕρηκα = Archimède)
PI = "3." + "1415926535" "8979323846" "2643383279" "5028841971" "6939937510" "5820974944" "5923078164"
dec = PI[2:]                      # décimales après la virgule, d1 = 1
d = lambda n: int(dec[n-1])
A = lambda v: chr(ord('A') + v - 1) if 1 <= v <= 26 else '?'
terms = [("9", d(9)), ("1", d(1)), ("7x9", d(7) * d(9)), ("1&2", int(dec[0] + dec[1])), ("3", d(3))]
for k, v in terms:
    print(f"  {k:>4} -> {v:>2} -> {A(v)}")
print("Code 2 (décimales de pi, x = produit, & = concaténation) :", "".join(A(v) for _, v in terms) + "C")
# Contre-tests
print("  variante 7x9 = 63e décimale :", d(63), A(d(63)))
DIG = PI.replace(".", "")          # chiffres en comptant le 3 initial
dd = lambda n: int(DIG[n-1])
alt = [dd(9), dd(1), dd(7) * dd(9), int(DIG[0] + DIG[1]), dd(3)]
print("  variante en comptant le 3 initial :", "".join(A(v) for v in alt) + "C")
