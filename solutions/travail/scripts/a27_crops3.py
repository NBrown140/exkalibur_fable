"""A27 — zooms de contrôle sur les photos communautaires (coins du cadre, dragon, couronne)."""
from PIL import Image, ImageEnhance
ROOT = "/Users/nbrown/code/personnal/exkalibur_fable"
COM = "/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/53ff3800-7e62-4489-a628-6ea999160d18/scratchpad/community/exkalibur/images_travail/"
OUT = ROOT + "/solutions/travail/crops_A27/"
CROPS = [
 ("c_q0_coinHG", COM+"planche_q0.jpg", (0, 0, 300, 260), 3),
 ("c_q1_coinHD", COM+"planche_q1.jpg", (900, 0, 1202, 260), 3),
 ("c_q0_cle", COM+"planche_q0.jpg", (80, 180, 260, 400), 4),
 ("c_dragon_x6", COM+"e11HD_dragon.jpg", (400, 120, 560, 300), 6),
 ("c_hd2_full", COM+"e11_HD2_guigs.jpg", None, 1),
 ("c_q3_couronne_x8", COM+"planche_q3.jpg", (560, 585, 670, 640), 8),
 ("c_q2_bas", COM+"planche_q2.jpg", None, 1),
 ("c_e05_pendentif_q1", COM+"planche_q1.jpg", None, 1),
]
for name, path, box, z in CROPS:
    im = Image.open(path)
    if box: im = im.crop(box)
    if z != 1: im = im.resize((im.width*z, im.height*z), Image.LANCZOS)
    im.save(OUT+name+".png"); print(name, im.size)
