# A13 — Énigme 8 « Ultima cena » : avocat du diable (15/10/2026)

> Revue contradictoire de `solutions/08_ultima_cena.md`, sans consulter `exkalibur/` ni `exkalibur_astra/`.
> Sources : FAQ 1 à 7 (`faq_1_a_7_transcription.txt`) ; FAQ 8 (transcription automatique du dépôt public `guuigs/exkalibur`, `outils_scratch/faq8.txt`) ; photos Wikimedia Commons de la rose ; OSM/Nominatim ; calculs géodésiques WGS84 (geographiclib).
> Scripts et sorties : `scratchpad/e8/grille.py` (+ `grille.out.txt`), `tol15.py`, `geom2.py`, `corridor.py`, `align.py`, `petales.py` ; images dans `scratchpad/e8/img/`.

## 0. Verdict en bref

| Maillon | Verdict | Confiance révisée |
|---|---|---|
| Tour = Lincoln | **Tient.** Aucune autre « plus haute tour » ne combine record à l'époque du narrateur, état partiel aujourd'hui et deux « yeux » nommés. | 90 % (avant 95 %) |
| Fleur = rose de la Sainte-Chapelle, 18 pétales | **Non vérifiée.** Le décompte 6 + 12 est *compatible* avec la photo, mais d'autres lectures (6 + 6, 12 + 24, etc.) le sont aussi. Le 18 est surtout justifié **à rebours**, par 18 × 37 = 666. La lecture dépend aussi d'E6 (Sainte-Chapelle), noté 30 %. | 45 % |
| Numéro 1 = Tibère (37) | **Fragile.** Tibère est le **deuxième** empereur, et le lien Luc 3,1 est construit. Mais la contrainte « date non controversée » (FAQ04-067) et la géométrie (voir § 3) imposent un mort du Ier siècle, ce qui laisse peu de rivaux. | 50 % |
| Pied romain + île de la Cité → Payns | **Point le plus fragile en géométrie.** Payns est à **1,38 km de la droite à 131 km, soit 1,06 %**, au-delà du seuil de 1 % de FAQ02-277. Le point d'arrivée tombe dans la commune de **Villacerf**, à environ 150 m de la limite de Payns. Avec le même 666², la **coudée** mène à **Clairvaux à 0,50 %**, un meilleur ajustement. | 45 % |
| Serviteur = Hugues de Payns | Plausible ; meilleur candidat restant si Clairvaux est bien un des 4 C (FAQ03-036). | 60 % (avant 75 %) |
| Hugues de Lincoln = Hugues d'Avalon | **Historiquement solide.** Signal additionnel fort : la tour d'Avalon est à **1,15 km du château Bayard**, lieu de naissance du narrateur retenu. | Fait : 98 % ; usage dans le jeu : 60 % |
| **E8 dans son ensemble** (lieu d'arrivée et serviteur exacts) | | **≈ 40 %**, contre 65 % pour la chaîne dans la solution actuelle |

## 1. La « fleur de Patmos » : décompte réel des pétales

### 1.1 Ce que montrent les images

Images examinées (Wikimedia Commons, pleine résolution) :
- *Rose occidentale Sainte-Chapelle.jpg* : 5152 × 3864 px, vue intérieure ;
- *Paris Sainte-Chapelle Rosette 1.jpg* : 4554 × 3396 px, vue extérieure du remplage, moitié haute ; les crops sont dans `img/`.

Structure observée :
1. **Oculus central** (le Christ de l'Apocalypse), cerné d'un **hexalobe**. Trois lobes sont visibles dans la moitié haute de la vue extérieure, donc 6 au total.
2. **Six grands fuseaux flamboyants** partent de l'oculus. Le haut et le bas sont verticaux ; les quatre autres se trouvent environ à ±30° de l'horizontale.
3. Chaque fuseau **se dédouble vers l'extérieur** en deux flammes. Au sommet, les deux flammes encadrent un petit cœur à l'axe. On obtient une couronne externe d'environ **12 grands compartiments**, eux-mêmes subdivisés en de nombreux panneaux historiés.
4. Entre les compartiments historiés, des **lancettes bleues à fleurs de lys**, sans scène.

### 1.2 Lectures possibles

| Lecture des « deux tours de pétales » | Pétales | × 37 | Arrivée (Cité, pied romain) |
|---|---|---|---|
| hexalobe de l'oculus + 6 fuseaux | 12 | 444 | 58 km, Pécy (77) : rien |
| 6 fuseaux + 12 subdivisions (**solution actuelle**) | 18 | 666 | 131 km, Villacerf/Payns |
| 12 + 12 | 24 | 888 | 233 km, Marnay-sur-Marne : rien |
| 6 + 24 | 30 | 1110 | 364 km, Sochaux : rien |
| 12 + 24 | 36 | 1332 | 525 km, Uri (Suisse) : rien |

- Les sources textuelles ne tranchent pas. Elles donnent 85, 87 ou 89 panneaux, et aucune ne donne de « couronnes » de 6 et 12.
- Le 18 est **cohérent avec la photo**, mais il n'est pas démontré. Le compter repose sur des choix : compter les fuseaux plutôt que l'hexalobe, et ne pas compter les lancettes bleues.
- FAQ03-043 dit qu'il faut distinguer **pétale et sépale**. Dans un vitrail, la seule lecture naturelle de « sépale » est celle des lancettes bleues intercalaires, à exclure. C'est possible, mais la question a un parfum plus botanique : FAQ07-003 parle de « main verte » pour la fleur de Patmos, et FAQ07-285 relativise.
- **Circularité.** Si l'on ne savait pas que 18 × 37 = 666, on hésiterait entre 12, 18 et 36. Le décompte n'est pas un appui indépendant ; c'est le **666** qui porte la chaîne.

### 1.3 Autres « fleurs de Patmos » testées

| Candidate | Déjà rencontrée ? (FAQ04-009) | Pétales | Résultat |
|---|---|---|---|
| Rose de l'Apocalypse, Sainte-Chapelle | oui, si E6 = Sainte-Chapelle | 18 (?) | 666 ✓ |
| Rose Tudor de la Table ronde de Winchester (E5) : deux rangs de pétales, avec de vrais « sépales » (les barbes) | oui (E5) | 5 + 5 = 10 | Aucun lien avec Patmos. 10 × 37 = 370 donne 40 km : rien. 10 × 67 donne Payns à 2,3 km (1,7 %), mais la date de Pierre est controversée. **Rejetée**, mais c'est la seule lecture qui donne un sens fort à pétale/sépale. |
| Rose des vents de la carte (I à VIII) | oui | 4 + 4 = 8 | 8 × 37 = 296 donne 26 km : rien. Pas de lien avec Patmos. **Rejetée.** |
| Roses de Lincoln (Dean's Eye, Bishop's Eye) | non : Lincoln n'apparaît qu'en E8 | — | **Exclues** par FAQ04-009 |
| Rose ouest de Chartres (Jugement dernier) | non | 12 / 24 | Jamais rencontrée. **Rejetée.** |
| Roses de Notre-Dame (même île) | possible (île de la Cité) | ouest 12 + 24 ; nord 16 + 32 + 32 | Pas un thème Apocalypse. Les produits avec 37 ne donnent rien. |

Conclusion : la Sainte-Chapelle reste la meilleure fleur de Patmos, puisque c'est la seule rose de l'Apocalypse « déjà rencontrée ». Mais le **nombre** reste une hypothèse.

## 2. La plus haute tour : Lincoln est-elle seule ?

FAQ06-082 : c'est « l'époque et le narrateur que vous retenez » qui permettent de trouver la tour. FAQ07-016 : elle existe encore, mais pas en entier. FAQ05-059 et FAQ06-107 : deux yeux nommés, sur le bâtiment.

| Candidate | Record | Existe, pas en entier ? | Deux « yeux » nommés ? | Verdict |
|---|---|---|---|---|
| **Lincoln**, tour centrale, flèche d'environ 160 m | 1311–1548 | ✓ (flèche tombée en 1548) | ✓ *Dean's Eye* et *Bishop's Eye*, nommés dès la *Vie métrique de saint Hugues* | **Retenue** |
| Old St Paul's, Londres (flèche de 149 à 160 m selon les sources) | contesté face à Lincoln | ✗ (détruite en 1666) | ✗ | Rejetée |
| Beauvais, flèche de la croisée (153 m) | 1569–1573 | ✓ (cathédrale inachevée, sans nef) | ✗ | Postérieure à un narrateur des années 1520-1540, sans yeux nommés. Ne vaudrait que pour un narrateur d'après 1569. |
| Sainte-Marie de Stralsund (151 m) | 1549–1647 | ✓ (flèche perdue en 1647) | ✗ | Postérieure à 1548, hors de la carte, sans yeux. Rejetée. |
| Saint-Olaf de Tallinn (159 m revendiqués) | vers 1549–1625 (contesté) | ✓ | ✗ | Rejetée |
| Strasbourg (142 m) | 1647–1874 | ✓ (une seule tour, la seconde jamais bâtie) | une seule grande rose | Rejetée : pas plus haute à l'époque du narrateur, un seul « œil » |
| Grande Pyramide (146 m) | jusqu'en 1311 | ✓ | ✗ | Pas une tour. Rejetée. |
| Tour de Babel | légendaire | ✗ (pas un point MyMaps, FAQ03-269) | ✗ | Rejetée |

Réserves sur Lincoln :
- **L'enluminure 12** montre une tour **cylindrique** en briques avec échafaudage. Or la tour centrale de Lincoln est **carrée**. Cela reste compatible avec une liberté artistique : FAQ03-277 dit que la cloche n'indique pas la nature de la tour.
- **« La cloche = Great Tom » est anachronique.** Great Tom a été fondu en **1610**, puis refondu en 1834-1835. C'est postérieur à la chute de la flèche et au narrateur, alors que FAQ02-224 veut un narrateur postérieur à tout le visuel. La cloche « accolée au bâtiment » (FAQ06-240) doit donc s'expliquer autrement. FAQ 8 (bâtiment accolé à la tour : « ce bâtiment vous est utile ») invite plutôt à regarder la cathédrale elle-même. Cela affaiblit un argument de la solution actuelle, pas l'identification de Lincoln.

Lincoln reste de loin la meilleure réponse. L'unicité des deux « Eyes » nommés en fait le maillon le plus sûr d'E8.

## 3. Grille systématique pétales × années × unités × îles

### 3.1 Paramètres

- **Pétales** : 5, 6, 8, 10, 12, 16, 18, 24, 30, 36, puis une grille large de 4 à 36.
- **Numéros 1** (année de mort) : Tibère 37, Auguste 14, César 44, Pierre 64/67, Jésus 30/33, Paul 67, Néron 68, Constantin 337, Clovis Ier 511, Arthur 537/542, Charlemagne 814, Alfred 899, Hugues Capet 996, Harold/Édouard 1066, Guillaume Ier 1087, Urbain II 1099, Godefroy 1100, Baudouin Ier 1118, Hugues de Payns 1136 (1er maître), Bernard 1153, Richard Ier 1199, Louis IX 1270. Grille large : années 1 à 1500.
- **Unités** (19) : pieds romain, anglais, du roi et drusien ; *gradus* ; *passus* ; coudées romaine, anglaise et royale ; yard ; toise ; perche ; aune ; stade ; mille romain ; mile ; lieues gauloise, de Paris et commune.
- **Îles** (13) : Cité, Iona, Lindisfarne (*Holy Island*), Mont-Saint-Michel, Thorney/Westminster, Bardsey, St Michael's Mount, Saint-Honorat, Skellig Michael, Station Island, Tintagel Island, île Tristan, Caldey.
- **Cibles** (19 lieux liés à un « serviteur du Graal » plausible) : Payns, Clairvaux, Fontaine-lès-Dijon, Cîteaux, Troyes (Chrétien, Hugues de Champagne), Montbard (André de Montbard), Molay (Jacques de Molay), Boron (Robert de Boron), Wolframs-Eschenbach, Bouillon, Joinville, Saint-Omer, Glastonbury, Fécamp, tour d'Avalon, Grande Chartreuse, Vézelay, Froidmont (Hélinand), Rennes-le-Château.
- **Méthode** : cap initial géodésique vers le Saint-Sépulcre ; arrêt avant Jérusalem ; succès si l'arrivée est à moins de 1 % de la distance parcourue (FAQ02-277).

### 3.2 Résultats sur les 61 750 chaînes nommées

**Seuil 1 % : 11 succès, aucun sur Payns.**

| Écart | Île | Pétales × an | Unité | Distance | Cible |
|---|---|---|---|---|---|
| 0,49 % | Cité | 6 × 33 (Jésus) | perche anglaise | 197 km | Clairvaux 0,98 km |
| 0,50 % | Cité | **18 × 37 (Tibère)** | **coudée romaine** | 197 km | **Clairvaux 0,98 km** |
| 0,50 % | Cité | 12 × 64 / 12 × 67 / 12 × 68 | pied drusien / anglais / romain | 197 km | Clairvaux |
| 0,50 à 0,86 % | Tintagel Island | 5 × 337, 18 × 44, 24 × 33, 36 × 37 | pied du roi, *passus*, coudée royale | 922–929 km | Boron, 4,6 à 8 km |
| 0,79 % | Cité | 6 × 68 | aune | 198 km | Clairvaux 1,56 km |

**Seuil 1,5 % : 29 succès.** Payns apparaît, à égalité avec d'autres chaînes :
- 18 × 37 au pied romain : 1,06 % ;
- 30 × 14 (Auguste) au *gradus* : 1,11 % ;
- 8 × 67 et 8 × 68 aux coudées : 1,14 %.

### 3.3 Couloirs géométriques

Seules trois routes île → Jérusalem passent à moins de 1,5 % d'une cible :
- Cité → **Clairvaux** : écart latéral 0,95 km à 197 km (**0,48 %**) ;
- Cité → **Payns** : 1,38 km à 131 km (**1,06 %**) ; centre du village 1,63 km (1,24 %) ;
- Tintagel Island → **Boron** : 4,6 km à 922 km (0,50 %).

Iona, Lindisfarne, le Mont-Saint-Michel et Thorney ne touchent **aucune** cible, avec aucune unité, sur toute la grille de 33 × 1500. Le départ de la Cité est donc le seul productif.

### 3.4 Taux de faux positifs (grille large, départ Cité)

| Unité | Combinaisons valides | Seuil 1 % : une cible | Seuil 1 % : Payns | Seuil 1,5 % : Payns | Seuil 1,5 % : Clairvaux |
|---|---|---|---|---|---|
| pied romain | 7 722 | 16 (0,21 %) | 0 | 14 (0,18 %) | 33 |
| pied anglais | 7 611 | 12 | 0 | 8 | 28 |
| pied du roi | 7 377 | 19 | 0 | 9 | 34 |
| *passus* | 3 457 | 8 | 0 | 6 | 10 |
| coudée romaine | 6 311 | 12 | 0 | 7 | 16 |

Lecture :
- **Tomber près de Payns n'a rien d'exceptionnel** : environ 0,2 % des couples quelconques y arrivent. Clairvaux est 2 à 4 fois plus « attractif », car il est presque sur l'axe.
- Ce qui est remarquable, c'est qu'un nombre **chargé de sens (666)** y mène avec l'unité la plus naturelle. Pour le pied romain, la fenêtre de Payns couvre n ∈ [663,5 ; 668,5], soit environ 5 entiers sur 3 300 possibles (≈ 0,15 %).
- **Le même 666 mène à Clairvaux avec la coudée**, avec un meilleur ajustement : 0,50 % contre 1,06 %. 666² réussit donc deux fois sur 19 unités, et les deux fois dans la vallée Seine/Aube. Cela relativise la force probante : 666 est spectaculaire, mais il n'est pas discriminant entre Payns et Clairvaux. Seuls l'unité et la règle « nouveaux lieux » tranchent.

### 3.5 Contrainte structurelle utile

Pour une unité de l'ordre du pied, il faut (pétales × année)² × 0,3 m < 3 300 km, donc pétales × année ≤ 3 300. Avec 18 pétales, l'année doit être ≤ 183. Avec 5 pétales, ≤ 660. Avec des lieues ou des milles, le produit doit rester ≤ 40 environ.

Conséquence : **Clovis, Arthur, Charlemagne, Guillaume Ier, Hugues de Payns et Godefroy sont mathématiquement impossibles** avec toute unité de marche plausible. Le numéro 1 est forcément un mort de l'Antiquité, du Ier ou IIe siècle. Cela soutient indirectement la famille Tibère, Auguste, Pierre, Jésus.

## 4. Le numéro 1 : objections à Tibère

- **Tibère n'est pas le premier empereur ; c'est Auguste.** Le titre de *princeps* est surtout associé à Auguste. L'argument FAQ06-202 (« un premier ailleurs dans le jeu ») se lit pourtant mieux si E2 (« premier de l'Empire de Rome » = Octave) et le numéro 1 sont des **personnes différentes** : on évite le mot « premier » pour ne pas confondre avec Auguste. C'est compatible avec Tibère, pas une preuve.
- **Luc 3,1 est une construction.** Les livres portent II, III, VI et peut-être I, mais aucune lecture ne force « Luc 3,1 ». « Les eaux du fils » peut aussi évoquer le baptême dans n'importe quel évangile, ou le Tibre, ou Tibériade. FAQ07-291 : les livres n'identifient le numéro 1 qu'« en partie ».
- **Rivaux.**
  - Auguste (14, aucune controverse, « premier » de tout) : 18 × 14 donne 18,8 km, rien. Seul 30 × 14 au *gradus* touche Payns (1,11 %). Le *gradus* est un « pas », ce qui irait contre FAQ05-114 si l'unité de *Ad vitam* est aussi un pas. **Rejeté.**
  - Pierre (« premier pape ») : la controverse 64/67 est exclue par FAQ04-067. **Rejeté.**
  - Jésus (« alpha ») : la date est controversée (30/33). **Rejeté.**
  - Néron (68) : 12 × 68 au pied romain mène à Clairvaux (0,50 %). Mais « numéro 1 » ne colle pas à Néron. **Rejeté.**
- **Bilan.** Tibère reste le meilleur candidat compatible avec 666, mais une partie de sa force vient du résultat lui-même (raisonnement à rebours).

## 5. Unités et île sainte

- **Unités.** Seuls le pied romain (Payns, 1,06 %) et la coudée romaine (Clairvaux, 0,50 %) donnent un lieu avec 666². « Restez simple, vous êtes un pèlerin » (FAQ06-152) et la vidéo (« pas un, pas deux, pas trois, mais cinq… fais un pas ») favorisent le **pied** : un *passus* vaut 5 pieds. Mais la coudée est aussi une unité biblique, pertinente pour un pèlerin vers Jérusalem. La **loxodromie** (cap 124,5°) envoie à 25 km de Payns : exclue, comme le confirment MyMaps et le grand cercle.
- **Île sainte.**
  - Lindisfarne s'appelle littéralement *Holy Island*. C'est le meilleur sens mot à mot, mais elle n'a été identifiée dans aucune énigme précédente (FAQ03-275) et ne donne **aucun** résultat sur toute la grille. **Rejetée.**
  - Iona, le Mont-Saint-Michel, Bardsey et Skellig : aucun résultat pertinent. Skellig → Boron ou Joinville seulement à 1,1–1,3 %, avec des dates controversées.
  - Thorney n'est plus une île (FAQ04-012). Tintagel Island → Boron (Robert de Boron, poète du Graal) donne quatre succès, mais il faut un nom ancien sans « sainteté », des dates hétéroclites, et Boron n'est le lieu de Robert que par conjecture. **Rejetée.**
  - **Seule la Cité produit des résultats.** C'est un vrai argument en sa faveur, mais il dépend d'E6 (Sainte-Chapelle, 30 %).

## 6. Payns contre Clairvaux, et la question des 1 %

**Faiblesses chiffrées de Payns :**
- l'arrivée 48,3936 N, 3,9854 E est dans la **commune de Villacerf**, à environ 150 m de la limite de Payns ;
- l'écart latéral du musée (1,38 km) vaut **1,06 %**, et celui du centre du village 1,24 % : au-dessus du seuil de FAQ02-277 (« plus d'un pour cent est très mauvais signe ») ;
- en distance pure, le contrôle inverse est excellent : Cité → Payns = 131,15 km, soit √ = 666,0 pieds romains. L'erreur est donc **latérale**. Elle pourrait venir d'un tracé MyMaps visé « à la main » vers Jérusalem, ou d'un repère de départ différent. Aucune variante testée (Cité, Sainte-Chapelle, Notre-Dame) ne descend sous 1,06 %.

**Clairvaux** (666² coudées, 0,50 %) : géométriquement meilleur. Bernard rédige l'éloge de la *Militia Templi*, inspire la Règle, et la *Queste del Saint Graal* est cistercienne. Il est exclu ici seulement si Clairvaux est un des 4 C (A3, E6 : Clermont–Cluny–Cîteaux–Clairvaux), car FAQ03-036 exige de nouveaux lieux pour E8. **Si les 4 C d'E6 sont faux, Clairvaux redevient un rival sérieux.** Le texte « humble serviteur » convient d'ailleurs très bien à un moine.

**Autres serviteurs examinés :**
- **Hugues de Champagne** (Troyes) : il a renoncé à son comté pour devenir simple Templier, ce qui est très « humble ». Mais Troyes est à 6,9 km de la droite (4,9 %). Rejeté pour le tracé ; il porterait pourtant aussi le prénom **Hugues**, ce qui préserverait la concaténation.
- **Jacques de Molay** et **André de Montbard** : hors du couloir.

## 7. Hugues de Lincoln = Hugues d'Avalon : vérification historique

- **Établi.** Hugues naît vers 1135-1140 au château d'Avalon, Saint-Maximin (Isère, Grésivaudan), dans la famille d'Avalon. Il devient chartreux à la Grande Chartreuse, prieur de Witham, puis **évêque de Lincoln de 1186 à 1200**. Il reconstruit la cathédrale après le séisme de 1185 (*St Hugh's Choir*) et il est canonisé en 1220. La *Vie métrique* qui nomme les « deux yeux » lui est consacrée.
- **La tour d'Avalon actuelle** (45,4289 N, 6,0310 E, OSM) a été élevée en **1895** par les Chartreux sur les fondations du donjon médiéval, en l'honneur de saint Hugues. Elle mesure 33 m et est inscrite aux monuments historiques en 1992. Le monument visible est donc postérieur au narrateur. Ce n'est pas bloquant si seul le *site* compte.
- **Fait nouveau** : la tour d'Avalon est à **1,15 km du château Bayard** (Pontcharra), le lieu de naissance du narrateur retenu en A1. Cette coïncidence est forte et indépendante de la chaîne 666. Elle rend très probable que **Lincoln → Hugues → Avalon** soit voulu. Elle confirme le prénom **Hugues** du serviteur, mais pas spécifiquement Payns : Hugues de Champagne conviendrait aussi.
- **Réserves.**
  - FAQ07-019 parle d'« une chose à identifier » dans Ultima cena **et** une dans l'enluminure 12. Or la tour vient aussi du *texte*. Si Lincoln est l'élément de l'enluminure, l'élément du texte doit être « Hugues » : c'est cohérent, mais non démontré.
  - L'alignement Lincoln – Payns – tour d'Avalon vaut 1,02 % pour le musée et 1,15 % pour l'arrivée. FAQ07-028 dit « pas intentionnel », donc cela ne prouve rien.
  - FAQ 8 : « la tour d'Ultima cena est-elle une étape de l'ultime traversée ? — Non ». C'est compatible.

## 8. Faiblesses de la solution actuelle, par gravité

1. **Écart latéral de 1,06 % pour Payns**, au-dessus du seuil auteur, avec une arrivée hors de la commune de Payns.
2. **Le même 666² mène à Clairvaux à 0,50 %** avec la coudée. L'exclusion de Clairvaux dépend des 4 C d'E6, eux-mêmes peu sûrs.
3. **18 pétales non démontré** : décompte compatible avec la photo, mais choisi à rebours ; d'autres lectures (12, 36) sont visuellement défendables.
4. **Dépendance à E6** : la fleur « déjà rencontrée » et l'île sainte supposent toutes deux la Sainte-Chapelle (E6 noté 30 %).
5. **Tibère n'est « numéro 1 » qu'indirectement** (premier nommé en Luc 3,1, *princeps*). Le titre de premier revient plutôt à Auguste.
6. **Great Tom (1610) est anachronique** comme lecture de la cloche (FAQ02-224).
7. **La tour de l'enluminure est ronde**, alors que la tour de Lincoln est carrée.

## 9. Points forts qui survivent

- **Lincoln** : unicité des deux « Eyes » nommés, record de 1311 à 1548, flèche tombée.
- **666 = 18 × 37** et « deux monstres », soit 666² : la seule combinaison sémantiquement chargée qui touche un lieu templier.
- **Seule l'île de la Cité produit des succès** dans toute la grille.
- **Lincoln → saint Hugues → Avalon**, à 1,15 km du château Bayard : convergence indépendante qui confirme le prénom Hugues et la zone finale.
- **Indice vidéo** : « Va, pauvre chevalier », « cinq jours et cinq nuits » (131 km ≈ 5 × 26 km ; Clairvaux, à 197 km, ferait 7 à 8 jours, un argument contre lui).

## 10. Vérifications recommandées

1. Compter les compartiments de la rose sur un relevé du Corpus Vitrearum ou un plan de remplage. Ce qui compte, c'est la règle de décompte, plus que la photo.
2. Tester le départ et l'arrivée exacts que l'auteur aurait cliqués dans MyMaps : un tracé « Cité → Jérusalem » avec la mesure MyMaps, puis un point à 131,16 km. L'écart de 1,06 % est-il un artefact ?
3. Reconsolider les 4 C d'E6. Si Clairvaux n'en fait pas partie, il faut rouvrir l'alternative Clairvaux/coudée.
4. Chercher une autre lecture de la cloche de l'enluminure 12, compatible avec un narrateur d'avant 1548.
