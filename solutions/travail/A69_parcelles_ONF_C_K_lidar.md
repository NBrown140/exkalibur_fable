# A69 — Parcelles ONF C/K : vérification cartographique, LiDAR HD et géométries

Travail du 20 octobre 2026. Ce rapport prolonge A29 sans modifier les rapports de solution. Question : les parcelles forestières C (3e) et K (11e) de la forêt communale de Saint-Maximin portent-elles des points précis naturellement séparés de dix stades, et leurs jonctions peuvent-elles être la clairière ou mener à « la grande roche » ?

## Résumé

- **Les données ONF donnent bien les parcelles C et K**, mais les lettres de parcelles ne sont pas imprimées aux emplacements correspondants sur les tuiles SCAN 25 IGN consultées. Leurs centroïdes sont à **2 028,5 m** l'un de l'autre ; les points représentatifs géométriques (simples substituts de position d'étiquette, non des étiquettes réelles) sont à **2 008,2 m**. Aucun de ces couples ne vaut 1 850 m.
- **Un couple de points de sentier est néanmoins dans la tolérance** : franchissement par un sentier de la limite de C (`45.4233052, 6.0653210`) → carrefour JK2 au bord de K (`45.411592, 6.048500`) = **1 851,54 m**, soit **+1,54 m / +0,083 %**. Le même point de C est à **1 850,71 m** d'un franchissement voisin de sentier à la limite de K. C'est une coïncidence géométrique intéressante, mais ces points ne sont ni les étiquettes C/K de la carte ni des points désignés par un indice ; plusieurs combinaisons de franchissements entrent dans la même bande.
- **JK1 et JK2 sont dans une futaie, pas dans une clairière visible du ciel.** Le MNH LiDAR donne respectivement 17,41 m et 14,16 m de hauteur de couvert au point. La seule trouée MNH < 3 m connexe à JK2 ne fait que **44 m²** ; aucune n'est connexe à JK1. Les orthophotos IGN actuelle et 1950–1965 montrent toutes deux une couverture boisée continue.
- **Les deux jonctions sont cachées depuis le rempart au LiDAR HD**, déjà sur MNT (sol nu), et davantage sur MNS (arbres). Les marges de visibilité sont négatives dans les trois hauteurs d'observation testées.
- Le ruisseau intermittent du secteur comporte, en aval, **des ressauts LiDAR marqués** : le meilleur exemple tombe de **6,21 m en 5 m**, soit environ **5,21 m au-delà de la pente locale**. Il se trouve toutefois à environ **175 m de JK2 et 174 m hors de la parcelle K** ; le modèle ne permet pas d'affirmer qu'il s'agit d'une roche plutôt que d'un autre ressaut de terrain.
- Les autres constructions géométriques ne font pas tomber un point unique sur K1/K2/K4/N1. Le cercle de 1 850 m autour de C coupe le ruisseau de Rebouchet à **68–77 m de K1**, un rapprochement compatible avec le hasard local, pas une coïncidence à la précision de la FAQ.

**Verdict :** les vérifications donnent un faible argument positif supplémentaire à l'hypothèse C/K (le couple sentier–JK2), mais pas de point de repère unique sur la carte. Elles affaiblissent nettement l'identification de JK1 ou JK2 comme clairière. Les ressauts du ruisseau mériteraient une reconnaissance terrain indépendante si la piste ONF reste étudiée.

## 1. Données et méthode

Script reproductible : [`scripts/a69_parcelles_ONF_C_K_lidar.py`](scripts/a69_parcelles_ONF_C_K_lidar.py). Les sorties raster et images ont été placées dans un répertoire temporaire, pas dans le dépôt.

- Parcellaire ONF GeoJSON, forêt communale de Saint-Maximin, champ `ccod_prf` (`C`, `K`) ; calculs vectoriels en **Lambert-93**. Les distances entre points remarquables sont calculées sur WGS84 ; les écarts de quelques mètres entre ces méthodes sont sans effet sur les conclusions.
- Tronçons de route et d'hydrographie BD TOPO V3 (dont les deux sentiers de C, les chemins de K et les écoulements intermittents).
- API altimétrique IGN Géoplateforme, ressource `ign_lidar_hd_mnx_mono_wld` : **MNT, MNS, MNH LiDAR HD à 50 cm**. Les profils de visibilité sont échantillonnés tous les 2 m ; les profils de ruisseau tous les 0,5 m le long des lignes BD TOPO.
- Visibilité : même convention que A68, marge angulaire = angle de la cible (sol + 1,5 m) moins l'angle maximal de l'obstacle intermédiaire ; correction de courbure avec `k = 0,13`. Une marge positive signifie visible, négative signifie masqué.
- Canopée : grilles MNH de 2 m sur 100 × 100 m autour de chaque jonction ; part des cellules `MNH < 3 m` et zone connexe au point. Orthophotos : WMS-R IGN `HR.ORTHOIMAGERY.ORTHOPHOTOS` et WMTS `ORTHOIMAGERY.ORTHOPHOTOS.1950-1965`. Cartes : WMTS SCAN 25 `GEOGRAPHICALGRIDSYSTEMS.MAPS.SCAN25TOUR`, matrices 15 et 16.
- Les lignes hydrographiques BD TOPO indiquent une précision planimétrique de **2,5 m**. Les valeurs MNT à 0,5 m décrivent finement l'altitude le long de la ligne numérisée, mais ne garantissent pas que le trait BD TOPO soit exactement dans le lit rocheux.

## 2. Lettres C/K sur les cartes et géométrie des parcelles

| Parcelle ONF | Surface | Centroïde (lat, lon) | Point représentatif du polygone (lat, lon) |
|---|---:|---|---|
| C (3e) | 2,764 ha | `45.4244429, 6.0649564` | `45.4244089, 6.0651626` |
| K (11e) | 3,864 ha | `45.4101733, 6.0487663` | `45.4103947, 6.0489353` |

Le point représentatif est calculé dans le polygone pour être intérieur ; il sert seulement de **proxy géométrique**, et ne prétend pas localiser une étiquette IGN. Distance C–K : **2 028,5 m** entre centroïdes, **2 008,2 m** entre points représentatifs. Aucun de ces couples n'est dans la bande.

J'ai téléchargé les tuiles SCAN 25 autour des deux polygones à plusieurs échelles. Au centre de C, la carte montre le relief du secteur de la Côte Rochat/du Rat ; au centre de K, elle montre notamment le toponyme **« le Grand Coin »**. **Je n'y vois ni lettre C sur la parcelle C, ni lettre K sur la parcelle K.** Les GeoJSON ONF portent bien ces valeurs dans l'attribut, mais n'enregistrent pas de coordonnées d'étiquette. Il n'existe donc pas, dans ces cartes consultées, deux positions cartographiques de lettres C/K à mesurer.

## 3. Points de sentier dans C/K et distance de 1 850 m

Les intersections de sentiers BD TOPO avec les polygones fournissent quatre franchissements de limite dans C et huit dans K (coordonnées des extrémités des lignes *clippées* par les polygones ; ce ne sont pas nécessairement des extrémités réelles de sentier). C contient environ **261,5 m** de sentier BD TOPO ; K, **178,5 m**. JK1 se trouve dans K, à 11,4 m de sa limite ; JK2 est à 15,3 m hors du polygone, cohérent avec sa description « au bord de K ».

| Point côté C | Point côté K | Distance WGS84 | Écart à 1 850 m | Lecture |
|---|---|---:|---:|---|
| Franchissement de C par le sentier `45.4233052, 6.0653210` | JK2, carrefour à quatre branches `45.411592, 6.048500` | **1 851,54 m** | **+1,54 m (+0,083 %)** | Dans la tolérance ; paire la plus lisible sémantiquement |
| Même franchissement de C | Franchissement de limite / point de ligne `45.4114831, 6.0486692` | **1 850,71 m** | **+0,71 m (+0,038 %)** | Dans la tolérance ; point voisin de JK2, pas un carrefour distinct |
| Même franchissement de C | Franchissement de limite `45.4114785, 6.0486353` | **1 852,94 m** | +2,94 m (+0,159 %) | Dans la tolérance |
| Même franchissement de C | Franchissement de limite `45.4113878, 6.0485748` | **1 863,44 m** | +13,44 m (+0,726 %) | Dans la tolérance |
| Autre franchissement de C `45.4246740, 6.0640837` | Franchissement de limite `45.4117878, 6.0489302` | **1 859,54 m** | +9,54 m (+0,516 %) | Dans la tolérance |
| Autre franchissement de C `45.4246740, 6.0640837` | Franchissement de limite `45.4114790, 6.0494256` | **1 861,97 m** | +11,97 m (+0,647 %) | Dans la tolérance |

> Les 32 couples de franchissements C × K produisent **5 couples** dans la bande `[1 831,5 ; 1 868,5] m`. En ajoutant JK1 et JK2 aux huit points côté K (40 combinaisons au total), on obtient **6 couples** dans la bande : le seul couple supplémentaire est C–JK2. Ces résultats ne sont pas indépendants : les points de K sont regroupés sur quelques sentiers voisins, et les combinaisons résultent d'une recherche a posteriori.

Le couple C–JK2 est donc une vraie coïncidence de distance dans la tolérance, absente de la liste synthétique A29. Sa signification reste faible : le point côté C est un **franchissement de limite**, pas une borne ni une étiquette C ; JK2 est proche de plusieurs points de sentier à K. Pour un modèle nul très simple où un point K est uniforme dans le polygone, l'anneau `[1 831,5 ; 1 868,5] m` autour du franchissement C retenu couvre **4 420 m², soit 11,4 % des 38 637 m² de K**. Autrement dit, une position K arbitraire a environ 11 % de chances de tomber dans cette bande pour ce C fixé ; après avoir testé plusieurs franchissements et jonctions, ce rapprochement n'est pas étonnant. La précision planimétrique de la BD TOPO (2,5 m) dépasse aussi l'écart de 1,54 m à la valeur centrale : on peut conclure « dans la tolérance », pas « mesuré à 1,54 m près ».

À titre de contrôle, les centres des jonctions du secteur de l'énigme 12 ne donnent pas 1 850 m depuis C : JK1 est à **1 893,7 m** du centroïde C (+43,7 m ; +2,36 %), JK2 à **1 921,8 m** (+71,8 m ; +3,88 %). JK1 n'est donc pas à dix stades du centroïde de C, même si son autre point de sentier voisin rend un couple dans la bande possible.

## 4. Visibilité LiDAR HD de JK1 et JK2

Observateurs : sommet de la motte (`45.42892, 6.03100`, altitudes de référence LiDAR puis +10 m / +25 m) et Rue du Rempart (`45.42977, 6.03118`, +1,7 m). Les cibles sont les coordonnées exactes des jonctions, avec hauteur cible +1,5 m.

| Cible | Distance / azimut depuis la motte | Motte +10 m MNT / MNS | Motte +25 m MNT / MNS | Rue +1,7 m MNT / MNS |
|---|---:|---:|---:|---:|
| JK1 | 2 390,6 m / 143,82° | −0,277° / −1,305° | −0,143° / −1,173° | −0,091° / −1,437° |
| JK2 | 2 363,2 m / 144,66° | −0,878° / −1,560° | −0,752° / −1,436° | −0,776° / −1,616° |

**Les six marges sont négatives.** Le sol nu masque déjà les deux cibles ; les arbres de l'itinéraire ajoutent environ 0,8 à 1,4° de masquage. Pour JK1 depuis la rue, le résultat MNT est proche de l'horizon (−0,091°), mais il reste négatif ; en MNS le masquage est net. Le maximum d'obstruction MNT se situe à environ 1,7–1,8 km de l'observateur, avant K. Cela confirme et précise la conclusion de visibilité négative d'A29, sur le produit LiDAR à 50 cm plutôt que sur le MNT 20 m.

## 5. Couvert et orthophotos

| Mesure MNH LiDAR | JK1 | JK2 |
|---|---:|---:|
| Hauteur de canopée au point | **17,41 m** | **14,16 m** |
| Hauteur médiane dans un rayon de 15 m | 14,51 m | 18,89 m |
| Part de cellules `MNH < 3 m` dans 15 m | **1,69 %** | **10,17 %** |
| Part de cellules `MNH < 3 m` dans 50 m | 4,84 % | 5,41 % |
| Trouée `MNH < 3 m` connexe au point / à moins de 6 m | **0 m²** | **44 m²** |

JK1 est au couvert fermé. JK2 comporte une petite ouverture linéaire, compatible avec un sentier ou un espace de bordure ; 44 m² ne forment pas une clairière convaincante, et le point lui-même porte 14 m de canopée. Les vues aériennes actuelles montrent les deux points sous des couronnes d'arbres continues. Les images de la couche IGN 1950–1965 sont également boisées au droit des jonctions ; aucune ouverture claire comparable à une clairière n'apparaît dans les deux périodes.

**Conséquence :** les jonctions de K ne satisfont pas le sens ordinaire de « clairière visible du ciel » (FAQ07-078). Le faible taux local de MNH < 3 m à JK2 ne doit pas être confondu avec une grande trouée.

## 6. Ruisseau intermittent et ressauts au MNT 50 cm

Les données BD TOPO confirment un écoulement intermittent à **4,1 m de JK2** et **46,8 m de JK1**. Il s'agit d'un petit affluent non nommé dans la couche des tronçons ; A29 le rattache au bassin de la Perrière, et non au Rebouchet. Les trois tronçons connectés suivis autour de K mesurent environ 183 m, 248 m et 411 m ; un tronçon traverse une partie de K, les autres prolongent le ravin en aval. Les profils ci-dessous suivent le trait hydrographique numérisé, pas une rive choisie : le LiDAR seul ne fixe pas la rive « à senestre » ni la nature lithologique du ressaut.

Pour éviter de confondre une pente raide avec une marche, chaque chute de 5 m est comparée à la chute attendue d'après la médiane des pentes MNT sur une fenêtre de 31 m. Exemples de maxima distincts, échantillonnés au pas de 0,5 m :

| Départ du profil (lat, lon) | Chute sur 5 m | Chute locale attendue | Excès local | Écart à JK2 / JK1 | Position par rapport à K |
|---|---:|---:|---:|---:|---|
| `45.4115249, 6.0462677` | **6,21 m** | 1,00 m | **5,21 m** | 174,9 m / 219,2 m | Hors de K ; env. 174 m de sa limite |
| `45.4115523, 6.0462858` | 4,45 m | 0,25 m | **4,20 m** | 173,4 m / 217,7 m | Hors de K ; même zone de confluence que la ligne précédente |
| `45.4113272, 6.0467644` | 4,76 m | 1,70 m | **3,06 m** | 139,0 m / 182,4 m | Hors de K |
| `45.4115906, 6.0465940` | 5,61 m | 3,10 m | **2,51 m** | 149,2 m / 193,6 m | Hors de K |
| `45.4107907, 6.0482704` | 5,04 m | 3,10 m | 1,94 m | 90,9 m / 107,4 m | Environ 4,9 m hors de K |
| `45.4116234, 6.0484724` | 2,28 m | 0,50 m | 1,78 m | 4,1 m / 46,8 m | Près de JK2, au bord du lit |

**Oui, le LiDAR signale un ou plusieurs ressauts topographiques potentiellement francs** à moins de 300 m des jonctions ; le plus fort est dans le ravin en aval, à environ 175 m de JK2. Deux lignes BD TOPO voisines signalent un changement très proche, ce qui peut correspondre à une même marche de confluence plutôt qu'à deux roches distinctes. Le profil au contact immédiat de JK2 ne montre pas un excès aussi net (2,28 m sur 5 m, dont 1,78 m au-delà de la pente locale).

Mais **le meilleur ressaut est à l'extérieur de la parcelle K**, à plus de 170 m de sa limite ; le point à 5 m de chute le plus proche de K est juste hors polygone et son excès local est inférieur à 2 m. Les ressauts sont des candidats de terrain, pas des blocs identifiés : le MNT ne distingue pas une dalle rocheuse d'une marche du terrain, et la position du trait hydrographique a une incertitude planimétrique de 2,5 m. Une vérification sur place serait nécessaire pour nommer « la grande roche ».

## 7. Autres constructions reliant C, K et Avalon

Les distances ci-dessous sont entre le centroïde de C et les coordonnées déjà retenues pour les carrefours candidats de l'énigme 12 ; **K1 ici désigne le carrefour du Rebouchet, pas la parcelle ONF K**.

| Cible | C centroïde → cible | C point représentatif → cible | K centroïde → cible |
|---|---:|---:|---:|
| K1 E12 (`45.42337, 6.04166`) | 1 825,8 m (−24,2 m ; 5,8 m sous la limite basse de tolérance) | **1 841,6 m** (dans la bande) | 1 567,4 m |
| K2 E12 | 1 365,7 m | 1 380,8 m | 1 319,9 m |
| K4 E12 | 1 333,4 m | 1 343,9 m | 795,2 m |
| N1 E12 | 1 151,6 m | 1 158,7 m | 877,0 m |

Le K1 E12 n'est dans la bande des 1 850 m que si l'on choisit le point représentatif de C plutôt que son centroïde ; or aucun n'est l'étiquette C réelle, qui n'est pas visible sur les tuiles. Cette quasi-coïncidence est donc **sensible à un point de référence non imposé**.

Tests cartographiques sur les tronçons BD TOPO de Rebouchet :

- Cercle de rayon 1 850 m autour du centroïde C : intersection avec le ruisseau à **`45.4240211, 6.0413334`**, à **76,7 m de K1 E12**. En prenant le point représentatif C, l'intersection se déplace à `45.4239753, 6.0415397`, à **67,9 m de K1**.
- Les jonctions BD TOPO sont à environ 10,9/km² dans le secteur A29. À cette densité, le modèle ponctuel de Poisson donne **14,6 %** de chances d'avoir une jonction quelconque à moins de 68 m d'un point fixé. La proximité du cercle avec K1 n'est donc pas rare et ne constitue pas un recoupement précis.
- Cercle de 1 850 m centré sur le centroïde K : intersection du Rebouchet à `45.4255712, 6.0398085`, à **284 m de K1 E12**.
- Cercle de 1 850 m centré sur la Tour (`45.42910, 6.03080`) : deux intersections avec le Rebouchet ; la plus proche d'un candidat est à **251 m de K4 E12**.
- Médiatrice des centroïdes C/K : **aucune intersection** avec la ligne BD TOPO du Rebouchet ; distance minimale médiatrice–ruisseau **78,5 m**.
- Report du vecteur C→K depuis la Tour : point `45.4148254, 6.0146173`, à plus de **2,3 km** de chacun de K1/K2/K4/N1. Report du vecteur inverse : `45.4433722, 6.0469910`, également à plus de 2,2 km. Aucun ne tombe sur un carrefour candidat.

## 8. Conclusion et niveau de confiance

1. **Série C/K :** la structure A29 (série ONF lettrée, 16 membres, étapes intermédiaires et 13e mitoyen) reste le meilleur argument. Le couple « franchissement de sentier en C → JK2 » ajoute une distance très proche de 10 stades, **mais la bande de tolérance couvre 11,4 % de K pour le point C retenu** et plusieurs couples de franchissements entrent dans la bande. La carte IGN ne fournit pas d'étiquette C/K géoréférencée pour lever l'ambiguïté. Je ne relève donc pas la confiance subjective d'A29 (**15 %**) sur la seule base de ce résultat.
2. **JK1/JK2 comme clairière :** très improbable. Canopée haute, pas de trouée substantielle, orthophotos boisées et visibilité négative depuis le rempart au MNT comme au MNS. Si C/K est la bonne série, les jonctions ne sont pas, en l'état, des emplacements crédibles pour la clairière décrite.
3. **« La grande roche » :** le LiDAR révèle des ressauts nets en aval, possiblement dignes d'une reconnaissance terrain, mais pas de roche identifiée. Le meilleur est à environ 175 m de JK2 et hors K ; le profil immédiat de JK2 est moins convaincant.
4. **Géométries vers Rebouchet :** aucune ne coïncide avec K1/K2/K4/N1 au niveau requis. Le cercle C–Rebouchet approche K1 de 68–77 m, distance compatible avec le taux de hasard local.

Ces résultats séparent l'hypothèse **« C et K sont les 3e/11e »** de l'hypothèse **« JK1 ou JK2 est la clairière »** : la première reste possible mais non démontrée ; la seconde est contredite par le couvert et la visibilité. Les probabilités données ci-dessus sont des modèles nuls locaux ou des degrés de confiance subjectifs, pas des probabilités bayésiennes calibrées.

### Sources de reproduction

- ONF : GeoJSON des parcelles forestières publiques (`parc_publ_fr`, couche 11, attributs `llib_frt` / `ccod_prf`), fichier `onf.geojson` déjà utilisé pour A29.
- IGN Géoplateforme : API altimétrique, ressource `ign_lidar_hd_mnx_mono_wld` ; WMTS SCAN 25, orthophoto courante et couche 1950–1965.
- BD TOPO V3 : `troncon_de_route` et `troncon_hydrographique` ; données terrain du scratchpad A29/A68, sans modification.
- Script : `solutions/travail/scripts/a69_parcelles_ONF_C_K_lidar.py` (Python `/Users/nbrown/miniconda3/bin/python3`).
