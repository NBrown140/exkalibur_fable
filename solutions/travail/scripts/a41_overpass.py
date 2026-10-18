# A41 — OSM Overpass autour d'Avallon : remparts, tours, portes, rochers, cascades, chemins, noms
import json, sys, urllib.request, urllib.parse, time
out=sys.argv[1]
lat0,lon0=47.4895,3.9080; r=3200
q=f"""[out:json][timeout:180];
(
  nwr(around:{r},{lat0},{lon0})["historic"];
  nwr(around:{r},{lat0},{lon0})["barrier"="city_wall"];
  nwr(around:{r},{lat0},{lon0})["man_made"~"tower|wall"];
  nwr(around:{r},{lat0},{lon0})["natural"~"rock|stone|cliff|bare_rock|peak|spring|water"];
  nwr(around:{r},{lat0},{lon0})["waterway"];
  nwr(around:{r},{lat0},{lon0})["tourism"~"viewpoint|attraction|camp_site|picnic_site"];
  nwr(around:{r},{lat0},{lon0})["leisure"~"park|garden|nature_reserve"];
  nwr(around:{r},{lat0},{lon0})["boundary"~"protected_area|national_park"];
    nwr(around:{r},{lat0},{lon0})["highway"~"path|track|footway|steps|bridleway"];
  nwr(around:{r},{lat0},{lon0})["route"~"hiking|foot"];
  nwr(around:{r},{lat0},{lon0})["amenity"="cafe"];
);
out body geom;"""
URLS=["https://overpass.kumi.systems/api/interpreter","https://overpass-api.de/api/interpreter","https://overpass.private.coffee/api/interpreter"]
d=None
for attempt in range(6):
    try:
        req=urllib.request.Request(URLS[attempt%3],data=urllib.parse.urlencode({"data":q}).encode(),headers={"User-Agent":"a41-exkalibur/1.0","Accept":"application/json"})
        with urllib.request.urlopen(req,timeout=300) as rr: d=json.loads(rr.read())
        break
    except Exception as e:
        print("retry",URLS[attempt%3],e,file=sys.stderr); time.sleep(8)
json.dump(d,open(out,"w"))
print("elements",len(d.get("elements",[])))
