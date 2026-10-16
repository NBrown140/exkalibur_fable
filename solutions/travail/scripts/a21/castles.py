import json, urllib.request, urllib.parse, math, time
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'exkalibur-research/1.0 (nbrown)'}),timeout=60))
R=6371.0
def inv(a,b,c,d):
    p1,p2=math.radians(a),math.radians(c); dl=math.radians(d-b)
    dist=2*R*math.asin(math.sqrt(math.sin((p2-p1)/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2))
    az=math.degrees(math.atan2(math.sin(dl)*math.cos(p2),math.cos(p1)*math.sin(p2)-math.sin(p1)*math.cos(p2)*math.cos(dl)))%360
    return dist,az
SP=(43.3292,-1.0325); D=193.125*math.pi
for name,lang in (('château des Marches','fr'),('Castelo de Lindoso','pt'),('château de Bourdeau','fr'),('château du Bourget','fr')):
    j=get('https://www.wikidata.org/w/api.php?'+urllib.parse.urlencode(dict(action='wbsearchentities',search=name,language=lang,format='json',limit=3)))
    for s in j['search'][:2]:
        e=get(f"https://www.wikidata.org/wiki/Special:EntityData/{s['id']}.json")['entities'][s['id']]
        c=e['claims'].get('P625')
        if not c: continue
        v=c[0]['mainsnak']['datavalue']['value']; d,a=inv(*SP,v['latitude'],v['longitude'])
        print(name,s['id'],s.get('description',''),round(v['latitude'],5),round(v['longitude'],5),'dist %.2f km (D·π=%.2f, écart %+.2f %%) cap %.2f°'%(d,D,100*(d-D)/D,a))
        time.sleep(1)
