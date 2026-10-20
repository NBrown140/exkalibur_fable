# A68 — Tire-Loup et le lever du soleil vu du chemin de rempart

Rédigé le 20 octobre 2026. Ce rapport teste une zone finale de rechange, **plein est** de la tour d'Avalon : le bois de Tire-Loup, le ruisseau de Tapon et la crête de la Grande Côte. L'idée vient de l'estimation suivante : le soleil d'équinoxe se lèverait à 99°, au-dessus de Tire-Loup. Pour la vérifier, on refait le calcul du premier rayon sur le relief réel, au LiDAR HD. Rien n'a été modifié dans `00_SOLUTION_FINALE.md` ni dans `12_ad_vitam_aeternam.md`.

**Sources lues.**
- Rapports : `A50_E4_integration_neige_quillons.md` (en entier), `A64_troisieme_onzieme_chemin_de_croix.md`, `A66_enluminure9_etang_et_parcours_final.md`, `A28_ciel_crabe_jour_dernier.md` (résultats), `A10_statut_foncier.md`, `00_SOLUTION_FINALE.md` (narrateur, dates).
- FAQ 1 à 7 : `faq_1_a_7_transcription.txt`, entrées 01-038, 01-149, 02-038, 02-244, 03-331, 04-061, 04-101, 07-090, 07-132, 07-152, 07-163, 07-180 et 07-186.
- FAQ 8 : `scratchpad/faq8_lines.txt`, lignes 349-390, 465-466, 536-541, 797-801 et 966-1006.
- Photos : `Photos/00_preambule_amis_aventuriers.jpg`.

**Données.**
- LiDAR HD MNT, MNS et MNH à 50 cm, par l'API altimétrie de la Géoplateforme (ressource `ign_lidar_hd_mnx_mono_wld`).
- BD TOPO : tronçons, cours d'eau, lieux-dits, détails orographiques et hydrographiques.
- Cadastre Etalab : lieux-dits de Saint-Maximin (38426), Pontcharra (38314), Le Moutaret (38268), Barraux (38027), La Chapelle-du-Bard (38078), Allevard (38006) et Détrier (73099) ; parcelles de 38426.
- Parcellaire ONF (`onf.geojson`).
- Cartes et photos anciennes en WMTS : carte de Cassini (BnF), carte d'état-major 1820-1866, orthophotos 1950-1965.
- Orthophoto IGN actuelle (WMS-R) et SCAN 25.

**Scripts** (`solutions/travail/scripts/`) :

| Script | Rôle |
|---|---|
| `a68_horizon_fetch.py` | 241 profils radiaux tous les 0,5° entre 55 et 175°, de 0 à 40 km (pas de 5 m jusqu'à 5 km, puis 50 m), depuis la tour et depuis la Rue du Rempart |
| `a68_soleil.py` | position du soleil (Meeus), réfraction (Bennett, 970 hPa, 10 °C), demi-diamètre ; aucune bibliothèque externe, car astral, ephem et skyfield ne sont pas installés |
| `a68_lever.py` | horizon et premier rayon, pour chaque jour de 2026 et chaque configuration |
| `a68_analyse.py` | tables date → azimut, cibles → dates, dates candidates |
| `a68_visibilite.py` | visibilité des cibles au LiDAR, profils au pas de 2 m |
| `a68_canopee.py` | ouverture du couvert sur ±50 m autour des jonctions (MNH) |
| `a68_mnh_secteur.py`, `a68_clairieres.py` | carte MNH du secteur au pas de 10 m ; clairières et prés enclavés |
| `a68_ortho_planche.py` | orthophotos à ±100 m de chaque jonction |
| `a68_foncier.py` | parcelle cadastrale et forêt ONF |
| `a68_cartes_anciennes.py` | mosaïques WMTS |
| `a68_figures.py` | figures |

Tous les scripts se lancent avec `python3 -I`.

**Figures et données** (`solutions/travail/`) :
- `A68_horizon_lever.png` : horizon et trajectoires du soleil levant ;
- `A68_carte_secteur_est.png` : rayons, jonctions, ruisseaux, forêt communale ;
- `A68_ortho_jonctions_J12_J23.jpg` et `A68_ortho_jonctions_J24_J35.jpg` : planches d'orthophotos (cercle jaune de 15 m, cyan de 50 m) ;
- `A68_cassini.jpg` et `A68_etat_major.jpg` : cartes anciennes ;
- `A68_lever_soleil_2026.csv` : azimut du premier rayon pour les 365 jours, cinq configurations ;
- `A68_tables.json`, `A68_visibilite_lidar.json`, `A68_canopee_jonctions.json`, `A68_foncier.json`.

## 0. Résultats en bref

1. **L'estimation de départ (crête à 9°, d'où 99° à l'équinoxe) est fausse.** Au LiDAR, l'horizon vu de la tour est à **11,9° vers 98,5°** et à **12,9° vers 103°**. Le relief qui fait écran est la ligne Côte Rochat – le Rat, à 2,9-3,1 km et 1 075-1 100 m d'altitude. Tire-Loup, lui, est au premier plan, à 1,6 km. Résultat : **à l'équinoxe, le premier rayon sort à 102,7-103,8°**, et non à 99°. Le 21 mars donne 102,7° (sol nu) ou 103,2° (arbres compris) ; le 20 mars 2026 donne 103,4-103,8°. L'équinoxe d'automne donne la même chose, à 0,3° près.
2. **Les dates où le soleil se lève sur Tire-Loup** (point BD TOPO, 98,6° depuis la tour) sont les **26-27 mars et 16-17 septembre**. Le 25 mars (Annonciation) tombe à 1° près (99,4-99,9°). Pour le lieu-dit cadastral « Tire Loup et les Taches » (100,8°), ce sont les 23-24 mars et 19-20 septembre. Autres cibles, depuis la tour :

   | Cible | Azimut | Dates |
   |---|---|---|
   | K1 | 126,5° | 13-15 févr. ; 27-28 oct. |
   | N1 | 125,9° | 14-16 févr. ; 26-28 oct. |
   | K4 | 129,4° | 7-9 févr. ; 1er-3 nov. (Toussaint à 0,5-0,9°) |
   | la Grande Côte | 109,2° | 11-12 mars ; 1er-2 oct. |
   | le Crêt Brûlé | 130,9° | 5-6 févr. ; 4-6 nov. |

   Chaque jour décale le point visé d'environ 0,7° près des équinoxes, et de 0,25 à 0,5° en février-mars et en octobre-novembre. Pour viser une cible à ±20 m, il faut donc **une date exacte au jour près**.
3. **Par rapport à A50** (EU-DEM 25 m, sans arbres), l'hiver est confirmé à 0,4° près : Chandeleur 132,5° (A50 : 132,5°), Toussaint 128,5-128,9° (A50 : 128,9°). En revanche, A50 sous-estimait de **1,3°** l'équinoxe (101,4° contre 102,7°) et le solstice (147,4° contre 148,7°). Les arbres de la crête (MNS) ajoutent +0,4 à +0,5° ; monter de 10 à 25 m d'observateur retire 0,2 à 0,4°.
4. **Le rayon d'équinoxe vu de la tour (102,7-103,8°) ne passe sur aucune jonction recevable entre 0,9 et 2,6 km.** Il croise le bois de Tire-Loup 60 à 90 m au sud du centre du lieu-dit, puis passe à 90-130 m du bout de la piste forestière du Tapon (J30-J31). Ces deux jonctions sont **cachées de 2,7 à 2,8°** au LiDAR, derrière l'éperon de Tire-Loup. Depuis la Rue du Rempart, la tour étant 3° plus à droite, le même rayon tombe pile sur J30 (écart de 2 à 32 m) et sur le centre du lieu-dit. Mais la rue elle-même ne voit pas l'est : les maisons et les arbres la masquent de 6° au MNS.
5. **Le secteur 85-112° jusqu'à 2,6 km compte 40 jonctions.** Aucune n'est à la fois **visible** (LiDAR MNT), **dans une clairière visible du ciel**, à **moins de 150 m d'un ruisseau** et à **plus de 100 m d'un bâtiment** :
   - les jonctions à découvert (J00-J21) sont dans les hameaux, à 2-81 m d'une maison ;
   - en forêt, les rares ouvertures sont des élargissements de piste : J23 (1 100 m², caché de 0,16°) et J30-J31 (700 m², cachés de 2,7°) ;
   - J28 est une simple saignée de piste ;
   - le reste est sous futaie fermée (MNH de 11 à 30 m au point).

   Le bois de Tire-Loup lui-même est une futaie de 28-30 m, sans aucune trouée dans un rayon de 50 m. **Il n'y a ni clairière ni pré enclavé** dans le secteur, à part la tranchée de la ligne à haute tension (vers 45.4279 N, 6.0495 E, sans jonction à moins de 130 m, à 350 m du ruisseau). C'est la même ligne que celle de K1.
6. **Statut foncier.** Tire-Loup, J23, J24 et J28 sont sur de petites parcelles cadastrales (B 39, B 41, B 68, A 335, A 458), hors régime forestier, donc probablement privées. La forêt communale de Saint-Maximin (parcelles ONF A, F et H) ne commence qu'à 2,3 km, vers J34, J35, J36, J37 et J38. Ces jonctions sont soit sous futaie fermée à 230 m du ruisseau (J34, J35), soit cachées (J36-J38).
7. **Toponymes.** Aucun lieu-dit actuel ou ancien du secteur ne fait écho à l'étoile, à l'arc-en-ciel, à l'âne, à l'ancre, au diamant, à la lune ou au pommier. Le seul « Pommier » est à Allevard, à 5 km au sud (azimut 150°). Le « loup » n'apparaît qu'à Tire-Loup ; ni Cassini ni l'état-major ne portent ce nom. Le « la Mars » de Cassini, près d'Avalon, désigne le marais (l'étang du Vivier), pas la planète. Cassini porte aussi une « Croix » qui correspond au lieu-dit actuel « Croix-Saint-André » (119°). L'étymologie de Tire-Loup n'est attestée par aucune source trouvée : piège ou battue (« tirer » le loup), ou montée raide (« tire », comme dans *tire-cul*).
8. **Le ciel de l'enluminure 9 ne code pas, seul, une date qui désigne un point.**
   - La lecture A66 (sept jours, de mardi à lundi) donne des jours de la semaine. Ils n'ont pas d'azimut de lever.
   - La lecture A28 (zodiaque, Poissons) donne le dernier jour des Poissons, soit l'équinoxe. Son rayon (102,7-103,8°) traverse le secteur Tire-Loup – Tapon sans y trouver de clairière visible : c'est la seule lecture qui produit un rayon, et elle échoue sur le terrain.
   - Les lectures par les fêtes sont fragiles : l'âne pour les Rameaux, saint Loup le 1er septembre, l'étoile pour l'Épiphanie. Les fêtes mobiles dépendent de l'année, et n'importe quelle cible du secteur correspond à une date dans chaque saison. Une coïncidence date-cible ne prouve donc rien si la date n'est pas imposée par le texte.

**Verdict** (§ 9) :
- **zone finale plein est (Tire-Loup / Tapon / Grande Côte) : 8 %** ;
- **vallon du Rebouchet (K1-K4-N1) : 55 %** ;
- ailleurs : 37 %.

Le lever du soleil n'apporte pas la preuve qui manquait à l'est. Il confirme au contraire qu'on n'y trouve aucun point qui cumule visibilité, clairière, ruisseau et éloignement des maisons.

![Horizon et premier rayon](A68_horizon_lever.png)

## 1. Ce que A68 ajoute à A50

| Point | A50 (19 oct.) | A68 |
|---|---|---|
| Modèle de relief | EU-DEM 25 m, sans arbres | **LiDAR HD 50 cm, MNT (sol nu) et MNS (arbres)**, profils au pas de 5 m jusqu'à 5 km |
| Rayons | tous les 2°, de 90 à 164° | **tous les 0,5°, de 55 à 175°**, de 0 à 40 km |
| Observateur | Rue du Rempart, 389 m | **sommet de la motte** (LiDAR : 408,1 m à 45.42892, 6.03100), à +10 et +25 m ; Rue du Rempart à +1,7 m |
| Soleil | PyEphem | formules de Meeus recodées ; réfraction de Bennett (970 hPa, 10 °C) ; demi-diamètre ; bord supérieur ; pas de 20 s puis de 1 s |
| Sortie | 20 dates | **365 jours × 5 configurations** (`A68_lever_soleil_2026.csv`), cibles → dates, 32 dates candidates dont les dates juliennes de 1503-1524 |
| Visibilité | MNT 25 m | **profil LiDAR au pas de 2 m** pour 47 points, sol nu et arbres compris |
| Secteur est | non traité | 40 jonctions, orthophotos, MNH, clairières, foncier, toponymes, cartes anciennes |

## 2. Méthode et précision

- **Horizon.** Pour chaque azimut, on prend l'angle maximal de (z − z_obs − d²(1 − k)/2R)/d, avec k = 0,13 pour la réfraction terrestre. On ignore les obstacles à moins de 60 m (motte, arbres du pied, maisons) : depuis le sommet de la tour, l'observateur les domine.
- **Premier rayon.** C'est le premier instant où la hauteur apparente du bord supérieur du soleil (hauteur vraie, plus la réfraction, plus le demi-diamètre) atteint l'horizon interpolé à l'azimut du soleil.
- **Contrôles.** Lever sur horizon plat le 20 mars 2026 : 89,3° à 05:39 UT. Équinoxe d'automne : écart de 0,1 à 0,5° avec le printemps, cohérent avec la déclinaison du jour. Hiver identique à A50 à 0,4° près.
- **Incertitudes.**

  | Source | Effet sur l'azimut |
  |---|---|
  | MNT ou MNS (arbres de la crête) | 0,4 à 0,5° |
  | Hauteur de l'observateur (+10 ou +25 m) | 0,2 à 0,4° |
  | Origine (tour ou Rue du Rempart) | 0,1 à 0,7° sur le premier rayon, mais **2 à 4° sur l'azimut des cibles** |
  | Réfraction anormale à 12-15° de hauteur | moins de 0,05° |
  | Total sur la date-cible | environ ±1 jour près des équinoxes, ±2 jours en février et en novembre |

- **Horizon mesuré** (tour +10 m), sol nu puis arbres compris :

  | Azimut | 60° | 80° | 90° | 98,5° | 103° | 110° | 120° | 126,5° | 140° | 148,5° | 155° |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | Sol nu | 3,5° | 6,6° | 10,0° | 11,9° | 12,9° | 13,4° | 15,1° | 14,6° | 14,5° | 15,2° | 14,1° |
  | Arbres | 3,5° | 7,0° | 10,5° | 12,2° | 13,3° | 13,8° | 15,6° | 15,0° | 14,9° | 15,5° | 14,6° |

  Entre 60 et 72°, l'horizon est lointain : massifs à 15-31 km, 1 300-2 400 m d'altitude. À partir de 76°, c'est la crête proche, à 2,7-3,2 km.
- **Ombre.** Au moment du premier rayon vu de la tour, tout le terrain situé sous la visée est encore à l'ombre de la crête. Le rayon qui frôle la crête à 3 km passe à 220 m au-dessus du Tapon (J30, 657 m d'altitude, visée à 878 m). « Illuminé par l'astre glorieux qui magnifiait le ruisseau » ne peut donc pas décrire l'instant du premier rayon. Cela vaut pour l'est comme pour le Rebouchet.

## 3. Date → azimut du premier rayon (2026)

Azimut en degrés depuis le sommet de la motte. Heure UT, ajouter 1 h en hiver et 2 h en été.

| Date | Tour +10, sol nu | Tour +10, arbres | Tour +25, arbres | Rue +1,7, sol nu | Heure (tour +10, arbres) |
|---|---|---|---|---|---|
| 1er janv. | 148,0 | 148,5 | 148,2 | 148,3 | 09:26 |
| 11 janv. | 145,0 | 146,0 | 145,3 | 144,3 | 09:21 |
| 21 janv. | 138,4 | 139,9 | 138,8 | 138,5 | 09:01 |
| 1er févr. | 133,0 | 133,4 | 133,0 | 133,4 | 08:39 |
| 11 févr. | 128,0 | 128,3 | 128,1 | 128,1 | 08:24 |
| 21 févr. | 122,5 | 123,1 | 122,7 | 123,0 | 08:08 |
| 1er mars | 116,3 | 116,9 | 116,3 | 116,2 | 07:45 |
| 11 mars | 109,1 | 109,7 | 109,4 | 109,4 | 07:19 |
| 21 mars | 102,7 | 103,2 | 102,8 | 102,6 | 06:56 |
| 1er avr. | 94,5 | 94,9 | 94,6 | 94,6 | 06:25 |
| 11 avr. | 87,1 | 87,4 | 87,2 | 87,1 | 05:55 |
| 21 avr. | 79,0 | 79,7 | 79,3 | 78,6 | 05:23 |
| 1er mai | 72,0 | 72,1 | 72,0 | 72,1 | 04:51 |
| 21 mai | 63,0 | 63,0 | 63,0 | 63,1 | 04:18 |
| 21 juin | 59,3 | 59,3 | 59,3 | 59,4 | 04:15 |
| 21 juil. | 62,6 | 62,7 | 62,6 | 62,7 | 04:27 |
| 11 août | 71,7 | 71,7 | 71,7 | 71,8 | 04:58 |
| 21 août | 78,4 | 79,2 | 78,7 | 78,2 | 05:26 |
| 1er sept. | 87,2 | 87,6 | 87,3 | 87,3 | 05:55 |
| 11 sept. | 94,5 | 95,0 | 94,6 | 94,7 | 06:18 |
| 21 sept. | 102,0 | 102,5 | 102,1 | 101,7 | 06:40 |
| 1er oct. | 108,4 | 108,9 | 108,6 | 108,7 | 06:57 |
| 11 oct. | 115,4 | 115,8 | 115,5 | 115,3 | 07:16 |
| 21 oct. | 122,8 | 123,4 | 123,0 | 123,5 | 07:40 |
| 1er nov. | 128,5 | 128,9 | 128,6 | 129,2 | 07:55 |
| 11 nov. | 133,6 | 133,9 | 133,6 | 134,1 | 08:11 |
| 21 nov. | 138,7 | 140,1 | 139,3 | 138,6 | 08:36 |
| 1er déc. | 145,2 | 146,1 | 145,4 | 144,5 | 09:03 |
| 21 déc. | 148,7 | 149,2 | 148,8 | 149,2 | 09:23 |

Le premier rayon balaie de **59,3° (solstice d'été)** à **149,2° (solstice d'hiver)**. Le passage de l'horizon lointain à la crête proche, vers 75°, accélère le balayage d'avril et d'août.

## 4. Cibles → dates

Écart toléré : ±0,5°. La distance est donnée depuis la tour (« d »).

| Cible | Az. depuis la tour (d) | Dates (tour +10, sol nu / arbres) | Az. depuis la rue | Dates (rue) |
|---|---|---|---|---|
| **Tire-Loup (BD TOPO, 45.42679, 6.05105)** | **98,6° (1 584 m)** | **26-27 mars ; 16-17 sept.** | 102,0° | 22 mars ; 21-22 sept. |
| Tire-Loup (lieu-dit cadastral, 45.42589, 6.05370) | 100,8° (1 805 m) | 23-24 mars ; 19-20 sept. | 103,8° | **19-20 mars ; 23-24 sept. (équinoxe)** |
| J23, piste de Tire-Loup | 96,7° (1 870 m) | 29-30 mars ; 13-14 sept. | 99,7° | 25 mars ; 18 sept. |
| J30, bout de piste sur le Tapon | 100,3° (2 133 m) | 24-25 mars ; 18-19 sept. | 102,9° | **21 mars ; 22 sept.** |
| J28, saignée de piste | 92,7° (2 059 m) | 3-4 avr. ; 8 sept. | 95,3° | 31 mars ; 12 sept. |
| Ruisseau de Tapon (point BD TOPO) | 87,4° (1 786 m) | 10-11 avr. ; 31 août-2 sept. | 90,4° | 6 avr. ; 6 sept. |
| Côte Rochat (crête) | 94,4° (2 450 m) | 1er-2 avr. ; 10-11 sept. | 96,7° | 29 mars ; 14 sept. |
| la Grande Côte (crête) | 109,2° (1 753 m) | 11-12 mars ; 1er-2 oct. | 112,2° | 7 mars ; 6-7 oct. |
| Croix-Saint-André (lieu-dit) | 119,3° (2 590 m) | 26-27 févr. ; 14-16 oct. | 121,3° | 23 févr. ; 18 oct. |
| K2 | 120,2° (1 521 m) | 25-26 févr. ; 15-17 oct. | 123,4° | 20-21 févr. ; 21 oct. |
| N1 | 125,9° (2 395 m) | 14-16 févr. ; 26-28 oct. | 127,8° | 11-12 févr. ; 30 oct. |
| K1 | 126,5° (1 036 m) | 13-15 févr. ; 27-28 oct. | 131,0° | 5-6 févr. ; 5-6 nov. |
| K4 | 129,4° (2 074 m) | 7-9 févr. ; 1er-3 nov. | 131,6° | 4-5 févr. ; 6-7 nov. |
| K7 | 129,7° (1 801 m) | 7-8 févr. ; 2-4 nov. | 132,3° | 3 févr. ; 7-8 nov. |
| le Crêt Brûlé | 130,9° (2 747 m) | 5-6 févr. ; 4-6 nov. | 132,5° | 2-3 févr. ; 8 nov. |

## 5. Dates candidates du « jour dernier » ou « premier jour »

Premier rayon depuis la tour à +10 m (sol nu / arbres). Les dates juliennes sont calculées dans leur année ; on donne entre parenthèses la date grégorienne correspondante.

| Date | Azimut | Ce qu'il y a sur le rayon (0,9-2,6 km, ±60 m) |
|---|---|---|
| 1er janv. / 31 déc. | 148,0-148,6° | versant sud du Rebouchet, rien de visible (A50 § 3) |
| Épiphanie (étoile) | 147,0-147,5° | idem |
| Chandeleur | 132,5-133,0° | K1 à −31 m, K4 à −37 m (A50) |
| Équinoxe de printemps 2025 / 2026 | 103,2-103,6° / 103,4-103,8° | aucune jonction ; J30 à 90-130 m ; le lieu-dit Tire-Loup à 60-95 m |
| 21 mars (équinoxe du comput) | 102,7-103,2° | idem |
| Annonciation, 25 mars | 99,4-99,9° | **Tire-Loup (BD TOPO) à 22-36 m** : futaie de 29 m, pas de jonction |
| Rameaux 2026 (29 mars) | 96,5-97,0° | J23 à moins de 10 m (caché de 0,16°) |
| Vendredi saint / Pâques 2026 | 93,2-93,7° / 91,3-91,9° | J28 à 18-36 m (Vendredi saint) ; J22 à 25-43 m (Pâques) |
| Rameaux / Vendredi saint / Pâques 2025 | 85,5 / 81,5 / 79,6° | hameaux des Bruns et des Ripellets |
| 22 mai 2025 (remise des coffrets) | 62,7° | hors secteur, horizon lointain |
| Solstice d'été / Saint-Jean | 59,3-59,4° | hors secteur |
| Saint Loup de Troyes (29 juill.) / de Sens (1er sept.) | 65,9° / 87,2-87,6° | 1er sept. : le point « Ruisseau de Tapon » de la BD TOPO (87,4°), pas de jonction |
| Équinoxe d'automne 2025 / 2026 | 102,8-103,3° / 103,3-103,8° | comme au printemps |
| Toussaint | 128,5-128,9° | K4 à 0,5-0,9° (18-33 m) ; K1 à 2° |
| Saint André (30 nov.) | 144,5-145,6° | sans rapport avec le lieu-dit Croix-Saint-André (119°) |
| Solstice d'hiver / Noël | 148,7-149,2° | rien (A50) |
| Mort de Bayard, 30 avril 1524 julien (10 mai grég.) | 67,9° | hors secteur, horizon lointain (Belledonne nord) |
| Vendredi saint 1524, 25 mars julien (4 avr. grég.) | 92,6-93,3° | **J28 à 0-22 m** (visible +0,25°, eau 94 m, bâti 292 m, mais simple saignée de piste, parcelle A 458) ; J22 à 65-85 m |
| Pâques 1524, 27 mars julien (6 avr. grég.) | 91,0-91,4° | J22 à 15-28 m (sous futaie, bâti à 19 m) |
| Marignan, 14 sept. 1515 julien (24 sept.) | 103,1-103,6° | comme l'équinoxe |
| Mézières, levée du siège le 27 sept. 1521 julien (7 oct.) | 111,9-112,3° | flanc nord de la Grande Côte, jonctions cachées |
| Garigliano, 29 déc. 1503 julien (8 janv. 1504) | 146,9-147,5° | rien |

La seule coïncidence notable est celle du **Vendredi saint 1524**, le « jour de honte » de `00` pris dans l'année de la mort de Bayard. Son premier rayon passe sur **J28** à moins de 22 m. J28 est visible au LiDAR (+0,25°), à 94 m de l'eau et à 292 m du bâti. Mais ce n'est qu'une saignée de piste de 5 à 8 m sous futaie, sur la parcelle A 458, sans statut public connu. En 2025 et 2026, le Vendredi saint tombe ailleurs (81,5° et 93,2°). À noter, sans plus.

Les dates de parution n'apportent rien. La chasse a été livrée d'un bloc en mai 2025, et la date du 22 mai n'a pas été choisie par l'auteur (FAQ01-080, 02-038). FAQ01-149 dit : « vous aurez uniquement besoin de ce qu'il y a dans les énigmes ». FAQ 8 précise que le jour dernier n'est « pas particulièrement » lié à une date de sortie.

Le préambule « Amis aventuriers » (« voir le soleil mourir à l'horizon… le voir renaître… l'astre immortel qui réveille les fleurs… la lune qui berce la mer… je monterai haut dans le ciel, où le soleil ne me quittera plus ») évoque l'aube et le printemps, sans date. La « pomme au bord de l'eau » rejoint le pommier d'or du ciel et l'étang de l'enluminure 9, pas une date.

## 6. Le secteur Tire-Loup / Tapon / Grande Côte (85-112°, jusqu'à 2,6 km)

### 6.1 Les 40 jonctions de `a64_jonctions.json`

Colonnes :
- « Vis. » : marge de visibilité depuis la tour à +10 m, en degrés, sur une cible au sol +1,5 m. Premier chiffre : LiDAR MNT (sol nu). Second : MNS (arbres compris ; il est négatif sous couvert, à cause des arbres de la cible elle-même).
- « Trouée » : surface ouverte (MNH < 3 m) reliée au point.
- « MNH » : hauteur du couvert au point.

Jonctions de village, J00-J14 et J16-J19 : routes et maisons à 2-81 m, toutes visibles et à découvert. Elles sont exclues par FAQ05-107.

| Id | Coordonnées | d (m) / az. | Branches | Eau (m) | Bâti (m) | Vis. | Trouée | MNH | Parcelle / ONF |
|---|---|---|---|---|---|---|---|---|---|
| J15 | 45.42531, 6.04709 | 1 320 / 107,7° | 3 chemins | 300 | 266 | +0,27 / −0,57 | 0 | 17 m | B 617 / non |
| J20 | 45.42455, 6.05018 | 1 575 / 108,0° | 2 pistes + sentier | 378 | 223 | +0,17 / −0,52 | 168 | 20 m | B 126 / non |
| J21 | 45.43030, 6.05118 | 1 584 / 84,4° | chemin + 2 routes | 148 | 37 | +0,11 | pré | 13 m | voirie (hameau du Crêt) |
| J22 | 45.42878, 6.05346 | 1 755 / 90,5° | 2 chemins + 2 sentiers | 120 | 19 | +0,09 / −0,51 | 4 | 21 m | B 842 / non |
| **J23** | **45.42695, 6.05477** | **1 870 / 96,7°** | 5 (piste, chemin, sentiers) | 138 | 203 | **−0,16** / −1,08 | **1 144** | 0 | B 39 / non |
| J24 | 45.42907, 6.05576 | 1 934 / 89,5° | chemin + 2 sentiers | **42** | 169 | +0,15 / −0,83 | 0 | 24 m | A 335 / non |
| J25-J27 | 45.4238-45.4229, 6.0546-6.0559 | 1 960-2 030 / 106-110° | chemins | 170-246 | 404-459 | −0,7 à −1,5 | ≤ 272 | 12-27 m | B 148, B 150 / non |
| **J28** | 45.42805, 6.05732 | 2 059 / 92,7° | 2 pistes + sentier | 94 | 292 | **+0,25** / −0,35 | 508 (saignée de piste) | 0 | A 458 / non |
| J29 | 45.42389, 6.05695 | 2 103 / 105,4° | 3 chemins | 95 | 512 | −2,31 | 16 | 24 m | B 155 / non |
| **J30** | 45.42548, 6.05786 | 2 133 / 100,3° | 2 pistes + sentier (bout de piste) | **1 (Tapon)** | 479 | **−2,80** | 712 | 0 | voirie ; ONF à 43 m |
| J31 | 45.42557, 6.05800 | 2 142 / 100,0° | idem | 13 | 480 | −2,67 | 680 | 0 | A 479 ; ONF à 44 m |
| J32 | 45.42253, 6.05704 | 2 155 / 109,3° | chemins | 51 | 612 | −2,82 | 140 | 18 m | B 155 / non |
| J33 | 45.42683, 6.05914 | 2 211 / 96,0° | 3 sentiers | 145 | 472 | +0,19 / −0,41 | 0 | 11 m | A 470 / non |
| J34 | 45.42906, 6.06042 | 2 298 / 89,6° | 3 chemins | 231 | 389 | +0,02 / −0,49 | 0 | 18 m | A 411 / **forêt communale de Saint-Maximin, parcelle A** |
| J35 | 45.42797, 6.06116 | 2 359 / 92,6° | 3 chemins | 238 | 520 | +0,06 / −0,66 | 0 | 15 m | A 411 / **forêt communale, A** |
| J36 | 45.42321, 6.06032 | 2 377 / 105,5° | 3 sentiers | 22 | 999 | −2,92 | 380 | 13 m | A 500 / **forêt communale, F** |
| J37 | 45.43021, 6.06173 | 2 405 / 86,6° | chemins | 70 | 310 | −0,78 | 12 | 16 m | A 410 / **forêt communale, A** |
| J38 | 45.42077, 6.06041 | 2 470 / 111,5° | 3 sentiers | 6 | 999 | −2,73 | 372 | 20 m | A 1303 / **forêt communale, H** |
| J39 | 45.42618, 6.06345 | 2 553 / 96,9° | chemins | 37 | 624 | −0,07 / −0,59 | 0 | 15 m | A 431 ; ONF à 42 m |
| *Tire-Loup (BD TOPO)* | 45.42679, 6.05105 | 1 584 / 98,6° | pas de jonction | — | — | +0,33 / −0,79 | **0** | **30 m** | B 68 / non |
| *Tire-Loup (lieu-dit)* | 45.42589, 6.05370 | 1 805 / 100,8° | — | — | — | +0,26 / −0,79 | — | — | B 41 / non |
| *Tapon (point BD TOPO)* | 45.42965, 6.05384 | 1 786 / 87,4° | — | 0 | — | +0,07 / −0,71 | — | — | B 841 / non |

Pour comparaison, avec la même méthode LiDAR :

| Point | Vis. (sol nu) | Trouée | MNH au point | Remarque |
|---|---|---|---|---|
| K1 | +0,33° | 0 | 25 m | voir ci-dessous |
| K2 | +0,20° | 60 m² | — | |
| **K4** | **−0,15°** | 72 m² | — | caché de justesse : à revoir |
| N1 | +0,21° | 0 | — | |

Remarque sur K1 : le LiDAR ne voit **aucune ouverture** à moins de 50 m, alors que l'orthophoto actuelle montre la tranchée de la ligne haute tension, fraîchement coupée, à 25-40 m à l'ouest. Le relevé LiDAR est antérieur à l'abattage. Une « clairière vue du ciel » au sens de FAQ07-078 peut donc être récente.

**Filtre strict** (visible au sol nu, eau ≤ 150 m, bâti ≥ 100 m, trouée ≥ 300 m²) : seul **J28** passe. Or J28 n'est qu'une saignée de 5 à 8 m le long d'une piste, sous futaie ; ce n'est pas une clairière (planche J24-J35). En relâchant la visibilité, on ajoute **J23**, élargissement de piste ou place de dépôt de 1 100 m², caché de 0,16°, et **J30-J31**, bout de piste sur le Tapon, cachés de 2,7°. Aucun de ces trois points n'est sur un terrain public identifié.

### 6.2 Clairières et prés enclavés (MNH au pas de 10 m, secteur de 1,6 × 2,3 km)

On cherche les taches ouvertes (MNH < 2 m) de 200 m² et plus, entourées de bois à 80 % au moins, entre 85 et 112° et entre 900 et 2 600 m. On en trouve 40, dont 37 de 200 à 500 m² : ce sont des trouées de chablis ou des tronçons de piste. Les trois plus grandes :

| Rang | Position | Surface | Ce que c'est (orthophoto) |
|---|---|---|---|
| 1 | 45.42688, 6.05508 | 1 100 m² | **J23**, élargissement de piste |
| 2 | 45.42954, 6.04396 | 900 m² | route et lisière des Rojons |
| 3 | 45.42788, 6.04954 | 800 m² | **tranchée de la ligne haute tension**, avec pylône, à 350 m du cours d'eau nommé et 130 m de la jonction la plus proche |

Il n'y a donc **aucune vraie clairière** dans le secteur est. Les orthophotos de 1950-1965 montrent le même massif boisé continu sur Tire-Loup. Deux ouvertures anciennes apparaissent plus au sud : une trouée ronde vers 45.419, 6.049, près de K7 (à ±50 m, calage approché) ; et une coupe vers 45.418-45.420, 6.051-6.055, au Rebouchet et au Grand Adret.

### 6.3 Le ruisseau de Tapon

Le ruisseau de Tapon (BD TOPO, 2,2 km) naît vers 45.4207 N, 6.0603 E, sous la crête du Rat. Il descend vers le nord en longeant l'ouest de Côte Rochat, passe au bout de la piste J30-J31, puis rejoint la plaine vers 45.4375 N. Le rayon d'équinoxe vu de la tour le croise vers 2,15 km, mais toute la combe est cachée du rempart. La marge de visibilité est de −2,3 à −2,9° pour J29, J30, J31 et J36, soit 80 à 100 m de relief qui dépassent la visée. On trouve des jonctions visibles près de l'eau (J22, J24, à 42-120 m), mais elles sont sous futaie fermée.

## 7. Toponymes

**Cadastre.** On a relevé 869 lieux-dits sur sept communes. Mots cherchés : loup, étoile, arc, âne, ancre, diamant, lune, pomme, soleil, aube, levant, source, roche, chêne, croix, et d'autres.

| Lieu-dit | Commune | Azimut, distance | Commentaire |
|---|---|---|---|
| TIRE LOUP ET LES TACHES | Saint-Maximin | 100,8°, 1,8 km | seul « loup » du secteur ; BD TOPO « Tire-Loup », bois |
| LES LOSIERES ET LA CROISE | Saint-Maximin | 110,7°, 1,4 km | « croisée » des chemins ? J15, 3 chemins, est à 120 m, mais à 300 m de l'eau et sans clairière |
| LE SOUILLET ET CROIX-SAINT-ANDRE | Saint-Maximin | 119,3°, 2,6 km | la « Croix » de Cassini |
| COTE ROCHAT, LE ROCHAT, AU ROCHAT | Saint-Maximin, Le Moutaret | 84°, 94° | « roche » |
| LE CHENE LA ROCHE ET LE VIVIER | Saint-Maximin | 124°, 126 m | l'étang (A66) |
| POMMIER | Allevard | 150°, 5 km | seul « pommier » ; hors champ, sans clairière connue |
| POMMIER BOUCHARD | La Chapelle-du-Bard | 7,5 km | hors secteur |

Aucun lieu-dit ne correspond à l'étoile, à l'arc-en-ciel, à l'âne, à l'ancre, au diamant ou à la lune. « Le Grand Arc » et « Merlin » (BD TOPO, Pontcharra et Saint-Maximin) sont des quartiers ou hameaux récents, au nord (32° et 314°).

**Cartes anciennes.**
- **Carte de Cassini** (`A68_cassini.jpg`) : Avalon, la Tour d'Avalon, les Rougeons (Rojons), les Brons (Bruns), le Repellet (Ripellets), Arpidon (Repidon), le Mouret, la Chena, et :
  - **« la Mars »**, entre la tour et Repidon : une fois corrigé le décalage de la carte (environ +0,008° en longitude et +0,004° en latitude, mesuré sur Avalon), ce nom tombe sur le marais d'Avallon et l'étang du Vivier. C'est le marais, pas Mars ;
  - **« Croix »**, en forêt, à l'est : position corrigée près du lieu-dit Croix-Saint-André.

  **Tire-Loup ne figure pas** sur Cassini.
- **Carte d'état-major 1820-1866** (`A68_etat_major.jpg`) : aucun nom dans le massif boisé à l'est des Rojons. Le versant est figuré en hachures et la forêt en vert. Pas de clairière dessinée à Tire-Loup.

**Origine du nom Tire-Loup.** Aucune source ne traite de ce lieu-dit. Le nom n'est attesté ni sur Cassini ni sur l'état-major ; il apparaît au cadastre rénové et à la BD TOPO. Deux lectures habituelles pour ce type de composé :
- **« là où l'on tire (abat) les loups »** : poste de battue ou piège, comme les « Fosse-aux-Loups » et « Trou-du-Loup » ; en toponymie, les loups sont souvent associés aux carrefours forestiers et aux points d'eau ;
- **« tire » au sens de raidillon** (*tire-cul*, *tire-bœuf*) : un chemin que même le loup peine à monter.

Rien ne relie ce nom à une date ou à un astre. Le seul lien avec la chasse serait le loup du ciel de l'enluminure 9 (« c'était important que ce soit un loup », FAQ 8). Mais ce loup est apparié à un glyphe (« une seule chose » par paire), ce qui le désigne plutôt comme un code (Mars, A66) que comme un nom de lieu.

## 8. Le ciel de l'enluminure 9 peut-il donner une date qui désigne un endroit ?

| Lecture | Ce qu'elle produit | Rayon de lever | Test sur le terrain | Confiance que ce soit le mécanisme de l'auteur |
|---|---|---|---|---|
| **A66** : sept astres = sept jours, de mardi à lundi ; l'arbre = dimanche, « dernier jour = premier jour » | des jours de la semaine | **aucun** (un jour de semaine n'a pas d'azimut) | sans objet | 30 % comme décodage du ciel ; **0 %** comme source de direction |
| **A28** : zodiaque, les deux poissons = 12e signe ; dernier jour des Poissons = premier jour du Bélier | **l'équinoxe** (20-21 mars), date sans année, « architecture de la chasse » (12 énigmes = 12 signes) | 102,7-103,8° (tour) | traverse Tire-Loup et le Tapon sans jonction visible ni clairière ; touche J30 (caché de 2,7°) depuis la rue | 20 % comme lecture du « jour dernier » ; **5 %** comme direction de la clairière |
| Fêtes tirées des symboles : âne = Rameaux, étoile = Épiphanie, loup = saint Loup, croissant = comput pascal | dates mobiles ou multiples | 147° (Épiphanie), 96,5° (Rameaux 2026), 87,4° (1er sept.) | coïncidences de 1° avec J23 et avec le point « Tapon », mais 2025 et 2026 donnent des rayons différents | 3 % |
| Chandeleur ou Toussaint (A50, neige d'E4) | date d'hiver | 132,5° / 128,5° | enfile le ravin du Rebouchet, K1 et K4 | 15 % (inchangé par rapport à A50/A51) |

Ce que disent les FAQ :
- l'astre glorieux donne « une relation avec le ciel pour trouver la direction » (07-152), mais l'auteur ne « parlera pas de direction en tant que telle » (07-132) et demande de ne pas être « obnubilé par la direction de l'astre » (07-180) ;
- le « jour dernier » sert à la boussole des huit derniers pas (texte d'E12), et on le trouve « sans lever la tête » (FAQ 8) ;
- le ciel de l'enluminure 9 sert « en fin de jeu » (07-198).

Le plus économe est donc de lire **le ciel comme le « jour dernier » des huit pas** (équinoxe, plein est, A28 et A66), et **l'astre glorieux** comme une simple orientation générale vers le lever : le ravin éclairé, vu du rempart. Ce n'est pas un azimut précis. Avec cette lecture, la date n'a pas à pointer une clairière, et l'échec de l'est (§ 6) ne contredit rien.

## 9. Verdict

| Proposition | Confiance | Pourquoi |
|---|---|---|
| La zone finale est **plein est** (Tire-Loup / Tapon / Grande Côte, 85-112°) | **8 %** | aucune jonction visible en clairière près d'un ruisseau et loin des maisons ; Tire-Loup est une futaie fermée de 30 m ; la combe du Tapon est cachée de 2,3 à 2,9° ; foncier privé hors des parcelles ONF de 2,3 km et plus, qui sont sous futaie ou cachées ; aucun écho toponymique au ciel |
| La zone finale est le **vallon du Rebouchet** (K1, K2, K4, N1, K7) | **55 %** | visibilité, ruisseau, rayons d'hiver ; la tranchée de la ligne haute tension, récente, est la seule « clairière vue du ciel » au contact d'une jonction (K1) ; réserve : K4 caché de 0,15° au LiDAR |
| Ailleurs (autre secteur, autre lecture des 3e/11e) | 37 % | |
| Le premier rayon du soleil à une date précise est le mécanisme de direction | 25 % | FAQ07-132 et 07-180 le relativisent |
| Lecture A28 du ciel (Poissons → équinoxe) comme « jour dernier » | 20 % | |
| Lecture A66 du ciel (sept jours) comme décodage | 30 % | ne produit ni direction ni point |
| Le ciel code une date qui, convertie en lever, désigne la clairière | 5 % | |
| Tire-Loup nommé à dessein par l'auteur (le loup du ciel) | 3 % | |

## 10. Ce qui trancherait

1. **Vue réelle depuis le sommet de la tour au lever.** Aller y voir le soleil se lever les 25-27 mars ou 16-17 septembre (Tire-Loup), et au 21 mars (équinoxe). Vérifier si le chemin de ronde est accessible et à quelle hauteur il est : c'est le paramètre le plus incertain (+10 ou +25 m change 0,2 à 0,4°).
2. **Une question fermée à l'auteur** : « le jour dernier est-il une date de l'année (équinoxe, solstice) ? » ou « l'astre glorieux donne-t-il un azimut au degré près ? ».
3. **Le terrain de J23 et de J30** : élargissement de piste ou ancienne clairière ? roche mouillée sur le Tapon, en amont de J30, « à senestre » ? Pour J30, le relevé de propriété de la parcelle A 479 et de la voirie forestière. J30 reste exclu par la visibilité, sauf si l'auteur entend « champ de vision » au sens large.
4. **La date du relevé LiDAR à K1 et l'histoire de la tranchée** (RTE, date d'abattage). Si la clairière de K1 n'existait pas au dépôt de la solution chez l'huissière, la lecture « vue du ciel » de K1 tombe.
5. **K4 au LiDAR** : marge de −0,15° pour une cible à +1,5 m, à refaire avec l'œil réel du chemin de ronde et sur le MNT sans interpolation.
6. **La règle des 3e et 11e** (A64) : seule une distance imposée transformerait un rayon en point.

## 11. Essais négatifs consignés

- Rayon d'équinoxe et rayons de mars et septembre sur les jonctions recevables : aucune.
- Taches ouvertes de 200 m² et plus, enclavées, dans le secteur : aucune vraie clairière (§ 6.2).
- Lieux-dits correspondant aux symboles du ciel : aucun sur sept communes (§ 7).
- Tire-Loup sur Cassini et sur l'état-major : absent.
- Dates de parution, de remise des coffrets et de la FAQ 8 : rayons hors secteur (59-63°).
- Dates de la vie de Bayard (1503, 1515, 1521, 1524, converties du calendrier julien) : aucun rayon sur une jonction recevable.
- Recherche web sur l'étymologie de « Tire-Loup » : pas de source spécifique ([Geneawiki, le loup en onomastique](https://fr.geneawiki.com/wiki/Animaux_et_onomastique_:_le_loup) ; [loups de Brocéliande](https://broceliande.brecilien.org/IMG/pdf/loups_de_broceliande.pdf), pour l'association loups / carrefours et points d'eau).
