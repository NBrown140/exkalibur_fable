"""A29 (c)(d)(e) — inventaire OSM brut (API map, tuiles .osm) des objets ponctuels numérotés ou « de série »
autour de la tour d'Avalon, puis test des paires à 1 850 m ± 1 %.

Usage : uv run --with shapely python -I a29_osm_objects.py <dossier_tuiles_osm> <sortie.json>
"""
import glob, json, math, sys, os
import xml.etree.ElementTree as ET

LAT0, LON0 = 45.4291, 6.0308
KX = 111320 * math.cos(math.radians(LAT0)); KY = 110950
def xy(lat, lon): return ((lon - LON0) * KX, (lat - LAT0) * KY)

KEYS_INTERET = {
    "historic": None, "man_made": {"cross", "survey_point", "boundary_stone", "milestone", "marker", "flagpole", "monitoring_station", "water_well", "cairn"},
    "amenity": {"place_of_worship", "shelter", "fountain", "drinking_water", "bench", "grave_yard"},
    "building": {"chapel", "church", "shrine", "hut", "cabin"},
    "power": {"tower", "pole", "substation", "portal"},
    "leisure": {"fitness_station", "golf_course", "picnic_table", "firepit", "pitch"},
    "information": None, "tourism": None, "railway": {"level_crossing", "crossing", "milestone"},
    "natural": {"stone", "rock", "tree", "spring", "waterfall", "peak", "saddle", "cave_entrance"},
    "highway": {"milestone", "street_lamp"}, "waterway": {"waterfall", "weir", "dam"}, "bridge": None, "barrier": {"gate", "stile", "bollard"},
    "emergency": None, "boundary": None,
}
def interesting(t):
    if "ref" in t: return True
    for k, vals in KEYS_INTERET.items():
        if k in t and (vals is None or t[k] in vals): return True
    return False

d = sys.argv[1]; out = sys.argv[2]
nodes = {}; objs = []; ways_seen = set(); nodes_seen = set()
for f in sorted(glob.glob(os.path.join(d, "*.osm"))):
    root = ET.parse(f).getroot()
    for n in root.iter("node"):
        nodes[n.get("id")] = (float(n.get("lat")), float(n.get("lon")))
    for n in root.iter("node"):
        t = {tg.get("k"): tg.get("v") for tg in n.findall("tag")}
        if t and interesting(t) and n.get("id") not in nodes_seen:
            nodes_seen.add(n.get("id"))
            objs.append({"type": "node", "id": n.get("id"), "lat": float(n.get("lat")), "lon": float(n.get("lon")), "tags": t})
    for w in root.iter("way"):
        t = {tg.get("k"): tg.get("v") for tg in w.findall("tag")}
        if t and interesting(t) and w.get("id") not in ways_seen:
            pts = [nodes[nd.get("ref")] for nd in w.findall("nd") if nd.get("ref") in nodes]
            if not pts: continue
            ways_seen.add(w.get("id"))
            la = sum(p[0] for p in pts) / len(pts); lo = sum(p[1] for p in pts) / len(pts)
            objs.append({"type": "way", "id": w.get("id"), "lat": la, "lon": lo, "tags": t, "npts": len(pts)})
for o in objs:
    x, y = xy(o["lat"], o["lon"]); o["d_tour"] = round(math.hypot(x, y)); o["az_tour"] = round(math.degrees(math.atan2(x, y)) % 360)
objs = [o for o in objs if o["d_tour"] <= 6000]
json.dump(objs, open(out, "w"), ensure_ascii=False, indent=0)
print(f"{len(objs)} objets d'intérêt à moins de 6 km")
from collections import Counter
c = Counter()
for o in objs:
    t = o["tags"]
    for k in ("historic", "man_made", "natural", "amenity", "power", "leisure", "information", "tourism", "railway", "highway", "waterway", "building", "barrier"):
        if k in t: c[(k, t[k])] += 1
    if "ref" in t: c[("ref", t.get("power") or t.get("highway") or t.get("railway") or t.get("route") or "?")] += 1
for k, v in sorted(c.items(), key=lambda kv: -kv[1]): print(f"  {v:4d}  {k}")
print("\n== objets avec ref (numérotés) à moins de 4 km ==")
for o in sorted(objs, key=lambda o: o["d_tour"]):
    if "ref" in o["tags"] and o["d_tour"] < 4000 and o["type"] == "node":
        print(f"  {o['d_tour']:5d} m az {o['az_tour']:3d}  ref={o['tags']['ref']!r:12s} {o['lat']:.5f},{o['lon']:.5f} {dict((k,v) for k,v in o['tags'].items() if k!='ref')}")
print("\n== croix, oratoires, chapelles, bornes, pierres, sources, cascades, arbres, abris, tables d'orientation à moins de 4 km ==")
for o in sorted(objs, key=lambda o: o["d_tour"]):
    t = o["tags"]
    if o["d_tour"] < 4000 and (t.get("historic") or t.get("man_made") in ("cross", "survey_point", "boundary_stone", "milestone", "marker", "cairn", "water_well") or t.get("natural") in ("stone", "rock", "tree", "spring", "waterfall", "cave_entrance") or t.get("amenity") in ("place_of_worship", "shelter", "fountain") or t.get("building") in ("chapel", "church", "shrine") or t.get("information") or t.get("tourism") or t.get("leisure") == "fitness_station"):
        print(f"  {o['d_tour']:5d} m az {o['az_tour']:3d}  {o['lat']:.5f},{o['lon']:.5f} {t}")
