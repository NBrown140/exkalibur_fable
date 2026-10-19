# A59 — La garde déplacée, suite : longueurs, Brocéliande, quatrième pose, garde peinte

Rédigé le 19 octobre 2026. Suite du rapport A54 (lien transversal n° 1 du § V.4 de `00_SOLUTION_FINALE.md` : la nouvelle garde d'E7 est parallèle, sur la carte, au chemin royal d'E4). Question : peut-on tirer davantage de cette « garde posée trois fois » (E1, E4, E7) ? Longueurs, point d'arrivée en Brocéliande, centre des quillons, règle d'une quatrième pose (E11), garde peinte de la planche, conséquences pour E9, E11 et E12.

**Sources lues.** `00_SOLUTION_FINALE.md` (main, commit 95905d8, qui intègre déjà A54-A58), `07_sub_rosa.md`, rapports A12, A20, A49, A50, A54, A56 ; FAQ 1 à 7 (`faq_1_a_7_transcription.txt`) et FAQ 8 (`faq8_wrapped.txt`, cherchée sur garde, quillon, lame, calque, rapporteur, tomb, bois) ; photo `Photos/00_parchemin_enluminures_vue_ensemble.jpg`. Les dossiers `exkalibur/` et `exkalibur_astra/` n'ont pas été ouverts.

**Coordonnées nouvelles.** Treize sites arthuriens de Brocéliande, géocodés sur OpenStreetMap (Nominatim) et fixés **avant** les calculs : abbaye de Paimpont, château de Comper, fontaine de Barenton, tombeau de Merlin, fontaine de Jouvence, Val sans Retour (Miroir aux fées ; Siège de Merlin), église du Graal de Tréhorenteuc, Hotié de Viviane, Tombeau du Géant, château de Trécesson, Jardin aux Moines, Chêne à Guillotin (liste dans le script).

**Scripts** (`travail/scripts/`, lancer avec `uv run --with geographiclib [--with matplotlib] python …`) :
- `A59_garde_poses.py` : longueurs reportées sur la nouvelle garde, décalque du chemin royal, hasard, croisements avec la lame, règles d'angle et leur hasard, transformations entre poses, taille conservée au sol ou à l'écran ;
- `A59_figure.py` : figures `A59_broceliande.png` et `A59_quatre_poses.png` ;
- `A59_planche_garde.py` : mesure de la garde peinte sur la planche (`python3`).

Conventions : sphère R = 6 371,0088 km pour les distances ; « cap sur la carte » = cap de Mercator (droite de l'écran MyMaps) ; « décalquer » = translation sur l'écran Mercator, c'est-à-dire ce que fait un calque posé sur une impression MyMaps (FAQ07-141 : l'auteur a conçu la chasse sur MyMaps et conseille d'y poser un rapporteur ; FAQ 8 : « vous pourriez en effet utiliser un calque »).

---

## 0. Verdict

1. **Le chemin royal décalqué depuis la Sainte-Chapelle finit au Val sans Retour.** Si l'on fait glisser sur l'écran le segment Tintagel → Westminster pour poser Westminster sur la Sainte-Chapelle, Tintagel arrive en **47,977 N, −2,286** (hameau de Leslan, Campénéac), à **0,95 km du château de Trécesson**, 2,1 km du Tombeau du Géant et **2,6 km du Miroir aux fées (Val sans Retour)**, à 0,95 km de la droite Sainte-Chapelle → Rennes. Le résultat tient pour les variantes d'ancrage (palais de Westminster : 1,1 km ; Notre-Dame : 0,6 km), pas pour la Tour de Londres (4,8 km) ni pour le vecteur d'E6 (6,6 km). La même longueur d'écran (355,4 km au sol à cette latitude) portée sur la droite d'écran Sainte-Chapelle → Rennes tombe à **0,7 km du Miroir aux fées**. En revanche, la longueur **au sol** du chemin royal (336,4 km) s'arrête à la lisière est du massif, près de Saint-Péran : 6,9 km de la fontaine de Jouvence, 7,0 km du tombeau de Merlin, 9,5 km de Paimpont.
2. **Force de la confirmation : moyenne, pas forte.** Un point pris au hasard sur la droite (de 0 à 440 km) tombe à moins de 1,5 km d'un des treize sites dans **1,2 à 1,6 %** des cas, à moins de 3 km dans 3 %. Trois constructions ont été essayées au total (longueur au sol, décalque, vecteur d'E6). Le hasard « au moins une touche » vaut donc **≈ 4 à 9 %**. Trois réponses de l'auteur jouent contre une garde qui *finirait* là : « elle s'achève à l'Orient » (Lorient est 85 km plus loin), « à travers les bois » corrigé dans la FAQ 8 (« vous ne pouvez pas tirer cette conclusion »), et la droite « n'a pas de fin » (FAQ04-026). Je juge le fait **voulu à environ 25 %**. Il renforce un peu le lien A54 (**65 → 70 %**), mais ne produit aucun point qui serve ensuite.
3. **« Taille conservée » : les deux confirmations sont incompatibles.** La garde d'E4 ne finit dans les bois que si l'on conserve sa longueur **à l'écran**. Or la confirmation d'A50 (garde d'E1 = ultime traversée, 604,9 contre 607,7 km) ne marche qu'**au sol** : conservée à l'écran, la garde d'E1 portée depuis Saint-Palais s'arrête à 589 km, à **18,8 km avant la tour** (−3,1 %). Une seule des deux lectures peut être voulue : elles ne s'additionnent pas.
4. **Pas de quatrième pose calculable.** Les caps sur la carte valent 87,09° (E1), 74,05° (E4), 73,76 à 74,43° (E7) et 67,41° (E11). On a testé 19 règles naturelles (suites, demi-rotation, symétries par la lame ou par une garde, perpendiculaires, moyennes, bissectrices) dans trois conventions. Une seule touche : la « demi-rotation » (cap d'E7 moins la moitié de la rotation E1 → E4), qui donne 67,24° avec Lorient, mais 67,92° avec Rennes et 67,53° si l'on prend E7 = E4. Une cible tirée au hasard est touchée par au moins une des 57 valeurs dans **10,8 %** des cas, à ±0,25° près. C'est le niveau du hasard. De plus, l'auteur exclut un angle « trouvé et confirmé dans une énigme précédente » (FAQ06-088) et un angle qui « apparaîtrait au cours de nos différents tracés » (FAQ 8 : il faut « calculer un angle » au rapporteur). Il dit aussi qu'on n'a pas à tracer d'épée en E11. **Négatif.**
5. **Centre des quillons, rotations, homothéties : rien.** Le croisement avec la lame est à 62,6 % de la garde d'E1, 45,7 % de celle d'E4, 93 % de la garde d'E4 décalquée et 0 % de l'ultime traversée. Les rotations de la sphère qui font passer d'une pose à l'autre valent 15,2°, 3,7° et 23,0°, autour de pôles sans signification. La similitude d'écran E1 → E4 (rapport 0,650, rotation 13,04°), réappliquée à E7, mène en Cumbria ; son inverse mène en Andalousie. Seul fait de position : les poses tombent sur la lame à 376, 1 302 et 962 km de Valence, puis Saint-Palais à 432 km. La garde « revient » donc à 56 km de son croisement d'origine. C'est une image de « revenue là où elle n'avait jamais cessé d'être », pas une mesure.
6. **La garde peinte reprend l'orientation d'E1, pas celle d'E4.** Sur la planche (photo de niveau à 0,2° près), la garde peinte monte de 3,9° vers la droite et fait 88° avec la lame peinte, elle-même inclinée de 6,0°. Sur la carte, la garde d'E1 monte de 2,9° et fait 84,4° avec la lame, inclinée de 8,5°, alors que le chemin royal monte de 16°. Elle est peinte à cheval sur les enluminures 3 (Tintagel) et 4 (Westminster) : croisement à 49 % depuis la gauche (45,7 % sur la carte pour E4), anneau à 76 % (Silchester à 79,7 %). Les proportions ne sont pas à l'échelle (garde / lame : 0,27 sur la planche, 0,37 sur la carte). L'image dit donc « la garde d'E1, avec l'anneau du sacre, posée sur les lieux d'E4 », sans la rotation de 13°. Et l'auteur dit que le placement des quillons sur la planche est sans importance (FAQ06-289), qu'il ne faut pas décalquer l'épée peinte (FAQ04-169). **Rien à en tirer.**
7. **E9, E11, E12.** E9 ne change pas, et le lien plaide même contre une garde-segment : la croisée avec le royaume est à 411 km de la Sainte-Chapelle, au-delà des deux arrivées en Brocéliande (336 et 355 km). Si la garde s'arrêtait dans les bois, il n'y aurait plus de croisée. E11 n'y gagne aucun angle. E12 y gagne une lecture plus précise de la phrase (§ 6), sans point nouveau.

---

## 1. Ce que disent les FAQ sur la question

| Réf. | Contenu | Effet ici |
|---|---|---|
| FAQ02-200 ; 03-026 ; 03-123 | taille des quillons conservée ? « beaucoup trop tôt » ; « trop précis » ; « je ne répondrais pas » | la question est réservée : longueur au sol, longueur à l'écran ou ni l'une ni l'autre (§ 4) |
| FAQ04-026 | « c'est sur un tracé en droite… votre tracé n'a pas de fin » | contre une garde d'E7 qui finirait en Brocéliande |
| FAQ04-085 | les bois sont-ils le point d'achèvement ? « je ne dis rien… c'est le parchemin qui vous donnera la réponse » | neutre |
| FAQ03-191 puis FAQ 8 | « dans les bois » accepté, puis corrigé : « le bon terme… est bien *à travers les bois*… vous ne pouvez pas tirer cette conclusion » (la question portait sur « l'extrémité de la nouvelle garde ») | l'auteur refuse qu'on conclue à une extrémité en forêt ; il ne dit pas qu'elle n'y est pas |
| FAQ05-160 | la garde et le royaume doivent-ils se toucher ? NRP | compatible avec une droite prolongée jusqu'à Camors |
| FAQ07-141 ; FAQ 8 | conception sur MyMaps, rapporteur posé sur des impressions ; « vous pourriez en effet utiliser un calque » | justifie la convention « décalque sur l'écran » |
| FAQ03-106 | papier calque « très utile » ? « je ne répondrais pas » | idem, sans plus |
| FAQ04-169 | l'épée des enluminures ne définit pas de tracé, « pas besoin de faire un calque de l'épée » | la garde peinte n'est pas un gabarit |
| FAQ06-289 | placement du pommeau, des quillons et de la pointe sur la planche : « Non » (sans importance) | idem |
| FAQ06-088 ; FAQ 8 | l'angle d'E11 ne se trouve ni ne se confirme dans une énigme précédente ; il faut le « calculer », il n'« apparaît » pas dans les tracés ; pas d'épée à tracer en E11 | ferme la voie d'une 4e pose qui donnerait l'angle |
| FAQ07-136 | l'épée est-elle revenue « à la position tracée en énigme une » ? « je ne pourrais pas vous répondre » | ni oui ni non |
| FAQ 8 | « une fois que l'épée est retournée là où elle n'a jamais cessé d'être » : « l'épée est la dernière clé… rôle crucial à toute fin du jeu » (pommeau, garde, ricasso ou lame, sans préciser) | le retour de l'épée sert en E12, pas en E11 |

---

## 2. Où finit la garde d'E4 portée depuis la Sainte-Chapelle ?

### 2.1 Les sites de Brocéliande sur la droite d'E7

Abscisse comptée depuis la Sainte-Chapelle sur la géodésique Sainte-Chapelle → Rennes ; écart à cette droite (négatif = au nord).

| Site | Abscisse (km) | Écart (km) |
|---|---|---|
| Fontaine de Jouvence / tombeau de Merlin | 339,9 / 340,1 | −6,0 |
| Château de Comper | 344,2 | −6,4 |
| Abbaye de Paimpont | 346,0 | −1,0 |
| Chêne à Guillotin | 348,5 | −6,1 |
| Fontaine de Barenton | 350,5 | −4,7 |
| Hotié de Viviane | 353,4 | −1,1 |
| Tombeau du Géant | 353,7 | −0,2 |
| Jardin aux Moines | 354,2 | −3,6 |
| Val sans Retour (Siège de Merlin / Miroir aux fées) | 354,4 / 354,6 | −1,5 / −1,6 |
| Église du Graal, Tréhorenteuc | 354,5 | −2,3 |
| Château de Trécesson | 354,6 | +1,4 |
| *Croisement avec la lame (X7)* | *330,4* | *0* |
| *Lorient (mairie)* | *439,9* | *+0,35* |

La droite traverse le massif entre 336 et 361 km environ (sites à moins de 7 km). Le groupe le plus dense est celui du Val sans Retour, autour de 354 km.

### 2.2 Longueurs reportées depuis la Sainte-Chapelle

| Longueur reportée | Sur quelle droite | Arrivée | Site le plus proche |
|---|---|---|---|
| Chemin royal **au sol**, 336,4 km | géodésique vers Rennes | 48,037 N, −2,046 (près de Saint-Péran, 2,1 km) | fontaine de Jouvence 6,9 km ; tombeau de Merlin 7,0 ; Paimpont 9,5 |
| idem | droite d'écran vers Rennes | 48,044 N, −2,049 | fontaine de Jouvence 6,3 km |
| Chemin royal **à l'écran**, 355,4 km au sol | géodésique vers Rennes | 47,985 N, −2,290 | Trécesson 1,6 km ; Tombeau du Géant 1,7 |
| idem | droite d'écran vers Rennes | 47,998 N, −2,295 | **Miroir aux fées 0,7 km** ; Siège de Merlin 1,0 |
| idem | droite d'écran au cap exact d'E4 | 47,977 N, −2,285 | Trécesson 0,9 km ; Tombeau du Géant 2,0 |
| Tintagel → Silchester, 268,2 km | toutes | 48,21 N, −1,17 (Ille-et-Vilaine, est de Rennes) | rien |
| Demi-garde d'E1, 302,5 km | toutes | 48,13 N, −1,61 (Rennes à 5,7 km) | rien de nouveau |
| Garde d'E1, côté León du croisement, 378,5 km | toutes | 47,92 N, −2,59 | rien (24 km) |
| Garde d'E1, côté Montségur, 226,4 km | toutes | 48,32 N, −0,63 | rien |
| Garde d'E1 entière, 604,9 km ; traversée d'E11, 607,7 km | toutes | 47,26-47,40 N, −5,44 à −5,54 | en mer, 80 km à l'ouest de la pointe de Penmarc'h |

### 2.3 Le décalque (translation sur l'écran)

On pose le calque du chemin royal de façon que son bout est (Westminster) tombe sur le départ d'E7 (la Sainte-Chapelle). Le bout est va sur le bout est, car E7 part de Paris vers l'ouest comme E4 arrive à Londres par l'est.

| Ancrage | Tintagel décalqué | Écart à la droite d'E7 | Sites |
|---|---|---|---|
| abbaye de Westminster ↦ Sainte-Chapelle | **47,977 N, −2,286**, à 355,4 km de la Sainte-Chapelle | +0,95 km | **Trécesson 0,95** ; Tombeau du Géant 2,1 ; Miroir aux fées 2,65 |
| palais de Westminster ↦ Sainte-Chapelle | 47,978 N, −2,289 | +0,85 | Trécesson 1,1 ; Miroir aux fées 2,6 |
| abbaye de Westminster ↦ Notre-Dame | 47,975 N, −2,281 | +1,3 | Trécesson 0,6 ; Siège de Merlin 2,9 |
| Tour de Londres ↦ Sainte-Chapelle | 47,968 N, −2,338 | +0,8 | Trécesson 4,8 ; Miroir aux fées 5,3 |
| vecteur exact d'E6 (Tour → 341,4 km vers Battle) | 47,962 N, −2,360 | — | Trécesson 6,6 ; Miroir aux fées 7,0 |

Les autres points décalqués ne donnent rien. Silchester tombe à 72 km de la Sainte-Chapelle, 29 km de Chartres. Le croisement X4 et le milieu du chemin royal tombent dans l'Orne et la Sarthe (48,40 N, −0,19 ; 48,44 N, 0,01).

Voir `A59_broceliande.png` : l'étoile (Tintagel décalqué) et le losange (355,4 km sur la droite) sont au pied du groupe Val sans Retour – Trécesson. Le carré (336,4 km au sol) est à la lisière est, 6 km après la lame.

---

## 3. Est-ce une confirmation forte ? (hasard)

**Modèle.** La droite d'E7 est fixée par A54 et A12. La longueur du chemin royal en est indépendante : elle vient de la légende d'E4. On demande quelle fraction de la droite est à moins de *d* km d'un des treize sites (pas de 0,1 km, `A59_garde_poses.py` § 5).

| Seuil | Droite géodésique, abscisses 0-440 km | Droite d'écran, 0-440 km | Si l'on suppose l'arrivée entre 250 et 440 km |
|---|---|---|---|
| ≤ 1 km | 0,50 % | 1,18 % | 1,2 à 2,7 % |
| ≤ 1,5 km | 1,16 % | 1,64 % | 2,7 à 3,8 % |
| ≤ 3 km | 2,8 % | 3,0 % | 6,5 à 7,0 % |
| ≤ 7 km (« dans le massif ») | 5,7 % (25 km sur 440) | — | 13 % |

**Corrections.**
- **Constructions essayées** : longueur au sol (A49, A54, échec à 7 km), décalque (ici), vecteur d'E6 (A54, 6,6 km), soit trois. Avec un seuil de 1 à 1,5 km : **≈ 3 à 5 %** que l'une touche un site par hasard. Avec un seuil de 3 km (le Miroir aux fées est à 2,65 km du point décalqué) : **≈ 8-9 %**.
- **Liste des sites** : treize lieux, dont un, Trécesson, est un château du XVe siècle à légende de « dame blanche ». Les circuits de Brocéliande le citent, mais il n'est pas arthurien au sens strict. Sans Trécesson, le point décalqué est à 2,1 km du Tombeau du Géant et à 2,65 km du Miroir aux fées : on reste dans la ligne « ≤ 3 km ».
- **Convention.** Le décalque n'est pas choisi après coup : c'est la convention dans laquelle le parallélisme d'A54 existe (0,3° à l'écran, 1,7° en géométrie stricte). Le même geste (glisser le calque) donne à la fois la direction et l'arrivée.

**Ce qui affaiblit.**
- Le texte fait finir la garde « à l'Orient », 85 km plus loin. Pour que les deux tiennent, il faudrait lire « elle s'achève à l'Orient » comme « la droite », et les bois comme le bout du calque.
- La FAQ 8 retire précisément la conclusion « l'extrémité de la nouvelle garde est dans un bois ».
- FAQ04-026 : la droite n'a pas de fin.
- Le résultat n'est pas réutilisé : aucune énigme ne repart du Val sans Retour ni de Trécesson.

**Estimation.** Le hasard vaut environ 4 à 9 %. Si l'auteur a décalqué le chemin royal, la probabilité qu'il ait visé un lieu de Brocéliande vaut au mieux environ 50 % (il pouvait aussi bien ne viser que la direction). Le rapport de vraisemblance est donc de l'ordre de 5 à 10. On part d'une probabilité a priori faible, environ 5 %, à cause des trois réponses contraires et de « s'achève à l'Orient ». On obtient **≈ 20 à 35 %, retenu 25 %** pour « la garde décalquée est censée finir au Val sans Retour ». Pour le lien A54 lui-même, le même geste explique deux faits (direction et arrivée) au lieu d'un : **65 → 70 %**.

**Lecture possible, si c'est voulu.** Les quillons partent de Tintagel, où naît Morgane, la fille d'Ygerne, et arrivent au Val sans Retour, la vallée de Morgane, qui y retient les chevaliers infidèles. Morgane est aussi la fée qui emmène Arthur à Avalon. On aurait alors « les bois qui mènent à la cité de l'Autre Monde » : Brocéliande mènerait à Avalon par Morgane. C'est un récit cohérent, mais rien ne le vérifie : aucune réponse de l'auteur ne parle de Morgane ni du Val sans Retour.

---

## 4. « Taille conservée » : au sol ou à l'écran ? (`A59_garde_poses.py` § 8)

| Report | Taille conservée au sol | Taille conservée à l'écran (calque) |
|---|---|---|
| Garde d'E4 → E7 (depuis la Sainte-Chapelle) | 336,4 km : lisière est, 7 km des sites | 355,4 km : **Val sans Retour – Trécesson (0,7 à 2,7 km)** |
| Garde d'E1 → E11 (depuis Saint-Palais, cap 67,41°) | 604,9 km contre 607,7 km (tour) et 606,6 km (Bayard) : **0,3 %** (A50) | 589,1 km : arrêt à **18,8 km de la tour** (−3,1 %) |

Les deux confirmations de « taille conservée » reposent sur deux conventions opposées. Un auteur qui travaille sur MyMaps mesure des longueurs au sol, et la distance d'E11 vient d'un calcul au sol (193,1 km × π). La lecture « au sol » est donc la plus naturelle, et elle laisse la garde d'E7 à la lisière est. La lecture « écran » met la garde d'E7 dans les bois, mais elle casse l'égalité garde d'E1 = traversée. Les deux ne peuvent pas être voulues en même temps. Le § V.4 ne doit donc pas les additionner. L'égalité 604,9 / 607,7 n'était déjà, selon 00, qu'une confirmation « proche, sans plus ».

Rappel (A54) : la garde d'E4 portée au sol depuis la Sainte-Chapelle s'arrête **6 km après la lame** (croisement à 330,4 km). Sur une épée, la lame traverse la garde ; elle ne la termine pas. Ce n'est donc pas non plus une figure d'épée.

---

## 5. Les poses, la lame et la « quatrième pose »

### 5.1 Mesures (`A59_garde_poses.py` § 4 et § 7 ; figure `A59_quatre_poses.png`)

| Pose | Cap sur la carte | Longueur (sphère) | Croisement avec la lame, sur la pose | Croisement, sur la lame (depuis Valence) | Angle géodésique avec la lame |
|---|---|---|---|---|---|
| E1 León → Montségur | 87,09° | 604,9 km | à 378,5 km de León (62,6 %) | 375,8 km (X1, « tombeau de Pyrène ») | 95,2° (84,8°) |
| E4 Tintagel → Westminster | 74,05° | 336,4 km | à 153,7 km de Tintagel (45,7 %) | 1 301,5 km (X4, 8,5 km de Glastonbury Tor) | 82,6° |
| E7 Sainte-Chapelle → Rennes → | 74,43° (73,76° vers Lorient) | droite ; 355,4 km décalquée | à 330,4 km de la Sainte-Chapelle (93 % de la garde décalquée) | 962,2 km (X7) | 80,9° |
| E11 Saint-Palais → tour d'Avalon | 67,41° (65,0° géod. au départ) | 607,7 km | au départ (0 %) | 432,0 km (Saint-Palais) | 72,5° |

Cap de la lame sur la carte : 351,5° (corde) ; à Saint-Palais, 352,5°.

- **Centre des quillons.** La position du croisement n'est pas conservée (62,6 / 45,7 / 93 / 0 %). Aucune règle de centrage n'existe.
- **Rotations, translations, similitudes.**
  - Les déplacements rigides de la sphère sont des rotations de 15,2° (E1 → E4), 3,7° (E4 → E7 décalqué) et 23,0° (E1 → E11). Leurs pôles sont sans signification : Atlantique, mer Celtique et leurs antipodes. La suite n'a rien de régulier.
  - Sur l'écran, E1 → E4 est une similitude de rapport 0,650 et de rotation 13,04°. Appliquée une deuxième fois à la garde d'E7, elle la porte en Cumbria, puis au comté de Durham (53,9 N, −3,8 → 54,8 N, −1,1). Son inverse (« la garde revient ») la porte en Andalousie et en Méditerranée, à 708 km de Saint-Palais.
  - E4 → E7 est une translation pure : rotation nulle, rapport 1 à l'écran.
- **Glissement le long de la lame.** Les croisements se suivent dans l'ordre X1 (376 km) → X4 (1 302) → X7 (962) → Saint-Palais (432). La garde monte vers l'Angleterre, redescend en Bretagne, puis revient près de la garde, à **56 km** au-dessus de X1. C'est une image fidèle de « revenue là où elle n'avait jamais cessé d'être », si l'on lit « là » comme « sur la lame, près de la garde ». Mais 56 km font 9 % de la longueur de la garde : ce n'est pas « le même lieu ». Et Saint-Palais a été choisi pour d'autres raisons (capitale de Navarre, lame à 0,2 km, A20). Pas de valeur de preuve.

### 5.2 Règles « naturelles » pour l'angle de la quatrième pose

Dix-neuf règles, dans trois conventions (écran avec E7 vers Rennes, écran avec E7 vers Lorient, géodésique au départ), soit 57 valeurs. Cibles : 67,41° (écran) et 64,97° (géodésique). Le tableau donne les plus proches.

| Règle | Écran, E7 vers Rennes | Écran, E7 vers Lorient | Géodésique |
|---|---|---|---|
| demi-rotation : c7 + (c4 − c1)/2 | 67,92 (+0,50) | **67,24 (−0,17)** | 69,79 (+4,8) |
| répéter la 1re rotation : c7 + (c4 − c1) | 61,40 (−6,0) | 60,72 (−6,7) | 63,63 (−1,3) |
| tiers de rotation (« par trois fois ») | 70,09 (+2,7) | 69,41 (+2,0) | 71,84 (+6,9) |
| symétrique de E1 par E4 / par E7 | 61,0 / 61,8 | 61,0 / 60,4 | 59,9 / 67,3 |
| suite arithmétique c7 + (c7 − c4) | 74,8 | 73,5 | 79,6 |
| retour à l'orientation d'E1 | 87,1 | 87,1 | 84,6 |
| perpendiculaire à la lame | 81,5 | 81,5 | 82,9 |
| symétrique d'E1, E4 ou E7 par la lame | 76,0 / 89,0 / 88,6 | 76,0 / 89,0 / 89,3 | 81,2 / 93,5 / 89,9 |
| moyennes, bissectrices | 78,5 à 80,8 | 78,3 à 80,6 | 77,6 à 80,3 |
| trois rotations c1 + 3(c4 − c1) | 48,0 | 48,0 | 47,6 |

| Tolérance | Règles qui touchent | Hasard, une convention (cible uniforme sur 180°) | Hasard, famille entière (57 valeurs) |
|---|---|---|---|
| ±0,1° | 0 | 2,1 % | 5,2 % |
| ±0,25° | 1 (demi-rotation, version Lorient) | 4,5 à 5,3 % | **10,8 %** |
| ±0,5° | 1 à 2 | 7,8 à 10,2 % | 16,2 % |

**Lecture.**
- La seule touche, la demi-rotation, dépend du choix Rennes ou Lorient pour le cap d'E7 : 67,92° ou 67,24°. Or A54 a montré que ces deux caps ne sont que deux mesures d'une même droite d'écran. Avec le cap d'E4 lui-même, on obtient 67,53° (+0,12°).
- La règle n'a pas d'appui dans le texte : rien ne dit « la moitié ». À 607 km, 0,17° font 1,8 km, ce qui manque Bayard comme la tour.
- La version géodésique de la même règle donne 69,8°.
- La « numérologie » 5 × 13,04° = 65,2° (A54) est du même ordre et reste écartée.

**Verdict : négatif.** Le taux de touches est celui du hasard. La voie est en outre fermée par l'auteur : l'angle ne se trouve pas dans une énigme précédente (FAQ06-088), il ne se lit pas dans les tracés et se calcule (FAQ 8), et il n'y a pas d'épée à tracer en E11 (FAQ 8). Cela confirme A20 (6 714 valeurs) et A56 (47 règles chronologiques, 12 %).

---

## 6. La garde peinte et l'enluminure 4 (`A59_planche_garde.py`)

Mesures sur `Photos/00_parchemin_enluminures_vue_ensemble.jpg` (1 141 × 2 461 px), relevées sur des agrandissements x3-x4, à ±3 px près. Les bordures horizontales des panneaux varient de ±2 px sur 800 px : la photo est de niveau à 0,2° près.

| Grandeur | Planche | Carte, garde d'E1 | Carte, chemin royal (E4) |
|---|---|---|---|
| Pente de la garde (vers la droite / l'est) | **+3,9°** | +2,9° | +16,0° |
| Inclinaison de la lame sur la verticale | 6,0° (haut vers la gauche) | 8,5° (nord vers l'ouest) | — |
| Angle garde / lame | **88,0°** | 84,4° | 82,5° |
| Croisement, depuis le quillon gauche (ouest) | 49,1 % | 62,6 % (depuis León) | 45,7 % (depuis Tintagel) |
| Anneau / Silchester, depuis la gauche | 75,8 % | — | 79,7 % |
| Garde / lame sous la garde | 0,27 | 0,37 | — |
| Garde / (pommeau → croisement) | 0,92 | 1,61 | — |

- **Orientation.** La garde peinte a l'orientation de la garde d'E1 (1° d'écart), pas celle du chemin royal (12° d'écart). La lame peinte a aussi, à 2,5° près, l'inclinaison de la lame d'E1 sur la carte. Elle est seulement retournée : le pommeau est en haut, alors que Valence est au sud. La rotation de 13° entre E1 et E4 n'est pas peinte.
- **Position.** La garde est à cheval sur l'enluminure 3 (Tintagel) et l'enluminure 4 (Westminster sous la neige). Le croisement tombe presque sur la bordure entre les deux. L'anneau de Silvianus pend au quillon droit, côté Westminster, à 76 % de la longueur (Silchester est à 80 % du chemin royal). Mais une garde symétrique est la forme de toute épée, et un anneau pendu « vers le bout » du quillon droit tomberait dans ±4 points de Silchester environ une fois sur six.
- **Longueur relative.** Les proportions de l'épée peinte ne sont pas celles de la carte : la garde est plus courte, la poignée plus longue.
- **Conclusion.** La planche montre « la garde d'E1, portant l'anneau du sacre, sur les lieux d'E4 ». C'est une illustration du texte d'E4 (« déploya les quillons sur ce chemin royal »), pas un gabarit. FAQ04-169 (pas de calque de l'épée peinte) et FAQ06-289 (placement sans importance) l'interdisent d'ailleurs. Rien n'y relie la garde à l'enluminure 6 (Sub rosa). La FAQ 8 précise que « le sens de la grande épée » qui compte est sa **face**, pas le fait que la garde soit en haut.

---

## 7. Conséquences pour les énigmes 9, 11 et 12

- **E9.** Aucun changement : la croisée garde × royaume reste en forêt de Camors (47,831 N, −3,006), à **411 km** de la Sainte-Chapelle, et Chartres à −0,2 %. Le lien donne même un argument : si la garde d'E7 était un segment, qu'il s'arrête à 336 km (au sol) ou à 355 km (décalque), il n'atteindrait pas le royaume, et la « croisée des chemins, entre la garde et le royaume » n'existerait pas. La garde d'E7 est donc bien la droite prolongée (FAQ04-026), et l'arrivée en Brocéliande, si elle est voulue, n'est qu'un repère de passage. Cela s'accorde avec « à travers les bois ».
- **E11.** Pas d'angle (§ 5). La longueur ne gagne rien non plus : la lecture « au sol » garde l'accord 604,9 / 607,7 (0,3 %) ; la lecture « écran », qui fait marcher la Brocéliande, le casse (−3,1 %).
- **E12, « Tombée par trois fois, elle était revenue là où elle n'avait jamais cessé d'être ».** Le lien donne une lecture complète et cohérente de la phrase :
  - 1re chute (E1) : la garde est forgée sur l'Espagne et le Midi, et la lame traverse Glastonbury (Tor à 1,26 km), l'Avalon de la légende ;
  - 2e chute (E4) : la Dame du Lac la déploie sur le chemin royal ; elle croise alors la lame à 8,5 km de Glastonbury Tor, donc « aux portes d'Avalon » au sens légendaire ;
  - 3e chute (E7) : la même garde, décalquée, est portée de Londres à Paris ; elle traverse Brocéliande, et son bout tombe peut-être au Val sans Retour ;
  - retour (E11) : depuis Saint-Palais, sur la lame à 56 km du croisement d'origine, une traversée de la longueur (au sol) de la garde d'E1 mène à la tour d'Avalon.

  C'est un fil narratif, déjà proposé par A56 (lecture b1, 40 %). Il ne produit aucun point, aucune distance et aucun angle nouveaux, et il ne dit rien de la clairière. La FAQ 8 situe d'ailleurs le rôle de l'épée « retournée » **après** son retour, « à toute fin du jeu » : c'est-à-dire dans l'énigme 12 (A55), pas dans la géométrie des poses.

---

## 8. Conclusion

- **Ce qui est nouveau et mesuré.** Le chemin royal décalqué sur l'écran depuis la Sainte-Chapelle finit à 0,95 km de Trécesson et 2,65 km du Miroir aux fées (Val sans Retour). Porté à l'écran sur la droite d'E7, il finit à 0,7 km du Miroir aux fées. Porté avec sa longueur au sol, il s'arrête à la lisière est (7 km des sites). Le hasard d'une telle arrivée est d'environ 4 à 9 % : c'est une **confirmation moyenne du décalque d'A54**, pas une preuve. Elle bute contre « s'achève à l'Orient », contre la correction « à travers les bois » de la FAQ 8, et contre la confirmation « au sol » de la garde d'E1 en E11.
- **Ce qui ne sort pas.** Ni quatrième pose, ni angle de 65° ou 67,4° : les 57 valeurs testées font exactement le score du hasard (10,8 % à ±0,25°), et l'auteur ferme cette voie. Aucun centre, aucune rotation ni homothétie régulière. La garde peinte a l'orientation d'E1 et ne sert pas de gabarit.
- **Chiffres à retenir.** Lien A54 (E7 parallèle à E4) : **≈ 70 %** (au lieu de 65 %). « Garde d'E7 finissant au Val sans Retour » : **≈ 25 %**, sans conséquence sur la chaîne. « Taille conservée » : une seule des deux lectures (sol pour E11, écran pour E7) peut être vraie, celle du sol étant la plus probable. Aucun pourcentage de la chaîne finale ne change.

L'utilisateur avait raison sur un point : la longueur, prise à l'écran, donne bien plus qu'une « curiosité » (0,7 à 2,7 km du Val sans Retour, contre 7 km dans A54). Elle ne donne pourtant rien pour E9, E11 ou E12 au-delà du récit.

---

## 9. Ce qu'il faudrait changer dans 00

Numéros de ligne de `00_SOLUTION_FINALE.md` sur `main` (commit 95905d8). Rien n'a été modifié ici.

1. **§ V.4, point 1 (l. 842).** Remplacer « lien retenu, environ 65 % (A54) » par « environ 70 % (A54, A59) ». Ajouter à la fin du point : « Décalqué sur l'écran depuis la Sainte-Chapelle (Westminster posé sur la Sainte-Chapelle), le chemin royal finit à 0,95 km du château de Trécesson et 2,6 km du Val sans Retour (Miroir aux fées) ; porté avec sa longueur au sol (336,4 km), il s'arrête à la lisière est de Brocéliande, à 7 km des sites. Une telle arrivée se produit par hasard dans 4 à 9 % des cas ; elle s'accorde mal avec « s'achève à l'Orient » et avec la correction « à travers les bois » (FAQ 8) : confirmation moyenne du décalque, sans conséquence pour la suite. Aucune règle des quatre poses (E1, E4, E7, E11) ne donne l'angle de l'énigme 11 au-dessus du hasard (57 valeurs, 10,8 % à ±0,25°) (rapport A59). »
2. **Énigme 4, « Ce qu'on garde », puce « Les quillons gardent leur taille » (l. 268).** Ajouter : « Attention, cette égalité vaut pour les longueurs au sol. Si l'on conserve plutôt la taille à l'écran (un calque sur une impression MyMaps), la garde d'E1 portée depuis Saint-Palais s'arrête à 18,8 km de la tour, mais le chemin royal décalqué en E7 finit au Val sans Retour. Les deux lectures s'excluent : la première, au sol, est la plus naturelle (rapport A59). »
3. **Énigme 4, première puce (direction du chemin royal).** Ajouter : « Décalqué jusqu'à la Sainte-Chapelle, son bout ouest (Tintagel) tombe à 1 km de Trécesson et 2,6 km du Val sans Retour, en Brocéliande (rapport A59, environ 25 % que ce soit voulu). »
4. **Énigme 4, « Le résultat » (l. 258).** Après « l'anneau suspendu à la garde peinte », ajouter : « La garde peinte a l'orientation de celle de l'énigme 1 (pente de 4°, contre 3° sur la carte et 16° pour le chemin royal) : l'image illustre le texte, elle ne sert pas de gabarit (FAQ04-169, 06-289 ; rapport A59). »
5. **Énigme 7, « Le résultat » (l. 406).** Après « c'est un argument pour Rennes contre Dol (rapport A54) », ajouter : « Le chemin royal décalqué avec sa longueur d'écran finit au Val sans Retour (2,6 km du Miroir aux fées) : peut-être les « bois » du texte. La droite continue toutefois jusqu'à Lorient et jusqu'à la croisée de l'énigme 9 (411 km de la Sainte-Chapelle), qu'une garde arrêtée dans les bois n'atteindrait pas (rapport A59). »
6. **Énigme 11, « Une confirmation par l'épée » (l. 629).** Ajouter à la fin : « La lecture « la garde revient » a aussi une image : ses croisements avec la lame sont à 376 km de Valence (E1), 1 302 km (E4), 962 km (E7), puis Saint-Palais à 432 km, soit à 56 km du croisement d'origine (rapport A59). »
7. **Énigme 11, « Ce qui manque » (l. 631).** Dans la liste des essais, remplacer « « trois chutes » de l'épée » par « « trois chutes » et quatrième pose de la garde ». Ajouter A59 à la liste des rapports.
8. **§ V.3, première puce (l. 827).** Ajouter : « Décalquée, sa longueur fait finir la nouvelle garde au Val sans Retour, sans autre usage (A59). »
9. **§ V.4, point 3 (« Tombée par trois fois »).** Ajouter : « Un test propre aux caps de la carte (19 règles, dont la « demi-rotation » qui donne 67,2 à 67,9°) reste au niveau du hasard (A59). »
10. **Ne pas faire.** Ne pas additionner les deux « tailles conservées » (E1 = E11 au sol ; E4 = E7 à l'écran) dans les arguments : elles s'excluent. Ne présenter ni la demi-rotation ni le produit 5 × 13° comme une règle de l'angle.
