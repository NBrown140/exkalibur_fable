# Construit les PDF de la solution : 00 (introduction au défi), un fichier par énigme, 99 (solution complète).
# Usage : python3 construire_pdf.py            (tous)
#         python3 construire_pdf.py 00 12 99   (seulement ceux-là)
import pathlib, subprocess, sys
SOL=pathlib.Path(__file__).resolve().parents[2]
FICHIERS=['00_Intro','01_in_principio','02_terra_incognita','03_ecce_homo','04_rex_dei_gratia','05_lux_in_tenebris',
 '06_libera_nos_a_malo','07_sub_rosa','08_ultima_cena','09_noli_me_tangere','10_omnia_vincit_amor','11_consummatum_est','12_ad_vitam_aeternam','99_SOLUTION_FINALE']
choix=[f for f in FICHIERS if not sys.argv[1:] or f[:2] in sys.argv[1:]]
for f in choix:
    subprocess.run([sys.executable,str(pathlib.Path(__file__).with_name('md_to_pdf.py')),str(SOL/f'{f}.md'),str(SOL/f'{f}.pdf'),str(SOL/'travail'/'html'/f'{f}.html')],check=True)
