# A52 — Ce que « donne » la fissure de la lame peinte

Établi le 19 octobre 2026. Le brief demandait `A50_fissure_lame.md`, mais les numéros A50 (énigme 4, neige et quillons) et A51 (K7 au LiDAR) sont déjà pris sur main : ce rapport prend **A52** (réservation notée dans le dossier de notes partagé des sessions).

Sources : FAQ 1-7 (`faq_1_a_7_transcription.txt`, recherche par mots-clés « fissure », « rayure », « lame », « ligne », « tracé », « roche », « élément », « vous donne ») ; FAQ 8 (transcription du dépôt public guuigs, `faq8_guuigs.txt`, lue autour des mêmes mots) ; photos `Photos/00_parchemin_enluminures_vue_ensemble.jpg` et la photo HD communautaire `rayure_photo_guilhem.jpg` (960 × 1280) avec son tracé vectoriel `rayure_epee_guilhem.svg` ; MNT LiDAR HD 0,5 m de la campagne A51 ; BD TOPO (ruisseaux, chemins, cours d'eau nommés) ; contours Natural Earth 10 m ; profil d'horizon du rempart calculé pour A50. Rapports lus d'abord : A33 (§ 0.4, § 2, § 4.1-4.2), A31 (§ 1.2), et, dans le dépôt guuigs, les essais `O_rayure_match`, `O_rayure_chemins`, `O_rayure_lidar` et `T14_rayure_profil`. Les dossiers `exkalibur/` et `exkalibur_astra/` n'ont pas été ouverts. Aucun fichier n'a été téléchargé : toutes les données étaient déjà sur le disque. Trois recherches web (lecture seule) ont servi à vérifier deux passages de Chrétien de Troyes et de ses continuateurs (§ 4.8).

Scripts (`solutions/travail/scripts/`) : `a52_commun.py` (lecture et recalage du tracé, Procrustes, témoins), `a52_releve.py` (recalage, mesures, planche), `a52_angles.py` (axes), `a52_lidar.py` (itinéraire d'E12 sur le réseau d'écoulement LiDAR), `a52_bdtopo.py` (reprise d'A33 § 4.1), `a52_carte.py` (côtes et frontières), `a52_horizon.py` (ligne d'horizon), `a52_figure.py` (figure des essais), `a52_coherence.py` (indices de cohérence, § 9), `a52_horizon360.py` et `a52_horizon_coherence.py` (horizon sur 360°, § 9.4), `a52_fleuves_dl.py` et `a52_fleuves.py` (grands fleuves, § 9.5), `a52_numerisation.py`, `a52_numerisation_affine.py`, `a52_toile_dl.py`, `a52_toile.py` et `a52_injection.py` (nouvelle numérisation et match précis, § 10). Images : `A52_fissure_releve.png`, `A52_essais_formes.png`, `A52_coherence.png`, `A52_horizon360.png`, `A52_fleuves.png` ; profil d'horizon `A52_horizon360.json` ; indices par cours d'eau `A52_fleuves_ic.csv` ; nouvelle numérisation `A52_fissure_hd.json` (planches `A52_numerisation_controle.png`, `A52_numerisation_zones.png`, `A52_numerisation_boucle.png`) ; match précis `A52_toile.png`, `A52_toile_lieux.csv`.

---

## 0. Résultats en bref

1. **La forme de la fissure mesurée par A33 était fausse.** A33 a extrait sa polyligne du rendu PNG communautaire (420 × 900), qui est **étiré deux fois en largeur** (encre sur 357 × 846 px, pour un tracé SVG de 178 × 837 px). Le tracé SVG, lui, se recale exactement sur la photo HD (échelle 0,999, rotation 0,01°, 98 % des sommets à 2 px ou moins du trait peint) et sur la vue d'ensemble (100 %). Mesures justes : corde à **7,5° de l'axe de la lame** (et non 20,5°), longueur / corde **1,51** (et non 2,1), allongement 7 : 1. Le « zigzag à 18 virages » d'A33 n'existe pas à une échelle stable : on compte de 4 à 31 virages selon le lissage. Ce qui est stable : **un tronc à trois grands lobes** (deux à droite, un à gauche), **une petite boucle** fermée vers le milieu, **une fourche** aux 87 % de la longueur, d'où part **une courte branche horizontale qui touche le bord droit de la lame**, puis une queue qui descend.
2. **Les deux réponses de l'auteur sur la fissure fixent ce qu'elle peut coder.** « Elle aurait pu être placée ailleurs, au début ou au bout de la lame » (FAQ03-059) : sa position ne compte pas. « Elle aurait pu être tournée de 180° » (FAQ06-161) : son sens ne compte pas. Restent possibles : un axe, une forme reconnaissable, un symbole, un compte, ou le simple fait que la lame soit fêlée. Sont exclus : un repère sur une enluminure, une flèche, un tracé à reporter tel quel sur MyMaps (un tracé tourné de 180° ne mène pas au même endroit).
3. **La fissure n'est le plan d'aucun lieu ou trajet testé ; les quatre essais de forme sont au niveau du hasard ou en dessous** (tableau du § 5). Le témoin est nouveau : 300 « fissures de substitution » qui gardent la sinuosité et l'allongement de la vraie fissure mais pas sa forme précise. Le témoin d'A33 (virages mélangés) produisait des lignes près de quatre fois plus sinueuses, que rien ne pouvait épouser : il faisait paraître la fissure meilleure qu'elle n'est.
   - **Itinéraire d'E12** (carrefour → lit remonté → grande roche → 10 pas N → 10 pas E → 8 pas), construit au LiDAR pour K1, K2 et K4 avec les roches de la solution : la fissure s'accorde *moins bien* à l'itinéraire de K1 que 81 % des substituts et que 88 % des itinéraires tirés au hasard dans le vallon. Les autres candidats font pire (89 à 99 %).
   - **Ruisseaux et chemins à 5 km autour de la tour** (reprise d'A33 avec la vraie forme, 32 638 fenêtres) : 66 % des substituts font aussi bien, et le meilleur accord est à l'ouest de La Rochette, pas dans le vallon du Rebouchet.
   - **Côtes et frontières de la carte du jeu** (40 880 fenêtres de 40 à 700 km) : 93 % des substituts font aussi bien.
   - **Ligne d'horizon vue du rempart au lever du soleil** : tous les substituts font aussi bien.
4. **Pas de direction non plus.** Les axes de la fissure sont à 5-9° de l'axe de la lame et à 11-16° de la verticale de la page. Aucun cap de la chasse (65°, 90°, 0°, 63,5°, 126,8°, levers de 101° à 147°…) n'en tombe à moins de 4,8°, sauf une coïncidence à 0,3° (le complément de l'axe principal, rapporté à la page, tombe sur l'azimut du soleil de la 11e heure, 259°). Mais avec autant de lectures possibles, un axe tiré au hasard trouve un cap à ± 1° dans 82 % des cas : cette coïncidence ne vaut rien.
5. **La seule lecture qui tienne est symbolique, et elle vient de Chrétien de Troyes, la source principale de l'auteur** (FAQ01-111). Une épée fêlée sur la face où deux dragons tiennent le Graal évoque l'**épée brisée du Graal**. Chez Chrétien, le Roi Pêcheur, qui pêche en barque sur une rivière, envoie Perceval monter par une gorge qui fend la roche (« *that cuts through the rock* », traduction Kline) vers une maison dans un val, « *between the water and the wood* », où une tour lui apparaît. Il lui donne ensuite l'épée qui se brisera. Chez les continuateurs, Perceval ressoude cette épée, mais **une fêlure reste**, signe qu'il n'a pas encore achevé la quête. La fissure « donnerait » ainsi l'identité de l'épée peinte (l'épée du Graal, côté coupe, à l'opposé du côté « Arthurus Pendragon ») et l'épisode du Roi Pêcheur (rivière, poissons, roche fendue). Cette lecture rejoint deux réponses de l'auteur : l'étang aux deux poissons de l'enluminure 9 est « très important pour cette énigme », et la grande roche, au bout du ruisseau, « vous bloquera vraiment le chemin ». **Confiance 25 %.** Elle ne se démontre pas depuis chez soi et ne donne aucune coordonnée.
6. **Conclusion : échec documenté pour toute lecture géométrique** (tracé, plan, carte, horizon, cap ; confiance 90 % que la fissure n'est rien de cela), **et une hypothèse symbolique non prouvée** (épée du Graal, 25 % ; eau, 10 % ; autres symboles, < 5 % chacun ; « autre chose que je n'ai pas vu », 35 %). Seule conséquence pratique : sur place, regarder si la grande roche candidate est **fendue** (une brèche où passe l'eau). Ce serait un confirmateur, sans rien changer aux calculs.
8. **Match précis sur la « toile » de la chasse** (§ 10, nouvelle photo fournie par l'utilisateur, numérisation relue par lui) : parmi les ruisseaux, rivières, côtes et contours de plans d'eau à moins de 8 km des 27 lieux de la solution, aucun accord n'approche la précision d'une copie. Le meilleur (un ruisseau de 263 m à Clermont) s'écarte de 1,29 % de la longueur, contre 0,5 à 1,0 % pour une copie redessinée injectée dans un faux ruisseau ; 95 % des fissures tirées au hasard trouvent sur la même toile un accord au moins aussi précis. Aucun lieu n'atteint l'indice 95 (meilleur : Clermont, 78), et la fourche n'est reproduite par un affluent nulle part plus souvent qu'au hasard.
7. **Indice de cohérence, cible par cible** (§ 9, ajouté à la demande de l'utilisateur) : sur 17 cibles (le ruisseau du Rebouchet au LiDAR et dans la BD TOPO, les ruisseaux à 5 km, 13 régions de côtes ou de frontières, l'horizon du rempart), la fissure ne ressemble à aucune mieux qu'une ligne tirée au hasard. Indice de 11 à 26 sur 100 pour le Rebouchet, 0 pour l'horizon du lever et 5 pour l'horizon complet sur 360° (§ 9.4), 73 pour l'Isère parmi 152 fleuves et rivières (§ 9.5, aucun à 95), 59 au mieux pour les côtes (Manche et Flandres), alors que 50 est le niveau du hasard et 95 le seuil du remarquable. Les ressemblances brutes paraissent fortes (corrélation des lobes 0,82 à 0,90 partout) parce qu'on cherche dans des dizaines de milliers de fenêtres ; une fissure quelconque obtient les mêmes.

---

## 1. Ce que dit l'auteur

Toutes les réponses ont été relues dans les transcriptions ; le numéro est celui de `faq_1_a_7_transcription.txt`, la position celle du fichier FAQ 8.

| Réf. | Question → réponse (abrégée, citations exactes entre guillemets) | Ce que j'en tire | Vu par A33 ? |
|---|---|---|---|
| FAQ 8 (≈ 72 500) | « La fissure sur la lame de l'épée centrale est-elle toujours utile quand on utilise cette épée ? » → « Quand vous l'utilisez ? Je ne suis pas sûr de comprendre. Euh, la fissure vous donne un élément, en effet. » | La fissure est utile ; l'auteur ne pense pas à un « usage » de l'épée (instrument, calque) | oui |
| FAQ02-243 ; FAQ06-024 ; FAQ06-121 ; FAQ07-198 | « ça vous donne un élément de confirmation très important » ; « cela vous donne un indice clé » ; « cela vous donne en effet un coup de pouce » ; « ça vous donne quelque chose de très important » | « Vous donne un élément » est la formule habituelle de l'auteur pour un indice ou un confirmateur, ici sans adjectif : un indice modeste, pas « crucial » | non |
| FAQ03-059 | rayure placée ailleurs, au début ou au bout de la lame ? → « Oui. » | Position indifférente | oui |
| FAQ06-161 | « tournée de cent quatre-vingt degrés ? » → « Oui, tout à fait. » | Sens indifférent | oui |
| FAQ04-093 | la ligne de la lame, à prendre en compte pour un tracé MyMaps ? → « je ne peux pas répondre » | Refus, pas « non » | oui |
| FAQ04-169 | l'épée des enluminures définit-elle un tracé ? → « Non… pas besoin de faire un calque de l'épée » | Contraste avec 04-093 : pour l'épée, l'auteur dit non ; pour la ligne, il refuse | partiel |
| FAQ 8 (≈ 4 700) | le tracé sur l'épée sert-il à identifier une catégorie (les oiseaux) ou un élément précis (un pigeon) ? → « Là-dessus, je ne répondrai pas. » | Question laissée ouverte | oui |
| FAQ07-212 | l'épée qui traverse les enluminures a-t-elle des libertés (décors, inclinaison) ? → « pas de liberté par rapport aux tracés qui sont indiqués dans la chasse » | Les décors de l'épée sont voulus ; la position de la fissure, elle, est libre (03-059) | non |
| FAQ06-289 | pommeau sur l'enl. 1, quillons sur 3-4, pointe sur 12 : important ? → « Non » | Le placement de l'épée sur la grille ne compte pas | oui |
| FAQ03-021 | les éclairs des visuels 8 et 12 dessinent-ils une forme, un chiffre ? → « Non, les éclairs ne vous seront pas utiles » | La fissure longe Jupiter et ses éclairs (enl. 8) ; la lecture « éclair » n'a pas d'appui | non |
| FAQ01-111 ; FAQ02-180 | « mon inspiration principale ça va être Chrétien de Troyes » ; « je m'étais appuyé sur principalement Chrétien de Troyes et Geoffroy de Monmouth » | Source de la lecture du § 4.8 | non |
| FAQ03-032 ; FAQ 8 (≈ 4 600) | c'est « un côté précis de l'épée » qui est représenté ; « je parle de la face de l'épée » | La fissure est sur la face « coupe et dragons » | oui |
| FAQ06-195 ; FAQ 8 | « vous devez bien suivre les eaux enchantées pour trouver cette grande roche. Elle vous bloquera le passage » ; « Elle vous bloquera vraiment le chemin » ; la grande roche est mouillée : « oui » ; « une roche très difficile à manquer » (03-211) | Contexte de la lecture « roche fendue » | non |
| FAQ01-169 | le tracé de l'épée (E1) peut-il avoir une épaisseur ? → « ça me paraît trop tôt pour vous répondre » | Sans lien démontré avec la fissure ; noté | non |

Aucune autre réponse ne parle de la fissure : la recherche de « fissure », « rayure », « fêlure », « fente », « cassure », « brisé », « zigzag », « lame » ne donne rien d'autre dans les sept FAQ transcrites, et la FAQ 8 ne contient que les deux questions ci-dessus.

---

## 2. Relevé

### 2.1 Le tracé de référence et la correction d'A33

Le tracé `rayure_epee_guilhem.svg` (dépôt guuigs) a quatre sous-chemins : le tronc (72 sommets, du haut jusqu'à la fourche), la queue (de la fourche à la fin), une branche courte (« verte ») et une petite boucle (« bleue »). Je l'ai recalé par distance de chanfrein sur les traits sombres fins de la photo (`a52_releve.py`). Sur la photo HD, l'échelle vaut 0,999 et la rotation 0,01° : **le SVG a été dessiné à l'échelle 1 sur cette photo**, et 98 % de ses sommets tombent à 2 px ou moins du trait peint. Sur la vue d'ensemble, l'échelle vaut 0,470 et la rotation −2,68°, avec 100 % des sommets à 2 px ou moins. Le contrôle visuel (planche, panneau b) ne montre ni trait oublié ni écart.

Le rendu `rayure_svg_render.png` qu'A33 a squelettisé est **étiré de 2,0 en largeur** (1,01 en hauteur). Toutes les mesures de forme d'A33 en sont faussées : la direction (20,5° au lieu de 7,5°), la sinuosité (2,1 au lieu de 1,51), le « zigzag », et la recherche Procrustes du § 4.1, faite sur une forme deux fois trop large. La conclusion négative d'A33 reste vraie, mais elle tient grâce aux essais refaits ici (§ 4.2) et à ceux du dépôt guuigs, qui utilisaient le SVG.

![Relevé](A52_fissure_releve.png)

*(a) Vue d'ensemble, tracé décalé de 9 px pour laisser voir la peinture ; (b) photo HD, tracé décalé de 8 px, axe de la lame (tirets blancs) et corde (pointillés jaunes) ; (c) forme vraie contre le rendu utilisé par A33, à la même échelle verticale.*

### 2.2 Mesures

| Grandeur | Valeur | Remarque |
|---|---|---|
| Emplacement | de 48 % à 74 % de la longueur de la lame, comptée depuis la garde | vue d'ensemble : y = 1 346 → 1 736 px ; garde à 620, pointe à 2 128 |
| Départ | dans la bande argentée gauche, à 10 % de la largeur depuis le bord gauche, 35 à 50 px sous le cadre rangée 3 / rangée 4, à hauteur de Jupiter (enl. 8) | |
| Parcours | traverse la gouttière sombre vers la droite, fait deux grands lobes à droite (aux 38 % et 61 % de la longueur, 76 et 64 px d'écart à la corde), revient en un troisième lobe dans la bande gauche (77 %, 60 px), puis retraverse la gouttière | trois traversées de la gouttière |
| Boucle | petit circuit fermé de 68 px de périmètre, vers 45-50 % | « branche bleue » d'A33 : c'est une boucle, pas une branche |
| Fourche | à 87 % de la longueur, à 61 % de la largeur, 24 px au-dessus du cadre rangée 4 / rangée 5 | |
| Branche courte | 63 px, horizontale à 3° près, jusqu'au bord droit de la lame (94 % de la largeur), face aux rochers du bas de l'enl. 8 | perpendiculaire à la lame à 3° près |
| Fin | 48 px dans la rangée 5, entre les hauts des enl. 9 et 10 | |
| Longueurs (px de la photo HD) | tronc 1 124, queue 166, branche 63, boucle 68 ; largeur de lame 168 | chemin principal = 7,7 largeurs de lame |
| Sinuosité | longueur / corde = 1,51 ; allongement (axes principaux) 7,0 : 1 | A33 : 2,1 (faux) |
| Direction | corde à 7,5° de l'axe de la lame (vers la droite en descendant) ; axe principal 4,8° ; queue 9,0° | A33 : 20,5° (faux) |
| Virages > 60° | 31 (lissage 2 px), 11 (10 px), 5 (20 px), 4 (45 px) | aucun compte stable |

Comptes qui ne dépendent pas du lissage : **3 grands lobes, 1 boucle, 1 fourche, 3 extrémités libres** (départ, bout de la branche, fin).

---

## 3. Ce que les deux invariances autorisent

Si la position et le sens de la fissure sont libres (FAQ03-059, FAQ06-161), l'information qu'elle porte survit à une translation le long de la lame et à un demi-tour.

| Type d'information | Survit au déplacement ? | Survit au demi-tour ? | Verdict |
|---|---|---|---|
| Désigner un élément d'enluminure (ce qu'elle touche, ce qu'elle pointe) | non | non | exclu |
| Une direction orientée (flèche, cap à suivre) | oui | non (le cap s'inverse) | exclu |
| Un tracé à reporter tel quel sur MyMaps | oui | non (il pivote) | exclu |
| Un axe (direction sans sens) | oui | **oui** | possible → § 4.5 |
| Une forme qu'on reconnaît (fleuve, côte, trajet), quel que soit son sens | oui | oui | possible → § 4.1-4.4, 4.6 |
| Un symbole (eau, éclair, rune, lettre) | oui | oui pour la plupart | possible → § 4.7 |
| Un compte (lobes, branches) | oui | oui | possible, faible |
| Le seul fait qu'une lame soit fêlée | oui | oui | possible → § 4.8 |

Le refus de répondre en FAQ04-093 (« je ne peux pas répondre », là où l'auteur dit « non » pour l'épée en 04-169) laissait ouverte la piste d'une forme à retrouver sur une carte. Les essais de forme ci-dessous la ferment.

---

## 4. Essais

Les quatre essais de forme partagent la même méthode. La fissure (départ → fourche → fin, 60 points) est comparée à des fenêtres glissantes par une analyse de Procrustes : centrage, mise à l'échelle et rotation libre, ou rotation limitée à 0/180° si l'on garde le haut de la page au nord. Chaque essai prend le minimum sur quatre lectures : les deux sens de parcours, et le miroir (l'autre face de la lame). La disparité vaut 0 pour deux formes identiques.

Le hasard est estimé par **300 fissures de substitution** : l'angle de la tangente le long de la fissure garde son spectre (donc sa sinuosité à chaque échelle et son allongement : 1,49 et 7,4 en médiane, contre 1,51 et 7,0 pour la vraie), mais reçoit des phases aléatoires. Chaque substitut passe par exactement la même recherche que la vraie fissure. Le témoin d'A33 (virages mélangés) donne des lignes de sinuosité 5,6 et d'allongement 2,2 : une autre famille de lignes, que rien ne peut épouser, ce qui faisait paraître la vraie fissure meilleure qu'elle n'est (sur les côtes, aucun de ces témoins n'égale la fissure, alors que 93 % des substituts le font).

![Essais de forme](A52_essais_formes.png)

### 4.1 L'itinéraire d'E12 et les ravins, au LiDAR (piste 1) — NÉGATIF

`a52_lidar.py`. Le MNT LiDAR HD d'A51 (0,5 m, 1,95 × 1,75 km, de la tour à K4), ramené à 2 m, sert au calcul d'un réseau d'écoulement D8, après comblement des cuvettes, avec un seuil d'un hectare : 11 584 cellules, environ 23 km de lits. Pour chaque couple carrefour / grande roche de la solution, l'itinéraire suit le texte d'E12. On va du carrefour au point du lit le plus proche, on remonte le lit jusqu'à la roche, puis 7,5 m au nord, 7,5 m à l'est et 6 m au cap des 8 pas (testé à 90°, 0° et 63,5°).

| Itinéraire | Lit suivi | Disparité (rotation libre / 0-180°) | Itinéraires au hasard aussi bons | Substituts aussi bons |
|---|---|---|---|---|
| K1 → cascade 3,6 m (45.42364, 6.04402) | 249 m | 0,152 / 0,972 | 88 % / 98 % | 81 % |
| K1 → ressaut amont (45.42288, 6.04469) | 363 m | 0,138 / 0,853 | 86 % / 83 % | 89 % |
| K1 → ressaut aval (45.42496, 6.04075) | 0 m (roche en aval : trajet droit) | 0,030 / 0,095 | 13 % / 10 % | 93 % |
| K2 → ressaut (45.42146, 6.04660) | 0 m (trajet droit) | 0,094 / 0,799 | 74 % / 78 % | 99 % |
| K4 → cascade 14,7 m (45.41678, 6.05047) | 0 m (trajet droit, 89 m) | 0,100 / 0,750 | 76 % / 74 % | 99 % |

Le premier témoin est formé de 1 818 itinéraires construits de la même façon depuis des « roches » tirées au hasard sur le réseau (lit de 80 à 420 m). Leur disparité médiane vaut 0,057, et 0,46 en 0/180°. Les itinéraires où le lit suivi fait 0 m se réduisent à une droite suivie d'un petit coude : l'accord moyen de K1-aval ne vient que de l'allongement des deux formes, et les substituts font mieux dans 93 % des cas. N1 est hors de l'emprise du MNT. Avec le haut de la page au nord, la fissure (orientée nord-sud) est perpendiculaire à l'itinéraire de K1, qui va d'ouest en est.

**Conclusion** : la fissure n'est le plan d'aucun des itinéraires d'E12, ni d'un des ravins du vallon à l'échelle de 100 à 400 m. Ce résultat rejoint celui du dépôt guuigs (`O_rayure_lidar` : 79 524 chemins d'écoulement LiDAR autour de la tour ; les quantiles du tracé réel et de son miroir sont les mêmes, 0,119 contre 0,121 au millième, 0,133 contre 0,133 au centième) et le profil le long de transects de 1 850 m (`T14` : corrélation 0,93, contre 0,87 en moyenne pour des marches aléatoires, avec un maximum de 0,99).

### 4.2 Ruisseaux et chemins de la BD TOPO : reprise d'A33 avec la vraie forme — NÉGATIF

`a52_bdtopo.py`. Les données sont les mêmes qu'A33 pour les ruisseaux (340 tronçons, 131,8 km d'écoulement naturel) et les chemins, sentiers et routes empierrées du voisinage (168,8 km). Les 32 638 fenêtres vont de 150 m à 2,7 km. La meilleure disparité vaut 0,0086 (un ruisseau de 480 m à 45,4567 N, 5,9720 E, à l'ouest de La Rochette, déjà premier chez A33), et 0,0175 en 0/180°. **66 % des substituts font aussi bien en rotation libre, 87 % en 0/180°.** Aucune des huit meilleures fenêtres n'est dans le vallon du Rebouchet. La conclusion d'A33 (« la fissure n'est pas un tracé terrain ») est donc confirmée, cette fois avec la bonne forme et un témoin juste.

### 4.3 La position sur la planche (piste 2) — EXCLUE PAR L'AUTEUR, DÉCRITE SEULEMENT

La fissure longe les enluminures 7 (moulin, « HAROLD REX INTERFECTVS EST », MLXVI) et 8 (géant à trois têtes, Jupiter, archer). Elle part à hauteur de Jupiter, envoie sa branche courte vers les rochers du bas de l'enl. 8 et finit 48 px dans la rangée 5, entre les enl. 9 et 10. Aucun de ces voisinages n'a de sens : l'auteur dit que la fissure aurait pu être « au début ou au bout de la lame » (03-059) et que le placement de l'épée sur la grille n'importe pas (06-289). Les éclairs de l'enl. 8, juste à côté, ne servent à rien (03-021). Je n'ai donc rien calculé sur la position.

### 4.4 Côtes et frontières de la carte du jeu (piste 4) — NÉGATIF

La carte peinte ne montre ni fleuve ni frontière, seulement des côtes. `a52_carte.py` compare la fissure aux contours Natural Earth 10 m (côtes et frontières terrestres) de l'emprise de la carte (11° O - 9° E, 35,5 - 60° N) : 144 morceaux, 44 708 km, 40 880 fenêtres de 40 à 700 km. La meilleure disparité vaut 0,0088 (60 km de côte de l'Antrim, en Irlande du Nord, sens inverse) et 0,0149 en 0/180°. **93 % des substituts font aussi bien (91 % en 0/180°).** Les dix meilleurs accords sont dispersés : Algérie, Pyrénées, Écosse, Norvège (l'emprise rectangulaire déborde la carte peinte vers l'Afrique du Nord, l'Italie et la Norvège, ce qui ne fait qu'élargir la recherche). La fissure ne copie aucune côte, ni la frontière pyrénéenne (qui passe pourtant près de Saint-Palais).

### 4.5 Une direction ? (axes) — NÉGATIF

`a52_angles.py`. L'axe de la lame fait 3,06° sur la photo HD, 5,7° dans la vue d'ensemble et environ 6,5° (± 1°) avec la verticale de la page (filets des cadres inclinés de −0,8°). La corde de la fissure fait 7,5° avec la lame et 14,0° avec la page (azimut de l'axe 166° / 346°, haut de page au nord). L'axe principal fait 4,8° et 11,3°, la queue 9,0° et 15,5°. La branche courte est presque horizontale (azimut 86,6° / 266,6°).

J'ai comparé quatre lectures de chaque axe (angle, complément, miroir, azimut), rapportées à la lame ou à la page, à 14 caps de la chasse. Coïncidences les plus proches : le complément de l'axe principal rapporté à la page tombe à 0,3° de l'azimut du soleil de la 11e heure (259°) ; le nord et l'est sont à 4,8° ; le cap de l'énigme 11 (65,04°) n'est approché qu'à 9,5°. Un axe tiré au hasard, lu de toutes ces façons, trouve un cap de la liste à ± 1° dans **82 %** des cas, et à ± 2° dans 96 %. La coïncidence de 0,3° n'a donc aucune valeur, et rien ne désigne 65°, 90° ou le cap des huit pas. La branche courte horizontale, qui pointe à l'est si le haut de la page est au nord, s'explique par la mécanique d'une fêlure (le chemin le plus court vers le bord est perpendiculaire à la lame, à 3° près) et ne compte pas comme indice.

### 4.6 La ligne d'horizon vue du rempart — NÉGATIF

C'est une idée nouvelle, testée parce qu'A33 notait qu'« à l'horizontale, [la fissure est] une ligne de crête ». Le narrateur veille au rempart et voit l'endroit « apparaître au matin ». `a52_horizon.py` corrèle l'écart de la fissure à sa corde avec la hauteur de l'horizon entre 90° et 164° (profil A50, MNT 25 m, 38 points), sur toutes les sous-fenêtres d'au moins 30°, dans les deux sens et les deux signes. La meilleure corrélation vaut 0,56 ; les substituts font 0,74 en médiane, et **100 %** font au moins aussi bien. La fissure n'est pas l'horizon du lever.

### 4.7 Lectures symboliques (piste 3)

| Lecture | Pour | Contre | Confiance |
|---|---|---|---|
| **Eau** (zigzag du hiéroglyphe et du Verseau ♒, « eaux enchantées ») | E12 suit un ruisseau ; signe des Poissons ; grande roche mouillée | La vraie forme n'est pas un zigzag régulier mais une ligne à trois lobes, plus proche d'un méandre ou d'une fêlure ; l'impression de zigzag d'A33 venait en partie de l'étirement ×2 ; on sait déjà qu'il faut suivre l'eau | 10 % (A33 : 30 %) |
| Verseau ♒ = 11e signe = « onzième » | A28 lit les « troisième et onzième » comme Gémeaux et Verseau | Le glyphe ♒ fait deux zigzags parallèles et réguliers, la fissure un seul trait irrégulier ; la solution lit désormais les 3e et 11e comme des heures (A35) | 3 % |
| Éclair (attribut de Jupiter, juste à côté) | Voisinage de l'enl. 8 | FAQ03-021 : les éclairs ne servent pas ; la position de la fissure est libre ; un éclair a 2 ou 3 traits droits | 3 % |
| Rune (Sowilo ᛋ, « soleil »), sigle, lettre, chiffre | — | Revu sur la vraie forme, dans quatre orientations et en miroir : une ligne 7 fois plus longue que large ne forme ni lettre ni chiffre | < 2 % |
| Un compte (3 lobes, 1 fourche, 1 boucle, 3 extrémités) | « Tombée par trois fois » | Les nombres ne se lisent qu'au jugé ; aucun usage | 3 % |
| **Épée brisée du Graal** (§ 4.8) | Source principale de l'auteur ; face « coupe » ; Roi Pêcheur et poissons ; roche fendue | Indémontrable depuis chez soi ; ne donne pas de coordonnée | **25 %** |
| Épée brisée de Malory (l'épée de la pierre se rompt contre Pellinore, puis Excalibur vient du lac) | Légende très connue | Malory n'est pas une source déclarée ; rien sur la face « coupe » | 5 % |
| Nom de l'épée : *Caledfwlch* (gallois *caled* « dur » + *bwlch* « brèche, entaille ») | Une brèche sur la lame dit le nom | Ne donne rien de plus qu'« Excalibur » | 3 % |
| Jeu de mots « reboucher une fissure » → ruisseau de **Rebouchet** (BD TOPO : il passe à 6 m de la cascade de K1 et à 65 m de K1) | Curieux, et il désigne le bon vallon | Étymologie non vérifiée (*bouchet* désigne souvent un bosquet) ; aucun autre calembour toponymique connu dans la chasse | 2 % (curiosité) |
| Autre chose que je n'ai pas vu (détail invisible sur les photos, revers de la lame) | — | — | 35 % |

### 4.8 L'épée brisée du Graal chez Chrétien et ses continuateurs

Faits vérifiés :
- **Chrétien, *Le Conte du Graal*** (traduction anglaise de A. S. Kline, vers 2970-3068). Perceval arrive à une rivière sans gué. Deux hommes pêchent dans une barque ; l'un est le Roi Pêcheur, qui lui offre l'hospitalité et lui indique le chemin : « *Ride up through that gorge ahead, / That cuts through the rock* ». Au sommet, il verra « *a vale* », la maison du roi étant « *Between the water and the wood* ». Perceval monte, ne voit d'abord « *naught but earth and sky* », puis « *of a tower he caught sight* » ([poetryintranslation.com, Perceval part III](https://www.poetryintranslation.com/PITBR/French/DeTroyesPercevalPartIII.php)). Un résumé moderne écrit « *Perceval climbs up a cleft in the rock* » ([mcgoodwin.net](https://mcgoodwin.net/pages/otherbooks/ct_perceval.html)). Je n'ai pas pu vérifier le mot de l'ancien français. Au château, Perceval reçoit une épée dont on lui dit qu'elle se brisera.
- **Continuations** : dans la *Deuxième Continuation* (Wauchier), Perceval ressoude l'épée brisée, mais **imparfaitement**, ce qui montre qu'il n'a pas encore atteint la perfection ; chez Gerbert, le Roi Pêcheur lui dit qu'il devra revenir réparer **l'entaille** de l'épée ([MHRA, *Tradition and Diversity*](https://mhra.org.uk/pdf/td-24-2.pdf) ; [USC Scalar, *Gerbert's Continuation*](https://scalar.usc.edu/works/mysteries-of-the-grail/gerbertcontinuation)).

Cette lecture relie la fissure au reste de la face peinte. Une **épée fêlée** évoque l'épée du Graal ressoudée mais encore marquée. Elle est peinte sur la face où **deux dragons tiennent la coupe** (FAQ07-048 : « élément crucial en fin de chasse » ; FAQ 8 : même coupe que l'enl. 9), à l'opposé de la face « Arthurus Pendragon », l'épée du roi. C'est exactement ce que l'auteur appelle « un côté précis de l'épée » (03-032). Et l'épisode qui l'entoure chez Chrétien contient une rivière, un pêcheur (l'étang aux deux poissons de l'enl. 9, « très important pour cette énigme » ; le signe des Poissons d'E12), une **roche fendue** qui commande le passage, une maison entre l'eau et le bois, et une tour qui apparaît d'en haut. Le texte d'E12 a la même suite : une tour, l'endroit qui « m'est apparu », un ruisseau suivi jusqu'à une grande roche qui « vous bloquera vraiment le chemin ».

Ce que cela ne donne pas : ni coordonnée, ni distance, ni cap. Les invariances de l'auteur s'accordent avec cette lecture (une fêlure dit la même chose où qu'elle soit et dans quelque sens qu'elle soit), mais elles s'accorderaient avec n'importe quel symbole. **25 %**, faute de tout recoupement chiffré.

Ce que cela suggérerait sur le terrain : **la grande roche pourrait être une roche fendue**, avec une brèche ou une gorge étroite où passe l'eau. La cascade de K1 « en lit rocheux » et celle de K4 (14,7 m) sont toutes deux des ressauts de lit et pourraient l'être ; le LiDAR ne peut pas le dire (une fente de moins d'un mètre n'y apparaît pas). C'est un confirmateur à regarder sur place, pas un critère de choix entre carrefours.

---

## 5. Taux de hasard

| Essai | Mesure | Hasard (part du témoin au moins aussi bonne) | Verdict |
|---|---|---|---|
| Itinéraire d'E12, K1 (cascade) | disparité 0,152 | 81 % des substituts ; 88 % des itinéraires au hasard | négatif (pire que la médiane) |
| Itinéraires K1 (amont, aval), K2, K4 | 0,030 à 0,138 | 89 à 99 % des substituts | négatif |
| Ruisseaux et chemins, 150 m - 2,7 km | 0,0086 | 66 % (libre), 87 % (0/180°) | négatif |
| Côtes et frontières, 40-700 km | 0,0088 | 93 % (libre), 91 % (0/180°) | négatif |
| Horizon du rempart, 90-164° | corrélation 0,56 | 100 % | négatif |
| Axes contre caps de la chasse | coïncidence la plus proche à 0,3° (11e heure) | 82 % d'un axe au hasard à ± 1° | sans valeur |
| Position sur la planche | — | exclue par 03-059 et 06-289 | sans objet |

Chaque essai positif aurait été suspect : avec quatre familles de cibles, deux contraintes d'orientation et quatre lectures, le nombre de comparaisons dépasse 10⁵. Aucun essai ne sort pourtant du lot : face aux substituts, la vraie fissure n'est jamais dans le premier tiers.

---

## 6. Conclusion

**Échec documenté pour l'« élément » géométrique** (confiance 90 %). La fissure n'est pas le plan de l'itinéraire d'E12, ni d'un ravin du vallon à l'échelle du LiDAR, ni d'un ruisseau ou d'un chemin à 5 km, ni d'une côte ou d'une frontière de la carte, ni de l'horizon du rempart. Elle ne donne pas de cap, et sa position sur la planche ne compte pas, de l'aveu de l'auteur. Ces résultats valent pour la vraie forme, recalée au pixel près sur la photo HD, et non pour la forme étirée d'A33.

**Hypothèse retenue faute de mieux, non prouvée : la fissure fait de l'épée peinte l'épée brisée du Graal** (Chrétien de Troyes et ses continuateurs, 25 %). La face peinte devient la face du Graal (la coupe tenue par les dragons, la fêlure de l'épée imparfaitement ressoudée), et la fissure renvoie à l'épisode du Roi Pêcheur, où une brèche dans la roche commande le passage. L'« élément » serait une identification et, au mieux, un confirmateur de terrain : une grande roche fendue au bord du ruisseau. Il ne change aucun point de fouille.

Pour aller plus loin, il faudrait : (1) les photos HD du revers de la vraie épée (A33 § 3.3), pour voir si la lame porte une fêlure gravée ou une inscription à cet endroit ; (2) sur place, noter si la grande roche candidate est fendue.

---

## 7. Ce qu'il faudrait changer

**Dans `00_SOLUTION_FINALE.md`** (non modifié ici) :
- **§ V.3**, puce « Le rôle de la fissure de la lame et du calice… » : la scinder. Pour la fissure, écrire : « testée (rapport A52) : ce n'est ni un tracé (ruisseaux, chemins, itinéraire d'E12 au LiDAR, côtes de la carte, horizon du rempart : tous au niveau du hasard), ni un cap ; lecture la plus cohérente, non prouvée : l'épée brisée du Graal de Chrétien et de ses continuateurs, qui fait de la face peinte la face du Graal et renvoie à la roche fendue de l'épisode du Roi Pêcheur (25 %) ». Garder le calice entre les pattes des dragons comme point ouvert.
- **Partie VI**, ligne « L'épée peinte et l'épée réelle », colonne du rôle : ajouter « la fissure désigne probablement l'épée du Graal ressoudée (A52, 25 %) ; elle ne se reporte pas sur le terrain ».
- **§ IV.6 Protocole de terrain**, point 3 : ajouter « noter si la grande roche est fendue (brèche où passe l'eau) : confirmateur possible (A52) ».
- Aucun pourcentage de la chaîne ne change.

**Dans `travail/A33_epee_calice_fissure_sixC.md`** (pour mémoire, sans réécrire le rapport) : au § 0 point 4, au § 2 « Fissure » et au § 4.1, la polyligne venait d'un rendu étiré ×2 en largeur ; lire « 7,5° de l'axe » au lieu de « 20,5° », « sinuosité 1,51 » au lieu de « 2,1 », et « 3 lobes, 1 boucle, 1 fourche » au lieu de « zigzag à 3 branches, 18 virages ». Le témoin « fissures synthétiques » (10 % ≤ 0,033) n'était pas comparable à la fissure : le remplacer par les substituts d'A52 (§ 4).

---

## 8. Limites

- **Données tierces** : le tracé SVG vient du dépôt guuigs. Je ne l'ai pas renumérisé, mais je l'ai recalé sur deux photos indépendantes (98 et 100 % des sommets à ≤ 2 px du trait peint) et contrôlé à l'œil. La photo HD est une prise de vue oblique d'un joueur ; le recalage sur la vue d'ensemble par une simple similitude montre que la déformation est négligeable à l'échelle de la fissure.
- **Itinéraires LiDAR** : le réseau à 1 ha ne voit pas les filets d'eau de tête ; pour K2, K4 et la roche aval de K1, la roche n'est pas en amont du carrefour sur ce réseau, et l'itinéraire se réduit à un trajet droit. N1 est hors du MNT. Ces cas sont signalés comme tels dans le tableau du § 4.1.
- **Horizon** : les § 4.6 et 9.2 n'utilisent que le profil d'A50 (38 points, 90-164°). L'horizon complet sur 360°, calculé ensuite avec l'accord de l'utilisateur (§ 9.4), confirme le résultat ; il repose sur un MNT à 25 m, qui ne voit ni les arbres ni les bâtiments proches.
- **Grands fleuves** : testés au § 9.5 (BD TOPO pleine résolution pour la France, Natural Earth 10 m ailleurs, téléchargés avec l'accord de l'utilisateur). Les rivières d'importance 3 de la BD TOPO (Durance, Drac, Doubs…) n'y sont pas ; hors de France, Natural Earth ne permet pas de fenêtres de moins de 33 km.
- **Lecture littéraire** : la traduction anglaise de Kline et les deux résumés savants ont été lus en ligne ; le texte en ancien français (le mot employé pour la « brèche ») n'a pas été vérifié. Les pourcentages du § 4.7 sont des degrés de conviction, pas des probabilités calculées.

---

## 9. Indices de cohérence (complément du 19 octobre)

Demande de l'utilisateur : un indice qui dise, pour chaque élément (le ruisseau, les côtes, la ligne d'horizon), à quel point la fissure lui est cohérente. `a52_coherence.py`, figure `A52_coherence.png`.

### 9.1 Définition

Pour chaque cible, la fissure est comparée à toutes les fenêtres glissantes de la cible avec deux ressemblances :
- **forme globale** : disparité de Procrustes, comme au § 4 (0 = identique) ;
- **motif des lobes** : corrélation |r| entre l'écart de la fissure à sa corde et celui de la fenêtre, sur 100 points répartis le long du tracé, dans les deux sens et en miroir (1 = mêmes lobes aux mêmes endroits). Cette mesure ignore l'allongement, qui domine la première, et ne regarde que ce qui distingue la fissure : trois lobes, deux d'un côté, un de l'autre.

L'**indice de cohérence (IC)** d'une cible est la part des 300 fissures de substitution (même sinuosité, même allongement, lobes placés au hasard) dont la meilleure ressemblance avec cette cible est *moins bonne* que celle de la vraie fissure. **IC 50 = ce que fait une ligne quelconque ; IC ≥ 95 = remarquable (1 chance sur 20) ; IC ≥ 99 = fort.** La ressemblance brute ne suffit pas : avec des milliers de fenêtres, on trouve toujours un morceau de ruisseau ou de côte qui épouse n'importe quelle ligne sinueuse (corrélations de 0,8 à 0,9 partout ci-dessous).

### 9.2 Résultats

| Cible | Fenêtres | Forme globale (disparité ; IC) | Motif des lobes (\|r\| ; IC) | Meilleure fenêtre pour les lobes |
|---|---|---|---|---|
| **Ruisseau de Rebouchet, thalweg LiDAR 2 m** (2,8 km, de la tour à K4) | 50 à 1 400 m | 0,0116 ; **15** | 0,82 ; **11** | 180 m vers 45,4210 N 6,0454 E, entre la cascade de K1 et K4 |
| **Ruisseau de Rebouchet, BD TOPO** (6,3 km, tracé entier) | 150 m à 4,8 km | 0,0131 ; **10** | 0,83 ; **26** | 360 m vers 45,4225 N 6,0210 E, en aval de K1, 1 km au sud-ouest de la tour |
| Tous les ruisseaux à 5 km (BD TOPO) | 150 m à 2,7 km | 0,0087 ; 38 | 0,88 ; 42 | 480 m, ouest de La Rochette |
| Côtes : Manche et Flandres | 40 à 700 km | 0,0141 ; 0 | 0,90 ; **59** | 135 km, vers l'estuaire de l'Escaut |
| Côtes : Andalousie et Portugal | id. | 0,0124 ; 3 | 0,88 ; 52 | 200 km, Galice et nord du Portugal |
| Côtes : Bretagne | id. | 0,0172 ; 3 | 0,86 ; 38 | 90 km, côte nord (Trégor) |
| Côtes : Angleterre (sud et est) | id. | 0,0136 ; 4 | 0,85 ; 24 | 450 km |
| Côtes : France, frontières de l'est | id. | 0,0136 ; 10 | 0,83 ; 23 | 450 km |
| Pyrénées (frontière) | id. | 0,0120 ; 20 | 0,82 ; 21 | 60 km |
| Côtes : Cornouailles et Devon | id. | 0,0152 ; 3 | 0,83 ; 16 | 60 km |
| Côtes : Irlande (avec l'Irlande du Nord) | id. | 0,0089 ; 55 | 0,85 ; 12 | 60 km, Antrim |
| Côtes : Méditerranée (France, Espagne) | id. | 0,0139 ; 5 | 0,83 ; 11 | 40 km |
| Côtes : Écosse | id. | 0,0135 ; 2 | 0,85 ; 10 | 40 km, Skye |
| Côtes : Galice, Asturies, Cantabrie | id. | 0,0154 ; 2 | 0,81 ; 6 | 60 km |
| Côtes : Pays de Galles | id. | 0,0132 ; 9 | 0,78 ; 5 | 60 km |
| Côtes : Aquitaine | id. | 0,0170 ; 9 | 0,76 ; 3 | 60 km |
| Côtes hors de la carte peinte (Afrique du Nord, Norvège, Italie) | id. | 0,0109 ; 13 | 0,85 ; 10 | — |
| **Ligne d'horizon du rempart** (90-164°, pas de 2°) | sous-fenêtres ≥ 30° | — | r = 0,56 ; **0** | 112-142° |

Lecture :
- **Le ruisseau de Rebouchet** est la cible qu'on aurait désignée d'avance. La fissure lui est *moins* cohérente qu'une ligne quelconque : IC de 11 à 26. Sa meilleure fenêtre au LiDAR (180 m entre la cascade de K1 et K4) ressemble à la fissure aussi bien que des fissures fabriquées au hasard ressemblent, elles, à d'autres tronçons du même ruisseau.
- **Aucune côte** n'atteint 95. La meilleure, la Manche et les Flandres (59), est au niveau du hasard ; l'Irlande n'atteint 55 que pour la forme globale, et 12 pour les lobes.
- **L'horizon** est la cible la moins cohérente : toutes les fissures de substitution s'y accordent mieux que la vraie.
- **Correction pour le nombre de cibles** : le meilleur IC des 17 cibles vaut 59 ; un substitut tiré au hasard atteint au moins ce maximum dans **94 %** des cas. L'ensemble est donc exactement ce qu'on attend d'une fissure qui ne représente rien de tout cela.

### 9.3 Ce qui ferait changer d'avis

Un IC d'au moins 95 sur une cible désignée d'avance (le Rebouchet, la ligne d'horizon), ou d'au moins 99 sur l'ensemble des cibles, avec un accord visible à l'œil sur la superposition. On en est loin. L'horizon complet (§ 9.4) et les grands fleuves (§ 9.5) ont été ajoutés ensuite et ne changent rien.

### 9.4 L'horizon du rempart sur 360°

Avec l'accord de l'utilisateur, l'horizon a été recalculé tout autour du chemin de rempart (45,42977 N, 6,03118 E), au pas de 1°, sur le MNT européen 25 m interrogé sur opentopodata.org : 11 161 points (31 distances de 50 m à 50 km par azimut), 112 requêtes, observateur à 2 m, courbure et réfraction corrigées (`a52_horizon360.py`, profil `A52_horizon360.json`). Il redonne exactement le profil d'A50 sur 90-164° (écart nul). L'horizon monte à 15,4° vers 123° (la crête du Rebouchet), retombe vers 0° au sud-ouest (vallée du Grésivaudan vers Grenoble, 210-215°) et au nord-nord-ouest (330-335°, vers Chambéry), et remonte à 10,7° vers 270° (Chartreuse).

`a52_horizon_coherence.py` couche la fissure (écart à la corde, déroulé le long de la corde ou le long du tracé, dans les deux sens, à l'endroit ou à l'envers) et la corrèle à toutes les fenêtres d'horizon de 15° à 360° (3 601 fenêtres, départ tous les degrés).

| Fenêtres | Fissure (meilleure \|r\|) | Substituts (médiane) | IC |
|---|---|---|---|
| Tout l'horizon (360°) | 0,78 (14-34°, au nord-nord-est) | 0,84 | **5** |
| Fenêtres contenant le secteur des levers d'hiver (101-147°) | 0,75 | 0,79 | **26** |

La fissure ressemble *moins* à l'horizon du rempart que 95 % des lignes de même sinuosité tirées au hasard, et sa meilleure place (au nord-nord-est, sur un horizon bas de 2 à 4°) n'a aucun rôle dans l'énigme. Figure `A52_horizon360.png`.

![Horizon du rempart sur 360°](A52_horizon360.png)

### 9.5 Les grands fleuves

Demande de l'utilisateur : tester les grands fleuves avec des données hydrographiques. Téléchargements (19 octobre 2026, avec son accord) :
- **France** : BD TOPO de l'IGN par le WFS de la Géoplateforme (data.geopf.fr). La couche `cours_d_eau` ne porte qu'une géométrie partielle (25 km pour l'Isère, 98 km pour la Loire) : elle n'a servi qu'à lister les 68 fleuves et grandes rivières de métropole (importances 1 et 2). Leurs **tronçons hydrographiques en pleine résolution** (couche `troncon_hydrographique`, 39 Mo, sommets tous les 40 m environ) ont ensuite été téléchargés (`a52_fleuves_dl.py`), réduits au bras principal et raboutés : l'Isère fait 287 km d'un seul tenant, le Rhône 545 km, la Seine 780 km, la Loire 1 039 km.
- **Hors de France**, dans l'emprise de la carte : Natural Earth 10 m (`rivers_lake_centerlines` et `rivers_europe`, 9,8 Mo), soit 91 cours d'eau (Tamise, Severn, Shannon, Tage, Èbre, Douro, Rhin, Escaut…), sans ceux qui sont surtout en France.

`a52_fleuves.py` applique les mêmes mesures qu'au § 9.1 (forme globale et motif des lobes) à **142 550 fenêtres de 3,3 à 560 km** sur **152 cours d'eau** (34 710 km ; 33 km au moins pour Natural Earth, trop grossier en dessous), avec le même témoin de 300 fissures de substitution.

| Cours d'eau | Longueur | Forme globale (IC) | Lobes \|r\| (IC) | Meilleure fenêtre (lobes) |
|---|---|---|---|---|
| la Vilaine (le meilleur des 152) | 232 km | 38 | 0,90 (**90**) | 15 km vers 47,67 N 2,01 O |
| la Marne | 518 km | 2 | 0,92 (88) | 10 km vers 48,37 N 5,15 E |
| la Garonne | 541 km | 14 | 0,91 (88) | 10 km vers 43,79 N 1,29 E |
| **l'Isère** | 287 km | 8 | 0,89 (**73**) | 15 km vers 45,20 N 5,74 E (méandres en aval de Grenoble) |
| la Seine | 780 km | 39 | 0,90 (64) | 3,3 km vers 48,20 N 4,20 E |
| le Rhône | 545 km | 19 | 0,88 (58) | 22 km vers 44,24 N 4,67 E |
| la Loire | 1 039 km | 14 | 0,90 (53) | 10 km vers 46,62 N 3,72 E |
| la Tamise | 267 km | 32 | 0,80 (46) | 33 km |
| la Severn | 221 km | 13 | 0,76 (36) | 33 km |
| la Saône | 475 km | 20 | 0,85 (18) | 50 km |
| le Shannon | 266 km | 26 | 0,68 (13) | 33 km |
| l'Arc (Maurienne) | 213 km | 7 | 0,83 (8) | 3,3 km |

Le tableau complet est dans `A52_fleuves_ic.csv`.

Lecture :
- **Aucun des 152 cours d'eau n'atteint 95.** Le meilleur, la Vilaine, est à 90. La médiane vaut 26.
- **L'Isère**, le fleuve de la zone finale, est à 73 pour les lobes et 8 pour la forme globale. Sa meilleure fenêtre, 15 km de méandres en aval de Grenoble, épouse bien la fissure à l'œil (|r| = 0,89), mais 27 % des fissures de substitution trouvent sur l'Isère un tronçon qui leur ressemble encore mieux.
- **Correction pour le nombre de cours d'eau** : une fissure de substitution obtient en moyenne 14 cours d'eau à 95 ou plus, et son meilleur indice atteint au moins celui de la vraie fissure (90) dans 99,7 % des cas. La vraie fissure n'en a aucun : elle ressemble *moins* aux fleuves qu'une ligne quelconque de même sinuosité, et rien dans sa forme ne désigne un fleuve particulier.

![Grands fleuves](A52_fleuves.png)

**Bilan des § 9.2 à 9.5** : 170 cibles (le Rebouchet, les ruisseaux voisins, 13 régions de côtes et frontières, l'horizon partiel et complet, 152 fleuves et rivières). Aucun indice n'atteint 95, et le meilleur de chaque famille reste dans ce que donnent des lignes tirées au hasard. La conclusion du § 6 tient : la fissure n'est la forme d'aucun élément géographique testé.

---

## 10. Nouvelle numérisation et recherche d'un match précis sur la « toile » de la chasse (19 octobre, soir)

### 10.1 La photo et la numérisation

L'utilisateur a fourni une photo plus nette de la lame (`Photos/epee_lame_fissure_hd.jpg`, 1 500 × 2 000 px, lame large d'environ 330 px, deux fois la photo communautaire). La fissure y a été renumérisée indépendamment du tracé communautaire :
1. le tracé SVG, recalé sur la photo puis décalé localement (± 30 px) pour corriger la différence de prise de vue, ne sert qu'à délimiter un couloir de recherche (`a52_numerisation.py`) ;
2. dans ce couloir, le tracé est un chemin de coût minimal **contraint à l'axe du trait peint** : masque du trait (luminosité / fond local < 0,72), coût minimal sur la ligne médiane (`a52_numerisation_affine.py`) ;
3. trois relectures par l'utilisateur ont fait corriger le haut du tronc (zigzags fins), la fourche (où la fissure longe le bord de la gouttière), la pointe en V du petit triangle au bas du 3e lobe et le côté bas de la boucle, par des points de passage relevés sur des agrandissements × 3 à × 5. La version retenue a été validée par l'utilisateur.

Résultat (`A52_fissure_hd.json`) : tronc 2 142 px, queue 300 px, branche 99 px, boucle 91 px ; 100 % du tracé sur le trait. L'écart avec le tracé communautaire est faible (disparité de Procrustes 0,0019, soit un écart RMS de **0,81 % de la longueur** de la fissure) : c'est le **plancher de mesure**, l'écart entre deux bonnes numérisations de la même fissure. Les § 4 à 9, faits avec le tracé communautaire, ne sont pas remis en cause par cette différence.

![Contrôle de la numérisation](A52_numerisation_controle.png)

### 10.2 La méthode : un match précis parmi des cibles liées

Remarque de l'utilisateur : dans une chasse au trésor, les éléments sont reliés ; on ne cherche pas une ligne « plus ressemblante que le hasard » dans un grand ensemble, mais **un accord précis** avec une cible que la chasse désigne déjà. La méthode a été changée en conséquence (`a52_toile.py`) :
- **cibles a priori seulement** : les eaux et côtes à moins de 8 km de chacun des 27 lieux de la solution (12 km pour la zone finale) — León, Montségur, Valence, Urquhart, Tour de Londres, Tintagel, Silchester, Windsor, Stonehenge, Carnac, Clermont, Cluny, Cîteaux, Clairvaux, Sainte-Chapelle, Rennes, Lorient, Lincoln, Payns, Camors, Chartres, Eilean Donan, Machrie Moor, Saint-Palais, Grande-Chartreuse, tour d'Avalon, et Avallon (Yonne) en variante. Données téléchargées avec l'accord de l'utilisateur (`a52_toile_dl.py`, 29 Mo) : BD TOPO (tronçons hydrographiques, limite terre-mer, contours des surfaces en eau) pour la France, OpenStreetMap (cours d'eau, trait de côte, contours des plans d'eau) pour le Royaume-Uni et l'Espagne. Au total 15 400 km de lignes et 1,1 million de fenêtres de 300 m à 15 km ;
- **précision absolue** : écart RMS entre la fissure calée et la fenêtre, en % de la longueur de la fissure, comparé au plancher de 0,81 % ;
- **cadrage fin** : les 100 meilleures fenêtres de chaque lieu sont recadrées en continu (début et longueur). Sans ce recadrage, une copie exacte cachée dans un faux ruisseau n'était retrouvée qu'à 1,2-2,8 %, le niveau des meilleurs accords réels : la recherche était trop grossière. Avec lui (`a52_injection.py`), une copie exacte est retrouvée à **0,01-0,05 %**, et une copie redessinée avec un tremblé de l'ordre du plancher à **0,5-1,0 %** ;
- **détail secondaire** : une copie d'un vrai cours d'eau doit reproduire la fourche (un affluent au même endroit). Pour les 5 meilleures fenêtres de chaque lieu, on vérifie si une autre ligne passe à moins de 3 % de la longueur du bout de la branche et de la fourche calés, et on compare au même test en des points tirés au hasard dans le cadre ;
- **hasard lieu par lieu** : 150 fissures de substitution passent par exactement la même recherche, recadrage compris.

### 10.3 Résultats

| Lieu (énigme) | Meilleur écart | IC | Cible | Fourche reproduite (5 meilleures / hasard) |
|---|---|---|---|---|
| Clermont (E6) | **1,29 %** | 78 | ruisseau de 263 m | 0 / 0,0 |
| Rennes (E7) | 1,34 % | 36 | contour d'un plan d'eau, 945 m | 0 / 0,3 |
| Cîteaux (E6) | 1,35 % | 59 | contour, 503 m | 1 / 1,0 |
| Urquhart (E1) | 1,41 % | 21 | cours d'eau, 770 m | 0 / 0,0 |
| Cluny (E6) | 1,41 % | 31 | ruisseau, 249 m | 0 / 0,0 |
| Tour de Londres (E2, E4) | 1,42 % | 49 | cours d'eau, 944 m | 1 / 0,2 |
| Saint-Palais (E11) | 1,42 % | 37 | ruisseau, 354 m | 1 / 1,1 |
| Tour d'Avalon (E12) | 1,46 % | 21 | ruisseau de 520 m à l'ouest de La Rochette (pas le vallon du Rebouchet) | 0 / 0,2 |
| … (19 autres lieux) | 1,43 à 1,83 % | 0 à 21 | — | — |

Tableau complet : `A52_toile_lieux.csv`.

- **Aucun accord n'est précis.** Le meilleur de toute la toile s'écarte de 1,29 %, soit 1,6 fois le plancher de mesure et nettement au-dessus d'une copie redessinée (0,5-1,0 %). Aucune fenêtre, dans aucun lieu, ne descend sous 1,15 % (le double du plancher, compté en disparité). Les meilleurs accords restent entre 1,29 et 1,83 % et ne reproduisent pas les zigzags fins : sur la figure, la fissure calée ondule autour de la cible sans la suivre dans le détail.
- **Les fissures tirées au hasard font mieux** : leur meilleur accord sur la même toile vaut 1,09 % en médiane, et 95 % d'entre elles trouvent un accord au moins aussi précis que la vraie. La forme fine de la fissure (zigzags serrés) est *plus difficile* à retrouver dans la nature qu'une ligne quelconque de même sinuosité.
- **Indice de cohérence** : aucun lieu n'atteint 95 ; le meilleur, Clermont, est à 78, et un substitut atteint au moins ce maximum sur l'un des 27 lieux dans 82 % des cas.
- **La fourche** n'est reproduite par un affluent que là où il y a beaucoup de lignes, à peu près au taux du hasard (au total 12 fois sur 135 fenêtres examinées, contre 9,9 attendues au hasard).

![Match précis sur la toile](A52_toile.png)

### 10.4 Conclusion du § 10

Même en ne regardant que les eaux et les côtes que la chasse désigne déjà, et avec une méthode capable de retrouver une copie cachée à 0,5-1 % près, la fissure ne correspond précisément à aucune. Elle ressemble à un ruisseau ou à une côte au premier coup d'œil, parce qu'elle en a la sinuosité, mais pas au tracé de l'un d'eux en particulier. La conclusion du § 6 tient, avec une confiance portée à 95 % : la fissure n'est pas la carte d'un lieu de la chasse. Restent hors de portée de ce test : un lieu de la chasse non listé ici, une cible à plus de 8 km d'un lieu, ou une représentation très libre (déformée, schématisée) d'un cours d'eau, qu'aucune comparaison de forme ne peut établir.

