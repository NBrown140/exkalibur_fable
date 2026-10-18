# A41 — couches foncier/protection autour d'Avallon (géoplateforme WFS) + cadastre Etalab des 8 communes
import json, sys, urllib.request, urllib.parse, os, gzip
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
base="https://data.geopf.fr/wfs/ows"
lat0,lon0=47.4895,3.9080; dl,dL=0.028,0.041
bbox=f"{lat0-dl},{lon0-dL},{lat0+dl},{lon0+dL},urn:ogc:def:crs:EPSG::4326"
layers=["ONF.FORETS_PUBLIQUES:ONF_FORETS_PUBLIQUES","patrinat_sic:sic","patrinat_zps:zps","patrinat_znieff1:znieff1","patrinat_znieff2:znieff2",
"patrinat_apb:apb","patrinat_apg:apg","patrinat_aphn:aphn","patrinat_rnn:rnn","patrinat_rnr:rnr","patrinat_pnr:pnr","patrinat_cen:cen","patrinat_sc:sc",
"patrinat_ripn:ripn","patrinat_rb:rb","patrinat_inpg:inpg","patrinat_bios:bios","PROTECTEDAREAS.PRSF:prsf","patrinat_gsf:gsf","patrinat_zpr:zpr",
"wfs_du:zone_urba","wfs_du:prescription_surf","wfs_du:prescription_lin","wfs_du:prescription_pct","wfs_du:info_surf","wfs_du:info_lin",
"CADASTRALPARCELS.PARCELLAIRE_EXPRESS:parcelle","CADASTRALPARCELS.PARCELLAIRE_EXPRESS:subdivision_fiscale","HYDROGRAPHY.BCAE.LATEST:bcae_cours_eau","BDTOPO_V3:toponymie_lieux_nommes"]
for L in layers:
    fn=os.path.join(out,L.replace(":","__").replace(".","_")+".json")
    q={"SERVICE":"WFS","VERSION":"2.0.0","REQUEST":"GetFeature","TYPENAMES":L,"OUTPUTFORMAT":"application/json","SRSNAME":"EPSG:4326","BBOX":bbox,"COUNT":"5000"}
    url=base+"?"+urllib.parse.urlencode(q)
    try:
        with urllib.request.urlopen(url,timeout=180) as r: data=r.read()
        try:
            d=json.loads(data); n=len(d.get("features",[])); open(fn,"wb").write(data); print(L,n,"features",flush=True)
        except Exception as e: print(L,"NOTJSON",data[:200])
    except Exception as e: print(L,"ERR",e,flush=True)
for c in ["89025","89011","89159","89235","89306","89378","89203","89433"]:
    for kind in ["parcelles","lieux_dits","sections"]:
        url=f"https://cadastre.data.gouv.fr/bundler/cadastre-etalab/communes/{c}/geojson/{kind}"
        fn=os.path.join(out,f"cadastre-{c}-{kind}.json")
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"}),timeout=300) as r: data=r.read()
            try: data=gzip.decompress(data)
            except Exception: pass
            open(fn,"wb").write(data); print(c,kind,len(json.loads(data).get("features",[])),flush=True)
        except Exception as e: print(c,kind,"ERR",e,flush=True)
