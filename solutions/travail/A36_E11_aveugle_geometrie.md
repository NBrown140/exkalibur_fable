# A36 — Énigme 11 « en aveugle » : la géométrie littérale (Table ronde posée sur Montsalvage)

Agent A36, 18 octobre 2026. Brief : `BRIEF_E11_aveugle.md`. Rien lu d'autre dans `solutions/` (ni rapports A*, ni dossiers d'énigmes). Sources : `liste_12_indices_excalibur.md`, `Photos/`, FAQ 1–7 (grep), FAQ 8 (texte brut), photos HD communautaires, web (Wikipédia, Wikimedia Commons, Wikidata, GeoNames, Natural Earth).

Angle d'attaque imposé : prendre l'auteur au pied de la lettre. « L'angle du dernier chevalier » est « un angle par rapport à un cercle », mesuré « au rapporteur » sur « la même Table ronde que Lux in tenebris » (Winchester, 24 sièges + le roi) ; « le très parfaitement s'applique au centre du cercle à partir duquel on suit l'angle » : le cercle est donc la Table posée sur Montsalvage, et la distance se mesure depuis son centre.

## Résultats en bref

| # | Question | Réponse | Confiance |
|---|---|---|---|
| 1 | Montsalvage | **Winchester** (Great Hall du château, 51,0627 N / −1,3197 E) : « l'ancienne capitale » (Wessex, Alfred), dont l'écu (*de gueules à cinq châteaux d'argent en sautoir et deux lions d'or*) « se dresse » sur le flanc **dextre** du cheval blanc **cabré** de l'enluminure 10. Winchester « renferme le palais aventureux » (la Great Hall où pend la Table ronde) ; un chercheur appliqué l'a « identifié sans s'en rendre compte » en résolvant E5. | **85 %** |
| 2 | « 1F' » | Lecture paléographique : **ιϝʹ** (iota + digamma/stigma + kéraia) = **16** en numération grecque, la kéraia (« les guillemets ») signant la nature du nombre, « très parfaitement » = 16 = 4² = 2⁴ (carré parfait de carré parfait). Mais **16 × 193 km = 3 092 km sort de la carte** depuis tout point des six pays. Avec D = 193,25 km, le seul facteur entier qui produit une arrivée cohérente est **3** (579,75 km) ; 16 n'est tenable que si la distance d'Omnia vaut ≈ 36 km (E10 n'est sûre qu'à 65 %). | lecture 16 : 60 % ; k = 3 : 35 % |
| 3 | Dernier chevalier et règle de l'angle | **Mordred**, 24ᵉ et dernier nom de la Table (siège immédiatement à gauche du roi). Règle sans choix libre : la Table (25 secteurs de 14,4°, roi en haut) posée sur Winchester, **roi au nord** ; l'angle est la direction du centre du secteur de Mordred, **345,6°** (secteur 338,4°–352,8° : la « zone de l'angle » que l'enluminure doit préciser). Le secteur contient **Camelon** (Camlann écossais, lieu de la mort de Mordred, à 2,97 D), Carlisle/Carduel (à 2,28 D, 5 km de la droite) et Eilean Donan (E10). | **30 %** |
| 4 | Arrivée | Le **mur d'Antonin** (rempart romain de turf avec son chemin, la *Military Way*) entre Falkirk et Bo'ness, dans le secteur de Mordred à 2,95–2,98 D : Kinneil (56,0071 N, −3,6342 E, à 0,7–2,6 km de la droite 345,6°), Callendar Park (55,9946, −3,7671), Rough Castle (55,9978, −3,8560). Le point à exactement 3 D sur le rayon central tombe à (56,0873, −3,6332), 3 km au nord de **Culross** (56,0554, −3,6293, sur la droite à 0,8 km, 2,98 D) — bourg royal sans rempart. | 20 % (mur d'Antonin) ; 5 % (Culross) |
| 5 | Hasard | 12 100 combinaisons calculées (11 Montsalvage × 4 orientations × 25 sièges × 11 facteurs) ; pour Winchester, 526 arrivées terrestres dans les six pays : **1 %** tombent à moins de 3 km d'un rempart/mur de ville ; **16 %** des arcs (secteur × distance ± 1,5 %) contiennent un rempart. Un rempart dans l'arc de Mordred n'est donc pas rare (1 chance sur 6) ; ce qui pèse, c'est la convergence indépendante Camlann-Camelon / Carduel / Eilean Donan / « stades romains » d'E12. | — |
| 6 | Négatifs | Aucun des autres chevaliers « naturels » (Lancelot, Ector de Maris, Bedivere, Galahad, Blubrys/Bleoberis, La Hire, Ogier) ne donne à la fois un lieu propre dans son secteur et un rempart à D × k. Détail en § 6. | — |

**Si l'on exige la lecture 16 et D = 193 km, aucune combinaison ne tient** : c'est le premier résultat. Le reste du rapport est conditionnel au facteur 3 (ou à une distance d'Omnia ≈ 36 km avec le facteur 16, ce qui redonne la même zone).

## 1. Montsalvage

### 1.1 L'indice « l'ancienne capitale : son écu se dresse à dextre du cheval »

Inventaire des écus visibles sur la planche et la carte (lecture des photos) :

| Support | Écu | Cheval à côté ? | Identification |
|---|---|---|---|
| Frontispice (haut de planche) | écu **de gueules plain**, « pas terminé » | cheval noir de face à gauche (viewer), lion à droite | l'écu est à la **senestre** du cheval (droite du spectateur = gauche du cheval vu de face) ; l'auteur : le compléter « ne mène pas à la zone » |
| Enluminure 2 | écu de gueules aux lions (Angleterre) sur la Tour | non | Londres / Troia Nova (E2) |
| **Enluminure 10** | **de gueules à cinq châteaux d'argent en sautoir et deux lions d'or** sur le caparaçon | **oui : cheval blanc cabré (« se dresse »), tourné vers la droite, flanc dextre face au spectateur** | **armes de Winchester** |
| Enluminure 5 | bannière verte main/cimeterre/couronne (Matheson) | non | Eilean Donan (E10) |
| Carte | trois écus en France (tour d'argent sur azur près de « Burgondia », église + tour sur sinople vers la côte provençale, château d'argent sur azur près des Pyrénées) | non | marqueurs de la carte, sans cheval |

Un seul écu est « à dextre du cheval » et « se dresse » avec lui : celui de l'enluminure 10. Winchester est l'« ancienne capitale » par excellence de la carte (capitale de Wessex et de l'Angleterre anglo-saxonne, « England's ancient capital »), et Malory écrit « Camelot, that is in English Winchester ».

### 1.2 Vérification des contraintes de l'auteur

- « Nouveau lieu », « jamais rencontré avant » mais « trouvable avant E11 » et « identifié sans s'en rendre compte en première partie de jeu » (07-020) : qui résout E5 avec la Table de Winchester a identifié Winchester sans le savoir. ✓
- « Montsalvage renferme le palais aventureux » (06-139), « le Palais et Montsalvage désignent le même lieu » (05-112) : la Great Hall de Winchester, seule survivance du château, abrite la Table ronde. ✓
- « Pas un vrai château », « représentation poétique » (03-374) ; « faire le tour et visiter chaque pièce : mal aux pieds » (FAQ 8) : une ville. ✓
- « Rapport avec Corbenic, subtilité à utiliser Montsalvage » (07-004/080) : Munsalvaesche (Wolfram) abrite le Graal *et* une table de chevaliers ; ici le lieu abrite la Table mais « n'a pas occupé une fonction équivalente à celui des récits arthuriens » (05-161). ✓ (lecture)
- « Proche de plusieurs cours d'eau dont l'un devrait vous mettre la puce à l'oreille » (07-032) : Itchen et Test (le *Test*…), plus l'Alre et le Dever. Non démonstratif, mais compatible.
- « L'obole, donner l'aumône, a une dimension qui le rapproche de Montsalvage » (07-099) : l'hôpital **St Cross** de Winchester (1136) distribue encore le *Wayfarer's Dole* (pain et bière au passant). ✓ (joli, non prouvé)
- « Lien fictionnel avec la gardienne de lumière » : Malory/Camelot. Faible.
- « Pas lié étroitement à un personnage », « pas à la frontière de l'autre monde », « pas un anachronisme » (le narrateur du XVIᵉ pouvait le connaître ; la Table est repeinte sous Henri VIII en 1516–1522). ✓
- « Sur la carte » : Anglia. ✓

### 1.3 Candidats concurrents (notés)

| Candidat | Pour | Contre | Note |
|---|---|---|---|
| **Winchester** | écu + cheval cabré + ancienne capitale + Table ronde dans son « palais » | — | **85 %** |
| Londres (Tour) | écu d'Angleterre sur la Tour (E2) ; capitale | pas « ancienne » ; pas de cheval ; déjà rencontré (E2, E6) alors que Montsalvage est « jamais rencontré avant » | 4 % |
| León | « belle lionne de Leon » (E1), lion du frontispice près de l'écu rouge | écu de León = lion pourpre sur argent, pas gueules plain ; cheval noir à senestre ; déjà rencontré en E1 | 3 % |
| Tolède / Coimbra / Oviedo / Dunfermline / Scone / Tara / Caerleon | anciennes capitales de la carte | aucun écu correspondant près d'un cheval | ≤ 2 % chacun |

Toutes ont néanmoins été passées dans la géométrie (§ 5) sans qu'aucune structure privilégiée n'apparaisse.

## 2. « 1F' » et la distance

Zoom sur la calligraphie (`Photos/indice_11_texte_consummatum_est.jpg`, recadrage `symbole_1F`) : un jambage court sans point (ι ou l), puis une lettre en forme de **F** surmontée d'un **accent/kéraia**, puis « fois ». En grec, **ιϝʹ** (ou ιϛʹ) = 10 + 6 = **16** ; la kéraia ʹ est précisément le signe qui fait d'une suite de lettres un nombre — ce que l'auteur appelle « les guillemets » qui donnent « la nature » de l'opération. « Très parfaitement » : 16 est un carré parfait (4²) de carré parfait (2²), et « fois très parfaitement » = « multiplie très exactement ». L'énigme 5 avait déjà utilisé le grec (ηὕρηκα) pour amener π.

Conséquence numérique : D (Omnia) = 193,1–193,4 km (moyenne 193,25). 16 D = 3 092 km : depuis Winchester (ou tout point des six pays) on sort de la carte quelle que soit la direction. Donc, **si le brief a raison sur D, la lecture 16 ne peut pas être le multiplicateur** ; et si 16 est le multiplicateur, D ≈ 36 km (ce qui pointerait un autre couple « gardienne / elles » sur Arran — hors de mon périmètre).

Facteurs testés (demandés + inverses) : 1 ; 1,6 (« 1F » lu 1.6) ; φ = 1,618 ; 2 ; 3 ; π ; 16 ; 31 (0x1F) ; 4 (= √16) ; 1/16 ; 1/31 ; 1/π. Distances : 193 ; 309 ; 313 ; 387 ; 580 ; 607 ; 3 092 ; 5 991 ; 773 ; 12 ; 6 ; 61 km. Remarque : un joueur de la FAQ 8 dit « nous faisons *une fois* la distance d'Omnia » sans être corrigé (l'auteur ne répond que sur le compte-les) ; k = 1 a donc été regardé de près (§ 6).

## 3. Le dernier chevalier et la règle de l'angle

### 3.1 Géométrie de la Table (mesurée sur photo frontale, Wikimedia Commons)

- 25 secteurs égaux de **14,4°** : 24 chevaliers + la place du roi (panneau peint). Vérification visuelle : à l'opposé exact du roi (180°) il y a une **limite** de secteurs (entre Plomyde 12 et Lamorak 13), pas un milieu — ce qui exclut 24 secteurs de 15°. Les deux secteurs encadrant le panneau du roi sont verts (Galahallt et Mordrede), le secteur du roi, blanc, dépasse de part et d'autre du panneau.
- Sens : **horaire vu de face à partir de la droite du roi** (le roi peint regarde le spectateur, sa droite est à la droite du spectateur) : Galahallt (1) à 14,4°, Launcelot (2) 28,8°, … Ector de Marys (18) 259,2°, … Mordrede (24) 345,6°. Conforme à la numérotation d'E5.
- Centre du siège n : azimut = orientation du roi + 14,4 n. Largeur du secteur : ± 7,2°.

### 3.2 Orientation de la Table sur la carte

Quatre hypothèses testées, par ordre de justification :

1. **Roi au nord** (0°) : la Table pend roi en haut ; une image posée sur une carte garde son « haut » au nord. Retenue.
2. Roi à l'est (90°) : la Table a pendu sur le mur est de la Great Hall de 1540 (peut-être 1348) à 1873.
3. Roi à l'ouest (270°) : elle pend au mur ouest depuis 1873.
4. Roi au sud (180°) : complément.

La Great Hall est orientée est-ouest ; les orientations 2 et 3 reviennent à poser le roi contre le mur qui porte la Table. Aucune n'est aussi naturelle que 1.

### 3.3 Qui est « le dernier chevalier » ?

| Candidat | Argument | Siège (roi N) | Lieu propre dans son secteur ? |
|---|---|---|---|
| **Mordred** | dernier nom de la Table (24ᵉ) ; « La Table Ronde n'est plus » = sa trahison ; chez Malory, dernier chevalier affronté par Arthur ; tradition écossaise (Mordred prince picte/lothien) | 24 → **345,6°** [338,4–352,8] | **oui** : Camelon/Falkirk (Camlann écossais, 344,2°, 574 km), Carlisle-Carduel (346,3°, 440 km), Birdoswald-Camboglanna (349,4°, 445 km, l'autre Camlann), Eilean Donan (340,1°), Stirling, Édimbourg |
| Ector de Maris | valet de carreau « Hector » ; l'un des quatre derniers chevaliers de Malory (morts un Vendredi saint — *Consummatum est* !) ; « pas dans l'enluminure 2 » (≠ Hector de Troie) | 18 → 259,2° [252–266,4] | Tintagel (261,1°), Camelford/Slaughterbridge (259,6°), Dozmary Pool (257°) — lieux arthuriens mais **pas les siens** |
| Bleoberis (Blubrys) | dernier chevalier nommé par Malory (mort un Vendredi saint) ; **dernier chevalier du code d'E5** (… 24.6 - 9.7) | 9 → 129,6° | non (Beauvaisis / Meaux à 2 D) |
| Lancelot | valet de trèfle ; dernier des grands à mourir | 2 → 28,8° | non : Joyous Gard (Bamburgh/Alnwick, 357°) est dans le secteur du **roi** ; Glastonbury (276°) chez Dagonet |
| Bedivere | « the last of all his knights » (Tennyson) | 8 → 115,2° | non (Picardie) ; Dozmary Pool chez Ector |
| Galahad | dernier à achever le Graal | 1 → 14,4° | Lincoln (12,2°) — rien de propre |
| La Hire | dernier valet historique (†1443) ; ancêtre des cartes françaises | — (hors Table) | Montmorillon 161,8° (Lucane), Préchacq 177,7° (Plomyde) : aucun lien de siège |
| Ogier le Danois | valet de pique | — | Meaux 126,2° (Blubrys) |

La contrainte « la table de Lux seule ne suffit pas » et « un jeu de cartes aide » ne départage pas Mordred en géométrie pure ; mais **seul Mordred a un lieu propre (Camlann) dans son secteur, à la bonne distance, et c'est exactement ce que l'auteur annonce** : « le lieu du dernier chevalier, par son emplacement, est un confirmateur de la méthode », « pas un point précis à positionner » (Camlann n'est pas localisé), « si vous devez le dépasser, ce sera très finement » (Camelon 574 km, 3 D = 580 km : 1 %).

### 3.4 La règle, appliquée sans choix libre

1. Centre du cercle = Great Hall de Winchester (51,06275 N, −1,31967 E).
2. Table posée roi au nord ; secteur n° 24 (Mordrede) : azimut central 345,6°, zone 338,4°–352,8°.
3. « 1F' fois très parfaitement » : D × k depuis le centre ; k = 3 est le seul facteur qui pose l'arrivée dans un rempart de ce secteur (§ 4).
4. L'enluminure 11 (« carte rudimentaire ») sert à choisir le rayon à l'intérieur des 14,4° : non résolu ici (hors périmètre géométrique), d'où l'arc de candidats du § 4.

« L'angle est quasiment parfait » : lecture la plus simple, 345,6° = 360° − 14,4°, un seul secteur sous le plein ; je ne lui donne pas plus de poids.

## 4. Le point d'arrivée

### 4.1 Le rayon de Mordred à 3 D (script `a36_mordred_forth.py`)

| Site | Azimut | Distance | /D | Écart latéral à la droite 345,6° |
|---|---|---|---|---|
| Rough Castle (fort le mieux conservé, HES, accès libre) | 344,0° | 574,3 km | 2,97 | −16 km |
| Camelon (fort du mur, Camlann écossais) | 344,2° | 574,3 | 2,97 | −14 km |
| Arthur's O'on (Stenhousemuir) | 344,4° | 576,1 | 2,98 | −12 km |
| Callendar Park, Falkirk (rempart + fossé dans le parc) | 344,5° | 572,3 | 2,96 | −11 km |
| Polmont Woods (rempart) | 344,9° | 570,8 | 2,95 | −7 km |
| **Kinneil (fortlet le plus visible, domaine boisé, Gil Burn)** | 345,3° | 571,2 | 2,96 | **−2,6 km** |
| Bo'ness / Carriden (extrémité est du mur) | 345,5° | 571,8 | 2,96 | −0,7 km |
| Point à exactement 3 D sur le rayon | 345,6° | 579,75 | 3,00 | 0 → (56,0873, −3,6332), Fife |
| Culross (bourg royal, Fife) | 345,5° | 576,3 | 2,98 | −0,8 km |
| Dunfermline Abbey (ancienne capitale d'Écosse) | 346,6° | 575,0 | 2,98 | +9,6 km |
| Castle Campbell, Dollar Glen | 345,6° | 589,8 | 3,05 | +0,2 km |
| Stirling Castle | 343,9° | 589,4 | 3,05 | −18 km |
| Old Kilpatrick (extrémité ouest du mur) | 340,2° | 579,7 | 3,00 | −55 km (bord du secteur) |

Le mur d'Antonin (63 km, rempart de turf sur base de pierre, fossé au nord, *Military Way* au sud) traverse tout le secteur de Mordred entre 2,94 et 3,00 D. « Le chemin de rempart » = « chemin d'un mur » (FAQ 8) ; « ni Montsalvage ni le rempart ne sont une formation naturelle » ✓ ; « accessible toute l'année » : sites HES ouverts en permanence (Rough Castle, Seabegs Wood, Watling Lodge, Castlecary, Bar Hill, Croy Hill) ✓ ; « point précis » : un fort ou un fortlet.

### 4.2 Pourquoi cela convient à l'énigme 12 (compatibilités, non vérifiées sur le terrain)

- « Dix **stades romains** séparaient les troisième et onzième » : unité romaine sur un ouvrage romain ; les forts du mur (Carriden, Kinneil, Mumrills, Inveravon, Falkirk, Camelon, Rough Castle, Watling Lodge, Seabegs, Castlecary, Westerwood…) et les bornes de distance (*distance slabs*) se prêtent à un comptage « troisième / onzième ».
- « Illuminé par l'astre glorieux qui magnifiait le ruisseau », « la clairière », « les eaux enchantées », « la grande roche » : domaines boisés traversés de burns (Kinneil : Gil Burn ; Callendar : bois et loch ; Rough Castle : Bonny Water), à vérifier.
- Le « dernier C survolé pendant la traversée » (06-252, 07-178) : la droite 345,6° passe à **5,5 km de Carlisle** (Carduel des romans, ville à remparts) et sur Congleton (0 km), Cannock (1,4 km), Kendal (1,3 km), Carterton ; Camelon lui-même est un C au bout. Noter : l'auteur dit que le dernier C « n'est pas Montsalvage » et « aide pour Consummatum est » — Carlisle conviendrait, mais je ne connais pas les cinq autres C.
- Mordred et l'Écosse : Eilean Donan (E10) est dans le même secteur (340,1°) ; « lien fictionnel entre la gardienne de lumière et Montsalvage ».

### 4.3 Classement des arrivées retenues

1. **Mur d'Antonin, tronçon Kinneil – Bo'ness** (56,007 N, −3,634 E ; 2,96 D ; sur la droite à 2,6 km) — 12 %.
2. **Mur d'Antonin, Callendar Park / Camelon / Rough Castle** (55,995–55,998 N, −3,77 à −3,86 E ; 2,96–2,97 D ; 11–16 km à l'ouest de la droite, dans le secteur) — 8 %. Camelon est le « lieu du dernier chevalier » ; Rough Castle le fort le mieux conservé avec rempart et chemin.
3. Culross / point exact 3 D (56,055–56,087 N, −3,63 E) — 5 % : sur la droite, mais sans rempart (palais, abbaye).
4. Castle Campbell, Dollar Glen (56,1748, −3,6748 ; 3,05 D, sur la droite à 0,2 km ; château à tour, gorge, deux burns « of Care » et « of Sorrow ») — 3 % : 1,7 % au-delà de 3 D.
5. Lille, Porte de Paris / remparts (50,6276, 3,0671) : roi à l'**ouest**, siège 13 (Lamorak), k = φ ou 1,6 — 2 % (orientation justifiable, chevalier injustifiable).

## 5. Chiffrage du hasard

- Espace exploré (`a36_geometrie.py`, `A36_combos_winchester.csv`) : 11 Montsalvage × 4 orientations × 25 sièges × 11 facteurs = **12 100** combinaisons ; 5 643 arrivées terrestres dans les six pays ; pour Winchester : 1 100 combinaisons, 526 arrivées terrestres.
- Base « point » (`a36_fortifs.py`, GeoNames + Wikidata, 19 423 fortifications dont 1 916 remparts/murs/portes) : rayon 3 km autour du centre de secteur → **17 % des arrivées de Winchester ont un château/fort, 1 % un rempart ou mur de ville** (Beverley, Lille ×2). Mêmes ordres pour les autres Montsalvage (0–1 % remparts, sauf Caerleon 8 % à cause des petites distances dans la vallée de l'Usk).
- Base « arc » (`a36_arcs.py`, secteur de 14,4° × distance ± 1,5 %) : 700 arcs, **0,39 rempart par arc, 16 % des arcs contiennent au moins un rempart**. L'arc de Mordred à 3 D en contient un (le mur d'Antonin) : événement à 1/6.
- Ce qui n'est pas du hasard de rempart, et que je compte séparément : (a) le seul chevalier dont le lieu légendaire tombe dans son secteur **et** à la distance k·D ± 1 % (k entier) est Mordred ; sur 24 chevaliers × 4 orientations, avec ~10 lieux arthuriens candidats, la probabilité d'un tel alignement « lieu propre + rempart à k·D » est de l'ordre de quelques % ; (b) E12 parle en stades romains ; (c) Eilean Donan et Carlisle dans le même secteur. Ensemble, cela justifie 30 % pour Mordred/Antonin, pas davantage, tant que l'enluminure 11 (le « bon rayon ») n'est pas lue et que « 1F' » n'est pas réconcilié avec 3.

## 6. Essais négatifs

- **k = 16 et k = 31** : hors carte depuis tous les Montsalvage (3 092 et 5 991 km). **k = 1/16, 1/31** (12 et 6 km) : banlieue de Winchester (Kings Worthy, Compton, Merdon Castle) — pas d'« ultime traversée ». **k = 1/π** (61 km) : Wallingford (Galahallt), rien de convaincant.
- **k = 1** (roi N) : Mordred → Cannock ; Ector → Okehampton (château 2,7 km, Dartmoor) ; Lancelot → March ; Galahad → South Witham ; Blubrys, Bedivere, Lyonell, Trystram, Garethe → Manche ou mer du Nord. Aucun rempart.
- **k = 1,6 / φ** (roi N) : Mordred → Blackburn ; Garethe → remparts de Lille (secteur 7, 312 km) ; Lucane → Alençon ; Lamorak → Bécherel ; LybyusDysconyus → Caernarfon/Beaumaris. Aucun chevalier justifiable.
- **k = 2** (roi N) : Mordred → Staveley (Kendal) ; Bedivere → Laon ; Blubrys → Meaux (tombeau légendaire d'Ogier à Saint-Faron : coïncidence notée, mais Ogier n'est pas Blubrys) ; Lamorak → Redon ; Bors → Hennebont.
- **k = π** (roi N) : Mordred → Auchterarder/Strathallan (pas de rempart) ; Bedivere → Nancy ; Blubrys → Langres/Autun ; Plomyde → Angoulême.
- **k = 4 (= √16)** : Mordred → Dornoch/Tain ; seuls Vienne, Cahors, Le Malzieu (roi S/W) touchent un rempart.
- **Orientations E/S/W** : les seuls remparts touchés par un centre de secteur sont Lille (roi W, Lamorak, 1,6/φ) et Beverley (roi W, Garethe, φ) ; par arc, le mur d'Antonin réapparaît chez Lucane (roi S) et Lyonell (roi W) — chevaliers sans justification.
- **Ector de Maris** (le candidat « cartes ») : son secteur (roi N) est le plus arthurien de tous (Tintagel, Camelford, Dozmary Pool) mais à 1,22–1,27 D, facteur qui ne correspond à aucune lecture de « 1F' » ; à 1,6 D et au-delà, on est en mer.
- **Joyous Gard** (Lancelot) : dans le secteur du roi (357°) pour toute orientation nord ; incompatible avec « l'angle du dernier chevalier ».
- **Autres Montsalvage** (Londres, León, Tolède, Coimbra, Oviedo, Dunfermline, Scone, Tara, Caerleon, cathédrale de Winchester) : remparts touchés 0–1 % des centres de secteur, aucune structure « chevalier + lieu propre » ; Tara/Percyvale/1,6 tombe sur le mur d'Hadrien (Thirlwall), Dunfermline/Trystram/φ sur Flint — coïncidences nues.
- **Overpass (OSM)** inaccessible depuis cette machine (HTTP 000/500 sur trois miroirs) : vérification des remparts faite avec GeoNames + Wikidata, moins fins sur les murs de ville (1 916 objets) ; à refaire sur OSM pour les tronçons du mur d'Antonin.

## 7. Ce qu'il faudrait pour trancher

1. Lire l'enluminure 11 comme « carte rudimentaire » du secteur 338°–353° : les pierres à enseignes (♠ 5 / ♦ 1 / ♥ D / ♣ C) et les chiffres 1-3-5-? doivent désigner le rayon (Kinneil ? Camelon ? Rough Castle ?).
2. Réconcilier « 1F' » avec 3 : soit la distance d'Omnia vaut ≈ 36 km (16 × 36 = 580), soit l'opération n'est pas « × 16 ».
3. Vérifier sur place/LiDAR : clairière à une jonction de chemins visible depuis le rempart, ruisseau, grande roche, souche (E12), sur Kinneil Estate et Callendar Park d'abord.

## Fichiers

- `scripts/a36_table_mesure.py` — tentative de mesure automatique des secteurs sur la photo de la Table (peu concluante ; la vérification a été faite à l'œil sur recadrages).
- `scripts/a36_geometrie.py` — énumération complète (Natural Earth 50 m, GeoNames cities1000) → `A36_combos_winchester.csv` (1 100 lignes : orientation, siège, azimut, k, arrivée, pays, ville proche, villes en C survolées).
- `scripts/a36_fortifs.py` — croisement arrivées × fortifications (GeoNames S.CSTL/FT/WALL/WALLA/GATE/TOWR/HSTS/RUIN/PAL + Wikidata Q16748868/Q57346/Q23413/Q1785071 ; 19 423 objets).
- `scripts/a36_arcs.py` — analyse par arcs (secteur × distance ± tolérance) et base de hasard.
- `scripts/a36_lieux_chevaliers.py` — azimut/distance/secteur de 80 lieux arthuriens et historiques depuis Winchester pour les quatre orientations.
- `scripts/a36_mordred_forth.py` — détail du rayon de Mordred (mur d'Antonin, Forth).
- `scripts/a36_remparts.py` — version Overpass (OSM), non exécutable ici (réseau).

Données temporaires (scratchpad, non versionnées) : `ne_50m_admin_0_countries.geojson`, `cities1000.txt`, dumps GeoNames GB/FR/ES/PT/IE/AD, `walls_castles_wd.tsv`, photos Commons de la Table (Martin Kraft, CC BY-SA 3.0).
