# A22 — L'angle d'E11 par le pommeau-rapporteur et par la rose des vents de la carte

Travail du 15 octobre 2026. Ce rapport ne refait pas les tests d'A18, A20 et A21 (plus de 17 000 essais, aucun angle dérivé).

Cibles :
- **65,0°** en géodésique : Saint-Palais → tour d'Avalon = 65,04° ; → château Bayard = 65,07° ;
- **67,41°** sur un écran ou une impression MyMaps (Web Mercator ; segment droit = loxodromie).

Scripts : `scratchpad/chantier5/` (`r1.py`, `r2.py` pour la rose ; `p1.py`, `p2.py` pour le pommeau ; `m1.py` pour le calage de la carte peinte ; `e1.py` pour l'énumération ; `e2.py` pour les arrivées ; `annot.py` pour l'image). Image annotée : `travail/A22_pommeau_rose_angles.png`.

## Résultat

**L'angle n'est pas dérivé.**
- Ni le pommeau ni la rose ne donnent 65,0° en géodésique autrement qu'au niveau du hasard.
- Une seule valeur « naturelle » tombe sur la cible écran : **67,5° (ENE)**. C'est à la fois un séparateur du pommeau (entre les segments NE et E, si le pommeau est orienté nord en haut), 3 rumbs de 22,5° et un rayon olive de la rose de la carte. Elle n'est pas nouvelle : A20 l'avait déjà signalée comme cible. Surtout, **rien ne la relie au « dernier chevalier »**, et elle exige la convention écran.
- Confiance que l'angle voulu vienne du pommeau ou de la rose : **≈ 10 %** (67,5° ENE compris). Dérivation établie : **non** (< 10 %).

## 1. FAQ revérifiées

| Source | Contenu utile |
|---|---|
| FAQ02-123 | Vraie épée : autour de la spinelle, **8 segments** gravés, « subdivisés avec de nombreux traits… au moins une cinquantaine ». Ces inscriptions manquent volontairement sur l'enluminure. Il faut comprendre « pourquoi cette épée, sous cette forme-là » figure partout. |
| FAQ05-092 | Vrai pommeau : **N, E, S, O** dans le sens horaire, en partant du haut. C'est donc une rose orientée nord en haut. |
| FAQ8 (≈ 50 900) | « Sur la version illustrée, le pommeau est partagé d'environ **cinquante-deux traits** ; la version forgée comporte une **rose des vents**. Laquelle est la plus utile ? » Réponse : « **les deux**, puisque l'épée réelle est publique et fait partie intégrante du jeu ». |
| FAQ8 (≈ 42 100) | « L'épée est la **dernière clé** […] pommeau, garde, ricasso, lame […] rôle crucial **à toute fin du jeu** ». Cela vise plutôt E12 (les 8 pas, la boussole) que E11. |
| FAQ01-117, 02-202, 03-131, 07-061 | Rose de la carte. Seul compte le remplacement des directions par des chiffres romains. Elle est « pas banale ». Le I est un chiffre romain sous la main. Elle aurait pu être ailleurs sur la carte, **mais avec le même sens**. |
| FAQ07-123 | La rose de la carte est « peu utile » pour la majorité des énigmes. |
| FAQ8 (≈ 52 350) | « La boussole de la carte peut-elle aider à localiser les troisième et onzième ? — **Non plus.** » |
| FAQ8 (≈ 51 400) | Rose utile pour Ad vitam aeternam ? Pas de réponse. |
| FAQ8 (≈ 29 400, 61 250, 69 060) | Il faut un rapporteur et **calculer** un angle. Pas de maths de haut niveau : « avoir la bonne idée ». L'angle ne se déduit ni d'un nombre de la bio du chevalier ni de son lien avec la Table ronde. |
| FAQ8 (≈ 22 180) | L'emplacement du dernier chevalier confirme la méthode de décryptage de l'angle. |

Ces réponses orientent plutôt la rose de la carte vers la **fin d'E12** (« ma boussole suivait le jour dernier », les 8 pas) que vers E11. Rien dans les FAQ ne relie explicitement le pommeau ou la rose à l'angle du dernier chevalier.

## 2. La rose des vents de la carte (`r1.py`, `r2.py`, `m1.py`)

Relevé sur `00_carte_generale_excalibur.jpg`. Centre au pixel (701, 1115) ; rayon de l'anneau des chiffres ≈ 70 px.

- **Branches** : 4 pointes rouges (N, E, S, O), 4 pointes bleu-vert (NE, SE, SO, NO) et 8 rayons olive fins (22,5° + 45k). Soit 16 aires, sans graduation fine.
- **Rotation** :
  - axe N–S tourné de **+1,3°** (sens horaire) et axe E–O de +1,5° par rapport au cadre de la photo ;
  - le pli vertical de la carte (x ≈ 935-938) est vertical à ±0,3° à cette hauteur ;
  - la rose est donc tournée de **+1,4° ± 1°** par rapport au cadre de la carte.
- **Chiffres mesurés** (centre des glyphes) : I 3°, II 54°, III 87°, IV 135°, V 181°, VI 230°, VII 272°, VIII 318°. Ils sont placés à la main, à ±5° des multiples de 45°. **II à 54°** est le plus décalé, sans signification exploitable : l'écart de VI, 5° dans le même sens, montre un placement imprécis.
- **Nord géographique de la carte peinte** : calage d'une similitude Mercator sur 10 caps (Land's End, Corsen, Mizen Head, Estaca de Bares, Finisterre, São Vicente, Tarifa, Creus, la Nao, Gata).
  - Le nord vrai pointe à environ **+5°** de la verticale (de +4,1° à +6,3° en laissant un point de côté à tour de rôle).
  - L'erreur quadratique moyenne est de 54 px : la carte est peinte librement, et cet écart traduit surtout la projection (convergence des méridiens).
  - Écart entre la rose et la géographie peinte : ≈ −3,6° ± 2°. **Aucune rotation de la rose ne vaut 65° ni 67,5°.**
- **Chiffres du jeu sur la rose** (n-ième direction = (n − 1) × 45°) :

  | Chiffre du jeu | Direction | Cap |
  |---|---|---|
  | valet 11 | III | 90° |
  | cavalier 12 | IV | 135° |
  | dame 13 | V | 180° |
  | roi 14 | VI | 225° |
  | 5 | V | 180° |
  | 23 | VII | 270° |

  Il n'existe pas de « II½ » : 65° ou 67,5° correspondrait à n = 2,44 ou 2,5. La lecture en 16 aires (n × 22,5°) donne 67,5° pour n = 3, sans lien avec un chevalier.

## 3. Le pommeau (`p1.py`, `p2.py`)

Relevé sur `enluminure_01_…jpg`. Le pommeau est vu presque de face : l'octogone fait 825 × 830 px sur le zoom ×3, donc aucune ellipse à redresser. Centre de la spinelle au pixel (2030, 1247).

- **8 segments.** Séparateurs blancs ajustés comme droites ; tous passent à moins de 2-14 px du centre, donc à peu près radiaux. Leurs caps par rapport à la page sont 23,2°, **63,7°**, 115,0°, 159,2°, 201,6°, 244,8°, 282,6° et 334,6°.
  - Écarts successifs : 40, 51, 44, 42, 43, 38, 52 et 49°. La peinture est **irrégulière à ±4-7°**.
  - Décalage moyen par rapport à 22,5° + 45k : −1,9°.
  - Le segment « N » est donc centré sur le haut de la page (≈ 359°), comme le N du vrai pommeau.
- **Traits** : comptage automatique sur trois anneaux, 55, 54 et 53 traits.
  - Répartition par segment, en partant du séparateur NE et dans le sens horaire : 6, 7, 7, 7, 7, 6, 7, 7.
  - C'est cohérent avec « environ 52 » (question FAQ 8) et « au moins une cinquantaine ». Le compte n'est pas uniforme : ce n'est **pas une graduation exploitable** (ni 48, ni 64, ni 72).
- **Axe de l'épée peinte** (vue d'ensemble, centre du pommeau (874, 395) → pointe (1063, 2128)) : 6,2° par rapport à la verticale. Le pommeau est orienté sur la page, à environ 5° de l'axe de l'épée, et non sur l'épée elle-même.
- **Vrai pommeau** : seules les FAQ le décrivent (8 segments, N-E-S-O, ≥ 50 traits). Je n'ai pas pu mesurer de photo : la page du Puy du Fou n'en donne pas le détail, et je n'ai téléchargé aucune image (voir § 7).

**Montsalvage sur la lame.**
- Lame Valence → Urquhart, vue de Saint-Palais : vers la pointe 352,43° (géodésique) ou 351,52° (écran) ; vers le pommeau 172,46° ou 171,52°. Garde León → Montségur : 84,6° ou 87,1°.
- Un rapporteur posé sur Saint-Palais et aligné sur la lame doit donc donner **72,6°** (géodésique) ou **75,9°** (écran) depuis la pointe, ou leurs supplémentaires depuis le pommeau.
- Aucun de ces nombres n'est un multiple simple de 45, 22,5 ou 360/52 : 72,6 / 6,92 = 10,5 ; 75,9 / 6,92 = 10,96.

## 4. Énumération et comparaison au hasard (`e1.py`)

**Offsets** (sens horaire et antihoraire), soit 728 valeurs distinctes :
- k × 45° (segments) ;
- 22,5° + 45k (séparateurs) ;
- k × 22,5° (16 aires) ;
- k × 360/N pour N ∈ {48, 50, 51, 52, 53, 54, 55, 56, 60, 64, 72, 78} ;
- les 8 séparateurs et les 8 centres de segment peints, rapportés à la page et à l'axe de l'épée ;
- les 8 chiffres de la rose : mesurés, redressés sur le cadre, et rapportés à la géographie peinte ;
- les 16 aires tournées de ±1,4°, ±3,6° et ±5° ;
- les nombres du jeu (valet 11, cavalier 12, dame 13, roi 14 ; 1, 3, 5, 7, 9 ; 23 pierres ; 6 C ; 8 ; 15 ; 4 ; 52 ; 54) lus sur la rose, en aires ou en traits sur N ∈ {52, 54, 56, 64, 72, 78}.

**Axes de référence** à Saint-Palais : nord, lame vers la pointe, lame vers le pommeau, garde, perpendiculaire à la lame. Chacun en géodésique (cible 65,0°) et en écran (cible 67,41°).

**Volume** : 7 280 essais, soit 5 928 valeurs uniques. Le hasard prévoit **6,6** valeurs à ±0,2° d'une cible ; on en observe **9**. C'est le niveau du hasard.

| Convention | Axe | Offset | Cap | Lecture | Jugement |
|---|---|---|---|---|---|
| géod. | N | 13 × 360/72 | 65,00° | 13 traits de 5° (« dame 13 » ou « roi » en 1-13) | Le pommeau peint a 53-55 traits, pas 72. Pas de chevalier. Hasard. |
| géod. | N | 9 × 360/50 | 64,80° | 9 traits sur 50 | Arbitraire |
| géod. | lame→pointe | 72,5° = rumb 3 + 5° | 64,93° | rotation de la géographie peinte | Composite, arbitraire |
| géod. | lame→pommeau | 252,5° | 64,96° | idem | Composite |
| géod. | perp. lame | 342,5° | 64,93° | idem | Composite |
| géod. | garde | 3 × 360/55 | 64,96° | 55 traits | Arbitraire |
| **écran** | **N** | **67,5°** | **67,50°** | **séparateur NE/E du pommeau ; 3 aires (ENE) ; rayon olive de la rose ; 12/64 ; 9/48** | **Seule valeur naturelle, mais sans « dernier chevalier »** |
| écran | garde | 3 × 360/55 | 67,45° | 55 traits | Arbitraire |
| écran | perp. lame | 2 × 360/51 | 67,40° | 51 traits | Arbitraire |

Les valeurs « chevalier » ne tombent pas sur la cible :
- valet 11 × 360/52 = 76,15° ;
- cavalier 12 × 360/56 = 77,1° ;
- 11 × 360/54 = 73,3° ;
- valet 11 sur la rose = III = 90°.

## 5. Arrivées des autres valeurs naturelles à 606,7 km (`e2.py`, géocodage inverse Nominatim)

| Cap | Construction | Géodésique | Écran (loxodromie) | Chemin de rempart ? |
|---|---|---|---|---|
| 22,5° | 1 aire | Méréville (91), à 1,7 km du château de Méréville | Gommerville (28) | Château-parc du XVIIIe siècle, sans rempart. Non. |
| 45° | II (NE), 1 segment | Saussey, près de Beaune (21) | Allerey (21) | Remparts de Beaune à ≈ 17 km. Non. |
| 54,4° | II tel que peint | Courmangoux (01) | Varennes-Saint-Sauveur (71) | Non |
| 63,7° | séparateur peint (page) | Barberaz, près de Chambéry | Ontex (73) | Château des ducs de Savoie à ≈ 3 km. Non, et la mesure est à ±4°. |
| **67,5°** | **séparateur ENE** | Le Haut-Bréda, à 26 km d'Avalon | **à 1,5 km de la tour d'Avalon, 0,7 km du château Bayard** | **Oui en convention écran** (= A20) |
| 68,6° | séparateur peint (axe) | Clavans (38) | La Ferrière (38) | Non |
| 69,2° | 10 × 360/52 | Mizoën (38) | Le Haut-Bréda | Non |
| 73,3° | 11 × 360/54 | Orcières (05) | Saint-Christophe-en-Oisans | Non |
| 76,15° | valet 11 × 360/52 | Montclar (04) | Réallon (05) | Non |
| 77,1° | cavalier 12 × 360/56 | Seyne (04) | Saint-Apollinaire (05) | Non |
| 90° | III (E) | mer, au large du Var | La Garde-Freinet | Non |

Seul 67,5° (écran) reste compatible avec la chaîne Avalon. Toutes les autres valeurs tombent en montagne ou en campagne, sans rempart dans les six pays.

## 6. Discussion

- **Pour 67,5° (ENE).**
  - Valeur simple et dessinée : elle est à la fois sur le vrai pommeau (rose N-E-S-O à 8 segments, donc séparateurs à 22,5° + 45k), sur le pommeau peint et sur la rose de la carte (rayon olive).
  - Elle se trace au rapporteur sur une impression MyMaps, méthode recommandée en FAQ07-141.
  - Elle n'est pas un nombre « de la bio » ni « de la Table », ce que la FAQ 8 exige.
  - L'arrivée (0,7 km du château Bayard) « confirme » l'angle, comme le dit la FAQ 8.
- **Contre.**
  - Aucun lien avec le « dernier chevalier » ni avec l'enluminure 11 : quel chevalier désignerait ENE ?
  - « Calculer » un angle pour lire un rayon de rose, c'est un peu court.
  - Le « 1F' très parfaitement » (π) appelle plutôt la géodésie, où ENE rate Avalon de 26 km.
  - Les FAQ éloignent la rose de la carte des énigmes de fin (« peu utile » ; « non » pour les 3e/11e).
  - Elle n'avait déjà rien d'original dans A20.
- **Bilan** : 67,5° est la meilleure coïncidence « instrumentale » trouvée. Elle n'est pas dérivée ; confiance que ce soit la clé voulue ≈ 10 %.
- **Rôle probable de l'épée et de la rose** : la boussole des **8 derniers pas d'E12** (« l'épée est la dernière clé », « à toute fin du jeu » ; huit segments ↔ huit pas ↔ huit chiffres de la rose). Pas l'angle d'E11.

## 7. Limites

- Le vrai pommeau n'a pas été mesuré, faute de photo de face en haute définition. Le nombre exact de ses traits, peut-être 64 ou 72, reste inconnu. Avec 72 traits de 5°, 65° = 13 traits : un chiffre de carte (dame ou roi selon le comptage), mais **pas un chevalier**.
- Je n'ai téléchargé aucune image du site du Puy du Fou, car le téléchargement de fichiers n'était pas autorisé explicitement. À faire manuellement : `epee-exkalibur-grand-plan-a-plat-puy-du-fou.jpg` et `exkalibur-joaillier-spinelle-rouge-pommeau.jpg` (page « le trésor Exkalibur »).
- Les positions des chiffres de la rose sont relevées à l'œil (±3°). La peinture elle-même est imprécise (±5°). Aucune lecture au dixième de degré n'est possible sur ces deux objets : **une précision de ±0,2° ne peut venir que d'un nombre, pas d'une mesure sur le dessin**.

## 8. Comptabilité générale

- A18 : ≈ 9 100 essais ; A20 : ≈ 7 000 ; A21 : ≈ 1 000 ; A22 : 7 280 (+ 12 arrivées).
- **≈ 24 000 essais au total**, sans dérivation de 65,0°.
- La seule valeur « simple » qui touche la cible est 67,5° (ENE), en convention écran. Elle reste mesurée sur l'arrivée et n'est justifiée par aucun « dernier chevalier ».
