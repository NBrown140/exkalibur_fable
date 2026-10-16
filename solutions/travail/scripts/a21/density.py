# Densité locale des fortifications Wikidata (même filtre de types) dans un rayon de 25 km
import json, urllib.request, urllib.parse, time, math
pts={'Les Marches':(45.4946,5.9825),'Lindoso':(41.8579,-8.1726),'Bourdeau':(45.7016,5.8623),'Crozon':(48.2181,-4.5109),'Eure-et-Loir':(48.4152,1.8097),'Loiret':(48.1129,2.7317),'Yonne':(47.756,3.5273),'Argyll':(55.93,-5.46)}
for n,(la,lo) in pts.items():
    q=f"""SELECT (COUNT(DISTINCT ?it) AS ?n) WHERE {{ SERVICE wikibase:around {{ ?it wdt:P625 ?loc . bd:serviceParam wikibase:center "Point({lo} {la})"^^geo:wktLiteral . bd:serviceParam wikibase:radius "25" . }}
 ?it wdt:P31/wdt:P279* ?type . VALUES ?type {{ wd:Q23413 wd:Q57821 wd:Q16748868 wd:Q12518 wd:Q1785071 wd:Q88205 wd:Q20034791 }} }}"""
    u='https://query.wikidata.org/sparql?'+urllib.parse.urlencode({'query':q,'format':'json'})
    for att in range(4):
        try:
            j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'exkalibur-research/1.0 (nbrown)'}),timeout=120)); break
        except Exception as e: j=None; time.sleep(15)
    c=int(j['results']['bindings'][0]['n']['value']) if j else -1
    print(n,c,'objets ; densité %.3f /km²'%(c/(math.pi*625)))
    time.sleep(4)
