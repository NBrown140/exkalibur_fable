"""Itinéraire à pied de la tour d'Avalon à K7 sur le réseau BD TOPO (routes, chemins, sentiers), avec profil.

python3 solutions/travail/scripts/itineraire_tour_k7.py  → solutions/carte_terrain/donnees/itineraire_tour_k7.json
"""
import json, math, os, sys
import networkx as nx
RAC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")
sys.path.insert(0, os.path.join(RAC, "e12_lab", "donnees", "scripts"))
import terrain as T

EXCLUS = {"Type autoroutier", "Bretelle", "Route à 2 chaussées"}
TOUR, K7 = T.TOUR, (45.41856, 6.04873)

def d(a, b):
    return T.dist_az(a, b)[0]

G = nx.Graph()
for f in json.load(open(os.path.join(RAC, "e12_lab", "donnees", "bdtopo_troncon_de_route.geojson")))["features"]:
    p, g = f["properties"], f["geometry"]
    if not g or p.get("nature") in EXCLUS or p.get("prive") is True:
        continue
    for c in ([g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]):
        pts = [(round(q[1], 7), round(q[0], 7)) for q in c]
        for a, b in zip(pts[:-1], pts[1:]):
            G.add_edge(a, b, w=d(a, b), nature=p.get("nature"), nom=p.get("nom_voie_ban_gauche") or "")

def proche(p):
    return min(G.nodes, key=lambda n: d(n, p))

s, t = proche(TOUR), proche(K7)
chemin = nx.shortest_path(G, s, t, weight="w")
L, cum, prof, troncons = 0.0, [0.0], [], []
for a, b in zip(chemin[:-1], chemin[1:]):
    e = G.edges[a, b]
    L += e["w"]; cum.append(L)
    lab = e["nature"] + (f" ({e['nom']})" if e["nom"] else "")
    if troncons and troncons[-1][0] == lab:
        troncons[-1][1] += e["w"]
    else:
        troncons.append([lab, e["w"]])
z = [T.alt(*p) for p in chemin]
dp = sum(max(0, b - a) for a, b in zip(z[:-1], z[1:]))
dm = sum(max(0, a - b) for a, b in zip(z[:-1], z[1:]))
# temps de marche : 4,5 km/h + 1 h par 400 m de montée (règle des randonneurs)
temps = L / 4500 * 60 + dp / 400 * 60
out = {"depart": s, "arrivee": t, "ecart_depart_m": round(d(s, TOUR)), "ecart_arrivee_m": round(d(t, K7)),
       "points": chemin, "cumul_m": [round(x) for x in cum], "alt_m": [round(x, 1) for x in z],
       "longueur_m": round(L), "denivele_plus_m": round(dp), "denivele_moins_m": round(dm), "temps_min": round(temps),
       "troncons": [[a, round(b)] for a, b in troncons]}
json.dump(out, open(os.path.join(RAC, "solutions", "carte_terrain", "donnees", "itineraire_tour_k7.json"), "w"), ensure_ascii=False, indent=1)
print(f"{L:.0f} m, D+ {dp:.0f} m, D- {dm:.0f} m, ~{temps:.0f} min ; départ à {d(s, TOUR):.0f} m de la tour, arrivée à {d(t, K7):.0f} m de K7")
for a, b in troncons:
    print(f"  {b:6.0f} m  {a}")
