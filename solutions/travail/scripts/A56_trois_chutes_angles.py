"""A56 - « Tombée par trois fois » : les trois positions de la garde (E1, E4, E7)
donnent-elles, par une règle « trois chutes », le cap de 65° de l'énigme 11 ?

Caps repris d'A20 (§ 3), une convention à la fois (on ne mélange pas les conventions) :
  - départ : cap au départ de chaque droite, sur la sphère ;
  - SP     : cap au plus près de Saint-Palais, sur la sphère ;
  - écran  : cap à l'écran (Mercator).
Les gardes sont des droites sans sens : caps ramenés dans [0, 180[.
Témoin : la même batterie de règles, comparée à 5 000 caps cibles tirés au hasard.
"""
import itertools, random

CONV = {
    "départ": {"E1": 84.58, "E4": 72.27, "E7": 75.95},
    "SP":     {"E1": 87.68, "E4": 72.70, "E7": 71.92},
    "écran":  {"E1": 87.09, "E4": 74.06, "E7": 73.80},
}
CIBLE, TOL = 64.97, 0.25

def regles(p):
    out = {}
    # 1. progression : de a à b en n chutes égales ; où tombe la 3e chute ? et la suivante ?
    for (na, a), (nb, b) in itertools.permutations(p.items(), 2):
        for n in (1, 2, 3):
            pas = (b - a) / n
            out[f"{na}->{nb} en {n} chute(s) : 3e chute"] = a + 3 * pas
            if n < 3:
                out[f"{na}->{nb} en {n} chute(s) : chute suivante"] = b + pas
    # 2. trois fois l'écart entre deux gardes, retranché de E1 ou pris seul
    for (na, a), (nb, b) in itertools.combinations(p.items(), 2):
        out[f"E1 - 3 x |{na}-{nb}|"] = p["E1"] - 3 * abs(a - b)
        out[f"3 x |{na}-{nb}|"] = 3 * abs(a - b)
    # 3. somme des trois chutes successives E1 -> E4 -> E7, reportée encore une fois
    out["E7 + (E7 - E1)"] = 2 * p["E7"] - p["E1"]
    out["moyenne E1, E4, E7"] = sum(p.values()) / 3
    return out

def ecart(v, c):
    v %= 180
    d = abs(v - c)
    return min(d, 180 - d)

valeurs = {}
for conv, p in CONV.items():
    for k, v in regles(p).items():
        valeurs[(conv, k)] = v
print(f"{len(valeurs)} valeurs distinctes ({len(CONV)} conventions)")
hits = [(k, round(v % 180, 2)) for k, v in valeurs.items() if ecart(v, CIBLE) <= TOL]
print(f"coïncidences à ± {TOL}° de {CIBLE}° : {len(hits)}")
for h in hits:
    print("   ", h)
print("progressions E1 -> E4 -> E7 (écarts successifs) :")
for conv, p in CONV.items():
    print(f"    {conv:7s} E1 {p['E1']:.2f}  E4 {p['E4']:.2f} ({p['E4']-p['E1']:+.2f})  "
          f"E7 {p['E7']:.2f} ({p['E7']-p['E4']:+.2f})")

random.seed(56)
vals = list(valeurs.values())
t = []
for _ in range(5000):
    c = random.uniform(10, 170)
    t.append(sum(1 for v in vals if ecart(v, c) <= TOL))
moy = sum(t) / len(t)
p1 = sum(1 for x in t if x >= 1) / len(t)
pobs = sum(1 for x in t if x >= len(hits)) / len(t)
print(f"témoin : moyenne {moy:.2f} coïncidence(s) par cap ; au moins une : {100*p1:.0f} % ; "
      f"au moins {len(hits)} : {100*pobs:.0f} %")

# --- valeurs uniques et règles chronologiques (a avant b dans E1 < E4 < E7) ---
ORDRE = {"E1": 1, "E4": 2, "E7": 3}
def chrono(k):
    r = k[1]
    if "->" in r:
        a, b = r.split(" ")[0].split("->")
        return ORDRE[a] < ORDRE[b]
    return True
for nom, filt in (("toutes", lambda k: True), ("chronologiques", chrono)):
    uv = sorted({round(v % 180, 2) for k, v in valeurs.items() if filt(k)})
    h = [v for v in uv if ecart(v, CIBLE) <= TOL]
    random.seed(1)
    tt = []
    for _ in range(5000):
        c = random.uniform(10, 170)
        tt.append(sum(1 for v in uv if ecart(v, c) <= TOL))
    print(f"{nom} : {len(uv)} valeurs uniques ; touches {h} ; "
          f"témoin au moins {max(len(h),1)} : {100*sum(x >= max(len(h),1) for x in tt)/len(tt):.0f} %")
# précision exigée : à 607,7 km, 0,05° d'erreur de cap = 530 m de côté
import math
for e in (0.05, 0.24):
    print(f"erreur de cap {e}° -> {607.7*math.sin(math.radians(e))*1000:.0f} m à la tour")

# --- lecture « revenue sur l'épée d'E1 » : la garde reposée sur la lame à Saint-Palais ---
LAME_SP = 352.46           # cap de la lame (vers la pointe) au plus près de Saint-Palais (A20)
variantes = {
    "angle garde E1 x lame (84,8°), même repère": 84.8,
    "angle quillons E4 x lame (82,6°), même repère": 82.6,
    "cap E4 au départ (72,27°) pris depuis la lame": 72.27,
    "cap E4 au plus près de SP (72,70°) pris depuis la lame": 72.70,
    "cap E7 au départ (75,95°) pris depuis la lame": 75.95,
    "cap E7 au plus près de SP (71,92°) pris depuis la lame": 71.92,
    "perpendiculaire à la lame (90°)": 90.0,
}
print("garde reposée sur la lame à Saint-Palais (cible 64,97°) :")
for k, rel in variantes.items():
    cap = (LAME_SP + rel) % 360
    e = cap - CIBLE
    print(f"    {k:55s} cap {cap:6.2f}°  écart {e:+6.2f}°  "
          f"soit {607.7*math.sin(math.radians(abs(e))):6.1f} km à la tour")
