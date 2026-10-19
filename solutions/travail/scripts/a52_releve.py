"""A52 — relevé de la fissure : recalage du tracé SVG communautaire sur la photo HD et sur la vue d'ensemble,
bords de la lame, mesures, et planche annotée A52_fissure_releve.png (vue d'ensemble, détail HD, forme vraie contre
la forme étirée utilisée par A33).
Usage : python -I a52_releve.py <rayure_photo_guilhem.jpg> <rayure_epee_guilhem.svg> <rayure_svg_render.png> <vue_ensemble.jpg> <sortie.png>"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.optimize import minimize
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from a52_commun import parse_svg, transform, fissure, REG_HD, REG_VUE

HD, SVG, RENDU, VUE, OUT = sys.argv[1:6]
subs = parse_svg(SVG)

def recale(img, init, taille, plafond):
    """Recalage par distance de chanfrein du tracé SVG sur les traits sombres fins (chapeau haut-de-forme noir)."""
    a = np.asarray(Image.open(img).convert("L")).astype(float)
    m = (ndi.grey_closing(a, size=(taille, taille)) - a) > plafond
    dist = ndi.distance_transform_edt(~m)
    P = np.vstack([s for s in subs])
    def cout(p):
        q = transform(P, p); return np.mean(np.minimum(ndi.map_coordinates(dist, [q[:, 1], q[:, 0]], order=1, mode="nearest"), 10) ** 2)
    r = minimize(cout, init, method="Nelder-Mead", options=dict(xatol=0.05, fatol=1e-4, maxiter=2000))
    q = transform(P, r.x); v = ndi.map_coordinates(dist, [q[:, 1], q[:, 0]], order=1)
    return r.x, float(np.mean(v <= 2))
p_hd, f_hd = recale(HD, REG_HD, 9, 28)
p_vue, f_vue = recale(VUE, REG_VUE, 5, 18)
print(f"photo HD : échelle {p_hd[2]:.4f}, rotation {np.degrees(p_hd[3]):.2f}°, {f_hd:.0%} des sommets à <= 2 px d'un trait sombre")
print(f"vue d'ensemble : échelle {p_vue[2]:.4f}, rotation {np.degrees(p_vue[3]):.2f}°, {f_vue:.0%} à <= 2 px")

# bords de la lame sur la photo HD
a = ndi.gaussian_filter(np.asarray(Image.open(HD).convert("L")).astype(float), 1.5); gx = ndi.sobel(a, axis=1)
def bord(x0, x1, signe):
    pts = np.array([(x0 + np.argmax(signe(gx[y, x0:x1])), y) for y in range(160, 1060, 10)], float)
    k, b = np.polyfit(pts[:, 1], pts[:, 0], 1); r = np.abs(pts[:, 0] - (k * pts[:, 1] + b)) < 3
    return np.polyfit(pts[r, 1], pts[r, 0], 1)
kl, bl = bord(330, 410, lambda v: v); kr, br = bord(500, 590, np.abs)
print(f"bords de la lame (photo HD) : gauche x = {kl:.5f} y + {bl:.2f} ; droit x = {kr:.5f} y + {br:.2f} ; axe {np.degrees(np.arctan((kl+kr)/2)):.2f}°")

F = fissure(SVG)
V = fissure(SVG, REG_VUE)
for nom in ("tronc", "queue", "verte", "bleue"):
    print(f"{nom:<6} vue d'ensemble : de ({V[nom][0][0]:.0f}, {V[nom][0][1]:.0f}) à ({V[nom][-1][0]:.0f}, {V[nom][-1][1]:.0f})")

fig = plt.figure(figsize=(17, 12.5))
# (a) vue d'ensemble
ax = fig.add_axes([0.0, 0.0, 0.40, 1.0])
im = Image.open(VUE).convert("RGB"); x0, y0, x1, y1 = 700, 1180, 1320, 1900
ax.imshow(im.crop((x0, y0, x1, y1)), extent=(x0, x1, y1, y0))
for nom, c in (("tronc", "red"), ("queue", "red"), ("verte", "lime"), ("bleue", "deepskyblue")):
    ax.plot(V[nom][:, 0] + 9, V[nom][:, 1], c=c, lw=1.6)
for y, t in ((1300, "cadre rangée 3 / rangée 4"), (1688, "cadre rangée 4 / rangée 5")):
    ax.axhline(y, c="gold", lw=0.8, ls="--"); ax.text(705, y - 6, t, color="gold", fontsize=8)
for x, y, t in ((730, 1240, "enl. 5"), (1180, 1240, "enl. 6"), (730, 1330, "enl. 7 (Harold, 1066)"), (1120, 1330, "enl. 8 (Jupiter, archer)"),
                (730, 1730, "enl. 9 (source, coupe)"), (1150, 1730, "enl. 10 (cheval blanc)")):
    ax.text(x, y, t, color="white", fontsize=9, weight="bold", bbox=dict(fc="black", alpha=0.45, lw=0))
ax.annotate("départ", V["tronc"][0] + [9, 0], xytext=(-70, -10), textcoords="offset points", color="white", fontsize=9, arrowprops=dict(color="white", arrowstyle="-"))
ax.annotate("fourche", V["tronc"][-1] + [9, 0], xytext=(-80, 25), textcoords="offset points", color="white", fontsize=9, arrowprops=dict(color="white", arrowstyle="-"))
ax.annotate("fin", V["queue"][-1] + [9, 0], xytext=(-50, 20), textcoords="offset points", color="white", fontsize=9, arrowprops=dict(color="white", arrowstyle="-"))
ax.set_title("(a) vue d'ensemble : la fissure longe les enl. 7 et 8\net déborde de 45 px dans la rangée 5 (tracé décalé de 9 px)", fontsize=10)
ax.axis("off")
# (b) photo HD
ax = fig.add_axes([0.41, 0.0, 0.27, 1.0])
hd = Image.open(HD).convert("RGB"); X0, Y0, X1, Y1 = 330, 150, 600, 1070
ax.imshow(hd.crop((X0, Y0, X1, Y1)), extent=(X0, X1, Y1, Y0))
for nom, c in (("tronc", "red"), ("queue", "red"), ("verte", "lime"), ("bleue", "deepskyblue")):
    ax.plot(F[nom][:, 0] + 8, F[nom][:, 1], c=c, lw=1.2)
yy = np.array([Y0, Y1]); ax.plot((kl + kr) / 2 * yy + (bl + br) / 2, yy, "w--", lw=1, label="axe de la lame")
P = F["principal"]; ax.plot([P[0, 0], P[-1, 0]], [P[0, 1], P[-1, 1]], "y:", lw=1.5, label="corde (7,5° de l'axe)")
for s, lab in ((0.38, "lobe 1"), (0.61, "lobe 2"), (0.77, "lobe 3")):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; i = np.searchsorted(d, s * d[-1])
    ax.text(P[i, 0] + (25 if lab != "lobe 3" else -70), P[i, 1], lab, color="yellow", fontsize=9, weight="bold")
ax.text(F["bleue"][0][0] + 30, F["bleue"][0][1] + 8, "boucle", color="deepskyblue", fontsize=9, weight="bold")
ax.text(F["verte"][-1][0] - 30, F["verte"][-1][1] - 12, "branche\nau bord", color="lime", fontsize=8, weight="bold")
ax.legend(loc="lower left", fontsize=8); ax.axis("off")
ax.set_title("(b) photo HD : tracé recalé (décalé de 8 px),\n98 % des sommets à ≤ 2 px du trait peint", fontsize=10)
# (c) forme vraie contre forme étirée d'A33
ax = fig.add_axes([0.70, 0.05, 0.29, 0.88])
r = np.asarray(Image.open(RENDU).convert("L")) < 128; ys, xs = np.nonzero(r)
print(f"rendu PNG d'A33 : encre sur {np.ptp(xs)} x {np.ptp(ys)} px ; SVG : {np.ptp(np.vstack(subs)[:, 0]):.0f} x {np.ptp(np.vstack(subs)[:, 1]):.0f} px")
Q = P - P[0]
ax.plot(Q[:, 0], -Q[:, 1], "k", lw=1.5, label="forme vraie (SVG = photo)")
ax.plot(xs - xs.min() + 260, -(ys - ys.min()), ",", c="tab:red", alpha=0.6)
ax.plot([], [], "s", c="tab:red", label="rendu PNG utilisé par A33\n(étiré x 2,0 en largeur)")
ax.set_aspect("equal"); ax.legend(loc="lower left", fontsize=8); ax.set_xticks([]); ax.set_yticks([])
ax.set_title("(c) même échelle verticale : A33 a mesuré\nune fissure deux fois trop large", fontsize=10)
fig.savefig(OUT, dpi=90, bbox_inches="tight")
print("figure", OUT)
