# Fil 2 : intègre le zodiaque et insère le grand tableau d'ensemble (HTML, vignettes recadrées).
p = 'solutions/F02_zodiaque_planetes_couleurs.md'
s = open(p).read()

def rep(a, b):
    global s
    assert s.count(a) == 1, a[:90]
    s = s.replace(a, b)

SW = {  # pastilles de couleur
    'gueules': '#c0262d', 'sinople': '#2e7d4f', 'argent bleuté': 'linear-gradient(135deg,#e8eef5,#8fa3bd)',
    'argent': '#f4f4f4', 'or': '#d4a017', 'bleu royal tirant vers le violet': '#3b3aa0', 'sable': '#1a1a1a',
    'arc-en-ciel': 'linear-gradient(90deg,#c0262d,#e8a317,#f0e040,#2e7d4f,#2b5fa8,#6a3d9a)',
}
JOUR = {'Mars': 'mardi', 'Vénus': 'vendredi', 'Mercure': 'mercredi', 'Lune': 'lundi',
        'Soleil': 'dimanche', 'Jupiter': 'jeudi', 'Saturne': 'samedi'}
# texte, titre, lettre, image de la lettrine, émail, signe, fichier du signe, enluminure, ce qu'elle montre, force, planète, astre
R = [
    (1, 'In principio', 'I', 'la Dame du Lac', 'gueules', '♈ Bélier', 'signe_01_belier', 1, 'un bélier couché sous l\'arbre d\'Éden', 'forte', 'Mars', ('img', 'astres/astre_01_disque_rouge.jpg', 'un disque rouge')),
    (2, 'Terra incognita', 'T', 'un guerrier casqué', 'sinople', '♉ Taureau', 'signe_02_taureau', 2, 'un taureau parmi neuf chevaliers', 'forte', 'Vénus', None),
    (3, 'Ecce homo', 'E', 'un château en ruine', 'argent bleuté', '♊ Gémeaux', 'signe_03_gemeaux', 3, 'deux couples', 'moyenne', 'Mercure', ('img', 'astres/astre_03_sphere_mercure.jpg', 'une sphère argent bleuté')),
    (4, 'Rex Dei gratia', 'R', 'un jeune roi couronné', 'argent', '♋ Cancer', 'signe_04_cancer', 4, 'un crabe au pied d\'un serpent couronné', 'forte', 'Lune', None),
    (5, 'Lux in tenebris', 'L', 'des menhirs', 'or', '♌ Lion', 'signe_05_lion', 10, 'un grand soleil à visage', 'forte', 'Soleil', ('txt', 'le soleil d\'or : le signe lui-même')),
    (6, 'Libera nos a malo', 'L', 'une vieille femme à l\'épée', 'argent bleuté', '♍ Vierge', 'signe_06_vierge', 7, 'la Vierge en bleu', 'moyenne', 'Mercure', ('txt', 'Mercure en personne, à côté de la Vierge')),
    (7, 'Sub rosa', 'S', 'une rose rouge', 'sinople', '♎ Balance', 'signe_07_balance', 6, 'une balance entre deux juments', 'forte', 'Vénus', None),
    (8, 'Ultima cena', 'U', 'un dragon vert', 'gueules', '♏ Scorpion', 'signe_08_scorpion', 12, 'un ciel rouge d\'orage', 'faible', 'Mars', ('txt', 'le ciel rouge : le signe lui-même')),
    (9, 'Noli me tangere', 'N', 'un labyrinthe', 'bleu royal tirant vers le violet', '♐ Sagittaire', 'signe_09_sagittaire', 8, 'la planète Jupiter et un archer', 'forte', 'Jupiter', ('txt', 'Jupiter à bandes, dans la vignette du signe')),
    (10, 'Omnia vincit amor', 'O', 'une femme couronnée, ciel étoilé', 'sable', '♑ Capricorne', 'signe_10_capricorne', 5, 'une cornemuse en peau de chèvre', 'faible', 'Saturne', None),
    (11, 'Consummatum est', 'C', 'une tour-château à long rempart', 'sable', '♒ Verseau', 'signe_11_verseau', 11, 'les eaux sous les trois croix', 'faible', 'Saturne', None),
    (12, 'Ad vitam aeternam', 'A', 'une colonnade et un calice', 'arc-en-ciel', '♓ Poissons', 'signe_12_poissons', 9, 'deux poissons dans un étang', 'forte', 'Jupiter', ('txt', 'aucun astre ; le ciel porte un arc-en-ciel et deux croissants')),
]
H = 'height:19mm; width:auto; max-width:34mm; object-fit:cover; margin:0; display:block;'
rows = []
for t, titre, lettre, limg, email, signe, sf, enl, montre, force, planete, astre in R:
    sw = f'<span style="display:inline-block; width:9pt; height:9pt; border:1px solid #777; vertical-align:-1pt; background:{SW[email]};"></span>'
    if astre is None:
        a = '—'
    elif astre[0] == 'img':
        a = f'<img src="images/{astre[1]}" alt="" style="{H}"><span style="font-size:7.5pt;">{astre[2]}</span>'
    else:
        a = astre[1]
    rows.append(
        f'<tr><td><b>{t}</b><br><i>{titre}</i></td>'
        f'<td><img src="images/lettrines/lettrine_{t:02d}.jpg" alt="" style="height:19mm; width:19mm; margin:0; display:block;"><span style="font-size:7.5pt;"><b>{lettre}</b> · {limg}</span></td>'
        f'<td>{sw} {email}</td>'
        f'<td><b>{signe}</b></td>'
        f'<td><img src="images/zodiaque/{sf}.jpg" alt="" style="{H}"><span style="font-size:7.5pt;">enl. {enl} : {montre} ({force})</span></td>'
        f'<td>{planete}</td>'
        f'<td>{a}</td>'
        f'<td>{JOUR[planete]}</td></tr>')
table = ('<table class="zodiaque" style="font-size:8pt; table-layout:fixed;">\n'
         '<colgroup><col style="width:12%"><col style="width:14%"><col style="width:9%"><col style="width:9%"><col style="width:22%"><col style="width:8%"><col style="width:17%"><col style="width:9%"></colgroup>\n'
         '<tr><th>Texte</th><th>Lettrine</th><th>Émail de la lettrine</th><th>Signe</th><th>Le signe dans l\'enluminure</th><th>Planète maîtresse</th><th>Astre peint</th><th>Jour</th></tr>\n'
         + '\n'.join(rows) + '\n</table>')

rep('# Fil 2 — Les planètes et les couleurs', '# Fil 2 — Le zodiaque, les planètes et les couleurs')
rep('Fil transversal · énigmes 8, 9, 12 · l\'héraldique du héraut Sicile et la couleur des lettrines ; les astres peints ; le ciel de l\'enluminure 9 ·',
    'Fil transversal · énigmes toutes ; 8, 9, 12 · le signe caché dans chaque enluminure ; l\'héraldique du héraut Sicile et la couleur des lettrines ; les astres peints ; le ciel de l\'enluminure 9 ·')
rep('## Ce que c\'est\n\nLa chasse se sert de deux tables',
    '## Ce que c\'est\n\n'
    'Le zodiaque est l\'index de la chasse. Chaque enluminure cache le signe qui donne le numéro de son texte, dans l\'ordre de l\'année, du Bélier (texte 1) aux Poissons (texte 12) : c\'est la clé qui associe les textes aux enluminures (introduction, rapport A28). De là part une chaîne : le signe a une planète maîtresse, la planète donne la couleur de la lettrine du texte, et un jour de la semaine. Sur l\'astrologie, l\'auteur dit qu\'il faut en connaître « au moins une partie » (FAQ02-071) ; il ne répond pas sur le lien entre les visuels et les signes (FAQ02-238), ni sur l\'aide de l\'astrologie pour associer énigmes et enluminures (FAQ07-121).\n\n'
    '### Le tableau d\'ensemble\n\n' + table + '\n\n'
    '*Les douze textes, dans l\'ordre du parchemin. La lettrine et son émail ; le signe du texte, la vignette où il est caché, le numéro de l\'enluminure et la force du lien (rapport A28) ; la planète maîtresse du signe, l\'astre qui la peint quand il y en a un, et le jour qu\'elle gouverne. Les vignettes des signes sont celles de l\'introduction.*\n\n'
    '### Les deux tables\n\nLa chasse se sert de deux tables')
# les deux montages sont remplacés par le tableau
i = s.index('Les treize lettrines, avec le signe et la planète de chaque texte, sont en figure ci-dessous.')
j = s.index('![Le ciel de l\'enluminure 9')
s = s[:i] + s[j:]
rep('Sur les treize lettrines du parchemin des textes ; sur les astres peints',
    'Dans les douze enluminures, pour les signes (vignettes et forces du lien dans l\'introduction) ; sur les treize lettrines du parchemin des textes ; sur les astres peints')
# Ce qu'il donne : les poses de l'épée
rep('| 9 | « le prix de la trahison, et sa couleur »',
    '| 1, 4, 7 | les trois poses de la garde de l\'épée tombent aux textes 1, 4 et 7, sur les trois signes cardinaux, Bélier, Cancer et Balance (F05) | fait |\n| 9 | « le prix de la trahison, et sa couleur »')
# liens
rep('| Les lettrines et le zodiaque : texte n, signe n, planète maîtresse, couleur |',
    '| La clé du zodiaque : le signe n caché dans l\'enluminure du texte n | **Vérifié** (rapport A28) ; le lien est fort pour sept textes, moyen pour deux (3, 6), faible pour trois (8, 10, 11). |\n| Les lettrines et le zodiaque : texte n, signe n, planète maîtresse, couleur |')
# faits pour l'énigme 12
s = s.rstrip('\n') + ('\n- Le texte 12 est celui des Poissons, le dernier signe ; sa lettrine est un arc-en-ciel, et non le bleu de Jupiter, seul écart du code.\n'
                      '- « Le zodiaque peut-il nous aider en fin de parcours ? » : « Là-dessus, je ne pourrais pas répondre » (FAQ07-269). L\'ordre des troisième et onzième est-il une liste connue, « type douze mois, douze apôtres, douze signes du zodiaque » ? Pas de réponse (L467-468).\n')
open(p, 'w').write(s)
print('ok')
