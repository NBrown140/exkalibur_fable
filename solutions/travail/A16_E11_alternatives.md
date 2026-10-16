# A16 — Énigme 11 (*Consummatum est*) : contre-expertise de la solution Saint-Palais × π → château Bayard → tour d'Avalon

Rédigé le 15 octobre 2026, en avocat du diable. Les dossiers voisins `exkalibur/` et `exkalibur_astra/` n'ont pas été lus.

**Sources**
- Textes, photos et FAQ 1 à 7 du projet.
- Transcription automatique de la FAQ 8 : `outils_scratch/faq8.txt` du dépôt public github.com/guuigs/exkalibur, citée « FAQ8 » avec la position du caractère.
- Fiche E11 de ce même dépôt (`vault_EXKALIBUR/_Resolution/Enigme_11/solution.md`), lue pour mesurer l'indépendance des résultats (voir § 6).

**Scripts** (scratchpad `e11/`, à lancer avec `/Users/nbrown/miniconda3/bin/python3`, qui fournit pyproj)
- `geo.py` : géodésie sur l'ellipsoïde ;
- `sph.py` : sphère de rayon 6 371 km, comme MyMaps ;
- `places.py` : 62 « anciennes capitales » et 12 lieux de « derniers chevaliers » ;
- `t1.py`, `t2.py`, `t3.py` : croisements et test du hasard ;
- `c6.py` : candidats au dernier C ;
- `ang.py` : tentatives de dérivation de l'angle.

Sur la sphère de 6 371 km, les valeurs de référence sont les suivantes :
- E10 : 193,125 km ;
- × π = 606,72 km ;
- Saint-Palais → château Bayard : 606,59 km (écart −0,02 %), cap 64,995° ;
- Saint-Palais → tour d'Avalon : 607,70 km (écart +0,16 %), cap 64,97°.

Sur l'ellipsoïde WGS84, tout est décalé d'environ +0,2 %, et les écarts relatifs restent inchangés.

---

## 0. Synthèse

| Point | Verdict | Confiance révisée |
|---|---|---|
| Montsalvage = Saint-Palais | Toujours le meilleur candidat, mais deux faits de la FAQ 8 le fragilisent (§ 1.2) | **60 %** (au lieu de 75 %) |
| Multiplicateur π | Le seul multiplicateur naturel qui relie Saint-Palais à Bayard (§ 2) | 70 % |
| Arrivée = tour d'Avalon | Elle tient grâce à trois appuis partiellement indépendants : D·π, Bayard et Hugues d'Avalon (E8) | **65 %** (au lieu de 70 %) |
| Dérivation de l'angle de 65° | **Toujours non établie.** La FAQ 8 exclut les deux voies explorées jusqu'ici (§ 3) | dérivation < 10 % |
| Concordance Saint-Palais–π–Bayard due au hasard ? | Non significative si le choix est libre ; significative (p ≈ 1 à 5 %) seulement si Bayard et π sont fixés *a priori* (§ 4) | — |
| Dernier C | Non tranchable géométriquement. Le plus pertinent par le sens : **la Chartreuse** (massif traversé ; liqueur ; Hugues d'Avalon était chartreux) ; meilleurs points géométriques : Caussade, Caylus (§ 5) | Chartreuse 30 %, Crozes-Hermitage 15 %, Caussade 15 % |
| Maximilien Ier « der letzte Ritter » | Rejeté : aucune arrivée possible dans les 6 pays (§ 1.4) | < 3 % |

**Énigme 11 dans son ensemble : environ 55-60 %**, contre 70 % affiché dans `00_SOLUTION_FINALE.md`.

---

## 1. Alternatives pour Montsalvage

### 1.1 Rappel des contraintes, dont celles de la FAQ 8

Contraintes des FAQ 1 à 7 :

| Contrainte | Source |
|---|---|
| Nouveau lieu | FAQ04-006 |
| Sur la carte | FAQ07-046 |
| Le Palais = Montsalvage | FAQ05-112 |
| « Renferme le palais aventureux » | FAQ06-139 |
| Proche de plusieurs cours d'eau, dont un « met la puce à l'oreille » | FAQ07-032 |
| Ce n'est pas un vrai château | FAQ03-374 |
| Trouvable par « quelque chose qui transparaît dans tout le parchemin » | FAQ06-125 |

Contraintes nouvelles ou précisées par la FAQ 8 :
- **« N'irais-je pas avoir mal aux pieds à force de marcher si je veux visiter chaque pièce et faire le tour de Montsalvage ? — Euh oui, tout à fait. »** (FAQ8 ≈ 64 766). Cela évoque un grand palais aux nombreuses pièces.
- Ce n'est pas un léger anachronisme : le lieu existait du temps du narrateur (≈ 14 190).
- Il n'est pas étroitement lié à un personnage (≈ 40 029).
- On ne le trouve pas avec la carte (≈ 27 146).
- Il n'est pas à la frontière de l'Autre Monde et n'est pas une formation naturelle (≈ 52 281).
- Il existe un lien « fictionnel » avec la gardienne de lumière (≈ 73 349).
- La barque est à Montsalvage au départ (≈ 70 214).
- On peut le trouver sans le texte traduit des énigmes (≈ 43 846), donc par l'image.

### 1.2 Deux objections nouvelles contre Saint-Palais

1. **La géométrie du « à dextre du cheval » favorise Winchester, contrairement à ce qu'écrit `11_consummatum_est.md`.**
   - Sur l'enluminure 10, le cheval blanc cabré (« dressé ») a la tête tournée vers la **droite** du spectateur. Un animal de profil orienté vers la droite présente au spectateur son **flanc droit**.
   - L'écu de Winchester, peint sur le côté visible, est donc **à dextre du cheval**, au sens de la droite propre de l'animal. Il « se dresse » sur un cheval dressé.
   - Le dossier 11 affirme l'inverse (« flanc gauche d'un cheval qui va vers la droite ») : c'est une **erreur d'orientation**.
   - Sur le frontispice, le cheval noir fait face au spectateur et l'écu rouge est à sa gauche propre. Il est donc à **senestre**, que l'on suive la convention de l'animal ou la convention héraldique. Seule la lecture familière « à droite sur l'image » fonctionne.
   - Conclusion : la phrase de l'indice s'applique mieux, littéralement, à l'écu de Winchester (enluminure 10) qu'à l'écu vide du frontispice.
2. **« Visiter chaque pièce » (FAQ8).** Saint-Palais est un bourg sans palais. Le « palais » n'y est qu'un nom, et la question suppose des pièces. Il faut cependant rester prudent :
   - le questionneur plaisantait peut-être en connaissant la réponse Saint-Palais ;
   - « faire le tour » s'accorde avec une ville ;
   - Winchester n'y répond pas mieux, puisque le Great Hall ne compte qu'une seule salle.

Saint-Palais garde néanmoins des atouts que n'a aucun concurrent :
- la **Joyeuse** (épée de Charlemagne), le meilleur sens pour « la puce à l'oreille » dans une chasse à l'épée ;
- l'écu rouge plain, qui est aussi l'écu légendaire de la Navarre avant les chaînes ;
- la chaîne d'or au cou du cheval et la boule verte (émeraude) sous la patte du lion, qui complètent les armes de Navarre ;
- **la seule concordance de distance exacte** avec un « dernier chevalier » crédible.

### 1.3 Tableau des candidats

Méthode : pour chacune des 62 anciennes capitales et chacun des 19 multiplicateurs (π, 16, φ, √2, √3, e, 1,5, 2, 3, 4, 6, 10, 11, 31, π/2, 2π, 4/π, 1,6, 1), on calcule D·k = 193,125 × k et on le compare aux distances vers 11 lieux de « derniers chevaliers ». Les fichiers `t1.py` et `t2.py` donnent la liste complète.

| Montsalvage | Arguments | Meilleure arrivée (écart) | Verdict |
|---|---|---|---|
| **Saint-Palais** | Palais ; capitale de la Basse-Navarre ; Joyeuse ; écu rouge et chaîne | π → château Bayard (−0,02 %) ; Avalon +0,16 % | **retenu, 60 %** |
| Winchester | Écu à dextre du cheval cabré (§ 1.2) ; Camelot de Malory ; Itchen = *itch*, « la puce » ; même Table | φ → Broons, berceau de Du Guesclin (+0,06 %) ; ×3,754 → Urquhart (rien de naturel) ; Avalon = 4,29 D | 20 % : rien ne donne un rempart crédible |
| Orthez (capitale du Béarn, tour Moncade) | Ancienne capitale, gaves | ×3 → Avalon +0,32 %, cap 65,85° ; ×3 → Bayard +0,4 % | 3 % : « 3 » ne se lit pas dans 1F' |
| Olite (Palacio Real, capitale de la cour de Navarre) | **Palais aux innombrables pièces** (colle à la FAQ 8) ; armes de Navarre | ×6 → Innsbruck, Hofkirche (−0,06 %) : hors des 6 pays et hors carte | 5 % |
| Pau (château, capitale de Béarn-Navarre après 1512) | Palais à pièces, Navarre | ×3 → Avalon −3 % | 3 % |
| Sauveterre-de-Béarn (« Terre de Salvæsche » ?) | Toponymie Munsalvæsche | π → Avalon −1,5 % | 2 % |
| Bourges (capitale de Charles VII) | Palais ducal | √3 → château Bayard (+0,02 %) et Avalon (+0,1 %), mais cap 122° : l'arrivée viendrait de l'ouest-nord-ouest, pas d'un cap à 65° | 2 % : √3 n'est pas lisible dans « 1F' » |
| Narbonne (gueules plain des vicomtes) | Écu rouge plain | φ → tombeau de Bayard à Grenoble (+0,02 %) | 1 % : pas de rempart |
| Dijon, Nérac (Albret : gueules plain), Avignon (Palais des Papes), Alhambra, Tolède, Pampelune, Saint-Jean-Pied-de-Port, Montserrat, Montségur, Oviedo, Rennes, Vannes, Nantes, Caerleon, Dunfermline, Perth/Scone, Tara… | Divers | Aucune concordance < 0,5 % avec un multiplicateur naturel vers un lieu de « dernier chevalier » doté d'un rempart | < 1 % chacun |

**Remarque sur les écus rouges pleins.** Dijon (avant le chef de Bourgogne), Albret et les vicomtes de Narbonne portent ou ont porté *de gueules plain*. L'écu vide du frontispice ne désigne donc pas la Navarre de façon univoque. C'est le couple **chaîne d'or + émeraude** qui fait la différence.

### 1.4 Maximilien Ier, « der letzte Ritter »

Le test est fait sérieusement :
- de Wiener Neustadt, Innsbruck (Hofkirche) et Wels, une seule combinaison « propre » ressort : Olite × 6 → Innsbruck, à 0,6 km près ;
- mais le chemin de rempart est près du coffre (FAQ06-244), donc dans les 6 pays, et Montsalvage comme l'arrivée sont sur la carte (FAQ07-046) ; l'Autriche n'y est pas ;
- Maximilien n'a aucun lieu marquant en France ou en Espagne près duquel passerait une ligne. Guinegatte n'a qu'une concordance à 0,4 % via Troyes × 1,5, avec un cap sans intérêt.

**Rejeté.**

La FAQ 8 ajoute toutefois un indice ambigu : « Le dernier chevalier est-il le dernier de l'époque du narrateur ? — C'est le dernier que le narrateur a pu connaître. Euh… Non, pas exactement » (≈ 27 000). Cette phrase s'accorde mieux avec un dernier chevalier **distinct** du narrateur, que le narrateur a pu connaître. Si le narrateur est Bayard, ce serait Maximilien (Bayard a servi avec lui à Padoue en 1509) ; si le dernier chevalier est Bayard, le narrateur serait quelqu'un d'autre. Cela ne touche pas la géométrie d'E11, mais cela **affaiblit l'équation narrateur = dernier chevalier** de `09_noli_me_tangere.md`.

---

## 2. Le multiplicateur

FAQ8 (≈ 18 860) : « aurait-on pu enlever complètement le "très parfaitement" sans changer le sens de la phrase **et le résultat du calcul** ? — Oui, mais le terme vous aide. »

Tout le multiplicateur est donc porté par « 1F' ». « Très parfaitement » n'est qu'un indice de lecture. Cela pèse un peu contre ΙϜʹ = 16 (« nombre très parfait » de Vitruve, où l'expression faisait partie du calcul) et va plutôt dans le sens de π, ou de φ comme « divine proportion ».

16 × D = 3 090 km, ce qui sort de la carte : exclu. φ × D = 312 km : aucune arrivée crédible depuis Saint-Palais. π reste le seul multiplicateur qui fonctionne.

---

## 3. Dériver l'angle de 65° : résultat négatif, mais la FAQ 8 change la donne

### 3.1 Nouvelles contraintes de la FAQ 8, ignorées par les rapports A2 et A7

- **« L'angle du dernier chevalier peut-il être déduit d'un nombre particulier qu'on trouve dans sa bio ou dans son lien avec la table ronde de notre aventure ? — Aucun des deux. »** (≈ 68 712).
  - Cela **exclut la lecture « numéro du siège sur la Table de Winchester »** (Mordrede 345,6°, Perceval, etc.), proposée dans A2 et A7.
  - Cela exclut aussi une date tirée de la biographie, comme le lever du soleil du 30 avril 1524.
- « Peut-on trouver le dernier chevalier uniquement grâce à la table de *Lux in tenebris* ? — Non » (≈ 67 738).
- « Vous aurez besoin d'un rapporteur… vous aurez besoin de **calculer un angle** » (≈ 29 010) ; « pas de maths de très haut niveau… ce qui compte, c'est d'avoir la bonne idée » (≈ 60 906).
- « L'illustration 11 nous aide-t-elle à identifier le dernier chevalier ? — Oui » (≈ 26 424) ; « peut-on prendre l'enluminure 11 comme carte rudimentaire ? — Oui » (≈ 73 349).
- Le dernier chevalier « n'est pas un point précis » (≈ 29 010) ; c'est toujours « le même lieu » (≈ 60 906). « Par son emplacement », il confirme la méthode de décryptage de l'angle (≈ 21 736). On arrive au « lieu qui a été découvert grâce au dernier chevalier » (≈ 40 047).
- Le jeu de cartes de l'enluminure 11 : « vous en aurez besoin, mais pour autre chose » (≈ 14 190).

**Conséquence.** L'auteur attend un angle **calculé** par une idée simple, que l'emplacement du dernier chevalier vient ensuite *confirmer*. La solution actuelle fait l'inverse : elle mesure le cap vers Bayard. C'est précisément la circularité redoutée. Elle n'invalide pas l'arrivée, mais elle laisse **une étape entière de l'énigme non résolue**.

### 3.2 Pistes testées (`ang.py`)

| Piste | Valeur | Écart à 64,995° | Verdict |
|---|---|---|---|
| Secteur de Perceval (siège 4) sur la vraie table (secteurs de 13,9°) | 55,5–69,4° | contient 65° | Joli : Perceval est le héros de Munsalvæsche. Mais **exclu par la FAQ 8** (lien avec la Table) |
| Table théorique à 25 secteurs : frontière Perceval/Lyonel = 4,5 × 14,4 | 64,8° | −0,2° (≈ 2 km de dérive latérale) | Même objection |
| 25° au-dessus de l'est (convention trigonométrique), 25 = 24 chevaliers + le roi, « dernier arrivé » | 65,0° | 0 | Exact, mais repose sur le nombre de la Table : exclu par la FAQ 8 |
| Lever du soleil à Saint-Palais le 30/04/1524 julien (déclinaison +17,5°) | 64,7° | −0,3° (≈ 3 km) | Date biographique : exclue par la FAQ 8 |
| 2 × 360/11 (« ? » = 11 de l'enluminure 11) | 65,45° | +0,46° (≈ 5 km) | Trop imprécis pour un angle « quasiment parfait » (FAQ07-267) |
| 360 × 13/72 ; atan(π − 1) | 65,0° ; 64,97° | ≈ 0 | Numérologie sans justification |
| Angle relatif à une droite de la chasse (épée E1, Saint-Palais → Westminster, Silchester, Lincoln…) | Silchester 65,2° ; Lincoln 63,3° ; Westminster 61,0° | — | Aucune valeur ronde (90, 60, 45, 72, 15·n) |
| Rose des vents à chiffres romains (multiples de 45°) | 45° / 90° | > 20° | Non |
| « Dernier » sur 8, 16 ou 32 rumbs (ENE = 67,5°) | 67,5° | +2,5° | Non |

Contrôle du hasard : avec une fenêtre de ±0,05°, environ 500 formules simples donnent en moyenne 0,15 coïncidence, et aucune n'a de sens. **Aucune dérivation n'est retenue.** La piste « secteur de Perceval », où l'enluminure confirmerait la zone puis préciserait le rayon (FAQ07-086), était la plus élégante ; la FAQ 8 la rend improbable.

**Piste à creuser** (non testable sans haute définition) : l'enluminure 11 comme « carte rudimentaire » dont un rayon se trace au rapporteur. Exemples : la direction mage → ? ou centre de la croix → pierre ♣C, lue sur l'image elle-même.

---

## 4. Test des faux positifs

`t2.py` utilise la sphère de 6 371 km : 62 capitales × 19 multiplicateurs × 11 lieux de chevaliers, soit 12 958 combinaisons.

| Tolérance relative | Concordances réelles | Concordances attendues (Monte-Carlo, 62 points aléatoires 37–58 N / −9,5–8 E, 200 tirages) |
|---|---|---|
| 0,05 % (≈ 0,3 km) | **2** (Saint-Palais–π–château Bayard ; Narbonne–φ–tombeau de Bayard) | 3,1 en moyenne ; P(≥ 1) = 97 % |
| 0,25 % | 17 | 16,4 |
| 1 % | 66 | — |

- **Si l'on choisit librement** Montsalvage, le multiplicateur et le chevalier, une concordance à 100 m près est **attendue par hasard**. Saint-Palais–π–Bayard n'est alors pas significatif.
- **Si π et Bayard sont fixés à l'avance** (π vient d'E5, Bayard d'E9 et de l'épithète), le seul choix libre est Montsalvage :
  - un point pris au hasard en France ou en Espagne a 0,2 % de chances de tomber à ±0,16 % de D·π du château Bayard ;
  - avec environ 20 candidats Montsalvage crédibles, la probabilité qu'au moins un convienne est d'environ **4 %** (0,5 % à ±0,02 %) ;
  - parmi les 62 capitales, **seul Saint-Palais** passe, même à ±1 %.
- La concordance est donc probante à condition que **Bayard soit le dernier chevalier pour des raisons indépendantes**. Or la FAQ 8 n'aide pas sur ce point : « dernier chevalier issu de la fiction ? NRP », « lien dernier chevalier / narrateur ? NRP ».
- Un appui partiellement indépendant demeure : **Avalon** était aussi désigné par Hugues + Lincoln (E8) et par « aux portes d'Avalon » (E12), avant tout calcul de cap. C'est lui qui sauve la solution de la circularité.

---

## 5. Le dernier C

Contraintes :
- on passe dessus (FAQ06-252) ;
- c'est toujours un C aujourd'hui (FAQ07-058) ;
- il aide pour E11 (FAQ07-178) et confirme le chemin (FAQ06-071) ;
- les six C reliés forment quelque chose d'utile, et la combinaison des 5 C est importante (FAQ8 ≈ 35 187, ≈ 30 183) ;
- « peut-on boire un coup au dernier C ? — très bonne question, NRP » (FAQ8 ≈ 64 413) ; on peut « boire à chaque fois » sur les C (FAQ07-280) ;
- « passer tout proche, pas exactement peut-être » (FAQ8 ≈ 3 730).

`c6.py` donne l'écart à la droite Saint-Palais → Avalon. Le dépôt guuigs, de son côté, compte 19 communes en C à ±2 km sur 609 km : **la géométrie seule ne désigne aucun C**.

| Candidat | Écart à la droite | Arguments | Note |
|---|---|---|---|
| **Chartreuse** (massif traversé entre 580 et 600 km ; monastère de la Grande-Chartreuse à 6,9 km ; Chalais à 2,6 km) | 0 (massif) / 6,9 km | Ordre monastique, comme le quartet Cluny–Cîteaux–Clairvaux ; **toujours une chartreuse active** ; **la liqueur** (« boire un coup ») ; **Hugues d'Avalon était chartreux**, et la tour d'Avalon a été rebâtie par les Chartreux en 1895 | **meilleur par le sens (30 %)** |
| Crozes-Hermitage | 1,3–2,3 km (selon le centre retenu) | Appellation viticole (« boire ») ; ermite-chevalier Stérimberg à Tain | 15 % |
| Caussade | 0,06–0,08 km | Meilleur point géométrique ; aucun sens particulier | 15 % |
| Caylus | 0,34 km | Village médiéval, camp militaire (FAQ8 : « certaine bataille ? je ne peux pas confirmer ») | 5 % |
| Cras, Crépol, Charmes-sur-l'Herbasse, Clairvaux-d'Aveyron (homonyme d'un des 4 C !), Castelsarrasin | 0,1–1,9 km | Aucun sens | < 5 % chacun |
| Conques, Cahors | 18 / 32 km | Abbaye et vin, mais trop loin | < 3 % |

---

## 6. Faiblesses et risques

1. **Circularité de l'angle.** Elle est confirmée : l'angle est mesuré sur l'arrivée au lieu d'être calculé, et la FAQ 8 écarte les deux méthodes de dérivation envisagées (siège de la Table, date biographique). Une étape de l'énigme manque.
2. **Indépendance douteuse.** La chaîne actuelle (Saint-Palais, Joyeuse, π, 606,6 km, 64,99°, Avalon à +1,07 km) est **identique, chiffre pour chiffre**, à celle du dépôt guuigs, qui la tient du Discord. Le consensus communautaire (« plusieurs dizaines » ont trouvé Montsalvage, plus de 20 ont trouvé les remparts, FAQ8 ≈ 913 et ≈ 26 197) est encourageant. Mais nos rapports A2 et A7, indépendants, avaient abouti à Winchester → Urquhart : Saint-Palais n'est pas né ici, il a été importé.
3. **« À dextre du cheval »** : favorise Winchester (§ 1.2), et le dossier 11 contient une erreur d'orientation à corriger.
4. **« Visiter chaque pièce »** : un palais à pièces est mal servi par Saint-Palais.
5. **Narrateur = dernier chevalier** : la réponse « le dernier que le narrateur a pu connaître… non, pas exactement » laisse penser à deux personnes distinctes. Sans gravité pour E11 (Bayard reste le dernier chevalier), mais à réexaminer pour E9 et E12 (le « jour dernier » = 30 avril 1524 suppose que le narrateur est Bayard).
6. **Points forts qui demeurent** :
   - concordance à 0,02 % avec π, multiplicateur fixé *a priori* ;
   - unicité de Saint-Palais parmi 62 capitales ;
   - cap identique (64,97° et 64,99°) pour Bayard et Avalon, donc « dépassé très finement » (FAQ07-256) ;
   - Avalon également désigné par E8 et E12 ;
   - la Joyeuse.

## 7. Actions recommandées

- Corriger dans `11_consummatum_est.md` l'argument selon lequel l'écu de Winchester ne serait « à dextre sous aucune convention ». Il est au contraire à la dextre propre du cheval. Ce dossier n'a pas été modifié ici, conformément à la consigne.
- Chercher la dérivation de l'angle **dans l'enluminure 11 lue comme carte rudimentaire** (relevé au rapporteur sur une image en haute définition), puisque l'enluminure aide à identifier le dernier chevalier et à préciser le rayon.
- Ajouter le critère « la Chartreuse » au dossier du dernier C.
