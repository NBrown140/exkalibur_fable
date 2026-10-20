"""A68 - Tables : date -> azimut du premier rayon ; cibles -> dates ; dates candidates du « jour dernier ».
Entrée : lever_2026.json (a68_lever.py) ; sortie : tables imprimées + a68_tables.json.
Usage : python3 -I a68_analyse.py <dossier>
"""
import datetime, json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a68_lever as L

D = sys.argv[1]
R = json.load(open(os.path.join(D, "lever_2026.json")))
CONF = ["tour+10/MNT", "tour+10/MNS", "tour+25/MNS", "rue+1,7/MNT"]
ORIG = {"tour": (45.42892, 6.03100), "rue": (45.42977, 6.03118)}


def azd(o, la, lo):
    ola, olo = ORIG[o]
    x = (lo - olo) * 111320 * math.cos(math.radians((la + ola) / 2)); y = (la - ola) * 111132
    return (math.degrees(math.atan2(x, y)) + 360) % 360, math.hypot(x, y)


TARGETS = {
    "Tire-Loup (BD TOPO)": (45.42679, 6.05105), "Tire-Loup (lieu-dit cadastral)": (45.42589, 6.05370),
    "K1": (45.42337, 6.04166), "K2": (45.42204, 6.04783), "K4": (45.41707, 6.05150), "N1": (45.41630, 6.05584),
    "K7": (45.41856, 6.04873), "la Grande Côte (crête)": (45.42374, 6.05219), "le Crêt Brûlé": (45.41274, 6.05758),
    "Côte Rochat (crête)": (45.42721, 6.06227), "Croix-Saint-André (lieu-dit)": (45.41751, 6.05991),
    "ruisseau de Tapon (BD TOPO)": (45.42965, 6.05384), "J23 (Tire-Loup, piste)": (45.42695, 6.05477),
    "J28 (trouée 500 m²)": (45.42805, 6.05732), "J30 (bout de piste, Tapon)": (45.42548, 6.05786),
}
days = [d[0] for d in R[CONF[0]]["jours"]]
out = {"mensuel": [], "cibles": {}, "dates": []}
print("## Table mensuelle (azimut du premier rayon, heure UT)")
for i, d in enumerate(days):
    if d[8:] in ("01", "11", "21"):
        row = [d] + [R[c]["jours"][i][1] for c in CONF] + [R["tour+10/MNS"]["jours"][i][2]]
        out["mensuel"].append(row); print(row)
print("\n## Cibles -> dates (|écart| <= 0,5 deg)")
for nm, (la, lo) in TARGETS.items():
    rec = {}
    for c in CONF:
        o = c.split("+")[0]
        a, dist = azd(o, la, lo)
        hits = [(days[i], R[c]["jours"][i][1]) for i in range(len(days)) if abs(R[c]["jours"][i][1] - a) <= 0.5]
        # regroupe en fenêtres
        win = []
        for dd, az in hits:
            if win and (datetime.date.fromisoformat(dd) - datetime.date.fromisoformat(win[-1][1])).days <= 1:
                win[-1][1] = dd
            else:
                win.append([dd, dd])
        rec[c] = dict(az=round(a, 1), d=round(dist), fenetres=[f"{w[0][5:]}→{w[1][5:]}" for w in win])
    out["cibles"][nm] = rec
    print(nm, {c: (v["az"], v["d"], v["fenetres"]) for c, v in rec.items()})

# dates candidates : (libellé, année, mois, jour, julien ?)
DATES = [
    ("1er janvier", 2026, 1, 1, False), ("Épiphanie", 2026, 1, 6, False), ("Chandeleur", 2026, 2, 2, False),
    ("Équinoxe de printemps 2025", 2025, 3, 20, False), ("Équinoxe de printemps 2026", 2026, 3, 20, False),
    ("21 mars (équinoxe du comput)", 2026, 3, 21, False), ("Annonciation 25 mars", 2026, 3, 25, False),
    ("Rameaux 2025", 2025, 4, 13, False), ("Vendredi saint 2025", 2025, 4, 18, False), ("Pâques 2025", 2025, 4, 20, False),
    ("Rameaux 2026", 2026, 3, 29, False), ("Vendredi saint 2026", 2026, 4, 3, False), ("Pâques 2026", 2026, 4, 5, False),
    ("Remise des coffrets 22 mai 2025", 2025, 5, 22, False), ("FAQ 8, 4 juin 2026", 2026, 6, 4, False),
    ("Solstice d'été", 2026, 6, 21, False), ("Saint-Jean 24 juin", 2026, 6, 24, False),
    ("Saint Loup de Troyes 29 juillet", 2026, 7, 29, False), ("Saint Loup de Sens 1er septembre", 2026, 9, 1, False),
    ("Équinoxe d'automne 2025", 2025, 9, 22, False), ("Équinoxe d'automne 2026", 2026, 9, 23, False),
    ("Toussaint", 2026, 11, 1, False), ("Saint André 30 novembre", 2026, 11, 30, False),
    ("Solstice d'hiver", 2026, 12, 21, False), ("Noël", 2026, 12, 25, False), ("31 décembre", 2026, 12, 31, False),
    ("Mort de Bayard 30 avril 1524 (julien)", 1524, 4, 30, True), ("Vendredi saint 1524 (25 mars julien)", 1524, 3, 25, True),
    ("Pâques 1524 (27 mars julien)", 1524, 3, 27, True), ("Marignan 14 sept. 1515 (julien)", 1515, 9, 14, True),
    ("Mézières, levée du siège 27 sept. 1521 (julien)", 1521, 9, 27, True), ("Garigliano 29 déc. 1503 (julien)", 1503, 12, 29, True),
]
print("\n## Dates candidates")
for lab, y, m, d, jul in DATES:
    row = {"date": lab}
    if jul:
        jd = L.S.jd_from_date(y, m, d, 12.0, julian=True); gy, gm, gd = L.S.date_from_jd(jd)
        # date grégorienne proleptique équivalente (même jour julien)
        g = datetime.date(2000, 1, 1) + datetime.timedelta(days=round(jd - L.S.jd_from_date(2000, 1, 1, 12.0)))
        row["gregorien"] = g.isoformat()
    for c in CONF:
        o = c.split("+")[0]; la, lo = ORIG[o]
        r = L.first_ray(R[c]["horizon"], la, lo, y, m, d, julian=jul)
        row[c] = (round(r[0], 1), f"{int(r[1]):02d}:{int(r[1] % 1 * 60):02d}") if r else None
    out["dates"].append(row); print(row)
json.dump(out, open(os.path.join(D, "a68_tables.json"), "w"), ensure_ascii=False, indent=1)
