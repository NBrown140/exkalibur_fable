"""A68 - Parcelle cadastrale (Etalab 38426) et parcelle forestière ONF des jonctions du secteur est et des points de référence.
Usage : python3 -I a68_foncier.py <a64_jonctions.json> <parcelles_38426.json(.gz)> <onf.geojson> <canopee.json> <sortie.json>
"""
import gzip, json, sys
from shapely.geometry import shape, Point

J = json.load(open(sys.argv[1]))
raw = open(sys.argv[2], "rb").read()
P = json.loads(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)["features"]
O = json.load(open(sys.argv[3]))["features"]
C = json.load(open(sys.argv[4]))
PG = [(shape(f["geometry"]), f["properties"]) for f in P if f["geometry"]]
OG = [(shape(f["geometry"]), f["properties"]) for f in O if f["geometry"]]
sel = sorted([j for j in J if 85 <= j["az_tour"] <= 112 and j["d_tour"] <= 2600], key=lambda j: j["d_tour"])
pts = [(f"J{k:02d}", j["lat"], j["lon"]) for k, j in enumerate(sel)]
pts += [("TireLoup_BDTOPO", 45.42679, 6.05105), ("TireLoup_cadastre", 45.42589, 6.05370), ("GrandeCote", 45.42374, 6.05219),
        ("CretBrule", 45.41274, 6.05758), ("Tapon_BDTOPO", 45.42965, 6.05384)]
out = {}
for nm, la, lo in pts:
    p = Point(lo, la)
    par = [pr for g, pr in PG if g.contains(p)]
    onf = [pr for g, pr in OG if g.contains(p)]
    donf = min(g.distance(p) for g, pr in OG) * 78000
    out[nm] = dict(lat=la, lon=lo, parcelle=(par[0]["section"] + " " + par[0]["numero"] + f" ({par[0]['contenance']} m²)") if par else "hors parcelle (voirie/cours d'eau ?)",
                   onf=(onf[0]["llib_frt"] + " / " + str(onf[0].get("ccod_prf") or onf[0].get("llib_prf") or "")) if onf else f"non (à {donf:.0f} m)",
                   **{k: C.get(nm, {}).get(k) for k in ("trouee_m2", "f2_15", "h_pt")})
    print(nm, out[nm])
json.dump(out, open(sys.argv[5], "w"), ensure_ascii=False, indent=1)
