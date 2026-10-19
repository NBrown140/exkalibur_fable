"""A52 — téléchargement des eaux et des côtes autour de chaque lieu de la chaîne de la solution (la « toile » de la chasse).
Rayon 8 km (12 km pour la zone finale). France : BD TOPO (WFS data.geopf.fr) — tronçons hydrographiques, limite terre-mer,
contours des surfaces en eau. Royaume-Uni et Espagne : OpenStreetMap (Overpass API) — waterway river/stream/canal,
natural=coastline, contours natural=water. Un fichier par lieu dans <dossier>/<lieu>.json (géométries en lon/lat).
Usage : python -I a52_toile_dl.py <dossier>"""
import sys, os, json, math, time, urllib.parse, urllib.request

DD = sys.argv[1]; os.makedirs(DD, exist_ok=True)
# lieu : (énigme, lat, lon, pays)
LIEUX = {
    "Leon": ("E1", 42.5987, -5.5671, "ES"), "Montsegur": ("E1", 42.8756, 1.8325, "FR"), "Valence": ("E1", 44.9334, 4.8924, "FR"),
    "Urquhart": ("E1", 57.3242, -4.4419, "UK"), "Tour_de_Londres": ("E2/E4", 51.5081, -0.0759, "UK"), "Tintagel": ("E3", 50.6683, -4.7590, "UK"),
    "Silchester": ("E4", 51.3567, -1.0806, "UK"), "Windsor": ("E4", 51.4839, -0.6044, "UK"), "Stonehenge": ("E5", 51.1789, -1.8262, "UK"),
    "Carnac": ("E5", 47.5839, -3.0775, "FR"), "Clermont": ("E6", 45.7797, 3.0863, "FR"), "Cluny": ("E6", 46.4344, 4.6590, "FR"),
    "Citeaux": ("E6", 47.1287, 5.0919, "FR"), "Clairvaux": ("E6/E8", 48.1490, 4.7840, "FR"), "Sainte_Chapelle": ("E6/E7", 48.8554, 2.3450, "FR"),
    "Rennes": ("E7", 48.1113, -1.6800, "FR"), "Lorient": ("E7", 47.7483, -3.3700, "FR"), "Lincoln": ("E8", 53.2344, -0.5386, "UK"),
    "Payns": ("E8", 48.3833, 3.9750, "FR"), "Camors": ("E9", 47.8472, -2.9989, "FR"), "Chartres": ("E9/E10", 48.4470, 1.4880, "FR"),
    "Eilean_Donan": ("E10", 57.2740, -5.5161, "UK"), "Machrie_Moor": ("E10", 55.5406, -5.3170, "UK"), "Saint_Palais": ("E11", 43.3283, -1.0333, "FR"),
    "Grande_Chartreuse": ("E11", 45.3633, 5.7936, "FR"), "Tour_d_Avalon": ("E12", 45.4291, 6.0308, "FR"), "Avallon_Yonne": ("variante", 47.4900, 3.9080, "FR"),
}
def bbox(la, lo, km):
    dla = km / 110.57; dlo = km / (111.32 * math.cos(math.radians(la))); return la - dla, lo - dlo, la + dla, lo + dlo
def get(url, data=None, tries=4):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "exkalibur-a52/1.0"})
            with urllib.request.urlopen(req, timeout=300) as r: return json.loads(r.read())
        except Exception as e:
            print("   nouvel essai", e, flush=True); time.sleep(10 * (k + 1))
    raise RuntimeError(url[:120])
def wfs(couche, s, w, n, e, props):
    cql = f"BBOX(geometrie,{w},{s},{e},{n},'EPSG:4326')"
    url = ("https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&TYPENAMES=" + couche +
           "&OUTPUTFORMAT=application/json&SRSNAME=EPSG:4326&COUNT=20000&PROPERTYNAME=" + props + ",geometrie&CQL_FILTER=" + urllib.parse.quote(cql))
    return get(url)["features"]
def lignes_geo(g):
    t, c = g["type"], g["coordinates"]
    if t == "LineString": return [c]
    if t == "MultiLineString": return c
    if t == "Polygon": return c
    if t == "MultiPolygon": return [r for p in c for r in p]
    return []
tot = 0
for nom, (en, la, lo, pays) in LIEUX.items():
    fn = os.path.join(DD, nom + ".json")
    if os.path.exists(fn): continue
    s, w, n, e = bbox(la, lo, 12 if nom == "Tour_d_Avalon" else 8)
    out = []
    if pays == "FR":
        # WFS en EPSG:4326 : la réponse GeoJSON est déjà en lon/lat
        for couche, props, typ in (("BDTOPO_V3:troncon_hydrographique", "nature,cpx_toponyme_de_cours_d_eau", "eau"),
                                   ("BDTOPO_V3:limite_terre_mer", "type_de_limite", "côte"),
                                   ("BDTOPO_V3:surface_hydrographique", "nature", "contour")):
            for f in wfs(couche, s, w, n, e, props):
                if f["geometry"] is None: continue
                p = f["properties"]; nm = p.get("cpx_toponyme_de_cours_d_eau") or p.get("nature") or p.get("type_de_limite") or ""
                for l in lignes_geo(f["geometry"]):
                    out.append(dict(type=typ, nom=nm, nature=p.get("nature"), coords=[[c[0], c[1]] for c in l]))
    else:
        q = f"""[out:json][timeout:180];(way["waterway"~"^(river|stream|canal)$"]({s},{w},{n},{e});way["natural"="coastline"]({s},{w},{n},{e});way["natural"="water"]({s},{w},{n},{e}););out geom;"""
        data = None
        for serveur in ("https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter",
                        "https://overpass.private.coffee/api/interpreter"):
            try: data = get(serveur, data=urllib.parse.urlencode({"data": q}).encode(), tries=2); break
            except Exception as e: print("   serveur indisponible", serveur, flush=True)
        if data is None: print(nom, "ÉCHEC Overpass", flush=True); continue
        for el in data["elements"]:
            t = el.get("tags", {}); geom = el.get("geometry")
            if not geom: continue
            typ = "côte" if t.get("natural") == "coastline" else ("contour" if t.get("natural") == "water" else "eau")
            out.append(dict(type=typ, nom=t.get("name", ""), nature=t.get("waterway") or t.get("water") or t.get("natural"), coords=[[g["lon"], g["lat"]] for g in geom]))
        time.sleep(5)
    json.dump(dict(lieu=nom, enigme=en, lat=la, lon=lo, pays=pays, objets=out), open(fn, "w"))
    sz = os.path.getsize(fn); tot += sz
    print(f"{nom:<20} {en:<7} {len(out):>6} lignes  {sz/1e6:6.2f} Mo", flush=True)
print(f"total {tot/1e6:.1f} Mo")
