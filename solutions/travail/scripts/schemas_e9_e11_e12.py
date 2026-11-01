"""Schémas des énigmes 9, 11 et 12 : le narrateur (énigme 9), le calcul de l'ultime traversée (énigme 11),
l'aube vue du rempart (énigme 12, § IV.3).

Usage : uv run --with matplotlib python schemas_e9_e11_e12.py <dossier images>
"""
import math, sys, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Wedge

OUT = pathlib.Path(sys.argv[1])
INK, MUTED, LAPIS, GOLD, RED, GREEN, WASH, SOFT, GREY = "#1B2033", "#586078", "#2C47A0", "#9A6E12", "#B03A28", "#2F7D4F", "#E6EAF4", "#F1E3C2", "#9AA0AE"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK})


def canvas(w, h):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.set_aspect("equal"); ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, title, sub, ec, fc="white", tsize=11.0, ssize=8.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc=fc, ec=ec, lw=1.8))
    ax.text(x + w / 2, y + h - 0.2, title, ha="center", va="top", fontsize=tsize, fontweight="bold")
    if sub:
        ax.text(x + w / 2, y + h - 0.55, sub, ha="center", va="top", fontsize=ssize, color=MUTED, linespacing=1.3)


def arrow(ax, a, b, c=GOLD, rad=0.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=15, color=c, lw=1.6, connectionstyle=f"arc3,rad={rad}"))


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(OUT / name)


# 1. Énigme 9 : qui parle, puis le raccourci vers Avalon
fig, ax = canvas(12, 4.75)
ax.text(0.1, 4.57, "QUI PARLE ? TROIS FILTRES", fontsize=9, color=LAPIS, fontweight="bold")
filtres = [
    ("1 · L'époque", "« un millénaire a passé »\naprès Camlann (vers 540) :\nentre 1516 ou 1522\net 1548"),
    ("2 · Le profil", "homme d'armes ; se souvient\nd'une trahison ; veut changer\n« ce jour de honte en gloire »"),
    ("3 · Le portrait (FAQ)", "réel, enseigné à l'école, statues ;\n« pur », pas saint ; mort pour\nsa cause ; « dernier chevalier » ?"),
]
for i, (t, s_) in enumerate(filtres):
    x = 0.1 + i * 2.75
    box(ax, x, 2.7, 2.55, 1.7, t, s_, LAPIS, tsize=10.5, ssize=8.2)
    arrow(ax, (x + 2.58, 3.55), (x + 2.73, 3.55), LAPIS)
box(ax, 8.4, 2.7, 3.5, 1.7, "Bayard (vers 1476-1524)", "« sans peur et sans reproche »,\n« le dernier chevalier » ; tué en 1524\nface au traître Bourbon", LAPIS, fc=WASH, tsize=10.5, ssize=8.2)
ax.text(0.1, 2.38, "18 candidats écartés, chacun sur au moins un trait : Du Guesclin et Jacques de Molay (trop tôt), Jeanne d'Arc et Thomas More (saints)…",
        fontsize=8.2, color=MUTED, style="italic")
ax.text(0.1, 1.83, "LE RACCOURCI : « UN PAS DE GÉANT » (FAQ07-069)", fontsize=9, color=RED, fontweight="bold")
box(ax, 0.1, 0.05, 3.6, 1.5, "Jour de honte", "la trahison (trente deniers), lue aussi\ncomme Camlann, d'où le roi trahi\npart pour Avalon → un nom : Avalon", RED, ssize=8.2)
ax.text(3.93, 0.8, "+", fontsize=22, fontweight="bold", color=RED, ha="center", va="center")
box(ax, 4.15, 0.05, 3.6, 1.5, "Jour de gloire", "sa mort, le 30 avril 1524 (60 %)\n→ un lieu réel : sa maison natale,\nle château Bayard (Pontcharra)", RED, ssize=8.2)
arrow(ax, (10.15, 2.65), (6.6, 1.6), LAPIS, rad=-0.1)
arrow(ax, (7.8, 0.8), (8.35, 0.8), RED)
box(ax, 8.4, 0.05, 3.5, 1.5, "Tour d'Avalon", "le nom et le lieu se rejoignent :\nAvalon est à 1,1 km\ndu château Bayard", GOLD, fc=SOFT, ssize=8.4)
save(fig, "schema_e9_narrateur.png")


# 2. Énigme 11 : le calcul de l'ultime traversée
fig, ax = canvas(12, 3.65)
box(ax, 0.1, 1.6, 2.6, 1.75, "Montsalvage", "écu rouge + chaîne d'or +\némeraude du frontispice :\narmes de Navarre\n→ Saint-Palais", RED, ssize=8.2)
box(ax, 0.1, 0.05, 2.6, 1.25, "« même distance »", "Eilean Donan → Machrie Moor\n(énigme 10) : 193,1 km", RED, ssize=8.2)
box(ax, 3.0, 0.05, 2.6, 1.25, "« 1F fois »", "ιϜʹ = 16 ; la 16e lettre\ngrecque est π", RED, ssize=8.2)
ax.add_patch(Circle((4.3, 2.55), 0.62, fc=SOFT, ec=GOLD, lw=2))
ax.text(4.3, 2.72, "193,1 × π", ha="center", va="center", fontsize=8.5, color=MUTED)
ax.text(4.3, 2.42, "606,7 km", ha="center", va="center", fontsize=11.5, fontweight="bold")
arrow(ax, (1.4, 1.33), (3.72, 2.3)); arrow(ax, (4.3, 1.33), (4.3, 1.9))
box(ax, 5.35, 1.75, 2.3, 1.7, "cap 65°", "quadrant NE (♣ C) ;\npierres de Machrie Moor :\n11+8+9+4+23+10 = 65", RED, ssize=8.2)
arrow(ax, (2.75, 3.25), (5.3, 3.25), RED, rad=-0.08)
arrow(ax, (4.95, 2.55), (5.3, 2.55))
box(ax, 8.0, 1.75, 1.85, 1.7, "Château Bayard", "confirme l'angle :\n606,6 km, 64,995°\n(écart 0,02 %)", LAPIS, tsize=10, ssize=8.2)
arrow(ax, (7.7, 2.6), (7.95, 2.6))
box(ax, 10.15, 1.75, 1.75, 1.7, "Tour d'Avalon", "1,1 km plus loin\nsur la droite :\nle rempart", GOLD, fc=SOFT, tsize=10, ssize=8.2)
arrow(ax, (9.9, 2.6), (10.1, 2.6))
ax.text(6.0, 0.7, "En chemin, la droite passe à 0,3 km de la Grande-Chartreuse,\nsixième et dernier C.", fontsize=8.4, color=MUTED, va="center")
save(fig, "schema_e11_calcul.png")


# 3. § IV.3 : la date de l'aube fixe la direction, vue de la Rue du Rempart
R0 = (45.42977, 6.03118)  # Rue du Rempart


def local(lat, lon):
    dx = (lon - R0[1]) * 111320 * math.cos(math.radians(R0[0]))
    dy = (lat - R0[0]) * 110540
    return dx, dy


fig, ax = plt.subplots(figsize=(9.5, 6.6))
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(Wedge((0, 0), 2900, 90 - 133, 90 - 127, fc=SOFT, ec="none"))  # ravin du Rebouchet : 127-133°
ax.text(2850 * math.sin(math.radians(130)), 2850 * math.cos(math.radians(130)), "ravin du Rebouchet", fontsize=9, color=GOLD,
        ha="left", va="center", fontweight="bold", rotation=-40, rotation_mode="anchor")
ax.text(-1300, -1050, "En rouge, les aubes de\ndébut novembre à mi-février :\n28 octobre et 14 février 127°,\nToussaint 129°,\nChandeleur 132,5°,\n17 novembre (saint Hugues) 136°.\nSeules ces aubes visent le ravin\ndu Rebouchet et ses carrefours.",
        fontsize=8.6, color=RED, va="top", linespacing=1.35)
aubes = [(88, "30 avril 1524", GREY), (101, "équinoxe", GREY), (104, "27 septembre", GREY), (116, "13 octobre", GREY),
         (127, "28 oct., 14 févr.", RED), (129, "Toussaint", RED), (132.5, "Chandeleur", RED), (136, "17 nov. (saint Hugues)", RED),
         (147, "Noël", GREY)]
for az, lab, c in aubes:
    t = math.radians(az)
    ax.plot([0, 2800 * math.sin(t)], [0, 2800 * math.cos(t)], color=c, lw=1.4 if c == RED else 1.0, alpha=0.9)
    if c == GREY:
        ax.text(2850 * math.sin(t), 2850 * math.cos(t), f"{lab} {str(az).replace('.', ',')}°", fontsize=7.8, color=c,
                ha="left", va="center", rotation=90 - az, rotation_mode="anchor")
cands = {"K1": (45.42337, 6.04166, LAPIS), "K2": (45.42204, 6.04783, LAPIS), "K4": (45.41707, 6.05150, LAPIS),
         "N1": (45.41630, 6.05584, LAPIS), "K7 (caché)": (45.41856, 6.04873, GREY)}
for name, (la, lo, c) in cands.items():
    x, y = local(la, lo)
    ax.plot(x, y, "o", ms=8, color=c, mec="white", mew=1.2, zorder=5)
    ax.text(x - 60, y, name, fontsize=9.5, fontweight="bold", color=c, ha="right", va="center", zorder=5)
ax.plot(0, 0, "s", ms=10, color=INK)
ax.text(-80, 60, "Rue du Rempart", fontsize=10, fontweight="bold", ha="right")
tx, ty = local(45.4291, 6.0308)
ax.plot(tx, ty, marker="*", ms=14, color=GOLD); ax.text(tx - 60, ty - 40, "tour", fontsize=9, color=GOLD, ha="right", va="top")
ax.annotate("", (-1100, 400), (-1100, -100), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2)); ax.text(-1100, 440, "N", ha="center", fontsize=10)
ax.plot([-1000, 0], [-2700, -2700], color=INK, lw=2); ax.text(-500, -2640, "1 km", ha="center", fontsize=9)
ax.set_xlim(-1300, 4300); ax.set_ylim(-3000, 800)
ax.text(-1300, 760, "Où le soleil « apparaît » au matin, selon la date (vrai relief, crête à 13-15°)", fontsize=11, fontweight="bold", va="top")
save(fig, "schema_e12_aubes.png")
