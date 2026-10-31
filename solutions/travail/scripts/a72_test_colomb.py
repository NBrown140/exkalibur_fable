"""Les lieux de la vie de Colomb tombent-ils sur un point ou un tracé de la chaîne E1-E11 ?"""
from math import radians, degrees, sin, cos, asin, atan2, sqrt, acos, pi

R = 6371.0
def vec(p):
    la, lo = radians(p[0]), radians(p[1]); return (cos(la)*cos(lo), cos(la)*sin(lo), sin(la))
def dist(a, b):
    la1, lo1, la2, lo2 = map(radians, (*a, *b))
    h = sin((la2-la1)/2)**2 + cos(la1)*cos(la2)*sin((lo2-lo1)/2)**2
    return 2*R*asin(sqrt(h))
def cross(u, v): return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
def dot(u, v): return sum(x*y for x, y in zip(u, v))
def norm(u): n = sqrt(dot(u, u)); return tuple(x/n for x in u)
def xtrack(p, a, b):
    """distance au grand cercle (a,b), et position le long du segment (0..1 = entre a et b)"""
    n = norm(cross(vec(a), vec(b))); x = vec(p)
    d = abs(asin(max(-1, min(1, dot(n, x))))) * R
    # projection
    proj = norm(tuple(xi - dot(n, x)*ni for xi, ni in zip(x, n)))
    ab = acos(max(-1, min(1, dot(vec(a), vec(b)))))
    ap = atan2(dot(cross(vec(a), proj), n), dot(vec(a), proj))
    return d, ap/ab

CHAINE = {
    "Valence (pommeau)": (39.4757, -0.3753), "Urquhart": (57.3239, -4.4419),
    "León": (42.5994, -5.5668), "Montségur": (42.8756, 1.8325),
    "Tour de Londres": (51.5081, -0.0759), "Tintagel": (50.6681, -4.7600),
    "Silchester": (51.3570, -1.0830), "Westminster": (51.4994, -0.1273),
    "Stonehenge": (51.1789, -1.8262), "Carnac": (47.5930, -3.0820),
    "Battle": (50.9145, 0.4870), "Sainte-Chapelle": (48.8554, 2.3450),
    "Clairvaux": (48.1497, 4.7856), "Rennes": (48.1117, -1.6800),
    "Lorient": (47.7480, -3.3700), "Lincoln": (53.2343, -0.5361),
    "Payns": (48.3918, 3.9891), "Camors (croisée)": (47.8310, -3.0060),
    "Chartres": (48.4478, 1.4875), "Eilean Donan": (57.2740, -5.5161),
    "Machrie Moor": (55.5408, -5.3137), "Saint-Palais": (43.3289, -1.0331),
    "Grande-Chartreuse": (45.3650, 5.7930), "Tour d'Avalon": (45.4291, 6.0308),
    "Winchester": (51.0606, -1.3197),
}
TRACES = {
    "lame E1 Valence→Urquhart": ("Valence (pommeau)", "Urquhart"),
    "garde E1 León→Montségur": ("León", "Montségur"),
    "chemin royal E4 Tintagel→Westminster": ("Tintagel", "Westminster"),
    "E6 Tour de Londres→Battle→Ste-Chapelle": ("Battle", "Sainte-Chapelle"),
    "garde E7 Ste-Chapelle→Lorient": ("Sainte-Chapelle", "Lorient"),
    "E8 Cité→Payns (vers Jérusalem)": ("Sainte-Chapelle", "Payns"),
    "E9 Camors→Chartres": ("Camors (croisée)", "Chartres"),
    "E10 Eilean Donan→Machrie Moor": ("Eilean Donan", "Machrie Moor"),
    "E11 Saint-Palais→Avalon": ("Saint-Palais", "Tour d'Avalon"),
}
COLOMB = {
    "Calvi (citadelle, naissance revendiquée)": (42.5675, 8.7570),
    "Gênes (maison natale)": (44.4067, 8.9354),
    "Palos de la Frontera (départ 1492)": (37.2283, -6.8936),
    "La Rábida (monastère)": (37.2097, -6.9256),
    "Moguer": (37.2750, -6.8386), "Huelva": (37.2614, -6.9447),
    "Séville, cathédrale (tombeau)": (37.3858, -5.9931),
    "Séville, Cartuja (restes 1509-1536)": (37.4006, -6.0089),
    "Valladolid (mort 1506)": (41.6560, -4.7190),
    "Santa Fe (Capitulations)": (37.1886, -3.7189),
    "Grenade": (37.1760, -3.5990), "Cordoue": (37.8800, -4.7790),
    "Salamanque (junte)": (40.9650, -5.6640),
    "Barcelone (réception 1493)": (41.3840, 2.1777),
    "Lisbonne": (38.7139, -9.1394), "Porto Santo": (33.0700, -16.3400),
    "Baiona (retour de la Pinta)": (42.1200, -8.8500),
    "Cadix (2e voyage)": (36.5297, -6.2925),
    "Sanlúcar (3e voyage)": (36.7781, -6.3515), "Burgos": (42.3409, -3.7044),
    "Saint-Domingue (hors carte)": (18.4730, -69.8840),
}
print("Plus proches points de la chaîne :")
rows = []
for c, p in COLOMB.items():
    d, k = min((dist(p, q), k) for k, q in CHAINE.items())
    rows.append((d, c, k))
for d, c, k in sorted(rows)[:8]:
    print(f"  {d:7.1f} km  {c}  ↔  {k}")
print("\nPlus proches tracés (dans le segment, ou prolongé ≤ 50 %) :")
rows = []
for c, p in COLOMB.items():
    for t, (a, b) in TRACES.items():
        d, f = xtrack(p, CHAINE[a], CHAINE[b])
        if -0.5 <= f <= 1.5:
            rows.append((d, c, t, f))
for d, c, t, f in sorted(rows)[:10]:
    print(f"  {d:6.2f} km  {c}  ↔  {t}  (position {f:+.2f})")
print("\nBayard pour comparaison :")
B = (45.42341, 6.01857)
print(f"  château Bayard ↔ tour d'Avalon : {dist(B, CHAINE['Tour d\'Avalon']):.2f} km ; ↔ tracé E11 : {xtrack(B, CHAINE['Saint-Palais'], CHAINE['Tour d\'Avalon'])[0]:.2f} km")
