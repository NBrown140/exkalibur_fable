# A51 — Le carrefour K7 au LiDAR HD : visibilité depuis le rempart, ressauts du Rebouchet, souche

Travail du 19 octobre 2026, demandé par A50 § 4 (« à trancher au LiDAR »). K7 : **45.41856 N, 6.04873 E**, carrefour de trois chemins BD TOPO (deux routes empierrées et un sentier) à 39 m au nord-ouest de la fourche du ruisseau de Rebouchet, à 1 849 m de la Rue du Rempart sur le rayon du lever de soleil de la Chandeleur (132,5°). Trois questions : (1) K7 est-il visible depuis le chemin de rempart (FAQ05-155) ? (2) Y a-t-il, à moins de 300 m le long du ruisseau, une « grande roche » (ressaut de plus de 2 m), en particulier la cascade de 9 m signalée par A11 près de K4 ? (3) Y a-t-il, à 10 pas N + 10 pas E (7,5 m / 7,5 m) d'une de ces roches, un objet de 1 à 2 m de haut et de large, c'est-à-dire la souche ?

**Résultat net.**

1. **K7 est caché du rempart, nettement.** Au MNT sol LiDAR 50 cm, la marge d'angle est de **−1,47° au mieux** (extrémité est de la Rue du Rempart, observateur à 10 m), **−1,52°** au point de la rue retenu par A50 (10 m), **−1,61°** à 2 m, **−1,81° / −1,91°** depuis le sommet de la motte (10 m / 2 m), et encore **−1,63°** depuis le sommet de la tour (25 m). L'obstacle est la croupe boisée à **1,29–1,33 km** du rempart (**45.4217 N, 6.0438 E**, sol à 623–632 m), qui dépasse la ligne de visée de **36 à 44 m** : il faudrait que K7 soit **50 à 62 m plus haut** pour être vu. Le contrôle sans interpolation (seules les cellules contenant un vrai point sol) donne la même chose (−1,52° et −1,82°). Ce n'est donc pas « dans l'erreur du modèle » : le MNT EU-DEM 25 m d'A50 (−0,5 à −0,7°) sous-estimait le masque d'environ 1°. Avec les arbres (MNS), la marge tombe à −2,5° / −3,1°. **Aucun point du lit du ruisseau à moins de 300 m de K7 n'est visible**, quel que soit le bras ; le sol visible le plus proche est à 71–90 m de K7, sur le versant au nord du bras est.
2. **La grande roche existe, mais pas « à senestre ».** La cascade signalée par A11 (K4 M1) est confirmée et mesurée : paroi de **10,5 m** (730,0 → 719,5 m en 4 m) suivie d'un ressaut de 3,5 m, soit **14,7 m de chute sur 9 m**, haut à **45.41678 N, 6.05047 E**, à 241 m en amont de la fourche par le lit (240 m de K7 à vol d'oiseau), sur la **branche principale** (vers K4). Pour qui arrive à K7 depuis le rempart et remonte face au sud-est, cette branche est en face et légèrement à droite. **La branche de gauche** est le bras est (sans nom BD TOPO) : il montre une série de ressauts de 3,4 à 6,9 m entre 135 et 270 m de la fourche, moins bien appuyés (couvert dense, 1,7 point sol/m²). En aval de K7, le seul ressaut notable est une double marche de 6,1 m sur 8 m à 145 m de K7. Le « ressaut » de 5,9 m détecté à K7 même est le bord de la plate-forme du carrefour : un artefact.
3. **Aucune souche n'est détectée.** Dans aucun des 17 cercles-cibles (rayon 3 m autour du point à 7,5 m N / 7,5 m E de chaque ressaut) il n'y a d'objet compact de 0,8 à 2,3 m de haut et de 0,7 à 2,6 m de large en derniers retours. Ce n'est pas une preuve d'absence : les cibles tombent sur des berges de 31 à 49° sous résineux, avec 0 à 1,6 point sol/m² dans le cercle. Pour la cascade, la cible (**45.41685 N, 6.05057 E**) est sur la berge nord, à environ 737 m, avec un seul point sol dans le cercle de 3 m : le LiDAR ne peut rien y voir. Le candidat de 1,15 m d'un premier calcul a disparu avec un meilleur MNT : c'était la lisière d'un massif de sous-bois. Pour mémoire, le taux de base est de **51 objets « de taille souche » par hectare** près des ruisseaux, soit 13 % de chances d'en trouver un par hasard dans un cercle de 3 m : même une détection n'aurait pas valu preuve.

**Conséquence pour A50.** K7 garde sa distance (1 849 m) et son ruisseau, mais **échoue nettement au critère de visibilité** (FAQ05-155). Il ne reste recevable que si le « champ de vision » désigne la direction générale (le haut du vallon, visible à 23–25 %) et non le carrefour lui-même. Dans ce cas, la seule roche indiscutable du secteur est la cascade de K4, et la fouille partirait de 45.41685, 6.05057 (cible souche), sans appui LiDAR pour la souche.

## 1. Données

- Produit : LiDAR HD IGN, nuages classés COPC-LAZ, édition NUALHD 1-0 du 26 mars 2025 (mission 21LHD5QL2, vol du 24 septembre 2021 pour les dalles d'A11, feuilles sur les arbres). Lambert 93 / IGN69.
- Dalles : `LHD_FXX_0936_6486` (rempart et motte ; téléchargée le 19 octobre par le flux WFS `IGNF_LIDAR-HD_METADONNEE:metadata`, attribut `url_npl`, 125 Mo), plus `0937_6485`, `0937_6486`, `0938_6485` et `0938_6486`, reprises du cache d'A11. Au total 141 millions de points, dont 37,6 millions de points sol (classe 2). K7 et le rayon de 300 m sont entièrement dans `0938_6485`. Le profil Rue du Rempart → K7 traverse `0936_6486`, `0937_6486`, `0937_6485` et `0938_6485`.
- BD TOPO (WFS géoplateforme, 19 oct.) : tronçons hydrographiques, tronçons de route (dont les 4 tronçons nommés « Rue du Rempart », 123 m au total), bâtiments.
- Densité dans la boîte de 800 m autour de K7 : 20,7 millions de points, dont 1,17 million de points sol (**1,8 point sol/m²**). Le long des lits, dans un rayon de 1,5 m autour du thalweg, la densité varie selon le bras : 3,5 (principal), 2,7 (sud), 1,7 (est) et 3,7 (aval) points sol/m².

## 2. Méthode (scripts `travail/scripts/a51_*.py`)

1. **Grilles 50 cm** (`a51_extract.py`, `a51_visi.py`) sur 1,95 × 1,75 km (X 936 850–938 800, Y 6 484 050–6 485 800) :
   - **MNT sol** : minimum des points de classe 2 et 9 par cellule. 46 % des cellules contiennent un point sol ; les autres sont comblées par interpolation linéaire sur une triangulation de Delaunay, par dalles de 500 m.
   - **MNS** : maximum de tous les retours, hors classes 7, 18, 65 et 66, ramené au moins au niveau du MNT.
   - Un premier remplissage par pyramide de moyennes donnait les mêmes marges de visibilité à 0,01° près, mais un ombrage en damier : il a été abandonné.
2. **Visibilité** (`a51_visi.py`) :
   - Visée échantillonnée tous les 25 cm, interpolation bilinéaire, correction de courbure et de réfraction (k = 0,13). On ignore 3 m à chaque extrémité.
   - **Marge** = angle vers la cible − angle maximal du relief entre les deux (positive = visible). On donne aussi la hauteur dont l'obstacle dépasse la visée et la hauteur dont il faudrait relever la cible.
   - Observateurs :
     - le point de la Rue du Rempart d'A50 (45.42977, 6.03118 ; sol 394,9 m) ;
     - toute la rue BD TOPO, tous les 2 m ;
     - le **sommet de la motte**, pris comme le point le plus haut du MNT sol à moins de 40 m de la tour : **45.42899, 6.03100, 408,1 m** (sol au pied de la tour : 399,4 m).
   - Hauteurs d'observateur : 2 m et 10 m, plus 25 m pour le sommet de la tour.
   - Cibles : le sol de K7 (658,45 m), une personne debout à K7 (+1,7 m) et la fourche (45.41825, 6.04898).
   - Contrôle (`a51_check.py`) : même calcul en ne gardant que les cellules de la visée qui contiennent un vrai point sol.
   - Carte de visibilité : disque de 350 m autour de K7, pas de 2 m.
3. **Ruisseau** (`a51_stream.py`) :
   - Quatre bras partant de la fourche, guidés par la BD TOPO puis recalés sur le LiDAR :
     - **aval** (`TRON_EAU…7482217`, 300 m) ;
     - **amont principal** vers K4 (`…7482222` puis `…7482228`, 330 m) ;
     - **amont sud** (`…7482222`, `…7482223`, `…7482220`, 330 m) ;
     - **amont est** (`…7482225`, 330 m).
     Les bras principal et sud ont en commun leurs 183 premiers mètres.
   - Abscisse `s` : mètres le long du lit depuis la fourche, positifs vers l'amont pour les bras amont et vers l'aval pour le bras aval. K7 est à `s` ≈ +42 sur le bras aval ; pour un bras amont, la distance par le lit depuis K7 vaut donc environ `s` + 40 m.
   - Thalweg : chemin de coût minimal dans des sections perpendiculaires de ±22 m (méthode A11).
   - Profil du lit : 10ᵉ percentile des points sol à 1,5 m ou moins du thalweg. Il est renseigné sur 67 % (bras est) à 92 % (bras aval) des stations.
   - **Ressaut** : suite de mètres consécutifs où la chute dépasse la pente médiane locale (31 m) de plus de 0,3 m/m. On garde ceux dont la chute totale est d'au moins 2 m et l'excès sur la pente d'au moins 1 m.
   - **Blocs classés sol** : bosses du MNT d'au moins 1 m au-dessus du lissage à 5 m, à 5 m ou moins du thalweg.
   - Chaque ressaut a été jugé sur un zoom (plan et vue de côté) ; trois zooms sont joints.
4. **Souche** (`a51_stream.py`, `a51_cascade.py`, `a51_table.py`, `a51_baserate.py`) :
   - On ne garde que les **derniers retours** non-sol situés entre 0,3 et 3 m au-dessus du MNT, rastérisés à 25 cm et regroupés en composantes connexes.
   - Cible : haut du ressaut + 7,5 m N + 7,5 m E, cercle de 3 m de rayon ; on teste aussi à partir du pied du ressaut.
   - **Objet compact aux dimensions d'une souche** si :
     - au moins 4 derniers retours ;
     - hauteur de 0,8 à 2,3 m et largeur de 0,7 à 2,6 m ;
     - au moins 70 % de derniers retours dans son emprise ;
     - pas de continuation verticale : la densité de points de 0,5 à 6 m au-dessus de l'objet, dans une colonne de 0,75 m de rayon, est moins de 2 fois celle d'un anneau de 1,5 à 3,5 m autour.
   - On compte aussi les points sol dans le cercle, pour savoir si le sol y est vu, et la pente du terrain.

## 3. Visibilité de K7

![Coupes rempart → K7](A51_K7_visibilite.png)

| Observateur | Haut. | Marge, MNT sol (cible au sol) | Marge, cible +1,7 m | Obstacle (distance, position, sol) | Dépasse la visée de | K7 à relever de | Marge, MNS (cible +1,7 m) |
|---|---|---|---|---|---|---|---|
| Rue du Rempart (point A50) | 2 m | **−1,61°** | −1,56° | 1 331 m, 45.42172, 6.04379, 623 m | 38 m | 53 m | −9,17° (bâti et arbres à 22 m) |
| Rue du Rempart (point A50) | 10 m | **−1,52°** | −1,47° | idem | 36 m | 50 m | −2,61° (forêt de la croupe, 1 314 m) |
| Rue du Rempart, meilleur point (45.42978, 6.03171, extrémité est) | 2 / 10 m | **−1,57° / −1,47°** | — | idem | — | — | −2,46° au mieux sur toute la rue |
| Sommet de la motte (45.42899, 6.03100) | 2 m | **−1,91°** | −1,86° | 1 286 m, 45.42157, 6.04362, 631 m | 44 m | 62 m | −3,05° |
| Sommet de la motte | 10 m | **−1,81°** | −1,76° | 1 293 m, 45.42153, 6.04369, 632 m | 42 m | 58 m | −2,94° |
| Sommet de la tour | 25 m | **−1,63°** | −1,58° | idem | 38 m | 52 m | −2,76° |
| Contrôle sans interpolation : Rue (10 m) / motte (10 m) | | −1,52° / −1,82° | | mêmes obstacles, appuyés par 4 222 et 4 665 cellules de sol réel le long de la visée | | | |

- La fourche est encore un peu plus cachée : −1,67° (rue, 10 m) à −2,06° (motte, 2 m).
- Le long de la visée, le terrain reste 50 à 100 m sous la ligne jusqu'à 1,1 km. Il la franchit à 1,2 km, la dépasse de 25 m (rue) à 41 m (motte) vers 1,3 km, puis repasse 12 à 20 m dessous dans le creux du Rebouchet avant K7.
- L'obstacle est la croupe qui sépare le ravin du ruisseau de K2 de celui du Rebouchet.
- Sur 1,3 km, l'écart avec l'EU-DEM (−0,5 à −0,7°) représente 23 m de relief. C'est l'ordre de l'erreur de ce modèle 25 m sur une crête boisée étroite. Le LiDAR, avec 46 % de cellules réellement mesurées et une crête densément échantillonnée, prévaut.
- **Carte de visibilité** (sol nu, disque de 350 m) :
  - 23 % du disque est visible depuis la rue (2 m), 25 % depuis la motte (10 m), essentiellement le versant au nord du bras est et une tache au sud de ce bras (voir la carte, zone rose) ;
  - le sol visible le plus proche est à **71 m** de K7 (rue, 10 m) ou **85–90 m** (motte) ;
  - **aucune station du lit n'est visible** sur les quatre bras ; le bras est est rasant entre 108 et 137 m de la fourche (marge −0,00°), la branche principale à −0,26° vers 300 m ;
  - avec les arbres (MNS), **rien** n'est visible dans le disque.

## 4. Ressauts du Rebouchet autour de K7 et cibles « souche »

![K7 : ombrage LiDAR, thalwegs, ressauts, cibles](A51_K7_ombrage.png)

`s` : mètres le long du lit depuis la fourche (amont pour P, S et E ; aval pour A). « Haut » : sommet de la marche sur le thalweg (précision 1–2 m). Appui : points sol à moins de 1,5 m du lit, en haut / au pied. Cible : haut + 7,5 m N + 7,5 m E. Sol dans le cercle : points sol à moins de 3 m de la cible (densité entre parenthèses).

| Id | Bras | s | Haut du ressaut | Alt. haut → pied | Chute (excès) sur L | Appui | Dist. K7 | Nature (zoom) | Cible souche | Sol dans le cercle ; pente | Objet trouvé dans le cercle |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **P241 + P236** | principal (vers K4) | +236 à +241 | **45.41678, 6.05047** | 730,0 → 715,3 | **14,7 m** sur 9 m, dont une paroi de 10,5 m sur 4 m (8,8) | 146 / 108 | 240 m | **cascade franche**, sans aucun point dans la paroi ; c'est K4 M1 d'A11 (9,4 m) | **45.41685, 6.05057** | 23 pts (0,8/m²) ; 31° | rien de compact ; un amas de 2,8 m (branches basses) |
| P269 | principal | +269 | 45.41675, 6.05082 | 738,4 → 735,9 | 2,6 m sur 2 m (2,1) | 100 / 83 | 259 m | marche nette, 30 m au-dessus de la cascade (K4 M4 d'A11) | 45.41682, 6.05092 | 10 (0,35) ; 43° | végétation de 3 m (18 pts) |
| P223 | principal | +223 | 45.41678, 6.05024 | 711,8 → 709,8 | 2,0 m sur 2 m (1,1) | 124 / 68 | 230 m | marche sous la cascade (K4 M12 d'A11) | 45.41684, 6.05034 | 6 (0,2) ; 49° | rien |
| P145 | principal et sud | +145 | 45.41704, 6.04959 | 692,0 → 689,9 | 2,1 m sur 2 m (1,6) | 35 / 123 | 181 m | marche (K4 M5 d'A11) | 45.41711, 6.04969 | 34 (1,2) ; 13° | rien |
| P74 | principal et sud | +74 | 45.41758, 6.04910 | 674,7 → 672,5 | 2,2 m sur 2 m (1,9) | 10 / 26 | 112 m | marche (K4 M7 d'A11) | 45.41765, 6.04920 | 12 (0,4) ; 34° | rien |
| S263 | sud | +263 | 45.41603, 6.05012 | 727,2 → 721,9 | 5,3 m sur 5 m (3,8) | 23 / 19 | 301 m | goulotte raide (7 m sur 8 m), pas une paroi | 45.41609, 6.05022 | 1 (0,04) | sol invisible |
| S193 | sud | +193 | 45.41666, 6.04990 | 705,6 → 703,6 | 2,0 m sur 1 m (1,9) | 9 / 17 | 230 m | faible appui | 45.41672, 6.05000 | 18 (0,6) ; 33° | végétation de 3 m |
| E135 | **est (à gauche)** | +135 | 45.41843, 6.05065 | 714,1 → 710,5 | 3,6 m sur 3 m (2,6) | 182 / 63 | 151 m | ressaut bien appuyé, progressif (3,5 m sur 4 m) | 45.41850, 6.05075 | 23 (0,8) ; 34° | rien |
| E161 | est | +161 | 45.41844, 6.05099 | 724,8 → 717,9 | 6,9 m sur 8 m (5,1) | 14 / 46 | 177 m | probable chute, mais 7 m de lit sans aucun point | 45.41850, 6.05109 | 0 | sol invisible |
| E226 | est | +226 | 45.41861, 6.05179 | 749,5 → 746,0 | 3,4 m sur 3 m (2,1) | 12 / 17 | 239 m | faible appui | 45.41867, 6.05189 | 12 (0,4) ; 43° | rien |
| E250 | est | +250 | 45.41860, 6.05210 | 762,1 → 755,4 | 6,7 m sur 5 m (4,3) | 12 / 50 | 264 m | chute raide, points épars | 45.41867, 6.05220 | 2 (0,07) | sol invisible |
| E270 | est | +270 | 45.41862, 6.05236 | 774,0 → 767,6 | 6,4 m sur 5 m (4,0) | 26 / 2 | 284 m | chute raide, pied mal vu | 45.41868, 6.05246 | 45 (1,6) ; 39° | rien |
| E81 | est | +81 | 45.41841, 6.04995 | 685,5 → 683,0 | 2,5 m sur 2 m (1,4) | 5 / 30 | 97 m | faible appui | 45.41848, 6.05005 | 0 | sol invisible |
| E1 | est | +1 | 45.41825, 6.04899 | 662,4 → 659,7 | 2,7 m sur 2 m (2,4) | 107 / 141 | 40 m | confluence perchée : le bras est arrive 2,7 m au-dessus du lit principal | 45.41831, 6.04909 | 1 | objet de 2,65 m, hors dimensions |
| A184 + A188 | aval | +184 à +188 | 45.41937, 6.04731 | 624,0 → 617,9 | **6,1 m** sur 8 m, deux marches (1,9 + 2,1) | 30 / 172 | 145 m | double ressaut, lit bien vu | 45.41943, 6.04741 | 36 (1,3) ; 39° | rien |
| ~~A44~~ | aval | +44 | 45.41858, 6.04867 | 658,4 → 652,5 | 5,9 m | 286 / 109 | 5 m | **artefact** : le thalweg suit 13 m de plate-forme plane (le carrefour, 658,5 m) puis tombe dans le ravin (`A51_zoom_A44_plateforme.png`) | — | — | — |

Blocs classés sol (bosses du MNT, pas des marches) :

- **45.41799, 6.04904** : 2,2 m de haut, 3 m de large, 4 m du lit, 28 m en amont de la fourche, 68 m de K7. C'est la « bosse R1 » d'A11 (K4) ; rien de compact à 7,5 N / 7,5 E.
- **45.41677, 6.05047** : 1,7 m de haut, 2 m de large, au bord de la cascade.
- **45.41617, 6.05016** : 1,7 à 1,9 m de haut, 1 à 1,5 m de large, branche sud, 250 m en amont de la fourche.

Aucun n'a de souche détectable.

![Cascade de K4 : plan et coupes autour de la cible souche](A51_cascade_K4_coupes.png)

**La cascade de K4 vue de près** (`A51_cascade_K4_coupes.png`, `A51_zoom_P241_cascade.png`) :

- Le lit passe de 730 m à 719,5 m sans un seul point sol entre les deux, ce qui est la signature d'une paroi verticale ; il reste ensuite en pente forte jusqu'à 714 m.
- La cible (7,5 m N, 7,5 m E du haut) tombe sur la berge nord de la gorge, environ 7 m au-dessus du haut de la cascade (sol à environ 737 m), sous un toit de résineux continu : dans les coupes N–S et O–E, la canopée (derniers retours en rouge) est à 740–750 m et le sol n'est touché qu'en un point.
- Une souche de 1 m² n'y recevrait pas plus d'un impact. Le LiDAR ne dit donc ni oui ni non.

**Comparaison avec A11.** Les cinq marches du bras principal (P74, P145, P223, P241 et P269) sont les marches M7, M5, M12, M1 et M4 d'A11 sur le ruisseau de K4, retrouvées à 1–2 m près avec un tracé de thalweg indépendant : la détection est reproductible. La cascade passe de 9,4 m (chute « sur 3 m » d'A11) à 10,5 m de paroi, et 14,7 m en comptant le ressaut de pied.

## 5. Lecture

- **Visibilité.** Le verdict est **caché**, avec 1,5 à 1,9° de marge négative, soit 36 à 44 m de relief au-dessus de la visée, quels que soient le point du rempart (toute la rue, motte, sommet de la tour) et la hauteur de l'observateur. C'est trois fois l'écart toléré en A50, et c'est appuyé par des points sol réels. Si FAQ05-155 signifie que la clairière elle-même est visible du chemin de rempart, **K7 est exclu**. Le haut du vallon au nord du bras est (à partir de 70–90 m de K7) est visible : on peut soutenir que « l'endroit », au sens large, est dans le champ de vision, mais c'est une lecture plus faible que celle qui a fait retenir K1 (« visible du rempart sur toute sa longueur »).
- **« À senestre ».** De K7, on rejoint la fourche à 39 m au sud-sud-est.
  - En remontant (face au sud-est, dans l'axe du rayon), la branche de gauche est le bras est (ressauts de 3,6 m à E135, puis de 3,4 à 6,9 m entre E161 et E270), et la branche principale, avec la cascade, est droit devant ou à droite.
  - En descendant (face au nord-ouest), le ruisseau est à gauche du chemin : le seul ressaut est alors la double marche A184/A188 (6,1 m à 145 m).
  - La cascade de K4, de loin la roche la plus « difficile à manquer », n'est donc pas à senestre dans la lecture la plus naturelle.
- **Souche.** Aucune détection, pour 17 cibles. Avec 51 objets « de taille souche » par hectare dans la bande du ruisseau (bosquets, branches basses, jeunes résineux), une détection isolée n'aurait d'ailleurs pas eu de valeur. Le LiDAR de 2021 ne peut ni confirmer ni exclure une souche à ces endroits.

## 6. Couples roche / souche à retenir si K7 est malgré tout visité

| Rang | Roche | Cible souche (7,5 N, 7,5 E du haut) | Remarque |
|---|---|---|---|
| 1 | Cascade de K4, haut à **45.41678, 6.05047** (paroi de 10,5 m, 240 m de K7) | **45.41685, 6.05057** | berge nord à 31°, sous résineux, sol non vu ; depuis le pied (45.41679, 6.05042) la cible serait 45.41686, 6.05052 |
| 2 | E135, **45.41843, 6.05065** (3,6 m, bras de gauche, 151 m de K7) | 45.41850, 6.05075 | ressaut le mieux appuyé du bras est ; berge à 34°, rien de compact |
| 3 | A184/A188, **45.41937, 6.04731** (6,1 m en deux marches, 145 m en aval) | 45.41943, 6.04741 | ruisseau à gauche en descendant ; berge à 39°, rien de compact |
| 4 | E250/E270, 45.41860, 6.05210 et 45.41862, 6.05236 (6,4–6,7 m, bras de gauche, 265–285 m) | 45.41867, 6.05220 et 45.41868, 6.05246 | appuis faibles |
| 5 | Bloc classé sol de 2,2 m, **45.41799, 6.04904** (68 m de K7, sur la branche principale) | 45.41806, 6.04914 | seul gros bloc isolé près du lit ; rien de compact |

Aucun de ces couples n'a de souche identifiée : ce sont des **points de vérification sur place**, pas des solutions.

## 7. Limites

- Le vol date de septembre 2021, feuilles sur les arbres : une souche de coupe postérieure n'est pas dans les données, et un objet de 1 m² sous résineux reçoit au plus 1 ou 2 impacts.
- Le classement IGN des classes 3/4/5 se fait par hauteur : une souche de 1,5 m est classée « végétation moyenne ». Seule la forme du nuage la distingue d'un buisson.
- Les ressauts sont mesurés sur le profil des points sol. Là où le lit n'a pas de point sur plusieurs mètres (E161, E250, S263), la « chute » est une interpolation et la nature (paroi, goulotte ou éboulis) reste à voir sur place. Les abscisses `s` suivent le thalweg LiDAR (précision 1–2 m).
- La visibilité est calculée au sol nu, avec une réfraction standard. Un parapet ou une plate-forme plus haute que 25 m n'y changerait rien : il faudrait 50 m de plus.
- Le « point » du chemin de rempart n'est pas connu (FAQ07-268), mais toute la Rue du Rempart, la motte et la tour ont été testées : aucun ne voit K7.

## 8. Fichiers

- Figures :
  - `A51_K7_ombrage.png` : ombrage du MNT 50 cm, thalwegs, ressauts, cibles et zone visible depuis la motte ;
  - `A51_K7_visibilite.png` : coupes rue → K7 et motte → K7, MNT et MNS ;
  - `A51_cascade_K4_coupes.png` : plan et coupes de la cible de la cascade ;
  - `A51_zoom_P241_cascade.png`, `A51_zoom_A44_plateforme.png`, `A51_zoom_E135.png` : plan et vue de côté.
- Scripts `travail/scripts/` :
  - `a51_extract.py` : lecture des dalles, grilles 50 cm, points de la zone ;
  - `a51_visi.py` : remplissage, visibilité, balayage de la rue, carte de visibilité ;
  - `a51_check.py` : contrôle sans interpolation ;
  - `a51_stream.py` : thalwegs, ressauts, blocs, souches ;
  - `a51_fig.py`, `a51_cascade.py`, `a51_table.py`, `a51_baserate.py`.
- Résultats : `a51_visi.json`, `a51_stream.json`, `a51_table.json`, `a51_visible_proche.json`.
- Les dalles LAZ et les grilles intermédiaires sont dans le scratchpad de la session ; elles ne sont pas copiées.
