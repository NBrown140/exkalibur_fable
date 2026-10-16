# A21 — Énigme 11 : l'angle du dernier chevalier mesuré au rapporteur sur la vraie Table de Winchester

Rédigé le 15 octobre 2026. Les dossiers `exkalibur/` et `exkalibur_astra/` n'ont pas été lus.

**Question posée.** Peut-on obtenir le cap d'E11 (64,995° depuis Saint-Palais, vers le château Bayard puis la tour d'Avalon) par une **mesure physique** sur la Table ronde de Winchester ? Ce rapport ne refait pas le test « numéro de siège × 15° » (A16 § 3, A18), exclu par la FAQ 8.

**Réponse courte.** Non. Aucune limite de secteur, aucun nom et aucun centre de secteur ne tombe à moins de 2,3° de 65° (ni de 25°, 115°, 295° ou 335°). Les seules valeurs proches de 65° demandent une convention arbitraire. Elles arrivent au niveau attendu du hasard. Surtout, une mesure faite sur une table peinte à la main n'atteint pas la précision qu'exige Avalon : il faudrait ±0,1°, on obtient au mieux ±0,5°. **Angle dérivé de la table : < 5 %.**

---

## 1. Contraintes rappelées

| Source | Contenu |
|---|---|
| FAQ04-059 | Angle en degrés, « par rapport à un cercle » |
| FAQ05-083 | Toujours le même angle |
| FAQ05-108 | Même Table ronde que *Lux* : « cela devrait d'ailleurs vous aider » |
| FAQ06-088 | L'angle ne se trouve pas dans une énigme précédente |
| FAQ06-257, FAQ07-100 | Pas les enseignes d'autres pays ; oui aux ancêtres des cartes françaises |
| FAQ07-071 | Le jeu de cartes aide à identifier le dernier chevalier, « et même vice-versa » |
| FAQ07-086 | L'enluminure 11 confirme la **zone** de l'angle, puis précise le bon **rayon** |
| FAQ07-106 | Les noms classiques des figures existent dès les XVe-XVIe s. |
| FAQ07-128 | Une direction, pas un intervalle |
| FAQ07-141 | Rapporteur posé sur une impression MyMaps (Mercator, conforme : il donne bien l'azimut local) |
| FAQ07-267 | « Quasiment parfait » |
| FAQ07-031 | L'opération mathématique s'applique « au centre du cercle à partir duquel nous suivons l'angle » |
| FAQ 8 (≈ 29 450) | « Vous aurez besoin d'un rapporteur… de calculer un angle » |
| FAQ 8 (≈ 61 300) | Pas de maths de haut niveau ; « ce qui compte, c'est d'avoir la bonne idée » |
| FAQ 8 (≈ 69 100) | Angle déduit d'un nombre de sa bio ou de son lien avec la Table : « Aucun des deux » |
| FAQ 8 (≈ 11 400) | « Le terme de rayon pourrait se rapprocher » |
| FAQ 8 (≈ 22 200) | L'emplacement du dernier chevalier **confirme** la méthode |
| FAQ 8 (≈ 14 300) | Le jeu de cartes de l'enluminure 11 : « vous en aurez besoin, mais pour autre chose » |

FAQ 8 : transcription du dépôt guuigs (copie dans le scratchpad, `faq8dl/faq8.txt`) ; le nombre indique la position du caractère.

## 2. Photos et méthode

**Photos (Wikimedia Commons)**, téléchargées dans le scratchpad `chantier4/img/`. Elles ont été traitées comme des données : aucun fichier n'a été exécuté.
- **Photo principale** : « Winchester Round Table 2014-09-02.jpg », 7 356 × 4 912 px, CC BY 4.0, prise presque de face.
- **Contrôle indépendant** : « Round Table of Winchester 2026-07-12.jpg », 6 144 × 8 160 px, CC0, prise d'un autre point de vue, plus bas.

**Méthode** (scripts copiés dans `travail/scripts/a21/`, chemins du scratchpad codés en dur) :
1. **Centre.** On détecte les 23 filets rouges qui séparent les secteurs et on ajuste une droite sur chacun (rms 0,4 à 1,8 px). Le centre est leur intersection robuste : (1 827,0 ; 1 224,5) en demi-résolution. Les filets ne passent pas exactement par un même point : jusqu'à ±9 px, soit environ ±0,9°, ce qui reflète la main du peintre.
2. **Ellipses.** On ajuste trois cercles noirs : le bord intérieur des secteurs, leur bord extérieur et la tranche du plateau. Aplatissements : 0,974, 0,977 et 0,990, petit axe proche de la verticale. La perspective est faible.
3. **Redressement affine.** L'ellipse intérieure est ramenée à un cercle centré sur l'intersection des filets. Sensibilité à l'aplatissement retenu (0,974 à 0,990) : au plus ±0,4°.
4. **Axe 0°.** C'est l'axe de symétrie entre le premier et le dernier filet visibles, qui passe par le panneau d'Arthur et la rose. Il est tourné de −1,3° par rapport à la verticale de l'image redressée (−1,5° sur la photo 2026). Les deux bords dorés du panneau du roi sont parallèles à cet axe à 1° près, et le panneau est centré à 2 px près.
5. **Relevés.** Les angles sont comptés dans le sens horaire depuis Arthur, table vue de face. C'est aussi le sens horaire d'une carte orientée au nord, puisqu'une table accrochée montre son plateau.
6. **Bande des noms.** On la déroule en coordonnées polaires redressées (0,1°/px). On y relève les séparateurs rouges, le centroïde de l'encre noire et le « S » rouge initial (*Sir*) de chaque nom.

## 3. Résultats de mesure

### 3.1 Les secteurs : 26 divisions, presque régulières

| Mesure | Photo 2014 | Photo 2026 |
|---|---|---|
| Pas moyen ajusté | **13,909°** (= 360/25,88) | **13,889°** |
| Écart-type des résidus sur les filets | 0,30° (max 0,69°) | 0,28° |
| Premier filet visible / dernier filet visible | 27,42° / 332,58° | 27,55° / 332,45° |

Les deux photos donnent les mêmes limites à 0,3° près.

**Structure de la table.** On compte 24 cellules de chevaliers et la place du roi.
- Les séparateurs de la bande des noms donnent des cellules **plus irrégulières** que les filets : de 12,4° (Lucane) à 15,4° (Lacotemale), écart-type 0,63°.
- La place du roi mesure **26,2°**, soit deux divisions, sous le panneau.
- On retrouve donc les « 26 divisions, roi = 2 » d'A2, avec un pas légèrement supérieur à 360/26 = 13,846°.

**Cellules de la bande des noms** (horaire depuis Arthur ; vérifiées sur la bande déroulée) :

| n° | Nom peint | Cellule | Milieu | Centroïde encre | « S » initial |
|---|---|---|---|---|---|
| 1 | galahallt | 13,1–27,4 | 20,25 | 20,1 | 15,2 |
| 2 | launcelot deulake | 27,4–41,0 | 34,2 | 35,5 | 29,6 |
| 3 | gauen | 41,0–55,1 | 48,05 | 47,8 | 43,3 |
| 4 | pcyvale | 55,1–68,6 | **61,85** | 62,5 | 57,3 |
| 5 | lyonell | 68,6–82,5 | 75,55 | 75,9 | 71,0 |
| 6 | trystram delyens | 82,5–96,5 | 89,5 | 90,2 | 85,0 |
| 7 | garethe | 96,5–110,5 | 103,5 | 104,2 | 99,2 |
| 8 | bedwere | 110,5–124,2 | 117,35 | 117,8 | 112,6 |
| 9 | blubrys | 124,2–138,2 | 131,2 | 131,3 | 126,6 |
| 10 | lacotemale tayle | 138,2–153,6 | 145,9 | 146,3 | 140,6 |
| 11 | lucane | 153,6–166,0 | 159,8 | 160,0 | 155,8 |
| 12 | plomyd | 166,0–179,7 | 172,85 | 173,1 | 167,8 |
| 13 | lamorak | 179,7–193,6 | 186,65 | 187,0 | 182,4 |
| 14 | bors de ganys | 193,6–208,3 | 200,95 | 201,0 | 196,3 |
| 15 | safer | 208,3–222,4 | 215,35 | 215,4 | 211,4 |
| 16 | pelleus | 222,4–236,2 | 229,3 | 229,6 | 225,2 |
| 17 | kay | 236,2–249,9 | 243,05 | 244,2 | 239,6 |
| 18 | ectorde marys (Hector) | 249,9–263,7 | **256,8** | 257,2 | 251,9 |
| 19 | dagonet | 263,7–278,8 | 271,25 | 272,5 | 266,0 |
| 20 | degore | 278,8–291,4 | 285,1 | 284,9 | 281,0 |
| 21 | brumear | 291,4–305,4 | 298,4 | 299,2 | 293,5 |
| 22 | lybyus dysconyus | 305,4–318,9 | 312,15 | 312,8 | 307,7 |
| 23 | alynore | 318,9–332,5 | 325,7 | 326,2 | 321,0 |
| 24 | mordrede | 332,5–≈ 346,9* | 339,7 | 340,6 | 334,8 |

\* Limite cachée sous le panneau, supposée symétrique de 13,1°. Le nom « mordrede » déborde jusqu'à 347,3°.

**Écriture.** Les noms sont écrits dans le sens horaire, pied des lettres vers le centre. La direction d'écriture d'un nom situé à θ vaut donc θ + 90°. Comme chaque nom couvre environ 13°, cette direction balaie environ 13° : elle ne fournit pas un cap unique.

### 3.2 Autres éléments mesurés

| Élément | Photo 2014 | Photo 2026 | Remarques |
|---|---|---|---|
| Lame de l'épée d'Arthur (pointe vers le haut et la gauche) | 25,76° à gauche de l'axe, donc cap 334,2° | 25,91°, cap 334,1° | 227 points, rms 1 px ; moitiés de lame : 26,6° et 25,3° |
| Angle de la lame avec l'horizontale de la table | **64,2°** | **64,1°** | Incertitude totale ≈ ±0,7° |
| Rose Tudor, sépales intérieurs (verts, entre les pétales blancs) | 36,2 ; 106,5 ; 176,5 ; 263,3 ; 327,0 | — | Symétrie d'ordre 5 très imparfaite (écarts entre sépales : 64 à 87°) |
| Rose Tudor, sépales extérieurs | 0,8 ; **66,4** (≈ 67,8 à la pointe, mesure visuelle) ; 217,5 ; 291,5 | — | Peinture à main levée, ±2° |

## 4. Valeurs proches de 65° (et des conventions symétriques)

On a mesuré **107 éléments** : 25 limites, 3 × 24 positions de noms, l'épée et 9 sépales. Chacun est lu sous les **8 conventions** du groupe diédral (θ, 360−θ, θ±90, 90−θ, 180±θ, 270−θ), ce qui couvre 25°, 115°, 295°, 335°, etc. Cela fait **856 valeurs** (`enum.py`).

| Fenêtre autour de 64,995° | Observées | Attendues par hasard |
|---|---|---|
| ±0,1° | 0 | 0,48 |
| ±0,5° | 1 | 2,4 |
| ±1,0° | 4 | 4,8 |

Les quatre valeurs à ±1° :

| Valeur | Origine | Convention nécessaire |
|---|---|---|
| 64,84° | « S » de *mordrede* (334,84°) | θ + 90 : direction d'écriture du S, ou Arthur placé à l'est |
| 64,2–64,3° | Épée d'Arthur | Angle avec l'horizontale, reporté comme un cap |
| 64,2° | Encre de *kay* | θ + 180 |
| 65,8° | « S » de *lucane* | θ + 270 |

**Ce qu'il faut retenir.**
- Le nombre de coïncidences est **exactement celui du hasard**.
- **Aucune limite ni aucun centre de secteur** n'approche 65°, 25°, 115°, 295° ou 335° à moins de 2,3°.
  - Bords les plus proches de 65° : 55,1° et 68,6°, ceux de la cellule de Perceval.
  - Centres les plus proches : Perceval 61,85° et Lyonel 75,55°.
- Le secteur de Perceval *contient* 65°, comme le notait A16. Mais il s'agit d'une zone de 13,5° ; aucun « rayon » physique n'y est tracé à 65°.
- **Irrégularité.** Les secteurs réels diffèrent du modèle régulier de 0,3° en moyenne (jusqu'à 1,5° pour les cellules de la bande). Aucun écart n'amène une limite à 65°. Les modèles réguliers ne donnent pas mieux : 26 secteurs → 55,4 / 69,2 ; centre de Perceval 62,3° ; 25 secteurs → 64,8° (A16, déjà exclu par la FAQ 8).

**L'épée, la seule coïncidence « jolie ».**
- Arguments pour :
  - dans *Lux*, c'est « le roi, dernier arrivé » qui « sortit … une large épée » ;
  - la lame pointe vers le siège de Mordred (cap 334,2°, juste à côté du « S » de *mordrede* à 334,8°) ;
  - son angle avec l'horizontale (64,2°) est proche de 65°.
- Arguments contre :
  - **Convention arbitraire** : il faut mesurer depuis l'horizontale puis reporter depuis le nord. Ce passage ne se justifie que si l'on place Arthur à l'est, c'est-à-dire si l'on « oriente » la table comme une carte médiévale. Rien ne l'indique.
  - **Mauvais personnage** : l'épée appartient à Arthur, pas au dernier chevalier (Bayard, selon la FAQ07-222 et l'emplacement « confirmateur »).
  - **Écart trop grand** : 0,8° du cap requis, soit **8 km** à 607 km.
  - **Confiance : 3 %.**

## 5. Arrivées à 606,7 km (193,1 × π) pour les valeurs naturelles

Calcul sur une sphère de 6 371 km (comme MyMaps), géocodage inverse avec Nominatim. Fortifications cherchées dans Wikidata, dans un rayon de 3 km, parmi les types château, fortification, enceinte et tour (`arrivees.py`, `wikidata.py`). Overpass était indisponible (erreurs 504).

### 5.1 Depuis Saint-Palais (43,3292 ; −1,0325)

| Lecture | Cap | Arrivée | Fortification ≤ 3 km |
|---|---|---|---|
| Galahallt, milieu de cellule / miroir de Mordrede | 20,25 / 20,3 | La Chapelle-d'Aunainville (Eure-et-Loir) | aucune |
| Galahallt miroir / Mordrede | 339,75 / 339,7 | La Feuillée (monts d'Arrée, Finistère) | émetteur de Roc'h Trédudon : pas un rempart |
| Launcelot | 34,2 | Vallan (Yonne) | aucune |
| Launcelot miroir, Pcyvale miroir | 325,8, 298,15 | Atlantique | — |
| **Pcyvale**, milieu / encre | 61,85 / 62,5 | La Chapelle-du-Mont-du-Chat / Viviers-du-Lac (Savoie) | château de Bourdeau à 1,8 km (cap 61,99°, −0,16 %) ; château du Bourget à 2,8 km |
| **Ectorde (Hector)** | 256,8 | Lindoso (Portugal) | **Castelo de Lindoso** à 2,4 km (cap 256,95°, +0,29 %) |
| Ectorde miroir | 103,2 | Méditerranée | — |
| « S » de Mordrede / pointe de l'épée / bord 332,5 | 334,8 / 334,2 / 332,5 | Presqu'île de Crozon, ou en mer | aucune dans Wikidata à 3 km |
| Bord 27,45 / épée miroir 25,8 | 27,45 / 25,8 | Nargis (Loiret) / Gironville (Seine-et-Marne) | aucune |
| **Épée, angle à l'horizontale reporté en cap** | 64,2 | Les Marches (Savoie), 45,495 N ; 5,983 E | **château des Marches** à 1,6 km (cap 64,23°, +0,26 %) ; tour d'Avalon à 8 km |
| Sépale extérieur de la rose | 66,4 | La Ferrière (Isère) | aucune |

### 5.2 Depuis Winchester (51,0627 ; −1,3197)

Aucune lecture ne donne de rempart plausible :
- caps de 20 à 34° et de 257° : mer du Nord ou Atlantique ;
- caps de 62 à 66° et de 103° : Groningue (Pays-Bas) ou Sarre, hors des six pays ;
- 298° : Connemara, sans fortification ;
- caps de 332 à 340° : Argyll ou Bute, sans fortification à 3 km.

### 5.3 Sur-ajustement des « châteaux trouvés »

Trois lectures depuis Saint-Palais tombent à moins de 0,3 % d'un château : les Marches, Lindoso et Bourdeau. Elles ne prouvent rien :
- **Densité des fortifications** dans les zones d'arrivée : de 0,006 à 0,043 par km², soit environ 0,02 par km² en moyenne (comptage Wikidata sur 25 km, `density.py`).
- **Fenêtre de tolérance** de chaque lecture : ±0,3 % en distance (±1,8 km) et ±0,5° en cap, la précision réelle d'une mesure sur la table (±5,3 km). Cela fait environ 38 km², donc **0,8 château attendu par lecture**.
- **Au total** : 19 lectures terrestres, soit plus de 10 châteaux attendus. En trouver trois est banal.
- **L'accord au centième de degré** entre l'épée (64,2°) et les Marches (64,23°) est du hasard. Il est 20 fois plus fin que l'incertitude de la mesure. De plus, les Marches n'est pas « après » le château Bayard (FAQ07-256), et le château est privé.
- **Lindoso et Hector.** Ectorde de Maris est le seul chevalier de la table, avec Lancelot, qui figure parmi les valets français (Hector au carreau). C'est le candidat « jeu de cartes » le plus net, et son arrivée est un vrai château à remparts, au Portugal. Mais il contredit tout le reste de la chaîne : E8 (Hugues d'Avalon), E12 (« aux portes d'Avalon ») et l'emplacement du dernier chevalier, qui doit être « dépassé très finement ». **Confiance : < 2 %.** À noter seulement pour ne pas le « redécouvrir » plus tard.

**Nombre total d'essais de ce rapport** :
- 856 valeurs angulaires ;
- 36 arrivées ;
- 2 photos.

En ajoutant les quelque 9 100 essais d'A18, on dépasse **10 000 essais** sur la question de l'angle.

## 6. Argument de précision : pourquoi la piste de la table est structurellement faible

- Pour atteindre la tour d'Avalon depuis Saint-Palais, le cap doit valoir **64,97° ± 0,1°** : 0,1° à 607 km représente 1 km de dérive latérale.
- Une table peinte vers 1516-1522 n'offre pas cette précision :
  - les filets s'écartent de 0,3° (rms) d'un tracé régulier ;
  - ils ne convergent qu'à ±0,9° près ;
  - la rose est irrégulière de plusieurs degrés ;
  - le redressement de la photo ajoute ±0,4°.
- Un joueur qui poserait un rapporteur sur une photo obtiendrait au mieux ±0,5°, soit ±5 km.
- **Conséquence.** Si l'auteur visait un angle « quasiment parfait » (FAQ07-267) issu de la table, ce serait forcément une valeur idéale : multiple de 360/24, 360/25 ou 360/26, centre de siège, etc. Or ce sont précisément des **nombres liés à la table**, que la FAQ 8 exclut. Une mesure physique sur la table ne peut donc ni produire 65,0° avec la précision voulue, ni échapper à cette exclusion.
- La phrase de la FAQ 8, « vous aurez besoin… de **calculer** un angle », s'accorde mieux avec un angle *construit* (droites, points de la chasse, figure de l'enluminure 11) qu'avec un angle *lu* sur la table.
- Le « cela devrait vous aider » de FAQ05-108 vise plus probablement l'**identification** du chevalier (les noms de la table croisés avec les valets des cartes françaises, FAQ07-071 « et vice-versa ») que l'angle lui-même.

## 7. Conclusion

| Question | Réponse | Confiance |
|---|---|---|
| L'angle d'E11 se dérive-t-il d'une mesure au rapporteur sur la table de Winchester ? | **Non** | < 5 % que oui |
| Les secteurs irréguliers donnent-ils ce que les secteurs réguliers ne donnent pas ? | Non : irrégularité de 0,3° en moyenne, rien près de 65° | — |
| Coïncidence la plus intéressante | Épée d'Arthur à 64,2° de l'horizontale, pointée vers Mordred : convention arbitraire, 8 km d'écart | ≈ 3 % |
| Arrivée Bayard / Avalon (dossier 11) | Inchangée : elle repose sur D·π, Bayard et Hugues d'Avalon, pas sur l'angle | 65 % (inchangé) |

**L'angle reste mesuré sur l'arrivée** : la circularité persiste.

**Pistes restantes** (déjà listées dans A18, non traitées ici) :
1. angle construit entre deux droites de la chasse passant par Saint-Palais ;
2. enluminure 11 en haute définition, prise de face, pour lire le « ? » ;
3. figure géométrique calculée (« bonne idée ») plutôt que lue.

## Fichiers

- Image annotée : `solutions/travail/A21_table_winchester_angles.png` (table redressée ; limites et cellules avec leurs angles ; candidats en couleur ; cap de 65° et ses symétriques ; épée ; sépale).
- Scripts : `solutions/travail/scripts/a21/` (`bounds2.py`, `ellipses.py`, `rect.py`, `unwrap.py`, `names2.py`, `sword.py`, `pipeline.py` pour le contrôle sur la photo 2026, `enum.py`, `arrivees.py`, `wikidata.py`, `castles.py`, `density.py`, `annot.py`).
- Données intermédiaires (scratchpad `chantier4/work/`) : `cells.json`, `arrivees.json`, `fortifs_wd.json`, `band_strip.png`, `table_redressee.png`.

## Sources

- [Winchester Round Table 2014-09-02.jpg](https://commons.wikimedia.org/wiki/File:Winchester_Round_Table_2014-09-02.jpg) (CC BY 4.0)
- [Round Table of Winchester 2026-07-12.jpg](https://commons.wikimedia.org/wiki/File:Round_Table_of_Winchester_2026-07-12.jpg) (CC0)
- Nominatim / OpenStreetMap (géocodage inverse) ; Wikidata Query Service (fortifications, coordonnées des châteaux des Marches Q2971513, de Lindoso Q5049784, de Bourdeau Q2968624 et du Bourget Q2968004)
- FAQ 1 à 7 : `travail/faq_1_a_7_transcription.txt` ; FAQ 8 : transcription du dépôt guuigs
