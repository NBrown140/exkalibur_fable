# A2 — Lux in tenebris (codes, royaume) et Consummatum est (angle, symbole, pierres)

*Travail du 14 octobre 2026. Sources : textes et photos du projet, FAQ 1 à 7 (`faq_1_a_7_transcription.txt`), web (sources en fin de document). Aucun fichier des dossiers `exkalibur` ou `exkalibur_astra` n'a été consulté.*

Scripts reproductibles (dans `solutions/travail/scripts/`) :

| Script | Rôle | Commande |
| --- | --- | --- |
| `a2_lux_decode.py` | Décodage des deux codes de Lux, avec variantes | `python3 a2_lux_decode.py` |
| `a2_geo.py` | Géodésie du royaume Carnac–Stonehenge, azimuts des sièges de Winchester, point d'arrivée d'E11 | `python3 a2_geo.py` ou `python3 a2_geo.py LAT LON DIST_OMNIA_KM` |
| `a2_table_mesure.py` | Mesure des secteurs peints de la vraie table (photo Wikimedia) | `python3 -I a2_table_mesure.py <dossier_temp>` |

## Synthèse

| Point | Résultat | Confiance |
| --- | --- | ---: |
| Code 1 de Lux | **STANENGES**, avec Galahallt = 1 et le sens horaire depuis le roi, sans compter les espaces | 97 % |
| Code 2 de Lux | **CARNAC**, avec les décimales de π (`x` = produit, `&` = concaténation, C donné en clair) | 95 % |
| Royaume | Ligne géodésique Carnac (Ménec) → Stonehenge, **prolongée** au-delà des deux sites (409,1 km, azimut 12,42°) ; alternative : cercle de diamètre Carnac–Stonehenge | 40 % (ligne) / 30 % (cercle) |
| Symbole « 1F' » | **ΙϜʹ = 16** en numération grecque (iota 10 + digamma 6 + keraia). « Très parfaitement » renvoie à Vitruve, pour qui 6 + 10 font « le nombre le plus parfait, seize » | 55 % |
| Dernier chevalier | **Mordrede**, n° 24 de la table de Winchester, assis à la gauche du roi pour le spectateur | 40 % (alternatives au § B1) |
| Angle | Mordrede : **345,6°** sur une table théorique à 25 secteurs égaux, ou **339,2°** au centre du siège sur la table réelle (bords 332,3°–346,2°). Le roi est au nord et l'on compte dans le sens horaire | 30 % sur la valeur exacte |
| « ? » de l'enluminure 11 | **7** (rose de la carte : I N, III E, V S, VII O). Donne 1 + 3 + 5 + 7 = **16**, recoupement avec ΙϜʹ | 35 % |
| Croix aux 4 R | **Croix PATERNOSTER** (anagramme du carré SATOR de l'enluminure 3) : la position des 4 R correspond exactement | 70 % |
| Obole | Charon et la traversée vers le « royaume des morts ». Le dragon blanc à trois têtes sur le rivage et le chien **Cabal** dans la marge d'E11 évoquent Cerbère | 60 % sur le sens ; aucun lieu |

---

## MISSION A — Lux in tenebris

### A1. Premier code : `6.4 - 2.9 - 1.2 - 5.4 - 23.7 - 14.9 - 1.1 - 24.6 - 9.7`

**Table de Winchester : ordre et sens vérifiés sur photo.** J'ai téléchargé la photo Wikimedia Commons *Winchester Round Table 2014-09-02.jpg* (3840 px) et l'ai lue en recadrage. Le roi (« kyng arthur ») est en haut. **« S galahallt » est immédiatement à sa droite pour le spectateur, et « S mordrede » à sa gauche.** Les noms se suivent dans le sens horaire tel qu'on regarde la table, de Galahallt (1) à Mordrede (24). Une table accrochée montre son plateau comme si on le voyait d'en haut : le sens horaire du mur est donc aussi celui d'une carte orientée au nord.

Graphies peintes (Wikipedia, vérifiées sur photo) : galahallt, launcelot deulake, gauen, pcyvale (abréviation de *percyvale*), lyonell, trystram delyens, garethe, bedwere, blubrys, lacotemale tayle, lucane, plomyd, lamorak, bors de ganys, safer, pelleus, kay, ectorde marys, dagonet, degore, brumear, lybyus dysconyus (Wikipedia : « dyscovy »), alynore, mordrede.

| Code | Chevalier | Lettre |
| --- | --- | --- |
| 6.4 | trystram delyens | **S** |
| 2.9 | launcelot deulake | **T** |
| 1.2 | galahallt | **A** |
| 5.4 | lyonell | **N** |
| 23.7 | alynore | **E** |
| 14.9 | bors de ganys (espaces ignorés) | **N** |
| 1.1 | galahallt | **G** |
| 24.6 | mordrede | **E** |
| 9.7 | blubrys | **S** |

Le résultat est **STANENGES**, nom de Stonehenge chez Henri de Huntingdon (*Historia Anglorum*, vers 1130 : l'une des quatre merveilles de Bretagne).

Variantes testées par `a2_lux_decode.py` :
- en comptant les espaces : STANE**G**GES (14.9 tombe sur le G de « ganys ») ; les espaces sont donc ignorés ;
- en sens antihoraire depuis Galaad : `o_am__ge_` ;
- en partant de Mordred : `o_ool_mas` ;
- avec Arthur = 1 : `ntrcd_are`. Tout cela est du bruit ;
- seule la graphie de Lancelot compte : « launcelot » donne T à la 9e lettre, « lancelot deulake » donnerait D. Il faut la graphie de Winchester, ce qui confirme que la table est la bonne source ;
- les autres variantes d'orthographe (pcyvale/percyvale, plomyd/plomyde, dysconyus/dyscovy) ne touchent aucune lettre utilisée.

Le portrait marqué « galaad » dans la marge confirme le point de départ (Galaad = 1). Le texte dit « Ils étaient 24 » (sans le roi) et « le roi, dernier arrivé » ; FAQ07-175 : le roi entre et se présente en dernier.

### A2. Second code : `9 - 1 - 7x9 - 1&2 - 3 - C`

Indices du texte : « parfaitement ronde, à la décimale près » renvoie à π, et « ηὕρηκα! » à Archimède. Chaque nombre est le **rang d'une décimale de π** (après la virgule : d1 = 1, d2 = 4, d3 = 1, d4 = 5, d5 = 9, d6 = 2, d7 = 6, d8 = 5, d9 = 3) :

| Terme | Calcul | Valeur | Lettre |
| --- | --- | ---: | --- |
| 9 | d9 | 3 | C |
| 1 | d1 | 1 | A |
| 7x9 | d7 × d9 = 6 × 3 | 18 | R |
| 1&2 | d1 & d2 = « 14 » | 14 | N |
| 3 | d3 | 1 | A |
| C | en clair (« coup de pouce », FAQ06-121) | — | C |

Le résultat est **CARNAC**. Contre-tests :
- lire `7x9` comme la 63e décimale donne 2, soit B ;
- compter le « 3 » initial comme 1er chiffre donne `ECJ?DC` ;
- utiliser la table de Winchester est impossible, faute d'indice de lettre.

Le C final, non codé, vérifie le résultat (CARNA**C**). FAQ03-104 confirme que les chiffres servent dans cette énigme. FAQ03-263 met en garde contre une réponse devinée sans décodage : la méthode ci-dessus évite ce piège.

L'enluminure 10 mélange des alignements de menhirs (Carnac) et des trilithes (Stonehenge), ce qui va dans le même sens.

### A3. Le royaume « de l'Armorique à la Bretagne, sur ces pierres »

Contraintes :
- FAQ06-219 : le royaume est **plus vaste** que les pierres dressées ;
- FAQ03-104 : les chiffres servent ici ;
- Noli me tangere : « la croisée des chemins, **entre la garde et le royaume** ». FAQ05-160 (« faut-il que la garde et le royaume se touchent ? ») reçoit un NRP.

Le royaume doit donc être une figure géométrique qui puisse **croiser la garde** (ligne d'E7), et qui dépasse les deux sites.

Mesures WGS84 (`a2_geo.py`). Carnac-Ménec 47.593, −3.084 et Stonehenge 51.17886, −1.82622 :

| Point Carnac retenu | Distance | Azimut au départ | Milieu |
| --- | ---: | ---: | --- |
| Ménec (cromlech ouest, valeur du brief) | **409,1 km** | **12,42°** | **49.38792, −2.47800** |
| Kermario | 408,6 km | 12,29° | 49.38903, −2.47058 |
| Kerlescan | 408,0 km | 12,22° | 49.39135, −2.46552 |
| Carnac bourg | 410,0 km | 12,33° | 49.38330, −2.47495 |

Le choix du point de Carnac déplace la ligne d'au plus 1 km environ. Le milieu tombe en Manche, entre Guernesey (8,6 km) et Sercq (9,7 km). Il ne peut pas être une cache (FAQ04-004), mais rien n'interdit qu'il serve de point de construction.

Hypothèses, de la plus probable à la moins probable :
1. **R1 — ligne géodésique Carnac → Stonehenge, prolongée** des deux côtés (≈ 40 %). C'est un « chemin » au sens strict, ce qui donne une « croisée des chemins » nette avec la garde. « Plus vaste » s'explique par le prolongement au-delà des pierres. Points de contrôle :
   - côté Armorique : −100 km = 46.7142, −3.3653 ; −200 km = 45.8346, −3.6377 ; −300 km = 44.9543, −3.9016 ;
   - au-delà de Stonehenge : +100 km = 52.0528, −1.4889 ; +200 km = 52.9256, −1.1383 ; +300 km = 53.7972, −0.7732.
2. **R2 — cercle de diamètre Carnac–Stonehenge** (≈ 30 %). Centre 49.3879, −2.4780 et rayon 204,6 km. Cela fait écho à la table « parfaitement ronde ». Une ligne coupe ce cercle en deux points, d'où peut-être la question sur le contact.
3. **R3 — cercle centré sur Stonehenge passant par Carnac** (rayon 409,1 km), ou l'inverse (≈ 20 %).
4. Autre lecture (≈ 10 %).

On choisira entre R1 et R2 en croisant avec la garde d'E7 : seule l'intersection qui tombe sur un lieu pertinent à l'est de l'avant-dernier C compte. Cela relève de l'agent E7/E9.

---

## MISSION B — Consummatum est

### B0. Rappel des contraintes de la FAQ

**Angle et table :**
- FAQ05-108 : c'est la même Table ronde que dans Lux, donc Winchester ;
- FAQ04-059 : il s'agit d'un angle par rapport à un cercle ;
- FAQ07-128 : il donne une direction ;
- FAQ05-083 : l'angle est toujours le même ;
- FAQ07-267 : il est « quasiment parfait » ;
- FAQ06-088 : on ne le trouve pas dans une énigme précédente ;
- FAQ07-141 : l'auteur conseille de calquer un rapporteur sur une impression de MyMaps.

**Identité du dernier chevalier :**
- FAQ07-071 : un jeu de cartes aide à l'identifier, « et même vice-versa » ;
- FAQ07-100 : il faut regarder les ancêtres des cartes françaises ;
- FAQ06-257 : pas les enseignes d'autres pays ;
- FAQ07-106 : les versions d'époque des noms sont plus utiles ;
- FAQ07-050 et 07-170 : plusieurs façons de le trouver, dont une crypto ;
- FAQ07-062 : il n'est pas dans l'enluminure 2 ;
- FAQ04-021 (« a-t-il fait partie de la Table ronde ? ») et FAQ05-123 (historique ou fictif ?) : pas de réponse ;
- FAQ07-222 : on peut se demander si le narrateur a été considéré comme le dernier chevalier ; « excellente question à se poser » ;
- FAQ07-256 : on peut « dépasser le lieu du dernier chevalier », mais « très finement ».

**Rôle de l'enluminure 11 :**
- FAQ07-086 : elle confirme la **zone** de l'angle, puis précise le **rayon** dans cette zone.

**La phrase « très parfaitement » :**
- FAQ07-031, 07-231 et 07-279 : elle invite à une opération mathématique et équivaut à « très exactement ».

### B1. Qui est le dernier chevalier ?

**Fait mesuré : la vraie table n'a pas 25 secteurs égaux.** Mesure par `a2_table_mesure.py` sur la photo de face, ellipse aplatie à 0,95 pour la perspective :
- les 23 secteurs visibles (de Galahallt à Alynore) font **13,90° chacun** (13,83° à un autre rayon), soit 360/26 ;
- l'arc caché sous le panneau royal mesure 40–42° : le secteur de Mordred (≈ 13,9°) plus la place du roi (≈ 26,5°, deux divisions) ;
- la table est symétrique de part et d'autre du roi (Galahallt commence à +12,8°/+14,4°, Mordred finit à ≈ −13,7°).

Il y a donc deux modèles :
- **table théorique**, 25 secteurs de 14,4° : siège n à n × 14,4° ;
- **table réelle**, 26 divisions de 13,846°, le roi en occupant deux : siège n de 13,846·n à 13,846·(n+1).

Cette différence explique sans doute que l'angle ne soit que « quasiment parfait » et que l'enluminure doive « repréciser le rayon ».

| Candidat | Arguments | Azimut théorique (25 × 14,4°) | Azimut réel (centre ; bords) | Confiance |
| --- | --- | ---: | --- | ---: |
| **Mordrede (n° 24)** | Dernier numéro de l'ordre utilisé dans Lux (24.6 est dans le code) ; FAQ03-318 évoque un ordre préférentiel. C'est lui qui met fin à la Table ronde : « La Table Ronde n'est plus ». Il est assis à côté du roi, comme Judas à la Cène (Ultima cena ; chez Robert de Boron, la place vide de la table du Graal est celle de Judas). Lien avec les cartes « d'époque » : avant ~1600, le valet de trèfle des portraits de Paris et de Rouen s'appelait **Judas (Maccabée)** ; Lancelot ne l'a remplacé que plus tard (IPCS, wopc). Cela rejoint le traître de Noli me tangere (« le prix de la trahison ») | **345,6°** | **339,2°** ; [332,3° ; 346,2°] | 40 % |
| Launcelot (n° 2) | Valet de trèfle du portrait moderne. La pierre ♣ + C de l'enluminure 11 est dans l'octant NNE, comme son siège | 28,8° | 34,6° ; [27,7 ; 41,5] | 15 % |
| Épithète historique (Bayard, Maximilien Ier « der letzte Ritter ») | FAQ07-222 (narrateur = dernier chevalier ?) et FAQ07-256 (« lieu » du dernier chevalier). L'angle serait alors l'azimut Montsalvage → lieu du personnage, calé sur un rayon de la table. Il existe un valet de trèfle à l'effigie de Bayard (éd. Veuve Magnin, non daté), mais c'est tardif | — | — | 15 % |
| Ectorde marys (n° 18) | Valet de carreau « Hector » (parfois Hector des Mares) ; chez Malory, il prononce l'éloge final de Lancelot puis meurt en Terre sainte **un Vendredi saint** (Consummatum est) | 259,2° | 256,2° | 10 % |
| Bedwere (n° 8) | Dernier survivant de Camlann chez Malory, qui rend Excalibur au lac | 115,2° | 117,7° | 10 % |
| Blubrys (n° 9) | Dernier chevalier du code de Lux (9.7) ; mort lui aussi un Vendredi saint chez Malory | 129,6° | 131,5° | 5 % |
| Autre | — | — | — | 5 % |

**Valeur proposée pour l'angle : Mordrede.** On place la table avec le roi au **nord** et le centre sur Montsalvage (FAQ07-031 : l'opération se fait au centre du cercle), puis on suit le rayon du siège de Mordred vers le **NNO**.
- Valeur principale : **345,6°** (secteurs égaux, valeur « parfaite »).
- Valeur concurrente : **339,2°** (centre réel du siège), dans le secteur réel 332,3°–346,2°.

L'écart de 6,4° compte : à 100 km, il représente ≈ 11 km. Il faut donc trancher par l'enluminure 11 (§ B3) ou par la cohérence de l'arrivée (un chemin de rempart).

Si la table était lue en miroir, on obtiendrait 14,4° (théorique) ou 20,8° (réel) au NNE. Je déconseille cette lecture : une table accrochée se voit du dessus.

Pour calculer l'arrivée une fois Montsalvage et la distance d'Omnia connus : `python3 a2_geo.py LAT LON DIST_OMNIA_KM`. Le script applique ×16 et sort les huit variantes d'azimut.

### B2. Le symbole « 1F' fois très parfaitement »

Le recadrage (`crops/e11_symbol.jpg`) montre un trait vertical sans point (ı), puis un F, puis une petite apostrophe en haut à droite. Le trait oblique au-dessus vient du z de « horizon ». FAQ05-120 (« est-ce bien un 1 ? ») reçoit un NRP, et FAQ06-199 laisse le symbole au joueur : ce n'est donc pas un simple « 1 ».

**Lecture proposée : nombre grec ΙϜʹ = 16.**
- Ι (iota) = 10. Ϝ (**digamma**, qui a exactement la forme d'un F) = 6 en numération alphabétique grecque. Le **ʹ (keraia)** est le signe placé en haut à droite pour marquer un nombre grec, d'où l'apostrophe.
- Lux se termine déjà en grec (« ηὕρηκα! »).
- « Très parfaitement » renvoie à **Vitruve, *De architectura* III, 1, 8** : 6 (nombre parfait des mathématiciens) et 10 (nombre parfait des Anciens et de Platon) ont été réunis pour faire « le nombre le plus parfait, seize » (trad. Morgan : *the most perfect number, sixteen* ; le latin, cité de mémoire et non vérifié, emploierait *perfectissimum*). « Très parfait » est le superlatif. L'opération demandée (FAQ07-279) est l'addition 10 + 6.
- Deux recoupements : 16 = 4² est un carré parfait, et 16 = 1 + 3 + 5 + 7 si le « ? » de l'enluminure 11 vaut 7 (§ B3).

**Résultat : distance E11 = 16 × distance d'Omnia vincit amor**, à vol d'oiseau, en ligne droite depuis Montsalvage (FAQ05-112, 03-309). Confiance 55 %.

Alternatives :
- 1,6 ou φ ≈ 1,618 (« divine proportion », Pacioli 1509 ; F est la 6e lettre) : 15 % ;
- 0x1F = 31 en hexadécimal : 10 % ;
- I devant F en chiffres romains médiévaux (F = 40), soit 39 ou 41 : 5 % ;
- autre : 15 %.

### B3. Les pierres de l'enluminure 11

**Relevé (recadrages `crops/a_*.jpg`).** Une croix de pierres plates, en perspective : bras haut vers la colline aux trois croix, bras gauche, bras droit descendant vers la droite, bras bas descendant vers la gauche. Autour, **8 pierres isolées, deux par quadrant**, ce qui correspond à FAQ07-127. Dans chaque quadrant, une pierre porte un **chiffre** et l'autre une **enseigne** :

| Quadrant (image) | Pierre à chiffre | Pierre à enseigne |
| --- | --- | --- |
| Haut-gauche (au-delà de la rivière) | **3** (pierre violette sous le château) | **♥ + D** (rocher doré sous le dragon) |
| Haut-droit | **?** (pierre grise près de la signature ; un signe sombre à peine lisible sur notre photo, FAQ03-016 parle d'un « ? » noir) | **♣ + C** (rocher orangé « à visage », FAQ03-137) |
| Bas-droit | **1** (pierre orange) | **♦** (pierre blanche) |
| Bas-gauche | **5** (pierre orange) | **♠** (pierre blanche) |

Dans le sens horaire depuis le bras haut, on lit : ♣C, ?, [bras droit], 1, ♦, [bras bas], ♠, 5, [bras gauche], 3, ♥D. **Les enseignes encadrent le bras vertical**, les chiffres encadrent les bras horizontaux.

**(a) La croix aux 4 R est une croix PATERNOSTER** (70 %). Le centre est N. Sur deux bras, le R touche le centre (R-E-T-A-P, bras haut et gauche) ; sur les deux autres, il est au bout du 5e pavé (O-S-T-E-R, bras droit et bas). C'est exactement ce que montre l'image : R adjacent au centre en haut et à gauche, R en 5e position à droite et en bas. Réserve : le bras haut ne montre que 4 pavés nets, mais FAQ07-011 dit qu'il n'est pas nécessaire de tout compléter.

C'est l'anagramme chrétienne du carré SATOR de l'enluminure 3 (FAQ07-098 ne confirme ni n'infirme). Selon FAQ07-035, elle sert à autre chose que les pierres numérotées. Piste à transmettre à l'agent E12 : un « chemin » en croix sous trois croix (Golgotha), dans l'énigme qui porte la 6e parole du Christ, évoque un **chemin de croix**. La 11e station (crucifixion, bois) cadrerait avec « sur la onzième on peut se prendre une écharde » (FAQ07-068) ; il y a bien un 13e élément (FAQ06-133) ; FAQ07-239 dit que l'enluminure 11 aide en partie à placer les 3e et 11e. Hypothèse non vérifiée.

**(b) Le « ? » vaut un nombre (FAQ05-163)** : on le complète en s'orientant (FAQ05-091), les trois chiffres « aiguillent » vers lui (FAQ06-100), et l'auteur ajoute « je vous laisse compter » (FAQ07-294).

Proposition : sur la rose des vents de la carte générale, les directions sont des chiffres romains (I N caché par la main, III E, V S, VII O). Les trois chiffres visibles 1, 3, 5 sont trois points cardinaux ; le quatrième est **VII, donc « ? » = 7**. Le mot « aiguiller » fait penser à l'aiguille de la boussole, et la suite 1, 3, 5, 7 est celle des impairs. **1 + 3 + 5 + 7 = 16**, ce qui recoupe ΙϜʹ = 16 (§ B2) : c'est peut-être là que l'enluminure « permet d'aller plus loin » (FAQ05-007). Confiance 35 %.

Réserve : la position des pierres dans l'image ne forme pas une rose cohérente (1 et 3 sont presque opposés). L'« orientation » serait donc la lecture de la rose, pas la géométrie du dessin.

Alternatives :
- en lisant dans le sens antihoraire depuis le bas-droit (1, ?, 3, 5), Fibonacci donne ? = 2 ;
- ? = 9 (1 + 3 + 5) ;
- ? = 135 ou 531 en concaténant.

**(c) Enseignes, cartes et angle (spéculatif, 25 %).**
- FAQ06-058 : la place des enseignes est significative.
- Seules les deux pierres **du fond, de part et d'autre du bras « nord »**, portent une lettre : ♥ **D** à gauche, ♣ **C** à droite.
- Sur la table, la gauche du roi pour le spectateur (NNO) est le siège de **Mordrede**, et sa droite (NNE) celui de Galahallt et Launcelot.
- La pierre ♥D est dans l'octant 315–360°, qui contient Mordrede (345,6° ou 339,2°). La pierre ♣C est dans l'octant 0–45°, qui contient Galahallt et Launcelot (valet de trèfle moderne). Ce serait le « confirmer la zone » de FAQ07-086.

D et C pourraient se lire « **D**ernier / **C**hevalier », ou « Dame » (Judith au portrait de Paris, Rachel à Rouen) et « Charles » (roi de trèfle à Rouen). Je n'ai pas de lecture univoque.

Avant de choisir la zone, il faut **comparer les noms d'époque** (tableau IPCS ci-dessous) avec les enseignes. FAQ05-101 rappelle aussi « n'oubliez pas l'épée » : la croix de pierres a la forme d'une épée plantée, et l'épée d'In principio est orientée lame au nord.

Noms d'époque (IPCS) :

| | Cœur | Pique | Carreau | Trèfle |
| --- | --- | --- | --- | --- |
| Paris, R / D / V | Charles / Judith / La Hire | David / Pallas / Ogier | César / Rachel / Hector | Alexandre / Argine / **Judas Maccabée** (Lancelot plus tard) |
| Rouen, R / D / V | Alexandre / Rachel / La Hire | David / Pallas / Hector | César / Argine / Ogier | Charles / Judith / **Judas Maccabée** |

**(d) L'obole.** Le sens mythologique (FAQ07-099) est l'obole due à **Charon** pour traverser le fleuve des morts (FAQ05-087 : « l'enfer, ou le royaume des morts ? »). Dans l'enluminure 11, un monstre blanc à **trois têtes** garde un rivage, avec un château sombre au-delà ; le portrait de la marge du texte d'E11 est le chien d'Arthur, **« Cabal »**. Les deux évoquent Cerbère.

L'« ultime traversée » de la barque (Montsalvage → arrivée) franchit donc symboliquement l'eau vers l'Autre Monde (Avalon, cf. E12 « aux portes d'Avalon »). Cela ne donne pas de coordonnée, mais l'arrivée (un chemin de rempart) est probablement au-delà d'une eau. L'obole ne modifie pas la distance (FAQ05-127).

---

## Ce qui reste à faire

1. **Angle :** trancher entre 345,6° et 339,2° (et vérifier Mordrede) en testant l'arrivée sur un chemin de rempart. Il faut d'abord Montsalvage (énigme 11) et la distance d'Omnia (énigme 10).
2. **Cartes :** vérifier sur un jeu de 1500–1550 conservé (Guyon Guymier vers 1510, Musée français de la carte à jouer) les noms des valets ♣ et ♦, et chercher une lecture univoque de D et C.
3. **Royaume :** intersecter R1 et R2 avec la garde d'E7 et retenir celle qui donne une croisée exploitable à l'est.
4. **« ? » :** relire la pierre grise sur l'original papier (le signe est presque invisible sur notre photo).

## Sources web

- [Winchester Round Table — Wikipedia](https://en.wikipedia.org/wiki/Winchester_Round_Table) (liste des 24 noms)
- [Photo Commons : Winchester Round Table 2014-09-02.jpg](https://commons.wikimedia.org/wiki/File:Winchester_Round_Table_2014-09-02.jpg) (lecture de l'ordre, mesure des secteurs)
- [IPCS — Who do the kings, queens and jacks represent?](https://i-p-c-s.org/faq/tmfaq.php) (noms Paris/Rouen)
- [wopc — Hector de Trois](https://www.wopc.co.uk/france/hector-de-trois) (valet de trèfle = Judas Maccabée avant 1600)
- [Larousse — cartes à jouer](https://www.larousse.fr/encyclopedie/divers/cartes_%C3%A0_jouer/31096) ; [dCode — cartes à jouer](https://www.dcode.fr/cartes-a-jouer)
- [Vitruve III.1.8, trad. Morgan (lexundria)](https://lexundria.com/vitr/3.1.8/mg)
- [Bibliothèque de Grenoble — focus sur Bayard](https://syracuse-test.bm-grenoble.fr/PATRIMOINE/focus-sur-bayard.aspx) (valet de trèfle Bayard)
