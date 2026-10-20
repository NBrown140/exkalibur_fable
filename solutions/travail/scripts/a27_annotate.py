"""A27 — image annotée : montage des porteurs de chaînons avec leur compte, et bandeau du frontispice.
Usage : uv run --with pillow --with numpy python -I a27_annotate.py  ->  solutions/travail/A27_chainons.png"""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
ROOT = "/Users/nbrown/code/personnal/exkalibur_fable"
P = ROOT + "/Photos/non_recadrees/"  # photos complètes : les coordonnées ci-dessous sont en pixels de ces photos
COM = "/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/53ff3800-7e62-4489-a628-6ea999160d18/scratchpad/community/exkalibur/images_travail/"
E = {1:"enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg",2:"enluminure_02_r1_droite_neuf_chevaliers_tour.jpg",
3:"enluminure_03_r2_gauche_biche_pont_grille.jpg",4:"enluminure_04_r2_droite_serpent_couronne_saint.jpg",
5:"enluminure_05_r3_gauche_table_blasons_musicien.jpg",7:"enluminure_07_r4_gauche_moulin_harold_1066.jpg",
8:"enluminure_08_r4_droite_geant_trois_tetes_jupiter.jpg",9:"enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg",
11:"enluminure_11_r6_gauche_dragon_blanc_pierres_mage.jpg",12:"enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg"}
E = {k: P+v for k,v in E.items()}

TILES = [  # (titre, compte, source, box)
 ("1. Cadre haut gauche (rinceau)", "2 (+1 anneau du rinceau)", E[1], (440, 460, 600, 660)),
 ("2. Cheval noir (frontispice)", "5 (±1)", E[1], (1700, 400, 2000, 640)),
 ("3. Cadre haut droit (rinceau)", "2 (+1 anneau du rinceau)", COM+"planche_q0.jpg", (1000, 40, 1202, 230)),
 ("4. Clé de saint Pierre", "2 or + 1 gris", E[1], (700, 820, 880, 1100)),
 ("5. Quillon : anneau du sacre (enl. 4)", "2 + bague", E[4], (480, 1060, 720, 1550)),
 ("6. Biche (enl. 3)", "3 (±1)", E[3], (1060, 1310, 1290, 1490)),
 ("7. Poignée de la porte (enl. 4)", "2 (FAQ02-306)", E[4], (1680, 1090, 1800, 1230)),
 ("8. Barque, pendentif ouvert (enl. 5)", "1 (ouvert)", E[5], (1260, 520, 1390, 660)),
 ("9. Mercure (enl. 7)", "2 (anneau + maillon)", E[7], (1580, 1080, 1700, 1220)),
 ("10. Vierge (enl. 7)", "2 (bronze)", E[7], (1960, 1260, 2100, 1440)),
 ("11. Géant tricéphale, ceinture (enl. 8)", "3 (±1)", E[8], (1240, 1090, 1430, 1250)),
 ("12. Soldat romain (enl. 9)", "2", E[9], (370, 950, 510, 1130)),
 ("13. Dragon blanc, griffe (enl. 11)", "2", E[11], (1180, 380, 1380, 560)),
 ("14. Couronne (bas, entre 11 et 12)", "9 (±1)", E[12], (380, 1240, 700, 1390)),
]
TW, TH, LH = 420, 330, 46
COLS = 4
rows = (len(TILES)+COLS-1)//COLS
# bandeau frontispice : cheval + écu rouge + lion
band_h = 300
b1 = Image.open(E[1]).crop((1480, 250, 2560, 930)); b2 = Image.open(E[2]).crop((560, 250, 1120, 930))
band = Image.new("RGB", (b1.width+b2.width, b1.height)); band.paste(b1,(0,0)); band.paste(b2,(b1.width,0))
band = band.resize((COLS*TW, int(band.height*COLS*TW/band.width)), Image.LANCZOS)
try:
    F = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22); FB = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 30)
except Exception:
    F = FB = ImageFont.load_default()
W = COLS*TW; H = 70 + band.height + 40 + rows*(TH+LH)
out = Image.new("RGB", (W, H), (20,20,20)); d = ImageDraw.Draw(out)
d.text((12, 14), "A27 — Chaînons et anneaux d'or de la planche des enluminures (comptage 16 oct. 2026). Total : 39 maillons d'or (36 à 44 selon les lectures).", font=FB, fill=(255,230,120))
out.paste(band, (0, 70))
d.text((12, 70+band.height+6), "Frontispice : cheval noir (chaîne de 5) + écu rouge vide (FAQ05-191 : « pas terminé ») + boule verte du lion = gueules, chaînes d'or, émeraude : NAVARRE (Saint-Palais).", font=F, fill=(230,230,230))
y0 = 70 + band.height + 40
for i,(title, n, src, box) in enumerate(TILES):
    im = Image.open(src).crop(box)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=90, threshold=2))
    s = min(TW/im.width, TH/im.height); im = im.resize((int(im.width*s), int(im.height*s)), Image.LANCZOS)
    x = (i%COLS)*TW; y = y0 + (i//COLS)*(TH+LH)
    out.paste(im, (x+(TW-im.width)//2, y+(TH-im.height)//2))
    d.rectangle((x, y+TH, x+TW-1, y+TH+LH-1), fill=(40,40,40)); d.rectangle((x,y,x+TW-1,y+TH+LH-1), outline=(90,90,90))
    d.text((x+6, y+TH+4), title, font=F, fill=(255,255,255)); d.text((x+6, y+TH+24), "maillons : "+n, font=F, fill=(255,215,0))
out.save(ROOT + "/solutions/travail/A27_chainons.png"); print(out.size)
