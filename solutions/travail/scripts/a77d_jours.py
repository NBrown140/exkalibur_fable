"""A77d : jours de semaine (calendrier julien) des dates essayées pour la rédaction.
Usage : python3 -I a77d_jours.py"""
J = ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche']

def jd(y, m, d):  # jour julien, calendrier julien
    a = (14 - m) // 12; y2 = y + 4800 - a; m2 = m + 12 * a - 3
    return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - 32083

def paques(y):  # comput julien
    a, b, c = y % 4, y % 7, y % 19
    d = (19 * c + 15) % 30; e = (2 * a + 4 * b - d + 34) % 7
    return y, (d + e + 114) // 31, (d + e + 114) % 31 + 1

MORT = jd(1524, 4, 30)
DATES = [
    (1521, 8, 13, 'lettre au roi, Mézières'), (1521, 8, 30, 'lettre « ce vendredy au soir », début du siège'),
    (1521, 9, 27, 'levée du siège de Mézières'), (1521, 10, 31, 'achat de Grignon et Saint-Maximin'),
    (1521, 11, 9, 'lettre au roi, Guise'), (1521, 12, 7, 'lettre au roi, Lyon'),
    (1522, 1, 17, 'départ de Grenoble pour Gênes'), (1522, 1, 22, 'lettre au roi, Gênes'),
    (1522, 1, 31, 'lettre au roi, Gênes'), (1522, 4, 27, 'La Bicoque'), (1522, 12, 12, 'quittance'),
    (1523, 2, 3, 'lettre à Montmorency'), (1523, 2, 23, 'lettre à Montmorency'), (1523, 3, 3, 'lettre à du Chastellard'),
    (1523, 7, 19, 'quittance'), (1522, 8, 24, 'lettre à Ventolet (si 1522)'), (1523, 8, 24, 'lettre à Ventolet (si 1523)'),
    (1523, 8, 31, 'quittance'), (1523, 9, 14, 'Bonnivet passe le Tessin'), (1523, 10, 24, 'montre de Cassano'),
    (1523, 10, 28, 'quittance'), (1523, 11, 1, 'quittance'), (1524, 1, 28, 'Robecco'),
    (1524, 2, 22, 'Chaire de saint Pierre'), (1524, 3, 25, 'Vendredi saint et Annonciation'),
    (1524, 4, 28, 'départ de Novare'), (1524, 4, 29, 'passage de la Sesia'), (1524, 4, 30, 'mort, testament'),
    (1522, 6, 29, 'saints Pierre et Paul'), (1523, 6, 29, 'saints Pierre et Paul'),
    (1522, 8, 1, 'saint Pierre aux liens'), (1523, 8, 1, 'saint Pierre aux liens'),
    (1523, 5, 8, 'saint Pierre de Tarentaise'), (1525, 2, 24, 'Pavie (témoins)'),
]
if __name__ == '__main__':
    for y, m, d, t in DATES:
        print(f'{d:02d}/{m:02d}/{y}  {J[jd(y, m, d) % 7]:9s} {MORT - jd(y, m, d):5d} j avant la mort  {t}')
    for y in (1521, 1522, 1523, 1524):
        p = paques(y); f = jd(*p) + 60
        fd = next((m, d) for m in (5, 6) for d in range(1, 32) if jd(y, m, d) == f)
        print(f'Pâques {y} : {p[2]:02d}/{p[1]:02d} ({J[jd(*p) % 7]}) ; Fête-Dieu : {fd[1]:02d}/{fd[0]:02d}')
