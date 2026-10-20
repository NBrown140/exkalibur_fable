"""A27 — recadrages agrandis des chaînons/anneaux d'or sur la planche des enluminures.
Usage : uv run --with pillow --with numpy python -I a27_crops.py
Produit solutions/travail/crops_A27/<nom>.png (zoom x3, LANCZOS)."""
from PIL import Image
import os

ROOT = "/Users/nbrown/code/personnal/exkalibur_fable"
P = ROOT + "/Photos/non_recadrees/"  # photos complètes : les coordonnées ci-dessous sont en pixels de ces photos
COM = "/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/53ff3800-7e62-4489-a628-6ea999160d18/scratchpad/community/exkalibur/images_travail/"
OUT = ROOT + "/solutions/travail/crops_A27/"
os.makedirs(OUT, exist_ok=True)

E = {n: P + f for n, f in [
    (1, "enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg"),
    (2, "enluminure_02_r1_droite_neuf_chevaliers_tour.jpg"),
    (3, "enluminure_03_r2_gauche_biche_pont_grille.jpg"),
    (4, "enluminure_04_r2_droite_serpent_couronne_saint.jpg"),
    (5, "enluminure_05_r3_gauche_table_blasons_musicien.jpg"),
    (6, "enluminure_06_r3_droite_tente_cerf_balance.jpg"),
    (7, "enluminure_07_r4_gauche_moulin_harold_1066.jpg"),
    (8, "enluminure_08_r4_droite_geant_trois_tetes_jupiter.jpg"),
    (9, "enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg"),
    (10, "enluminure_10_r5_droite_cheval_blanc_soleil_menhirs.jpg"),
    (11, "enluminure_11_r6_gauche_dragon_blanc_pierres_mage.jpg"),
    (12, "enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg"),
]}

# (nom, image, box (x0,y0,x1,y1) en pixels de l'original 2560x1920, zoom)
CROPS = [
    ("01_cadre_HG_anneaux", E[1], (420, 400, 640, 660), 3),
    ("02_cheval_noir_chaine", E[1], (1640, 380, 2060, 660), 3),
    ("03_cle_pierre", E[1], (680, 780, 900, 1120), 3),
    ("04_lion_boule", E[2], (440, 500, 720, 780), 3),
    ("05_cadre_HD_anneaux", E[2], (2180, 440, 2460, 740), 3),
    ("06_biche_collier", E[3], (1040, 1290, 1320, 1530), 3),
    ("07_quillon_anneau", E[4], (460, 1040, 740, 1570), 3),
    ("08_porte_poignee", E[4], (1640, 1040, 1860, 1260), 3),
    ("09_couronne_sacre", E[4], (1370, 1010, 1610, 1210), 3),
    ("10_fenetre_pendentif", E[5], (1230, 490, 1430, 690), 3),
    ("11_apotre5_manteau", E[5], (240, 360, 480, 1000), 2),
    ("12_balance", E[6], (840, 690, 1210, 1080), 3),
    ("13_gisant_genou", E[6], (550, 1470, 730, 1650), 3),
    ("14_mercure_anneau", E[7], (1550, 1050, 1730, 1250), 3),
    ("15_vierge_main", E[7], (1940, 1240, 2130, 1460), 3),
    ("16_harold_rex_chaine", E[7], (1850, 930, 2010, 1090), 3),
    ("17_eveque_ceinture", E[7], (170, 1190, 310, 1410), 3),
    ("18_geant_ceinture", E[8], (1220, 1070, 1460, 1280), 3),
    ("19_soldat_romain_main", E[9], (330, 920, 530, 1160), 3),
    ("20_cheval_blanc_harnais", E[10], (890, 240, 1210, 610), 2),
    ("21_dragon_griffe", E[11], (1170, 370, 1390, 570), 3),
    ("22_couronne_bas_e11", E[11], (1840, 1140, 2260, 1430), 3),
    ("23_cadre_bas_gauche", E[11], (1140, 1340, 1410, 1530), 3),
    ("24_lanterne_tour", E[12], (590, 710, 790, 910), 3),
    ("25_pommeau_rouge", E[12], (410, 890, 610, 1160), 3),
    ("26_cadre_bas_droit", E[12], (1270, 1410, 1510, 1610), 3),
    ("27_couronne_bas_e12", E[12], (320, 1170, 730, 1510), 3),
    ("28_cadre_HG_apotre", COM + "apotre_R1G_pierre.jpg", None, 2),
    ("29_dragon_e11HD", COM + "e11HD_dragon.jpg", None, 2),
]

for name, path, box, z in CROPS:
    im = Image.open(path)
    if box:
        im = im.crop(box)
    im = im.resize((im.width * z, im.height * z), Image.LANCZOS)
    im.save(OUT + name + ".png")
    print(name, im.size)
