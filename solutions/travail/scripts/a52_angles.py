"""A52 — la fissure donne-t-elle une direction ? Les deux invariances de l'auteur (position libre sur la lame, FAQ03-059 ;
rotation de 180° admise, FAQ06-161) sont exactement celles d'un AXE (direction non orientée). On mesure donc les axes
de la fissure (corde, axe principal, branches) par rapport à la lame et à la page, et on les compare aux caps de la chasse.
Hasard : probabilité qu'un axe tiré au hasard tombe aussi près d'un cap de la liste, compte tenu du nombre de lectures.
Usage : python -I a52_angles.py <rayure_epee_guilhem.svg>"""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from a52_commun import fissure, REG_VUE

F = fissure(sys.argv[1])
# bords de la lame sur la photo HD (a52_releve.py) : x = k*y + b
KL, BL, KR, BR = 0.05823, 340.66, 0.04857, 514.31
AXE_LAME_PHOTO = np.degrees(np.arctan((KL + KR) / 2))          # 3,06° vers la droite en descendant
ROT_VUE = np.degrees(REG_VUE[3])                                 # photo -> vue d'ensemble : -2,62°
INCL_PAGE = -0.8                                                 # filets des cadres dans la vue d'ensemble (± 1°)
def a_photo(v): return np.degrees(np.arctan2(v[0], v[1]))       # angle à la verticale de la photo, + = vers la droite en descendant
P = F["principal"]; X = P - P.mean(0); pa = np.linalg.svd(X, full_matrices=False)[2][0]; pa = pa if pa[1] > 0 else -pa
mes = {"corde départ -> fin": P[-1] - P[0], "corde départ -> fourche": F["tronc"][-1] - F["tronc"][0],
       "axe principal": pa, "queue (fourche -> fin)": F["queue"][-1] - F["queue"][0],
       "branche verte": F["verte"][-1] - F["verte"][0]}
print(f"axe de la lame : {AXE_LAME_PHOTO:.2f}° sur la photo HD ; {AXE_LAME_PHOTO - ROT_VUE:.2f}° dans la vue d'ensemble ; "
      f"≈ {AXE_LAME_PHOTO - ROT_VUE - INCL_PAGE:.1f}° (± 1°) par rapport à la verticale de la page")
lect = {}
for nom, v in mes.items():
    a = a_photo(v)
    rel_lame = a - AXE_LAME_PHOTO
    rel_page = a - ROT_VUE - INCL_PAGE
    az = (180 - rel_page) % 180                                  # azimut de l'axe, page nord en haut
    lect[nom] = (rel_lame, rel_page, az)
    print(f"{nom:<26} / lame {rel_lame:6.1f}°   / verticale de la page {rel_page:6.1f}°   azimut (axe, nord en haut) {az:5.1f}° / {az+180:5.1f}°")

CAPS = {"E11 Saint-Palais -> Avalon": 65.04, "8 pas plein est": 90, "8 pas nord": 0, "lever 30/04/1524": 63.5,
        "NO (VIII)": 315, "K1 depuis le rempart": 126.8, "tierce (9 h) équinoxe": 125.5, "11e heure": 259,
        "lever équinoxe sur le relief": 101, "lever Chandeleur": 132.5, "lever Noël": 147, "Lancelot -> Avallon": 38.1,
        "Winchester -> Avalon": 136, "Saint-Palais -> Bayard 67,5 (MyMaps)": 67.5}
# toutes les lectures admissibles d'un axe mesuré : par rapport à la lame ou à la page ; direct, complément, miroir (autre face)
cands = []
for nom, (rl, rp, az) in lect.items():
    if nom == "branche verte": continue
    for ref, a in (("lame", rl), ("page", rp)):
        for tr, b in (("angle", a), ("complément", 90 - a), ("miroir", -a), ("azimut", (180 - a) % 180)):
            cands.append((nom, ref, tr, b % 180))
best = []
for cn, c in CAPS.items():
    d = min((abs(((b - c) + 90) % 180 - 90), m) for *m, b in cands)
    best.append((d[0], cn, c, d[1]))
best.sort()
print("\nplus proches coïncidences (écart en degrés, axes modulo 180°) :")
for d, cn, c, m in best[:6]: print(f"  {d:5.1f}°  {cn:<34} ({c}°)  <- {m}")
# hasard : axe uniforme ; nombre effectif de lectures indépendantes ~ 2 références x 4 transformations x 2 mesures
rng = np.random.default_rng(52); caps = np.array(list(CAPS.values())) % 180
for tol in (1, 2, 3):
    hits = 0
    for _ in range(20000):
        a = rng.uniform(0, 180, 2)                               # 2 mesures indépendantes (corde, queue)
        offs = np.array([0, rng.normal(6, 1)])                   # lame / page
        vals = np.concatenate([(x + o, 90 - x - o, -x - o, 180 - x - o) for x in a for o in offs]) % 180
        if (np.abs((vals[:, None] - caps[None, :] + 90) % 180 - 90) <= tol).any(): hits += 1
    print(f"hasard : P(au moins un cap de la liste à ± {tol}° d'une lecture) = {hits/20000:.2f}")
