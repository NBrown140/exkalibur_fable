import json, math
rows=json.load(open("junctions.json"))
vis=lambda r:(r["vis_tour"]>0 or r["vis_rue"]>0)
relax=lambda r: vis(r) and r["d_hydro"]<=100 and r["d_bat"]>=100
strict=lambda r: relax(r) and r["public"]
tag=lambda r:"STRICT" if strict(r) else ("relax" if relax(r) else "-")
print("=== R1. Titres 3 et 11 sur un cadran de douze : 120°, rayon 1850/sqrt(3) = %.0f m"%(1850/math.sqrt(3)))
for o in ("tour","rue"):
    ann=[r for r in rows if abs(r["d_"+o]-1068)<=50]
    print(f" {o}: {len(ann)} jonctions dans l'anneau ±50 m ; relax {sum(map(relax,ann))} ; strict {sum(map(strict,ann))}")
    for r in ann:
        if relax(r): print("   ",r["lat"],r["lon"],r["d_"+o],r["az_"+o],tag(r),"eau",r["d_hydro"],"bat",r["d_bat"])
# R2 calque de Jérusalem
def en(la,lo,la0,lo0): return ((lo-lo0)*math.radians(1)*6371000*math.cos(math.radians(la0)),(la-la0)*math.radians(1)*6371000)
J={"Lithostrotos (Sœurs de Sion)":(31.78075,35.23305),"Arc Ecce homo":(31.78063,35.23257),"Golgotha (Saint-Sépulcre)":(31.77845,35.22975)}
ANC={"Porte des Lions (rempart)":(31.78087,35.23683),"Forteresse Antonia (station 1)":(31.780321,35.233931),"Porte de Damas (rempart nord)":(31.78167,35.23028),"Porte de Jaffa (rempart ouest)":(31.77675,35.22762)}
print("\n=== R2. Calque de Jérusalem, 3 = Ecce homo, 11 = Golgotha, échelle 3-11 = 1850 m")
for tn in ("Lithostrotos (Sœurs de Sion)","Arc Ecce homo"):
  for an,a in ANC.items():
    P3=en(*J[tn],*a); P11=en(*J["Golgotha (Saint-Sépulcre)"],*a); k=1850/math.dist(P3,P11)
    d3,d11=math.hypot(*P3)*k,math.hypot(*P11)*k; a3=math.degrees(math.atan2(*P3))%360; a11=math.degrees(math.atan2(*P11))%360
    dA=(a11-a3+180)%360-180
    print(f" [{tn} | ancre {an}] échelle x{k:.2f} : 3e à {d3:.0f} m cap {a3:.0f}°, 11e à {d11:.0f} m cap {a11:.0f}° (nord en haut)")
    for o in ("tour","rue"):
        # nord en haut : jonctions proches des deux points
        for nm,d,az in (("3e",d3,a3),("11e",d11,a11)):
            near=[r for r in rows if math.hypot(r["d_"+o]*math.sin(math.radians(r["az_"+o]))-d*math.sin(math.radians(az)),r["d_"+o]*math.cos(math.radians(r["az_"+o]))-d*math.cos(math.radians(az)))<=60]
            if near: print(f"    {o} nord en haut, {nm}: {[(r['lat'],r['lon'],tag(r)) for r in near]}")
        # rotation libre : paires sur deux jonctions dont l'une relax
        hits=[]
        for r3 in rows:
            if abs(r3["d_"+o]-d3)>60: continue
            for s in (1,-1):
                az=(r3["az_"+o]+s*dA)%360
                for r11 in rows:
                    if abs(r11["d_"+o]-d11)>60: continue
                    if abs((r11["az_"+o]-az+180)%360-180)*math.pi/180*d11<=60 and (relax(r3) or relax(r11)): hits.append((r3,r11,s,(r3["az_"+o]-s*a3)%360))
        print(f"    {o} rotation libre : {len(hits)} paires avec une jonction relax", [(h[0]['lat'],h[0]['lon'],tag(h[0]),'/',h[1]['lat'],h[1]['lon'],tag(h[1]),'rot %.0f'%h[3]) for h in hits[:4]])
