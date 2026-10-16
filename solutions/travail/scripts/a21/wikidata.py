# Fortifications Wikidata (château, fort, tour, enceinte…) à moins de 3 km des arrivées terrestres
import json, time, urllib.request, urllib.parse
W='/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/bdddf0bf-827c-4aff-b713-5a21a862a9f6/scratchpad/chantier4/work'
A=json.load(open(W+'/arrivees.json')); seen={}; res={}
for k,v in A.items():
    if v['lieu'].startswith('(mer'): continue
    key=(round(v['lat'],2),round(v['lon'],2))
    if key in seen: res[k]=seen[key]; continue
    q=f"""SELECT ?it ?itLabel ?typeLabel ?dist WHERE {{
 SERVICE wikibase:around {{ ?it wdt:P625 ?loc . bd:serviceParam wikibase:center "Point({v['lon']} {v['lat']})"^^geo:wktLiteral . bd:serviceParam wikibase:radius "3" . bd:serviceParam wikibase:distance ?dist . }}
 ?it wdt:P31/wdt:P279* ?type . VALUES ?type {{ wd:Q23413 wd:Q57821 wd:Q16748868 wd:Q12518 wd:Q1785071 wd:Q88205 wd:Q20034791 }}
 SERVICE wikibase:label {{ bd:serviceParam wikibase:language "fr,en". }} }} ORDER BY ?dist LIMIT 15"""
    u='https://query.wikidata.org/sparql?'+urllib.parse.urlencode({'query':q,'format':'json'})
    try:
        j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'exkalibur-research/1.0 (nbrown)'}),timeout=90))
        items=sorted({(round(float(b['dist']['value']),2),b['itLabel']['value'],b['typeLabel']['value']) for b in j['results']['bindings']})
    except Exception as e: items=[('err',str(e))]
    seen[key]=items; res[k]=items
    print(k,round(v['lat'],4),round(v['lon'],4),items[:6]); time.sleep(2)
json.dump(res,open(W+'/fortifs_wd.json','w'),ensure_ascii=False,indent=1)
