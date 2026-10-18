"""A29 (b) — parcelles forestières ONF n° 3 et n° 11 (et 13) de chaque forêt publique autour de la tour d'Avalon.

Usage : uv run --with shapely python -I a29_onf_3_11.py <onf_parcelles.json (GeoJSON, service ArcGIS ONF, couche 11 parc_publ_fr)>
Champ ccod_prf = numéro (ou lettre) de parcelle forestière ; llib_frt = nom de la forêt.
"""
import json, math, sys, re
from shapely.geometry import shape, Point
from shapely.ops import transform
LAT0, LON0 = 45.4291, 6.0308
KX = 111320 * math.cos(math.radians(LAT0)); KY = 110950
tr = lambda g: transform(lambda x, y, z=None: ((x - LON0) * KX, (y - LAT0) * KY), g)
U = lambda p: (round(LAT0 + p.y / KY, 5), round(LON0 + p.x / KX, 5))
TOUR = Point(0, 0); D10 = 1850.0
j = json.load(open(sys.argv[1]))
forets = {}
for f in j["features"]:
    p = f["properties"]; g = tr(shape(f["geometry"]))
    forets.setdefault(p["llib_frt"], {}).setdefault(str(p["ccod_prf"]).strip(), []).append(g)
for name, d in sorted(forets.items(), key=lambda kv: min(min(g.distance(TOUR) for g in gs) for gs in kv[1].values())):
    dmin = min(min(g.distance(TOUR) for g in gs) for gs in d.values())
    nums = sorted(d, key=lambda s: (not s.isdigit(), int(s) if s.isdigit() else 0, s))
    print(f"\n{name} : {len(d)} parcelles (distance min à la tour {dmin:.0f} m) ; numéros : {nums}")
    letters = [k for k in nums if len(k) == 1 and k.isalpha()]
    def get(n):
        """n = rang (« 3 », « 11 », « 13 ») : parcelle numérotée n, ou, si la forêt est lettrée (A, B, C…), la n-ième lettre."""
        gs = d.get(n) or d.get(n.zfill(2)) or d.get(n.zfill(3))
        if not gs and letters and int(n) <= len(letters): gs = d.get(letters[int(n) - 1]); print(f"   rang {n} → lettre {letters[int(n) - 1]}")
        if not gs: return None
        from shapely.ops import unary_union
        return unary_union(gs)
    g3, g11, g13 = get("3"), get("11"), get("13")
    if g3 is not None and g11 is not None:
        dc = g3.centroid.distance(g11.centroid); db = g3.distance(g11); dh = g3.hausdorff_distance(g11)
        flag = " <== 1 850 m atteignable" if db <= D10 * 1.01 and dh >= D10 * 0.99 else ""
        print(f"   3 ↔ 11 : centroïdes {dc:.0f} m ({(dc/D10-1)*100:+.1f} %), bords {db:.0f} m, max {dh:.0f} m{flag}")
        print(f"   3 : centroïde {U(g3.centroid)}, {g3.area/1e4:.1f} ha, d tour {g3.distance(TOUR):.0f} m ; 11 : centroïde {U(g11.centroid)}, {g11.area/1e4:.1f} ha, d tour {g11.distance(TOUR):.0f} m")
        if g13 is not None: print(f"   13 : centroïde {U(g13.centroid)}, d tour {g13.distance(TOUR):.0f} m, d(3,13) centroïdes {g3.centroid.distance(g13.centroid):.0f} m")
        # points des parcelles 3 et 11 exactement à 1 850 m : la bande de la parcelle 11 à 1 850 m ± 1 % d'un point de la 3
        if db <= D10 * 1.01 and dh >= D10 * 0.99:
            ring = g3.buffer(D10 * 1.01).difference(g3.buffer(D10 * 0.99))
            inter = g11.intersection(ring)
            print(f"   zone de la parcelle 11 à 1 850 m ± 1 % d'un point de la 3 : {inter.area/1e4:.1f} ha sur {g11.area/1e4:.1f} ha ; centroïde {U(inter.centroid) if not inter.is_empty else None}")
    else:
        print(f"   parcelles 3 et/ou 11 absentes (3: {'oui' if g3 is not None else 'non'}, 11: {'oui' if g11 is not None else 'non'})")
