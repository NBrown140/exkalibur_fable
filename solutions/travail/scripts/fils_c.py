"""Figures des fils transversaux du groupe C (00_Intro) : chaînes d'or, livres chiffrés,
têtes casquées, détails de la carte, colonne EXKALIBUR, bâtiments des marges.

Usage (depuis la racine du dépôt) : python3 solutions/travail/scripts/fils_c.py
Sorties : solutions/images/fils/*.jpg (côté maximal 1 600 px, qualité 85).

Sources : Photos/ (photos du parchemin ; `non_recadrees/` à 2 560 px), et, pour trois livres,
les recadrages de `solutions/travail/crops_A24/` (dont deux tirés des photos HD du dépôt guuigs).
Le décompte des anneaux reprend les cadres et les positions validés du laboratoire
(`e12_lab/hypotheses/anneaux_chaine_chene/annoter.py`, 26 octobre 2026).
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

RACINE = Path(__file__).resolve().parents[3]
PHOTOS = RACINE / 'Photos'
NR = PHOTOS / 'non_recadrees'
A24 = RACINE / 'solutions/travail/crops_A24'
OUT = RACINE / 'solutions/images/fils'
OUT.mkdir(parents=True, exist_ok=True)

FONTS = '/System/Library/Fonts/Supplemental/'
GRAS = ImageFont.truetype(FONTS + 'Arial Bold.ttf', 30)
TEXTE = ImageFont.truetype(FONTS + 'Arial.ttf', 26)
PETIT = ImageFont.truetype(FONTS + 'Arial Bold.ttf', 22)
FOND = (24, 22, 20)
OR = (255, 214, 0)
CYAN = (0, 230, 255)
BLANC = (255, 255, 255)
GRIS = (205, 205, 205)


def enregistrer(im, nom, maxi=1600):
    k = min(1.0, maxi / max(im.size))
    if k < 1:
        im = im.resize((round(im.width * k), round(im.height * k)), Image.Resampling.LANCZOS)
    im.save(OUT / nom, quality=85)
    print(nom, im.size)


def recadrer(chemin, boite, cote=None, nettete=1.4):
    im = Image.open(chemin).convert('RGB').crop(boite)
    if cote:
        k = cote / max(im.size)
        im = im.resize((round(im.width * k), round(im.height * k)), Image.Resampling.LANCZOS)
    return ImageEnhance.Sharpness(im).enhance(nettete)


def grille(panneaux, cols, tuile, haut_legende=84, nom=None, note=None):
    """panneaux : liste de (image, titre, sous-titre). Chaque image est réduite dans une tuile carrée."""
    rows = (len(panneaux) + cols - 1) // cols
    bas = 60 if note else 20
    out = Image.new('RGB', (cols * tuile, rows * (tuile + haut_legende) + bas), FOND)
    d = ImageDraw.Draw(out)
    for i, (im, titre, sous) in enumerate(panneaux):
        s = (tuile - 20) / max(im.size)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.Resampling.LANCZOS)
        cx, cy = (i % cols) * tuile, (i // cols) * (tuile + haut_legende)
        out.paste(im, (cx + (tuile - im.width) // 2, cy + haut_legende + (tuile - 20 - im.height) // 2))
        d.text((cx + 12, cy + 10), titre, font=GRAS, fill=BLANC)
        d.text((cx + 12, cy + 46), sous, font=TEXTE, fill=OR)
    if note:
        d.text((12, out.height - 44), note, font=TEXTE, fill=GRIS)
    enregistrer(out, nom)


# ---------------------------------------------------------------------------
# 1. Les quatorze porteurs d'anneaux d'or (décompte validé : 38 maillons, 39 avec le cercle de la couronne)
# Cadres en pixels d'affichage (2 000 px) des photos non recadrées, facteur 1,28 ; points des maillons en pixels du zoom.
F = 1.28
ZOOM = 1100
GROUPES = [
    (1, 'Rinceau du coin haut gauche', 'au-dessus de l\'enl. 1 — 2', 'enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg',
     (340, 90, 760, 560), [(125, 730), (105, 860)], [(150, 625)]),
    (2, 'Cheval noir du frontispice', 'bandeau du haut — 5', 'enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg',
     (1180, 300, 1620, 520), [(500, 215), (575, 280), (680, 265), (760, 215), (830, 150)], []),
    (3, 'Rinceau du coin haut droit', 'au-dessus de l\'enl. 2 — 2', 'enluminure_02_r1_droite_neuf_chevaliers_tour.jpg',
     (1500, 100, 1960, 620), [(650, 700), (680, 800)], [(620, 610)]),
    (4, 'Clé de saint Pierre', 'enl. 1 (texte 1) — 2, plus l\'anneau gris', 'enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg',
     (520, 640, 680, 900), [(320, 720), (300, 880)], [(340, 640)]),
    (5, 'Anneau du sacre, au quillon', 'enl. 4 (texte 4) — 2, plus la bague', 'enluminure_04_r2_droite_serpent_couronne_saint.jpg',
     (380, 850, 540, 1200), [(190, 180), (230, 500)], [(270, 880)]),
    (6, 'Collier de la biche', 'enl. 3 (texte 3) — 3', 'enluminure_03_r2_gauche_biche_pont_grille.jpg',
     (780, 920, 1060, 1200), [(350, 745), (470, 790), (610, 690)], []),
    (7, 'Poignée de la porte verte', 'enl. 4 (texte 4) — 2', 'enluminure_04_r2_droite_serpent_couronne_saint.jpg',
     (1300, 830, 1420, 980), [(490, 420), (490, 580)], []),
    (8, 'Objet en U sous la barque', 'enl. 5 (texte 10) — 2', 'enluminure_05_r3_gauche_table_blasons_musicien.jpg',
     (960, 330, 1140, 540), [(458, 530), (450, 770)], []),
    (9, 'Mercure, main gauche', 'enl. 7 (texte 6) — 2', 'enluminure_07_r4_gauche_moulin_harold_1066.jpg',
     (1210, 820, 1330, 960), [(560, 470), (565, 730)], []),
    (10, 'Vierge, main droite', 'enl. 7 (texte 6) — 2 (bronze)', 'enluminure_07_r4_gauche_moulin_harold_1066.jpg',
     (1540, 980, 1650, 1110), [(440, 560), (420, 820)], []),
    (11, 'Ceinture du géant', 'enl. 8 (texte 9) — 3', 'enluminure_08_r4_droite_geant_trois_tetes_jupiter.jpg',
     (960, 880, 1120, 980), [(330, 300), (575, 390), (745, 410)], []),
    (12, 'Soldat romain, main gauche', 'enl. 9 (texte 12) — 2', 'enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg',
     (230, 720, 420, 930), [(580, 330), (600, 600)], []),
    (13, 'Griffe du dragon blanc', 'enl. 11 (texte 11) — 3', '../enluminure_11_zoom_03_bras_montant_dragon_trois_croix.jpg',
     (100, 740, 420, 960), [(240, 450), (860, 330), (500, 630)], []),
    (14, 'Couronne du bas', 'entre les enl. 11 et 12 — 6, plus le cercle central', 'enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg',
     (280, 980, 540, 1110), [(420, 230), (330, 300), (190, 420), (680, 235), (790, 300), (900, 410)], [(545, 265)]),
]


def zoom_anneaux(photo, cadre):
    im = Image.open(NR / photo)
    x0, y0, x1, y1 = cadre
    c = im.crop((int(x0 * F), int(y0 * F), int(x1 * F), int(y1 * F)))
    k = ZOOM / max(c.size)
    c = c.resize((int(c.width * k), int(c.height * k)), Image.Resampling.LANCZOS)
    return ImageEnhance.Sharpness(c).enhance(1.6)


def figure_chaines():
    T, cols, H = 520, 4, 90
    rows = (len(GROUPES) + cols - 1) // cols
    out = Image.new('RGB', (cols * T, rows * (T + H) + 60), FOND)
    d = ImageDraw.Draw(out)
    for i, (n, porteur, sous, photo, cadre, maillons, autres) in enumerate(GROUPES):
        z = zoom_anneaux(photo, cadre)
        s = (T - 20) / max(z.size)
        z = z.resize((int(z.width * s), int(z.height * s)), Image.Resampling.LANCZOS)
        cx, cy = (i % cols) * T, (i // cols) * (T + H)
        ox, oy = cx + (T - z.width) // 2, cy + 80 + (T - 20 - z.height) // 2
        out.paste(z, (ox, oy))
        for j, (px, py) in enumerate(maillons, 1):
            X, Y = ox + px * s, oy + py * s
            d.ellipse([X - 15, Y - 15, X + 15, Y + 15], fill=(0, 0, 0), outline=OR, width=3)
            d.text((X, Y), str(j), font=PETIT, fill=OR, anchor='mm')
        for px, py in autres:
            X, Y = ox + px * s, oy + py * s
            d.ellipse([X - 15, Y - 15, X + 15, Y + 15], outline=CYAN, width=3)
        d.text((cx + 12, cy + 10), f'{n}. {porteur}', font=GRAS, fill=BLANC)
        d.text((cx + 12, cy + 46), sous, font=TEXTE, fill=OR)
    d.text((12, out.height - 44), 'Points or numérotés : maillons comptés (38 ; 39 avec le cercle de la couronne). '
           'Cercles cyan : anneaux vus, non comptés.', font=TEXTE, fill=GRIS)
    enregistrer(out, 'chaines_inventaire.jpg')


# ---------------------------------------------------------------------------
# 2. Les six livres chiffrés
def figure_livres():
    panneaux = [
        (recadrer(PHOTOS / 'enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg', (60, 850, 270, 1050), 900),
         'I ? — enluminure 1 (texte 1)', 'Pierre, à la clé ; autre sens'),
        (recadrer(NR / 'enluminure_02_r1_droite_neuf_chevaliers_tour.jpg', (2000, 930, 2280, 1180), 900),
         'II — enluminure 2 (texte 2)', 'le barbu au bâton : Jacques'),
        (recadrer(PHOTOS / 'enluminure_04_r2_droite_serpent_couronne_saint.jpg', (1700, 680, 1910, 900), 900),
         'I — enluminure 4 (texte 4)', 'Pierre (ou Philippe), croix renversée'),
        (recadrer(NR / 'enluminure_05_r3_gauche_table_blasons_musicien.jpg', (430, 330, 650, 560), 900),
         'III — enluminure 5 (texte 10)', 'André, à la croix en X'),
        (recadrer(NR / 'enluminure_10_r5_droite_cheval_blanc_soleil_menhirs.jpg', (1990, 530, 2310, 820), 900),
         'VI — enluminure 10 (texte 5)', 'Barthélemy, au couteau'),
        (recadrer(PHOTOS / 'enluminure_11_zoom_00_vue_complete.jpg', (480, 920, 780, 1220), 900),
         'II × 4 — enluminure 11 (texte 11)', 'l\'ermite à la lance : Thomas'),
    ]
    grille(panneaux, 3, 520, nom='livres_chiffres.jpg',
           note='Les livres des enluminures 6, 7, 8 et 12 ne portent aucun chiffre ; le I de l\'enluminure 1 est probable.')


# ---------------------------------------------------------------------------
# 3. Les quatre têtes casquées des coins
def figure_tetes():
    panneaux = [
        (recadrer(NR / 'enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg', (470, 180, 740, 440), 900),
         'Haut gauche (enl. 1)', 'casque conique, roux, camail'),
        (recadrer(NR / 'enluminure_02_r1_droite_neuf_chevaliers_tour.jpg', (2110, 190, 2380, 450), 900),
         'Haut droit (enl. 2)', 'chapel noir à volutes'),
        (recadrer(PHOTOS / 'enluminure_11_zoom_00_vue_complete.jpg', (170, 1560, 450, 1840), 900),
         'Bas gauche (enl. 11)', 'bourguignotte à visière'),
        (recadrer(NR / 'enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg', (2070, 1240, 2345, 1530), 900),
         'Bas droit (enl. 12)', 'salade à crête, fond rouge'),
    ]
    grille(panneaux, 4, 400, nom='tetes_casquees.jpg',
           note='Trois têtes regardent vers le centre de la planche, la quatrième regarde dehors (rapport A34).')


# ---------------------------------------------------------------------------
# 4. Les détails de la carte : le disque pâle, l'ange, le serpent de mer, les quatre vagues, le blason d'Avallon, la rose
def figure_carte():
    carte = PHOTOS / '00_carte_generale_excalibur.jpg'
    panneaux = [
        (recadrer(carte, (150, 0, 720, 390), 900), 'Le disque pâle derrière la vergue', 'en haut à gauche, dans le ciel nuageux'),
        (recadrer(carte, (1190, 0, 1560, 300), 900), 'L\'ange qui souffle', '« repère météorologique » (FAQ01-061)'),
        (recadrer(carte, (560, 1160, 940, 1520), 900), 'Les quatre vagues décroissantes', 'golfe de Gascogne, place imposée'),
        (recadrer(carte, (440, 840, 680, 1080), 900), 'La rose des vents', 'droite, I sous le doigt, seize aires, soleil d\'or'),
        (recadrer(carte, (790, 140, 930, 270), 900, nettete=1.2), 'Le serpent de mer', 'au nord de l\'Écosse : la bête du Loch Ness'),
        (recadrer(carte, (1225, 1105, 1345, 1220), 900, nettete=1.2), 'Le blason d\'Avallon (Yonne)', 'd\'azur à la tour d\'argent, en Burgondia'),
    ]
    grille(panneaux, 3, 520, nom='carte_details.jpg')


# ---------------------------------------------------------------------------
# 5. La colonne EXKALIBUR du parchemin des textes : les neuf lettres en une ligne
LETTRES = [('E', 108, 241), ('X', 354, 498), ('K', 605, 755), ('A', 862, 1017), ('L', 1114, 1279),
           ('I', 1370, 1520), ('B', 1665, 1809), ('U', 1938, 2082), ('R', 2200, 2360)]


def figure_exkalibur():
    src = PHOTOS / '00_parchemin_textes_vue_ensemble.jpg'
    marge, pad, H = 16, 22, 360
    tuiles = []
    for _, y0, y1 in LETTRES:
        t = recadrer(src, (488, y0 - pad, 662, y1 + pad), nettete=1.3)
        t = t.resize((round(t.width * H / t.height), H), Image.Resampling.LANCZOS)
        tuiles.append(t)
    out = Image.new('RGB', (sum(t.width for t in tuiles) + marge * (len(tuiles) + 1), H + 2 * marge), FOND)
    x = marge
    for t in tuiles:
        out.paste(t, (x, marge))
        x += t.width + marge
    enregistrer(out, 'colonne_exkalibur.jpg')


# ---------------------------------------------------------------------------
# 6. Les deux bâtiments des marges : l'écurie au cheval blanc (enl. 4), la ruine (enl. 12)
def figure_batiments():
    a = recadrer(PHOTOS / 'enluminure_04_r2_droite_serpent_couronne_saint.jpg', (1400, 60, 2304, 1190))
    b = recadrer(PHOTOS / 'enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg', (1880, 0, 2202, 900))
    H = 1100
    a = a.resize((round(a.width * H / a.height), H), Image.Resampling.LANCZOS)
    b = b.resize((round(b.width * H / b.height), H), Image.Resampling.LANCZOS)
    marge, haut = 24, 90
    out = Image.new('RGB', (a.width + b.width + 3 * marge, H + haut + marge), FOND)
    d = ImageDraw.Draw(out)
    out.paste(a, (marge, haut))
    out.paste(b, (2 * marge + a.width, haut))
    d.text((marge, 12), 'Enluminure 4 : le bâtiment au cheval blanc', font=GRAS, fill=BLANC)
    d.text((marge, 50), 'porte verte aux deux chaînons, brique à pignons, saint Pierre', font=TEXTE, fill=OR)
    d.text((2 * marge + a.width, 12), 'Enluminure 12 : la ruine', font=GRAS, fill=BLANC)
    d.text((2 * marge + a.width, 50), 'derrière Simon à la scie', font=TEXTE, fill=OR)
    enregistrer(out, 'batiments_marges.jpg')


if __name__ == '__main__':
    figure_chaines()
    figure_livres()
    figure_tetes()
    figure_carte()
    figure_exkalibur()
    figure_batiments()
