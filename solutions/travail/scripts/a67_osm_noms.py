"""A67 - Noms d'atouts dans OpenStreetMap (rayon 9 km autour de la tour d'Avalon).
Entree : reponse Overpass (nwr around:9000 avec name ~ noms d'atouts), telechargee par :
  curl -A ... --data-urlencode 'data=[out:json];nwr(around:9000,45.4291,6.0308)["name"~"Lune|Soleil|toile|Diable|Pendu|rmite|Force|Justice|ratrice|Empereur|Pape|Chariot|Roue|Monde|Jugement|rance|Mort|Maison.Dieu|Bateleur|Amoureux|Papesse|Lion|Aigle|Tarot|Atout|Fou|Juge|Ange|crevisse|Chien"];out center tags;'
Usage : python3 -I a67_osm_noms.py <tarot.json>
"""
import json, math, re, sys, itertools, unicodedata
T = (45.4291, 6.0308)
def geo(a, b):
    R = 6371008.8
    p1, p2 = math.radians(a[0]), math.radians(b[0]); dl = math.radians(b[1]-a[1])
    h = math.sin((p2-p1)/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    az = math.degrees(math.atan2(math.sin(dl)*math.cos(p2), math.cos(p1)*math.sin(p2)-math.sin(p1)*math.cos(p2)*math.cos(dl))) % 360
    return 2*R*math.asin(math.sqrt(h)), az
def norm(s): return re.sub(r"[^a-z]+", " ", unicodedata.normalize("NFD", s).encode("ascii","ignore").decode().lower())
ATOUT = [("III Imperatrice", r"\bimperatrice\b"), ("IV Empereur", r"\bempereur\b"), ("VI Amoureux", r"\bamoureux\b"),
         ("X Roue", r"\broue\b"), ("XI Force", r"\bforce\b"), ("VIII/XI Justice", r"\bjustice\b"),
         ("XIII Mort", r"\bmort(e|es|s)?\b"), ("XV Diable", r"\bdiable\b"), ("XVII Etoile", r"\betoile\b"),
         ("XVIII Lune", r"\blune\b"), ("XIX Soleil", r"\bsoleils?\b"), ("XXI Monde", r"\bmonde\b"),
         ("IX Hermite", r"\bh?ermite\b"), ("XII Pendu", r"\bpendu\b"), ("V Pape", r"\bpape\b"),
         ("icono lion", r"\blion\b"), ("icono aigle", r"\baigle\b")]
EXCL = r"monument aux morts|france|travail|terres de|gite de|epicerie|lunetterie|roue libre|atout conseils"
d = json.load(open(sys.argv[1])); seen = set(); hits = []
for e in d["elements"]:
    c = e.get("center") or {"lat": e.get("lat"), "lon": e.get("lon")}
    n = e["tags"].get("name", ""); nn = norm(n)
    if re.search(EXCL, nn): continue
    for k, rx in ATOUT:
        if re.search(rx, nn):
            key = (k, n)
            if key in seen: continue
            seen.add(key); p = (c["lat"], c["lon"]); dd, az = geo(T, p)
            hits.append((dd, k, n, p, az))
hits.sort()
for dd, k, n, p, az in hits:
    print("%-16s %-40s %.5f %.5f %6.0f m cap %5.1f" % (k, n[:40], p[0], p[1], dd, az))
print("\nPaires a 1 850 m +/- 1 % entre atouts differents :")
n = 0
for a, b in itertools.combinations(hits, 2):
    if a[1] == b[1]: continue
    dd, _ = geo(a[3], b[3])
    if abs(dd-1850) <= 18.5: print("  ", a[1], a[2], "<->", b[1], b[2], "%.0f m" % dd); n += 1
print("  total :", n)
