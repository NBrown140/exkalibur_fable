"""A30 — les quatre vagues de la carte : positions (blobs de luminance sur Photos/00_carte_generale_excalibur.jpg),
directions, angles au sommet, ajustement par similitude sur des astérismes de 4 étoiles (deux chiralités).
uv run --with pillow --with numpy --with scipy python -I a30_vagues.py
"""
import math, itertools
import numpy as np
from PIL import Image
from scipy import ndimage

IMG = "/Users/nbrown/code/personnal/exkalibur_fable/Photos/00_carte_generale_excalibur.jpg"
x0, y0, x1, y1 = 700, 1300, 1100, 1650
im = Image.open(IMG).convert("RGB")
a = np.asarray(im.crop((x0, y0, x1, y1))).astype(float); L = a.mean(axis=2); med = np.median(L)

def blobs(mask, minsize):
    lab, n = ndimage.label(mask); out = []
    for i in range(1, n + 1):
        s = (lab == i).sum()
        if s < minsize: continue
        cy, cx = ndimage.center_of_mass(mask, lab, i); ys, xs = np.where(lab == i)
        if xs.max() + x0 >= 1030: continue   # bord de côte (brun) à droite du cadrage
        out.append(dict(size=int(s), x=cx + x0, y=cy + y0, w=int(xs.max()-xs.min()), h=int(ys.max()-ys.min())))
    return sorted(out, key=lambda b: -b["size"])

dark = blobs(L < med - 28, 100); bright = blobs(L > med + 28, 30)
print("Corps sombres :", [(b["size"], round(b["x"]), round(b["y"]), b["w"], b["h"]) for b in dark[:6]])
print("Crêtes claires :", [(b["size"], round(b["x"]), round(b["y"]), b["w"], b["h"]) for b in bright[:6]])
# association crête/corps : la crête est juste au-dessus du corps ; centre = milieu crête-corps
W = {}
crests = [b for b in bright if b["w"] < 3 * b["h"] + 20 and b["y"] < 1620]   # écarte l'écume de la côte (85 x 16 px, en bas)
for name, cre in zip(["grande", "moyenne", "petite", "minuscule"], crests[:4]):
    body = min(dark, key=lambda b: math.hypot(b["x"] - cre["x"], b["y"] - cre["y"]))
    if math.hypot(body["x"] - cre["x"], body["y"] - cre["y"]) < 40:
        W[name] = ((cre["x"] + body["x"]) / 2, (cre["y"] + body["y"]) / 2, cre["size"], body["size"])
    else:
        W[name] = (cre["x"], cre["y"] + 8, cre["size"], 0)
print("\nVagues (pixel sur l'image 1920x2560, taille = aire de la crête / du corps) :")
for k, v in W.items(): print(f"  {k:10s} x={v[0]:6.1f} y={v[1]:6.1f}  crête {v[2]:5d} px  corps {v[3]:5d} px")

def brg(p, q, rot=0.0):
    dx = q[0] - p[0]; dy = p[1] - q[1]
    return (math.degrees(math.atan2(dx, dy)) + rot) % 360
names = list(W)
print("\nDirections entre vagues (0 = haut de la feuille ; le nord vrai de la géographie peinte est à +5° ±1°, A22 ; la rose à +1,4°) :")
TG, TS = 64.97, 67.41
for p, q in itertools.permutations(names, 2):
    v = brg(W[p], W[q]); print(f"  {p:9s} -> {q:9s} : {v:6.1f}°  (nord géographique corrigé : {(v-5)%360:6.1f}°)")
print("Angles au sommet :")
for v in names:
    for p, q in itertools.combinations([n for n in names if n != v], 2):
        ang = abs((brg(W[v], W[p]) - brg(W[v], W[q]) + 180) % 360 - 180)
        print(f"  à {v:9s} entre {p} et {q} : {ang:6.1f}°")
dists = {(p, q): math.hypot(W[p][0] - W[q][0], W[p][1] - W[q][1]) for p, q in itertools.combinations(names, 2)}
print("Distances (px) :", {f"{p}-{q}": round(d) for (p, q), d in dists.items()})

# ---------------------------------------------------------------- astérismes (RA deg, Dec deg, magnitude), par éclat décroissant
AST = {
 "Croix du Sud": [("Acrux", 186.65, -63.10, 0.77), ("Mimosa", 191.93, -59.69, 1.25), ("Gacrux", 187.79, -57.11, 1.64), ("delta Cru", 183.79, -58.75, 2.79)],
 "Grande Ourse (cuve du Chariot)": [("Dubhe", 165.93, 61.75, 1.79), ("Merak", 165.46, 56.38, 2.37), ("Phecda", 178.46, 53.69, 2.44), ("Megrez", 183.86, 57.03, 3.31)],
 "Carré de Pégase": [("Alpheratz", 2.10, 29.09, 2.06), ("Scheat", 345.94, 28.08, 2.42), ("Markab", 346.19, 15.21, 2.49), ("Algenib", 3.31, 15.18, 2.83)],
 "Corbeau": [("Gienah", 183.95, -17.54, 2.59), ("Kraz", 188.60, -23.40, 2.65), ("Algorab", 187.47, -16.52, 2.95), ("Minkar", 182.53, -22.62, 3.00)],
 "Flèche (Sagitta)": [("gamma", 299.69, 19.49, 3.47), ("delta", 296.85, 18.53, 3.82), ("alpha", 295.02, 18.01, 4.37), ("beta", 295.26, 17.48, 4.37)],
 "Dauphin": [("Rotanev", 309.39, 14.60, 3.63), ("Sualocin", 309.91, 15.91, 3.77), ("gamma", 311.66, 16.12, 4.27), ("delta", 310.86, 15.07, 4.43)],
 "Lyre (parallélogramme)": [("Sulafat", 284.74, 32.69, 3.25), ("Sheliak", 282.52, 33.36, 3.52), ("delta2", 283.63, 36.90, 4.30), ("zeta", 281.19, 37.60, 4.36)],
 "Cancer": [("Altarf", 124.13, 9.19, 3.52), ("Asellus Australis", 131.17, 18.15, 3.94), ("iota", 131.67, 28.76, 4.02), ("Acubens", 134.62, 11.86, 4.25)],
 "Hercule (Clé de voûte)": [("zeta", 250.32, 31.60, 2.81), ("pi", 258.76, 36.81, 3.16), ("eta", 250.72, 38.92, 3.49), ("epsilon", 255.07, 30.93, 3.92)],
 "Dragon (tête)": [("Eltanin", 269.15, 51.49, 2.23), ("Rastaban", 262.61, 52.30, 2.79), ("Grumium", 268.38, 56.87, 3.75), ("nu", 263.05, 55.17, 4.1)],
 "Orion (épaules et pieds)": [("Rigel", 78.63, -8.20, 0.13), ("Bételgeuse", 88.79, 7.41, 0.42), ("Bellatrix", 81.28, 6.35, 1.64), ("Saiph", 86.94, -9.67, 2.07)],
 "Cassiopée (4 plus brillantes)": [("Schedar", 10.13, 56.54, 2.24), ("Caph", 2.29, 59.15, 2.28), ("Gamma Cas", 14.18, 60.72, 2.47), ("Ruchbah", 21.45, 60.24, 2.68)],
 "Petite Ourse (cuve)": [("Kochab", 222.68, 74.16, 2.08), ("Pherkad", 230.18, 71.83, 3.05), ("zeta UMi", 236.01, 77.79, 4.32), ("eta UMi", 244.38, 75.76, 4.95)],
 "Boussole d'Orion : Ceinture + Rigel? (non)": [("Rigel", 78.63, -8.20, 0.13), ("Alnilam", 84.05, -1.20, 1.69), ("Alnitak", 85.19, -1.94, 1.77), ("Mintaka", 83.00, -0.30, 2.23)],
}
def gnomonic(stars, mirror):
    ra0 = math.radians(np.mean([s[1] for s in stars])); de0 = math.radians(np.mean([s[2] for s in stars])); pts = []
    for _, ra, de, _ in stars:
        ra, de = math.radians(ra), math.radians(de)
        c = math.sin(de0) * math.sin(de) + math.cos(de0) * math.cos(de) * math.cos(ra - ra0)
        x = math.cos(de) * math.sin(ra - ra0) / c; y = (math.cos(de0) * math.sin(de) - math.sin(de0) * math.cos(de) * math.cos(ra - ra0)) / c
        pts.append([(-x if not mirror else x), y])   # vue du ciel : est à gauche (x = -ΔRA) ; miroir = projection au sol
    return np.array(pts)
def procrustes(X, Y):
    """similitude Y ≈ s R X + t (sans réflexion). Retourne résidu rms relatif et rotation (deg, horaire)."""
    Xc = X - X.mean(0); Yc = Y - Y.mean(0)
    U, S, Vt = np.linalg.svd(Xc.T @ Yc); R = (U @ Vt).T
    if np.linalg.det(R) < 0:
        Vt[-1] *= -1; R = (U @ Vt).T
    s = S.sum() / (Xc ** 2).sum() if np.linalg.det(U @ Vt) > 0 else (S[0] - S[1]) / (Xc ** 2).sum()
    fit = s * Xc @ R.T; res = np.sqrt(((fit - Yc) ** 2).sum(1).mean()); spread = np.sqrt((Yc ** 2).sum(1).mean())
    rot = math.degrees(math.atan2(R[1, 0], R[0, 0]))
    return res / spread, rot
Y = np.array([[W[n][0], -W[n][1]] for n in names])  # y vers le haut
print("\nAjustement des 4 vagues (ordre de taille) sur des astérismes (ordre d'éclat) ; résidu rms / dispersion ; rotation :")
rows = []
for nm, stars in AST.items():
    for mirror in (False, True):
        X = gnomonic(stars, mirror)
        for perm in itertools.permutations(range(4)):
            r, rot = procrustes(X[list(perm)], Y)
            rows.append((r, nm, "miroir (sol)" if mirror else "vue du ciel", perm, rot))
best = {}
for r in sorted(rows):
    key = (r[1], r[2])
    if key not in best: best[key] = r
print("  Avec l'appariement par éclat (perm identité) :")
for r in sorted(x for x in rows if x[3] == (0, 1, 2, 3)):
    print(f"    {r[0]:.3f}  {r[1]:34s} {r[2]:13s} rotation {r[4]:7.1f}°")
print("  Meilleur appariement libre (24 permutations) :")
for r in sorted(best.values())[:10]:
    print(f"    {r[0]:.3f}  {r[1]:34s} {r[2]:13s} perm {r[3]} rotation {r[4]:7.1f}°")
# distribution du hasard : 4 points uniformes dans un carré, meilleur résidu par appariement identité sur Y
rng = np.random.default_rng(1); sims = []
for _ in range(3000):
    Xr = rng.random((4, 2)); sims.append(procrustes(Xr, Y)[0])
sims = np.sort(sims)
# image annotée
from PIL import ImageDraw
ann = im.crop((x0 - 60, y0 - 60, x1 + 60, y1 + 60)).resize(((x1 - x0 + 120) * 2, (y1 - y0 + 120) * 2)); dr = ImageDraw.Draw(ann)
def px(p): return ((p[0] - x0 + 60) * 2, (p[1] - y0 + 60) * 2)
for n in names:
    c = px(W[n]); dr.ellipse([c[0] - 6, c[1] - 6, c[0] + 6, c[1] + 6], outline="red", width=3); dr.text((c[0] + 8, c[1] - 8), n, fill="red")
for p, q in itertools.combinations(names, 2):
    dr.line([px(W[p]), px(W[q])], fill="yellow", width=1)
    m = ((px(W[p])[0] + px(W[q])[0]) / 2, (px(W[p])[1] + px(W[q])[1]) / 2); dr.text(m, f"{brg(W[p], W[q]):.0f}/{brg(W[q], W[p]):.0f}", fill="white")
# rayon à 65° (nord vrai = +5°) depuis la grande vague
for cap, col in ((65 + 5, "cyan"), (67.4 + 5, "magenta")):
    for n in names:
        c = px(W[n]); L2 = 400; e = (c[0] + L2 * math.sin(math.radians(cap)), c[1] - L2 * math.cos(math.radians(cap)))
        dr.line([c, e], fill=col, width=1)
ann.save("/Users/nbrown/code/personnal/exkalibur_fable/solutions/travail/A30_vagues_angles.png")
print(f"  Hasard (4 points uniformes, appariement imposé) : résidu médian {np.median(sims):.3f}, 5e centile {sims[int(.05*len(sims))]:.3f}, 1er centile {sims[int(.01*len(sims))]:.3f}")
