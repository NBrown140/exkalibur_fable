# A30 — Énigme 11 : l'angle du dernier chevalier par la Table de Winchester, π, les cartes, les 4 vagues et les six C

Rédigé le 16 octobre 2026. Les dossiers `exkalibur/` et `exkalibur_astra/` n'ont pas été lus. Les essais d'A18, A20, A21 et A22 (≈ 24 000) ne sont pas refaits ; ce rapport reprend leurs listes d'essais négatifs comme acquises et ne teste que ce qu'elles n'avaient pas couvert.

**Cibles** (sphère de 6 371 km, comme MyMaps) : Saint-Palais (43,3292 ; −1,0325) → château Bayard **64,995°** / tour d'Avalon **64,970°** en géodésique ; **67,41°** pour un segment droit tracé sur un écran ou une impression MyMaps (Web Mercator). Distances : 606,59 km (Bayard), 607,70 km (tour), D·π = 606,72 km. À 607 km, 0,1° = 1 km de dérive : une dérivation doit tomber à ± 0,2° de l'une des deux cibles pour « confirmer » Bayard.

**Scripts** : `scripts/a30_angles.py` (table, π, cartes, six C, arrivées) et `scripts/a30_vagues.py` (vagues, astérismes, image). Image : `A30_vagues_angles.png`.

---

## 0. Résultats en bref

| Piste | Résultat | Hasard | Verdict |
|---|---|---|---|
| 1. Table de Winchester, géométrie réelle (26 divisions, roi = 2) et modèles 24/25/26 ; candidats Galaad, Lancelot, Perceval, Hector de Maris, Mordred ; centres et bords ; deux sens ; roi N/E/S/O | 600 valeurs, **3** à ± 0,5° des deux cibles | 3,3 attendues | **Échec.** Aucun rayon de chevalier ne vaut 65° ni 67,4°. Seule observation structurelle : les deux cibles tombent dans la **cellule de Perceval** (55,1–68,6° sur la table réelle), chevalier de Munsalvaesche/Montsalvage. Mais FAQ07-001 dit que Montsalvage n'est lié au dernier chevalier que par le départ de l'angle, et la FAQ 8 exclut « son lien avec la Table ronde ». **Confiance que l'angle vienne de la table : < 5 %.** |
| 2. « Quasiment parfait » = fonction de π, 24, 15, 16, 193,1, 606,7, 360… | 83 547 valeurs d'expressions à 1 ou 2 opérations (33 389 contenant π) ; à ± 0,1° : 6 avec π pour 65,0 et 7 pour 67,4 | 12,3 attendues à ± 0,1° | **Échec.** La plus jolie, **D·π/9 = 67,413°** (à 0,002° de la cible écran), est exactement au niveau du hasard (0,5 attendue à ± 0,002°) et « ÷ 9 » n'a aucun sens dans l'énigme. 180/π = 57,3° ; 20π = 62,8° ; 21π = 66,0° : aucune n'arrive à moins de 10 km. **< 3 %.** |
| 3. Cartes à jouer : rang du valet (11) ou du cavalier (12) dans un cercle de 52, 32, 56, 78 ou 13 cartes, quatre couleurs | 155 valeurs ; 76,2° (11/52), 304,6° (11/13), 56,25° (32 cartes), 282,9° (11/14)… | 0,9 attendue à ± 0,5° | **Échec.** Les seuls voisins (67,50° = valet de cœur « position − ½ » dans un tarot de 56 ; 65,45° = 2 × 360/11) sont des conventions arbitraires déjà écartées. **< 3 %.** |
| 4. Les 4 vagues et « une partie du ciel » | Positions mesurées au pixel (blobs de luminance). 12 directions, 12 angles au sommet : la seule proche est **moyenne → petite = 69,4° sur la feuille, soit 64,4° ± 2° en nord vrai** (0,3 attendue à ± 2,5°). Astérismes : ajustement par similitude sur 14 quadrilatères d'étoiles, 2 chiralités ; **la tête du Dragon (Eltanin, Rastaban, Grumium, ν Dra) s'ajuste avec un résidu de 0,18 (appariement imposé par l'éclat)**, p ≈ 0,15 % par essai, ≈ 4 % sur 28 essais | voir § 6 | Les vagues **ne donnent pas l'angle d'E11**, ce que FAQ07-043 affirme déjà. L'astérisme « tête du Dragon » est **suggestif, non prouvé (≈ 20 %)** ; il renverrait au dragon blanc à trois têtes de l'enluminure 11 et au serpent de mer de la carte, et la direction du pôle céleste qu'il implique (cap ≈ 101° sur la feuille) ne sert pas E11. |
| 5. Relier les six C | Polygone Clermont–Cluny–Cîteaux–Clairvaux–Chartres–C6 pour 5 candidats : aucun angle intérieur ni aucune direction à 65°/67,4° qui ne soit la traversée elle-même (Saint-Palais → Grande-Chartreuse 65,01°, → Caussade 64,97° : circulaire). **Résultat secondaire : les 4 C de *Libera* sont concycliques à ± 1 km** (cercle de rayon 176,5 km centré à 47,3546 N, 2,7811 E, à 5 km au nord-ouest de **Sancerre**) ; Chartres est à 21 km de ce cercle ; Avalon et Saint-Palais en sont loin | ≈ 1 % pour la concyclicité | **Pas d'angle.** La figure des 6 C ne fournit rien sans le dernier C, lui-même défini par la traversée. Le cercle des 4 C est une curiosité à verser au dossier des C (A3) et à Montsalvage (un « centre de cercle » qui n'est pas Saint-Palais), pas à l'angle. |
| **Dérivation de l'angle** | **Toujours non établie.** | ≈ 85 000 essais nouveaux, tous au niveau du hasard | **< 10 %** (inchangé). Lecture structurelle la plus cohérente, non chiffrable : zone = un secteur (de la table ou de l'enluminure 11), rayon précisé ensuite ; la seule valeur « instrumentale » simple reste 67,5° = 3/16 de cercle (ENE), déjà notée en A20/A22, qui n'arrive qu'en convention écran (0,7 km de Bayard) et que rien ne rattache à un chevalier. |

---

## 1. Contraintes FAQ revérifiées (grep « angle », « dernier chevalier », « rayon », « cercle », « rapporteur », « cartes »)

| Source | Contenu | Effet |
|---|---|---|
| FAQ04-059 | « c'est un angle, en effet, par rapport à un cercle » | Un angle au centre d'un cercle (rose, table, cadran) |
| FAQ05-083, FAQ07-128 | Toujours le même angle ; « ça donne vraiment un angle, donc une direction » | Une seule valeur |
| FAQ05-108 | Même Table ronde que *Lux* : « cela devrait d'ailleurs vous aider » | La table de Winchester **aide** (identification, zone), sans donner un nombre (FAQ 8) |
| FAQ06-088 | L'angle ne se trouve ni ne se confirme dans une énigme précédente | Contre tout angle issu des tracés d'E1–E10 (A20) |
| FAQ07-001 | Montsalvage « est uniquement lié par le fait que vous allez depuis le château de Montsalvage suivre l'angle de ce dernier chevalier » | **Contre Perceval** (dont le château est précisément Munsalvaesche) |
| FAQ07-031 | « très parfaitement » permet d'appliquer l'opération « au centre du cercle à partir duquel nous suivons l'angle » | Montsalvage = centre du cercle ; l'opération (× π) se fait au centre |
| FAQ07-062 | Le dernier chevalier n'est pas dans l'enluminure 2 (les Neuf Preux) | Exclut Hector de Troie, Arthur, Charlemagne, Godefroy… ; compatible avec Lancelot, Hector de Maris, Ogier, La Hire, Mordred, Bayard |
| FAQ07-071, 07-100, 06-257, 07-106 | Un jeu de cartes aide à identifier le dernier chevalier « et même vice-versa » ; ancêtres des cartes **françaises** uniquement ; noms des figures « dès le XVe-XVIe siècle », certaines versions « beaucoup plus utiles que d'autres » | Les valets du jeu de Paris : Lancelot (♣), Hector (♦), Ogier (♠), La Hire (♥) |
| FAQ07-086 | L'enluminure 11 confirme « la bonne **zone** de l'angle et ensuite [permet de] repréciser au sein de cette zone quel est le bon **rayon** » | Deux temps : un secteur, puis un rayon |
| FAQ07-141 | Rapporteur calqué sur une impression MyMaps, Google Earth Pro pour les cercles | Convention écran possible (67,4°) |
| FAQ07-170, 07-050 | Le dernier chevalier se trouve par une crypto, « plusieurs façons » | |
| FAQ07-222 | Le narrateur comme dernier chevalier : « Compliqué puisque c'est un mythe, mais… excellente question » | Lu littéralement : **le dernier chevalier est un mythe**, le narrateur est réel ; Bayard ne serait pas « le » dernier chevalier mais une « excellente question » |
| FAQ07-256 | On dépasse le lieu du dernier chevalier « très finement » | |
| FAQ07-267 | « il est quasiment parfait » | « Quasiment » colle mieux à **65° lu comme un nombre rond** (64,97–64,995°) qu'à une fonction exacte de π |
| FAQ 8 | Rapporteur et **calcul** d'un angle ; pas de maths de haut niveau, « la bonne idée » ; ni un nombre de la bio ni de son lien avec la Table ; le lieu du dernier chevalier **confirme** la méthode ; « rayon » est le mot le plus proche ; l'enluminure 11 aide à l'identifier et « peut se prendre comme carte rudimentaire » ; la table de *Lux* seule ne suffit pas ; le jeu de cartes de l'enluminure 11 sert « pour autre chose » ; les vagues sont « essentielles pour vous orienter correctement sur une des énigmes » (mais FAQ07-043 : pas la direction de l'ultime traversée) ; « relier les six C » ; « la combinaison des cinq C est importante » | |
| FAQ03-131, 07-061, 02-202 | Rose de la carte : I = N sous la main ; même sens obligatoire ; « pas banale » | 16 aires peintes (A22) |

---

## 2. Piste 1 — la Table de Winchester

### 2.1 Géométrie documentée
- Table de 5,5 m de diamètre, 1,2 t, chêne abattu entre 1250 et 1280 ; peinte sous Henri VIII (1516–1522) : 24 places alternées vert et blanc (« dartboard »), le roi (Henri VIII en Arthur) peint à la place d'Arthur, rose Tudor au centre, 24 noms en or ([Wikipedia](https://en.wikipedia.org/wiki/Winchester_Round_Table), [Atlas Obscura](https://www.atlasobscura.com/places/winchester-round-table), Biddle 2000). Le site du Hampshire County Council refuse les requêtes automatiques (403).
- Mesure A21 (photo 2014 redressée, contrôle photo 2026) : **26 divisions**, le roi en occupe 2 (26,2°), pas moyen 13,9° ; cellules réelles irrégulières de 12,4° à 15,4°. Ordre horaire vu de face depuis le roi : Galahallt 1 (13,1–27,4°) … Launcelot 2 (27,4–41,0°) … Pcyvale 4 (55,1–68,6°) … Ectorde marys 18 (249,9–263,7°) … Mordrede 24 (332,5–346,9°), ce qui est la numérotation d'E5 (6.4 = Trystram → S, etc.).

### 2.2 Le « dernier chevalier » par les cartes
- Valets français : **Lancelot (trèfle)**, **Hector (carreau)**, **Ogier (pique)**, **La Hire (cœur)**. Sur la table figurent Lancelot (n° 2) et Ector de Marys (n° 18). « Vice-versa » : le jeu identifie le chevalier, et le chevalier (de la table) identifie le valet.
- Lectures de « dernier » : Mordred (24e nom, à senestre du roi) ; Hector de Maris (le dernier des deux valets sur la table, et chez Malory le chevalier qui prononce l'éloge funèbre de Lancelot) ; Lancelot ; Ogier le Danois (emmené par Morgane à **Avalon**, où il vit encore : son « lieu » serait précisément la destination, ce qui ferait de lui un « confirmateur » naturel) ; Bayard (dossier 11). FAQ07-222 (« c'est un mythe ») plaide pour un chevalier légendaire plutôt que pour Bayard.
- Aucune de ces identités ne fournit un nombre utilisable (FAQ 8), et aucun rayon de ces chevaliers ne vaut 65° ni 67,4° (ci-dessous).

### 2.3 Rayons (`a30_angles.py`, § A)
Rayons des candidats, roi au nord, sens horaire, centres de cellule :

| Modèle | Galaad | Lancelot | Perceval | Hector | Mordred |
|---|---|---|---|---|---|
| 24 secteurs de 15°, roi = limite | 7,5 | 22,5 | 52,5 | 262,5 | 352,5 |
| 25 secteurs de 14,4°, roi centré | 14,4 | 28,8 | 57,6 | 259,2 | 345,6 |
| 26 divisions, roi = 2 | 20,8 | 34,6 | 62,3 | 256,2 | 339,2 |
| Table réelle (A21) | 20,2 | 34,2 | 61,8 | 256,8 | 339,7 |
| Table réelle, centroïde d'encre | 20,1 | 35,5 | 62,5 | 257,2 | 340,6 |

600 valeurs (5 modèles × 5 candidats × {bord bas, centre, bord haut} × {horaire, antihoraire} × {roi N, E, S, O}), **3 à ± 0,5°** des cibles pour 3,3 attendues :
- 67,50° écran : centre de Lancelot, antihoraire, roi à l'est (24 secteurs) — convention triple, arbitraire ;
- 64,80° géo : bord haut de Perceval = 9 × 14,4 (25 secteurs) — déjà exclu (A16, FAQ 8) ;
- 67,80° écran : bord haut de la cellule réelle de Perceval (encre).

Les deux cibles tombent dans la **cellule de Perceval** quel que soit le modèle (24 secteurs : Lyonel). C'est la seule « zone » que la table offre ; elle n'a de sens que si le dernier chevalier est Perceval, ce que FAQ07-001 et la FAQ 8 (« ni son lien avec la Table ») découragent. Et même alors, « repréciser le rayon » dans un secteur de 13,5° exigerait une seconde source (l'enluminure 11) que A18 n'a pas su lire à ± 0,2°.

**Verdict : échec, < 5 %.**

---

## 3. Piste 2 — « quasiment parfait » : l'angle est-il une fonction de π ?

`a30_angles.py`, § B. Constantes : π, φ, e, 1–13, 15, 16, 24, 25, 26, 32, 52, 90, 180, 360, D = 193,125, D·π ; opérations + − × ÷, une ou deux opérations, plus les conversions radians/degrés. **83 547 valeurs distinctes** (mod 360), dont 33 389 contiennent π. Densité locale dans la bande 30–120° : 123 valeurs par degré avec π, 263 toutes constantes.

| Cible | Fenêtre | Avec π : trouvées / attendues | Exemples |
|---|---|---|---|
| 65,0 géo | ± 0,1° | 6 / 12,3 | (11 + D)/π = 64,98 ; (24 + 180)/π = 64,94 ; (180 − π)/e = 65,06 |
| 67,4 écran | ± 0,1° | 7 / 12,3 | **D·π/9 = 67,413** ; 24π − 8 = 67,40 ; (π + 180)/e = 67,37 |
| 65,0 géo | ± 0,5° | 61 / 61,5 | 90 − 8π = 64,87 ; 13π + 24 = 64,84 |
| 67,4 écran | ± 0,5° | 50 / 61,5 | 180/π + 10 = 67,30 ; D/3 + π = 67,52 |

Les valeurs « nommées » : 180/π = 57,30° (arrivée à 81 km d'Avalon) ; 20π = 62,83° (23 km) ; 21π = 65,97° (10,6 km) ; 2 rad = 360/π = 114,6° ; π × 20,68 = 65 (20,68 n'est rien). **Aucune expression naturelle.** D·π/9 est à 0,002° de la cible écran, mais avec 33 000 valeurs on attend 0,5 coïncidence à ± 0,002° par cible, et « diviser par 9 » n'est appelé par rien (ni 9 pions, ni 9 chevaliers d'E2, ni le 9.7 d'E5, qui donneraient autant d'autres diviseurs). **< 3 %.**

Lecture retenue de FAQ07-267 : « quasiment parfait » = l'angle calculé est un **nombre rond** (65), que la géodésie réelle ne réalise qu'à 0,005–0,03° près. Cela favorise la convention géodésique (65°) sur l'écran (67,4°, qui n'est « rond » qu'en seizièmes de cercle).

---

## 4. Piste 3 — cartes à jouer

`a30_angles.py`, § C. Pour chaque jeu (52 ; 32 ; 56 = tarot à 14 rangs ; 78 ; 48) et chaque couleur dans l'ordre cœur-carreau-trèfle-pique, position du valet (et du cavalier) convertie en angle de cinq façons (pos/N, (pos−1)/N, (pos−½)/N, rang/N, rang/rangs). 155 valeurs, 0,9 attendue à ± 0,5° des cibles :

- 11/52 × 360 = **76,15°** ; 11/13 × 360 = **304,6°** ; valet de 32 cartes (5e de 8) = 56,25° ; 11/14 (tarot) = 282,9° ; 12/14 = 308,6° ; 11/32 = 123,75°.
- Voisins : 67,50° (valet de cœur, « position − ½ » dans un tarot de 56) et 64,29° (idem, « position − 1 ») — artefacts de convention ; 65,45° = 2 × 360/11 (A16 : 4,8 km de dérive, non retenu) ; « 9,4 cartes de 6,92° » = 65,08° : nombre non entier.

**Verdict : échec, < 3 %.** Si le jeu de cartes sert « pour autre chose » (FAQ 8), ce n'est pas pour l'angle.

---

## 5. Piste 5 — les six C

`a30_angles.py`, § E. Coordonnées d'A3 (Clermont 45,7787/3,0866 ; Cluny 46,4343/4,6589 ; Cîteaux 47,1285/5,0939 ; Clairvaux 48,1483/4,7885 ; Chartres 48,4479/1,4875) ; sixièmes C candidats d'A16/A20 : Grande-Chartreuse, Chalais, Crozes-Hermitage, Caussade, Caylus.

- **Polygone des 6 C** : angles intérieurs fixes à Cluny 143,5°, Cîteaux 145,3°, Clairvaux 110,5° ; à Clermont 43,0° (Chartreuse) à 156,3° (Caussade) ; à Chartres 38,2° à 83,0° ; au 6e C 27,2° à 34,6°. Aucun ne vaut 65° ni 67,4°.
- **Directions entre C, Saint-Palais, Avalon** (144 directions × 2 conventions) : les seules à ± 0,5° sont Saint-Palais → Avalon / Grande-Chartreuse / Caussade, c'est-à-dire la traversée elle-même (circulaire, attendu : le 6e C est *sur* la droite).
- **Angles au sommet** (252) à ± 0,3° : 7 trouvés pour 1,7 attendus, mais tous impliquent Saint-Palais ou Avalon avec Chartres (ex. à Chartres, Saint-Palais / Avalon = 67,29° ; à Cîteaux, Clermont / Avalon = 67,62°) : coïncidences qui dépendent de l'arrivée, donc inutilisables pour la dériver.
- **Cercle par les 5 C connus** : centre 47,307 N, 2,910 E, rayon 167,9 km, résidus de −3,4 à +2,8 km. **Cercle par les 4 C de *Libera*** : centre **47,3546 N, 2,7811 E**, rayon **176,5 km**, résidus **+0,2, −0,9, +1,0, −0,3 km**. Quatre points pris à 84–142 km les uns des autres et concycliques à ± 1 km : pour trois points fixés, un quatrième tombe dans une bande de ± 1 km autour du cercle avec une probabilité de l'ordre de 1 %. Le centre est à 5 km au nord-ouest de Sancerre, 4 km de Sens-Beaujeu, 12 km de Cosne-sur-Loire ; Chartres en est à 155 km (21 km à l'intérieur du cercle), Saint-Palais à 538 km, Avalon à 329 km. Rien n'en sort pour l'angle d'E11 (les caps du centre vers Avalon et Saint-Palais valent 129,5° et 215,0°). À verser aux dossiers des C et de Montsalvage, à titre de curiosité : c'est un « centre de cercle » que personne n'a regardé.

**Verdict : pas d'angle (< 3 %).**

---

## 6. Piste 4 — les quatre vagues et « une partie du ciel »

### 6.1 Description et mesure (`a30_vagues.py`)
Sur `Photos/00_carte_generale_excalibur.jpg` (1 920 × 2 560), les vagues sont quatre déferlantes isolées dans le golfe de Gascogne, toutes de même forme (corps sombre bleu-vert, crête d'écume blanche en haut à droite, enroulée vers la gauche, comme une virgule), de tailles nettement décroissantes. Détection par seuil de luminance (± 28 autour de la médiane) ; centre = milieu crête/corps :

| Vague | Pixel (x, y) | Aire de la crête | Position |
|---|---|---|---|
| grande | (790, 1395) | 1 116 px | au large de la pointe de l'Armorique, à mi-chemin de l'Asturie |
| moyenne | (828, 1565) | 462 px | 170 px sous la grande, légèrement à droite |
| petite | (1015, 1495) | 216 px | à l'est, devant l'Aquitaine, au pli vertical de la carte |
| minuscule | (948, 1595) | 63 px | entre la moyenne et la petite, en bas |

Les positions d'A8 (relevé à l'œil, affichage 1 500 × 2 000) sont confirmées à ± 20 px. Image annotée : `A30_vagues_angles.png`.

### 6.2 Directions et angles
12 directions sur la feuille, à corriger de ≈ −5° ± 1° pour le nord vrai de la géographie peinte (A22) : grande → moyenne 167,5° ; grande → petite 113,9° ; grande → minuscule 141,7° ; **moyenne → petite 69,4° (64,4° en nord vrai)** ; moyenne → minuscule 103,9° ; petite → minuscule 213,8°, et leurs opposées. Angles au sommet : 25,8° à 116,3°, aucun à 65 ± 1°. Une direction sur douze à moins de 2,5° d'une cible, pour 0,33 attendue : non significatif, et FAQ07-043 dit expressément que les vagues n'indiquent pas la direction de l'ultime traversée. Rapports de distances : grande–moyenne 174 px, moyenne–minuscule 124, petite–minuscule 120, moyenne–petite 200, grande–petite 245, grande–minuscule 254.

### 6.3 Astérisme ?
Ajustement par similitude (Procrustes sans réflexion) des quatre vagues, appariées **par taille décroissante**, sur 14 quadrilatères d'étoiles appariés **par éclat décroissant**, en projection gnomonique, dans les deux chiralités (vue du ciel ; projection au sol = miroir). Résidu = rms / dispersion. Hasard (4 points uniformes, appariement imposé) : médiane 0,85, 5e centile 0,45, 1er centile 0,31.

| Astérisme (ordre d'éclat) | Chiralité | Résidu | Rotation |
|---|---|---|---|
| **Tête du Dragon** : Eltanin 2,2 – Rastaban 2,8 – Grumium 3,75 – ν Dra 4,1 | vue du ciel | **0,177** | −100,9° |
| Petite Ourse (cuve) | miroir | 0,36 | |
| Lyre (parallélogramme) | vue du ciel | 0,36 | |
| Flèche (Sagitta) | vue du ciel | 0,50 | |
| Grande Ourse (cuve du Chariot : Dubhe, Merak, Phecda, Megrez) | miroir | 0,66 | |
| Croix du Sud (Acrux, Mimosa, Gacrux, δ) | miroir | 0,66 (A8 : négatif, confirmé) | |
| Carré de Pégase, Corbeau, Cancer, Cassiopée, Hercule, Dauphin, Orion | — | 0,63 à 1,1 | |

- P(résidu ≤ 0,177) par tirage uniforme ≈ 0,15 % ; sur 28 essais (14 astérismes × 2 chiralités) ≈ **4 %**. Avec appariement libre (24 permutations), la Croix du Sud en miroir fait 0,18 (petite et minuscule échangées), le Corbeau 0,20, la cuve du Chariot 0,22 : le signal de la tête du Dragon tient à l'ordre d'éclat, qui est aussi le seul appariement non arbitraire.
- Pour : la décroissance d'éclat de la tête du Dragon (2,2 → 2,8 → 3,75 → 4,1 pour la double ν) est aussi contrastée que les tailles des vagues ; le Dragon fait écho au dragon blanc à trois têtes de l'enluminure 11 (FAQ 8 : couleur et têtes « dans le cahier des charges ») et au serpent de mer au nord de l'Écosse (FAQ02-105, « trois têtes ») ; Thuban (α Dra) fut l'étoile polaire, ce qui colle à « orienter ».
- Contre : aucune confirmation FAQ (NRP sur la projection terrestre d'éléments célestes, FAQ06-207 ; NRP sur une carte des constellations, FAQ 8) ; la rotation de l'ajustement place le nord céleste au cap ≈ 101° de la feuille, sans usage évident ; quatre vagues de même forme peuvent aussi n'être que quatre tailles (ordre 1-2-3-4) et pas des étoiles.
- **Confiance ≈ 20 %** que les vagues soient un astérisme, et ≈ 15 % que ce soit la tête du Dragon. Dans tous les cas, **rien pour l'angle d'E11**.

### 6.4 « Une partie du ciel » sur la carte (FAQ06-151)
Littéralement, la carte en montre déjà : nuages peints sur toute la moitié nord (Flandria, mer du Nord), ange souffleur en haut à droite (vent de nord-est, FAQ01-061 « repère météorologique »), et un grand disque pâle (lune ou soleil) derrière la vergue, en haut à gauche. L'auteur a pu répondre « oui » pour ces éléments sans qu'aucune constellation soit cachée. La question reste ouverte ; elle ne concerne pas l'angle.

---

## 7. Synthèse

1. **Aucune des cinq pistes ne dérive l'angle.** Table réelle (600), π (83 547), cartes (155), vagues (24 + 672 ajustements), six C (≈ 550) : partout le nombre de coïncidences est celui du hasard, et les plus belles (D·π/9 = 67,413° ; moyenne → petite = 64,4° ; bord de Perceval 64,8°) sont des artefacts de volume. Avec A18–A22, on dépasse **100 000 essais** sans qu'une valeur à ± 0,2° de 65,0° ou 67,4° ait une justification qui ne soit pas un choix libre.
2. **Ce que les FAQ dessinent, structurellement** : un angle *calculé* (FAQ 8), nombre « quasiment parfait » (donc probablement **65** rond, en géodésique), suivi depuis Montsalvage *centre d'un cercle* (FAQ07-031, FAQ04-059 ; le mot « rayon ») ; une *zone* confirmée par l'enluminure 11, puis un *rayon* précisé (FAQ07-086) ; un dernier chevalier **mythique** (FAQ07-222) identifié par les valets français (Lancelot ♣, Hector ♦, Ogier ♠, La Hire ♥) croisés avec la table (Lancelot n° 2, Hector n° 18) ou avec Avalon (Ogier) ; son « lieu », non ponctuel, qui *confirme* la méthode (FAQ 8). Bayard n'est pas exclu comme lieu (château Bayard à 0,02 % de D·π), mais FAQ07-222 suggère que « le dernier chevalier » du texte est un personnage de légende, et que Bayard est la lecture « excellente question » par laquelle l'auteur confirme l'arrivée.
3. **La seule valeur instrumentale simple** reste **67,5° = 3/16 de cercle (ENE)** : rayon olive de la rose à 16 aires de la carte, séparateur NE/E du pommeau, et, si l'on tient au *perfectissimum* de Vitruve, « 16 appliqué au centre du cercle » = partager le cercle en 16 depuis Montsalvage. Elle n'arrive à Bayard (0,7 km) et à la tour (1,5 km) qu'en convention écran, et rien ne désigne le troisième seizième plutôt qu'un autre (ni les trois croix, ni le « 3 » de l'enluminure, ni les 3 têtes du dragon ne sont reliés à un chevalier). **≈ 10 %**, inchangé depuis A22.
4. **Dérivation de l'angle d'E11 : non établie, < 10 %.** L'arrivée Bayard/Avalon reste portée par D·π, Hugues d'Avalon (E8) et « aux portes d'Avalon » (E12), pas par l'angle.
5. **Pistes qui restent** (hors de ce rapport) : (a) identifier formellement le dernier chevalier *mythique* et son « lieu » non ponctuel (Ogier → Avalon est la seule identité dont le lieu est la destination elle-même ; Hector de Maris, Lancelot, Mordred n'ont pas de lieu à 607 km de Saint-Palais) ; (b) lire le « ? » de l'enluminure 11 (1, 3, 5 → 7 : les cardinales I, III, V, VII de la rose ; 1 + 3 + 5 + 7 = 16 = *perfectissimum*, à rapprocher de « 1F' » et de « très parfaitement ») et chercher si cette rose de l'enluminure donne un **secteur** (la « zone ») ; (c) le cercle des 4 C centré près de Sancerre, pour le dossier Montsalvage.

---

## 8. Sources et essais négatifs

**Sources** : FAQ 1–7 (`faq_1_a_7_transcription.txt`, lignes citées) ; FAQ 8 (`scratchpad/faq/faq8_guuigs.txt`) ; [Wikipedia — Winchester Round Table](https://en.wikipedia.org/wiki/Winchester_Round_Table) ; [Atlas Obscura](https://www.atlasobscura.com/places/winchester-round-table) ; [fr.wikipedia — Valet (carte à jouer)](https://fr.wikipedia.org/wiki/Valet_(carte_%C3%A0_jouer)) ; mesures de la table d'A21 (`chantier4/work/cells.json`) ; coordonnées d'étoiles (catalogue Hipparcos, J2000, valeurs usuelles) ; A3 pour les C ; A22 pour le nord de la carte peinte.

**Comptabilité des essais** : table 600 ; expressions 83 547 valeurs distinctes (33 389 avec π) ; cartes 155 ; vagues 12 directions + 12 angles + 28 ajustements imposés + 672 permutés ; six C 288 directions + 252 angles + 5 polygones + 2 cercles ; arrivées 15. **≈ 85 600**, tous au niveau du hasard. Coïncidences signalées pour ne pas être « redécouvertes » : D·π/9 = 67,413° ; (11 + D)/π = 64,98° ; 24π − 8 = 67,40° ; centre de Lancelot antihoraire roi à l'est = 67,5° ; bord haut de Perceval 64,8°/67,8° ; moyenne → petite 64,4° (nord vrai) ; à Chartres, Saint-Palais / Avalon = 67,29° ; Saint-Palais → Grande-Chartreuse 65,01°.
