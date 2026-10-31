"""A77c : jours de semaine (calendrier julien), Paques julienne et couleur du mois selon Sicile.
Table des mois : Sicile, Le Blason des couleurs, ed. Cocheris 1860, p. 117-118 (archive.org leblasondescoul00sicigoog, feuillets n157-n158).
Lancer : python3 -I a77c_mois_et_jours.py
"""
MOIS = {1: "blanc", 2: "gris", 3: "tanné", 4: "verdgris", 5: "verd", 6: "incarnat",
        7: "rouge", 8: "tanné", 9: "bleu", 10: "violet", 11: "pourpre", 12: "sable"}
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]

def jdn_julien(a, m, j):
    aa = (14 - m) // 12
    y = a + 4800 - aa
    mm = m + 12 * aa - 3
    return j + (153 * mm + 2) // 5 + 365 * y + y // 4 - 32083

def jour(a, m, j):
    return JOURS[jdn_julien(a, m, j) % 7]

def paques_julien(a):
    b, c, d = a % 4, a % 7, a % 19
    e = (19 * d + 15) % 30
    f = (2 * b + 4 * c - e + 34) % 7
    m = (e + f + 114) // 31
    j = (e + f + 114) % 31 + 1
    return m, j

DATES = [
    ("Crucifixion (date historique 1)", 30, 4, 7),
    ("Crucifixion (date historique 2)", 33, 4, 3),
    ("Crucifixion (date traditionnelle)", 33, 3, 25),
    ("Arrivée de Bayard au camp, après Brescia (LS ch. LI)", 1512, 4, 7),
    ("Vendredi saint, assauts repoussés devant Ravenne (LS ch. LII)", 1512, 4, 9),
    ("Ravenne", 1512, 4, 11),
    ("Fornoue", 1495, 7, 6),
    ("Agnadel", 1509, 5, 14),
    ("Guinegatte, journée des Éperons", 1513, 8, 16),
    ("Mézières, levée du siège", 1521, 9, 27),
    ("Vendredi saint 1524", 1524, 3, 25),
    ("Mort de Bayard", 1524, 4, 30),
    ("Pavie (La Palice, La Trémoille)", 1525, 2, 24),
]

if __name__ == "__main__":
    for a in (1512, 1524):
        m, j = paques_julien(a)
        print(f"Pâques julienne {a} : {j}/{m}")
    for nom, a, m, j in DATES:
        print(f"{nom:62s} {j:2d}/{m:02d}/{a:4d}  {jour(a, m, j):9s} mois : {MOIS[m]}")
