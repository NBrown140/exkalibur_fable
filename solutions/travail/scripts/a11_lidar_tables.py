import json, math
R = json.load(open('out/report4.json')); M = json.load(open('out/ravins.json'))
def road(k, s): return k == 'K2' and -36 <= s <= 6
out = []
for k in ['K1', 'K2', 'K4']:
    v = R[k]; jx, jy = M[k]['junction']
    out.append(f"\n### Marches du lit — {k}\n")
    out.append("| N° | s (m) | Dist. carrefour | Coordonnées (roche) | Alt. | Chute sur 3 m | Excès / pente locale | Pente locale | Points sol amont / aval | Décal. latéral | Souche candidate (dN, dE, h, l) | Fouille (pas 0,75) | Fouille (pas 1,48) | Remarque |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for j, st in enumerate(v['steps'][:12]):
        d = math.hypot(st['x'] - jx, st['y'] - jy)
        sou = "; ".join(f"{x['dN']} N, {x['dE']} E, h {x['h']}, l {x['w']} ({x['pas']})" for x in st['souche']) or "—"
        rem = []
        if road(k, st['s']): rem.append("**traversée de la piste forestière (remblai), pas une roche**")
        if st['n_sol_amont'] < 5 or st['n_sol_aval'] < 5: rem.append("peu de points sol : mal appuyé")
        if st['deplacement_lateral'] >= 2: rem.append("thalweg décalé latéralement de %s m dans la fenêtre" % st['deplacement_lateral'])
        if st['chute3m'] > 6: rem.append("cascade/falaise > 6 m")
        out.append(f"| M{j+1} | {st['s']:+d} | {d:.0f} m | {st['latlon'][0]}, {st['latlon'][1]} | {st['z']} m | {st['chute3m']} m | {st['exces']} m | {st['pente_loc']} % | {st['n_sol_amont']} / {st['n_sol_aval']} | {st['deplacement_lateral']} m | {sou} | {st['coffre'][0]}, {st['coffre'][1]} | {st['coffre_148'][0]}, {st['coffre_148'][1]} | {'; '.join(rem) or '—'} |")
    out.append(f"\n### Objets solides candidats « roche » — {k}\n")
    out.append("| N° | s (m) | Coordonnées | Hauteur | Largeur | Points | Derniers retours | Classes IGN | Type | Barre le lit | Marche à ≤ 6 m | Souche candidate (dN, dE, h, l) | Fouille (pas 0,75) | Fouille (pas 1,48) |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for j, r in enumerate(v['rocks'][:8]):
        sou = "; ".join(f"{x['dN']} N, {x['dE']} E, h {x['h']}, l {x['w']} ({x['pas']})" for x in r['souche']) or "—"
        cls = ", ".join(f"{a}:{b}" for a, b in r['cls'].items())
        mar = ", ".join(f"s={m['s']:+d} ({m['exces']} m)" for m in r['marche']) or "—"
        out.append(f"| R{j+1} | {r['s']:+d} | {r['latlon'][0]}, {r['latlon'][1]} | {r['h']} m | {r['w']} m | {r['npts']} | {r['last']} | {cls} | {r['type']} | {'oui' if r['barre'] else 'non'} | {mar} | {sou} | {r['coffre'][0]}, {r['coffre'][1]} | {r['coffre_148'][0]}, {r['coffre_148'][1]} |")
    out.append(f"\nIndices faibles (3 à 7 points, non retenus) : " + "; ".join(f"s={r['s']:+d} h {r['h']} m l {r['w']} m ({r['latlon'][0]}, {r['latlon'][1]})" for r in v['weak'][:6]) + ".")
open('out/tables.md', 'w').write("\n".join(out)); print("\n".join(out)[:6000])
