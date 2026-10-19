"""A52 — téléchargement des tronçons hydrographiques BD TOPO (pleine résolution) des fleuves et grandes rivières de
métropole (importances 1 et 2 de la couche cours_d_eau), par le WFS de la Géoplateforme (data.geopf.fr).
La couche cours_d_eau ne porte qu'une géométrie partielle (25 km pour l'Isère, qui en fait 286) : on reconstitue
chaque cours d'eau à partir de ses tronçons (attribut cpx_toponyme_de_cours_d_eau).
Données : les noms viennent de bdtopo_cours_eau_imp1.json et _imp2.json (déjà filtrés sur la métropole).
Usage : python -I a52_fleuves_dl.py <dossier_données>"""
import sys, os, json, time, urllib.parse, urllib.request

DD = sys.argv[1]
os.makedirs(os.path.join(DD, "troncons"), exist_ok=True)
noms = sorted({f["properties"]["toponyme"] for imp in (1, 2)
               for f in json.load(open(os.path.join(DD, f"bdtopo_cours_eau_imp{imp}.json")))["features"] if f["properties"]["toponyme"]})
print(len(noms), "cours d'eau", flush=True)
tot = 0
for i, nom in enumerate(noms):
    fn = os.path.join(DD, "troncons", f"{i:03d}.json")
    if os.path.exists(fn): continue
    cql = "cpx_toponyme_de_cours_d_eau='" + nom.replace("'", "''") + "'"
    url = ("https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&TYPENAMES=BDTOPO_V3:troncon_hydrographique"
           "&OUTPUTFORMAT=application/json&SRSNAME=EPSG:2154&COUNT=50000"
           "&PROPERTYNAME=cpx_toponyme_de_cours_d_eau,type_de_bras,reseau_principal_coulant,geometrie&CQL_FILTER=" + urllib.parse.quote(cql))
    for essai in range(4):
        try:
            with urllib.request.urlopen(url, timeout=600) as r: data = r.read()
            json.loads(data); break
        except Exception as e:
            print("  nouvel essai", nom, e, flush=True); time.sleep(5 * (essai + 1)); data = None
    if data is None: print("ÉCHEC", nom, flush=True); continue
    open(fn, "wb").write(data); tot += len(data)
    print(f"{i:03d} {nom:<34} {len(json.loads(data)['features']):>6} tronçons  {len(data)/1e6:6.2f} Mo", flush=True)
    time.sleep(0.5)
print(f"total {tot/1e6:.1f} Mo")
