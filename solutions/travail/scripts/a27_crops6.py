"""A27 — couronne (chaîne) en deux moitiés x10, biche élargie, cheval gauche."""
from PIL import Image, ImageEnhance, ImageFilter
ROOT = "/Users/nbrown/code/personnal/exkalibur_fable"
P = ROOT + "/Photos/non_recadrees/"  # photos complètes : les coordonnées ci-dessous sont en pixels de ces photos
OUT = ROOT + "/solutions/travail/crops_A27/"
E1=P+"enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg"
E3=P+"enluminure_03_r2_gauche_biche_pont_grille.jpg"
E11=P+"enluminure_11_r6_gauche_dragon_blanc_pierres_mage.jpg"; E12=P+"enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg"
def sharp(im):
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=150, threshold=1))
    return ImageEnhance.Contrast(im).enhance(1.4)
CROPS = [
 ("g_couronne_e12_G_x10", E12, (400, 1270, 540, 1370), 10),
 ("g_couronne_e12_D_x10", E12, (520, 1270, 660, 1370), 10),
 ("g_couronne_e11_G_x10", E11, (1920, 1240, 2060, 1340), 10),
 ("g_couronne_e11_D_x10", E11, (2040, 1240, 2200, 1340), 10),
 ("g_biche_large_x4", E3, (1040, 1300, 1300, 1500), 4),
 ("g_cheval_gauche_x8", E1, (1730, 460, 1830, 560), 8),
]
for name, path, box, z in CROPS:
    im = Image.open(path).crop(box)
    im = im.resize((im.width*z, im.height*z), Image.LANCZOS)
    im = sharp(im)
    im.save(OUT+name+".png"); print(name, im.size)
