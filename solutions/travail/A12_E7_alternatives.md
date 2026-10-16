# A12 — E7 « Sub rosa » : revue contradictoire des lectures alternatives (15 octobre 2026)

Rôle : avocat du diable sur la solution retenue dans `solutions/07_sub_rosa.md`. Celle-ci n'a pas été modifiée.

**Sources.** `BRIEF_contexte.md`, le texte d'E7 (`liste_12_indices_excalibur.md`), `07_sub_rosa.md`, `A4_sub_rosa.md`, `06_libera_nos_a_malo.md`, `09_noli_me_tangere.md`, `01_in_principio.md` (texte seulement), les photos `indice_07_texte_sub_rosa.jpg` et `enluminure_06_r3_droite_tente_cerf_balance.jpg`, la FAQ 1 à 7 (`faq_1_a_7_transcription.txt`) et la FAQ 8 (fichier `outils_scratch/faq8.txt` du dépôt public guuigs/exkalibur ; rien d'autre n'a été lu dans ce dépôt). Les dossiers `exkalibur/` et `exkalibur_astra/` n'ont pas été lus.

**Méthode.** Géodésiques WGS84 calculées avec `pyproj` : une droite est le prolongement de la géodésique A→B, échantillonné tous les 100 m, et l'écart à un lieu est la distance minimale à cette droite. Les coordonnées viennent de Nominatim (OSM). Les scripts sont dans le scratchpad : `e7/lines.py` et `run1.py` à `run7.py` ; les géocodages dans `geo1.json` et `geo2.json`.

## 0. Résumé du verdict

| Élément | Verdict | Confiance révisée |
|---|---|---|
| Complétion `Evad.Ecfv` = ET VENERUNT AD DOL ET CONAN FUGA VERTIT | Aucune alternative crédible | **95 %** (inchangée) |
| Lieu très saint = Sainte-Chapelle | Aucune alternative ne passe les FAQ | 90 % (repose sur E6) |
| Point d'ancrage de la déroute = Rennes (motte REDNES) | Dol est la seule alternative sérieuse, mais elle échoue sur « l'Orient » et sur le contrôle d'E9 | **80 %** |
| « S'achève à l'Orient » = Lorient | Toutes les alternatives (direction est, Ys, etc.) sont plus faibles | **72 %** |
| Nouvelle garde globale Sainte-Chapelle → Rennes → Brocéliande → Camors → Lorient | La plus cohérente, et de loin | **≈ 78 %** (contre 75 % auparavant) |

La seule alternative à garder en mémoire est la **variante Dol** (≈ 12 %). La variante Dinan pèse environ 4 % ; les autres moins de 5 % à elles toutes.

## 1. Complétion de « Bayeux Evad.Ecfv »

- **Les légendes de la tapisserie.** Parmi les tituli (scènes 1 à 58), une seule séquence donne les initiales E-V-A-D / E-C-F-V : *ET VENERUNT AD DOL / ET CONAN FUGA VERTIT* (scène 18). Le point après « Evad » correspond à la coupure. Les autres légendes qui contiennent *fuga* ne collent pas :
  - *ET FUGA VERTERUNT ANGLI* (dernière scène, Hastings) donnerait E-F-V-A ;
  - *ET VENERUNT AD MONTE[M] MICHAELIS* (scène 16) donnerait E-V-A-M.
- **Les autres textes latins.** *Et venerunt ad…* est banal dans la Vulgate, mais aucune suite en « E·C·F·V » n'existe, et « Bayeux » fixe le corpus.
- **La FAQ.** FAQ03-256 : « une traduction, non ; une complétion, oui ». FAQ 8 : les lettres de « Bayeux » ne servent pas individuellement (« Les lettres individuelles […] Non, pas particulièrement »), ce qui confirme que « Bayeux » sert seulement à désigner la tapisserie.
- La photo du texte montre « Ectv » ou « Ecfv » (f et t gothiques). La lecture *Ectv* ne mène nulle part.

**Verdict : la complétion est solide (95 %). Aucune alternative ne tient.**

## 2. Le « lieu très saint »

- FAQ03-005 et FAQ03-288 : c'est le même lieu que le « lieu très Sainte » d'E6, et le « e » est un indice volontaire (FAQ03-070). FAQ03-099 : ce lieu n'est pas un C. Cela exclut au passage Chartres, qui est l'avant-dernier C.
- Dans E6, la droite Tour de Londres → Battle prolongée sur la distance des 4 C (≈ 341 km) arrive à environ 1,8 km de la Sainte-Chapelle, avec 0,15 % d'écart sur la distance directe.
- **Alternatives testées comme point de départ :**
  - **Notre-Dame** (0,46 km de la Sainte-Chapelle) : elle ne change rien. La droite Notre-Dame → portes Mordelaises passe à 0,7 km de l'hôtel de ville de Lorient et à 0,05 km de la forêt de Camors. Le croisement avec le royaume ne bouge que de 0,3 km et Chartres reste à 0,00 %.
  - **Basilique Saint-Denis** → Rennes : la droite arrive sur Larmor-Plage (0,08 km) et passe à 3,1 km de Lorient. C'est moins bien, et Saint-Denis ne répond pas au « Sainte ».
  - **Mont-Saint-Michel** (scène 16 de la tapisserie) : les droites Mont → Rennes, Mont → Dol et Mont → Dinan partent vers le sud ou l'ouest-sud-ouest. Elles ne mènent à rien de nommé « Orient ». Le Mont ne correspond pas non plus à la géométrie d'E6.

**Verdict : la Sainte-Chapelle est retenue. Notre-Dame est une variante équivalente sans conséquence. Le reste est écarté.**

## 3. Le point d'ancrage de « la déroute devant le Conquérant »

FAQ03-095 : « passe par la déroute » est accepté, donc la déroute est un **lieu de passage**. FAQ04-026 : c'est une droite sans fin. FAQ04-090 : le lieu très saint fait partie du tracé.

### 3.1 Les droites tracées depuis la Sainte-Chapelle

| Droite (azimut de départ) | Ce qu'on trouve à moins de 5 km sur le prolongement (distance à la droite ; km depuis la Sainte-Chapelle) | Croisement avec le royaume (Carnac → Stonehenge) | Contrôle d'E9 : un C à 341 km vers l'est ? |
|---|---|---|---|
| **→ Rennes, cathédrale (−104,0°)** | Monterfil 1,6 (332) ; **abbaye de Paimpont 1,0 (347)** ; forêt de Paimpont 1,1 ; Val sans Retour 2,4 ; Barenton 4,7 ; Josselin 2,3 ; **forêt de Camors 0,3 (415)** ; **Lorient, hôtel de ville 0,40 (441)** ; Larmor 3,7 | 47,8319 N, −3,0031 E, en forêt de Camors | **Chartres +0,04 % (341,1 km, azimut 77°)** ; Chambord −0,3 % (92°) ; Cravant +0,45 % |
| → Dol, cathédrale (−94,9°) | Pontorson 2,1 ; **Huelgoat 1,7 (452)** (forêt, Camp et Grotte d'Artus) ; Yeun Elez ≈ 2,2 (460) (« porte de l'Enfer », Youdig) ; lac de Brennilis 3,1 ; forêt du Cranou 0,03 (478) ; **abbaye de Landévennec 0,2–0,3 (492)** (saint Guénolé, tombeau de Gradlon, cycle d'Ys) ; forêt de Landévennec 0,7 ; Crozon 1,9 ; **pointe de Pen-Hir 0,9 (518)**, où la droite quitte la terre | 48,4495 N, −2,7981 E (Côtes-d'Armor, sans intérêt) | Aucun C à moins de 1,4 % ; Cléry +1,4 % à 100° ; Chambord −1,8 % ; **Chartres −7 %** |
| → Mont-Dol (−94,4°) | Comme Dol : Yeun Elez 1,15 ; Montagne Saint-Michel de Brasparts 0,8 | 48,476 N, −2,789 E | Même échec |
| → Dinan, château (−96,3°) | **Carhaix-Plouguer 0,9–1,0 (441)** (Ker-Ahès, Dahut, cycle d'Ys ; Carahès des romans arthuriens) ; Châteaulin 0,5 ; Ménez-Hom 4,1 ; puis entrée dans la **baie de Douarnenez** (Ys engloutie) vers 495–520 km | 48,3596 N, −2,8282 E | Rien à moins de 1,6 % ; Chartres −6,5 % |
| → Mont-Saint-Michel (−93,5°) | Brest 1,6 ; pointe Saint-Mathieu 1,8 | 48,536 N, −2,769 E | Même échec |
| → Couesnon (−93,8°) | Roc'h Trévezel 0,0 (point Couesnon arbitraire) | — | Même échec |

### 3.2 Discussion

- **Pour Dol.** La légende dit littéralement *ad Dol … fuga vertit* : c'est à Dol que Conan prend la fuite, en glissant le long d'une corde sur la tapisserie. La droite Dol traverse une suite de lieux bretons de l'« Autre Monde » assez convaincante : forêt d'Huelgoat avec ses sites arthuriens, Yeun Elez (porte de l'Anaon, le monde des morts), Landévennec (lié à Ys). FAQ05-087 (« L'enfer, ou le royaume des morts ? ») montre que l'auteur pense au monde des morts. C'est donc **la meilleure alternative**.
- **Contre Dol.**
  1. Rien sur la droite ne correspond à « l'Orient ». La pointe de Pen-Hir est un « finistère », pas un orient.
  2. L'enluminure ne montre pas la motte de Dol (la scène de la corde). Elle montre la motte suivante, entre « …TIT: » et « HIC MILITES ». Cette motte est soit REDNES (Rennes), soit au pire Dinan, jamais Dol.
  3. Le croisement de la droite Dol avec le royaume tombe sur un lieu banal, et à 341 km vers l'est de ce croisement il n'y a pas de C notable : Chartres est à −7 %.

  Comme la communauté a massivement trouvé l'avant-dernier C (FAQ 8 : « Vous êtes très nombreux à avoir identifié […] l'avant-dernier C »), la chaîne E7 → E9 doit se fermer proprement. Avec Dol, elle ne se ferme pas.
- **Dinan.** Le passage à Carhaix (0,9 km) et l'arrivée dans la baie d'Ys sont amusants, mais aucun « Orient » n'apparaît et le contrôle d'E9 échoue. L'enluminure montre bien « HIC MILITES » (la légende de Dinan), mais la motte est placée sous l'interligne, à la place de REDNES. Variante à environ 4 %.
- **Suivre la direction de la fuite plutôt qu'un point.**
  - Une droite parallèle à Dol → Rennes (azimut 174°) tracée depuis la Sainte-Chapelle file plein sud vers Orléans et Bourges. Elle ne mène ni à l'Orient ni à des bois de l'Autre Monde, et elle ne croise pas le royaume.
  - Dol → Dinan (−117,5°) prolongée passe près de Pontivy (5,6 km) et de Quimperlé (3,8 km), sans rien de notable.
  - Ces deux lectures sont écartées. FAQ03-095 parle d'un lieu (« passe par »), pas d'une direction.
- **La déroute d'Hastings** (*ET FUGA VERTERUNT ANGLI* ; Harold battu par le Conquérant). La droite Sainte-Chapelle → Battle prolongée n'est autre que la droite d'E6 parcourue à l'envers. Elle passe à 0,5 km de la Tour de Londres, puis plus rien de notable en Angleterre à moins de 8 km (Cambridge, Ely, Lincoln, York testés). Le titre « Evad.Ecfv » désigne explicitement la scène de Dol, pas Hastings. **Écartée.**
- **Les autres « Conquérants »** (Mehmed II et Constantinople, ce qui donnerait l'« Orient » ; Afonso Henriques ; Jacques Ier d'Aragon) : ils n'ont aucun lien avec la tapisserie de Bayeux, ou n'en ont qu'avec la majuscule. **Écartés.**

**Verdict : l'ancrage à Rennes est retenu (≈ 80 %), Dol vient ensuite (≈ 12 %), Dinan à ≈ 4 %.**

## 4. « Elle s'achève à l'Orient, à travers les bois qui mènent à la cité de l'Autre Monde »

### 4.1 Les lectures de « l'Orient »

| Lecture | Test | Verdict |
|---|---|---|
| **Lorient**, la ville (« L'Orient », 1666) | La droite passe à 0,40 km de l'hôtel de ville, quitte la terre 2 à 4 km plus loin (Larmor) et « s'achève » donc bien là. | **Retenue** |
| Direction est, la garde partant de la Sainte-Chapelle vers l'est | Droites Rennes → Sainte-Chapelle prolongée (76°) : Meaux 2,0 km, Château-Thierry 2,4, Montfaucon-d'Argonne 0,4 (forêt d'Argonne), Worms 4,2. Dol → Sainte-Chapelle (85°) : Châlons 0,65. Plein est à 90° et 85° : rien. À 95° : mont Sainte-Odile 1,3 km. | Écartée : aucune « cité de l'Autre Monde », pas de croisement avec le royaume, ce qui casse E9, et cela contredit « Depuis le lieu très saint, suis la déroute » (le tracé part vers la Bretagne). |
| « Orient » maçonnique (le Grand Orient, l'« Orient » d'une loge ; *sub rosa* = secret) | Aucun lieu géographique dans la bonne direction | Écartée (FAQ03-088 : c'est une indication géographique) |
| Le soleil levant, l'équinoxe (Balance + juments) | FAQ06-123 : la balance se comprend sans la garde. Cette lecture sert plus loin, pas pour ce tracé. | Hors sujet pour la droite |

**Arguments textuels pour Lorient**, dont un argument nouveau, celui du contraste avec E4 :

- E4 écrit « 181 milia **vers l'orient** » : un mot de direction, avec une minuscule et la préposition « vers » (FAQ02-319). E7 écrit « s'achève **à l'Orient** » : une majuscule et la préposition « à », qui introduit un lieu.
- E1 et E9 emploient « à l'Est » et « vers l'Est » pour la direction.
- L'auteur dispose donc de trois façons de dire la direction est et choisit pour E7 la seule qui fasse un toponyme.

FAQ04-190 (« L'orthographe n'est pas mon fort […] majuscule ») affaiblit l'argument de la majuscule, pas celui de la préposition.

**Un écho avec E1, non relevé jusqu'ici.** La première garde se définit « jusqu'à près de 11 lieues vers le **Couchant** depuis **Rennes**-le-Château ». La nouvelle garde passe par **Rennes** et s'achève à l'**Orient**. Le couple Rennes / Couchant ↔ Rennes / Orient ressemble à un jeu de miroir voulu. Indice faible, mais cohérent.

### 4.2 Les « bois » et la « cité de l'Autre Monde »

- **Correction importante dans la FAQ 8.** L'auteur revient sur FAQ03-191 : « le bon terme dans le parchemin est bien *à travers les bois* […] vous ne pouvez pas tirer cette conclusion ». On ne peut donc pas en déduire que l'extrémité de la garde se trouve dans un bois. **Cela favorise Lorient**, une ville située après les bois, et défavorise toute lecture où la garde finit en forêt (Huelgoat, Brocéliande, Camors).
- Sur la droite de Rennes, les bois traversés sont Brocéliande/Paimpont (1,0 km de l'abbaye), puis la forêt de Camors (0,3 km).
- La « cité de l'Autre Monde » reste ouverte :
  - **(a)** Lorient elle-même, la cité de la Compagnie des Indes, porte vers un « autre monde » ;
  - **(b)** la cité de Viviane (Comper, à plus de 6 km de la droite : non touchée) ;
  - **(c)** Ys, qui n'est pas sur la droite de Rennes (Douarnenez à plus de 25 km) et que seule la variante Dinan approche ;
  - **(d)** Avalon (Avallon, dans l'Yonne, est hors axe).

  Lecture (a) préférée, sans preuve. FAQ04-049 : l'île sainte d'E8 n'est pas trouvée par la cité de l'Autre Monde. Cela n'exclut rien ici.
- FAQ 8 : « Montsalvage se trouve-t-il à la frontière de l'autre monde ? — Non. » Cette réponse n'a pas d'effet sur E7.

## 5. Robustesse statistique de la coïncidence Lorient

Monte-Carlo (`run4.py`, 200 000 tirages) : on tire au hasard un point d'ancrage uniformément dans un disque de 70 km autour de la zone Dol–Rennes–Dinan (48,35 N, −1,75 E). On trace la droite depuis la Sainte-Chapelle et on mesure son écart à l'hôtel de ville de Lorient.

| Seuil | Probabilité |
|---|---|
| ≤ 0,4 km (valeur observée) | **0,48 %** |
| ≤ 1 km | 1,2 % |
| ≤ 3 km (« passe dans Lorient ») | 3,5 % |
| ≤ 5 km | 5,8 % |

- **Le correctif « où dans Rennes ».** Un décalage latéral de 1 km dans Rennes déplace le point d'arrivée de 1,43 km à Lorient. Le seuil honnête est donc celui de la traversée de l'agglomération, ≤ 3 km, soit **≈ 3,5 % par ancrage**.
- **Le correctif « regarder ailleurs ».** Avec 3 à 4 ancrages essayés (Dol, Rennes, Dinan, le Mont), on arrive à **≈ 10 à 13 %** qu'au moins une droite touche Lorient par hasard.
- **Ce qui renforce le résultat.** Ce chiffre seul est modeste, mais trois autres faits pèsent :
  1. le seul ancrage qui touche Lorient est aussi celui que montre l'enluminure (la motte REDNES) ;
  2. la même droite traverse Brocéliande, ce qui est presque automatique quand l'ancrage est à Rennes, mais impossible avec Dol ou Dinan, dont les droites passent 30 à 40 km plus au nord ;
  3. son croisement avec le royaume, calculé indépendamment, donne Chartres à +0,04 % de la distance des 4 C.
- **La réserve.** Depuis le croisement de Camors, trois C se trouvent à moins de 0,5 % des 341 km (Chartres, Chambord, Cravant). Un C « tombé au bon kilomètre » n'est donc pas rare. Ce qui distingue Chartres, c'est sa notoriété et le labyrinthe de la lettrine d'E9, pas la distance seule.
- **Ce qui ne fait pas de doute.** Les variantes Dol, Dinan et Mont-Saint-Michel, elles, ne trouvent **aucun** C à moins de 1,4 %, et Chartres y tombe à −6,5 à −7 %.

**Estimation globale.** La probabilité qu'une lecture fausse produise par hasard la même cohérence (Lorient + Brocéliande + Chartres via E9) est de l'ordre de **1 % ou moins**. La coïncidence Lorient n'est donc pas improbable à elle seule, mais l'ensemble l'est.

## 6. Faiblesses de la solution actuelle (à garder en tête)

1. **Ancrage.** Conan fuit *à* Dol. Rennes n'est que le mot suivant sur la tapisserie et la motte peinte ; le texte d'E7 ne nomme pas Rennes. On dépend de l'enluminure et du résultat géométrique (raisonnement en partie circulaire).
2. **Version anglaise.** FAQ05-105 : les anglophones ne sont « pas lésés ». Avec « the East », le jeu de mots sur Lorient disparaît. Soit le texte anglais contient un autre levier (inconnu : il n'a pas été trouvé en ligne), soit Lorient n'est pas indispensable, parce que la droite est entièrement fixée par la Sainte-Chapelle et Rennes et que seul son croisement avec le royaume sert (E9). **Dans ce second cas, « l'Orient » serait une confirmation et non une nécessité, ce qui ne change pas le tracé.**
3. **La cité de l'Autre Monde n'est pas identifiée avec certitude.** Elle n'est pas nécessaire au tracé.
4. **La dépendance à E5 et E9.** Le contrôle par Chartres suppose que le royaume est la droite Carnac → Stonehenge (60 % dans E5). Autre test : l'ancienne garde León → Montségur croise le royaume prolongé en Cantabrie (42,682 N, −4,275 E). Le point à 341 km vers l'est (42,61 N, −0,12 E, Haut-Aragon) n'a pas de C évident. Cette lecture concurrente d'E9 échoue, ce qui conforte la nouvelle garde comme « la garde » d'E9.
5. **L'étape importante.** L'endroit de la droite où se trouve l'étape importante n'est pas désigné par l'auteur (FAQ04-026, 04-085). Le croisement de Camors en est le meilleur candidat grâce à E9, mais il ne vient pas d'E7.
6. **La remarque de la FAQ 8.** Selon l'auteur, Sub rosa est l'énigme qui envoie le plus souvent sur de fausses pistes. Rennes et Lorient restent la piste la plus « évidente » une fois Bayeux complété. Mais le piège tient probablement à d'autres lectures : Dol, « l'Orient » compris comme l'est, ou une garde qui finirait dans les bois, ce que la correction « à travers » désamorce. Le risque que la piste retenue soit elle-même la fausse piste ne peut pas être exclu (≈ 15 %).

## 7. Confiance révisée

- Complétion de Bayeux : **95 %**
- Ancrage Rennes (plutôt que Dol ou Dinan) : **80 %**
- Lorient = « l'Orient » : **72 %**
- **Tracé de la nouvelle garde Sainte-Chapelle → Rennes → Lorient, utilisable pour E9 : ≈ 78 %**, contre 75 % auparavant. La hausse vient de l'échec, désormais chiffré, de toutes les alternatives au contrôle d'E9, de la correction « à travers les bois » de la FAQ 8, et du contraste « vers l'orient » (E4) / « à l'Orient » (E7).
- Alternative résiduelle principale : Sainte-Chapelle → Dol → Huelgoat → Yeun Elez → Landévennec → Pen-Hir, ≈ 12 %.
