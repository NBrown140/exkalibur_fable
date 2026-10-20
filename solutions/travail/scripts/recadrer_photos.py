"""Recadre les photos des 12 enluminures et des 12 textes du parchemin sur leur cadre, avec une petite marge.

Les photos complètes sont gardées dans Photos/non_recadrees/ (les scripts d'analyse a27, a28, a33, a53, A62… y lisent
leurs coordonnées en pixels) ; les versions recadrées remplacent celles de Photos/, sous le même nom, puis sont réduites
dans solutions/images/enluminures/ et solutions/images/textes/ pour la solution finale.

Usage : uv run --with pillow python recadrer_photos.py [--apercu <dossier>]
Boîtes en pour cent de la photo complète : (gauche, haut, droite, bas).
"""
import sys, pathlib, shutil
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[3]
PH = ROOT / "Photos"; BRUT = PH / "non_recadrees"
IMG = ROOT / "solutions" / "images"
BOITES = {
    "enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg": (16, 1, 85, 89),
    "enluminure_02_r1_droite_neuf_chevaliers_tour.jpg": (3, 0, 93, 89),
    "enluminure_03_r2_gauche_biche_pont_grille.jpg": (8, 10, 83, 89),
    "enluminure_04_r2_droite_serpent_couronne_saint.jpg": (4, 10, 94, 89),
    "enluminure_05_r3_gauche_table_blasons_musicien.jpg": (8, 1, 89, 83),
    "enluminure_06_r3_droite_tente_cerf_balance.jpg": (10, 8, 96, 86),
    "enluminure_07_r4_gauche_moulin_harold_1066.jpg": (8, 4, 90, 87),
    "enluminure_08_r4_droite_geant_trois_tetes_jupiter.jpg": (6, 0, 96, 87),
    "enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg": (5, 9, 89, 84),
    "enluminure_10_r5_droite_cheval_blanc_soleil_menhirs.jpg": (10, 3, 95, 86),
    "enluminure_11_r6_gauche_dragon_blanc_pierres_mage.jpg": (12, 8, 80, 64),
    "enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg": (7, 8, 93, 64),
    "indice_01_texte_in_principio.jpg": (23, 5, 78, 96),
    "indice_02_texte_terra_incognita.jpg": (25, 11, 87, 82),
    "indice_03_texte_ecce_homo.jpg": (19, 15, 78, 79),
    "indice_04_texte_rex_dei_gratia.jpg": (19, 27, 81, 84),
    "indice_05_texte_lux_in_tenebris.jpg": (31, 16, 89, 91),
    "indice_06_texte_libera_nos_a_malo.jpg": (24, 12, 89, 94),
    "indice_07_texte_sub_rosa.jpg": (22, 12, 86, 79),
    "indice_08_texte_ultima_cena.jpg": (24, 12, 82, 86),
    "indice_09_texte_noli_me_tangere.jpg": (28, 15, 89, 81),
    "indice_10_texte_omnia_vincit_amor.jpg": (24, 23, 85, 93),
    "indice_11_texte_consummatum_est.jpg": (18, 30, 85, 76),
    "indice_12_texte_ad_vitam_aeternam.jpg": (29, 5, 84, 81),
}


def recadre(nom):
    src = BRUT / nom if (BRUT / nom).exists() else PH / nom
    im = Image.open(src); w, h = im.size
    l, t, r, b = BOITES[nom]
    return im.crop((round(w * l / 100), round(h * t / 100), round(w * r / 100), round(h * b / 100)))


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--apercu":
        out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
        for nom in BOITES:
            im = recadre(nom); im.thumbnail((700, 700)); im.save(out / nom, quality=85)
        sys.exit()
    BRUT.mkdir(exist_ok=True)
    (IMG / "textes").mkdir(exist_ok=True)
    for nom in BOITES:
        if not (BRUT / nom).exists():
            shutil.copy2(PH / nom, BRUT / nom)
        im = recadre(nom)
        im.save(PH / nom, quality=92)
        petit = im.copy(); petit.thumbnail((1600, 1600))
        dest = IMG / ("enluminures" if nom.startswith("enluminure") else "textes") / nom
        petit.save(dest, quality=88)
        print(nom, im.size)
