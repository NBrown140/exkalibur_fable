import json, sys, urllib.request, urllib.parse, os
out=sys.argv[1]
base="https://data.geopf.fr/wfs/ows"
lat0,lon0=45.4291,6.0308; dl,dL=0.03,0.045
bbox=f"{lat0-dl},{lon0-dL},{lat0+dl},{lon0+dL},urn:ogc:def:crs:EPSG::4326"
layers=["ONF.FORETS_PUBLIQUES:ONF_FORETS_PUBLIQUES","patrinat_sic:sic","patrinat_zps:zps","patrinat_znieff1:znieff1","patrinat_znieff2:znieff2",
"patrinat_apb:apb","patrinat_apg:apg","patrinat_aphn:aphn","patrinat_rnn:rnn","patrinat_rnr:rnr","patrinat_pnr:pnr","patrinat_cen:cen","patrinat_sc:sc",
"patrinat_ripn:ripn","patrinat_rb:rb","patrinat_inpg:inpg","patrinat_bios:bios","patrinat_pprnn:pprnn","PROTECTEDAREAS.PRSF:prsf","patrinat_gsf:gsf","patrinat_zpr:zpr","patrinat_pn:parc_national",
"wfs_du:zone_urba","wfs_du:prescription_surf","wfs_du:prescription_lin","wfs_du:prescription_pct","wfs_du:info_surf","wfs_du:info_lin","wfs_du:secteur_cc","wfs_du:doc_urba_com","wfs_du:municipality","wfs_du:doc_urba",
"CADASTRALPARCELS.PARCELLAIRE_EXPRESS:parcelle","CADASTRALPARCELS.PARCELLAIRE_EXPRESS:subdivision_fiscale","BDTOPO_V3:foret_publique","BDTOPO_V3:cours_d_eau","BDTOPO_V3:troncon_hydrographique","HYDROGRAPHY.BCAE.LATEST:bcae_cours_eau","MESURES_COMPENSATOIRES:emprises_polygones","BDTOPO_V3:toponymie_lieux_nommes","BDTOPO_V3:lieu_dit_non_habite"]
for L in layers:
    fn=os.path.join(out,L.replace(":","__").replace(".","_")+".json")
    q={"SERVICE":"WFS","VERSION":"2.0.0","REQUEST":"GetFeature","TYPENAMES":L,"OUTPUTFORMAT":"application/json","SRSNAME":"EPSG:4326","BBOX":bbox,"COUNT":"5000"}
    url=base+"?"+urllib.parse.urlencode(q)
    try:
        with urllib.request.urlopen(url,timeout=180) as r: data=r.read()
        try:
            d=json.loads(data); n=len(d.get("features",[])); open(fn,"wb").write(data); print(L,n,"features")
        except Exception as e: print(L,"NOTJSON",data[:300])
    except Exception as e: print(L,"ERR",e)
