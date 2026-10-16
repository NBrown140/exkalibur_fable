# Énumération : caractéristiques mesurées × 8 conventions (groupe diédral) ; coïncidences avec 64,995°
import json, numpy as np
S='/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/bdddf0bf-827c-4aff-b713-5a21a862a9f6/scratchpad/chantier4'
cells=json.load(open(S+'/work/cells.json'))
F={}
seps=[13.1]+[c['hi'] for c in cells]
for i,s in enumerate(seps): F[f'bord {i}/{i+1}']=s
for c in cells:
    F[f"milieu {c['n']} {c['name']}"]=c['mid']
    F[f"encre {c['n']} {c['name']}"]=c['ink']
    F[f"S {c['n']} {c['name']}"]=c['S']
F['épée (pointe)']=334.29
for i,v in enumerate([36.2,106.5,176.5,263.3,327.0]): F[f'rose sépale int {i}']=v
for i,v in enumerate([0.8,66.4,217.5,291.5]): F[f'rose sépale ext {i}']=v
conv={'θ (Arthur au N, horaire)':lambda t:t,'360-θ (miroir)':lambda t:-t,'θ+90 (Arthur à l E)':lambda t:t+90,'90-θ':lambda t:90-t,
      'θ+180':lambda t:t+180,'180-θ':lambda t:180-t,'θ+270':lambda t:t+270,'270-θ':lambda t:270-t}
T=64.995
vals=[]
for fn,fv in F.items():
    for cn,cf in conv.items():
        v=cf(fv)%360; vals.append((abs(((v-T+180)%360)-180),v,fn,cn))
vals.sort()
N=len(vals)
print('caractéristiques',len(F),'valeurs',N)
for w in (0.1,0.5,1.0):
    k=sum(1 for v in vals if v[0]<=w); print(f'±{w}°: {k} observées, {N*2*w/360:.2f} attendues')
for v in vals[:14]: print(f'{v[1]:7.2f}  écart {v[0]:.2f}  {v[2]}  [{v[3]}]')
json.dump(F,open(S+'/work/features.json','w'),ensure_ascii=False)
