# A20 — Énigme 11 : l'angle du dernier chevalier est-il un angle entre deux droites de la chasse ?

Rapport rédigé le 15 octobre 2026. Les dossiers `exkalibur/` et `exkalibur_astra/` n'ont pas été lus. Le travail du rapport A18 (compte de Machrie Moor, enluminure 11) n'est pas refait.

**Sources**
- FAQ 1 à 7 : `faq_1_a_7_transcription.txt`.
- FAQ 8 : transcription du dépôt public guuigs/exkalibur (copie locale `scratchpad/faq8dl/faq8.txt`). Elle est citée « FAQ8 ≈ n », où n est la position du caractère dans cette copie. Ces positions sont décalées d'environ 350 caractères par rapport à celles d'A16 et A18.
- Coordonnées : `00_SOLUTION_FINALE.md` et les dossiers `01_…` à `11_…`.
- Géocodage inverse : Nominatim (OpenStreetMap). Overpass était indisponible pendant la session.

**Scripts** (scratchpad `chantier3/`, à lancer avec `/Users/nbrown/miniconda3/bin/python3`)

| Script | Rôle |
|---|---|
| `geo3.py` | Outils : WGS84 (pyproj), sphère de 6 371 km (MyMaps), Web Mercator, intersections de grands cercles |
| `lines.py` | Les 18 droites de la chasse |
| `s1_ref.py`, `s2_merc.py` | Caps de référence selon les trois conventions |
| `s3_xt.py`, `s4_lame.py`, `s12_caps_lame.py` | Distance de Montsalvage aux droites ; la lame passe par Saint-Palais |
| `s5_pairs.py`, `s7_blade.py` | Angles entre toutes les paires de droites |
| `s6_sp.py`, `s8_par.py` | Constructions centrées sur Saint-Palais ; droites parallèles |
| `s9_named.py`, `s10_arr.py` | Constructions « naturelles » et leurs points d'arrivée |
| `s11_null.py` | Distribution du hasard |
| `s13_6c.py` | Figure des 6 C |

---

## 0. Verdict

| Question | Résultat |
|---|---|
| L'angle de 65° est-il l'angle entre deux droites de la chasse, mesuré à Montsalvage, à une intersection, ou reporté ? | **Non.** 6 714 valeurs ont été testées (paires de droites, directions, bissectrices, réflexions, parallèles, angles reportés depuis la lame), selon deux conventions (géodésique et écran Mercator). Elles donnent exactement le nombre de coïncidences attendu par hasard : 9 à ± 0,2°, pour une moyenne de 9,3. Aucune des cinq coïncidences à ± 0,05° n'est naturelle. |
| Une construction naturelle entre droites donne-t-elle un autre angle qui mène à un chemin de rempart ? | **Non.** 17 constructions ont été testées depuis Saint-Palais et depuis Winchester. Depuis Saint-Palais, toutes arrivent en pleine campagne alpine ou provençale, ou en mer. Depuis Winchester, toutes tombent hors des six pays (Allemagne, Pays-Bas) ou en mer, sauf deux : l'Écosse (Angus) et la Charente (Genté), où aucun rempart n'a été identifié. |
| La FAQ 8 autorise-t-elle cette piste ? | **Elle la dément presque explicitement.** À la question « l'angle nous apparaîtra[-t-il] si notre avancée est juste au cours de nos différents tracés ? », l'auteur répond « **Non**, vous aurez besoin d'un rapporteur… vous aurez besoin de **calculer** un angle » (FAQ8 ≈ 29 360). Voir aussi FAQ06-088 : l'angle ne se trouve ni ne se confirme dans une énigme précédente. |
| **Résultat secondaire 1** | **Saint-Palais est sur la lame de l'épée d'E1**, à **0,20 km** du grand cercle Valence → Urquhart. Parmi les 62 « anciennes capitales » d'A16, c'est la seule à moins de 6 km de la lame (la suivante, Stirling, en est à 6,6 km). C'est un appui nouveau et indépendant pour Montsalvage = Saint-Palais, qui avait été importé du dépôt guuigs : l'épée est « ce qui transparaît dans tout le parchemin » (FAQ06-125, FAQ02-123). L'angle entre la lame et le cap final vaut **72,5°**, ce qui n'est pas une valeur ronde. |
| **Résultat secondaire 2** | **Le « 65° » n'existe qu'en convention géodésique.** Sur un écran ou une impression MyMaps (Web Mercator), le segment droit Saint-Palais → tour d'Avalon fait **67,41°**. Un rayon tracé au rapporteur à **67,5°** (ENE, rose à 16 aires) arrive à **0,7 km du château Bayard** et à 1,4 km de la tour. Toute dérivation doit donc viser **65° ou 67,5°**. A18 avait écarté 67,5° (« +2,5° ») uniquement en convention géodésique. |
| Confiance | La dérivation de l'angle reste **non établie (< 10 %)**. Probabilité que l'angle voulu soit un angle entre droites de la chasse : **≤ 10 %** (FAQ 8 et tests). Montsalvage = Saint-Palais passe de 60 % à environ **65-70 %** grâce à la lame. |

---

## 1. Contraintes des FAQ, revérifiées

| Contrainte | Source | Effet sur la piste « droites » |
|---|---|---|
| « Avons-nous besoin de rapporteur pour tracer suite à un calcul un angle bien précis ? **Ou alors l'angle nous apparaîtra si notre avancée sur la chasse est juste au cours de nos différents tracés ?** — **Non**, vous aurez besoin d'un rapporteur, tout à fait. Vous aurez besoin de calculer un angle. » | FAQ8 ≈ 29 360 | **Décisif.** L'auteur choisit la première branche (un calcul, puis un tracé au rapporteur) et répond « non » à la seconde (l'angle qui « apparaît » dans les tracés). |
| L'angle ne peut être « trouvé et confirmé » dans une énigme précédente | FAQ06-088 | Contre un angle déjà présent entre les droites d'E1 à E10 |
| « Déjà trouvé grâce à un tracé ou au placement de points ? » — NRP | FAQ05-169 | Neutre |
| Ni un nombre de sa biographie, ni son lien avec la Table ronde | FAQ8 ≈ 69 062 | Exclut le siège de la Table et les dates |
| Pas de maths de haut niveau ; « ce qui compte, c'est d'avoir la bonne idée » | FAQ8 ≈ 61 256 | — |
| L'emplacement du dernier chevalier **confirme** la méthode | FAQ8 ≈ 22 179 | L'arrivée sert de contrôle, pas de source |
| Un angle « par rapport à un cercle » ; une direction ; toujours le même ; « quasiment parfait » | FAQ04-059, 07-128, 05-083, 07-267 | — |
| L'enluminure 11 confirme la **zone** de l'angle, puis on « reprécise » le **rayon** | FAQ07-086 ; FAQ8 ≈ 11 276 (« le terme de rayon pourrait se rapprocher ») | Le calcul pourrait ne donner qu'une zone, affinée ensuite. Cela élargit la tolérance, et donc aussi le risque de faux positifs. |
| L'opération (× π) s'applique « au centre du cercle à partir duquel nous suivons l'angle » | FAQ07-031 | Montsalvage est le centre d'un cercle (« La Table Ronde n'est plus ») |
| Rapporteur posé sur une **impression MyMaps**, ou Google Earth Pro, ou Calc Maps | FAQ07-141, FAQ02-295 | Impose de tester la convention écran (Mercator) |
| « Le palais » = Montsalvage | FAQ05-112 | « Laisser le palais s'éloigner à l'horizon » = partir de Montsalvage. Aucune direction propre n'en découle. |
| On ne sort de la carte qu'**une seule fois**, « pour des besoins de positionnement » (= Jérusalem, E8) | FAQ05-012 ; FAQ8 ≈ 66 089 | La direction de Jérusalem a été testée (§ 5) |
| « Vous avez raison de vous interroger sur les tracés que vous pourriez faire avec vos six, enfin avec tous vos C » | FAQ8 ≈ 53 740 | Figure des 6 C, testée au § 6 |
| Relier tous les C ne croise pas la lame | FAQ07-166 | Compatible avec tout dernier C situé à l'est de la lame |
| « Ai-je raison de vouloir tracer une épée en sortant de Consummatum est ? — Non » | FAQ8 ≈ 16 413 | Pas de nouvelle épée en E11 |

---

## 2. Valeurs cibles selon la convention

`s1_ref.py`, `s2_merc.py`. Distance retenue : D = 193,125 × π = 606,72 km.

| Cap Saint-Palais → | Sphère (MyMaps) | WGS84 | Écran Web Mercator (segment droit = loxodromie) |
|---|---|---|---|
| Château Bayard | 64,995° | 65,065° | **67,432°** |
| Tour d'Avalon | 64,970° | 65,039° | **67,411°** |

Arrivées à 606,7 km :

| Cap et convention | Distance à la tour d'Avalon | Distance au château Bayard |
|---|---|---|
| 65,0° géodésique (sphère) | 1,0 km | 0,14 km |
| 65,0° tracé droit sur l'écran | 25 km | — |
| **67,5° tracé droit sur l'écran**, distance mesurée par MyMaps | **1,38 km** | **0,71 km** |

**Conséquence pratique.** Supposons que l'auteur ait procédé comme il le recommande (FAQ07-141) : rapporteur sur une impression MyMaps, rayon tracé à la règle, puis point placé à 606,7 km. L'angle lu au rapporteur serait alors ≈ **67,4°**, et non 65°. Le « 65° » des dossiers est un azimut géodésique, tel qu'il s'affiche dans Google Earth Pro ou se calcule.

- 65 est un multiple de 5. Un cap tiré au hasard tombe à ± 0,03° d'un multiple de 5 avec une probabilité de 1,2 %.
- 67,5 = 3 × 22,5 (ENE). Un cap tiré au hasard tombe à ± 0,09° d'un multiple de 22,5 avec une probabilité de 0,8 %.

Le fait que la droite réelle tombe sur une valeur « ronde » dans **les deux** conventions est un hasard géométrique. Aucune des deux valeurs n'est privilégiée *a priori*.

Les droites de MyMaps sont tracées en géodésiques (grands cercles). C'est probable, mais non vérifié ici. Le cap géodésique de 112,4° vers Jérusalem, qui mène à Payns en E8, va dans ce sens : le cap loxodromique serait de 124,5°. Sur une impression, les droites longues de la chasse apparaissent donc légèrement courbes.

---

## 3. Inventaire des droites et de leurs caps

`s9_named.py`, `s3_xt.py`

| Droite | Cap au départ (sphère) | Cap au plus près de Saint-Palais | Cap à l'écran | Distance à Saint-Palais | Distance à Winchester |
|---|---|---|---|---|---|
| Garde E1 León → Montségur | 84,58° | 87,68° | 87,09° | 56 km | 916 km |
| **Lame E1 Valence → Urquhart** | 352,90° | **352,46°** | 351,52° | **0,20 km** | 93 km |
| Montségur → Rennes-le-Château (11 lieues) | — | — | — | 92 km | — |
| Quillons E4 Tintagel → Silchester → Westminster | 72,27° | 72,70° | 74,06° | 862 km | 26 km |
| Royaume E5 Carnac → Stonehenge | 12,39° | 11,57° | 12,85° | 263 km | 37 km |
| E6 Tour de Londres → Battle → Sainte-Chapelle | 148,76° | — | 149,71° | 537 km | 100 km |
| Nouvelle garde E7 Sainte-Chapelle → Rennes → Lorient | 255,95° | 251,92° | 253,80° | 524 km | 306 km |
| E8 Cité → Jérusalem | 112,48° | 112,29° | 124,50° | 667 km | 135 km |
| E9 Camors → Chartres | 76,71° | 77,11° | 78,38° | 522 km | 324 km |
| E10 Eilean Donan → Machrie Moor | 176,22° | — | 176,30° | 261 km | 248 km |
| 4 C, segment par segment : Clermont → Cluny → Cîteaux → Clairvaux | 58,4° ; 23,1° ; 348,7° | — | 59,0° ; 23,2° ; 348,6° | ≥ 50 km | — |
| Liaisons des 6 C : Clairvaux → Chartres ; Chartres → Clermont | 279,0° ; 157,2° | — | 277,8° ; 157,8° | — | — |

Angles remarquables aux intersections (aigus, sphère / écran) :

| Droites | Angle | Lieu de l'intersection |
|---|---|---|
| Garde × lame | 84,8° / 84,4° (le supplément, 95,2°, est l'angle obtus) | Croisement à 42,828 N, 0,945 W, dans les Pyrénées |
| Ancienne garde E1 × nouvelle garde E7 | 15,2° | En mer |
| Garde E1 × quillons E4 | 15,1° | En mer |
| Quillons E4 × royaume | 61,2° | Près de Stonehenge |
| Royaume × nouvelle garde | 59,5° / 61,0° | Forêt de Camors |
| E6 × nouvelle garde | 74,7° / 75,9° | Sainte-Chapelle |
| Lame × royaume | 21,4° | — |
| Lame × quillons E4 | 82,6° | — |

**Aucun de ces angles ne vaut 65° ni 67,5°.**

---

## 4. Résultat secondaire 1 : Montsalvage est sur la lame

`s4_lame.py`, `s12_caps_lame.py`

**La mesure.** Le grand cercle Valence → Urquhart passe à **0,20 km** du centre de Saint-Palais. Le pied de la perpendiculaire est à 43,32896 N, 1,03498 W, en pleine commune. Saint-Palais est à 56 km au nord du croisement garde/lame, à 432 km du pommeau et à 1 574 km de la pointe. En convention Mercator, avec la lame tracée comme un segment droit à l'écran, l'écart passe à 8,8 km.

**Contrôle sur les 62 « anciennes capitales » d'A16.**

| Capitale | Distance à la lame |
|---|---|
| **Saint-Palais** | **0,20 km** |
| Stirling | 6,6 km |
| Cadbury | 8,3 km |
| Sauveterre-de-Béarn | 8,6 km |
| Caerleon | 10,9 km |
| Saragosse | 11,4 km |

**Ce que cela vaut, par le hasard.**
- La lame mesure 2 006 km. Une bande de ± 0,2 km autour d'elle couvre environ 800 km², pour environ 1,5 million de km² dans les six pays.
- Si Saint-Palais est fixé à l'avance (par l'héraldique et le confluent de la Joyeuse), la probabilité que la lame traverse la commune (environ 2 km de large) par hasard est d'environ **0,3 %**.
- En tenant compte des 18 droites que j'ai essayées : environ 2 à 5 %.
- Pour « l'une des 62 capitales à moins de 0,2 km de la lame » : environ 3 %.

**Lecture.** « Montsalvage se trouve grâce à quelque chose qui transparaît dans tout le parchemin » (FAQ06-125). L'épée figure sur toutes les enluminures, et l'auteur demande de « relever pourquoi cette épée, sous cette forme-là, est présente sur l'ensemble des enluminures » (FAQ02-123). On peut aussi trouver Montsalvage sans le texte traduit (FAQ8 ≈ 43 905).

« Une ancienne capitale posée sur la lame » est donc une lecture cohérente et testable. **C'est le premier appui pour Saint-Palais qui ne provienne pas du dépôt guuigs.**

Réserve : l'indice officiel parle de l'écu, pas de l'épée. La coïncidence peut aussi être fortuite, au niveau de quelques pour cent.

**Pour l'angle.** À Saint-Palais, la lame (côté pointe) a un cap de 352,46°. Le cap final fait donc avec elle :
- **72,51°** en convention géodésique ;
- 75,89° à l'écran (mais, dans cette convention, Saint-Palais n'est plus sur la lame).

72,5° n'est pas une valeur ronde. La plus proche, 72° = 360/5, donne un cap de 64,46°, qui arrive à 5 km de la tour. Rien ne motive le nombre 5. Ce n'est pas retenu.

Coïncidence notée pour mémoire, sans valeur : 72,5° est aussi le cap des quillons d'E4 (72,3° à 72,7°).

---

## 5. Tests systématiques et hasard

Cibles :
- cap géodésique 64,97° et cap écran 67,41° ;
- pour les angles appliqués depuis la lame à Saint-Palais : 72,51° (géodésique) et 75,89° (écran).

| Famille | Contenu | Valeurs | Coïncidences ± 0,2° (observées / attendues) |
|---|---|---|---|
| F1 | Angle aigu, obtus ou complémentaire entre deux droites (153 paires), à leur intersection (sphère) et à l'écran, reporté au nord à Saint-Palais | 1 836 | 4 / 8,2 |
| F1-lame | Même angle reporté depuis la lame à Saint-Palais | 612 | 2 / 2,7 |
| F3 | Depuis Saint-Palais : direction vers chacun des 27 points ; bissectrices et réflexions de deux directions ; angle au sommet appliqué depuis le nord ; parallèles et perpendiculaires aux 18 droites | 3 780 | 5 / 4,2 |
| F4 | Parallèles à tous les couples de points (351) | 702 | 0 / 1,6 |
| **Total** (doublons enlevés, `s11_null.py`) | | **6 714** | **9 / 9,3** |

**Distribution du hasard** (`s11_null.py`, 400 décalages aléatoires de toutes les cibles) :

| Mesure | Observé | Hasard |
|---|---|---|
| Écart minimal | 0,017° | 0,016° (médiane) ; P(écart ≤ observé) = 0,52 |
| Coïncidences à ± 0,05° | 5 | 2,4 en moyenne ; P(≥ 5) = 0,12 |

**Le résultat est au niveau du hasard.**

Les cinq coïncidences à ± 0,05°, signalées pour qu'on ne les « redécouvre » pas plus tard :

| Écart | Construction | Naturalité |
|---|---|---|
| 0,02° | Angle à l'écran entre E6 (Tour → Sainte-Chapelle) et la nouvelle garde E7, au sommet Sainte-Chapelle (75,91°), reporté depuis la lame à Saint-Palais | Faible. En géodésique, l'angle vaut 74,68°, soit 2,2° d'écart. À l'écran, Saint-Palais n'est pas sur la lame : cela mélange deux conventions. |
| 0,03° | Garde E1 × « corde » Clermont–Clairvaux, en géodésique (65,00°), à 42,87 N, 1,21 E | Nulle. La corde n'est pas une droite de la chasse (les C se relient « une à une »), et le sommet n'est pas à Montsalvage. |
| 0,04° | Réflexion de la direction de Carnac sur celle de León, depuis Saint-Palais (65,01°) | Nulle (construction arbitraire) |
| 0,04° | Bissectrice, depuis Saint-Palais, des directions de la Sainte-Chapelle et de Jérusalem, à l'écran (67,45°) | Nulle |
| 0,05° | Lame × prolongement de Clermont–Cluny, à l'écran (67,46°), intersection 56 km au nord de Saint-Palais | Faible. Le prolongement sur 600 km vers l'ouest d'un seul segment des 4 C n'a aucune justification. |

---

## 6. Constructions « naturelles » et leurs arrivées (D·π = 606,7 km, sphère)

`s10_arr.py`, `arrivees.json`

| Construction | Cap | Arrivée depuis Saint-Palais | Arrivée depuis Winchester |
|---|---|---|---|
| Le long de la lame, vers la pointe | 352,5° | 48,73 N, 2,12 W : Bretagne (Côtes-d'Armor), rien | 56,47 N, 2,61 W : côte d'Angus (Écosse), rien d'identifié |
| Le long de la lame, vers le pommeau | 172,5° | Mer (au large d'Alicante) | 45,65 N, 0,30 W : Genté (Charente), rien |
| Perpendiculaire à la lame, vers l'est | 82,5° | 43,80 N, 6,47 E, 6 km au sud-ouest de Castellane : rien sur place | Witten (Allemagne), hors des six pays |
| Perpendiculaire à la lame, vers l'ouest | 262,5° | A Lama (Galice) | Mer |
| Parallèle à la garde E1 | 87,7° | 43,30 N, 6,47 E : La Garde-Freinet, 1,9 km du Fort-Freinet (ruines sarrasines sur un sommet). Le jeu de mots « garde » est amusant, mais le cap dépend de la convention (84,6° à 87,7°, soit ± 15 km) ; aucun lien avec un dernier chevalier ; pas un chemin de rempart. **Rejeté.** | Allemagne |
| Angle garde/lame (84,8° ou 95,2°) pris comme cap | 84,8° / 95,2° | Figanières (Var) / mer | Allemagne |
| Parallèle aux quillons E4 | 72,7° | Champoléon (Hautes-Alpes) | Allemagne |
| Parallèle à la nouvelle garde E7 | 71,9° | La Chapelle-en-Valgaudemar | Allemagne |
| Parallèle à E9 | 77,1° | Seyne (Alpes-de-Haute-Provence), 6,4 km de la citadelle Vauban | Allemagne |
| Parallèle au royaume | 11,6° | Les Aspres (Orne) | Mer du Nord |
| Direction de Jérusalem (le seul point hors carte, « pour l'orientation ») | 99,8° | Méditerranée, 130 km au sud de Toulon | Allemagne |
| Angle ancienne/nouvelle garde (15,2°) ou garde/quillons (15,1°) | 15° | Jaudrais (Eure-et-Loir) | Mer du Nord |
| Angle quillons/royaume | 61,2° | 45,76 N, 5,83 E : Ontex (Savoie), 37 km au nord d'Avalon | Pays-Bas |
| Angle royaume/nouvelle garde (Camors) | 59,5° | Valromey (Ain) | Allemagne |
| Angle E6/nouvelle garde (Sainte-Chapelle) | 74,7° | Savines-le-Lac (Hautes-Alpes) | Allemagne |

**Aucune de ces arrivées n'offre de « chemin de rempart » plausible**, c'est-à-dire un lieu découvert grâce à un dernier chevalier, avec un mur ou une tour, et un dépassement « très fin » du lieu du chevalier (FAQ07-256). Depuis Winchester, presque tout sort des six pays. Toutes ces lectures perdent en outre les convergences indépendantes de la zone d'Avalon (Hugues d'Avalon en E8, « aux portes d'Avalon » en E12).

---

## 7. La figure des 6 C

`s13_6c.py`. Les cinq C connus forment un arc : Clermont → Cluny → Cîteaux → Clairvaux, puis Chartres. Les angles aux sommets valent 143,5° à Cluny, 145,3° à Cîteaux et 110,5° à Clairvaux.

Le sixième C est « sur » l'ultime traversée (FAQ06-252), et la droite qu'il sert à confirmer est celle-là même dont on cherche l'angle. Une dérivation par la figure des 6 C est donc **circulaire**, à moins que la forme (FAQ8 ≈ 53 740 : « un objet façonné par l'homme ? très bonne question ») ne fixe le dernier C par elle-même.

Aucune figure régulière n'apparaît pour les candidats testés :
- **Caussade** est à moins de 100 m de la droite et presque plein sud de Chartres (cap 179,5°). L'hexagone obtenu n'a pourtant ni symétrie ni angle remarquable : 156° à Clermont, 83° à Chartres, 34° au dernier C.
- Crozes-Hermitage et Caylus ne font pas mieux.

**Piste non concluante.**

---

## 8. Conclusion

1. **L'angle n'est pas dérivé.** Rien ne fait mieux que le hasard parmi les angles entre droites de la chasse, qu'ils soient mesurés à Saint-Palais, aux intersections, reportés au nord ou reportés sur la lame, en géodésique comme à l'écran. L'auteur a d'ailleurs répondu « Non » à l'idée que l'angle « apparaisse au cours des tracés » et demande de le **calculer** (FAQ8 ≈ 29 360 ; FAQ06-088).
   - Confiance que l'angle voulu ne soit pas un angle entre droites : **≈ 90 %**.
   - Dérivation de l'angle d'E11 : toujours **< 10 %**.
2. **Saint-Palais est sur la lame d'E1, à 0,2 km.** Seule des 62 capitales dans ce cas, elle obtient là un appui indépendant, cohérent avec FAQ06-125 et FAQ02-123. Montsalvage = Saint-Palais : environ **65-70 %**, contre 60 % auparavant. Cela ne fixe pas l'angle (72,5° depuis la lame).
3. **La cible dépend de la convention.** C'est 65,0° en géodésique, mais **67,4° (≈ 67,5°, ENE)** pour un rayon tracé à la règle sur une impression MyMaps, méthode que l'auteur recommande. Toute recherche future d'un « calcul » doit viser les deux valeurs : 65° (par exemple 360 × 13/72) ou 67,5° (3 × 22,5 ; 135/2, demi-angle intérieur d'un octogone ; bissectrice de II et III sur une rose à 8 directions).
4. **Pistes suggérées** par les FAQ relues ici (non testées) :
   - **le pommeau comme rapporteur** : 8 segments, au moins une cinquantaine de traits, dont il faut comprendre « pourquoi cette épée, sous cette forme-là » figure partout (FAQ02-123) ; l'épée réelle porte en plus une **rose des vents** (FAQ8 ≈ 50 914), et Montsalvage est sur la lame de cette épée ;
   - la rose à 8 chiffres romains de la carte, dont « la boussole n'est pas banale » (FAQ02-202).

## 9. Nombre d'essais (risque de sur-ajustement)

| Bloc | Essais |
|---|---|
| Paires de droites (F1 et F1-lame) | 2 448 |
| Constructions centrées sur Saint-Palais (F3) | 3 780 |
| Parallèles aux couples de points (F4) | 702 |
| Constructions nommées × 2 origines | 34 |
| Capitales sur la lame | 62 |
| Figure des 6 C | 4 |
| **Total** | **≈ 7 000** (6 714 valeurs uniques dans le test du hasard) |

Avec les ≈ 9 100 essais d'A18, plus de 16 000 essais ont maintenant été faits sur l'angle, sans dérivation naturelle.
