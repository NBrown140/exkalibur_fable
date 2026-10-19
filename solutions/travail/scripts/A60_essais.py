"""A60 — l'épée comme clé de la clairière : essais de rayons et de points depuis la tour d'Avalon.
Usage : python3 -I A60_essais.py  (depuis scripts/) ; écrit A60_resultats.json à côté."""
import json, math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import A60_commun as C
from pyproj import Geod
G = Geod(ellps="WGS84")
O = C.TOUR                       # origine : la tour (convention de 00 § IV.3)
J, H, B, th, tb = C.charge()
for j in J: j["d"], j["az"] = C.polar(j["lat"], j["lon"], O)
E = C.eligibles(J, vis=False)    # 300-2600 m, ruisseau <= 80 m, bâtiment >= 150 m
NOM = {}
for n, (la, lo) in C.CAND.items():
    x, y = C.l93(la, lo); jj = min(J, key=lambda j: math.hypot(j["x"] - x, j["y"] - y)); NOM[id(jj)] = n
print("carrefours", len(J), "éligibles", len(E))
xo, yo = C.l93(*O)
EX = np.array([[j["x"] - xo, j["y"] - yo] for j in E])
NAMED = [j for j in E if NOM.get(id(j)) in ("K1", "K2", "K4", "N1")]
NX = np.array([[j["x"] - xo, j["y"] - yo] for j in NAMED])
gam = (O[1] - 3.0) * math.sin(math.radians(46.519943))
def unit(az): a = math.radians(az - gam); return np.array([math.sin(a), math.cos(a)])
def ray_hits(az, w=40.0, dmin=300, dmax=2600, P=EX, L=E):
    u = unit(az); al = P @ u; cr = P[:, 0] * u[1] - P[:, 1] * u[0]
    ok = (al >= dmin) & (al <= dmax) & (np.abs(cr) <= w)
    return [(L[i], float(al[i]), float(cr[i])) for i in np.where(ok)[0]]
def pt_hits(px, py, r=75.0, P=EX, L=E):
    dd = np.hypot(P[:, 0] - px, P[:, 1] - py); return [(L[i], float(dd[i])) for i in np.where(dd <= r)[0]]
def lab(j): return NOM.get(id(j)) or f"{j['lat']:.5f},{j['lon']:.5f}"
# --- taux de hasard
rng = random.Random(1)
AZ = np.arange(0, 360, 0.1)
p_ray_any = np.mean([bool(ray_hits(a)) for a in AZ])
p_ray_named = np.mean([bool(ray_hits(a, P=NX, L=NAMED)) for a in AZ])
def p_point(dist, r=75.0, named=False):
    P, L = (NX, NAMED) if named else (EX, E)
    return np.mean([bool(pt_hits(*(dist * unit(a)), r=r, P=P, L=L)) for a in np.arange(0, 360, 0.5)])
print(f"hasard rayon (±40 m) : un éligible {p_ray_any:.2f} ; un des K1/K2/K4/N1 {p_ray_named:.3f}")
res = dict(n_carrefours=len(J), n_eligibles=len(E), hasard_rayon_eligible=p_ray_any, hasard_rayon_nommes=p_ray_named, rayons=[], points=[])
# --- directions tirées de l'épée
def gaz(a, b): return G.inv(a[1], a[0], b[1], b[0])
P = {"Leon": (42.5993, -5.5672), "Montsegur": (42.8756, 1.8325), "Valence": (39.4756, -0.3753), "Urquhart": (57.3241, -4.4420),
     "SaintPalais": (43.3290, -1.0330)}
lame = gaz(P["Valence"], P["Urquhart"])[0] % 360
garde = gaz(P["Leon"], P["Montsegur"])[0] % 360
e11_dep = gaz(P["SaintPalais"], O)[0] % 360; e11_arr = (gaz(P["SaintPalais"], O)[1] + 180) % 360
RAYS = {
  "(b) pommeau N": 0, "(b) pommeau NE": 45, "(b) pommeau E": 90, "(b) pommeau SE": 135, "(b) pommeau S": 180,
  "(b) pommeau SO": 225, "(b) pommeau O": 270, "(b) pommeau NO": 315,
  "(b) rose ENE 67,5": 67.5, "(b) rose ESE 112,5": 112.5, "(b) rose SSE 157,5": 157.5,
  "(d) lame E1 (Valence->Urquhart)": lame, "(d) lame E1 inversée (pointe en bas)": (lame + 180) % 360,
  "(d) lame E1 Mercator inversée": 171.5, "(d) garde E1 vers l'est": garde, "(d) garde E1 vers l'ouest": (garde + 180) % 360,
  "(d) garde E7 / chemin royal (Mercator)": 74.05, "(d) garde E7 inversée": 254.05,
  "(d) ultime traversée prolongée (cap d'arrivée)": e11_arr, "(d) ultime traversée, cap de départ 65,04": 65.04,
  "(d) ultime traversée inversée (vers Saint-Palais)": (e11_arr + 180) % 360,
  "(d) lame posée sur la 3e garde à 95,2° (côté sud)": (e11_arr + 95.2) % 360, "(d) idem côté nord": (e11_arr - 95.2) % 360,
  "(a) axe de l'épée peinte, page nord en haut (pommeau->pointe)": 174.0, "(a) épée peinte, pointe->pommeau": 354.0,
  "(a) garde peinte (quillon droit)": 86.0, "(a) garde peinte (quillon gauche)": 266.0,
  "(f) ombre de l'épée-gnomon à la 3e heure (soleil 125,5)": 305.5, "(f) ombre à la 11e heure (soleil 259)": 79.0,
  "réf. 00 : soleil 3e heure (équinoxe)": 125.5, "réf. 00 : soleil 11e heure": 259.0,
}
print(f"lame {lame:.2f} garde {garde:.2f} E11 départ {e11_dep:.2f} arrivée {e11_arr:.2f}")
for k, az in RAYS.items():
    h = ray_hits(az)
    res["rayons"].append(dict(essai=k, cap=round(az, 2), touches=[dict(c=lab(j), d=round(a), ecart=round(c)) for j, a, c in sorted(h, key=lambda t: t[1])]))
    print(f"{k:62s} {az:6.1f}  " + "; ".join(f"{lab(j)} ({a:.0f} m, {c:+.0f})" for j, a, c in sorted(h, key=lambda t: t[1])))
# --- épée peinte (et réelle, mêmes proportions) posée sur le terrain
# proportions mesurées (vue d'ensemble 1920x2560, depuis le haut du pommeau) : garde à 0,245 ; pointe à 1 ;
# demi-garde 0,10 ; fissure de 0,245+0,755*0,48 à 0,245+0,755*0,74 ; épée réelle : garde à 0,245, demi-garde 0,089
def sword_pts(L, axe, ancre="pommeau", demi=0.10):
    g0 = 0.0 if ancre == "pommeau" else -0.245
    s = lambda f: (f + g0) * L
    u = unit(axe); v = unit(axe + 90)
    pts = {"garde (centre)": s(0.245) * u, "quillon +90": s(0.245) * u + demi * L * v, "quillon -90": s(0.245) * u - demi * L * v,
           "fissure début": s(0.245 + 0.755 * 0.48) * u, "fissure fourche": s(0.245 + 0.755 * 0.69) * u, "fissure fin": s(0.245 + 0.755 * 0.74) * u,
           "pointe": s(1.0) * u}
    if ancre == "garde": pts["pommeau"] = s(0.0) * u
    return pts
for L, nomL in ((1850, "épée = 10 stades"), (1850 / 0.755, "lame = 10 stades"), (1000, "épée = 1 000 m"), (1000 / 0.755, "lame = 1 000 m")):
    for axe, nomA in ((174.0, "axe peint 174°"), ((lame + 180) % 360, f"lame E1 inversée {(lame+180)%360:.1f}°"), (180.0, "plein sud (pommeau N)")):
        for ancre in ("pommeau", "garde"):
            pts = sword_pts(L, axe, ancre)
            for pn, (px, py) in pts.items():
                d = math.hypot(px, py)
                if d < 250 or d > 2700: continue
                h = pt_hits(px, py)
                if h:
                    print(f"(a) {nomL}, {nomA}, {ancre} sur la tour : {pn} ({d:.0f} m) -> " + "; ".join(f"{lab(j)} à {dd:.0f} m" for j, dd in h))
                res["points"].append(dict(L=nomL, axe=nomA, ancre=ancre, point=pn, d=round(d), touches=[dict(c=lab(j), m=round(dd)) for j, dd in h]))
n_pts = len(res["points"]); n_hit = sum(1 for p in res["points"] if p["touches"])
n_named = sum(1 for p in res["points"] if any(t["c"] in ("K1", "K2", "K4", "N1") for t in p["touches"]))
exp = np.mean([p_point(p["d"]) for p in res["points"]])
expn = np.mean([p_point(p["d"], named=True) for p in res["points"]])
print(f"(a) {n_pts} points posés : {n_hit} à <= 75 m d'un carrefour éligible (attendu au hasard {exp*n_pts:.1f}) ; "
      f"{n_named} sur K1/K2/K4/N1 (attendu {expn*n_pts:.2f})")
res["a_bilan"] = dict(points=n_pts, touches=n_hit, attendu=round(exp * n_pts, 1), touches_nommes=n_named, attendu_nommes=round(expn * n_pts, 2))
# --- (f) gnomon : deux points à égale distance sur les ombres, séparés de 1 850 m
for s1, s2 in ((305.5, 79.0),):
    ang = ((s2 - s1) % 360); ang = min(ang, 360 - ang); r = 925 / math.sin(math.radians(ang / 2))
    for s in (s1, s2):
        px, py = r * unit(s); h = pt_hits(px, py, r=100)
        print(f"(f) ombre {s}° à {r:.0f} m : " + ("; ".join(f"{lab(j)} à {dd:.0f} m" for j, dd in h) or "aucun carrefour éligible à 100 m"))
        res.setdefault("gnomon", []).append(dict(cap=s, r=round(r), touches=[dict(c=lab(j), m=round(dd)) for j, dd in h]))
# --- forme du carrefour : une croisée « en épée » (4 branches, deux alignées, la transversale à 85-100°)
cross = []
for j in E:
    if j["deg"] != 4: continue
    c = sorted(j["caps"]); best = None
    for i in range(4):
        for k in range(i + 1, 4):
            a = (c[k] - c[i]) % 360; a = min(a, 360 - a)
            if a > 165:
                others = [c[m] for m in range(4) if m not in (i, k)]
                t = [min((o - c[i]) % 360, 360 - (o - c[i]) % 360) for o in others]
                best = (a, t)
    cross.append(dict(c=lab(j), d=round(j["d"]), az=round(j["az"], 1), caps=c, axe=best))
res["croisees_4"] = cross
print("croisées à 4 branches éligibles :", len(cross))
for c in cross: print("  ", c)
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "A60_resultats.json"), "w"), ensure_ascii=False, indent=1, default=float)
