"""A27 — zooms complémentaires (cheval entier, coins bas, Vierge, dame du lac, bracelet du soldat, couronne accentuée)."""
from PIL import Image, ImageEnhance, ImageFilter
ROOT = "/Users/nbrown/code/personnal/exkalibur_fable"
P = ROOT + "/Photos/non_recadrees/"  # photos complètes : les coordonnées ci-dessous sont en pixels de ces photos
COM = "/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/53ff3800-7e62-4489-a628-6ea999160d18/scratchpad/community/exkalibur/images_travail/"
OUT = ROOT + "/solutions/travail/crops_A27/"
E1=P+"enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg"; E2=P+"enluminure_02_r1_droite_neuf_chevaliers_tour.jpg"
E7=P+"enluminure_07_r4_gauche_moulin_harold_1066.jpg"; E9=P+"enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg"
E11=P+"enluminure_11_r6_gauche_dragon_blanc_pierres_mage.jpg"; E12=P+"enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg"
E4=P+"enluminure_04_r2_droite_serpent_couronne_saint.jpg"
CROPS = [
 ("d_cheval_entier", E1, (1500, 250, 2200, 900), 2),
 ("d_cheval_chaine_x6", E1, (1740, 440, 1960, 600), 6),
 ("d_q1_full", COM+"planche_q1.jpg", None, 1),
 ("d_q0_full", COM+"planche_q0.jpg", None, 1),
 ("d_vierge_x7", E7, (1990, 1290, 2070, 1410), 7),
 ("d_dame_lac", E1, (1450, 1380, 1750, 1620), 3),
 ("d_soldat_bracelet", E9, (380, 950, 470, 1050), 6),
 ("d_couronne_e11_sharp", E11, (1880, 1200, 2240, 1380), 4),
 ("d_couronne_e12_sharp", E12, (360, 1230, 720, 1400), 4),
 ("d_cadre_BG_x4", E11, (1180, 1370, 1400, 1520), 4),
 ("d_cadre_BD_x4", E12, (1290, 1430, 1500, 1590), 4),
 ("d_porte_x6", E4, (1680, 1090, 1800, 1230), 6),
 ("d_e4_gauche_full", E4, (0, 0, 1400, 1920), 1),
]
for name, path, box, z in CROPS:
    im = Image.open(path)
    if box: im = im.crop(box)
    if z != 1: im = im.resize((im.width*z, im.height*z), Image.LANCZOS)
    if "sharp" in name or "x6" in name or "x7" in name:
        im = im.filter(ImageFilter.UnsharpMask(radius=3, percent=120, threshold=2))
        im = ImageEnhance.Contrast(im).enhance(1.25)
    im.save(OUT+name+".png"); print(name, im.size)
