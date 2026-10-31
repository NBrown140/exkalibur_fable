#!/usr/bin/env python3
"""A77b - Jour de gloire tire du parchemin, sans candidat, puis compare.

Usage :
    python3 -I a77b_jour_de_gloire.py 1   # etape 1 : regles et dates candidates (aucune vie reelle)
    python3 -I a77b_jour_de_gloire.py 2   # etape 2 : comparaison avec Bayard et les controles, taux de hasard

Calendrier : julien pour toutes les dates avant 1582 (la France passe au gregorien en decembre 1582).
Astronomie : formules basse precision (Soleil a ~0,1 deg ; age moyen de la Lune a ~0,7 jour pres).
Bibliotheque standard seulement.
"""
import math
import random
import sys

# ---------------------------------------------------------------- calendrier

def jd_julien(a, m, j):
    """Jour julien (a midi) d'une date du calendrier julien."""
    if m <= 2:
        a -= 1
        m += 12
    return int(365.25 * (a + 4716)) + int(30.6001 * (m + 1)) + j - 1524


def jd_gregorien(a, m, j):
    if m <= 2:
        a -= 1
        m += 12
    A = a // 100
    B = 2 - A + A // 4
    return int(365.25 * (a + 4716)) + int(30.6001 * (m + 1)) + j + B - 1524


def jd_date(a, m, j):
    """Julien avant le 20/12/1582 (usage francais), gregorien ensuite."""
    if (a, m, j) < (1582, 12, 20):
        return jd_julien(a, m, j)
    return jd_gregorien(a, m, j)


JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
MOIS = ["", "janvier", "fevrier", "mars", "avril", "mai", "juin", "juillet", "aout",
        "septembre", "octobre", "novembre", "decembre"]


def jour_semaine(a, m, j):
    return JOURS[jd_date(a, m, j) % 7]  # JD 0 = lundi


def bissextile_julien(a):
    return a % 4 == 0


def nb_jours(a, m):
    if m == 2:
        return 29 if bissextile_julien(a) else 28
    return 30 if m in (4, 6, 9, 11) else 31


def jour_de_l_annee(a, m, j):
    return jd_date(a, m, j) - jd_date(a, 1, 1) + 1


def paques_julien(a):
    """Comput julien (Meeus)."""
    a_ = a % 4
    b = a % 7
    c = a % 19
    d = (19 * c + 15) % 30
    e = (2 * a_ + 4 * b - d + 34) % 7
    mois = (d + e + 114) // 31
    jour = (d + e + 114) % 31 + 1
    return mois, jour


def decale(a, m, j, n):
    """Date julienne a n jours de (a, m, j)."""
    jd = jd_julien(a, m, j) + n
    # inverse du jour julien (calendrier julien)
    c = jd + 32082
    d = (4 * c + 3) // 1461
    e = c - (1461 * d) // 4
    mm = (5 * e + 2) // 153
    jour = e - (153 * mm + 2) // 5 + 1
    mois = mm + 3 - 12 * (mm // 10)
    an = d - 4800 + mm // 10
    return an, mois, jour


SIGNES = ["Belier", "Taureau", "Gemeaux", "Cancer", "Lion", "Vierge", "Balance",
          "Scorpion", "Sagittaire", "Capricorne", "Verseau", "Poissons"]


def signe_soleil(a, m, j):
    n = jd_date(a, m, j) - 2451545.0
    L = (280.460 + 0.9856474 * n) % 360
    g = math.radians((357.528 + 0.9856003 * n) % 360)
    lam = (L + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g)) % 360
    return SIGNES[int(lam // 30)], lam


def age_lune(a, m, j):
    return (jd_date(a, m, j) - 2451550.1) % 29.530588853


def phase(age):
    if age < 1.5 or age > 28.0:
        return "nouvelle"
    if age < 7.4:
        return "croissant montant"
    if age < 8.4:
        return "premier quartier"
    if age < 14.0:
        return "gibbeuse montante"
    if age < 16.0:
        return "pleine"
    if age < 22.1:
        return "gibbeuse descendante"
    if age < 23.1:
        return "dernier quartier"
    return "croissant descendant"


def fete(a, m, j):
    """Fetes du cycle de la Passion et de la Croix touchant ce jour."""
    out = []
    pm, pj = paques_julien(a)
    jd = jd_julien(a, m, j)
    jp = jd_julien(a, pm, pj)
    if jd == jp:
        out.append("Paques")
    if jd == jp - 2:
        out.append("Vendredi saint")
    if jd == jp + 39:
        out.append("Ascension")
    if (m, j) == (3, 25):
        out.append("25 mars")
    if (m, j) == (9, 14):
        out.append("Exaltation de la Croix")
    if (m, j) == (5, 3):
        out.append("Invention de la Croix")
    return out


# ---------------------------------------------------------------- etape 1 : regles

FENETRE_ETROITE = (1522, 1560)   # 537 ou 542 + 1000, +/- 15 ans ; gloire apres l'ecriture
FENETRE_LARGE = (1477, 1602)     # +/- 60 ans (900 ans = "vous vous eloignez", FAQ07-060)

# Chaque regle : (code, famille, phrase source, test sur une date (a, m, j))
REGLES = [
    ("D1", "jour du mois", "prix de la trahison = 30 (Mt 26,15) -> le 30",
     lambda a, m, j: j == 30),
    ("D2", "jour du mois", "30 = 30e jour de l'annee (30 janvier)",
     lambda a, m, j: jour_de_l_annee(a, m, j) == 30),
    ("W1", "jour de semaine", "couleur argent -> Lune -> lundi",
     lambda a, m, j: jour_semaine(a, m, j) == "lundi"),
    ("W2", "jour de semaine", "si la couleur etait l'or -> Soleil -> dimanche (aussi 'premier jour')",
     lambda a, m, j: jour_semaine(a, m, j) == "dimanche"),
    ("W3", "jour de semaine", "honte = Vendredi saint ; 'meme couleur' = meme jour -> vendredi",
     lambda a, m, j: jour_semaine(a, m, j) == "vendredi"),
    ("W4", "jour de semaine", "Jupiter peint dans l'enl. 8 (texte 9) ; Jeudi saint -> jeudi",
     lambda a, m, j: jour_semaine(a, m, j) == "jeudi"),
    ("M1", "mois", "texte n. 9 -> 9e mois -> septembre",
     lambda a, m, j: m == 9),
    ("M2", "mois", "texte 9 = Sagittaire -> mois medieval du Sagittaire -> novembre",
     lambda a, m, j: m == 11),
    ("M3", "mois", "argent -> Lune -> Cancer -> mois medieval du Cancer -> juin",
     lambda a, m, j: m == 6),
    ("M4", "mois", "lettrines d'argent (textes 3, 4, 6) -> mai, juin, aout",
     lambda a, m, j: m in (5, 6, 8)),
    ("M5", "mois", "'dernier jour = premier jour' : le 30 est le dernier jour du mois -> avril, juin, septembre, novembre",
     lambda a, m, j: m in (4, 6, 9, 11)),
    ("S1", "signe", "Soleil dans le Sagittaire (signe du texte 9)",
     lambda a, m, j: signe_soleil(a, m, j)[0] == "Sagittaire"),
    ("S2", "signe", "Soleil dans le Cancer (domicile de la Lune, argent)",
     lambda a, m, j: signe_soleil(a, m, j)[0] == "Cancer"),
    ("F1", "fete", "honte = Vendredi saint -> gloire = Paques",
     lambda a, m, j: "Paques" in fete(a, m, j)),
    ("F2", "fete", "'transformer ce jour' : la gloire tombe un Vendredi saint",
     lambda a, m, j: "Vendredi saint" in fete(a, m, j)),
    ("F3", "fete", "25 mars : dernier jour du Christ et premier jour de l'an (style de l'Annonciation)",
     lambda a, m, j: (m, j) == (3, 25)),
    ("F4", "fete", "'ce qui fut meurtri rayonnera d'un trait glorieux' -> la Croix glorifiee : 14 septembre",
     lambda a, m, j: (m, j) == (9, 14)),
    ("F5", "fete", "Invention de la Croix : 3 mai",
     lambda a, m, j: (m, j) == (5, 3)),
    ("F6", "fete", "'je monterai haut dans le ciel' -> Ascension",
     lambda a, m, j: "Ascension" in fete(a, m, j)),
    ("F7", "fete", "fin des Poissons / debut du Belier (equinoxe, +/- 1 jour)",
     lambda a, m, j: abs(((signe_soleil(a, m, j)[1] + 180) % 360) - 180) <= 1.0),
    ("L1", "lune", "croissant de lune de l'enl. 9 -> croissant (montant ou descendant)",
     lambda a, m, j: phase(age_lune(a, m, j)).startswith("croissant")),
    ("Y1", "annee", "un millenaire apres Camlann (537 / 542), +/- 15 ans : 1522-1560",
     lambda a, m, j: FENETRE_ETROITE[0] <= a <= FENETRE_ETROITE[1]),
    ("Y2", "annee", "idem, tolerance large +/- 60 ans : 1477-1602",
     lambda a, m, j: FENETRE_LARGE[0] <= a <= FENETRE_LARGE[1]),
]

FORTES = {"D1", "W1", "Y1", "M3", "M5"}  # tirees mot a mot de la phrase du prix et de sa couleur


def etape1():
    print("== ETAPE 1 : regles tirees du parchemin, sans aucun candidat ==")
    print(f"{len(REGLES)} regles elementaires")
    for code, fam, src, _ in REGLES:
        print(f"  {code:3s} [{fam}] {src}")
    a0, a1 = FENETRE_ETROITE
    print(f"\nDates composites dans la fenetre etroite {a0}-{a1} :")
    combos = [
        ("C1", "le 30 et lundi (D1+W1)", lambda a, m, j: j == 30 and jour_semaine(a, m, j) == "lundi"),
        ("C2", "30 juin (D1+M3+M5)", lambda a, m, j: (m, j) == (6, 30)),
        ("C3", "30 novembre (D1+M2+M5, Sagittaire S1)", lambda a, m, j: (m, j) == (11, 30)),
        ("C4", "30 septembre (D1+M1+M5)", lambda a, m, j: (m, j) == (9, 30)),
        ("C5", "30 avril (D1+M5 seulement)", lambda a, m, j: (m, j) == (4, 30)),
    ]
    for code, nom, test in combos:
        res = []
        for a in range(a0, a1 + 1):
            for m in range(1, 13):
                for j in range(1, nb_jours(a, m) + 1):
                    if test(a, m, j):
                        res.append(f"{j:02d}/{m:02d}/{a} {jour_semaine(a, m, j)}")
        lundis = [r for r in res if r.endswith("lundi")]
        print(f"  {code} {nom} : {len(res)} dates ; dont lundis : {len(lundis)}")
        if code == "C1":
            print("     " + ", ".join(r.split()[0] for r in res))
        else:
            print("     lundis : " + (", ".join(r.split()[0] for r in lundis) or "aucun"))
    print("\nSigne du Soleil le 30 de chaque mois en 1540 (julien) :")
    print("  " + ", ".join(f"30/{m:02d} {signe_soleil(1540, m, 30)[0]}" for m in range(1, 13) if m != 2))


# ---------------------------------------------------------------- etape 2 : comparaison

# Dates verifiees (voir le rapport). Evenement a deux jours : les deux jours sont testes.
VIES = {
    "Bayard": [
        ("Fornoue", [(1495, 7, 6)]),
        ("Garigliano (bataille)", [(1503, 12, 29)]),
        ("Agnadel", [(1509, 5, 14)]),
        ("Brescia (assaut, blessure)", [(1512, 2, 19)]),
        ("Ravenne", [(1512, 4, 11)]),
        ("Marignan", [(1515, 9, 13), (1515, 9, 14)]),
        ("Adoubement du roi", [(1515, 9, 15)]),
        ("Mezieres, levee du siege", [(1521, 9, 26), (1521, 9, 27)]),
        ("Mort (la Sesia)", [(1524, 4, 30)]),
    ],
    "La Valette": [("Levee du siege de Malte", [(1565, 9, 8)])],
    "Thomas More": [("Execution", [(1535, 7, 6)])],
    "La Palice / La Tremoille": [("Pavie, mort", [(1525, 2, 24)])],
}


def decrit(a, m, j):
    s, lam = signe_soleil(a, m, j)
    ag = age_lune(a, m, j)
    f = fete(a, m, j)
    return (f"{j:02d}/{m:02d}/{a} {jour_semaine(a, m, j):8s} Soleil {s:10s} "
            f"Lune {ag:4.1f} j ({phase(ag)})" + (f" ; {', '.join(f)}" if f else ""))


def taux_de_base(test, a0=1480, a1=1570):
    n = ok = 0
    for a in range(a0, a1 + 1):
        for m in range(1, 13):
            for j in range(1, nb_jours(a, m) + 1):
                n += 1
                ok += bool(test(a, m, j))
    return ok / n


def etape2():
    print("== ETAPE 2 : comparaison ==")
    for nom, evts in VIES.items():
        print(f"\n{nom}")
        for ev, jours in evts:
            for d in jours:
                hits = [c for c, _, _, t in REGLES if t(*d)]
                print(f"  {ev:28s} {decrit(*d)}")
                print(f"  {'':28s} regles satisfaites : {' '.join(hits)}")
    # taux de base sur 1480-1570
    print("\nTaux de base (part des jours 1480-1570 qui satisfont la regle) :")
    p = {}
    for code, _, _, t in REGLES:
        p[code] = taux_de_base(t)
        print(f"  {code:3s} {100 * p[code]:6.2f} %")
    # table des coups par personne (evenement = au moins un de ses jours)
    print("\nCoups par personne (un evenement compte une fois par regle) :")
    for nom, evts in VIES.items():
        coups = {}
        for c, _, _, t in REGLES:
            n = sum(any(t(*d) for d in jours) for _, jours in evts)
            if n:
                coups[c] = n
        rares = {c: n for c, n in coups.items() if p[c] < 0.01}
        print(f"  {nom:26s} {len(evts)} evts ; regles touchees {len(coups)}/{len(REGLES)} ; "
              f"rares (<1 %) : {rares or 'aucune'} ; fortes : "
              f"{ {c: n for c, n in coups.items() if c in FORTES} or 'aucune'}")
    # attendu sous le hasard
    print("\nAttendu sous le hasard (evenements tires au hasard dans 1490-1530, 1 jour chacun) :")
    rares = [c for c in p if p[c] < 0.01]
    for k in (1, 3, 8):
        e_rare = sum(1 - (1 - p[c]) ** k for c in rares)
        p30 = 1 - (1 - p["D1"]) ** k
        print(f"  {k} evts : P(au moins un 30) = {100 * p30:5.1f} % ; "
              f"nombre moyen de regles rares touchees = {e_rare:4.2f}")
    # Monte-Carlo : vies de 9 evenements (2 de deux jours), comme la liste de Bayard
    random.seed(77)
    jours_tous = [(a, m, j) for a in range(1490, 1531) for m in range(1, 13)
                  for j in range(1, nb_jours(a, m) + 1)]
    tests = {c: t for c, _, _, t in REGLES}
    rares5 = [c for c in p if p[c] < 0.05]
    sans_f = [c for c in rares5 if not c.startswith("F")]
    N = 20000
    dist = [0] * 10
    d30 = d30m5 = ge3 = 0
    for _ in range(N):
        evts = []
        for i in range(9):
            d = random.choice(jours_tous)
            evts.append([d, decale(*d, 1)] if i < 2 else [d])
        n = sum(any(any(tests[c](*d) for d in e) for e in evts) for c in rares5)
        dist[min(n, 9)] += 1
        ge3 += n >= 3
        d30 += any(any(d[2] == 30 for d in e) for e in evts)
        d30m5 += any(any(d[2] == 30 and d[1] in (4, 6, 9, 11) for d in e) for e in evts)
    print(f"\nMonte-Carlo, {N} vies de 9 evenements (2 sur deux jours), regles rares (<5 %) = {rares5} :")
    print("  regles rares touchees : " + ", ".join(f"{i}: {100 * c / N:.1f} %" for i, c in enumerate(dist) if c))
    print(f"  au moins 3 regles rares : {100 * ge3 / N:.2f} %")
    print(f"  au moins un 30 : {100 * d30 / N:.1f} % ; au moins un 30 d'avril, juin, sept. ou nov. : {100 * d30m5 / N:.1f} %")
    print(f"  regles rares hors fetes {sans_f} : esperance pour 9 evts = "
          f"{sum(1 - (1 - p[c]) ** 11 for c in sans_f):.2f} (11 jours testes)")


if __name__ == "__main__":
    etape = sys.argv[1] if len(sys.argv) > 1 else "1"
    if etape == "1":
        etape1()
    else:
        etape2()
