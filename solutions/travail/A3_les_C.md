# A3 — Les « C » (Libera nos a malo, Noli me tangere), lieu très Sainte, LAC et les 9 chevaliers

Établi le 14 octobre 2026. Sources utilisées : `BRIEF_contexte.md`, `liste_12_indices_excalibur.md` (sections 02, 06, 09), FAQ 1 à 7, photos des enluminures 07 et 02, et quelques recherches web pour les faits historiques et les coordonnées. Aucun fichier des dossiers `exkalibur` ou `exkalibur_astra` n'a été lu.
Calculs : distances géodésiques WGS84 (geographiclib), intersections de grands cercles, scripts dans le scratchpad (`a3/*.py`, voir l'annexe).

---

## 0. Résultat en une phrase

**Les 4 C sont Clermont → Cluny → Cîteaux → Clairvaux.** Reliés dans cet ordre, ils totalisent **341,43 km**. La distance de la Tour de Londres à la Sainte-Chapelle vaut **341,95 km** (écart −0,15 %), et Battle n'est qu'à **0,39 km** de cette droite. Le lieu très Sainte est la **Sainte-Chapelle**.
Dans Noli me tangere, la croisée des chemins est l'intersection de la nouvelle garde (Sainte-Chapelle → motte de Rennes → Paimpont → Lorient) et du royaume (Carnac–Stonehenge). Elle se trouve au point **47,832 N, −2,997 E**, à 1,7 km de Camors (Morbihan). De là, 341,4 km plein est mènent à **Cravant (Loiret), 47,829 N, 1,574 E**, à 0,2–1,4 km près selon les variantes. Cravant est le candidat géométrique pour l'avant-dernier C. Sa signification reste à confirmer.

---

## 1. Observations nouvelles sur l'enluminure 07 (corrections du catalogue)

1. **Le mot sur le toit n'est pas « PAX » : c'est de l'hébreu, אמן = « AMEN »**. On le voit nettement sur un recadrage ×2 : alef, mem, nun final, à lire de droite à gauche. « Libera nos a malo. Amen » est la fin du Pater Noster, ce qui fait écho au titre de l'énigme et à « Commencera le Père… les cieux ».
2. **Le bâtiment aux trois clochers est Cluny.** On reconnaît la silhouette actuelle de l'abbaye : la tour des Fromages (carrée, petit toit pyramidal, à gauche), le clocher de l'Eau-Bénite (au centre, baies en arcades, flèche) et le clocher de l'Horloge (à droite, petit). La FAQ03-272 indique que leur position aurait pu être autre, mais pas leur présence.
3. **Le prélat à mitre « MXCV » porte des clés à la ceinture** : ce sont les clés de saint Pierre, donc il s'agit du pape. MXCV = 1095 désigne **Urbain II**, ancien prieur de Cluny. Le 25 octobre 1095, il consacre le maître-autel de Cluny III. Du 18 au 27/28 novembre 1095, il tient le **concile de Clermont** et y prêche la première croisade ([Universalis](https://www.universalis.fr/encyclopedie/abbayes-de-cluny-reperes-chronologiques/), [areq.net 1095](https://areq.net/lang/fr/1095.html), [Britannica](https://www.Britannica.Com/biography/Urban-II)).
4. Les **quatre cloches autour de la Vierge sont reliées une à une par un pointillé**. C'est l'illustration littérale de « relie-les une à une » : quatre cloches pour quatre C.
5. **Comptage sur le plateau** (jeu du moulin, 24 intersections) :
   - 7 pions rouges et 7 pions bleus sont posés ;
   - il reste **10 intersections vides**, ce qui correspond au « 10 » central ;
   - un rouge « S/5 » et un bleu « T » sont hors du plateau.

   Détail des positions :
   - Carré extérieur : coin haut-gauche = bleu (oiseau) ; milieu haut = rouge ; coin haut-droit = bleu (garde d'épée à pommeau étoilé) ; milieux droit et gauche, coin bas-droit = vides ; milieu bas = rouge ; coin bas-gauche = rouge.
   - Carré médian : coin haut-gauche = bleu (homme debout) ; milieu haut = bleu ; coin haut-droit = vide ; milieu droit = bleu ; coin bas-droit = bleu ; milieu bas, coin bas-gauche et milieu gauche = rouges.
   - Carré intérieur : coin haut-droit = bleu ; milieu droit = rouge ; tout le reste est vide.
6. « Preux contre dieux » sur un jeu du moulin, c'est le **Nine Men's Morris** : neuf pions par camp, comme les **Neuf Preux** de l'enluminure 02. Chaque camp montre 8 pions (7 posés + 1 hors du plateau).

---

## 2. Les 4 C — résolution proposée

| Ordre | C | Rôle (croisade / « pauvres chevaliers ») | Coordonnées utilisées |
|---|---|---|---|
| 1 | **Clermont** (cathédrale ; le concile se tint en ville) | « Commencera le Père » : le Saint-Père y lance la croisade, « le Sépulcre court un grand danger » (nov. 1095) | 45,7787 N, 3,0866 E |
| 2 | **Cluny** (abbatiale) | Abbaye d'Urbain II, consacrée par lui en oct. 1095 ; dessinée sur l'enluminure | 46,4343 N, 4,6589 E |
| 3 | **Cîteaux** (abbaye) | Fondée en 1098, sous Urbain II ; ordre de saint Bernard | 47,1285 N, 5,0939 E |
| 4 | **Clairvaux** (abbaye, aujourd'hui en partie prison) | Saint Bernard, règle des « pauvres chevaliers du Christ » (Templiers, Troyes 1129), prédication de la 2ᵉ croisade | 48,1483 N, 4,7885 E |

Les coordonnées de Cîteaux et de Clairvaux ont été vérifiées : [Wikipedia Clairvaux Abbey](https://en.wikipedia.org/wiki/Clairvaux_Abbey), [techno-science Cîteaux](https://www.techno-science.net/fr/definitions/abbaye-de-citeaux).

**Segments :**

| Segment | Distance |
|---|---|
| Clermont → Cluny | 141,73 km |
| Cluny → Cîteaux | 84,02 km |
| Cîteaux → Clairvaux | 115,68 km |
| **Total** | **341,43 km** |

Si l'on prend Notre-Dame-du-Port ou la place Delille (Champ-Herm) pour Clermont, le total passe à 341,06 ou 340,95 km.

**L'ordre est évident (FAQ03-101) et sans aller-retour (FAQ03-279).** Le parcours remonte du sud vers le nord. Il suit aussi la chronologie : 1095, puis 1098, puis 1115. L'ordre Cluny → Clermont → … ferait 472 km avec un aller-retour, ce qui est exclu.

**Pourquoi c'est la bonne lecture :**

1. **La coïncidence métrique est forte.** Tour de Londres → Sainte-Chapelle = 341,95 km, contre 341,43 km pour la chaîne : écart de **0,15 %**, alors que la tolérance de l'auteur est inférieure à 1 %. Le point situé à 341,43 km de la Tour, dans l'azimut de Battle (148,99°), tombe à **1,8 km de la Sainte-Chapelle** (48,8518 N, 2,3206 E). C'est exactement la phrase « Depuis la tour-Krak, en passant par le champ de bataille, parcours la même distance ».
2. **Aucun autre quartet testé ne donne ce total.** J'ai cherché toutes les permutations de 4 C parmi 12 candidats : Clermont, Cluny, Cîteaux, Clairvaux, Grande Chartreuse, Chartres, Conques, Chinon, Canterbury, Caen, Carcassonne, Le Puy. Une seule chaîne tombe à moins de 1 % de 341,95 km : Clermont–Cluny–Cîteaux–Clairvaux.
3. **Le texte et l'image concordent** :
   - croisade : « Sépulcre », « porter la guerre très loin » ;
   - Templiers : « pauvres chevaliers », Clairvaux ;
   - pape, mitre 1095 et clés : « Commencera le Père », Clermont ;
   - Cluny est dessiné ;
   - les 4 cloches sont reliées.
4. **Les FAQ concordent** :
   - FAQ03-099 : le lieu très Sainte n'est pas un C, et en effet la Sainte-Chapelle n'en est pas un ;
   - FAQ03-092 : les 4 C sont à identifier dans cette énigme ;
   - FAQ07-280 « vous pouvez sûrement boire à chaque fois » : lecture plausible par le vignoble ou les abbayes — côtes d'Auvergne, Mâconnais (Cluny), clos de Vougeot des moines de Cîteaux, champagne de l'Aube (Clairvaux) ; non démontré ;
   - FAQ07-058 « le dernier C est toujours un C aujourd'hui » s'accorde avec des C qui sont des **noms de lieux commençant par C**. Le nom d'un lieu peut changer, son statut aussi : Clairvaux est devenue une prison, Cluny est en ruine.
5. **Ce qui manque** : je n'ai pas reconstitué le mécanisme exact par lequel le plateau désigne ces quatre noms (l'anagramme de la FAQ04-189). La solution est donc trouvée « par l'aval » : la géométrie et l'iconographie concordent, mais le décryptage voulu par l'auteur n'est pas encore refait. Pistes au §6.

**Confiance : 80 %** pour les 4 C et la Sainte-Chapelle pris ensemble. Elle monterait à environ 95 % si l'anagramme du plateau était reconstitué.

---

## 3. Lieu très Sainte = Sainte-Chapelle (Paris)

- **Le « e » de « Sainte » désigne la Sainte-Chapelle** (FAQ03-070, FAQ03-232, FAQ03-288).
- **On s'y recueille** : c'est la châsse de la Couronne d'épines. « Lieu très saint » évoque aussi le Saint des Saints.
- **C'est le même lieu que dans Sub rosa** (FAQ03-005).
- **La rose de l'Apocalypse de la Sainte-Chapelle** sert ensuite pour Ultima cena.
- **Géométrie** :

  | Mesure | Valeur |
  |---|---|
  | Battle (abbaye) | à 0,39 km de la droite Tour → Sainte-Chapelle |
  | Azimut Tour → Battle | 148,99° |
  | Azimut Tour → Sainte-Chapelle | 148,69° |
  | Arrivée calculée | à 1,8 km de la Sainte-Chapelle et 2,2 km de Notre-Dame |

- **Vérification par Sub rosa** : la nouvelle garde part de la Sainte-Chapelle et passe par la motte de Rennes (déroute de Conan). Elle passe alors à **0,96 km de Paimpont/Brocéliande** (« les bois qui mènent à la cité de l'Autre Monde ») et à **0,19 km de Lorient** (« elle s'achève à l'Orient »). Cette double coïncidence renforce beaucoup la Sainte-Chapelle comme point de départ.

**Confiance : 90 %.**

---

## 4. Noli me tangere — croisée des chemins et avant-dernier C

Texte : « j'arrivai à la croisée des chemins, entre la garde et le royaume, et parcourus la même distance des 4 C [= 341,43 km, FAQ03-047], vers l'Est, jusqu'à l'avant-dernier C ».

### 4.1 La croisée

- **Garde** = la **nouvelle garde** de Sub rosa : Sainte-Chapelle → motte de Rennes → Paimpont → Lorient. C'est la dernière garde tracée avant Noli (énigme 07 avant 09).
- **Royaume** = la droite **Carnac → Stonehenge**, « de l'Armorique à la Bretagne » (Lux in tenebris).
- **Intersection** : **47,8324 N, −2,9973 E** (avec Carnac-bourg). Elle varie de 47,829 à 47,835 N et de −3,006 à −2,987 E selon le point de Carnac retenu (Ménec, Kermario) et selon que la garde vise la motte de Rennes ou Lorient. Elle se trouve à 1,7 km du bourg de Camors, dans la forêt de Camors, entre Baud et Pluvigner.

### 4.2 341,43 km vers l'est

| Variante (garde × point de Carnac) | Rhumb (même latitude) | Distance à Cravant | Point de même latitude à 341,43 km géodésiques | Distance à Cravant |
|---|---|---|---|---|
| SC-Rennes × Carnac-bourg | 47,8324 N, 1,5767 E | **0,44 km** | 1,5638 E | 0,85 km |
| SC-Rennes × Ménec | 47,8306 N, 1,5685 E | 0,45 km | 1,5557 E | 1,38 km |
| SC-Rennes × Kermario | 47,8346 N, 1,5871 E | 1,17 km | 1,5742 E | 0,64 km |
| SC-Lorient × Carnac-bourg | 47,8306 N, 1,5759 E | **0,24 km** | 1,5631 E | 0,83 km |
| SC-Lorient × Kermario | 47,8328 N, 1,5864 E | 1,03 km | 1,5735 E | 0,44 km |

**Cravant (Loiret) : 47,8289 N, 1,5739 E** ([Wikipedia](https://fr.wikipedia.org/wiki/Cravant_(Loiret))), entre Beaugency et Ouzouer-le-Marché. Depuis la croisée : 342,8 km géodésiques, azimut 88,3°, à la même latitude. L'écart est de +0,4 % en géodésique, environ 0,1 % le long du parallèle.

- **Pour Cravant** : la commune commence par C, son nom n'a pas changé, et elle tombe à moins de 1,5 km du point calculé dans toutes les variantes.
- **Contre Cravant** : la commune est obscure (église Saint-Martin du XIIIᵉ siècle, aucun lien évident avec les croisades ou les abbayes). La densité de communes en C en France est d'environ 1 pour 200 km². La probabilité d'en trouver une à moins de 1,5 km par hasard est faible, de l'ordre de 3 % par variante, mais pas négligeable après avoir testé plusieurs variantes. La FAQ06-056 précise d'ailleurs que le narrateur ne s'y est pas réellement rendu.
- **La FAQ05-035 (« l'avant-dernier C est-il le 5ᵉ ? ») est restée sans réponse (NRP)** : le 5ᵉ C n'est donc pas forcément le suivant immédiat dans la liste.

**Confiance** :

| Élément | Confiance |
|---|---|
| Croisée (nouvelle garde × Carnac–Stonehenge) | 55 % |
| Cravant comme avant-dernier C | 35 % |
| Une zone de l'Orléanais vers 47,83 N, 1,57 E | 50 % |

### 4.3 Alternatives pour la croisée et l'avant-dernier C (classées)

1. **Cravant** (ci-dessus).
2. **Chambord (château, 47,616 N, 1,517 E)** : 340,07 km depuis la croisée (−0,4 %), mais azimut 92,35°, soit environ 14 km au sud de la ligne plein est. C'est un C célèbre et masculin (« le château »), contemporain du narrateur présumé (vers 1519–1547). Il ne respecte pas strictement « vers l'Est ». **20 %.**
3. **Cléry-Saint-André (Notre-Dame de Cléry)** : sur la ligne est, mais à 356 km (+4,3 %). Hors tolérance. **< 5 %.**
4. **Croisée = garde royale Tintagel–Westminster × Carnac–Stonehenge** (51,222 N, −1,810 E, à 5 km de Stonehenge). 341,4 km plein est donnent 51,12–51,22 N, 3,07–3,09 E, près de Jabbeke/Aartrijke, à 9 km de Bruges (basilique du Saint-Sang, relique de la 2ᵉ croisade). Aucun C n'apparaît là, sauf à lire C autrement. **10 %.**
5. Croisée = nouvelle garde passant par Dol × Carnac–Stonehenge (48,448 N, −2,794 E). On arrive vers 48,36–48,45 N, 1,82–1,84 E, à 26 km de Chartres. Mauvais. **< 5 %.**

### 4.4 Contraintes à respecter pour la suite (6ᵉ C)

- **FAQ06-071 / FAQ06-252 / FAQ07-058 / FAQ07-178 / FAQ07-271** : le dernier C est un point de passage, toujours un C aujourd'hui ; il aide pour Consummatum est ; ce n'est pas Montsalvage.
- **FAQ07-166** : relier tous les C ne croise pas la lame Valence–Urquhart. Avec Clermont, Cluny, Cîteaux, Clairvaux et Cravant, la figure reste entièrement à l'est de la lame (la lame passe vers −2,3 E à la latitude 47,8).
- **FAQ07-038** : le tracé des C donne à la fin une indication visuelle. Clermont → Cluny → Cîteaux → Clairvaux → Cravant dessine déjà un crochet ouvert vers l'ouest (« Ↄ » ou « C » retourné). À tester avec le 6ᵉ C.

---

## 5. LAC et les 9 chevaliers (énigme 2)

**Les 9 chevaliers sont les Neuf Preux** (Hector, Alexandre, César ; Josué, David, Judas Maccabée ; Arthur, Charlemagne, Godefroy de Bouillon). Arguments :
- l'un d'eux brandit un **marteau de guerre** : « Maccabée » signifie « le marteau » ;
- le blanc à bande rouge évoque le croisé, donc Godefroy ;
- « preux contre dieux » dans Libera, sur un Nine Men's Morris à 9 pions par camp ;
- la FAQ03-091 dit qu'il n'est pas nécessaire de les identifier un par un.

La FAQ02-057 parle d'un « codage des chevaliers » qui exige des éléments ultérieurs, sans doute la table de Winchester (Lux). La FAQ07-062 précise que le dernier chevalier de Consummatum n'est pas sur l'enluminure. Le taureau et la **statue du chemin de ronde, qui est la Vénus de Milo** (statue féminine sans bras), renvoient peut-être aux « dieux ». La FAQ05-040 (« casse du siècle à la Fantômette ») le confirme sur le ton de la plaisanterie.
**Confiance : 70 %.**

**LAC = Lucius Artorius Castus** (officier romain du IIᵉ siècle en Bretagne, prototype historique d'Arthur souvent proposé). Arguments :
- ce sont des initiales et la lecture est latine (FAQ01-096) ;
- un Romain qui parle de « Rome orpheline, fille d'Énée » et de Troia Nova ;
- il n'est pas contemporain du narrateur (FAQ04-183) ;
- des éléments de la charade lui sont postérieurs (FAQ02-055 : « c'est le LAC qu'on fait parler ») ;
- il « agit un peu comme un prophète » (FAQ07-074) ;
- c'est un élément utile mais non crucial (FAQ07-207).

Alternative : Lancelot « du Lac ». La FAQ01-048 refuse « autrement appelé LAC », ce qui affaiblit cette piste.
**Confiance : 55 %.**

---

## 6. Points ouverts — mécanisme du plateau (anagramme, FAQ04-189)

- **Le Pater Noster tient exactement dans le plateau.** « Commencera le Père, et finiront les cieux » ressemble à « PATER NOSTER QUI ES IN CAELIS », qui commence par Père et finit par cieux. Cette phrase compte **exactement 24 lettres**, autant que le plateau a d'intersections. Le « AMEN » hébreu et le titre renforcent cette lecture. J'ai testé 68 ordres naturels de pose : spirales, lignes, colonnes, rayons, depuis chaque point de départ. Aucun ne donne d'anagramme évidente avec les lettres des rouges (+S) ou des bleus (+T). Il n'existe aucun chemin hamiltonien sur les lignes du plateau depuis le milieu extérieur gauche, côté du pape. Le Pater ne contient ni M ni Y ni X : il ne peut pas produire CLERMONT, CLUNY, CITEAUX ou CLAIRVAUX. Si cette lecture est la bonne, l'anagramme désigne donc plutôt le lieu très Sainte ou un autre élément (« pas forcément que le lieu »).
- **Les bleus pourraient être des dieux romains.** « Le Père » serait Jupiter (Diespiter, l'aigle en haut à gauche), « les cieux » serait Caelus/Ouranos ; la garde d'épée serait Mars ; le T et le S hors du plateau seraient des lettres (FAQ03-354). Identifier les bleus non illustrés (FAQ03-265) puis anagrammer leurs initiales ou leurs noms reste la piste la plus probable pour retrouver les 4 C « à la source ».
- **Le « livre d'or »** au pied de l'ange (FAQ06-091) pourrait être la *Légende dorée*. Il servira plus tard, pas ici.

---

## Annexe — reproduction des calculs

```python
# uv run --with geographiclib --with numpy python ...
from geographiclib.geodesic import Geodesic; G=Geodesic.WGS84
d=lambda a,b: G.Inverse(*a,*b)['s12']/1000
C=[(45.7787,3.0866),(46.4343,4.6589),(47.1285,5.0939),(48.1483,4.7885)]  # Clermont, Cluny, Cîteaux, Clairvaux
D=sum(d(a,b) for a,b in zip(C,C[1:]))            # 341.43
tower,battle,sc=(51.5081,-0.0759),(50.9145,0.4873),(48.8554,2.3450)
d(tower,sc)                                       # 341.95
az=G.Inverse(*tower,*battle)['azi1']; G.Direct(*tower,az,D*1000)  # 48.8518, 2.3206 (1.8 km de la SC)
# croisée = intersection grands cercles (SC, motte de Rennes 48.1110,-1.6830) x (Carnac 47.5843,-3.0779 ; Stonehenge 51.1789,-1.8262)
# = 47.8324,-2.9973 ; +341.43 km le long du parallèle -> 47.8324, 1.5767 ; Cravant 47.8289, 1.5739
```
