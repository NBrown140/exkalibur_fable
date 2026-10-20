"""A67 - Noms d'atouts du tarot dans la toponymie autour de la tour d'Avalon.
Lit les lieux-dits du cadastre Etalab (18 communes a moins de 9 km) et les
toponymes BD TOPO deja telecharges ; cherche les noms des 22 atouts et les
motifs de leur iconographie ; teste les paires a 1 850 m +/- 1 %.
Usage : python3 -I a67_toponymes.py <dossier_scratchpad>
"""
import gzip, json, math, re, sys, unicodedata, itertools, os

S = sys.argv[1]
T = (45.4291, 6.0308)
K1 = (45.42337, 6.04166)

def geo(a, b):
    R = 6371008.8
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dl = math.radians(b[1] - a[1]); dp = p2 - p1
    h = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    d = 2*R*math.asin(math.sqrt(h))
    az = math.degrees(math.atan2(math.sin(dl)*math.cos(p2),
         math.cos(p1)*math.sin(p2) - math.sin(p1)*math.cos(p2)*math.cos(dl))) % 360
    return d, az

def norm(s):
    s = unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]+", " ", s).strip()

def centroid(g):
    pts = []
    def walk(c):
        if isinstance(c[0], (int, float)): pts.append(c)
        else:
            for x in c: walk(x)
    walk(g["coordinates"])
    return sum(p[1] for p in pts)/len(pts), sum(p[0] for p in pts)/len(pts)

# atouts (tarot de Marseille, Besancon, Rider-Waite, Minchiate) et iconographie
MOTS = {
 "I Bateleur": r"\b(bateleur|basteleur|jongleur|gobelets?)\b",
 "II Papesse/Junon": r"\b(papesse|junon)\b",
 "III Imperatrice": r"\b(imperatrice|emperiere|imperiale?)\b",
 "IV Empereur": r"\b(empereur|emperor)\b",
 "V Pape/Jupiter": r"\b(pape|papes|pope|jupiter)\b",
 "VI Amoureux": r"\b(amoureux|amour|amants?)\b",
 "VII Chariot": r"\b(chariot|char)\b",
 "VIII/XI Justice": r"\b(justice|justices)\b",
 "IX Hermite": r"\b(h?ermite|h?ermitage|h?ermites)\b",
 "X Roue": r"\b(roue|roues|fortune)\b",
 "XI Force": r"\b(force|forces)\b",
 "XII Pendu": r"\b(pendu|pendus|potence|gibet|fourches)\b",
 "XIII Mort": r"\b(mort|morte|morts|faucheur)\b",
 "XIV Temperance": r"\b(temperance)\b",
 "XV Diable": r"\b(diable|diables|demon)\b",
 "XVI Maison-Dieu/Tour": r"\b(maison dieu|maison de dieu|foudre)\b",
 "XVII Etoile": r"\b(etoile|etoiles)\b",
 "XVIII Lune": r"\b(lune|lunes)\b",
 "XIX Soleil": r"\b(soleil|soleils)\b",
 "XX Jugement": r"\b(jugement|juge)\b",
 "XXI Monde": r"\b(monde)\b",
 "Mat/Fou/Excuse": r"\b(mat|fou|fous|folle|excuse)\b",
 "icono: lion": r"\b(lion|lions)\b",
 "icono: aigle": r"\b(aigle|aigles)\b",
 "icono: ange/trompette": r"\b(ange|anges|trompette)\b",
 "icono: chien/loup": r"\b(chien|chiens|loup|loups)\b",
 "icono: ecrevisse": r"\b(ecrevisse|ecrevisses)\b",
 "jeu: atout/tarot/carte": r"\b(atout|atouts|tarot|tarots|carte|cartes)\b",
 "jeu: figures": r"\b(roi|reine|dame|cavalier|valet)\b",
}

rows = []
for f in sorted(os.listdir(os.path.join(S, "dl/ld"))):
    if not f.endswith(".json.gz"): continue
    try:
        d = json.load(gzip.open(os.path.join(S, "dl/ld", f)))
    except Exception:
        continue
    for x in d["features"]:
        n = x["properties"].get("nom")
        if not n: continue
        rows.append(("cadastre " + f[:5], n, centroid(x["geometry"])))
for f in ("topo_lieu_dit_non_habite", "topo_zone_d_habitation", "topo_detail_orographique", "topo_cours_d_eau"):
    d = json.load(open(os.path.join(S, f + ".json")))
    for x in d["features"]:
        n = x["properties"].get("toponyme")
        if n and x.get("geometry"):
            rows.append(("BDTOPO " + f[5:], n, centroid(x["geometry"])))

print("toponymes lus :", len(rows), "dont noms distincts :", len(set(norm(r[1]) for r in rows)))
hits = []
for src, n, p in rows:
    nn = norm(n)
    for k, rx in MOTS.items():
        if re.search(rx, nn):
            d, az = geo(T, p)
            hits.append((k, n, src, p, d, az))
hits.sort(key=lambda h: (h[0], h[4]))
print("\n%-26s %-36s %-26s %-20s %8s %6s" % ("motif", "nom", "source", "position", "d tour", "cap"))
for k, n, src, p, d, az in hits:
    if d < 9000:
        print("%-26s %-36s %-26s %.5f %.5f %7.0f m %5.1f" % (k, n[:36], src, p[0], p[1], d, az))

# paires a 1 850 m +/- 1 % entre deux toponymes d'atouts differents (hors iconographie)
at = [h for h in hits if not h[0].startswith(("icono", "jeu")) and h[4] < 9000]
print("\nPaires d'atouts a 1 850 m +/- 1 % :")
for a, b in itertools.combinations(at, 2):
    if a[0] == b[0]: continue
    d, az = geo(a[3], b[3])
    if abs(d - 1850) <= 18.5:
        print("  %s (%s) <-> %s (%s) : %.0f m" % (a[0], a[1], b[0], b[1], d))
