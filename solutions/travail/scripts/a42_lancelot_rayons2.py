import math, json, urllib.request, urllib.parse, time
from pyproj import Geod
g=Geod(ellps='WGS84'); SP=(-1.0325,43.3292); D=193.4; L=D*math.pi*1000
def rev(lat,lon):
    try:
        u="https://nominatim.openstreetmap.org/reverse?"+urllib.parse.urlencode({'lat':lat,'lon':lon,'format':'json','zoom':10})
        r=urllib.request.Request(u,headers={'User-Agent':'exkalibur-research/1.0'}); j=json.load(urllib.request.urlopen(r,timeout=20))
        a=j.get('address',{}); c=a.get('country_code','?'); return c+' '+(a.get('town') or a.get('village') or a.get('municipality') or a.get('city') or '?')+', '+(a.get('county') or a.get('state') or '')
    except Exception as e: return 'err'
seat=(27.4,34.2,41.0)
for king,kn in [(90,'roi E'),(180,'roi S'),(270,'roi O')]:
    for sense,sn in [(1,'horaire'),(-1,'antihoraire')]:
        for a in seat:
            az=(king+sense*a)%360; lon,lat,_=g.fwd(*SP,az,L); print(f'{kn} {sn:11s} {a:4.1f} -> az {az:5.1f} : {lat:.3f},{lon:.3f} {rev(lat,lon)}'); time.sleep(1.1)
for a in seat:
    az=(-a)%360; lon,lat,_=g.fwd(*SP,az,L); print(f'roi N antihoraire {a:4.1f} -> az {az:5.1f} : {lat:.3f},{lon:.3f} {rev(lat,lon)}'); time.sleep(1.1)
