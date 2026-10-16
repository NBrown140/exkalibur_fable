# Arrivées à D·π = 606,7 km (sphère 6 371 km) pour les angles mesurés sur la table ; géocodage inverse Nominatim
import math, json, time, urllib.request, urllib.parse
R=6371.0; D=193.125*math.pi
def dest(lat,lon,az,d):
    p1,l1,a=map(math.radians,(lat,lon,az)); dr=d/R
    p2=math.asin(math.sin(p1)*math.cos(dr)+math.cos(p1)*math.sin(dr)*math.cos(a))
    l2=l1+math.atan2(math.sin(a)*math.sin(dr)*math.cos(p1),math.cos(dr)-math.sin(p1)*math.sin(p2))
    return math.degrees(p2),(math.degrees(l2)+540)%360-180
def rev(lat,lon):
    u='https://nominatim.openstreetmap.org/reverse?'+urllib.parse.urlencode(dict(lat=f'{lat:.5f}',lon=f'{lon:.5f}',format='jsonv2',zoom=12,**{'accept-language':'fr'}))
    try:
        j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'exkalibur-research/1.0'}),timeout=30))
        return j.get('display_name','(mer / rien)') if 'error' not in j else '(mer)'
    except Exception as e: return f'err {e}'
ANG={
 'Galahallt centre mesuré':20.25,'Galahallt miroir':339.75,
 'Launcelot centre':34.2,'Launcelot miroir':325.8,
 'Pcyvale centre':61.85,'Pcyvale miroir':298.15,'Pcyvale encre':62.52,
 'Ectorde (Hector) centre':256.8,'Ectorde miroir':103.2,
 'Mordrede centre':339.7,'Mordrede miroir':20.3,'Mordrede S':334.84,
 'Bord Galahallt/Launcelot':27.45,'Bord Alynore/Mordrede':332.5,
 'Épée pointe':334.2,'Épée miroir':25.8,'Épée/horizontale posé en cap':64.2,
 'Sépale ext. de la rose':66.4,
}
out={}
for site,(la,lo) in {'Saint-Palais':(43.3292,-1.0325),'Winchester':(51.0627,-1.3197)}.items():
    for k,a in ANG.items():
        p=dest(la,lo,a,D); n=rev(*p); time.sleep(1.1)
        out[f'{site}|{k}']=dict(az=a,lat=p[0],lon=p[1],lieu=n)
        print(f'{site:12s} {k:30s} {a:7.2f}  {p[0]:8.4f} {p[1]:8.4f}  {n[:110]}')
json.dump(out,open('/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/bdddf0bf-827c-4aff-b713-5a21a862a9f6/scratchpad/chantier4/work/arrivees.json','w'),ensure_ascii=False,indent=1)
