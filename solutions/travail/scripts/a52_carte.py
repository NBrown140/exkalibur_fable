"""A52 — la fissure est-elle la forme d'une côte ou d'une frontière de la zone couverte par la carte du jeu ?
Procrustes (rotation libre, ou page nord en haut à 0/180°) contre des fenêtres glissantes de 40 à 700 km
sur les contours Natural Earth 10 m (côtes et frontières terrestres), lon -11..9, lat 35,5..60.
Hasard : mêmes recherches avec 300 fissures de substitution à phases aléatoires (même sinuosité, même allongement).
Usage : python -I a52_carte.py <rayure_epee_guilhem.svg> <ne_10m_countries.geojson> <sortie.json>"""
import sys, json, math
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from a52_commun import fissure, as_complex, disparites, variantes, substituts

SVG, NE, OUT = sys.argv[1:4]
rng = np.random.default_rng(52)
LON0, LON1, LAT0, LAT1 = -11.0, 9.0, 35.5, 60.0
KX = math.cos(math.radians(46)) * 111.32; KY = 110.57

def anneaux(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    for poly in polys:
        for ring in poly:
            yield np.array(ring)[:, :2]

morceaux = []
for f in json.load(open(NE))["features"]:
    for r in anneaux(f["geometry"]):
        inside = (r[:, 0] >= LON0) & (r[:, 0] <= LON1) & (r[:, 1] >= LAT0) & (r[:, 1] <= LAT1)
        if inside.sum() < 5: continue
        # découpe en morceaux continus à l'intérieur de l'emprise
        idx = np.where(inside)[0]; cuts = np.where(np.diff(idx) > 1)[0]
        for seg in np.split(idx, cuts + 1):
            if len(seg) >= 5:
                p = r[seg]; morceaux.append((f["properties"]["ADMIN"], np.c_[p[:, 0] * KX, p[:, 1] * KY]))
tot = sum(np.hypot(*np.diff(p, axis=0).T).sum() for _, p in morceaux)
print(f"{len(morceaux)} morceaux de contour, {tot:,.0f} km")

WIN = [40, 60, 90, 135, 200, 300, 450, 700]
W, meta = [], []
for name, p in morceaux:
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    for w in WIN:
        if w > d[-1]: continue
        for s0 in np.arange(0, d[-1] - w + 1e-6, w / 15):
            s = np.linspace(s0, s0 + w, 60)
            q = np.c_[np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])]
            W.append(q); meta.append((name, w, q[30, 0] / KX, q[30, 1] / KY))
W = as_complex(np.array(W))
print(f"{len(W)} fenêtres")

def meilleur(P):
    """min sur les 4 lectures (sens, miroir) de la disparité en rotation libre et en 0/180°."""
    bl, bf, il, iff = 9, 9, None, None
    for nom, q in variantes(P).items():
        dl, df = disparites(q, W)
        i, j = int(np.argmin(dl)), int(np.argmin(df))
        if dl[i] < bl: bl, il = dl[i], (nom, i)
        if df[j] < bf: bf, iff = df[j], (nom, j)
    return bl, bf, il, iff

F = fissure(SVG)["principal"] * np.array([1, -1])   # y vers le haut : haut de page = nord
bl, bf, il, iff = meilleur(F)
print(f"fissure réelle : meilleure disparité rotation libre {bl:.4f} ({il[0]}, {meta[il[1]]}) ; 0/180° {bf:.4f} ({iff[0]}, {meta[iff[1]]})")
q = variantes(F)["direct"]; dl, _ = disparites(q, W)
top = np.argsort(dl)[:10]
print("10 meilleures (sens direct, rotation libre) :")
for i in top: print(f"  {dl[i]:.4f}  {meta[i][0]:<16} L={meta[i][1]} km  centre {meta[i][3]:.2f} N {meta[i][2]:.2f} E")
S = substituts(F, 300, rng)
res = np.array([meilleur(s)[:2] for s in S])
pl = float(np.mean(res[:, 0] <= bl)); pf = float(np.mean(res[:, 1] <= bf))
print(f"substituts (300) : médiane libre {np.median(res[:,0]):.4f}, 0/180° {np.median(res[:,1]):.4f} ; "
      f"part des substituts au moins aussi bons : libre {pl:.2f}, 0/180° {pf:.2f}")
json.dump(dict(fenetres=len(W), km=tot, reel_libre=bl, reel_0_180=bf, meilleur_libre=[il[0], meta[il[1]]],
               meilleur_0_180=[iff[0], meta[iff[1]]], synth_mediane=[float(np.median(res[:, 0])), float(np.median(res[:, 1]))],
               p_libre=pl, p_0_180=pf, substituts=res.tolist(), top10=[[float(dl[i]), *meta[i]] for i in top]), open(OUT, "w"), ensure_ascii=False, indent=1)
