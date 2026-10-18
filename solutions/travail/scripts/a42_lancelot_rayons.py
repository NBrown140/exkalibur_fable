import math, json, urllib.request, urllib.parse, time
from pyproj import Geod
g=Geod(ellps='WGS84'); SP=(-1.0325,43.3292); D=193.4; L=D*math.pi*1000
def rev(lat,lon):
    try:
        u="https://nominatim.openstreetmap.org/reverse?"+urllib.parse.urlencode({'lat':lat,'lon':lon,'format':'json','zoom':10})
        r=urllib.request.Request(u,headers={'User-Agent':'exkalibur-research/1.0'}); j=json.load(urllib.request.urlopen(r,timeout=20))
        a=j.get('address',{}); return (a.get('town') or a.get('village') or a.get('municipality') or a.get('city') or '?')+', '+(a.get('county') or a.get('state') or '')
    except Exception as e: return 'err'
rays={'mesure bord int 27.4':27.4,'mesure centre 34.2':34.2,'mesure bord ext 41.0':41.0,'mod25 bord 21.6':21.6,'mod25 centre 28.8':28.8,'mod25 bord 36.0':36.0,'mod24 bord 22.5':22.5,'mod24 centre 30':30.0,'mod24 bord 37.5':37.5,'Avallon 38.1':38.1}
print('--- roi au nord, sens horaire, depuis Saint-Palais, D*pi ---')
for n,a in rays.items():
    lon,lat,_=g.fwd(*SP,a,L); print(f'{n:22s} az {a:5.1f} -> {lat:.4f},{lon:.4f} : {rev(lat,lon)}'); time.sleep(1.1)
print('--- orientation du roi necessaire pour que Lancelot (mesure) vise l Isere (65.0) ---')
for n,a in [('bord int',27.4),('centre',34.2),('bord ext',41.0)]:
    print(f'  {n}: roi a {65.0-a:5.1f} deg')
# bearings from Saint-Palais to hunt points, to see if any equals 24-38
P={'Winchester':(-1.3197,51.0627),'Eilean Donan':(-5.5161,57.2740),'Machrie Moor':(-5.3137,55.5408),'Chartres':(1.4875,48.4478),'Sainte-Chapelle':(2.3450,48.8554),'Lorient':(-3.3674,47.7515),'Rennes':(-1.6834,48.1116),'Carnac':(-3.0840,47.5930),'Stonehenge':(-1.8262,51.1789),'Tour de Londres':(-0.0759,51.5081),'Lincoln':(-0.5361,53.2343),'Payns':(3.9750,48.3831),'Camors':(-3.0060,47.8313),'Leon':(-5.5667,42.5990),'Valence':(-0.3763,39.4755),'Urquhart':(-4.4420,57.3241),'Montsegur':(1.8325,42.8760),'Tintagel':(-4.7598,50.6683),'Westminster':(-0.1273,51.4994),'Silchester':(-1.0845,51.3585),'Jerusalem':(35.2354,31.7784),'Roncevaux':(-1.3198,43.0095),'Clairvaux':(4.7885,48.1483),'Cluny':(4.6589,46.4343),'Citeaux':(5.0939,47.1285),'Clermont':(3.0866,45.7787),'Grande-Chartreuse':(5.7903,45.3636)}
print('--- caps depuis Saint-Palais vers les points de la chasse ---')
for n,p in P.items():
    az,_,d=g.inv(*SP,*p); print(f'  {n:16s} az {az%360:6.1f}  d {d/1000:6.0f} km')
