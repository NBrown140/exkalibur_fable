# A41 — téléchargement BD TOPO (géoplateforme IGN, WFS) autour d'Avallon (Yonne), rayon ~3 km
import json, sys, urllib.request, urllib.parse, os
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
base="https://data.geopf.fr/wfs/ows"
lat0,lon0=47.4895,3.9080   # Tour de l'Horloge, Avallon
dl,dL=0.028,0.041          # ~3.1 km
bbox=f"{lat0-dl},{lon0-dL},{lat0+dl},{lon0+dL},urn:ogc:def:crs:EPSG::4326"
layers=["BDTOPO_V3:troncon_de_route","BDTOPO_V3:troncon_hydrographique","BDTOPO_V3:cours_d_eau","BDTOPO_V3:detail_hydrographique",
"BDTOPO_V3:zone_de_vegetation","BDTOPO_V3:batiment","BDTOPO_V3:toponymie_lieux_nommes","BDTOPO_V3:lieu_dit_non_habite",
"BDTOPO_V3:detail_orographique","BDTOPO_V3:construction_ponctuelle","BDTOPO_V3:construction_lineaire","BDTOPO_V3:surface_hydrographique",
"BDTOPO_V3:plan_d_eau","BDTOPO_V3:zone_d_habitation","BDTOPO_V3:itineraire_autre","BDTOPO_V3:zone_d_activite_ou_d_interet","BDTOPO_V3:foret_publique","BDTOPO_V3:ligne_orographique","BDTOPO_V3:toponymie_hydrographie","BDTOPO_V3:toponymie_transport","BDTOPO_V3:toponymie_bati","BDTOPO_V3:commune"]
for L in layers:
    name=L.split(":")[1]; fn=f"{out}/bdtopo_{name}.json"
    feats=[]; start=0
    while True:
        q={"SERVICE":"WFS","VERSION":"2.0.0","REQUEST":"GetFeature","TYPENAMES":L,"OUTPUTFORMAT":"application/json","BBOX":bbox,"COUNT":"5000","STARTINDEX":str(start),"SRSNAME":"EPSG:4326"}
        url=base+"?"+urllib.parse.urlencode(q)
        try:
            with urllib.request.urlopen(url,timeout=180) as r: data=r.read()
            j=json.loads(data)
        except Exception as e:
            print(name,"FAIL",e, (data[:200] if 'data' in dir() else '')); break
        f=j.get("features",[]); feats+=f
        if len(f)<5000: break
        start+=5000
    json.dump({"type":"FeatureCollection","features":feats},open(fn,"w"))
    print(name,len(feats),flush=True)
