"""A67 - Variantes d'ordre des atouts : que deviennent les 3e, 8e, 11e, 13e et 16e ?
Et quel angle / rayon donne un cadran de N positions (corde III-XI = 1 850 m).
Usage : python3 -I a67_variantes.py
"""
import math
JEUX = {
 "Marseille (type C, XVIIe s.)": ["Mat (sans numero)", "Bateleur", "Papesse", "Imperatrice", "Empereur", "Pape", "Amoureux", "Chariot",
     "Justice", "Hermite", "Roue de Fortune", "Force", "Pendu", "XIII (sans nom, la Mort)", "Temperance", "Diable",
     "Maison-Dieu", "Etoile", "Lune", "Soleil", "Jugement", "Monde"],
 "Besancon (XVIIIe s.)": ["Mat", "Bateleur", "Junon", "Imperatrice", "Empereur", "Jupiter", "Amoureux", "Chariot", "Justice",
     "Hermite", "Roue", "Force", "Pendu", "Mort", "Temperance", "Diable", "Maison-Dieu", "Etoile", "Lune", "Soleil", "Jugement", "Monde"],
 "Rider-Waite (1909)": ["Fool", "Magician", "High Priestess", "Empress", "Emperor", "Hierophant", "Lovers", "Chariot", "Strength",
     "Hermit", "Wheel", "Justice", "Hanged Man", "Death", "Temperance", "Devil", "Tower", "Star", "Moon", "Sun", "Judgement", "World"],
 "Minchiate (Florence, 41 atouts)": ["Matto", "Papa uno", "Imperatrice", "Imperatore", "Papa", "Amore", "Temperanza", "Fortezza",
     "Giustizia", "Ruota", "Carro", "Gobbo / Tempo", "Appeso", "Morte", "Diavolo", "Casa del Diavolo", "Speranza"],
 "Tarot nouveau (Wust/Grimaud, fin XIXe)": ["Excuse", "Petit (individu)", "Enfance", "Jeunesse", "Maturite", "Vieillesse", "Matin",
     "Apres-midi", "Soir", "Nuit", "Terre/Air", "Eau/Feu (canotage / pique-nique)", "Danse", "Achats", "Grand air", "Arts", "Printemps"],
}
print("%-40s | %-14s | %-12s | %-34s | %-26s | %-16s" % ("jeu", "III", "VIII", "XI", "XIII", "XVI"))
for j, L in JEUX.items():
    g = lambda k: L[k] if k < len(L) else "-"
    print("%-40s | %-14s | %-12s | %-34s | %-26s | %-16s" % (j, g(3), g(8), g(11), g(13), g(16)))
print("\nCadrans (III et XI a 8 positions d'ecart, corde 1 850 m) :")
for N, lab in ((21, "21 atouts numerotes"), (22, "22 arcanes majeurs (Mat compris)"), (24, "24 sieges / 24 h"),
               (25, "Winchester 24 + Arthur"), (41, "Minchiate 0-40"), (78, "78 cartes")):
    th = 8*360/N; R = 1850/(2*math.sin(math.radians(th/2)))
    print("  N=%2d %-34s angle %6.2f deg (demi-angle %5.2f), rayon %6.1f m" % (N, lab, th, th/2, R))
print("  rangee lineaire : pas = 1850/8 = %.2f m ; III a 3, 2 ou 1 pas du depart selon que le depart est le Mat, le I ou le II" % (1850/8))
