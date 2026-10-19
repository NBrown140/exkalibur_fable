"""A52 — reprise du test A33 § 4.1 avec la vraie forme de la fissure (A33 avait une polyligne étirée x 2 en largeur)
et un témoin juste (fissures de substitution à phases aléatoires, même sinuosité et même allongement).
Fenêtres glissantes de 150 m à 2,7 km sur les ruisseaux et sur les chemins / sentiers / routes empierrées de la BD TOPO
autour de la tour d'Avalon. Usage : python -I a52_bdtopo.py <svg> <troncon_hydrographique.json> <troncon_de_route.json> <sortie.json>"""
import sys, json
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from a52_commun import fissure, as_complex, disparites, variantes, substituts
from pyproj import Transformer
from shapely.geometry import LineString, MultiLineString, shape
from shapely.ops import linemerge

SVG, HYD, RTE, OUT = sys.argv[1:5]
rng = np.random.default_rng(52)
T = Transformer.from_crs("EPSG:4326", "EPSG:2154", always_xy=True)
TW = Transformer.from_crs("EPSG:2154", "EPSG:4326", always_xy=True)

def lignes(fn, filt=None):
    out = []
    for f in json.load(open(fn))["features"]:
        if filt and not filt(f["properties"]): continue
        g = shape(f["geometry"])
        for l in (g.geoms if hasattr(g, "geoms") else [g]):
            xy = [T.transform(x, y) for x, y, *_ in l.coords]
            if len(xy) > 1: out.append(LineString(xy))
    m = linemerge(MultiLineString(out))
    return list(m.geoms) if hasattr(m, "geoms") else [m]

H = lignes(HYD, lambda p: p.get("nature") == "Ecoulement naturel")
C = lignes(RTE, lambda p: p.get("nature") in ("Chemin", "Sentier", "Route empierrée"))
WIN = [150, 200, 270, 360, 480, 640, 850, 1100, 1500, 2000, 2700]
W, meta = [], []
for tag, Ls in (("ruisseau", H), ("chemin", C)):
    for l in Ls:
        for w in WIN:
            if w > l.length: continue
            for s0 in np.arange(0, l.length - w + 1e-6, max(20, w * 0.08)):
                p = np.array([l.interpolate(s0 + w * t / 59).coords[0] for t in range(60)])
                W.append(p); meta.append((tag, w, *TW.transform(*p[30])[::-1]))
W = as_complex(np.array(W))
print(f"ruisseaux {sum(l.length for l in H)/1e3:.1f} km, chemins {sum(l.length for l in C)/1e3:.1f} km ; {len(W)} fenêtres")

def meilleur(P):
    bl, bf, il = 9, 9, None
    for nom, q in variantes(P).items():
        dl, df = disparites(q, W)
        i = int(np.argmin(dl))
        if dl[i] < bl: bl, il = dl[i], i
        bf = min(bf, df.min())
    return bl, bf, il

F = fissure(SVG)["principal"] * np.array([1, -1])
bl, bf, il = meilleur(F)
print(f"fissure réelle : libre {bl:.4f} ({meta[il]}) ; 0/180° {bf:.4f}")
dl, _ = disparites(variantes(F)["direct"], W)
top = [(float(dl[i]), *meta[i]) for i in np.argsort(dl)[:8]]
for t in top: print("  %.4f  %-8s %5d m  %.5f N %.5f E" % t)
res = np.array([meilleur(s)[:2] for s in substituts(F, 300, rng)])
pl, pf = float(np.mean(res[:, 0] <= bl)), float(np.mean(res[:, 1] <= bf))
print(f"substituts : médiane libre {np.median(res[:,0]):.4f}, 0/180° {np.median(res[:,1]):.4f} ; part au moins aussi bons : libre {pl:.2f}, 0/180° {pf:.2f}")
json.dump(dict(fenetres=len(W), reel=[bl, bf], meilleur=meta[il], top=top, substituts_mediane=np.median(res, axis=0).tolist(), p=[pl, pf], substituts=res.tolist()),
          open(OUT, "w"), ensure_ascii=False, indent=1)
