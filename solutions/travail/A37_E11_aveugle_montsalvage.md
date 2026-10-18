# A37 — Énigme 11 « à l'aveugle » : Montsalvage d'abord, par les contraintes de l'auteur

Agent A37, 18 octobre 2026. Sources lues : `BRIEF_E11_aveugle.md`, `liste_12_indices_excalibur.md`, les photos du dossier `Photos/`, les photos HD communautaires (`planche_q*`, `carte_*`, `e11*`, `sch_*`), la transcription des FAQ 1-7 (grep), la FAQ 8, le web (Wikidata/SPARQL pour les fortifications, Wikimedia Commons pour la photo de la Table de Winchester, pages de référence). Aucun autre fichier de `solutions/` ni rapport `A*` n'a été lu. Overpass (OSM) étant injoignable depuis cette session, les recherches de remparts ont été faites sur Wikidata (châteaux, murs de ville, fortifications).

Scripts : `scripts/a37_table_angles.py` (mesure des secteurs de la Table de Winchester sur la photo Commons), `scripts/a37_arrivees.py` (arrivées siège × multiplicateur depuis les candidats Montsalvage), `scripts/a37_inverse.py` (azimut/ratio vers les lieux « dernier chevalier »), `scripts/a37_wikidata_remparts.py` (fortifications à 4 km des arrivées), `scripts/a37_secteur_wikidata.py` (balayage inverse d'un secteur), `scripts/a37_anneaux.py` (recensement par boîtes, abandonné : Wikidata expire sur les grandes boîtes), `scripts/a37_anneau_193.py` (recensement par anneau pour le chiffrage du hasard), `scripts/a37_figure_table.py` → `A37_table_secteur_ector.png`. Lancement : `uv run --with pyproj --with numpy --with pillow python -I <script>`.

## Résultats en bref

| Élément | Réponse | Confiance |
| --- | --- | --- |
| Montsalvage | **Winchester** (Great Hall, qui renferme la Table ronde ; 51,0628 N, −1,3197 E) — « l'ancienne capitale » du Wessex et de l'Angleterre ; son écu (*de gueules à cinq châteaux d'argent en sautoir et deux lions d'or*) est l'écu qui se dresse sur le caparaçon du cheval blanc cabré de l'enluminure 10 ; rivière **Itchen** (« itch » = démangeaison → « la puce à l'oreille ») ; **Wayfarer's Dole** de l'hôpital Saint-Cross (l'aumône rapproche de Montsalvage) ; Camelot chez Malory (lien fictionnel) ; Winchester Castle n'existe plus (« pas un vrai château ») | **80 %** |
| Concurrents | Pampelune (écu rouge vide + chaînes d'or + boule verte = armes de Navarre dispersées sur le frontispice) 10 % ; León (le lion, « belle lionne de Leon ») 4 % ; autres (Olite, Jaca, Caen, Oviedo, Burgos, Dijon…) ≤ 6 % cumulés | |
| « 1F' » et distance | Non identifié. Deux lectures géométriquement productives : **× 1** (« une fois très exactement ») → 193,2 km ; **× φ** (1,618) → 312,6 km. Les lectures 16, 31 (hexadécimal) et π sortent de la carte ou tombent en mer depuis Winchester | × 1 : 45 % ; × φ : 20 % ; autre : 35 % |
| Dernier chevalier | **Hector des Mares (Ector de Maris)** : valet de carreau du jeu français (indice « jeu de cartes »), 18e siège de la Table de Winchester (« même Table que Lux in tenebris »), dernier chevalier de la Table ronde à paraître dans *Le Morte d'Arthur* (il prononce l'éloge final de Lancelot), demi-frère de Lancelot ; « ce n'est pas Hector de Troie » explique « pas dans l'enluminure 2 » (Neuf Preux) et « c'est un mythe ». Alternatives : Lancelot (valet de trèfle, siège 2) 25 % ; Mordred (24e et dernier siège) 15 % | **50 %** |
| Règle de l'angle | L'angle = **le secteur du siège du dernier chevalier sur la Table de Winchester, roi en haut = nord**. Mesure sur la photo : 24 secteurs de 13,87° ± 0,8° (360/26 = 13,85°, la place du roi vaut deux secteurs). Secteur d'Ector : **[249,2° ; 263,1°]**, centre 256,2° (modèle 25 unités : [252,0° ; 266,4°], centre 259,2°). « Le dernier chevalier n'est pas un point précis » = un secteur ; « l'enluminure 11 reprécise le bon rayon » dans ce secteur | 45 % |
| Arrivée (× 1) | **Okehampton Castle** (Devon, lisière nord du Dartmoor), 50,7306 N, −4,0083 E : depuis le Great Hall az = 260,0°, d = 192,7 km = **0,997 × d(E10)** (depuis la cathédrale : 193,1 km = 0,9997). Donjon (« tour ») sur motte, courtines (« mur ») : le « chemin de rempart ». Lieu « des Mares » : lisière des tourbières du nord-Dartmoor (Taw Marsh, Cranmere Pool) | **35 %** |
| Arrivée (× φ) | **St Michael's Mount** (Cornouailles), 50,1165 N, −5,4779 E : az = 251,9°, d = 312,6 km = **1,618 × d(E10)** (0,01 %) ; château-rempart sur une île, Marazion Marsh (« des Mares ») à 1,3 km, l'« obole au passeur » = le bateau de marée ; mais pas de clairière/ruisseau/grande roche crédibles pour E12 et île inaccessible à marée haute l'hiver | 15 % |
| Hasard | Anneau Wikidata à 193,2 km ± 1 % autour de Winchester (1 314 châteaux/murs dans le disque) : 43 objets, dans 9 des 24 secteurs ; à ± 0,3 % : 14 objets dans 5 secteurs (Ector : Okehampton seul ; Degore : Swansea castle + murs ; Brumear, Lybyus, Alynore : mottes galloises). **Un secteur tiré au hasard a ≈ 20 % de chances d'avoir un château à ± 0,3 % du rayon × 1**, ≈ 37 % à ± 1 %. Dans le secteur d'Ector seul (≤ 420 km, 69 fortifications), 12 multiplicateurs × ± 0,3 % font attendre ≈ 5 coïncidences, 3 observées : **la distance seule ne discrimine pas**. Okehampton tient à la conjonction a priori : multiplicateur 1 (lecture la plus simple), secteur d'Ector choisi avant tout calcul, ratio 0,997, château majeur avec donjon et courtines, « des Mares », paysage d'E12 | |

Ce que ce rapport ne fait pas : il ne résout pas « 1F' », ne décode pas la crypto des pierres de l'enluminure 11 (qui doit fixer le rayon dans le secteur) et ne vérifie pas les C survolés (ligne Winchester → Okehampton donnée ci-dessous pour contrôle).

## 1. Montsalvage

### 1.1 Lecture des supports

- **Frontispice** (haut de la planche) : cheval noir de face portant une chaîne d'or au cou ; à sa gauche (droite du spectateur) un écu rouge vide dans un cartouche, « pas terminé » (05-191) ; puis un lion couché tenant une boule verte. L'auteur dit que les trois « ne forment pas un tout » (02-028) et que cheval et lion « auraient pu être intervertis » (07-286) : la position relative n'est donc pas un indice en soi.
- **Enluminure 10** : cavalier couronné sur un **cheval blanc cabré** (« se dresse ») ; le caparaçon porte un écu *de gueules à cinq châteaux d'argent posés en sautoir et deux lions d'or* : ce sont exactement les **armes de la cité de Winchester**. C'est le seul écu de toute la planche posé sur un cheval, et il est à dextre héraldique de la figure (à gauche du spectateur, la tête du cheval étant à droite).
- **Carte** : trois écus en France (tour d'argent sur azur près de « Burgondia » ; église et tour d'argent sur sinople près de la côte provençale ; château d'argent chargé d'un écusson de gueules sur azur au Languedoc, à côté d'une cité fortifiée dessinée). Aucun écu en Angleterre. L'auteur : « vous ne le trouvez pas avec la carte » (FAQ 8) ; les écus de la carte « peuvent être de pires fausses pistes » (03-093). Ils ne sont pas utilisés ici.
- **Lettrine C de Consummatum est** : tour carrée crénelée dominant une courtine crénelée, ciel violet : « représentation poétique et symbolique, pas un vrai château » (03-374).

### 1.2 Tableau des candidats « ancienne capitale »

Notation : ✔ = satisfait, ~ = partiel/douteux, ✘ = contredit, · = indifférent. Colonnes : (A) ancienne capitale d'un royaume/duché/comté sur la carte ; (B) écu reconnaissable « à dextre du cheval » ; (C) « renferme le palais aventureux » / rapport avec Corbenic avec une subtilité ; (D) plusieurs cours d'eau dont un qui « met la puce à l'oreille » ; (E) l'aumône rapproche ; (F) lien fictionnel avec la gardienne de lumière (Eilean Donan) ; (G) mal aux pieds pour faire le tour et visiter chaque pièce ; (H) pas un vrai château, pas lié à une personne ; (I) jamais rencontré avant E11 mais trouvable avant, « transparaît dans tout le parchemin » ; (J) connu d'un narrateur du XVIe s.

| Candidat (capitale de…) | A | B | C | D | E | F | G | H | I | J | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Winchester** (Wessex, Angleterre) | ✔ | ✔ écu de Winchester sur le cheval blanc cabré (enl. 10) | ✔ le Great Hall renferme la Table ronde ; Camelot chez Malory, pas le château du Graal (« subtilité ») | ✔ Itchen (itch) + ses bras et l'Itchen Navigation | ✔ hôpital Saint-Cross, Wayfarer's Dole (pain et bière à qui demande), 1,5 km au sud | ✔ Camelot de Malory ↔ gardienne légendaire ; « lien fictionnel » | ✔ ville, cathédrale la plus longue d'Europe, remparts, Wolvesey | ✔ château disparu sauf le Great Hall ; ville, pas une personne | ✔ la Table ronde (E5) y pend : « un chercheur appliqué a pu l'identifier sans s'en rendre compte » ; la Table « transparaît » (24 chevaliers, E5, E11) | ✔ | **10/10** |
| Pampelune (Navarre) | ✔ | ~ écu rouge vide + chaînes d'or du cheval + émeraude (boule verte) = armes de Navarre dispersées | ✘ aucun palais aventureux | ~ Arga, Elorz, Sadar : rien n'alerte | ~ hôpitaux de pèlerins du Camino | ✘ | ✔ | ✔ | ~ | ✔ | 5,5/10 |
| León (royaume de León) | ✔ | ~ le lion du frontispice | ✘ | ~ Bernesga, Torío | ✔ San Marcos (hôpital de pèlerins) | ✘ | ✔ | ✔ | ✘ « belle lionne de Leon » est dans E1 : déjà rencontré (07-091) | ✔ | 5/10 |
| Olite (cour de Navarre) | ~ | ~ (Navarre) | ~ « Palais royal » | ~ Cidacos (le Cid) | ✘ | ✘ | ✔ palais immense | ✘ c'est un vrai château-palais | ~ | ✔ | 4/10 |
| Burgos (Castille) | ✔ | ~ châteaux d'argent (carte) | ✘ | ~ Arlanzón, Vena | ✔ Camino | ✘ | ✔ | ✔ | ✘ « terres du Cid » E1 | ✔ | 4/10 |
| Jaca (Aragon) | ✔ | ✘ | ~ San Juan de la Peña (calice) à 20 km | ~ Aragón, Gas | ✔ Camino | ✘ | ~ | ✔ | ~ | ✔ | 4/10 |
| Caen (duché de Normandie) | ~ | ~ lion = Guillaume ? (02-156 NRP) | ✘ | ✔ Orne, Odon | ~ | ✘ | ✔ | ✘ château réel | ~ | ✔ | 3,5/10 |
| Oviedo (Asturies) | ✔ | ✘ | ✘ | ~ Nalón, Nora | ✔ Camino primitivo | ✘ | ✔ | ✔ | ✘ « Asturies » E1 | ✔ | 3,5/10 |
| Tolède (Wisigoths/Castille) | ✔ | ✘ | ✘ | ~ Tage | ~ | ✘ | ✔ | ✔ | ~ | ✔ | 3/10 |
| Dijon (Bourgogne) | ✔ | ~ tour sur azur « Burgondia » (carte) | ✘ | ~ Ouche, Suzon | ~ | ✘ | ✔ | ✔ | ~ | ✔ | 3,5/10 |
| Rouen (Normandie) | ✔ | ✘ | ✘ | ~ Seine, Robec, Aubette | ~ | ✘ | ✔ | ✔ | ~ | ✔ | 3/10 |
| Rennes / Nantes (Bretagne) | ✔ | ✘ | ✘ | ~ | ~ | ✘ | ✔ | ✔ | ✘ Rennes est dans E7 | ✔ | 2,5/10 |
| York (Northumbrie) | ✔ | ✘ | ✘ | ~ Ouse, Foss | ~ | ✘ | ✔ | ✔ | ~ | ✔ | 3/10 |
| Tamworth (Mercie) | ✔ | ✘ | ✘ | ~ Tame, Anker | ✘ | ✘ | ~ | ✔ | ~ | ✔ | 2,5/10 |
| Bamburgh (Bernicie) | ✔ | ✘ | ~ Joyeuse Garde (Lancelot) | ✘ | ✘ | ✘ | ✔ | ✘ vrai château | ~ | ✔ | 2,5/10 |
| Dunfermline / Scone / Stirling (Écosse) | ✔ | ✘ | ~ Stirling : « Round Table » du King's Knot | ~ | ✘ | ~ Écosse | ✔ | ~ | ~ | ✔ | 3/10 |
| Dunadd (Dál Riata) | ✔ | ✘ | ✘ | ~ Add | ✘ | ~ | ✘ | ✘ formation naturelle | ~ | ✘ | 1,5/10 |
| Cashel (Munster), Tara (Irlande) | ✔ | ✘ | ✘ | ~ | ✘ | ✘ | ~ | ~ | ~ | ✔ | 2/10 |
| Guimarães / Coimbra (Portugal) | ✔ | ✘ | ✘ | ~ Ave, Vizela / Mondego | ~ | ✘ | ✔ | ~ | ~ | ✔ | 2,5/10 |
| Toulouse (Languedoc), Aix (Provence), Bourges, Poitiers, Laon, Soissons | ✔ | ~ (écus de la carte pour Toulouse/Aix) | ✘ | ~ | ~ | ✘ | ✔ | ✔ | ~ | ✔ | ≤ 3/10 |
| Caernarfon / Machynlleth / Aberffraw (Galles) | ✔ | ✘ | ✘ | ~ | ✘ | ✘ | ~ | ✘ | ~ | ✔ | 2/10 |
| Saragosse (Aragon), Valence (Cid) | ✔ | ✘ | ✘ | ~ | ~ | ✘ | ✔ | ✔ | ✘ Valence est dans E1 | ✔ | 2,5/10 |

Les trois meilleurs : **Winchester**, Pampelune, León.

### 1.3 Pourquoi Winchester, point par point

1. « **Montsalvage, l'ancienne capitale** » : « Winchester, England's ancient capital » est la formule touristique consacrée (capitale du Wessex, puis d'Alfred et de l'Angleterre anglo-saxonne).
2. « **son écu se dresse à dextre du cheval** » : l'écu de la cité de Winchester (gueules, cinq châteaux d'argent en sautoir, deux lions d'or) est posé sur le caparaçon du cheval blanc **cabré** de l'enluminure 10 ; l'écu « se dresse » avec le cheval. C'est l'enluminure associée à Lux in tenebris, dont la Table ronde est celle de Winchester : « dans Consummatum est, c'est la même Table ronde que dans Lux in tenebris, cela devrait d'ailleurs vous aider ».
3. « **Le Palais et Montsalvage désignent le même lieu** » / « **renferme le palais aventureux** » : le Great Hall de Winchester (seul vestige du château) renferme la Table ronde ; Wolvesey est l'ancien « Palace » épiscopal. Le Palais Aventureux de Corbenic est la salle où siègent les chevaliers quand le Graal apparaît : le « palais » qui renferme la Table.
4. « **rapport avec Corbenic, mais une subtilité** » : Winchester est le **Camelot** de Malory, non le château du Graal ; l'auteur a besoin d'un nom de « château du Graal » (Montsalvage, Wolfram/Wagner) distinct de Corbenic parce que le lieu « n'a pas occupé une fonction équivalente à celui des récits arthuriens » (05-161) : Winchester est une cour royale, pas le Graal.
5. « **proche de plusieurs cours d'eau dont l'un devrait vous mettre la puce à l'oreille** » : l'**Itchen** (angl. *itch*, démangeaison), avec ses bras, l'Itchen Navigation et les ruisseaux de la vallée. Le calembour est exactement celui de l'expression.
6. « **donner l'aumône rapproche de Montsalvage** » : l'hôpital Saint-Cross (1132), la plus ancienne institution charitable d'Angleterre, distribue encore le **Wayfarer's Dole** (pain et bière) à qui le demande au porche ; il est à 1,5 km au sud du centre, sur la promenade de l'Itchen.
7. « **lien fictionnel avec la gardienne de lumière** » : E10 fait partir le roi « en barque vers le château de la gardienne » ; Winchester-Camelot est la cour du roi dans la fiction de Malory. (L'auteur précise par ailleurs que la gardienne est « légendaire » et le château réel.)
8. « **mal aux pieds pour en faire le tour et visiter chaque pièce** » : une ville (remparts romains et médiévaux, cathédrale la plus longue d'Europe, Great Hall, Wolvesey, Westgate, College).
9. « **pas un vrai château**, pas lié étroitement à un personnage » : Winchester Castle a disparu ; le lieu est une ville.
10. « **nouveau lieu, jamais rencontré, mais trouvable avant E11 ; un chercheur appliqué a pu l'identifier sans s'en rendre compte en première partie de jeu ; transparaît dans tout le parchemin** » : la Table de Winchester est l'outil d'E5 ; les 24 chevaliers traversent tout le parchemin ; mais la ville elle-même n'est nommée nulle part.
11. « **le narrateur (XVIe) aurait pu le connaître** » : la Table y est peinte en 1516-1522 pour Henri VIII.
12. « **sur la carte** » : Anglia.

Contre-indications : « Montsalvage est-il figuré dans les enluminures ? » : NRP (07-227) ; l'écu de Winchester sur l'enluminure 10 serait une figuration indirecte. « Y a-t-il un lac au pied ? » : NRP. Rien ne contredit.

### 1.4 Pourquoi pas Pampelune ni León

- Pampelune : la combinaison écu rouge vide + chaîne d'or du cheval + boule verte (l'émeraude du centre des chaînes de Navarre) est séduisante, mais l'auteur dit que les trois éléments du frontispice « ne forment pas un tout » (02-028) et que compléter l'écu « ne mène pas à la zone » (07-129). Aucun « palais aventureux », aucune rivière alertante, aucun lien avec la gardienne, aucun écu « sur un cheval ». Elle reste la meilleure lecture de rechange si l'on suppose que le cheval visé est le cheval noir.
- León : la « belle lionne de Leon » est explicitement dans E1, or Montsalvage n'a « jamais été rencontré » (07-091) et le lion « aurait pu être interverti avec le cheval ».

## 2. « 1F' » et la distance

- Zoom sur le parchemin : « ıF´ » (un trait vertical, un F gothique, un petit trait oblique en haut à droite). Les joueurs l'ont lu « 1f' », « if », « mm ». L'auteur : opération mathématique ; « très parfaitement » = « très exactement » aide à comprendre ; le « guillemet » (le trait oblique) indique la nature du terme.
- Lectures testées : × 1 (« une fois », si F´ est une abréviation), × 1,6, × φ (1,618 : « F » pour phi, le trait pour la « divine proportion »), × 1,5 (si « F » était un 2 gothique : « 1½ »), × 2, × √2, × e, × π (table « parfaitement ronde » d'E5), × 16, × 31 (« 1F » hexadécimal), × 0,5.
- Depuis Winchester, × 16 (3 091 km) et × 31 (5 989 km) sortent de la carte ; × π (607 km) tombe en mer ou hors carte dans 21 secteurs sur 24 ; × 2 et × φ tombent en mer pour la moitié des secteurs. Seuls × 1, × 0,5 et, pour les secteurs ouest-sud-ouest, × φ / × 1,6 / × 1,5 donnent des arrivées terrestres dans l'emprise.
- La distance d'E10 est prise à **193,2 km** (brief : 193,1-193,4). Un pour cent = 1,9 km.

## 3. Le dernier chevalier et son angle

### 3.1 Identification

Indices : « un jeu de cartes aide à identifier le dernier chevalier, et même vice-versa » ; « s'intéresser aux ancêtres des cartes à jouer françaises : oui » ; « l'enluminure 11 aide à l'identifier » ; « la table de Lux in tenebris seule ne suffit pas » ; « pas représenté dans l'enluminure 2 » ; « c'est un mythe » ; « le dernier que le narrateur a pu connaître ? non, pas exactement ».

- Les **valets** du jeu français (noms fixés à Rouen/Lyon à la fin du XVe s.) sont les seuls « chevaliers » du jeu : Ogier (pique), La Hire (cœur), **Hector (carreau)**, **Lancelot (trèfle)**. Les rois (David, Charles, César, Alexandre) et Hector de Troie sont des Neuf Preux : enluminure 2 (neuf chevaliers) → exclus par « pas représenté dans l'enluminure 2 ». Restent Ogier, La Hire, Lancelot et… Hector **si ce n'est pas celui de Troie** : la tradition des cartiers hésite entre Hector de Troie, Hector de Galard et **Hector des Mares**, demi-frère de Lancelot. « Ectorde Marys » occupe le **18e siège** de la Table de Winchester ; Lancelot le 2e. Ogier et La Hire ne sont pas à la Table (« la table seule ne suffit pas », mais elle sert).
- Enluminure 11 : quatre rochers aux enseignes (pique NO avec « 5 », cœur NE avec « 3 » et « D », trèfle SO avec « 1 » et « C », carreau SE avec « ? »). Le « ? » est « un nombre, je vous laisse compter par vous-même » ; 1, 3, 5 « aiguillent » : la suite des honneurs d'un jeu est as = 1 … 10, **valet = 11**. Le rocher « ? » est celui du **carreau** : valet de carreau = **Hector**. « D » (dame) et « C » (cavalier) sont les figures du tarot à enseignes françaises (R, D, C, V), « ancêtre » des cartes françaises : c'est le « jeu de cartes suggéré » dont on « aura besoin pour autre chose ».
- « **Le dernier chevalier** » : dans *Le Morte d'Arthur*, Ector de Maris est le dernier chevalier de la Table ronde à entrer en scène ; après sept ans de quête de son frère il trouve Lancelot mort à Joyous Gard et prononce le dernier éloge du livre (XXI, 13). Il est bien « un mythe », et « pas exactement » le dernier connu du narrateur.
- « **Le lieu du dernier chevalier n'est pas un point précis** », « **c'est le même lieu** », « **par son emplacement, confirmateur de la méthode** », « **si vous devez le dépasser, ce sera très finement** » : Hector **des Mares** / *de Maris* : son « lieu » est un **marais** (ou la mer) ; l'arrivée est en lisière de marais, qu'on frôle sans le traverser.

Alternatives conservées : Lancelot (valet de trèfle, « C » sur le rocher de trèfle lu « Cavalier de trèfle » = dernier chevalier de la dernière couleur), Mordred (24e et dernier siège ; « La Table Ronde n'est plus » après Camlann), Dagonet (le fou adoubé ; le Fou/Excuse du tarot, 19e siège, plein ouest).

### 3.2 La règle de l'angle

« C'est un angle, par rapport à un cercle » ; « le terme de rayon pourrait se rapprocher » ; « rapporteur » ; « toujours le même angle » ; « ne se déduit ni d'un nombre de sa bio ni d'un nombre de son lien avec la Table » (pas 18 × 15°) ; « ne se trouve ni ne se confirme dans une énigme précédente » ; « quasiment parfait ».

Règle retenue : **sur la Table de Winchester (le cercle), le roi en haut étant le nord, l'angle du dernier chevalier est le secteur (le « rayon ») portant son nom, mesuré au rapporteur depuis le centre (la rose Tudor)**. Mesure sur la photo Commons (`a37_table_angles.py`) : 23 frontières lisibles entre 27° et 332°, largeur moyenne **13,87°** (écart-type 1°), ce qui correspond à **26 unités** (la place du roi en vaut deux) et non à 24 × 15° ni 25 × 14,4°. Les sièges 6 (Tristan) et 19 (Dagonet) tombent alors exactement à l'est et à l'ouest.

| Siège | Chevalier | Secteur (26 u) | Centre | Centre (25 u) |
| ---: | --- | --- | ---: | ---: |
| 2 | Launcelot | 27,7°-41,5° | 34,6° | 28,8° |
| 18 | **Ectorde Marys** | **249,2°-263,1°** | **256,2°** | 259,2° |
| 19 | Dagonet | 263,1°-276,9° | 270,0° | 273,6° |
| 24 | Mordrede | 332,3°-346,2° | 339,2° | 345,6° |

« L'enluminure 11 vous aide à confirmer que vous êtes dans la bonne zone de l'angle, puis à repréciser au sein de cette zone quel est le bon rayon » : la zone = le secteur de 13,85° ; le rayon exact est à fixer par l'enluminure (non résolu ici) ; « l'angle est quasiment parfait » peut viser 260° (≈ 259,2°, centre du modèle à 25 unités).

### 3.3 Application depuis Winchester

Arc du secteur d'Ector à 193,2 km : de (50,418 ; −3,861) [Dartmoor sud, Buckfastleigh] à (50,822 ; −4,042) [nord d'Okehampton] ; il traverse le Dartmoor du sud au nord. Fortifications Wikidata dans le secteur (≤ 420 km) : 69 ; celles à moins de 1 % d'un multiplicateur remarquable :

| Lieu | az | d (km) | ratio | multiplicateur | écart |
| --- | ---: | ---: | ---: | --- | ---: |
| **Okehampton Castle** (motte, donjon, courtines) | 260,0° | 192,7 | 0,997 | × 1 | 0,25 % (0,03 % depuis la cathédrale) |
| St Michael's Mount (château) | 251,9° | 312,7 | 1,618 | × φ | 0,02 % |
| Acton Castle (manoir XVIIIe) | 251,5° | 309,6 | 1,603 | × 1,6 | 0,16 % |
| « Earthwork on Castle Hill » (Dorset) | 255,9° | 95,7 | 0,496 | × 0,5 | 0,9 % |

Lydford (château + rempart saxon) : az 257,7°, ratio 1,045 (4,5 % : hors tolérance). Plympton, Launceston (murs de ville), Tintagel, Restormel : ratios 1,07-1,28, hors tolérance pour × 1 et pour √2.

## 4. Point d'arrivée

### 4.1 Classement

1. **Okehampton Castle, Devon** — 50,7306 N, −4,0083 E (donjon ; English Heritage « Castle Lodge », 50,7315 N, −4,0075 E). Azimut 260,0° depuis le Great Hall (dans le secteur d'Ector, modèles 26 et 25 unités ; à 0,8° du centre du modèle 25 u), distance 192,7 km (0,997 × 193,2 ; 193,1 km depuis la cathédrale, 193,3 depuis Wolvesey). Le « chemin de rempart » : chemin du donjon (« tour ») et des courtines (« mur ») ; ni Montsalvage ni ce rempart ne sont naturels. Pour E12 : le château domine la vallée boisée du West Okement (« le ruisseau » magnifié par le soleil levant vu depuis le rempart, la rivière coulant au pied du côté est-nord-est), l'ancien parc à cerfs d'Okehampton Park et Old Town Park (clairières, carrefours de chemins), les tors et blocs du nord-Dartmoor (« grande roche »), la lande (domaine public, loin de tout bâtiment). « Des Mares » : Taw Marsh et les tourbières de Cranmere Pool sont à 5-8 km au sud-sud-est, en lisière de l'arc du secteur. Réserve : l'enceinte English Heritage n'est ouverte que d'avril à octobre (mercredi-dimanche) ; les chemins publics qui en font le tour (sentier du West Okement, Two Castles Trail) sont accessibles toute l'année. Confiance 35 %.
2. **St Michael's Mount, Cornouailles** — 50,1165 N, −5,4779 E. Azimut 251,9°, distance 312,6 km = φ × 193,2 à 0,01 %. Château-forteresse sur une île (« rempart »), **Marazion Marsh** (RSPB) à 1,3 km au nord-ouest (« des Mares », « de Maris » = de la mer), traversée finale en barque à marée haute (« l'obole au passeur »). Contre : « 1F' » doit alors valoir φ ; l'île est fermée les samedis et inaccessible à marée haute en hiver (pas de bateau), ce qui contredit « accessible toute l'année » ; pas de clairière ni de ruisseau en forêt pour E12. Confiance 15 %.
3. **Berkhamsted Castle, Hertfordshire** (si le dernier chevalier est Lancelot et « 1F' » = ½) — 51,762 N, −0,561 E ; az 34,3° (centre de Lancelot 34,6°), 94,1 km = 0,487 × 193,2 (2,6 %). Motte et remparts de terre, accès libre toute l'année, forêts de hêtres d'Ashridge (« sous les hêtres » du préambule), rivière Bulbourne. Contre : écart de 2,6 % ; pas de marais ; ½ est une lecture faible du symbole. Confiance 8 %.
4. **Secteur de Mordred × 1** — (52,682 ; −2,333), Shropshire : fort romain de Red Hill (Uxacona) à 1,5 km, motte de Castle Hill à 2,3 km, Tong Castle (disparu) à 2,8 km. Rien de convaincant. 4 %.
5. **Secteur de Lancelot × 1** — (52,481 ; 0,296), Fens entre Ely et Welney : aucune fortification à 4 km (Ely à 9 km, ratio 0,956). 3 %.

### 4.2 Ligne Winchester → Okehampton (pour vérifier les C survolés)

Azimut 259,99°. Points tous les 20 km : (51,031 ; −1,600) [sud de Salisbury, Clearbury Ring à 2 km], (50,999 ; −1,881), (50,966 ; −2,161) [Shaftesbury à 4 km], (50,932 ; −2,440), (50,898 ; −2,720) [Ham Hill / Montacute à 5 km], (50,863 ; −2,998) [Chard], (50,828 ; −3,277) [Honiton], (50,791 ; −3,555), (50,754 ; −3,832) [Sticklepath], arrivée (50,731 ; −4,008). Le « dernier C » devrait être survolé et l'« avant-dernier C » frôlé sur cette ligne : à contrôler avec les C de l'équipe.

### 4.3 Pourquoi Okehampton convient à E12

- « chemin de rempart » = « chemin d'un mur ou d'une tour » : donjon sur motte et courtines nord/sud, point précis possible (porte, angle de courtine).
- « l'endroit m'est apparu au matin, illuminé par l'astre glorieux qui magnifiait le ruisseau » : depuis la motte, la vallée du West Okement s'ouvre vers le nord-est, face au soleil levant d'été.
- « clairière, jonction des chemins, eaux enchantées, grande roche, souche » : parc à cerfs médiéval d'Okehampton Park, bois de la rivière, Old Town Park, blocs granitiques des rives ; lande ouverte (domaine public) à 2 km.
- « dix stades romains (1 850 m) séparaient les troisième et onzième » : non testé ; candidats locaux à examiner : cercles et alignements du nord-Dartmoor (Nine Maidens de Belstone, rangées de Cosdon), bornes, tors.

## 5. Chiffrage du hasard

- **Montsalvage** : 25 candidats « anciennes capitales » notés sur 10 contraintes ; Winchester en satisfait 10, le deuxième 5,5. La probabilité qu'une ville tirée au hasard parmi les anciennes capitales de la carte vérifie à la fois « écu posé sur un cheval de la planche », « rivière à calembour », « aumône célèbre » et « contient la Table ronde d'E5 » est négligeable (< 1/100) : c'est pourquoi la confiance est de 80 % malgré l'absence de confirmation de l'auteur.
- **Dernier chevalier** : 4 valets possibles × 2 lectures d'Hector ; l'exclusion de l'enluminure 2 et la présence à la Table de Winchester laissent Ector de Maris et Lancelot. Choix a priori, avant tout calcul géographique ; Ector a été préféré pour « des Mares »/« le dernier du Morte d'Arthur », Lancelot reste à 25 %.
- **Angle** : 24 secteurs de 13,85° : un lieu quelconque a 1/24 de chance de tomber dans le secteur visé.
- **Distance, mesure empirique** (`a37_anneau_193.py`, fichiers `a37_anneau_1.json`, `a37_anneau_1.618034.json`) : sur l'anneau 193,2 km ± 1 % autour du Great Hall, Wikidata compte 43 châteaux/murs de ville répartis dans 9 secteurs sur 24 (moyenne 1,8 par secteur, mais 36 des 43 sont au pays de Galles, sièges 20-23) ; à ± 0,3 % : 14 objets dans 5 secteurs. Le secteur d'Ector contient exactement un objet : Okehampton (± 0,3 %). Probabilité qu'un secteur désigné à l'avance contienne un château à ± 0,3 % : 5/24 ≈ 20 % (9/24 ≈ 37 % à ± 1 %). Sur l'anneau × φ (312,6 km ± 1 %, requête partielle : 603 objets reçus pour le disque, Wikidata ayant expiré une fois) : 9 objets, 1 seul à ± 0,3 % (St Michael's Mount, secteur d'Ector) ; probabilité par secteur ≈ 4-8 %.
- **Distance, estimation par secteur** : dans le secteur d'Ector, 69 fortifications ≤ 420 km ; pour 12 multiplicateurs et ± 0,3 % on attend ≈ 5 coïncidences, 3 observées. **Les coïncidences de distance seules sont au niveau du bruit** ; c'est la conjonction a priori (multiplicateur 1 = lecture la plus simple ; secteur d'Ector choisi avant calcul ; château majeur à donjon et courtines ; ratio 0,997 ; lisière de marais ; paysage d'E12) qui donne à Okehampton un rapport de vraisemblance d'environ 5 contre le hasard, d'où 35 %. Le même raisonnement donne à St Michael's Mount (× φ, 0,01 %, marais et mer, île-rempart) ≈ 15 %.
- **Concurrent sorti de l'anneau** : Swansea (château et murs de ville, az ≈ 284°, 193 km ± 0,3 %) tombe dans le secteur de Degore (20e siège) : à retenir si le dernier chevalier s'avérait être Degore/Degoré — rien ne le désigne dans les cartes.
- Combinaisons testées en tout : 3 Montsalvage × 24 sièges × 2 modèles × 12 multiplicateurs = 1 728 arrivées calculées (`a37_arrivees.json`) ; 336 interrogées sur Wikidata à 4 km (Winchester : 29 % ont une fortification à 4 km ; Pampelune 24 % ; León 13 % ; un « rempart de ville » à 4 km : 2-3 %). Le taux de base de « quelque chose de fortifié à 4 km » est donc d'un quart : trouver un château près d'une arrivée n'est pas une preuve.

## 6. Essais négatifs

- Pampelune et León : aucune arrivée siège × multiplicateur ne donne mieux que des châteaux quelconques (Sarremezan, Mediona, Zurita, Colindres…) au taux de base ; aucune n'est près d'un « lieu de dernier chevalier » ni d'un marais remarquable.
- Depuis Winchester, × 1 : Galahad → Maxey/Northborough (manoirs, rien) ; Lancelot → Fens vides ; Gauvain → (52,196 ; 0,795) entre Bury St Edmunds (8 km) et rien ; Tristan → Manche au large de Folkestone (Douvres à 13 km, ratio 0,958) ; Dagonet → Holsworthy ; Mordred → Shropshire (voir 4.1) ; sièges 7-17 → Manche, Normandie (Canchy, manoir du Parc), Bretagne : rien de probant.
- Lieux « dernier chevalier » historiques testés en inverse : Bamburgh/Alnwick (Joyous Gard) à 357° et ratio 2,62 (≈ φ²) mais hors de tout secteur (place du roi) ; Meaux (Ogier), Montmorillon/Montauban (La Hire), Grenoble/Pontcharra (Bayard), Beaune/Bayonne (Benoic) : ratios 2-4,4 sans multiplicateur naturel. Depuis Winchester, Eilean Donan tombe à 0,8° du centre de Mordred (340,1°) : coïncidence notée, sans suite (ratio 3,85).
- 16 et 31 : hors carte depuis les trois Montsalvage. π : en mer ou hors carte sauf secteurs sud-est (Bourgogne : Commarin ; Allier : Noyant) sans lien.
- Lecture « corner = angle » (les quatre têtes casquées des coins de la planche, « clairement à identifier », appelées « chevaliers » en FAQ06-054) : testée comme direction depuis le centre de la planche (±24,5° de la verticale) ; aucune arrivée probante à × 1 ; conservée comme idée pour l'identification des quatre valets (casques : antique à cimier, bourguignotte, bassinet, heaume fermé).

## 7. Ce qu'il reste à faire

1. Fixer « 1F' » (une fois ? φ ?) : chercher une graphie de F′ ou de φ dans les sources du narrateur ; vérifier si le trait oblique est une « prime ».
2. Décoder les pierres de l'enluminure 11 comme « carte rudimentaire » du secteur (chemin de pierres = rangées de pierres du Dartmoor ? trois croix = croix de pierre du Dartmoor ? château noir = Okehampton ?), pour obtenir le « bon rayon » à l'intérieur de [249°, 263°].
3. Vérifier les C survolés sur la ligne Winchester → Okehampton.
4. Sur place/LiDAR : Okehampton Park, bois du West Okement, Nine Maidens de Belstone : « troisième et onzième » à 1 850 m, clairière à la jonction des chemins visible depuis le donjon, grande roche à senestre du ruisseau.
