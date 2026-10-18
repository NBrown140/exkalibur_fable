"""A30 — dérivation de l'angle d'E11 : table de Winchester (modèles + mesures A21), expressions de π,
cartes à jouer, figure des six C. Sphère de 6 371 km (MyMaps) ; cible géodésique 64,97-65,0°,
cible écran (loxodromie Web Mercator) 67,41°.
uv run --with pyproj --with numpy python -I a30_angles.py
"""
import math, itertools, json, os
from pyproj import Geod

G = Geod(a=6371000, b=6371000)          # sphère MyMaps
SP = (43.3292, -1.0325)                   # Saint-Palais (lat, lon)
AVALON = (45.4291, 6.0308)
BAYARD = (45.4234, 6.0186)
D = 193.125 * math.pi                     # 606,72 km

def inv(a, b):
    az, _, d = G.inv(a[1], a[0], b[1], b[0]); return az % 360, d / 1000
def fwd(a, az, km):
    lon, lat, _ = G.fwd(a[1], a[0], az, km * 1000); return lat, lon
def merc(p):
    return math.radians(p[1]), math.log(math.tan(math.pi / 4 + math.radians(p[0]) / 2))
def screen_az(a, b):
    xa, ya = merc(a); xb, yb = merc(b); return math.degrees(math.atan2(xb - xa, yb - ya)) % 360
def loxo(a, az, km):
    """point à km le long d'une loxodromie (cap constant) depuis a."""
    phi1, lam1 = map(math.radians, a); th = math.radians(az); delta = km / 6371
    dphi = delta * math.cos(th); phi2 = phi1 + dphi
    dpsi = math.log(math.tan(math.pi / 4 + phi2 / 2) / math.tan(math.pi / 4 + phi1 / 2))
    q = dphi / dpsi if abs(dpsi) > 1e-12 else math.cos(phi1)
    lam2 = lam1 + delta * math.sin(th) / q
    return math.degrees(phi2), math.degrees(lam2)

T_GEO = inv(SP, AVALON)[0]; T_GEO_B = inv(SP, BAYARD)[0]
T_SCR = screen_az(SP, AVALON)
print(f"Cibles : géodésique SP->Avalon {T_GEO:.3f}°, SP->Bayard {T_GEO_B:.3f}° ; écran SP->Avalon {T_SCR:.3f}°")
print(f"Distances : SP->Avalon {inv(SP,AVALON)[1]:.2f} km, SP->Bayard {inv(SP,BAYARD)[1]:.2f} km, D·pi = {D:.2f} km\n")

def arrivee(cap):
    g = fwd(SP, cap, D); s = loxo(SP, cap, D)
    return (inv(g, AVALON)[1], inv(g, BAYARD)[1], inv(s, AVALON)[1], inv(s, BAYARD)[1])

def near(v, tol=0.5):
    out = []
    for name, t in (("géo", T_GEO), ("écran", T_SCR)):
        d = abs((v - t + 180) % 360 - 180)
        if d <= tol: out.append((name, d))
    return out

# ----------------------------------------------------------------------------- A. Table de Winchester
WIN = ["galahallt", "launcelot deulake", "gauen", "pcyvale", "lyonell", "trystram delyens", "garethe", "bedwere",
       "blubrys", "lacotemale tayle", "lucane", "plomyd", "lamorak", "bors de ganys", "safer", "pelleus", "kay",
       "ectorde marys", "dagonet", "degore", "brumear", "lybyus dysconyus", "alynore", "mordrede"]
CAND = {1: "Galaad (1er, à dextre du roi)", 2: "Lancelot (valet de trèfle)", 4: "Perceval (secteur qui contient 65°)",
        18: "Hector de Maris (valet de carreau)", 24: "Mordred (24e, dernier nom, à senestre du roi)"}
cells_path = "/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/bdddf0bf-827c-4aff-b713-5a21a862a9f6/scratchpad/chantier4/work/cells.json"
measured = json.load(open(cells_path)) if os.path.exists(cells_path) else []

def models():
    """rend {modèle: {n: (lo, mid, hi)}} dans le sens horaire vu de face, roi à 0°."""
    out = {}
    # 24 secteurs égaux, roi = limite 0° (sans secteur du roi)
    out["24 secteurs, roi = limite"] = {n: ((n - 1) * 15, (n - 0.5) * 15, n * 15) for n in range(1, 25)}
    # 24 secteurs égaux, roi au centre du 1er secteur (Galaad = 2e)... variante : roi occupe une place (24 chevaliers + roi = 25)
    out["25 secteurs de 14,4°, roi centré"] = {n: (7.2 + (n - 1) * 14.4, 7.2 + (n - 0.5) * 14.4, 7.2 + n * 14.4) for n in range(1, 25)}
    # 26 divisions, roi = 2 (structure réelle, A21) : chevaliers de 13,846°
    s = 360 / 26
    out["26 divisions, roi = 2"] = {n: (s + (n - 1) * s, s + (n - 0.5) * s, s + n * s) for n in range(1, 25)}
    if measured:
        out["table réelle (A21, photo 2014)"] = {c["n"]: (c["lo"], c["mid"], c["hi"]) for c in measured}
        out["table réelle, centroïde d'encre"] = {c["n"]: (c["ink_lo"], c["ink"], c["ink_hi"]) for c in measured}
    return out

print("=== A. Table de Winchester : rayons des candidats, roi = 0° (nord), sens horaire et antihoraire ===")
hits = []; ntests = 0
for mname, m in models().items():
    for n, label in CAND.items():
        lo, mid, hi = m[n]
        for pos, v in (("bord bas", lo), ("centre", mid), ("bord haut", hi)):
            for sense, val in (("horaire", v % 360), ("antihoraire", (-v) % 360)):
                for rot_name, rot in (("roi N", 0), ("roi E", 90), ("roi S", 180), ("roi O", 270)):
                    ntests += 1
                    vv = (val + rot) % 360
                    for cname, d in near(vv, 0.5):
                        hits.append((d, vv, cname, mname, label, pos, sense, rot_name))
print(f"{ntests} valeurs testées (5 modèles x 5 candidats x 3 positions x 2 sens x 4 orientations), "
      f"attendu par hasard à ±0,5° des 2 cibles : {ntests*2/360:.1f}")
for h in sorted(hits):
    print(f"  écart {h[0]:.2f}° : {h[1]:.2f}° ({h[2]}) <- {h[3]} ; {h[4]} ; {h[5]} ; {h[6]} ; {h[7]}")
print("Rayons 'naturels' (roi au nord, sens horaire, centres) :")
for mname, m in models().items():
    print("  " + mname + " : " + ", ".join(f"{CAND[n].split(' ')[0]} {m[n][1]:.1f}°" for n in CAND))
# secteur qui contient la cible
for mname, m in models().items():
    for n, (lo, mid, hi) in m.items():
        if lo <= T_GEO <= hi: print(f"  {mname}: 65° géodésique tombe dans la cellule {n} ({WIN[n-1]}) [{lo:.1f}-{hi:.1f}]")
        if lo <= T_SCR <= hi: print(f"  {mname}: 67,4° écran tombe dans la cellule {n} ({WIN[n-1]}) [{lo:.1f}-{hi:.1f}]")

# ----------------------------------------------------------------------------- B. Expressions de pi
print("\n=== B. Expressions simples de pi (et des nombres du jeu) proches de 65,0° ou 67,4° ===")
K = {"pi": math.pi, "phi": (1 + 5 ** .5) / 2, "e": math.e, "1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7,
     "8": 8, "9": 9, "10": 10, "11": 11, "12": 12, "13": 13, "15": 15, "16": 16, "24": 24, "25": 25, "26": 26,
     "32": 32, "52": 52, "90": 90, "180": 180, "360": 360, "D": 193.125, "Dpi": 193.125 * math.pi}
OPS = {"+": lambda a, b: a + b, "-": lambda a, b: a - b, "*": lambda a, b: a * b, "/": lambda a, b: a / b if b else None}
vals = {}
def add(expr, v):
    if v is None or not math.isfinite(v): return
    v = v % 360 if -1e6 < v < 1e6 else None
    if v is None: return
    vals.setdefault(round(v, 6), expr)
for a, b in itertools.product(K, repeat=2):
    for o, f in OPS.items():
        v = f(K[a], K[b]); add(f"{a}{o}{b}", v)
        if v is None: continue
        for c in K:
            for o2, f2 in OPS.items():
                add(f"({a}{o}{b}){o2}{c}", f2(v, K[c])); add(f"{c}{o2}({a}{o}{b})", f2(K[c], v))
# conversions radians <-> degrés
for a in K:
    add(f"{a} rad en degrés", math.degrees(K[a])); add(f"{a}° en 'radians x 100'", math.radians(K[a]) * 100)
with_pi = {v: e for v, e in vals.items() if "pi" in e}
print(f"{len(vals)} valeurs distinctes (mod 360), dont {len(with_pi)} contenant pi.")
for label, pool in (("avec pi", with_pi), ("toutes", vals)):
    band = [v for v in pool if 30 <= v <= 120]
    dens = len(band) / 90  # valeurs par degré dans la bande
    for cname, t, tol in (("65,0 géo", T_GEO, 0.1), ("67,4 écran", T_SCR, 0.1), ("65,0 géo", T_GEO, 0.5), ("67,4 écran", T_SCR, 0.5)):
        ok = sorted((abs(v - t), v, pool[v]) for v in pool if abs(v - t) <= tol)
        print(f"  [{label}] cible {cname} ±{tol}° : {len(ok)} trouvées, {dens*2*tol:.1f} attendues par densité locale")
        for d, v, e in ok[:12]: print(f"      {v:8.3f}  {e}")

# ----------------------------------------------------------------------------- C. Cartes à jouer
print("\n=== C. Cartes à jouer : angle d'un valet dans un cercle de cartes ===")
rows = []
for deck, ranks in (("52 cartes (A,2..10,V,D,R)", 13), ("32 cartes (7..10,V,D,R,A)", 8), ("56 (tarot, 14 par couleur)", 14),
                    ("78 (tarot complet)", 78), ("48 (sans les 10 ?)", 12)):
    N = ranks * 4 if ranks in (13, 8, 14, 12) else 78
    for suit_i, suit in enumerate(("coeur", "carreau", "trèfle", "pique")):
        for rank_name, r in (("valet", {13: 11, 8: 5, 14: 11, 12: 11, 78: 11}[ranks]), ("cavalier", {13: None, 8: None, 14: 12, 12: None, 78: 12}[ranks])):
            if r is None: continue
            pos = suit_i * ranks + r
            for base, ang in (("position/N·360", pos * 360 / N), ("(pos-1)/N·360", (pos - 1) * 360 / N),
                              ("pos-½", (pos - .5) * 360 / N), ("rang seul/N", r * 360 / N), ("rang/ranks", r * 360 / ranks)):
                rows.append((ang % 360, f"{deck} ; {rank_name} de {suit} ({base})"))
for v in (11, 12, 13, 14): rows.append(((v * 360 / 52) % 360, f"{v}/52·360")); rows.append(((v * 360 / 13) % 360, f"{v}/13·360")); rows.append((v * 360 / 32 % 360, f"{v}/32·360"))
rows.append((360 / 11, "360/11")); rows.append((2 * 360 / 11, "2·360/11")); rows.append((360 / 52 * 9.4, "9,4 cartes de 6,92°"))
print(f"{len(rows)} valeurs ; attendu à ±0,5° des deux cibles : {len(rows)*2/360:.2f}")
for v, e in sorted(rows):
    for cname, d in near(v, 1.0): print(f"  {v:7.2f} ({cname}, écart {d:.2f}) <- {e}")
print("  valeurs principales : " + ", ".join(f"{v:.1f}" for v, e in sorted(set(rows)) if "coeur" in e and "position/N" in e or "rang" in e and "coeur" in e))

# ----------------------------------------------------------------------------- E. Les six C
print("\n=== E. Les six C : cercle, angles, directions ===")
C = {"Clermont": (45.7787, 3.0866), "Cluny": (46.4343, 4.6589), "Cîteaux": (47.1285, 5.0939), "Clairvaux": (48.1483, 4.7885),
     "Chartres": (48.4479, 1.4875)}
C6 = {"Grande-Chartreuse": (45.3636, 5.7936), "Chalais": (45.3542, 5.7239), "Crozes-Hermitage": (45.0947, 4.8461),
      "Caussade": (44.1617, 1.5383), "Caylus": (44.2353, 1.7722), "Avalon (tour)": AVALON, "Saint-Palais": SP}
import numpy as np
def local_xy(pts, ref):
    lat0, lon0 = ref; k = 111.195
    return np.array([[(lon - lon0) * k * math.cos(math.radians(lat0)), (lat - lat0) * k] for lat, lon in pts])
names = list(C); P = local_xy([C[n] for n in names], (46.9, 3.9))
# ajustement algébrique d'un cercle (Kåsa)
A = np.c_[2 * P, np.ones(len(P))]; b = (P ** 2).sum(1)
sol, *_ = np.linalg.lstsq(A, b, rcond=None); cx, cy = sol[:2]; r = math.sqrt(sol[2] + cx ** 2 + cy ** 2)
res = np.hypot(P[:, 0] - cx, P[:, 1] - cy) - r
clat = 46.9 + cy / 111.195; clon = 3.9 + cx / (111.195 * math.cos(math.radians(46.9)))
print(f"Cercle par les 5 C connus : centre {clat:.4f} N, {clon:.4f} E, rayon {r:.1f} km, résidus (km) "
      + ", ".join(f"{n} {e:+.1f}" for n, e in zip(names, res)))
print(f"  distance du centre à Saint-Palais {inv((clat,clon),SP)[1]:.1f} km ; à la tour d'Avalon {inv((clat,clon),AVALON)[1]:.1f} km ; "
      f"cap centre->Avalon {inv((clat,clon),AVALON)[0]:.1f}°, centre->Saint-Palais {inv((clat,clon),SP)[0]:.1f}°")
for n, p in C6.items():
    d = inv((clat, clon), p)[1]
    print(f"  {n:18s} à {d - r:+7.1f} km du cercle (distance au centre {d:.1f})")
# cercle par 4 C (sans Chartres) : les 4 abbayes/cathédrales du Libera
P4 = P[:4]; A4 = np.c_[2 * P4, np.ones(4)]; b4 = (P4 ** 2).sum(1)
s4, *_ = np.linalg.lstsq(A4, b4, rcond=None); cx4, cy4 = s4[:2]; r4 = math.sqrt(s4[2] + cx4 ** 2 + cy4 ** 2)
res4 = np.hypot(P4[:, 0] - cx4, P4[:, 1] - cy4) - r4
clat4 = 46.9 + cy4 / 111.195; clon4 = 3.9 + cx4 / (111.195 * math.cos(math.radians(46.9)))
print(f"Cercle par les 4 C de Libera : centre {clat4:.4f} N, {clon4:.4f} E, rayon {r4:.1f} km, résidus "
      + ", ".join(f"{e:+.1f}" for e in res4) + f" ; Chartres à {inv((clat4,clon4),C['Chartres'])[1]-r4:+.1f} km du cercle")
# directions et angles au sommet impliquant les C, Saint-Palais, Avalon
pts = dict(C); pts.update({"Saint-Palais": SP, "Avalon": AVALON, "Grande-Chartreuse": C6["Grande-Chartreuse"], "Caussade": C6["Caussade"]})
print("Directions entre C (géodésique / écran) proches des cibles :")
cnt = 0
for a, b in itertools.permutations(pts, 2):
    cnt += 2
    for conv, v in (("géo", inv(pts[a], pts[b])[0]), ("écran", screen_az(pts[a], pts[b]))):
        for cname, d in near(v, 0.5):
            if cname.startswith(conv[:3]) or True:
                print(f"  {a} -> {b} : {v:.2f}° ({conv}) ~ cible {cname} (écart {d:.2f})")
print(f"  ({cnt} directions x 2 conventions ; attendu à ±0,5° : {cnt*2*2/360:.1f})")
print("Angles au sommet (entre deux C vus d'un 3e point) à ±0,3° de 65,0 ou 67,4 :")
cnt = 0
for v in pts:
    for a, b in itertools.combinations([k for k in pts if k != v], 2):
        cnt += 1
        ang = abs((inv(pts[v], pts[a])[0] - inv(pts[v], pts[b])[0] + 180) % 360 - 180)
        for cname, d in near(ang, 0.3): print(f"  sommet {v} : {a} / {b} = {ang:.2f}° ~ {cname}")
print(f"  ({cnt} angles ; attendu à ±0,3° : {cnt*2*0.6/180:.1f})")
# polygone des 6 C, angles intérieurs, pour chaque candidat de dernier C
for n6 in ("Grande-Chartreuse", "Chalais", "Crozes-Hermitage", "Caussade", "Caylus"):
    order = ["Clermont", "Cluny", "Cîteaux", "Clairvaux", "Chartres", n6]
    allp = dict(C); allp[n6] = C6[n6]
    angs = []
    for i in range(6):
        a, v, b = order[i - 1], order[i], order[(i + 1) % 6]
        t = (inv(allp[v], allp[a])[0] - inv(allp[v], allp[b])[0]) % 360; angs.append(round(t if t <= 180 else 360 - t, 1))
    print(f"  6e C = {n6:17s}: angles intérieurs " + ", ".join(f"{o[:5]} {a}" for o, a in zip(order, angs))
          + f" ; Chartres->{n6[:8]} {inv(C['Chartres'],C6[n6])[0]:.1f}°, {n6[:8]}->Clermont {inv(C6[n6],C['Clermont'])[0]:.1f}°")

# ----------------------------------------------------------------------------- arrivées pour les angles 'naturels'
print("\n=== Arrivées à D·pi pour quelques angles naturels (géodésique | écran) : distance à Avalon / Bayard (km) ===")
for cap, lab in ((65.0, "65,0"), (67.5, "67,5 ENE"), (67.4, "67,4"), (64.8, "64,8 = 9x14,4"), (61.85, "Perceval centre réel"),
                 (62.3, "Perceval centre 26 div."), (60.0, "60"), (63.0, "63 = 65-2 ?"), (66.0, "66"), (57.3, "180/pi"), (62.83, "20 pi"),
                 (65.97, "21 pi"), (72.0, "72 = 360/5"), (68.0, "68"), (64.0, "64")):
    g = arrivee(cap)
    print(f"  {lab:24s} géo: Avalon {g[0]:6.1f}, Bayard {g[1]:6.1f} | écran: Avalon {g[2]:6.1f}, Bayard {g[3]:6.1f}")
