"""A52 — outils communs : lecture du tracé SVG communautaire de la fissure (rayure_epee_guilhem.svg),
recalage sur la photo HD (rayure_photo_guilhem.jpg) et sur la vue d'ensemble, Procrustes vectorisé, fissures synthétiques.

Le tracé SVG est à l'échelle de la photo HD (recalage : échelle 1,00, rotation 0,01°, 98 % des points à <= 2 px
d'un trait sombre). Le rendu PNG (420 x 900) utilisé par A33 est étiré x 2,0 en largeur : ne plus s'en servir."""
import re
import numpy as np

# recalage SVG -> photo HD (a52_releve.py) et SVG -> vue d'ensemble 1920 x 2560
REG_HD = (365.348, 189.291, 1.001299, 0.000207)
REG_VUE = (946.499, 1346.041, 0.470124, -0.045812)


def parse_svg(path):
    """Sous-chemins du SVG : [queue (fin -> fourche), branche verte, tronc (départ -> fourche), boucle bleue]."""
    d = re.search(r' d="([^"]+)"', open(path, encoding="utf-8").read()).group(1)
    toks = re.findall(r"[MLHVCZ]|-?\d+\.?\d*", d)
    subs, cur, x, y, i, cmd = [], [], 0.0, 0.0, 0, None
    while i < len(toks):
        t = toks[i]
        if t in "MLHVCZ":
            cmd = t; i += 1; continue
        if cmd == "M":
            if cur: subs.append(cur)
            x, y = float(toks[i]), float(toks[i + 1]); cur = [(x, y)]; i += 2; cmd = "L"
        elif cmd == "L":
            x, y = float(toks[i]), float(toks[i + 1]); cur.append((x, y)); i += 2
        elif cmd == "H":
            x = float(toks[i]); cur.append((x, y)); i += 1
        elif cmd == "V":
            y = float(toks[i]); cur.append((x, y)); i += 1
        elif cmd == "C":
            p0 = np.array([x, y]); p1, p2, p3 = (np.array([float(toks[i + k]), float(toks[i + k + 1])]) for k in (0, 2, 4))
            for u in np.linspace(0.2, 1, 5):
                q = (1 - u) ** 3 * p0 + 3 * (1 - u) ** 2 * u * p1 + 3 * (1 - u) * u ** 2 * p2 + u ** 3 * p3
                cur.append(tuple(q))
            x, y = p3; i += 6
    subs.append(cur)
    return [np.array(s, float) for s in subs]


def transform(P, reg):
    tx, ty, sc, rot = reg
    c, s = np.cos(rot), np.sin(rot)
    return np.c_[sc * (c * P[:, 0] - s * P[:, 1]) + tx, sc * (s * P[:, 0] + c * P[:, 1]) + ty]


def fissure(path, reg=REG_HD):
    """Retourne dict : tronc, queue (fourche -> fin), verte, bleue, principal (départ -> fourche -> fin), en px image (y vers le bas)."""
    queue, verte, tronc, bleue = [transform(s, reg) for s in parse_svg(path)]
    principal = np.vstack([tronc, queue[::-1][1:]])
    return dict(tronc=tronc, queue=queue[::-1], verte=verte, bleue=bleue, principal=principal)


def resample(P, n=60):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    s = np.linspace(0, d[-1], n)
    return np.c_[np.interp(s, d, P[:, 0]), np.interp(s, d, P[:, 1])]


def as_complex(P):
    """Forme centrée et normée en nombres complexes (x + i y)."""
    z = P[..., 0] + 1j * P[..., 1]
    z = z - z.mean(axis=-1, keepdims=True)
    return z / np.sqrt((np.abs(z) ** 2).sum(axis=-1, keepdims=True))


def disparites(q, W):
    """q : forme (n,) complexe normée ; W : (m, n) formes normées.
    Renvoie disparité Procrustes (1 - |<q,w>|^2) en rotation libre, et en rotation 0/180° seulement (1 - Re<q,w>^2)."""
    ip = (np.conj(q)[None, :] * W).sum(axis=1)
    return 1 - np.abs(ip) ** 2, 1 - np.real(ip) ** 2


def variantes(P):
    """Les quatre lectures admises : sens de parcours (FAQ06-161 : tournée de 180°, équivalent au parcours inverse
    à rotation près) et miroir (l'autre face de l'épée). Renvoie dict nom -> forme complexe normée."""
    q = as_complex(resample(P))
    m = as_complex(resample(P * np.array([-1, 1])))
    return {"direct": q, "inverse": q[::-1], "miroir": m, "miroir inverse": m[::-1]}


def douglas_peucker(P, eps):
    if len(P) < 3:
        return P
    a, b = P[0], P[-1]
    v = b - a
    d = np.abs(v[0] * (P - a)[:, 1] - v[1] * (P - a)[:, 0]) / max(np.hypot(*v), 1e-9)
    i = int(np.argmax(d))
    if d[i] > eps:
        return np.vstack([douglas_peucker(P[: i + 1], eps)[:-1], douglas_peucker(P[i:], eps)])
    return np.vstack([a, b])


def substituts(P, k, rng, n=256):
    """Fissures de substitution « à phases aléatoires » : l'angle de la tangente theta(s), échantillonné en abscisse
    curviligne, garde son spectre d'amplitude (donc la même sinuosité à chaque échelle et le même allongement global)
    mais reçoit des phases tirées au hasard. C'est le témoin juste : même famille de lignes, forme différente."""
    Q = resample(P, n + 1)
    v = np.diff(Q, axis=0)
    step = np.hypot(*v.T).mean()
    th = np.unwrap(np.arctan2(v[:, 1], v[:, 0]))
    m = th.mean()
    A = np.fft.rfft(th - m)
    out = []
    for _ in range(k):
        ph = rng.uniform(0, 2 * np.pi, len(A)); ph[0] = 0
        t2 = np.fft.irfft(np.abs(A) * np.exp(1j * ph), n) + m
        out.append(np.vstack([[0, 0], np.cumsum(np.c_[step * np.cos(t2), step * np.sin(t2)], axis=0)]))
    return out


def synthetiques(P, k, rng, eps=4.0):
    """Fissures synthétiques : mêmes longueurs de segments et mêmes angles de virage que la vraie (simplifiée à eps px),
    mélangés, signes des virages tirés au hasard (comme A33)."""
    Q = douglas_peucker(P, eps)
    v = np.diff(Q, axis=0)
    L = np.hypot(*v.T)
    th = np.arctan2(v[:, 1], v[:, 0])
    dth = (np.diff(th) + np.pi) % (2 * np.pi) - np.pi
    out = []
    for _ in range(k):
        Ls = rng.permutation(L)
        ds = rng.permutation(np.abs(dth)) * rng.choice([-1, 1], size=len(dth))
        ang = np.r_[0, np.cumsum(ds)] + rng.uniform(0, 2 * np.pi)
        pts = np.vstack([[0, 0], np.cumsum(np.c_[Ls * np.cos(ang), Ls * np.sin(ang)], axis=0)])
        out.append(pts)
    return out


if __name__ == "__main__":
    # témoins : sinuosité (longueur / corde) et allongement (rapport des axes principaux), réel contre témoins
    import sys
    F = fissure(sys.argv[1])["principal"]
    rng = np.random.default_rng(1)
    def desc(P):
        L = np.hypot(*np.diff(P, axis=0).T).sum(); c = np.hypot(*(P[-1] - P[0]))
        s = np.linalg.svd(P - P.mean(0), compute_uv=False); return L / c, s[0] / s[1]
    print("fissure réelle : sinuosité %.2f, allongement %.1f" % desc(F))
    for nom, S in (("substituts A52", substituts(F, 500, rng)), ("synthétiques façon A33", synthetiques(F, 500, rng))):
        D = np.array([desc(x) for x in S])
        print("%-24s sinuosité médiane %.2f, allongement médian %.1f" % (nom, *np.median(D, axis=0)))
