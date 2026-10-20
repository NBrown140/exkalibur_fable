import json, math
import numpy as np
rows=json.load(open("junctions.json"))
vis=lambda r:(r["vis_tour"]>0 or r["vis_rue"]>0)
strict=lambda r: vis(r) and r["d_hydro"]<=100 and r["public"] and r["d_bat"]>=100
relax=lambda r: vis(r) and r["d_hydro"]<=100 and r["d_bat"]>=100
def tag(r): return "STRICT" if strict(r) else ("relax" if relax(r) else "-")
def show(r,extra=""): print(f"  {r['lat']} {r['lon']} tour {r['d_tour']}m {r['az_tour']}° | rue {r['d_rue']}m {r['az_rue']}° | vis {r['vis_tour']}/{r['vis_rue']} eau {r['d_hydro']} {'perm' if r['perm'] else 'int'} bat {r['d_bat']} pub {r['public']} | {tag(r)} {extra}")
N=len(rows); print("jonctions:",N,"relax:",sum(map(relax,rows)),"strict:",sum(map(strict,rows)))
print("\n=== A. Cadran de 14 secteurs, rayon 949 m (corde 3->11 = 1850 m)")
r14=1850/(2*math.sin(math.radians(8*360/14/2)));print("rayon exact %.1f m"%r14)
for o in ("tour","rue"):
    ann=[r for r in rows if abs(r["d_"+o]-r14)<=50]
    print(f" depuis {o}: {len(ann)} jonctions dans l'anneau ±50 m, dont relax {sum(map(relax,ann))}, strict {sum(map(strict,ann))}")
    for r in ann:
        if relax(r):
            a=r["az_"+o]
            # station 3 ici -> station 1 à a-2*25.71 (sens horaire) ou a+2*25.71 ; station 11 à a±205.7
            show(r,f"| si st.3: st.1 à {(a-51.43)%360:.1f}° ou {(a+51.43)%360:.1f}° ; si st.11: st.1 à {(a-257.1)%360:.1f}° ou {(a+257.1)%360:.1f}°")
    # paires: deux jonctions (toutes) dans l'anneau séparées de 154.3° ±3
    ann_all=ann; pairs=[]
    for i,a in enumerate(ann_all):
        for b in ann_all[i+1:]:
            da=abs((a["az_"+o]-b["az_"+o]+180)%360-180)
            ch=math.hypot(a["x"]-b["x"],a["y"]-b["y"])
            if abs(ch-1850)<=60: pairs.append((a,b,da,ch))
    print(f"  paires de jonctions de l'anneau à 1850±60 m l'une de l'autre: {len(pairs)}")
    for a,b,da,ch in pairs:
        if relax(a) or relax(b): print(f"   - {a['lat']},{a['lon']} [{tag(a)}] / {b['lat']},{b['lon']} [{tag(b)}] écart {da:.1f}° corde {ch:.0f} m")
print("\n=== B. Via Dolorosa, rotation et miroir libres, échelle 3-11 = 1850 m")
S={1:(31.780321,35.233931),2:(31.780412,35.233764),3:(31.779914,35.232163),11:(31.778315,35.229972),12:(31.778399,35.229962),13:(31.778359,35.229959),9:(31.778611,35.230372)}
def en(la,lo,la0,lo0): return ((lo-lo0)*math.radians(1)*6371000*math.cos(math.radians(la0)),(la-la0)*math.radians(1)*6371000)
for anc in (1,2,9,12,13):
    P={k:en(*v,*S[anc]) for k,v in S.items()}; k=1850/math.dist(P[3],P[11])
    d3=math.hypot(*P[3])*k; d11=math.hypot(*P[11])*k
    a3=math.degrees(math.atan2(*P[3])); a11=math.degrees(math.atan2(*P[11])); dA=(a11-a3+180)%360-180
    print(f" ancre station {anc} au rempart : st.3 à {d3:.0f} m, st.11 à {d11:.0f} m, écart angulaire {dA:+.1f}° (miroir {-dA:+.1f}°)")
    for o in ("tour","rue"):
        best=[]
        for r3 in rows:
            if abs(r3["d_"+o]-d3)>60: continue
            for sgn in (1,-1):
                az11=(r3["az_"+o]+sgn*dA)%360
                x11=d11*math.sin(math.radians(az11))+(0 if o=="tour" else rows[0]["x"]*0); y11=d11*math.cos(math.radians(az11))
                # coordonnées relatives à l'observateur -> comparer aux jonctions par distance/azimut
                for r11 in rows:
                    if abs(r11["d_"+o]-d11)>60: continue
                    e=abs((r11["az_"+o]-az11+180)%360-180)*math.pi/180*d11
                    if e<=60: best.append((r3,r11,sgn,e))
        hits=[b for b in best if relax(b[0]) or relax(b[1])]
        print(f"   depuis {o}: paires st.3/st.11 sur deux jonctions (±60 m): {len(best)} ; dont une jonction relax: {len(hits)}")
        for r3,r11,sgn,e in hits[:12]:
            print(f"     st.3 {r3['lat']},{r3['lon']} [{tag(r3)}] az {r3['az_'+o]}° | st.11 {r11['lat']},{r11['lon']} [{tag(r11)}] az {r11['az_'+o]}° | {'miroir' if sgn<0 else 'direct'} | rotation st.1->3 = {(r3['az_'+o]-a3)%360:.1f}°")
print("\n=== C. Visibilité vers l'est (azimut 85-105° depuis la tour ou la rue)")
band=[r for r in rows if (85<=r["az_tour"]<=105 or 85<=r["az_rue"]<=105)]
print(f" jonctions dans la bande: {len(band)}, visibles {sum(map(vis,band))}, ruisseau<=100 m {sum(r['d_hydro']<=100 for r in band)}, relax {sum(map(relax,band))}, strict {sum(map(strict,band))}")
for r in sorted(band,key=lambda r:r["d_tour"]):
    if vis(r) and r["d_hydro"]<=150: show(r)
