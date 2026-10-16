# A9 — Les « troisième et onzième » d'Ad vitam aeternam : hypothèses nouvelles et tests

Travail du 14 octobre 2026. Point de départ admis : tour d'Avalon (45.4291 N, 6.0308 E). Données : BD TOPO (fichiers `bdtopo_*.json`, `junctions.json` (397 carrefours, dont 231 à moins de 2,6 km), `viewshed.txt`), FAQ 1-7, enluminures 5 et 11 (Photos/), recherches web. Scripts : `scratchpad/sun12.py`, `scratchpad/loc.py`, calculs inline (geographiclib, pyproj).

**Résultat net : aucune hypothèse ne produit deux points concrets à 1 850 m ± 1 % qui se distinguent du hasard.** Des observations nouvelles sont exposées ci-dessous. Une seule est solide : l'enluminure 11 reproduit le plan de Machrie Moor (section 4).

## 0. Ce que disent les FAQ sur le rôle des 3e/11e

Ces réponses n'étaient pas toutes exploitées dans la section 3 de `12_ad_vitam_aeternam.md` :

- FAQ07-120 : « Toute la question, c'est de savoir quels sont ces troisième et onzième et **comment les positionner par rapport à un point de départ**. »
- FAQ07-180 : « identifier les troisième et onzième et voir **ce que vous en faites avec la distance, le point de départ qui vous est donné** ».
- FAQ06-166 : « Le chemin de rempart est un point de départ [...] après, c'est **l'astre glorieux qui vous indique où aller**. C'est là que les troisième et onzième seront utiles. »
- FAQ07-152 : « il y a une relation avec le **ciel** pour trouver la direction et pour trouver l'endroit où vous allez arriver depuis le rempart ». FAQ07-132 : « on parle du ciel qui va vous guider ».
- FAQ06-227 : à la question « se voient-ils des remparts ? », l'auteur répond « vous n'avez pas encore correctement identifié ce que peuvent être les 3e et 11e ». FAQ07-156 : ils ne font pas partie d'un ensemble de 52 (cartes).
- FAQ07-063 : deux points, chacun correspondant à l'un. FAQ06-259 : un joueur a identifié leur **nature**. FAQ06-109 et 07-236 : personne n'a trouvé leur position.

**Lecture qui en découle (interprétation, pas un fait)** : les 3e et 11e ne sont probablement pas des objets qu'on repère sur une carte autour de la tour. Ce sont plutôt deux éléments d'une série ordonnée qu'on **place géométriquement** à partir du rempart, avec une référence céleste (le soleil ou le ciel). Le chantier est donc de trouver la **règle de placement**, plutôt que d'inventorier des objets. Cela explique sans doute l'échec de tous les inventaires d'objets à 1 850 m, celui-ci compris.

## 1. (a) Jean, « Dieu s'est montré favorable »

- **Prédiction** : un lieu Saint-Jean (prieuré clunisien Saint-Jean-Baptiste, chapelle, croix, lieu-dit) servirait de 3e ou de 11e, ou de repère pour les placer.
- **Tests** :
  1. Recherche web de la phrase exacte « Dieu sut se montrer favorable » : **aucune occurrence**. Ce n'est pas la citation d'un texte indexé (Bible, Loyal Serviteur, inscription). Le maintien en français dans la version anglaise reste inexpliqué.
  2. Toponymes BD TOPO à moins de 5 km : **aucun « Saint-Jean »**. Les seuls « Jean » sont des noms de rues modernes (Jean Renoir, Jean de La Fontaine, square Jean Menetrey).
  3. Prieuré : d'après le parcours patrimoine communal, l'étang du Vivier (1261) a été créé « sur les terres d'un ancien prieuré clunisien ». L'emplacement exact de l'église priorale n'est pas documenté en ligne. Il se trouve forcément dans les 300 m de la tour, ce qui fait un seul point et pas de paire.
  4. Variante Anne (Hannah, « grâce, faveur ») : la chapelle **Sainte-Anne** (45.4500, 6.0490) est à 2,72 km au cap 31°, à **≈ 280 m du hameau nommé « Merlin »** (45.4476, 6.0479). La coïncidence arthurienne est notable, mais ni l'un ni l'autre n'est un 3e/11e possible : un seul objet, visible sur Maps.
- **Résultat** : aucun objet « Jean » ne forme de paire à 1 850 m. **Confiance que (a) donne les 3e/11e : < 5 %.** Le sens « Jean » de la phrase reste plausible comme confirmateur de zone (prieuré Saint-Jean-Baptiste d'Avalon), sans apport géométrique.

## 2. (b) Heures de la parabole (Mt 20 : 3e, 6e, 9e, 11e heure) : le soleil donne les directions

- **Prédiction** : le 3e et le 11e sont des **heures**. Une heure n'est pas sur Maps, il y en a une seule de chaque, on la trouve de chez soi, et « le ciel guide » (FAQ07-152). Le 3e et le 11e seraient les points du terrain situés dans la direction du soleil à la 3e et à la 11e heure (heures temporaires : 1/12 du jour), à égale distance r du rempart, avec une corde de 1 850 m, d'où r = 925 / sin(Δaz/2). Une 13e heure existe dans le décompte de 24 h, ce qui colle au « treizième existe ».
- **Test** (`sun12.py`, horizon plat, réfraction −0,83°) :

| Date | az. 3e h (fin) | az. 11e h (fin) | r | Carrefour le plus proche de P3 | Carrefour le plus proche de P11 |
|---|---|---|---|---|---|
| Équinoxe | 124,9° | 259,9° | 1 001 m | **70 m (K1, 45.42337, 6.04166)** | 228 m |
| 30/04/1524 jul. (déclinaison +17,6°) | 102,7° | 283,7° | 925 m | 378 m | 165 m |
| Solstice d'été / Saint-Jean 24/06 | 94,3° | 292,1° | 936 m | 477 m | 51 m (bâtiment à 34 m) |
| Solstice d'hiver | 149,2° | 228,5° | 1 450 m | 101 m | 55 m (bâtiment à 120 m) |
| Saint-Hugues 17/11 | 144,8° | 234,7° | 1 309 m | 93 m | 152 m |

(La variante « milieu d'heure » décale les azimuts de 5 à 7° et ne change pas les conclusions.)
- **Résultat** : la densité de carrefours (231 dans un rayon de 2,6 km) donne **15 % de chances** d'avoir un carrefour à moins de 70 m de n'importe quel point. Le cas de l'équinoxe (P3 à 70 m de K1) est donc **au niveau du hasard**, et aucune date ne donne les deux points sur des carrefours. Le choix de la date et l'hypothèse d'égale distance sont des paramètres libres.
- **Confiance : 10 %** pour l'idée générale « heures + soleil » (elle colle bien aux FAQ 06-166, 07-152 et au thème de la 11e heure). Elle est **non démontrée** dans cette mise en œuvre.

## 3. (c) Stations de la Passion (3e = première chute, 11e = crucifixion)

- **Prédiction** : écharde sur la 11e (le bois de la croix), « tombée par trois fois », une 13e station qui existe (descente de croix), pas de 16e. C'est le meilleur accord sémantique avec les FAQ.
- **Tests** :
  1. Via Dolorosa (Jérusalem), station III → station XI (Calvaire) ≈ **330 m** (coordonnées approchées), soit 1,8 stade. Ni 1 ni 10 stades : une **transposition à l'échelle échoue**.
  2. Stations réparties sur un cercle centré sur le rempart (14 stations, écart de 8 crans) : r = 949 m. **Aucun carrefour** sur l'anneau 949 m ± 1 %.
  3. Aucun oratoire ni chemin de croix dans la BD TOPO. Les 15 croix cartographiées ont déjà été testées par d'autres (niveau du hasard).
- **Confiance : 10 %** (thème fort, aucune règle de placement trouvée).

## 4. (d) Série 1, 3, 5, … de l'enluminure 11 et cercles de Machrie Moor

- **Observation nouvelle (vérifiée sur la photo)** : sur l'enluminure 11, les quatre pierres orange numérotées sont disposées comme les cercles de Machrie Moor sur un plan orienté au nord. Le « 5 » est à gauche (ouest), le « 3 » en haut à gauche (nord-ouest), le « 1 » en bas à droite (est) et la pierre du « ? » juste au-dessus du « 1 ». Coordonnées réelles (NGR des listes Megalithic Portal et Canmore) : MM5 (NR 90878 32353) à l'ouest, MM3 (NR 91006 32457) au nord-ouest, MM1 (NR 91198 32393) à l'est, **MM11 (NR 91213 32426) à 36 m au NNE de MM1**. La topologie concorde, ce qui **renforce « ? » = 11**. Cela est cohérent avec FAQ 8 (« l'endroit sur l'île au sud aide à décoder l'enluminure 11 ») et FAQ07-239 (« l'enluminure 11 aide à placer une partie »). Confiance dans « ? = 11 » : **55 %**.
- **Coïncidences qualitatives** : Canmore classe Machrie Moor 11 comme « stone circle » **et « timber circle »**. Le cercle est entièrement **enfoui sous la tourbe** : on marche dessus sans le voir, il n'est pas sur Maps, et l'existence d'une phase en poteaux de bois rendrait possible une « écharde sur la onzième ». La correspondance avec FAQ06-247, 07-068 et 04-124 est remarquable.
- **Test de distance** : MM3–MM11 = **209 m = 1,13 stade** (cap 95,8°). Ni 1 ni 10 stades à 1 % près : **échec**. (MM5–MM11 = 343 m. MM1–MM3 = 202 m.)
- **Test de transposition** : depuis la tour, 1 850 m au cap MM3→MM11 (95,8°) donne (45.42742, 6.05432), à 63 m d'un carrefour. Au cap MM5→MM11 (75°), on obtient (45.43341, 6.05364), à 68 m d'un carrefour. Les deux sont au niveau du hasard (15 %).
- **Conclusion** : les cercles d'Arran **ne sont pas** eux-mêmes les 3e et 11e : la distance échoue et FAQ05-068 les veut « près du trésor ». Machrie Moor sert probablement à **décoder la numérotation** de l'enluminure 11, qui à son tour aide à placer « une partie » des 3e/11e. Confiance que les 3e/11e d'E12 soient MM3/MM11 : **< 5 %**.

## 5. Cadrans et roses : 3e et 11e comme positions sur un cercle centré sur le rempart

- **Prédiction** : « positionner par rapport à un point de départ » plus « tout commence et tout s'achève » suggèrent un cadran (horloge, zodiaque à 12 signes, rose des vents) centré sur le rempart.
  - **Cadran à 12 secteurs** (horloge, zodiaque, maisons) : 3 et 11 sont à 120° d'écart, donc r = 1 850 / √3 = **1 068 m**. Le 13e (= 1) existe mais donne un autre point. 8 et 16 (= 4) sont aussi à 120° l'un de l'autre, mais à une autre place, ce qui est cohérent avec « 8e et 16e incorrects ». Pour le zodiaque, le 13e signe (Ophiuchus) « existe » : accord sémantique frappant avec FAQ06-133. Le 3e signe est les Gémeaux, le 11e le Verseau.
  - **Résultat** : sur l'anneau de 1 068 m ± 1 %, **un seul carrefour, K1** (45.42337, 6.04166 ; 1 060 m, cap 127°). Au hasard on en attend 1,6 : **non significatif**, d'autant que K1 a été retenu en partie pour sa distance d'environ 1 km. Si K1 est le 11e, le 3e tombe à 1 060 m au cap 247°, à 42 m du carrefour (45.42549, 6.01782). Mais K1 ↔ ce carrefour = **1 881 m (+1,7 %)**, ce qui sort de la tolérance. L'orientation du cadran reste libre : rien ne la fixe à ce stade.
  - **Rose à 8 directions de la carte** (I = N … VIII = NO) : III = XI = est, XIII = V = sud, VIII = XVI = NO. Ce schéma cadre étonnamment bien avec « 13e existe mais mauvais endroit » et « 8e/16e incorrects ». Mais **l'auteur dit que la carte et sa boussole n'aident pas** : écarté. Le rayon plein est ne porte d'ailleurs pas de paire de carrefours séparés de 1 850 m (carrefours à 1 407, 1 772, 1 952 et 2 317 m).
  - **Rose à 16 ou 32 directions** : r = 925 m (aucun carrefour sur l'anneau) ou r = 1 308 m (6 carrefours, dont 4 non visibles du rempart). Rien de distinctif.
- **Confiance : 10 %** pour la famille « cadran centré sur le rempart » : elle colle aux FAQ structurelles mais n'a pas de règle d'orientation. **< 3 %** pour un résultat précis.

## 6. (e) Objets numérotés : parcours, pylônes, chemins ruraux, textes

| Hypothèse | Test | Résultat | Confiance |
|---|---|---|---|
| Étapes numérotées du **parcours patrimoine de Saint-Maximin** (PDF de l'office de tourisme, « À la découverte des hameaux », 5,2 km) | PDF lu en entier | **9 étapes seulement** (1 tour d'Avalon … 9 étang). Pas de 11e : rejeté | < 1 % |
| **Pylônes** numérotés de la ligne HT qui passe près de K1 (8 portées × ~230 m ≈ 1 850 m, pas sur Maps, 13e existant) | Open data RTE (ODRÉ) | Seul le tracé des lignes est publié, **pas les numéros de pylônes**. Impossible à trouver de chez soi, et pylône en acier = pas d'écharde | < 3 % |
| **Chemins ruraux / voies communales** n° 3 et n° 11 de Saint-Maximin | Recherche web (délibérations, Pappers) | Aucun tableau de classement en ligne. Ce sont des lignes, pas des points | < 3 % |
| **Titres d'énigmes** n° 3 et 11 (*Ecce homo* Jn 19,5 et *Consummatum est* Jn 19,30 : deux paroles de la Passion chez Jean ; *In principio* Jn 1,1 et *Noli me tangere* Jn 20,17 viennent aussi de Jean) | Arrivées d'E3 (Tintagel) et d'E11 (Avalon) | Pas à 1 850 m : rejeté comme lecture géographique. Le lien avec l'évangile de Jean (« Jean » = Dieu favorable) est une curiosité à garder | < 2 % |
| **Jn 3 et Jn 11** (Nicodème, « vie éternelle » 3,16 ; Lazare, « je suis la résurrection et la vie » 11,25 → *Ad vitam aeternam*) | Aucun passage texte → point trouvé | Pas de mécanisme géométrique | < 2 % |
| **Machrie Moor transposé ×10** | voir §4 | 209 m × 10 = 2 090 m (+13 %) : rejeté | < 2 % |

## 7. Classement final

1. **Famille « série placée géométriquement depuis le rempart avec une référence céleste »** (heures du soleil §2, ou cadran à 12 secteurs §5) : **10-15 %**. Ce n'est pas un résultat. C'est la seule famille compatible avec FAQ07-120/180, 06-166, 07-152, 06-227 et avec les 13e/8e/16e. Il manque la règle d'orientation et de date.
2. **Stations de la Passion** (§3) : **10 %**. Meilleur accord sémantique (écharde, trois chutes, 13e, pas de 16e), aucune règle de placement.
3. **« ? » = 11 sur l'enluminure 11 par le plan de Machrie Moor** (§4) : **55 % comme décodage de l'enluminure**, mais < 5 % que MM3/MM11 soient eux-mêmes les 3e/11e.
4. Jean / prieuré / Sainte-Anne (§1) : < 5 % comme 3e/11e.
5. Objets numérotés (§6) : < 3 % chacun.

**Aucune hypothèse ne fournit deux points concrets validés.** À titre strictement indicatif, la seule paire géométrique produite que l'on peut nommer est :
- 11e = K1 **45.42337 N, 6.04166 E** (1 060 m de la tour, cap 127°, seul carrefour de l'anneau du cadran à 12 secteurs ; il est aussi à 70 m du point « 3e heure, équinoxe »).
- 3e = **45.42549 N, 6.01782 E** (1 092 m, cap 248°).
- Écart **1 881 m = 1 850 + 1,7 %** : **hors tolérance**, donc pas une solution. Au niveau du hasard.

## 8. Pistes à creuser

- Trouver ce qui **oriente** un cadran ou une série d'heures centré sur le rempart. Candidats : le lever du soleil d'un jour précis (« le jour dernier » ; « qui dit dernier jour dit aussi premier jour »), l'angle de 65° d'E11, ou la croix de pierres de l'enluminure 11 (« orientez-vous », FAQ05-091).
- Obtenir l'**enluminure 11 en haute définition** pour lire la croix de pierres aux lettres R et autres (deuxième crypto, FAQ07-035/190), qui sert « différemment ».
- Confirmer sur Canmore (bloqué par un pare-feu web, `canmore.org.uk` redirige vers `trove.scot`, code 403) la phase en bois de Machrie Moor 11 et l'existence d'un Machrie Moor 12/13 numéroté.
- Si le sens « Jean » est retenu, chercher pourquoi la phrase reste en français : un jeu sur des **lettres françaises** est possible (l'anagramme est déjà explorée par `scripts/a8_anagram_dieu.py`).

Sources : FAQ 1-7 (transcription locale) ; [Parcours patrimoine Saint-Maximin](https://www.alpes-isere.com/?p=51642) et son PDF ; [HES, nouveau cercle à Machrie Moor](https://www.historicenvironment.scot/about-us/news/new-ancient-circle-discovered-underground-at-machrie-moor/) ; [Canmore 39704 (Machrie Moor 11)](https://canmore.org.uk/site/39704) (via résumé de moteur de recherche) ; [Megalithic Portal, Machrie Moor](https://www.megalithic.co.uk/article.php?sid=439) ; [Stone Pages, Machrie Moor 1](https://stonepages.com/ancient_scotland/sites/machri_1.htm) ; ODRÉ (RTE lignes aériennes) ; BD TOPO IGN.
