# Critères écrits avant les tests (27 nov. 2026)

## T1 — La distance des 4 C est-elle sur-représentée entre les lieux de la chasse ? (éléments 11, 12)
Écrit avant le calcul. Lieux : tous les lieux servant à un tracé ou donnés comme solution par les rapports 01 à 11 (liste provisoire de 28 lieux, à refaire avec le tableau du dossier D2), plus les croisements X1, X4, X7 de la garde et de la lame et la croisée de Camors.
Mesure : nombre de paires de lieux dont la distance (sphère 6 371 km) est à ± 0,5 % de 341,1 km.
Témoins : la même mesure pour chaque distance cible de 150 à 700 km par pas de 1 km, hors 336-346 km.
Paires retirées car construites par un texte : Camors → Chartres (énigme 9). (Tour de Londres → Sainte-Chapelle par Battle n'est pas une paire directe : gardée, signalée.)
Critère : « sur-représentée » si le compte à 341,1 km est dans le 1 % supérieur des comptes témoins. Sinon : hasard non écarté.
Essais prévus : 1 (plus 1 reprise avec les coordonnées des rapports).

## T3 — La figure des six C reliés a-t-elle une lecture visuelle qui s'impose ? (élément 15)
Écrit avant le test. Image : les six C reliés dans l'ordre (Clermont, Cluny, Cîteaux, Clairvaux, Chartres, Grande-Chartreuse), projection de Mercator, nord en haut, trait noir sur fond blanc, sans nom ni carte (aveugle/sixpoints.png).
Lecteurs : 5 appels indépendants de `claude -p` (modèle Opus), lancés depuis un dossier hors du projet, sans mémoire ni contexte du jeu. Question : « Ce dessin est fait de six points reliés dans l'ordre par des segments. À quoi ressemble-t-il ? Donne ta première lecture en un mot, puis deux autres. »
Critère : lecture « qui s'impose » si au moins 4 lecteurs sur 5 donnent la même première lecture ; « indication » si 3 sur 5 ; sinon aucune lecture consensuelle. Un seul essai, une seule image.

## T4 — Le code du ciel de l'enluminure 9 se retrouve-t-il à l'aveugle ? (élément 4)
Écrit avant le test. Trois lecteurs indépendants (`claude -p`, Opus, dossier hors projet, sans mémoire). On leur donne seulement : la description neutre des six dessins et de l'arbre (sans les mots « émeraude » ni « diamant », remplacés par « pierre verte taillée en anneau ovale » et « pierre taillée incolore à facettes »), et les contraintes dites par l'auteur (code universel, pas phonétique ; paires = une seule chose ; l'ancre est l'avant-dernière étape ; il faut traverser l'arbre pour aller au dernier ; un seul élément explique la majorité ; des astres peints ailleurs dans le jeu aident ; le loup ne pouvait pas être un autre animal). On ne leur dit rien des planètes, des jours, des lettrines ni du zodiaque.
Question : quel est le code, que désigne chaque dessin, et que désigne l'arbre ?
Critère : « retrouvé à l'aveugle » si au moins 2 lecteurs sur 3 donnent comme première réponse les sept astres / jours de la semaine avec loup = Mars (mardi) et croissant = Lune (lundi). Sinon : la lecture « semaine » reste une lecture sans appui aveugle. Un seul essai.

## T4 — résultat (noté après coup) : 0/3 pour la semaine des planètes ; 3/3 pour « alchimie de l'antimoine ». Critère non atteint pour la semaine.

## T5 — Les chiffres des livres mènent-ils à l'aveugle au numéro 1 ? (éléments 18 à 20)
Écrit avant le test. Trois lecteurs indépendants (`claude -p`, Opus, hors projet). On leur donne le texte 8, l'indice vidéo, la description neutre des porteurs de livres et des chiffres (I, II, III, VI ; un livre à plusieurs « II » ; deux enluminures sans porteur ; « c'est le même livre »). On ne leur donne ni Luc, ni Tibère, ni 666, ni Payns.
Question : qui sont les deux absents, quel est le livre, que veut dire « les chiffres bien classés iront aux eaux du fils te quérir le premier », qui est le numéro 1 et en quelle année est-il mort ?
Critère : « retrouvé à l'aveugle » si au moins 2 lecteurs sur 3 donnent Luc 3,1 et Tibère (37) en première réponse. Un seul essai.

## T5 — résultat (noté après coup) : 0/3 pour Luc 3,1 ; 3/3 proposent le Credo des apôtres. Les lecteurs n'avaient pas « qui tient quel chiffre » : test NON CONCLUANT (comme T4, où le code des lettrines n'était pas donné). Trois appels d'un même modèle = une seule opinion.

## T6 — Les quatre chiffres de l'enluminure 11 sont-ils placés comme leurs cercles à Machrie Moor ? (élément 6)
Écrit avant d'ouvrir le dossier de sources S1. Relevé de l'image (dossier D5) : 3 en haut à gauche, « ? » en haut à droite, 1 en bas à droite, 5 en bas à gauche. Mesure : pour les cercles 1, 3, 5 et le candidat du « ? » (11, mais aussi 2, 4 s'ils existent), quadrant de chaque cercle par rapport au barycentre des quatre, nord en haut, avec les coordonnées de S1.
Critère : « plan de Machrie Moor » si les quatre quadrants coïncident (hasard 1/24 pour une permutation tirée au sort). Dire aussi quels autres numéros de cercle tomberaient dans le quadrant du « ? ». Un seul essai.

# Deuxième passage (27 nov. 2026, soir) — éléments non testés. Critères écrits avant les tests.

## T7 — La fissure de la lame « donne un élément » : sa forme se lit-elle ? (élément 9)
Hypothèse : la fissure, dont la place et le sens sont indifférents (FAQ03-059, 06-161), vaut par sa forme, lisible comme un signe (lettre, chiffre, symbole).
Test : 5 lecteurs aveugles (`claude -p`, Opus, hors projet) regardent le recadrage `solutions/images/fils/epee_fissure_lame.jpg` sans contexte et disent à quoi ressemble le trait noir.
Critère : lecture « qui s'impose » si 4 sur 5 donnent le même signe en première réponse ; sinon aucune. Un seul essai. Rappel : cinq appels d'un modèle = une opinion.

## T8 — Le bassin aux deux poissons de l'enluminure 9 a-t-il le contour de l'étang d'Avalon ? (élément 38)
Hypothèse : « le contour de ces eaux… permettrait peut-être d'identifier une réponse » (FAQ07-052) ; le bassin peint serait l'étang voisin de la tour (lieu-dit « Le Chêne, la Roche et le Vivier »).
Test : contour du bassin bleu extrait de l'image ; comparé, après normalisation (taille, rotation libre, miroir permis), aux plans d'eau de `e12_lab/donnees/bdtopo_surface_hydrographique.geojson` : l'étang le plus proche de la tour et tous les autres plans d'eau du fichier comme témoins. Mesure : distance de forme (moments de Hu ou recouvrement après alignement), fixée avant de regarder le rang.
Critère : « contour reconnu » si l'étang d'Avalon est au 1er rang sur au moins 20 témoins, ou dans les 5 % les meilleurs s'il y en a plus de 20. Faire le même test pour le lac aux cygnes de l'arrière-plan. Sinon : non établi.

## T9 — La tour d'Avalon est-elle alignée avec des lieux de la chasse ? (éléments 8, 24 ; « certains tracés sont à déduire de vos résultats », FAQ05-145 ; « alignement entre lieux trouvés et lieux de la carte : oui », FAQ07-070)
Lieux : les 32 du test T1, plus les lieux peints sur la carte qui ne servent à aucune énigme (Avallon dans l'Yonne, Cavaillon, Carcassonne, Cormery, Saint-Jacques-de-Compostelle).
Mesure : pour chaque paire de lieux (hors tour et château Bayard), distance de la tour au grand cercle qui passe par les deux, la tour étant au-delà ou entre les deux. Compter les paires à moins de 0,5 km.
Témoins : la même mesure pour 2 000 points tirés au hasard dans un rayon de 30 km autour de la tour.
Critère : « alignements voulus » si le compte de la tour est dans le 1 % supérieur des témoins. Les paires déjà construites par l'énigme 11 (Saint-Palais avec la Grande-Chartreuse, avec X1 ou un point de la lame) sont retirées. Un essai.

## T10 — Guillaume le Conquérant est-il parcouru à rebours ? (élément 31)
Hypothèse : les énigmes 2, 4, 6 et 7 portent chacune un événement de la vie de Guillaume, et leurs dates décroissent quand le numéro de l'énigme croît (comme Hugues d'Avalon).
Événements fixés avant de vérifier les dates : énigme 2, la Tour de Londres, « dès Guillaume » ; énigme 4, le sacre à Westminster ; énigme 6, Hastings (« champ de bataille », « HAROLD REX INTERFECTVS EST », MLXVI) ; énigme 7, la campagne de Bretagne de la tapisserie de Bayeux (« la déroute devant le Conquérant »).
Critère : dates strictement décroissantes (hasard 1 sur 24 pour quatre événements). Dates à vérifier sur source.

## T11 — Le numéro du vers cité vaut-il l'année de la mort du narrateur ? (élément 7)
Fait vérifié avant le calcul (dossier S1, numérotation imprimée de Marteau) : « Dieu sut se montrer favorable » est le vers 1524 du tome I.
Hypothèse : l'auteur a choisi ce vers pour son numéro ; c'est en cela que la phrase « agit comme confirmateur » (FAQ07-088) et qu'il faut « comprendre en quoi elle peut vous être utile » (L183).
Mesure du hasard, écrite avant : le tome I compte environ 4 300 vers ; nombres qui auraient été jugés « parlants » pour le narrateur retenu (Bayard) : 1524 (mort, et date retenue du parchemin), 1476 (naissance, incertaine), 1515 (Marignan), 1521 (Mézières). Hasard ≈ 4 / 4 300 ≈ 0,1 %, à multiplier par le nombre de citations textuelles du parchemin dont on connaît le numéro de vers (2 : celle-ci et les vers 1777-1778 de l'énigme 7) → ≈ 0,2 %.
Critère : « lien voulu » si ce hasard est sous 1 % ET si aucune réponse de l'auteur ne l'exclut (à vérifier dans le dossier D6 : questions sur 1524, sur le numéro du vers).
Limite connue d'avance : le narrateur a été identifié sans ce vers (rapport 09), mais la date du parchemin (25 mars 1524) et le jour de gloire (30 avril 1524) restent à 60 %.

## Éléments pour lesquels aucun test n'est possible de chez soi (dit d'avance)
Le pas (13), la souche, la roche : terrain. L'épée réelle (10) : la face « calice et dragon » n'a pas été vue. Les têtes casquées (21), le frontispice (17), le personnage de l'enluminure 9 (19), le livre d'or (20) : recherche de sources seulement, sans critère chiffré.

## Corrections aux critères, écrites avant tout calcul (après relecture de la démarche)
- T11 : deux dénominateurs. (a) tout le tome I, ≈ 4 300 vers ; (b) le seul chapitre XI (v. 1487-1538, 52 vers), où sont la source, le pin et le matin, donc là où l'auteur devait puiser. Sous (b), tomber sur 1524 vaut 1 sur 52 ≈ 2 %, et ≈ 6 % si 1515 et 1521 comptent aussi. « Lien voulu » seulement si le hasard passe sous 1 % avec (b). Contre-indice noté d'avance : l'autre citation (v. 1777-1778) ne dit rien comme nombre. La coïncidence est déjà dans F04.
- T10 : seuls les textes 2, 6 et 7 nomment Guillaume ; le sacre de l'énigme 4 est mon attribution. Hasard 1 sur 6 avec trois événements, 1 sur 24 avec quatre. Les dates étant connues d'avance, ce n'est pas une prédiction : au mieux une lecture.
- T9 : lire FAQ07-070 mot pour mot avant. Coordonnées fixées d'avance pour les lieux de la carte : Avallon, collégiale Saint-Lazare 47.4870 N, 3.9075 E ; Cavaillon (identification de F11, non vérifiée), cathédrale 43.8360 N, 5.0370 E ; Carcassonne, cité 43.2060 N, 2.3640 E ; Cormery, abbaye 47.2690 N, 0.8360 E ; Compostelle, cathédrale 42.8806 N, 8.5446 O. Compte attendu par hasard : 0 à 1. Un seul alignement ne voudra rien dire.
- T8 : abandonné. Vue oblique, positionnement « pas parfait » selon l'auteur ; une mesure de forme tolérante ferait coller presque tout ; un résultat nul n'apprendrait rien. Verdict : pas de test décisif possible de chez soi.
- T7 : montrer la fissure dans les deux sens (elle « aurait pu être tournée de 180° »).
- T5 bis : refaire T5 une fois en donnant aux lecteurs qui tient quel chiffre (Pierre I, Jacques II, André III, Barthélemy VI ; l'ermite à la lance : plusieurs II ; sans chiffre : Jude, Judas, Simon ; sans porteur : enluminures 3 et 9). Même critère : 2 sur 3 donnent Luc 3,1 et Tibère.

## Éléments sans test, avec la raison (écrit avant)
- 1-2 titres : les tests de lettres sont déjà faits (muets) ; pas d'autre hypothèse chiffrable.
- 3 lettrines : le code couleur est vérifié ; « quelque chose » = l'index du zodiaque est une lecture qui ne se teste pas.
- 5 « se tourner vers le ciel » : même lecture (le zodiaque ou le ciel de l'enluminure 9) ; rien à mesurer.
- 6 action sur l'enluminure 11 : l'auteur refuse de la dire ; aucune hypothèse qui produise un point.
- 12 garde = traversée : déjà chiffré par les fils (2 à 3 %) ; rien de neuf à tester.
- 14 nombres : aucune hypothèse.
- 16 comptes des maillons : le compte du dragon est incertain sur l'image ; tant qu'il l'est, aucune règle ne se teste.
- 22 rose, 28 couleur du prix, 30 préambule, 32 doubles lectures, FAQ05-093 : lectures de sens ; pas de mesure possible.
- 23 vagues : les directions entre vagues ont déjà été testées par les fils ; hypothèse « elles situent le début (texte 1) » non mesurable.
- 25 colonne : pas de source assez nette pour compter les lys ; aucune règle de décodage appuyée par l'auteur. Fermé jusqu'à une meilleure image.
- 26 ruine : deux réponses opposées de l'auteur ; identification par ressemblance, sans critère.

## T4 bis — écrit avant le lancement. Même question que T4, en donnant cette fois aux lecteurs ce qu'un joueur sait : chaque texte du jeu est rattaché à un signe du zodiaque ; la couleur de sa lettrine est celle de la planète maîtresse du signe selon l'héraldique ancienne (rouge Mars, vert Vénus, argent bleuté Mercure, blanc Lune, or Soleil, bleu Jupiter, noir Saturne) ; la lettrine du dernier texte (Poissons, Jupiter) est exceptionnellement un arc-en-ciel ; d'autres images du jeu peignent un disque rouge, une sphère argent bleuté, Jupiter, un soleil d'or.
Critère inchangé : « retrouvé » si 2 lecteurs sur 3 donnent la suite des sept astres / jours avec loup = Mars et croissant = Lune. Un seul essai. Trois appels d'un modèle = une opinion.

# Troisième passage — identifier les cinq éléments non tentés (27 nov., écrit avant toute recherche)

Échelle. « Identifié » : une identité appuyée par l'auteur, ou par une source et au moins trois attributs peints qu'elle explique sans ajout. « Emploi » : un lieu, un nombre, une direction ou un passage que l'identité fournit et qu'on peut vérifier sur autre chose que ce qui a servi à l'obtenir. Une identité seule se note « identifié, sans emploi ». Les lectures de l'énigme 12 (chêne, roche, vivier, K7…) ne servent pas de prémisses.

## I1 — Le personnage de l'enluminure 9 (élément 19)
Faits fixés sur l'image avant : seul personnage de marge sans auréole ; jeune, imberbe ; casque d'or à cimier rouge, cuirasse d'or, cape rouge ; deux maillons d'or dans la main placée à gauche de l'image ; l'autre index tendu vers le sol, vers des coquelicots et des troncs coupés ; dans sa bande de marge, au-dessus de lui, la tête de loup et son glyphe.
Candidats écrits avant : Mars ; Romulus ; saint Martin ; saint Maurice ; Longin ; un Preux païen (César, Hector) ; Joseph d'Arimathie « soudoier » de Pilate.
Critère : « identifié » si un candidat explique sans ajout au moins trois des cinq attributs (pas d'auréole, loup dans sa bande, maillons, geste vers les troncs coupés, cape rouge) et qu'une source montre le lien attribut-candidat. Un saint doit expliquer l'auréole absente. « Loup = Mars » et « soldat = Mars » sont deux lectures : elles ne se prouvent pas l'une l'autre.
Lecture aveugle : trois lecteurs ; « retrouvé » si deux sur trois donnent le même premier candidat.
Modèle peint : une seule recherche bornée (liste des feuillets des *Grandes Heures d'Anne de Bretagne*, BnF lat. 9474) ; ne compte que si la composition et les attributs coïncident et que le feuillet porte un nom.

## I2 — La ruine de l'enluminure 12 (élément 26)
Faits fixés avant : tour de plan carré en assises brun-rose, sommet arasé couvert d'un buisson, une baie en plein cintre vide en haut à droite, un corps plus bas et plus étroit en pierre blanche accolé à gauche, coiffé d'un toit en pente. Dans la scène, à droite de la porte gothique, un pont de pierre sous lequel passe un serpent : la question de FAQ03-236 (« le pont et la ruine de droite ») porte donc bien sur cette enluminure et sur la même ruine que FAQ07-139 ; l'image ne lève pas la contradiction.
Candidats : la tour d'Avalon avant sa reconstruction de 1895 ; le palais épiscopal de Lincoln ; autre.
Critère : « identifié » si une vue datée d'avant 1895 (ou une vue du palais de Lincoln) montre les trois attributs : plan carré, baie en plein cintre, corps bas accolé. Deux sur trois : lecture. Tour ronde : candidat écarté.

## I3 — Le livre d'or de l'enluminure 7 (élément 20)
Faits fixés avant : livre jaune au sol, entre l'ange et Mercure ; sur le plat, quatre traits rouges en croix autour d'un disque plein, un seul bras terminé par une barre (forme de T), des lignes ondulées dans les quartiers.
Candidats : la *Légende dorée* ; l'Évangile (Jean) ; le *Roman de la Rose* ; le Domesday Book ; pas un livre réel, mais le plan du plateau (disque = le « 10 », bras = les lignes, T = le jeton).
Critère : un livre réel ne compte que si le parchemin fournit de quoi désigner un passage (chapitre, vers, verset) et que ce passage donne quelque chose de vérifiable. Sinon : non établi. Avant de dire « croix », comparer le motif au plateau, à la rose des vents de la carte et au jeton T.

## I4 — Le frontispice (élément 17) — recadré
L'emploi dans l'énigme 11 est déjà appuyé par l'indice officiel (« son écu se dresse à dextre du cheval » → Navarre). Restent le nom du cheval et le lion. L'auteur borne le rendement : pas un tout (02-028), interchangeables (07-286), compléter l'écu n'amène pas à la zone (07-129).
Deux hypothèses et ce qui les tue, écrit avant : (a) écu de gueules plain = Albret : écartée si l'auteur dit l'écu inachevé (05-191 : il le dit) ; (b) cheval enchaîné au cou = Bayard, le cheval-fée jeté à la Meuse une meule au cou : doit expliquer que l'auteur dise « cheval noir » alors que Bayard est bai par son nom.
Lecture aveugle : trois lecteurs nomment le cheval ; « retrouvé » si deux sur trois donnent le même nom en premier.

## I5 — Les têtes casquées (élément 21)
L'auteur : l'identité vient d'un moment du jeu, pas des visages (01-089, 01-230) ; ce sont des « chevaliers » ; les signes des casques sont sans importance (04-060). La recherche iconographique n'est donc pas l'outil.
Hypothèse : les quatre valets, placés par les enseignes de l'enluminure 11 (coin de la planche = quadrant : cœur en haut à gauche, trèfle en haut à droite, carreau en bas à droite, pique en bas à gauche). C'est une attribution parmi 24.
Ce qu'elle doit prédire de visible : l'orientation des têtes. Sur la planche, profil en haut à droite (trèfle) et en bas à droite (carreau), trois quarts en haut à gauche (cœur) et en bas à gauche (pique). Test : dans un portrait français attesté entre 1480 et 1530 (Lyon, Paris, Rouen), les valets de profil doivent être ceux de trèfle et de carreau, et eux seuls. Hasard : 1 sur 6 par portrait, environ 40 % qu'un des trois colle. Même réussi, le test ne donne qu'une lecture.
Rois contre valets : les rois de tous les portraits portent couronne ; les têtes portent casque sans couronne.

Ajout à I1, écrit après le lancement des lectures aveugles et avant d'en lire une seule : candidat de plus, **LAC**, le Romain que le texte 2 fait parler (« Trouve mon tout, dit LAC »), lu par le rapport 02 comme Lucius Artorius Castus. Ce qu'il doit prédire de visible : la lettrine du texte 2 montre un soldat romain ; s'il est le même personnage, casque, cimier, cape et cuirasse doivent concorder entre la lettrine et l'enluminure 9. Concordance sur les quatre : appui ; discordance sur deux ou plus : candidat écarté.

Ajout à I3, écrit avant la mesure fine : le motif du plat ressemble aussi à une rose des vents réduite à quatre branches, dont une seule est marquée. Mesure : l'azimut de la branche en T, compté depuis le haut de l'image dans le sens horaire. Estimation à l'œil avant mesure : environ 57°. Si la mesure tombe à ± 2° de 65° (l'angle de l'énigme 11), je le note comme une coïncidence à signaler, rien de plus : le livre est peint de biais et l'auteur dit l'orientation des livres sans importance (04-039) ; hasard ≈ 1 % pour un nombre, ≈ 5 % pour les quatre ou cinq angles du jeu.

## Troisième passage — résultats (écrits après)
- I1 : lecture aveugle, Mars 2 sur 3 (par le loup) → « retrouvé », mais FAQ08-L442-444 dit qu'il n'y a pas de lien entre les personnages en rouge et les symboles du ciel : l'appui tombe, Mars n'explique plus que deux attributs sur cinq. LAC : la lettrine ne montre que la tête, le cimier et un bouclier ; cimier et visage concordent, la couleur du casque non, cape et cuirasse ne se comparent pas : la règle écrite ne peut pas s'appliquer, « sans appui ». Aucun candidat n'atteint trois attributs. Modèle chez Bourdichon : aucun.
- I2 : aucune vue du donjon d'Avalon d'avant 1895 ; il était rond selon l'enquête de 1339 citée par le rapport communal de 2016. Ma règle « tour ronde : candidat écarté » était mal posée : la même enluminure peint ronde la tour de Lincoln, qui est carrée. Je note donc « sans appui », pas « écarté ». Tour Alnwick de Lincoln, dessin de 1784 : les trois traits y sont, mais en miroir, ce que le critère ne prévoyait pas, et avec deux différences (tourelle plus haute que la tour, arc au-dessus du parapet). Je note « lecture ».
- I3 : 3 lecteurs sur 3 donnent l'Évangile de Matthieu. Le parchemin désigne le passage (titre 6 = Mt 6,13 ; le *Pater* du plateau = Mt 6,9) et ce passage donne l'anagramme de l'énigme 6 : le critère est rempli pour l'énigme 6, pas pour la fin. Branche en T : environ 60° ± 3° (mesure à l'œil ; mesure automatique ratée) → pas à ± 2° de 65°.
- I4 : Albret écartée comme prévu. Cheval : Bayard 3 sur 3 → « retrouvé » ; objection de la couleur notée par les trois lecteurs.
- I5 : valets 2 sur 3, fils Aymon 1 sur 3. Test de l'orientation impossible : aucun jeu français d'avant 1600 trouvé avec ses quatre valets.

- Correction à I1 et à la question posée aux lecteurs : le personnage de l'enluminure 9 n'est pas le seul de marge sans auréole. Celui en jaune de l'enluminure 8 n'en a pas, « tout à fait volontaire » (FAQ06-191), ni, probablement, le prélat de l'enluminure 7. Les lecteurs ont donc reçu une prémisse fausse, qui a pu les pousser vers un personnage païen.
- Les écarts vérifiés et les trois lectures ont été reportés dans les fils F02, F03, F05, F07 à F13 et F17 le 27 novembre ; les rapports d'énigmes ne sont pas alignés.
