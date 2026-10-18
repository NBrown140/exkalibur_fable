"""A29 (f) — lecture « plan » de l'enluminure 11 : où tombent les pierres 3 et 11 (« ? ») si elles sont
à 1 850 m l'une de l'autre, pour plusieurs ancrages et orientations.

Usage : uv run --with shapely --with numpy python -I a29_enluminure11_plan.py <junctions.json> [sortie.json]

Positions en pixels sur Photos/enluminure_11_zoom_00_vue_complete.jpg (2560 x 1920), relevées sur les recadrages :
  3 : chiffre (955, 235), roche violette sous le chiffre (950, 320) ; ? : roche grise (2250, 830) ;
  1 : chiffre (2265, 1270), roche orange (2190, 1360) ; 5 : chiffre (870, 950), roche orange (830, 1020) ;
  centre de la croix (1472, 717) ; pierres R : (1510,600) (1344,717) (2189,1050) (1114,1293).
"""
import json, math, sys

LAT0, LON0 = 45.4291, 6.0308  # tour d'Avalon (chemin de rempart)
KX = 111320 * math.cos(math.radians(LAT0)); KY = 110950
def ll(x, y): return (LAT0 + y / KY, LON0 + x / KX)
def xy(lat, lon): return ((lon - LON0) * KX, (lat - LAT0) * KY)

PX = {"3": (952, 300), "?": (2250, 830), "1": (2190, 1360), "5": (830, 1020), "centre": (1472, 717),
      "R_haut": (1510, 600), "R_gauche": (1344, 717), "R_droit": (2189, 1050), "R_bas": (1114, 1293)}
# Alternatives de position pour le 3 (chiffre vs roche) et le ? (centre de la roche) : incertitude ≈ 60 px ≈ 80 m
PX3_ALT = [(955, 235), (952, 300), (940, 360)]

J = json.load(open(sys.argv[1]))
junc = [(j["lat"], j["lon"], j) for j in J]
def nearest_junction(lat, lon):
    x, y = xy(lat, lon)
    best = None
    for la, lo, j in junc:
        xa, ya = xy(la, lo); d = math.hypot(xa - x, ya - y)
        if best is None or d < best[0]: best = (d, la, lo, j)
    return best

CANDS = {"K1": (45.42337, 6.04166), "K2": (45.42204, 6.04783), "K3": (45.43359, 6.04490), "K4": (45.41707, 6.05150), "N1": (45.41630, 6.05584), "K6": (45.41428, 6.03015)}

def place(anchor_key, anchor_ll, up_bearing, mirror=False, p3=PX["3"]):
    """Place le plan : l'image est mise à l'échelle (|3→?| = 1 850 m), tournée pour que le haut de l'image pointe
    vers up_bearing (degrés depuis le nord), éventuellement reflétée (miroir gauche-droite), et ancrée : le point
    image anchor_key tombe sur anchor_ll. Retourne un dict de positions (lat, lon) pour chaque clé de PX."""
    pts = dict(PX); pts["3"] = p3
    d_px = math.hypot(pts["?"][0] - pts["3"][0], pts["?"][1] - pts["3"][1])
    s = 1850.0 / d_px
    th = math.radians(up_bearing)
    out = {}
    ax, ay = pts[anchor_key]
    for k, (px, py) in pts.items():
        dx = (px - ax) * s; dy = -(py - ay) * s  # y image vers le bas
        if mirror: dx = -dx
        # rotation : "haut image" (0, +1) doit pointer vers up_bearing ; est = x, nord = y
        e = dx * math.cos(th) + dy * math.sin(th)
        n = -dx * math.sin(th) + dy * math.cos(th)
        ex, ny = xy(*anchor_ll)
        out[k] = ll(ex + e, ny + n)
    return out, s

results = []
bearings = {"nord en haut": 0, "lever 30/04/1524 (63,5°)": 63.5, "angle E11 (65°)": 65, "est en haut": 90, "sud en haut": 180, "ouest en haut": 270,
            "lever équinoxe (90°)": 90.0, "lever solstice été (55°)": 55, "lever solstice hiver (125°)": 125}
anchors = {"3 = tour (rempart)": ("3", (LAT0, LON0)), "centre = tour": ("centre", (LAT0, LON0)), "? = tour": ("?", (LAT0, LON0))}
print("Échelle : 1 px =", round(1850 / math.hypot(PX["?"][0] - PX["3"][0], PX["?"][1] - PX["3"][1]), 3), "m")
for an, (ak, all_) in anchors.items():
    for bn, b in bearings.items():
        for mirror in (False, True):
            pos, s = place(ak, all_, b, mirror)
            r = {"ancrage": an, "haut_image": bn, "miroir": mirror, "pos": pos}
            # distances aux candidats et carrefour le plus proche pour 3, ?, centre
            info = {}
            for k in ("3", "?", "centre", "1", "5"):
                la, lo = pos[k]; nj = nearest_junction(la, lo)
                dc = {c: round(math.hypot(*(a - b for a, b in zip(xy(la, lo), xy(*cl))))) for c, cl in CANDS.items()}
                cmin = min(dc, key=dc.get)
                info[k] = {"latlon": (round(la, 5), round(lo, 5)), "carrefour_m": round(nj[0]), "carrefour": (round(nj[1], 5), round(nj[2], 5)), "d_tour": round(math.hypot(*xy(la, lo))), "cand_proche": (cmin, dc[cmin])}
            r["info"] = info
            results.append(r)
            print(f"\n[{an} | haut = {bn} | miroir {mirror}]")
            for k, v in info.items():
                print(f"   {k:6s} {v['latlon']}  d_tour {v['d_tour']:5d} m  carrefour à {v['carrefour_m']:4d} m {v['carrefour']}  candidat le plus proche {v['cand_proche']}")

# Variante : le 3 et le ? sont ancrés sur le rempart par la droite 3→? passant par la tour ? Non : on donne aussi
# les azimuts bruts image (3→?, 3→centre, centre→?) pour mémoire
def az(a, b): return (math.degrees(math.atan2(b[0] - a[0], -(b[1] - a[1])))) % 360
print("\nAzimuts image (nord = haut) : 3→? %.1f°, 3→centre %.1f°, centre→? %.1f°, 5→1 %.1f°, 5→3 %.1f°, 1→? %.1f°" % (
    az(PX["3"], PX["?"]), az(PX["3"], PX["centre"]), az(PX["centre"], PX["?"]), az(PX["5"], PX["1"]), az(PX["5"], PX["3"]), az(PX["1"], PX["?"])))
print("Distances image (unité : |3→?| = 1 850 m) :")
s = 1850.0 / math.hypot(PX["?"][0] - PX["3"][0], PX["?"][1] - PX["3"][1])
for a, b in [("3", "?"), ("3", "centre"), ("centre", "?"), ("5", "1"), ("5", "3"), ("1", "?"), ("3", "1"), ("5", "?")]:
    print(f"   {a}→{b} : {math.hypot(PX[a][0]-PX[b][0], PX[a][1]-PX[b][1])*s:.0f} m")
# Sensibilité : position du 3 (chiffre / roche / bas de roche)
print("\nSensibilité au point '3' (ancrage 3 = tour, nord en haut) :")
for p3 in PX3_ALT:
    pos, s = place("3", (LAT0, LON0), 0, False, p3)
    print(f"   3 à {p3} → ? = {tuple(round(v,5) for v in pos['?'])}, az 3→? = {az(p3, PX['?']):.1f}°")
if len(sys.argv) > 2:
    json.dump(results, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)

# ---- Complément : ancrage du centre de la croix sur chaque clairière candidate (nord en haut et lever du 30/04/1524 en haut),
# et carrefours traversés par la droite 3 → ? (« étapes intermédiaires ») pour les placements principaux.
def seg_dist(p, a, b):
    ax, ay = xy(*a); bx, by = xy(*b); px, py = xy(*p)
    vx, vy = bx - ax, by - ay; t = max(0, min(1, ((px - ax) * vx + (py - ay) * vy) / (vx * vx + vy * vy)))
    return math.hypot(px - ax - t * vx, py - ay - t * vy), t
print("\n=== Centre de la croix ancré sur une clairière candidate ===")
for c, cl in CANDS.items():
    for bn, b in [("nord en haut", 0), ("lever 30/04/1524 en haut", 63.5)]:
        pos, s = place("centre", cl, b, False)
        d3 = math.hypot(*xy(*pos["3"])); dq = math.hypot(*xy(*pos["?"]))
        nj3 = nearest_junction(*pos["3"]); njq = nearest_junction(*pos["?"])
        print(f"  centre = {c} | {bn:26s} : 3 → {tuple(round(v,5) for v in pos['3'])} (d tour {d3:4.0f} m, carrefour à {nj3[0]:.0f} m) ; ? → {tuple(round(v,5) for v in pos['?'])} (d tour {dq:4.0f} m, carrefour à {njq[0]:.0f} m)")
print("\n=== Carrefours à moins de 60 m de la droite 3 → ? (placements principaux) ===")
for an, (ak, all_) in anchors.items():
    for bn, b in [("nord en haut", 0), ("lever 30/04/1524 (63,5°)", 63.5), ("angle E11 (65°)", 65)]:
        for mirror in (False, True):
            pos, s = place(ak, all_, b, mirror)
            hits = []
            for la, lo, jj in junc:
                d, t = seg_dist((la, lo), pos["3"], pos["?"])
                if d <= 60: hits.append((round(t * 1850), round(d), round(la, 5), round(lo, 5), jj.get("deg")))
            hits.sort()
            print(f"  [{an} | {bn} | miroir {mirror}] ? = {tuple(round(v,5) for v in pos['?'])} ; carrefours sur la droite : {hits}")
