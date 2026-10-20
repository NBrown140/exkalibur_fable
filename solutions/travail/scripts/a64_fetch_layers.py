import json, urllib.request, urllib.parse, sys
base="https://data.geopf.fr/wfs/ows"
lat0,lon0=45.4291,6.0308; dl,dL=0.035,0.05
bbox=f"{lat0-dl},{lon0-dL},{lat0+dl},{lon0+dL},urn:ogc:def:crs:EPSG::4326"
for L in ["BDTOPO_V3:troncon_de_route","BDTOPO_V3:troncon_hydrographique","BDTOPO_V3:batiment","BDTOPO_V3:foret_publique","ONF.FORETS_PUBLIQUES:ONF_FORETS_PUBLIQUES","BDTOPO_V3:zone_de_vegetation"]:
    feats=[]; start=0
    while True:
        q={"SERVICE":"WFS","VERSION":"2.0.0","REQUEST":"GetFeature","TYPENAMES":L,"OUTPUTFORMAT":"application/json","SRSNAME":"EPSG:4326","BBOX":bbox,"COUNT":"5000","STARTINDEX":str(start)}
        with urllib.request.urlopen(base+"?"+urllib.parse.urlencode(q),timeout=300) as r: d=json.loads(r.read())
        f=d.get("features",[]); feats+=f
        if len(f)<5000: break
        start+=5000
    json.dump({"type":"FeatureCollection","features":feats},open(L.split(":")[1]+".json","w")); print(L,len(feats),flush=True)
