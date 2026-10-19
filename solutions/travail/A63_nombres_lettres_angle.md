# A63 — La règle « nombre ↔ lettre » appliquée à l'angle de l'énigme 11

Travail du 19 octobre 2026. La conversion « un nombre est un rang dans l'alphabet » a fonctionné deux fois : en E5 (décimales de π → CARNAC) et en E11 (ιϜʹ = 16 → 16e lettre grecque = π, rapport A58). Elle a peut-être fonctionné une troisième fois en E6 (5 et 10 → V et X, rapport A53). La question posée : la même règle donne-t-elle l'angle de 65° de « suis l'angle du dernier chevalier », ou quelque chose pour les « troisième et onzième » de l'énigme 12 ?

**Sources lues** (dépôt principal, en lecture seule) : `00_SOLUTION_FINALE.md` (énigme 11, § V.3 et V.4), `liste_12_indices_excalibur.md` (textes 11 et 12, préambule), rapports A58, A30, A35, A38, A48 et A57, transcription des FAQ 1 à 7, FAQ 8 (`faq8_wrapped.txt`). Je n'ai ouvert ni `exkalibur/` ni `exkalibur_astra/`.
**Scripts** (dans `travail/scripts/`) : `A63_nombres_lettres_angle.py` fait tous les calculs, `A63_figure.py` produit la figure. **Figure** : [`A63_lettres_cercle.png`](A63_lettres_cercle.png). Les commandes sont en annexe.

---

## 0. Résultat

1. **La règle ne donne pas l'angle.** J'ai fait environ **7 500 essais** en quatre familles : valeur numérique des noms, lettre placée sur un cercle, mots du texte d'E11, lettres 3 et 11 d'E12. Le nombre de touches est partout **au niveau du hasard, ou en dessous** :
   - noms : 15 touches pour 16,9 attendues ;
   - lettre sur un cercle : 1 pour 5,2 ;
   - texte d'E11 : 23 pour 17,9 (P = 0,13) ;
   - « troisième et onzième » : aucun placement à moins de 6° d'un azimut utile.
2. **Le critère fixé d'avance (§ 1) n'est rempli nulle part.** Avec les deux clés de la chasse (rang latin d'E5, rang grec d'E11), les six candidats désignés d'avance ne donnent jamais 65° :
   - OGIER 54, HOGIER 62, LANCELOT 82, BAYARD 51, ROLAND 64, HECTOR 69, DERNIER CHEVALIER 156 (A = 1) ;
   - 49 à 168 en rang grec, jamais 65.
3. **Un résultat de méthode, qui compte plus que les chiffres : la valeur d'un nom ne pouvait pas faire preuve, même en cas de succès.** Un mot français de six lettres vaut 65 dans 3,5 % des cas (A = 1) et 5,4 % (rang grec). Sur les 18 essais « propres », le hasard prévoyait 0,46 touche, soit environ 37 % de chances d'en voir au moins une. Une valeur tombant juste aurait été une coïncidence de niveau attendu, comme AVALON = 65 (A58).
4. **Deux coïncidences, notées ici pour qu'on ne les redécouvre pas comme des preuves :**
   - **Hector → ε → 67,5°.** En grec, Ἕκτωρ commence par ε, la 5e lettre. Le centre du 5e secteur d'un cercle à 24 lettres est à 67,5°, le cap « écran » (67,41°). Cela exige trois choix arbitraires (alphabet grec, centre du secteur, convention écran). C'est la seule touche sur 864 essais du même type, pour 5,2 attendues.
   - **ROLANT en hébreu consonantique vaut 295, et 360 − 295 = 65.** Cela exige une translittération et une lecture antihoraire : 1 touche sur 324 essais, pour 1,6 attendue.
5. **Ce que l'exercice apprend tout de même.** Quel que soit l'alphabet (23, 24 ou 26 lettres, latin ou grec), 64,97° et 67,41° tombent tous deux dans le **5e secteur**, celui de E / ε. Si l'« aide » de l'enluminure 11 sert à « confirmer la zone de l'angle » avant de « repréciser le bon rayon » (FAQ07-086), et si cette zone était un secteur de lettre, ce serait E. Seuls **Hector / Ector** et **Érec** commencent par cette lettre. Ce n'est pas une dérivation : 1 candidat sur une dizaine, et la lecture par secteurs de lettres est la nôtre, pas celle de l'auteur. Confiance ≤ 5 %.
6. **Énigme 12.** Les « troisième et onzième » convertis en lettres donnent C et K, γ et λ, T et R (dans le Pater). Placées sur un cercle, une horloge ou un rapporteur, ces lettres ne visent ni K1 (126,8°), ni les rayons de tierce et de la onzième heure (125,5° et 259,2°), ni le château Bayard (236,4°). Ce résultat confirme A58 : la conversion n'apporte rien à la clairière.
7. **Verdict.** L'angle reste **mesuré sur l'arrivée, pas dérivé** (< 10 %, inchangé). Le compte total des essais passe d'environ 205 000 à environ 212 500.

---

## 1. Critères fixés avant tout calcul

Je les ai écrits dans l'en-tête du script avant de le lancer. Une réserve : je connaissais déjà les valeurs données par A58 (AVALON = 65, ROLAND = 64, OGIER = 54).

- **Cibles.** Le cap géodésique Saint-Palais → tour d'Avalon vaut 64,97° (65,00° vers le château Bayard) ; je tolère ± 0,2°, soit environ 2 km à 607 km. Le cap d'un segment droit sur l'écran ou une impression MyMaps (Web Mercator, A30) vaut 67,41° ; je tolère ± 0,3°. Avec la cible écran, la valeur 67 est trop loin (0,41°, soit 4 km) ; 67,5 est accepté.
- **Objets désignés d'avance.** Ce sont les six lectures défendues par 00, A38 et A42 :
  - Ogier ou Hogier ;
  - Lancelot ;
  - Bayard ;
  - Roland ou Rolant (valet de carreau de Rouen, A38) ;
  - Hector (valet de carreau moderne) ;
  - l'expression « (le) dernier chevalier ».

  Les 24 noms de Winchester, Perceval, Mordred, Galaad, Bédivère, Girflet, La Hire, Du Guesclin, Maximilien (« der letzte Ritter »), Lohengrin et les expressions « last knight » ou « ultimus eques » sont testés aussi. Ils comptent comme essais supplémentaires, sans statut prioritaire.
- **Conversions « de la chasse ».** Ce sont le rang latin à 26 lettres, A = 1 (la clé d'E5), et le rang grec, α = 1 (la clé d'E11). La valeur obtenue se lit comme un cap : depuis le nord, dans le sens horaire.
- **Ce qui serait convaincant.** Un objet désigné d'avance, une conversion de la chasse et la cible atteinte, le tout avec une probabilité de hasard, sur l'ensemble de la famille d'essais, d'au plus 1 %. Une touche obtenue par une autre conversion ne serait qu'un indice, à juger sur le compte global. Tout le reste est une coïncidence.

**Ce que disent les FAQ d'une dérivation**, et qui a guidé le choix des familles :
- l'angle est un angle « par rapport à un cercle » (FAQ04-059) ;
- il faut « un rapporteur » et « calculer un angle » (FAQ 8) ;
- il n'y faut pas de « maths de très haut niveau », mais « la bonne idée » (FAQ 8) ;
- le lieu du dernier chevalier « confirme la méthode de **décryptage** de l'angle », mot de l'auteur de la question, approuvé par l'auteur de la chasse (FAQ 8) ;
- le dernier chevalier « se trouve grâce à une crypto » (FAQ07-170) ;
- l'enluminure 11 aide à l'identifier (FAQ 8) et à « confirmer la zone de l'angle », puis le « bon rayon » (FAQ07-086) ;
- l'angle est « quasiment parfait » (FAQ07-267) ;
- il ne vient ni de la biographie, ni de la place à la Table (FAQ 8), ni d'une énigme précédente (FAQ06-088).

Le mot « décryptage » et la « crypto » rendent la piste « nombre ↔ lettre » légitime. Aucune réponse ne la désigne.

---

## 2. Famille A : la valeur numérique des noms

**Clés (9).** Rang latin 26 (A = 1), latin 24 (I = J, U = V), latin 23, alphabet inversé (Z = 1, contrôle), table latine d'Agrippa (valeurs hébraïques : A = 1 … K = 10, L = 20 … T = 100…), isopséphie grecque (translittération, 8 variantes : ε ou η, ο ou ω, C en κ ou σ, H muet ou η), rang grec (α = 1), hébreu consonantique (voyelles muettes, variantes tet/tav, samekh/shin, kaf/qof), chronogramme (seules les lettres I, V, X, L, C, D, M comptent).
**Lectures en cap (4).** Il y en a quatre : v (nord, sens horaire), 360 − v (nord, sens antihoraire), 90 − v (convention mathématique : depuis l'est, sens antihoraire) et 180 − v (rapporteur lu depuis l'autre bord). Les valeurs supérieures à 360 sont prises modulo 360.

**Valeurs des candidats désignés d'avance**

| Nom | latin 26 (E5) | latin 24 | rang grec (E11) | isopséphie | Agrippa | hébreu | chronogramme |
|---|---|---|---|---|---|---|---|
| OGIER | 54 | 52 | 49 / 60 | 188 / 921 | 151 | 219 | 1 |
| HOGIER | 62 | 60 | 49 à 67 | 188 à 929 | 159 | 224 | 1 |
| LANCELOT | 82 | 77 | 85 à 104 | 506 à 1 419 | 239 | 145 à 616 | 200 |
| BAYARD | 51 | 48 | 45 | 508 | 488 | 216 | 500 |
| ROLAND | **64** | 60 | 61 / 70 | 255 / 985 | 195 | 290 | 550 |
| ROLANT | 80 | 75 | 76 / 85 | 551 / 1 281 | 291 | **295** / 686 | 50 |
| HECTOR | 69 | 66 | 66 à 77 | 495 à 683 | 246 | 240 à 711 | 100 |
| DERNIER CHEVALIER | 156 | 149 | 142 / 150 | 1 027 / 1 039 | 1 054 | 718 | 657 |
| LE DERNIER CHEVALIER | 173 | 165 | 158 / 168 | 1 062 / 1 077 | 1 079 | 748 | 707 |

Formes grecques exactes, pour mémoire :
- Ἕκτωρ : isopséphie 1 225, rang 75 ;
- ἔσχατος (« dernier ») : 1 376 ;
- ἔσχατος ἱππεύς (« dernier cavalier ») : 2 151, soit 351° modulo 360.

Autres valeurs :
- CHEVALIER : 83 ;
- CAVALIER : 71 ;
- VALET : 60 ;
- LAST KNIGHT : 121 ;
- ULTIMUS EQUES : 182 ;
- MAXIMILIEN : 109.

Aucune de ces valeurs ne vaut 65.

**Résultat.** Sur 3 204 essais (89 graphies × 9 clés × 4 lectures), on observe **15 touches pour 16,9 attendues**. Le taux de hasard a été mesuré, clé par clé et lecture par lecture, sur 1 500 mots français de même longueur. Les touches :

| Objet | Clé, lecture | Valeur | Hasard pour cet essai |
|---|---|---|---|
| ROLANT (désigné) | hébreu consonantique, 360 − v | 295 → 65° | 0,3 % |
| GALAHALLT (siège 1 de Winchester) | rang grec, direct | 65 | 0,6 % |
| PCYVALE (siège 4) | rang grec, direct | 65 | 3 % |
| GALAAD | latin 24 ou 23, 90 − v | 25 → 65° | 0,1 % |
| DU GUESCLIN | A = 1 et rang grec, 180 − v | 115 → 65° | 2-5 % |
| LAST KNIGHT | latin 24 ou 23, 180 − v ; Agrippa, 90 − v | 115 ; 385 | 2 % ; 0,1 % |
| TERRAIL | Agrippa, 360 − v | 295 → 65° | 0,3 % |
| HECTOR DE MARES, PERCEVAL LE GALLOIS, LACOTEMALE TAYLE | hébreu consonantique (diverses lectures) | 1 015 ; 745 ; 655 | ≈ 2 % |
| KEU | isopséphie, direct | 425 → 65° | 1 % |

**Lecture.**
- **Candidats désignés d'avance** : 324 essais, 1,6 touche attendue, 1 observée (ROLANT, avec une clé et une lecture secondaires).
- **Clés de la chasse en lecture directe** : 18 essais, 0,46 touche attendue, **0** observée.
- Galaad (siège 1 de la table) est exclu par la FAQ 8, qui écarte la place à la Table. De plus, Galaad et Galahallt ne touchent qu'avec des clés secondaires.
- ROLAND = 64 avec la clé d'E5 manque la cible de 1° : la dérive serait de 10,5 km à 607 km.
- **Limite de la famille** : l'ordre de grandeur des noms (45 à 105) entoure 65, ce qui rend toute touche bon marché. Même une touche dans les 18 essais propres aurait eu 37 % de chances d'être due au hasard. Le critère du § 1 était donc **impossible à remplir** par cette voie. C'est un résultat en soi : si l'auteur avait voulu une gématrie, rien n'aurait permis à un joueur de la confirmer, ce qui contredit le « confirmateur de la méthode » de la FAQ 8.

## 3. Famille B : une lettre placée sur un cercle ou un rapporteur

**Graduations (48).** On place la lettre de rang k, dans un alphabet de N lettres, de six façons : au bord du secteur (k·360/N), au bord précédent ((k − 1)·360/N), au centre du secteur ((k − ½)·360/N), sur un rapporteur (k·180/N), sur un rapporteur gradué de A à 0° jusqu'à la dernière lettre à 180° ((k − 1)·180/(N − 1)), ou au centre d'un secteur de rapporteur. Chacune se lit dans le sens horaire ou antihoraire. Les alphabets sont le latin à 23, 24 et 26 lettres et le grec à 24.

**Lettres qui touchent une cible** (toutes les graduations confondues) :

| Alphabet | Graduation | Lettre | Cap |
|---|---|---|---|
| latin 26 | rapporteur, A = 0° … Z = 180° (pas de 7,2°) | **J** (10e) | 64,8° (géodésique, à 0,17°) |
| latin 24 et grec 24 | centre du 5e secteur de 15° | **E / ε** | 67,5° (écran) |
| latin 24 et grec 24 | rapporteur, k × 7,5° | **I / ι** (9e) | 67,5° (écran) |
| latin 24 et grec 24 | centre de secteur, sens antihoraire | **V / υ** (20e) | 67,5° (écran) |

Sur les 1 188 positions (lettre × graduation), 7 touchent, soit 0,6 %. 65° n'est atteint que par le rapporteur latin à 25 intervalles. Les autres touches passent toutes par 67,5° = 4,5 × 15° = 9 × 7,5°, c'est-à-dire par la convention écran. C'est la valeur « instrumentale » qu'A20, A22 et A30 trouvaient déjà avec la rose à 16 aires (ENE).

**Candidats désignés d'avance** (initiale, ou dernière lettre, puisque c'est le « dernier » chevalier) : 864 essais, 5,2 touches attendues, **1 observée**. C'est Hector : en grec, Ἕκτωρ commence par ε, ce qui donne le centre du 5e secteur, 67,5°. Aucun candidat ne commence par J. Bayard, Lancelot, Ogier et Roland ne touchent sous aucune graduation.

**La zone « E ».** Comptés en secteurs depuis le nord, 64,97° et 67,41° sont tous deux dans le 5e secteur :
- 26 lettres : 55,4° à 69,2° ;
- 24 lettres : 60° à 75° ;
- 23 lettres : 62,6° à 78,3° ;
- grec : 60° à 75°.

La lettre est E / ε dans tous les cas. C'est le seul fait robuste de cette famille, puisqu'il ne dépend ni de l'alphabet ni de la convention de projection. La FAQ07-086 décrit une démarche en deux temps, « confirmer la zone de l'angle », puis « repréciser le bon rayon ». Si cette zone est un secteur de lettre, elle s'appelle E. Les candidats qui commencent par E sont Ector (graphie de Malory, celle de la Table de Winchester : *Ectorde Marys*), Hector en grec et Érec. Trois réserves :
- (a) la FAQ 8 exclut le lien avec la Table ;
- (b) un secteur de 14 à 15° ne précise pas l'angle, et le « bon rayon » reste à trouver ;
- (c) la lecture en secteurs de lettres n'est appuyée par aucune réponse de l'auteur.

**Confiance ≤ 5 %.** Le point vaut seulement d'être posé à la FAQ (§ 8).

## 4. Famille C : la règle appliquée aux mots de l'énigme 11

J'ai calculé tous les groupes de 1 à 4 mots consécutifs du texte (206 groupes), avec 4 clés (A = 1, rang grec, isopséphie, Agrippa) et 4 lectures, soit 3 296 essais. On observe **23 touches**. Le même calcul sur 300 textes dont les lettres sont redistribuées au hasard dans des mots de même longueur en donne **17,9 en moyenne** (P = 0,13).

Les touches en lecture directe avec les clés de la chasse :
- « IL EST » = 65 (A = 1), juste avant « temps de suivre l'angle », déjà relevé par A58 ;
- « RONDE », « PLUS », « L'ANCRE » et « MONTE À » = 65 en rang grec, mais seulement avec certaines variantes de translittération.

« DERNIER CHEVALIER » et « L'ANGLE DU DERNIER CHEVALIER » ne touchent sous aucune clé.

**Rien au-dessus du hasard.** Le seul écho (« Il est » = 65, en tête de phrase) a la fréquence attendue. Il ne désigne ni un chevalier, ni un rapporteur.

## 5. 65 et 67,5 : ce que chacun peut être

| Valeur | Lectures « naturelles » trouvées | Statut |
|---|---|---|
| 67,5° (cap écran 67,41°) | 3/16 de cercle (ENE, rose à 16 aires) ; centre du 5e secteur sur 24 (E / ε) ; 9 × 7,5° (I / ι sur un rapporteur à 24) ; 9 × 7,5° de la collerette du pommeau (A23) | Plusieurs chemins mènent à 67,5°, aucun ne passe par un chevalier ; elle exige que l'auteur ait mesuré au rapporteur sur une impression Mercator, ce qui est plausible (FAQ07-141 : « des impressions de My Maps sur lesquelles vous cal[culez] ») |
| 65° (cap géodésique 64,97°) | J sur un rapporteur A → Z (64,8°) ; AVALON = 65 (A = 1) ; « Il est » = 65 ; hébreu אדני (Adonaï, « le nom de Dieu ») = 1 + 4 + 50 + 10 = 65 ; 13 × 5° (13e lettre M sur un rapporteur à 5° par lettre) | Toutes au niveau du hasard. Adonaï renverrait au « nom de Dieu » de l'énigme 10, qui est une énigme précédente (exclue par FAQ06-088). |
| « quasiment parfait » (FAQ07-267) | Les puissances de 2 sont dites « presque parfaites » en arithmétique : 64 l'est, et 16 aussi (le ιϜʹ). Mais 64° dévie de 10 km. | Ne donne pas 65 |

La remarque utile est la suivante. Sur les 48 graduations, aucune ne donne **à la fois** les deux cibles. Une règle « nombre ↔ lettre » doit donc **choisir sa projection** : 65° si l'auteur a lu un cap au sol, avec la règle de Google Earth Pro qu'il dit employer pour les cercles (FAQ03-175) ; 67,5° s'il a posé un rapporteur sur une impression. La précision de 0,02 % sur Bayard (A30) a été obtenue en géodésique : c'est donc **65° qu'il faut dériver**. Aucune lettre placée sur un cercle de 24 ou 26 graduations ne le donne, à l'exception du J du rapporteur à 25 intervalles.

## 6. Énigme 12 : troisième et onzième, et la clairière

| Clé | 3 et 11 | Où cela vise depuis la tour |
|---|---|---|
| A = 1 (26) | C, K | 41,5° / 152,3° (bord), 34,6° / 145,4° (centre) |
| latin 24 / grec | C, L ; γ, λ | 45° / 165° (bord), 37,5° / 157,5° (centre) |
| rapporteur A → Z | C, K | 14,4° / 72,0° |
| horloge de 12 h / de 24 h | — | 90° / 330° ; 45° / 165° |
| Pater (E6) | T, R | (pas un cap) |
| PATERNOSTER lu seul | T (3e), R (11e, la dernière lettre) | (pas un cap) |

Les 100 placements testés (4 alphabets × 2 lettres × 6 graduations × 2 sens, plus les horloges) ont été comparés à cinq azimuts déjà calculés depuis la tour : K1 (126,8°), le rayon de tierce (125,5°), le rayon de la onzième heure (259,2°), K3 (65,7°) et le château Bayard (236,4°).
- **Meilleur écart : 6,3°**, celui de K placé sur le rapporteur (72,0°) par rapport à K3.
- **Écart médian : 34°.** Un tirage aléatoire de 100 caps en mettrait environ 17 à moins de 6,3° de l'une des cinq cibles.

Il n'y a rien. Les lettres T et R de PATERNOSTER, troisième et onzième lettres, sont aussi les lettres portées par la croix de pierres de l'enluminure 11 (quatre R). C'est une jolie rencontre, mais le R est la lettre la plus fréquente de la croix, je n'ai pas mesuré le hasard de cette rencontre, et elle ne place aucun point. La lecture par les heures de la parabole (A35) reste la seule qui place deux points.

## 7. Compte honnête

| Famille | Essais | Attendu par hasard | Observé |
|---|---|---|---|
| A — valeur des noms (89 graphies × 9 clés × 4 lectures) | 3 204 | 16,9 | 15 |
| dont candidats désignés d'avance | 324 | 1,6 | 1 (ROLANT, hébreu, 360 − v) |
| dont clés E5 / E11, lecture directe | 18 | 0,46 | 0 |
| B — lettre sur un cercle (candidats désignés d'avance) | 864 | 5,2 | 1 (Hector, ε, 67,5° écran) |
| C — texte d'E11 | 3 296 | 17,9 | 23 (P = 0,13) |
| D — 3 et 11 sur un cercle | 100 | ≈ 17 à < 6,3° | 1 à 6,3° |
| **Total** | **≈ 7 500** | | **au niveau du hasard partout** |

Avec les ≈ 205 000 essais antérieurs (A18-A22, A30, A35-A48, A56, A57), le total atteint environ **212 500**.

## 8. Ce qui pourrait encore trancher

1. **Une question à poser à la FAQ**, puisqu'on ne peut pas la tester de chez soi : « L'angle du dernier chevalier se décrypte-t-il à partir des lettres de son nom ? » Un « non » fermerait les familles A et B d'un coup. Un « oui » rendrait la zone E et Hector / Ector dignes d'être étudiés.
2. **La piste « orientez-vous »** (FAQ05-091, au sujet des pierres carreau et pique « à compléter ») : si les lettres à compléter sont des lettres de rose des vents (N, E, S, O), « E-N-E » donne 67,5°. On retombe sur la convention écran et sur la valeur instrumentale d'A30. Cette piste sort de la règle « nombre ↔ lettre » ; je ne l'ai pas poussée ici.
3. Rien dans ce rapport ne déplace l'arrivée : Saint-Palais, × π et la tour d'Avalon sont inchangés.

---

## 9. Ce qu'il faudrait changer dans `00_SOLUTION_FINALE.md` (non modifié ici)

1. **Énigme 11, « Ce qui manque : le calcul de l'angle »** :
   - remplacer « Environ 205 000 essais par programme ont échoué » par « Environ 212 500 essais par programme ont échoué » ;
   - ajouter « règle nombre ↔ lettre » à la liste des pistes testées, avec renvoi au rapport A63 ;
   - après la phrase sur la gématrie, ajouter : « La règle qui a marché en E5 et pour “1F” (un nombre est un rang dans l'alphabet), appliquée à l'angle, ne donne rien non plus : avec la clé d'E5 ou le rang grec, OGIER vaut 54, LANCELOT 82, BAYARD 51, ROLAND 64, HECTOR 69 et DERNIER CHEVALIER 156 ; aucune lettre placée sur un cercle de 24 ou 26 graduations ne donne 65° (rapport A63). »
2. **Même paragraphe, une phrase de méthode** : « Une valeur numérique de nom ne peut pas servir de preuve. Les noms valent 45 à 105, et 65 sort par hasard pour 3 à 5 % d'entre eux : même un succès n'aurait rien établi (A63). »
3. **Énigme 11, « Pour le spécialiste »**, ajouter un point : « *Une zone « E » ?* Quel que soit l'alphabet, 65° et 67,4° tombent dans le 5e secteur du cercle (E, ε). Si l'enluminure confirme “la zone de l'angle” par un secteur de lettre (FAQ07-086), cette zone désignerait Hector ou Ector (Ἕκτωρ commence par ε ; le centre du secteur grec est à 67,5°). Ce n'est pas une dérivation : une seule touche sur 864 essais, pour 5,2 attendues (A63). » Le point « Lancelot et Avallon » et la confiance de l'énigme ne changent pas.
4. **§ V.3, point « La règle qui calcule l'angle de 65° »** : ajouter « (règle nombre ↔ lettre testée sans succès, A63) ».
5. **§ V.4, point 5** : ajouter à la fin : « Appliquée à l'angle de 65° (≈ 7 500 essais : valeur des noms, lettre sur un cercle, mots d'E11) et aux “troisième et onzième”, la règle ne donne rien au-dessus du hasard (A63). »
6. **Annexe B (méthode)** : citer le pré-enregistrement du rapport A63 (§ 1) comme modèle, avec cibles, objets et clés fixés avant le calcul, et le hasard mesuré sur des mots de même longueur.
7. **Ne pas ajouter** comme résultats : Hector → ε → 67,5°, ROLANT = 295 en hébreu, GALAHALLT = 65 en rang grec, J = 64,8° sur un rapporteur, Adonaï = 65, « Il est » = 65. Ce sont des coïncidences de niveau attendu.

---

## Annexe — reproduction

```bash
# lexique : words/an-array-of-french-words (copie locale de la session A58)
cd solutions/travail/scripts
python3 -I A63_nombres_lettres_angle.py fr_words.json 1500   # ≈ 20 s, graine 63
python3 -I A63_figure.py ../A63_lettres_cercle.png
```

Vérifications à la main :
- **Valeurs A = 1** : ROLAND = 18 + 15 + 12 + 1 + 14 + 4 = 64 ; HECTOR = 8 + 5 + 3 + 20 + 15 + 18 = 69.
- **Secteur grec de ε** : 4 × 15° à 5 × 15°, soit 60° à 75°, centre 67,5°.
- **Rapporteur A → Z** : 180 / 25 = 7,2° par lettre ; J (rang 10) est à 9 × 7,2 = 64,8°.
