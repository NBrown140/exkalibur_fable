"""A27 — recadrages serrés x5 pour comptage maillon par maillon."""
from PIL import Image, ImageEnhance
import os
ROOT = "/Users/nbrown/code/personnal/exkalibur_fable"
P = ROOT + "/Photos/non_recadrees/"  # photos complètes : les coordonnées ci-dessous sont en pixels de ces photos
COM = "/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/53ff3800-7e62-4489-a628-6ea999160d18/scratchpad/community/exkalibur/images_travail/"
OUT = ROOT + "/solutions/travail/crops_A27/"
E = {1:"enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg",2:"enluminure_02_r1_droite_neuf_chevaliers_tour.jpg",
3:"enluminure_03_r2_gauche_biche_pont_grille.jpg",5:"enluminure_05_r3_gauche_table_blasons_musicien.jpg",
7:"enluminure_07_r4_gauche_moulin_harold_1066.jpg",8:"enluminure_08_r4_droite_geant_trois_tetes_jupiter.jpg",
9:"enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg",11:"enluminure_11_r6_gauche_dragon_blanc_pierres_mage.jpg",
12:"enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg"}
E = {k: P+v for k,v in E.items()}
CROPS = [
 ("z01_cadre_HG_x5", E[1], (450, 480, 580, 640), 5),
 ("z05_cadre_HD_x5", E[2], (2270, 500, 2400, 680), 5),
 ("z02_cheval_x5", E[1], (1700, 430, 1980, 620), 5),
 ("z02_cheval_q0", COM+"planche_q0.jpg", (400, 90, 520, 180), 6),
 ("z06_biche_x5", E[3], (1090, 1350, 1250, 1470), 5),
 ("z10_pendentif_x5", E[5], (1270, 530, 1380, 650), 5),
 ("z14_mercure_x5", E[7], (1590, 1090, 1690, 1210), 5),
 ("z15_vierge_x5", E[7], (1980, 1280, 2080, 1420), 5),
 ("z18_geant_x5", E[8], (1250, 1100, 1420, 1240), 5),
 ("z19_soldat_x5", E[9], (380, 970, 500, 1120), 5),
 ("z22_couronne_e11_x5", E[11], (1900, 1230, 2200, 1350), 5),
 ("z27_couronne_e12_x5", E[12], (380, 1250, 680, 1380), 5),
 ("z27_couronne_q3", COM+"planche_q3.jpg", (540, 580, 680, 650), 6),
 ("z16_vierge_bells", E[7], (1830, 1250, 2350, 1600), 2),
]
for name, path, box, z in CROPS:
    im = Image.open(path).crop(box)
    im = im.resize((im.width*z, im.height*z), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.3)
    im.save(OUT+name+".png"); print(name, im.size)
