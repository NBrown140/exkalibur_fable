"""A27 — demi-tuiles (gauche/droite) de chaque enluminure pour balayage systématique des anneaux d'or."""
from PIL import Image
import glob, os
ROOT = "/Users/nbrown/code/personnal/exkalibur_fable"
OUT = ROOT + "/solutions/travail/crops_A27/tiles/"
os.makedirs(OUT, exist_ok=True)
for f in sorted(glob.glob(ROOT + "/Photos/non_recadrees/enluminure_??_r*.jpg")):
    n = os.path.basename(f)[11:13]
    im = Image.open(f)
    W, H = im.size
    for k, box in enumerate([(0, 0, W//2+100, H), (W//2-100, 0, W, H)]):
        t = im.crop(box)
        t = t.resize((t.width*2//3, t.height*2//3), Image.LANCZOS)
        t.save(OUT + f"e{n}_{'LR'[k]}.png")
print(sorted(os.listdir(OUT)))
