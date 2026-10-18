# A41 — propriétaires (personnes morales, DGFiP situation 2025, Yonne) des parcelles touchant les candidats ; une parcelle absente = personne physique
import csv, sys, collections
f=sys.argv[1]; wanted=sys.argv[2:]
rows=list(csv.reader(open(f,encoding='latin-1',errors='replace'),delimiter=';'))
hdr=rows[0]; print("colonnes:",len(hdr)); print(hdr[:30])
pm=collections.defaultdict(list)
for r in rows[1:]:
    if len(r)<24: continue
    pid=f"89{r[2].zfill(3)}{(r[4].strip() or '000').zfill(3)}{r[5].strip().rjust(2,'0')}{r[6].strip().zfill(4)}"
    pm[pid].append((r[15].strip(),r[23].strip(),r[12].strip(),r[13].strip() if len(r)>13 else ''))
print("parcelles PM dans le 89:",len(pm))
for w in wanted:
    e=pm.get(w)
    print(w, "->", e if e else "absente (personne physique)")
# communal parcels of Avallon near the Cousin: list all with denomination containing COMMUNE D'AVALLON in sections C, D, E, AK
print("\n--- parcelles de la COMMUNE D'AVALLON, sections C/D/E/AK (id, nature, lieu-dit)")
for pid,e in sorted(pm.items()):
    if pid.startswith("89025") and any("AVALLON" in x[1] and "COMMUNE" in x[1] for x in e) and pid[8:10] in ("0C","0D","0E","AK"):
        print(pid, sorted(set((x[0],x[2]) for x in e))[:3])
