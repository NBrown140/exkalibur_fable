"""A27 — vérifications : coin haut droit (q0 + photo), dame du lac, couronne x10, Vierge (q2)."""
from PIL import Image, ImageEnhance, ImageFilter
ROOT = "/Users/nbrown/code/personnal/exkalibur_fable"
P = ROOT + "/Photos/non_recadrees/"  # photos complètes : les coordonnées ci-dessous sont en pixels de ces photos
COM = "/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/53ff3800-7e62-4489-a628-6ea999160d18/scratchpad/community/exkalibur/images_travail/"
OUT = ROOT + "/solutions/travail/crops_A27/"
E1=P+"enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg"; E2=P+"enluminure_02_r1_droite_neuf_chevaliers_tour.jpg"
E11=P+"enluminure_11_r6_gauche_dragon_blanc_pierres_mage.jpg"; E12=P+"enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg"
E7=P+"enluminure_07_r4_gauche_moulin_harold_1066.jpg"
def sharp(im):
    im = im.filter(ImageFilter.UnsharpMask(radius=3, percent=130, threshold=2))
    return ImageEnhance.Contrast(im).enhance(1.3)
CROPS = [
 ("f_q0_coinHD", COM+"planche_q0.jpg", (980, 0, 1202, 230), 4),
 ("f_cadre_HD_x8", E2, (2290, 520, 2390, 660), 8),
 ("f_dame_lac", E1, (760, 1050, 1020, 1320), 3),
 ("f_couronne_chaine_x8_e12", E12, (400, 1280, 660, 1370), 8),
 ("f_couronne_chaine_x8_e11", E11, (1920, 1250, 2200, 1340), 8),
 ("f_vierge_q2", COM+"planche_q2.jpg", (520, 330, 600, 400), 8),
 ("f_mercure_q2", COM+"planche_q2.jpg", (380, 270, 440, 330), 8),
 ("f_vierge_x8_wide", E7, (1960, 1260, 2100, 1440), 6),
]
for name, path, box, z in CROPS:
    im = Image.open(path).crop(box)
    im = im.resize((im.width*z, im.height*z), Image.LANCZOS)
    im = sharp(im)
    im.save(OUT+name+".png"); print(name, im.size)
