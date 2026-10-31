#!/usr/bin/env python3
"""A76c : jours de honte et de gloire de Bayard, couleurs, dates de rédaction.

Calendrier julien (en usage jusqu'en 1582). Pour chaque date : jour de la
semaine, planète du jour et ses correspondances (couleur héraldique, métal),
signe solaire tropical, âge de la Lune, rapport à Pâques, fête fixe usuelle.
Aussi : Vendredis saints 1495-1548 et années où le Vendredi saint tombe le
25 mars (jubilé du Puy).

Lancer : python3 -I a76c_jours_couleurs.py
"""
import math

JOURS = ["dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"]
# Semaine planétaire usuelle (dies Solis, Lunae, Martis...)
PLANETE = ["Soleil", "Lune", "Mars", "Mercure", "Jupiter", "Vénus", "Saturne"]
# Couleur héraldique de la planète (Sicile, Legh) ; métal alchimique
COUL_PLANETE = {"Soleil": "or", "Lune": "argent", "Mars": "gueules",
                "Mercure": "pourpre", "Jupiter": "azur", "Vénus": "sinople",
                "Saturne": "sable"}
METAL = {"Soleil": "or", "Lune": "argent", "Mars": "fer", "Mercure": "vif-argent",
         "Jupiter": "étain", "Vénus": "cuivre", "Saturne": "plomb"}
# Jours propres à Sicile (table de Cocheris, voir A28 § 2.1) : couleur -> jour
SICILE_JOUR_COUL = {"dimanche": "or", "lundi": "argent", "mercredi": "gueules",
                    "mardi": "azur", "jeudi": "sinople", "vendredi": "sable",
                    "samedi": "pourpre"}
SIGNES = ["Bélier", "Taureau", "Gémeaux", "Cancer", "Lion", "Vierge",
          "Balance", "Scorpion", "Sagittaire", "Capricorne", "Verseau", "Poissons"]
MAITRE = ["Mars", "Vénus", "Mercure", "Lune", "Soleil", "Mercure",
          "Vénus", "Mars", "Jupiter", "Saturne", "Saturne", "Jupiter"]

# Fêtes fixes usuelles du calendrier romain du XVIe siècle (sélection)
FETES = {
    (1, 18): "Chaire de saint Pierre à Rome",
    (2, 22): "Chaire de saint Pierre à Antioche",
    (2, 24): "saint Matthias (apôtre élu à la place de Judas, Ac 1,26)",
    (3, 25): "Annonciation",
    (4, 29): "saint Pierre martyr (de Vérone)",
    (4, 30): "veille des saints Philippe et Jacques",
    (5, 1): "saints Philippe et Jacques",
    (6, 29): "saints Pierre et Paul",
    (7, 6): "octave des saints Pierre et Paul",
    (8, 1): "saint Pierre aux liens",
    (9, 14): "Exaltation de la Sainte-Croix",
    (9, 15): "octave de la Nativité de la Vierge",
    (9, 26): "saints Cyprien et Justine",
    (9, 27): "saints Côme et Damien",
    (9, 29): "saint Michel",
    (12, 29): "saint Thomas Becket",
}


def jd_julien(a, m, j, h=12.0):
    """Jour julien d'une date du calendrier julien (Meeus, B = 0)."""
    if m <= 2:
        a -= 1
        m += 12
    return (math.floor(365.25 * (a + 4716)) + math.floor(30.6001 * (m + 1))
            + j - 1524.5 + h / 24.0)


def jds(jd):
    return int(math.floor(jd + 1.5)) % 7  # 0 = dimanche


def paques_julien(a):
    """Pâques julienne (Meeus)."""
    d = (19 * (a % 19) + 15) % 30
    e = (2 * (a % 4) + 4 * (a % 7) - d + 34) % 7
    m = (d + e + 114) // 31
    j = (d + e + 114) % 31 + 1
    return m, j


def longitude_soleil(jd):
    t = (jd - 2451545.0) / 36525.0
    l0 = 280.46646 + 36000.76983 * t
    m = math.radians(357.52911 + 35999.05029 * t)
    c = ((1.914602 - 0.004817 * t) * math.sin(m) + 0.019993 * math.sin(2 * m)
         + 0.000289 * math.sin(3 * m))
    return (l0 + c) % 360.0


def phase_vraie(k):
    """JDE d'une nouvelle lune (k entier) ou pleine lune (k + 0,5), Meeus ch. 49,
    termes principaux (erreur de l'ordre de quelques minutes)."""
    t = k / 1236.85
    jde = (2451550.09766 + 29.530588861 * k + 0.00015437 * t * t)
    e = 1 - 0.002516 * t
    m = math.radians((2.5534 + 29.10535670 * k) % 360)
    mp = math.radians((201.5643 + 385.81693528 * k + 0.0107582 * t * t) % 360)
    f = math.radians((160.7108 + 390.67050284 * k) % 360)
    om = math.radians((124.7746 - 1.56375588 * k) % 360)
    if abs(k - round(k)) < 1e-9:  # nouvelle lune
        corr = (-0.40720 * math.sin(mp) + 0.17241 * e * math.sin(m)
                + 0.01608 * math.sin(2 * mp) + 0.01039 * math.sin(2 * f)
                + 0.00739 * e * math.sin(mp - m) - 0.00514 * e * math.sin(mp + m)
                + 0.00208 * e * e * math.sin(2 * m) - 0.00111 * math.sin(mp - 2 * f)
                - 0.00057 * math.sin(mp + 2 * f) + 0.00056 * e * math.sin(2 * mp + m)
                - 0.00042 * math.sin(3 * mp) + 0.00042 * e * math.sin(m + 2 * f)
                + 0.00038 * e * math.sin(m - 2 * f) - 0.00024 * e * math.sin(2 * mp - m)
                - 0.00017 * math.sin(om))
    else:  # pleine lune
        corr = (-0.40614 * math.sin(mp) + 0.17302 * e * math.sin(m)
                + 0.01614 * math.sin(2 * mp) + 0.01043 * math.sin(2 * f)
                + 0.00734 * e * math.sin(mp - m) - 0.00515 * e * math.sin(mp + m)
                + 0.00209 * e * e * math.sin(2 * m) - 0.00111 * math.sin(mp - 2 * f)
                - 0.00057 * math.sin(mp + 2 * f) + 0.00056 * e * math.sin(2 * mp + m)
                - 0.00042 * math.sin(3 * mp) + 0.00042 * e * math.sin(m + 2 * f)
                + 0.00038 * e * math.sin(m - 2 * f) - 0.00024 * e * math.sin(2 * mp - m)
                - 0.00017 * math.sin(om))
    return jde + corr


def lune(jd):
    """Âge de la Lune (jours depuis la nouvelle lune) et écart à la pleine lune la plus proche."""
    k = math.floor((jd - 2451550.09766) / 29.530588861)
    nl = phase_vraie(k)
    while nl > jd:
        k -= 1
        nl = phase_vraie(k)
    while phase_vraie(k + 1) <= jd:
        k += 1
        nl = phase_vraie(k)
    pl = min((phase_vraie(k - 0.5), phase_vraie(k + 0.5), phase_vraie(k + 1.5)),
             key=lambda x: abs(x - jd))
    return jd - nl, jd - pl


def saison(a, m, j):
    pm, pj = paques_julien(a)
    jp = jd_julien(a, pm, pj)
    d = round(jd_julien(a, m, j) - jp)
    if -46 <= d < -7:
        s = "Carême"
    elif -7 <= d < 0:
        s = "Semaine sainte"
    elif 0 <= d < 7:
        s = "octave de Pâques"
    elif 7 <= d < 49:
        s = "temps pascal"
    elif 49 <= d <= 49 + 6:
        s = "octave de Pentecôte"
    else:
        s = "hors temps pascal"
    return d, s, (pm, pj)


def fiche(nom, a, m, j):
    jd = jd_julien(a, m, j)
    w = jds(jd)
    pl = PLANETE[w]
    ls = longitude_soleil(jd)
    sg = int(ls // 30)
    age, ecart_pl = lune(jd)
    d, s, (pm, pj) = saison(a, m, j)
    return {
        "nom": nom, "date": f"{j:02d}/{m:02d}/{a}", "jour": JOURS[w],
        "planete": pl, "couleur_planete": COUL_PLANETE[pl], "metal": METAL[pl],
        "couleur_jour_sicile": SICILE_JOUR_COUL[JOURS[w]],
        "signe": f"{SIGNES[sg]} {ls % 30:.0f}°", "maitre_signe": MAITRE[sg],
        "couleur_signe": COUL_PLANETE[MAITRE[sg]],
        "age_lune": round(age, 1), "ecart_pleine_lune": round(ecart_pl, 1),
        "paques": f"{pj:02d}/{pm:02d}", "j_depuis_paques": d, "saison": s,
        "fete": FETES.get((m, j), "-"), "quantieme_30": j == 30,
    }


EVENEMENTS = [
    ("Crucifixion (tradition, 3 avril 33)", 33, 4, 3),
    ("Crucifixion (variante, 7 avril 30)", 30, 4, 7),
    ("Fornoue", 1495, 7, 6),
    ("Garigliano (bataille, défaite française)", 1503, 12, 29),
    ("Agnadel", 1509, 5, 14),
    ("Brescia (assaut, Bayard blessé)", 1512, 2, 19),
    ("Ravenne", 1512, 4, 11),
    ("Marignan, 1er jour", 1515, 9, 13),
    ("Marignan, 2e jour", 1515, 9, 14),
    ("Adoubement de François Ier (tradition)", 1515, 9, 15),
    ("Mézières, siège mis (AD Ardennes)", 1521, 8, 30),
    ("Mézières, vendredi 13", 1521, 9, 13),
    ("Mézières, Exaltation de la Croix", 1521, 9, 14),
    ("Mézières, nuit de la levée (26)", 1521, 9, 26),
    ("Mézières, levée du siège (27)", 1521, 9, 27),
    ("Saints Pierre et Paul 1522", 1522, 6, 29),
    ("Saints Pierre et Paul 1523", 1523, 6, 29),
    ("Vendredi saint = Annonciation 1524", 1524, 3, 25),
    ("Veille de la mort (saint Pierre martyr)", 1524, 4, 29),
    ("Mort de Bayard, Sesia", 1524, 4, 30),
    ("Pavie (La Palice, La Trémoille)", 1525, 2, 24),
]


def main():
    cles = ["date", "jour", "planete", "couleur_planete", "metal",
            "couleur_jour_sicile", "signe", "couleur_signe", "age_lune",
            "ecart_pleine_lune", "j_depuis_paques", "saison", "fete"]
    for nom, a, m, j in EVENEMENTS:
        f = fiche(nom, a, m, j)
        print(f"== {nom}")
        print("   " + " | ".join(f"{k}={f[k]}" for k in cles))
    print()
    print("Vendredis saints 1495-1548 (julien) :")
    lignes = []
    for a in range(1495, 1549):
        pm, pj = paques_julien(a)
        jp = jd_julien(a, pm, pj) - 2
        # retrouver la date julienne du Vendredi saint
        for m in (3, 4):
            for j in range(1, 32):
                try:
                    if abs(jd_julien(a, m, j) - jp) < 0.01:
                        lignes.append(f"{a}: {j:02d}/{m:02d}")
                except ValueError:
                    pass
    print("   " + " ; ".join(lignes))
    print()
    puy = []
    for a in range(1400, 1583):
        pm, pj = paques_julien(a)
        if (pm, pj) == (3, 27):
            puy.append(a)
    print("Vendredi saint le 25 mars (Pâques le 27 mars), 1400-1582 :", puy)


if __name__ == "__main__":
    main()
