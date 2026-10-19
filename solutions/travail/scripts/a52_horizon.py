"""A52 — la fissure, couchée à l'horizontale, est-elle la ligne d'horizon vue du chemin de rempart au lever du soleil
(azimuts 90-164°, profil d'A50 calculé sur le MNT européen 25 m) ? Corrélation entre l'écart latéral de la fissure à sa
corde et la hauteur angulaire de l'horizon, sur toutes les sous-fenêtres d'au moins 30° ; témoin : 300 substituts.
Usage : python -I a52_horizon.py <rayure_epee_guilhem.svg> <horizon.json>"""
import sys, json
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from a52_commun import fissure, resample, substituts

F = fissure(sys.argv[1])["principal"]
H = json.load(open(sys.argv[2]))["horizon"]
az = np.array(sorted(int(k) for k in H)); el = np.array([H[str(a)][0] for a in az])
def profil(P, n):
    Q = resample(P, 400); u = (Q[-1] - Q[0]) / np.hypot(*(Q[-1] - Q[0]))
    s = (Q - Q[0]) @ u; d = u[0] * (Q - Q[0])[:, 1] - u[1] * (Q - Q[0])[:, 0]
    o = np.argsort(s); return np.interp(np.linspace(s.min(), s.max(), n), s[o], d[o])
def best_corr(P):
    b = -1
    for i0 in range(len(az)):
        for i1 in range(i0 + 15, len(az) + 1):
            e = el[i0:i1]
            for sgn in (1, -1):
                for rev in (False, True):
                    pr = sgn * profil(P[::-1] if rev else P, len(e))
                    c = np.corrcoef(pr, e)[0, 1]
                    if c > b: b = c
    return b
r = best_corr(F)
rng = np.random.default_rng(52)
S = [best_corr(s) for s in substituts(F, 300, rng)]
print(f"horizon {az[0]}-{az[-1]}° ({len(az)} points) ; meilleure corrélation fissure {r:.3f} ; substituts médiane {np.median(S):.3f} ; part au moins aussi bons {np.mean(np.array(S) >= r):.2f}")
