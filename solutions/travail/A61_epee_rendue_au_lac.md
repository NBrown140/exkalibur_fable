# A61 — L'épée rendue au lac : l'étang d'Avalon, l'étang peint et les deux poissons (énigme 12)

Rédigé le 19 octobre 2026. Ce rapport prolonge A56 (« Tombée par trois fois » lu comme la fin d'Excalibur, rendue au lac au troisième essai). Il se demande si ce lac a un correspondant réel près de la tour d'Avalon, et ce que valent, pour la fin de chasse, l'étang de l'enluminure 9 et ses deux poissons.

**Sources lues.** `00_SOLUTION_FINALE.md` (partie IV, § V.3-V.4) ; rapports A10 (foncier, K5), A11, A24 et A28 (ciel de l'enluminure 9, zodiaque), A31 (audit FAQ), A50 et A51 (relief, LiDAR), A55, A56 ; `12_ad_vitam_aeternam.md` ; `liste_12_indices_excalibur.md`. FAQ 1 à 7 (`faq_1_a_7_transcription.txt`), cherchées sur étang, poisson, bassin, cygne, fontaine, lac, eau, mouiller, Dame du Lac, vivier ; FAQ 8 (`faq8_wrapped.txt`), lue sur les mêmes mots. Photos : enluminure 9 (zooms de l'étang, des poissons, de l'arrière-plan).

**Données.** BD TOPO de l'IGN par le WFS public `data.geopf.fr` (couches `surface_hydrographique`, `plan_d_eau`, `troncon_hydrographique`, `detail_hydrographique`), en lecture seule ; MNT et MNS LiDAR HD à 50 cm comblés par A51 ; profil d'horizon de la Rue du Rempart calculé par A50.

**Scripts et figures** (dans `travail/`) :
- `scripts/A61_masque_etang_peint.py` : masque de l'étang peint.
- `scripts/A61_forme_etang.py` → `A61_forme_etang.png` : le contour peint comparé à 2 112 plans d'eau réels.
- `scripts/A61_etang_reperes.py` → `A61_etang_carte.png` : directions, distances, visibilité, réseau des ruisseaux.
- `scripts/A61_aube_poissons.py` : où le soleil apparaît pendant le signe des Poissons.

Les dossiers `exkalibur/` et `exkalibur_astra/` n'ont pas été ouverts.

---

## 0. Résultats en bref

1. **Le lac où l'épée est rendue n'est pas, dans la chasse, un plan d'eau réel (10 %).** Le texte de l'énigme 12 ne parle pas de lac : le roi laisse son épée « aux portes d'Avalon », et elle revient « là où elle n'avait jamais cessé d'être ». Pour l'auteur, c'est « dans son rocher » (FAQ06-210). Il écarte aussi la Dame du Lac de l'énigme 12 : elle « n'est pas mentionnée dans la dernière énigme » (FAQ07-034). Enfin, il est inutile de « se baigner ou traverser de grands cours d'eau » pour atteindre le coffre (FAQ06-180). La lecture « rendue au lac » reste une source probable de la formule (A56), sans lieu.
2. **L'étang peint de l'enluminure 9 est, lui, un lieu réel qu'on identifie sur une carte.** Le dire de l'auteur est net : si on identifie correctement ce bassin « sur une carte », on n'est « pas proche du pile-poil », mais on s'est « grandement rapproché de la résolution de la chasse » (FAQ03-308). Le contour de ces eaux « permettrait peut-être d'identifier une réponse » (FAQ07-052). Et l'étang est « très important pour cette énigme » (FAQ 8). Conséquence : le bassin est un plan d'eau cartographié, **distinct de la vasque au pied de la grande roche**, puisque la roche n'est sur aucune carte (FAQ07-126) et qu'elle est à une vingtaine de mètres du coffre.
3. **L'étang d'Avalon est le candidat naturel, mais le contour ne colle pas (20 %).**
   - Pour : c'est l'ancien **vivier** de 1261, c'est-à-dire un réservoir à poissons, et le lieu-dit cadastral est « Le Chêne, la Roche et le Vivier ». Il est à 170 m de la tour. L'identifier, c'est identifier la zone finale sans être près du coffre, exactement ce que dit FAQ03-308.
   - Contre : sa forme. C'est une bande de 225 × 66 m, allongée de 3,7 contre 1,6 pour l'étang peint. Parmi 2 112 plans d'eau de la région, il arrive au **rang 1 889** pour la ressemblance avec le contour peint : 89 % des plans d'eau lui ressemblent mieux. Aucun ruisseau ne s'y jette (le Rebouchet passe à 250 m). Et il est caché du rempart à hauteur d'homme.
   - Aucun autre plan d'eau à moins de 3 km ne ressemble au contour peint mieux qu'un plan d'eau pris au hasard. Le lac du Bourget (rang 986) et les lacs du Grésivaudan non plus.
4. **L'étang n'est pas un repère pour la clairière ni pour les « troisième et onzième » (< 5 %).** Vu de la tour, il s'étale de 84° à 155° : tous les rayons du matin vers le vallon du Rebouchet le traversent, donc il ne départage rien. Il est invisible du rempart à 2 m de hauteur : le rebord du plateau le masque à 23-42 m. Depuis chaque candidat (K1, K2, K4, N1), il est dans l'axe de la tour à moins de 2°, parce qu'il est au pied de la tour, côté sud-est : aucune information propre. Aucune distance remarquable (dix stades) ne le relie aux candidats.
5. **Les deux poissons ne donnent ni direction, ni nombre, ni lieu nouveau.** Leur rôle établi est zodiacal : les Poissons, douzième signe, numérotent l'énigme 12 et fondent « le jour dernier » (A28). Les deux poissons sautent vers la chute d'eau, comme des poissons qui remontent le courant ; cela s'accorde avec « remonter le ruisseau jusqu'à la roche » du protocole, mais reste une lecture d'image (15 %). Si l'aube de la « dernière veille » tombe pendant les Poissons (17 février - 20 mars), le soleil apparaît au-dessus du relief entre **101° et 124,5°**, vu de la rue. Il effleure le bas du ravin de K1 (sa cascade est à 124,1°), mais ni K1 (130,9°) ni K4 (131,6°). Cela ne change pas le classement.
6. **K5 « Le Vivier » ne mérite pas d'être revu (reste à 1 %).** Le lieu-dit réunit bien chêne, roche et vivier, mais le point cumule les exclusions : abords du monument historique (FAQ02-097 : le coffre « n'est pas enterré près d'un monument historique »), maisons à moins de 100 m (FAQ05-107), zone humide où creuser est interdit, aucun ruisseau ni jonction de chemins. FAQ03-308 l'exclut en plus : le bassin n'est pas près du pile-poil. Aucun autre point près de l'eau ne ressort.
7. **Constat annexe, à corriger dans 00.** Les azimuts du § IV.3 sont pris depuis le point de la tour (45.4291, 6.0308) pour la parabole, et depuis la Rue du Rempart (45.42977, 6.03118), 77 m plus loin, pour les levers de soleil. Depuis la rue, K1 est à 130,9° et 1 086 m, et le point de tierce tombe à 104-127 m de K1 au lieu de 26-61 m (§ 8).

---

## 1. Ce que disent les FAQ sur l'eau, le lac, l'étang et les poissons

| Réf. | Question → réponse (abrégées ; citations exactes entre guillemets) | Ce que j'en tire |
|---|---|---|
| **FAQ03-308** | bassin de l'illustration 9 identifié « sur une carte » : proche du pile-poil ? → « non, vous n'êtes pas proche du pile-poil, mais vous vous serez grandement rapproché de la résolution de la chasse » | le bassin est un objet de carte, à distance du coffre ; il sert à la zone ou à une étape, pas au point final |
| **FAQ07-052** | l'enluminure (personnage en armure, « fontaine avec deux poissons et deux cygnes ») est-elle topographique ? → « pas une représentation avec un positionnement parfait, mais vous avez raison de vous intéresser au contour de ces eaux… Il vous permettrait peut-être d'identifier une réponse » | le contour compte ; les positions relatives, non. La question mêle l'étang aux poissons et l'eau aux cygnes, au second plan : « ces eaux » peut viser l'une ou l'autre |
| **FAQ07-196** | la souche est-elle entre l'étang et ce que montre le personnage ? → ce qui sera intéressant, « c'est de localiser… l'objectif de votre quête… les éléments aux alentours pourront vous être utiles » | refus poli de la lecture « plan », renvoi aux « éléments aux alentours » de l'objectif |
| **FAQ 8** | l'étang aux deux poissons : élément essentiel ou confirmateur ? → « un élément important… je ne pourrais pas dire si c'est à l'origine d'un décryptage ou à la confirmation… cet étang est très important pour cette énigme » | l'auteur reprend le mot « étang » ; le rôle (clé ou confirmation) est laissé ouvert |
| FAQ07-005 | la coupe de l'enluminure 9 est la coupe à déterrer → « je vous confirme » | l'enluminure 9 est celle de la fin |
| FAQ03-355 | trouver le château de l'enluminure 9 = trouver le lieu final ? → « Non. » | le château du second plan est identifiable mais n'est pas le lieu du coffre |
| FAQ04-175 | identifier le personnage de l'enluminure 9 ? → « il est mieux d'identifier… le personnage » | non traité ici (A31 : non utilisé) |
| FAQ06-067 ; 06-222 ; FAQ 8 | les six symboles du ciel ne s'interprètent qu'une fois la zone finale trouvée ; ils sont distincts du reste de l'image ; sans lien avec le personnage en rouge | l'étang et le ciel sont deux indices séparés |
| FAQ 8 | la grande roche de l'enluminure 9 (« l'oiseau noir… sur la grande roche ») : l'oiseau n'est pas important | l'auteur accepte qu'on parle de la « grande roche » de l'enluminure 9 |
| **FAQ07-034** | le chemin de rempart est-il près du lieu identifié grâce à la Dame du Lac ? → « La dame du lac n'est pas mentionnée dans la dernière énigme. Donc je ne vois pas pourquoi vous la mentionner. » | la Dame du Lac ne sert pas à l'énigme 12 : objection directe à « l'épée rendue au lac » comme lieu |
| **FAQ06-210** | (formule d'E12 appliquée à E1) l'épée n'a-t-elle « jamais cessé d'être plantée dans le rocher » ? → « tout à fait comme si c'était le cas dans le jeu » | « là où elle n'avait jamais cessé d'être » = le rocher, pas le lac |
| FAQ06-180 ; 06-090 ; FAQ 8 | toucher la roche sans se mouiller : « Difficilement » ; « n'allez pas vous baigner ou traverser des longs fleuves ou des grands cours d'eau… ce ne sera pas utile » ; on se mouille les pieds avant la roche, pas après ; la roche est mouillée | l'eau du final est un ruisseau, pas un lac |
| FAQ03-082 ; 03-152 ; 06-195 ; 06-060 | les eaux enchantées sont le ruisseau ; elles coulent jusqu'à la roche « et vont même continuer de couler » ; il faut les suivre ; on les voit sur place | le ruisseau continue au-delà de la roche : vers un plan d'eau ? (§ 3.4) |
| FAQ05-149 | « Y a-t-il un lac au pied de Montsalvage ? » → NRP | rien |
| FAQ06-118 ; FAQ 8 | « croquer la pomme au bord de l'eau » → « Il fera forcément beau » ; Mélusine « au bord de l'eau » → « la chasse est émaillée de références » aux figures légendaires | aucune confirmation d'un « bord de l'eau » final |
| FAQ02-176 ; FAQ01-006 | les mots en « -ac » et l'eau → non-réponse ; « LAC » est celui qui parle dans l'énigme 2 | LAC n'est pas un lac |
| FAQ03-307 | « les eaux du pays de Galles et de la Savoie » me rapprochent-elles du Graal ? → NRP | rien (le lac du Bourget est en Savoie, à 26-36 km) |

Aucune réponse ne parle d'une épée jetée, rendue ou reprise par une main sortie de l'eau.

---

## 2. Question 1 : le lac où l'épée est rendue est-il un plan d'eau réel ?

**Les plans d'eau autour de la tour** (BD TOPO, surfaces d'au moins 1 000 m², distances depuis la tour) :

| Plan d'eau | Nature | Aire | Distance, azimut |
|---|---|---|---|
| **étang d'Avalon (Le Vivier)** | retenue intermittente, artificielle | 10 300 m² | 0,17 km, 117° |
| retenue sans nom (au nord-nord-ouest) | retenue intermittente | 4 300 m² | 0,42 km, 339° |
| plan d'eau des Lônes (Pontcharra) | retenue | 131 000 m² | 2,7 km, 319° |
| lac de Saint-Clair | lac | 42 000 m² | 6,0 km, 66° |
| lac de Sainte-Hélène | lac | 232 000 m² | 6,6 km, 31° |
| lac du Bourget | lac | 44 km² | 26-36 km, 330-340° |

**Ce qui va contre un lac réel pour l'épée.**
- Le texte de l'énigme 12 réécrit la fin d'Arthur sans lac : l'épée est laissée « aux portes d'Avalon ». Le retour se fait « là où elle n'avait jamais cessé d'être », que l'auteur assimile au rocher d'E1 (FAQ06-210).
- La Dame du Lac, celle qui reprend l'épée dans la légende, est explicitement hors de l'énigme 12 (FAQ07-034).
- Le coffre n'est ni dans l'eau, ni de l'autre côté d'un grand cours d'eau (FAQ06-180) : aucun lac n'est à franchir ni à longer.
- « Tombée par trois fois » ne désigne aucun lieu (A56, test des trois chutes au niveau du hasard).

**Ce qui va pour.** L'étang de l'enluminure 9 est « très important », et il est au centre de l'image de la fin. Mais c'est un étang avec deux poissons et une coupe, pas une main tenant une épée. L'enluminure qui montre l'épée sortant de l'eau est la première, et l'auteur ne la rattache pas à l'énigme 12.

**Verdict : 10 %.** La légende de l'épée rendue au lac reste la source probable de la formule (A56). Elle ne pointe vers aucun des plans d'eau réels. Le seul plan d'eau qui compte pour l'énigme 12 est celui de l'enluminure 9, traité au § 3.

---

## 3. L'étang de l'enluminure 9 est-il l'étang d'Avalon ?

### 3.1 Ce que montre l'image

Au premier plan, une grosse roche fendue ; un filet d'eau tombe par la fente dans un petit étang aux bords irréguliers, plus large que haut, avec une zone ombrée à gauche. Deux poissons y sautent, l'un doré, l'autre rose. La coupe rayonne devant la roche. Au second plan, une grande étendue d'eau avec une île et deux cygnes, puis une colline portant une tour carrée et un pan de mur, un village à deux clochers avec un pont ou un aqueduc à arches, des montagnes roses, et une lueur d'aube à droite.

### 3.2 Pourquoi l'étang d'Avalon vient à l'esprit

- **Le sens des mots.** Un vivier est un bassin où l'on garde des poissons vivants. L'étang d'Avalon a été creusé comme vivier en 1261 (parcours patrimoine communal, cité par A9) et le lieu-dit cadastral de 1838 est « Le Chêne, la Roche et le Vivier » (A10). Un étang à poissons peint au pied d'une roche retrouve deux des trois mots de ce nom ; l'arbre de droite, aux fruits d'or, est un pommier ou un oranger plutôt qu'un chêne.
- **FAQ03-308.** Identifier le bassin rapproche « grandement » de la résolution, sans approcher du pile-poil. Un étang à 170 m de la tour d'Avalon fait exactement cela : il signe la zone finale, à environ 1 km du coffre.
- **Le second plan.** Depuis les candidats du vallon (K1, K2, K4, N1), l'étang est dans l'axe de la tour à 0,5-1,9° près (§ 4) : en regardant vers la tour, on a l'eau devant la motte. C'est la composition de l'arrière-plan. Mais une tour sur une butte au bord de l'eau se voit dans des centaines de lieux, et A7 lisait le même décor comme Urquhart sur le loch Ness.

### 3.3 Le test du contour (FAQ07-052)

**Méthode** (`A61_forme_etang.py`).
- Le contour peint est extrait par la couleur (eau bleue, plus la partie ombrée à gauche).
- Il est comparé à chaque plan d'eau dormant de la BD TOPO d'au moins 300 m², dans un rectangle de 0,9° × 0,7° autour de la tour. Cela fait 2 112 plans d'eau : retenues, lacs, mares, bassins, marais.
- Les deux formes sont ramenées à la même aire et au même centre. On cherche ensuite le meilleur recouvrement (intersection sur union, IoU) en faisant varier :
  - la rotation (pas de 3°) ;
  - un étirement vertical du contour peint de 1 à 2,8, pour « déplier » la vue en perspective ;
  - le miroir.

**Résultats.**

| Mesure | Valeur |
|---|---|
| IoU de l'étang d'Avalon (meilleur calage) | **0,49** |
| rang de l'étang d'Avalon | **1 889 sur 2 112** (seuls 10,6 % des plans d'eau ressemblent moins) |
| IoU médiane des 2 112 plans d'eau | 0,79 |
| meilleure IoU (un bassin de 478 m² à 15 km au nord) | 0,91 |
| allongement (rapport des axes) | contour peint 1,56 ; étang d'Avalon 3,73 (14 % des plans d'eau sont aussi allongés) |
| plans d'eau à moins de 3 km | au mieux 0,79 (rang 1 052) ; retenue à 420 m : 0,72 (rang 1 391) |
| lacs nommés | Bourget 0,80 (rang 986) ; Saint-Clair 0,80 (rang 970) ; Sainte-Hélène 0,76 (rang 1 242) |

![Contour peint et plans d'eau réels](A61_forme_etang.png)

**Lecture.** L'étang peint est une tache trapue ; l'étang d'Avalon est une bande étroite, terminée au sud-ouest par un lobe arrondi. Même déplié par perspective à 2,8 fois, le contour peint ne le recouvre qu'à moitié. Le test a une limite : la plupart des petites mares ont une forme de tache, et le score des taches est assez uniforme (médiane 0,79) ; un bon score ne prouverait donc pas grand-chose. Mais l'inverse est net : l'étang d'Avalon fait partie des 11 % de plans d'eau que le contour peint **ne** rappelle **pas**. Si l'auteur a voulu un contour reconnaissable (FAQ07-052), ce n'est pas celui de l'étang actuel.

Deux réserves. L'étang de 1261 n'avait peut-être pas la forme de la retenue actuelle ; la carte de l'état-major ou le rapport communal de 2016 (Q. Jagodzinski, *La tour et l'étang d'Avalon*) le diraient. Et « ces eaux » de FAQ07-052 peuvent être l'eau du second plan, celle des cygnes, dont le contour sort du cadre et ne peut pas être testé.

### 3.4 Le ruisseau va-t-il à l'étang ?

Sur l'image, l'eau sort de la roche et remplit l'étang. Dans la chasse, les eaux enchantées « continuent de couler » après la roche (FAQ03-082). Si le bassin était l'étang d'Avalon, on attendrait que le ruisseau de la clairière s'y jette.

D'après la BD TOPO, ce n'est pas le cas :
- Tous les candidats (K1, K2, K4, N1, K7) sont sur le bassin versant du **ruisseau de Rebouchet**.
- Ce ruisseau descend le ravin de K1, fait un coude à 45.42672 N, 6.03737 E (396 m d'altitude), puis file au sud-ouest vers Pontcharra.
- Il passe à **248 m** de l'étang sans le toucher, et aucun tronçon de ruisseau ne touche l'étang.

L'étang est une « retenue intermittente » sans arrivée cartographiée. Le coude est 27 m plus haut que l'étang et à 250-300 m : une dérivation ancienne pour alimenter le vivier est physiquement possible, mais rien ne l'atteste ici. C'est à vérifier dans le rapport communal ou sur le cadastre napoléonien.

![L'étang, le Rebouchet et les candidats](A61_etang_carte.png)

### 3.5 Verdict

**P(le bassin de l'enluminure 9 = l'étang d'Avalon) ≈ 20 %.** Le sens (vivier, poissons) et FAQ03-308 tirent vers le haut. La forme, l'absence de ruisseau et l'invisibilité depuis le rempart tirent vers le bas. Aucun autre plan d'eau proche ne s'impose à sa place. Le bassin reste **non identifié** : c'est un indice que l'auteur dit important et que la solution n'utilise pas. A31 le classait « bloquant », et il le reste.

Une piste non testée, faute de contour : les **fontaines** de la BD TOPO. Le joueur de FAQ07-052 parle de « fontaine », et un « bassin » est aussi l'auge d'une fontaine. Il y en a une à 1,2 km à l'est de la tour (45.42922, 6.04547), deux à 0,95 km au sud (45.42088, 6.03355 et 45.42071, 6.03385), plus un lavoir (45.42234, 6.03446). Ce sont des points sans forme, dans des hameaux : ils seraient « loin du pile-poil », ce qui est compatible avec FAQ03-308, mais rien d'autre ne les désigne.

---

## 4. Question 2 : l'étang sert-il de repère pour la clairière ou les troisième et onzième ?

| Mesure (`A61_etang_reperes.py`) | Résultat |
|---|---|
| Étendue vue de la tour | azimuts 84-155°, 117-229 m ; vue de la Rue du Rempart : 109-168°, 167-260 m |
| Rayons de 101°, 116°, 125,5°, 127° et 132,5° depuis la tour | tous traversent l'étang |
| Visibilité depuis la Rue du Rempart, œil à 2 m | 0 % du bord (sol nu) ; le rebord du plateau masque l'eau à 23-31 m |
| Depuis le sommet de la motte, œil à 2 m | 0 % (obstacle à 42 m) |
| Depuis le haut de la tour, 10 m | 91 % au sol nu, **0 %** avec arbres et bâtiments (MNS LiDAR) |
| Depuis K1, K2, K4, N1 : écart entre la direction de l'étang et celle de la tour | +1,9°, +0,5°, +1,1°, +0,7° |
| Distances étang → candidats | K1 894 m, K2 1 376 m, K4 1 934 m, N1 2 253 m (aucune à dix stades ± 1 %) |
| Reflet du soleil vers le rempart | possible en théorie depuis la motte ou la tour (l'eau y est vue 10-23° sous l'horizontale, le soleil d'hiver apparaît au sud-est à 11-15°), mais l'eau y est cachée par le rebord du plateau ou par les arbres |

**Lecture.** L'étang est au pied de la tour, du côté du vallon du Rebouchet. Il est donc sur tous les rayons du matin et dans l'axe de la tour depuis tous les candidats : il ne départage rien. On ne le voit pas depuis le rempart à hauteur d'homme ; « l'endroit m'est apparu au matin » ne peut pas désigner l'étang. Aucune distance ne le relie aux candidats par dix stades.

**Verdict : < 5 %.** L'étang n'est un repère ni pour la clairière ni pour les « troisième et onzième ». Il peut au plus signer la zone (§ 3).

---

## 5. Question 3 : les deux poissons donnent-ils une direction, un nombre ou un lieu ?

**Le signe.** Deux poissons, c'est le signe des Poissons, le douzième et dernier du zodiaque. Ils numérotent l'énigme 12 (A28 : huit concordances sur douze dans la planche) et fondent la lecture du « jour dernier » : la fin des Poissons est l'équinoxe de printemps, d'où le cap plein est des huit pas (§ IV.5 de `00`). C'est la lecture la plus simple de « très important pour cette énigme » : cet étang dit que l'enluminure 9 est celle de l'énigme 12. Elle n'explique pas, à elle seule, FAQ03-308 (« identifié sur une carte »).

**L'orientation des poissons.** Sur le zoom, le poisson doré a la tête en haut à droite et la queue en bas à gauche ; le rose a la tête à gauche et la queue en bas à droite. Les deux ont le corps arqué des poissons qui sautent, et ils sont tournés vers la chute d'eau. Le doré la vise presque exactement ; le rose la vise de loin. A28 les voyait nager vers le bas ; ils montent plutôt. Une lecture possible : remonter le courant. Elle s'accorde avec le protocole (de K1, remonter le ruisseau jusqu'à la cascade), mais le texte (« suivi à senestre les eaux enchantées ») ne dit pas le sens. **15 %**, et cela ne déplace rien. Le symbole astronomique (un poisson vers le nord, l'autre vers l'ouest) ne correspond pas au « dix pas au nord, autant à l'est » : écarté.

**Un nombre ?** Deux poissons, deux cygnes : rien qui se raccorde aux dix stades, aux dix pas, aux huit pas ou au « ? » = 11. Douze (le signe) est déjà utilisé.

**Une saison pour l'aube ?** Si l'enluminure des Poissons date aussi l'aube de la « dernière veille », le soleil doit être dans ce signe. Pour une longitude écliptique de 330 à 360°, la date ne dépend pas du calendrier. `A61_aube_poissons.py`, avec l'horizon d'A50 vu de la Rue du Rempart, donne :

| Signe | Date (2026) | Le soleil apparaît à |
|---|---|---|
| Verseau, début | 18 janvier | 137,9° |
| Chandeleur | 2 février | 131,8° |
| Poissons, début | 17 février | **124,5°** |
| Poissons, milieu | 4 mars | 112,3° |
| Équinoxe (fin des Poissons) | 20 mars | **101,3°** |

Vus de la rue, le ravin de K1 s'étend de 123,2° à 128,9° (600 à 1 400 m), K1 est à 130,9°, sa cascade à 124,1°, K2 à 123,4°, K4 à 131,6° et N1 à 127,8°. Une aube des Poissons n'effleure que le bas du ravin de K1, aux tout premiers jours du signe. Ce sont les aubes du **Verseau** (18 janvier - 17 février, 124,5-138°) qui balaient tout le Rebouchet, la Chandeleur comprise ; or le Verseau est le onzième signe. Je note la coïncidence sans la compter : c'est un paramètre libre de plus. **Verdict : neutre.** La lecture « aube des Poissons » n'aide pas K1 ; la lecture « aube d'hiver » du § IV.3 reste la plus cohérente avec le ruisseau.

---

## 6. Question 4 : K5 « Le Vivier », ou un autre point près de l'eau

**K5 (45.42898 N, 6.03404 E), à 254 m de la tour, au cap 93°.**

| Pour | Contre |
|---|---|
| lieu-dit « Le Chêne, la Roche et le Vivier » : souche, roche et étang à poissons dans un seul nom | dans les **abords du monument historique** (500 m) : FAQ02-097 dit que le coffre « n'est pas enterré près d'un monument historique » |
| parcelles riveraines communales (B 1969, B 1173) : terrain public | maisons à moins de 100 m : contraire à FAQ05-107 (« éloigné de tout bâtiment ») |
| au bord de l'étang « très important » | zone humide Nzh du PLU (affouillements interdits), ENS et ZNIEFF 1 (A10) |
| | aucun ruisseau ni jonction de chemins (ruisseau le plus proche à 357 m selon le dossier 12, Rebouchet à 250 m) ; la clairière doit être une jonction de chemins avec un ruisseau |
| | **FAQ03-308** : le bassin identifié ne met « pas proche du pile-poil » ; un coffre au bord de l'étang le serait |

**Verdict : K5 reste à 1 %.** La seule nouveauté le dessert : FAQ03-308 sépare explicitement le bassin du point final.

**Un autre point près de l'eau ?** Le seul autre point d'eau que la BD TOPO place sur le versant est un réservoir de 197 m², à 852 m de la tour (45.42658, 6.04111), à côté d'une source captée. C'est une installation d'eau potable, pas une clairière. Les candidats du vallon sont tous déjà sur le Rebouchet. Je ne propose aucun nouveau point.

---

## 7. Estimer le hasard, honnêtement

| Énoncé | Probabilité | Ce qui la fixe |
|---|---|---|
| Le lac où l'épée est rendue a un correspondant réel dans la chasse | **10 %** | FAQ07-034 (Dame du Lac absente d'E12), FAQ06-210 (« dans son rocher »), FAQ06-180 ; le texte dit « aux portes d'Avalon » |
| Le bassin de l'enluminure 9 est l'étang d'Avalon | **20 %** | pour : vivier, FAQ03-308 ; contre : contour (rang 1 889 / 2 112), pas de ruisseau, invisible du rempart. Un étang ou un vivier au pied d'un château médiéval n'a rien de rare (c'était l'équipement normal d'une seigneurie), donc sa présence pèse peu |
| L'étang est un repère pour la clairière ou les troisième et onzième | **< 5 %** | il est sur tous les rayons du sud-est et dans l'axe de la tour depuis tous les candidats ; invisible à hauteur d'homme |
| Les poissons indiquent le sens du ruisseau (vers l'amont) | **15 %** | lecture d'image, sans appui de FAQ |
| L'aube de la dernière veille tombe pendant les Poissons | 15 % | une saison de plus parmi trois ; elle ne vise pas K1 |
| K5 est le lieu du coffre | **1 %** | inchangé (A10) ; FAQ03-308 le dessert |

Aucun de ces résultats ne change un pourcentage de la partie IV de `00`.

---

## 8. Constat annexe : le point d'origine du rempart

Le § IV.3 de `00` mélange deux origines :
- **Le calcul des heures de la parabole** (A35 : « K1 à 126,8° et à 1 062 m », « 26-61 m du point calculé ») part du point de la tour, 45.4291 N, 6.0308 E.
- **Les azimuts d'apparition du soleil** (A50, tableau du § IV.3) partent de la Rue du Rempart, 45.42977 N, 6.03118 E, 77 m plus au nord-est.

Recalculé (`pyproj`, ellipsoïde WGS84) :

| Origine | K1 | Point de tierce (125,5°) à 1 006 m | à 1 068 m |
|---|---|---|---|
| tour (45.4291, 6.0308) | 126,8°, 1 062 m | à 61 m de K1 | à 26 m de K1 |
| Rue du Rempart (45.42977, 6.03118) | 130,9°, 1 086 m | à 127 m de K1 | à 104 m de K1 |

L'auteur dit que le chemin de rempart est « un point précis ». L'accord entre la tierce et K1 dépend donc du choix de l'origine : il est de 26 à 61 m depuis la tour, de 104 à 127 m depuis la rue. Cela ne renverse pas K1, mais le « 26-61 m » de `00` n'est vrai que pour une origine.

---

## 9. Ce qu'il faudrait changer dans `00`

*(Rien n'a été modifié ici.)*

1. **§ IV.1, sous « Signe : ♓ Poissons — enluminure 9 ».** Compléter : « L'auteur dit que cet étang est « très important pour cette énigme » (FAQ 8). Il précise aussi qu'on peut l'identifier sur une carte, et que l'identifier ne met « pas proche du pile-poil » mais « grandement rapproché de la résolution » (FAQ03-308). Enfin, son contour « permettrait peut-être d'identifier une réponse » (FAQ07-052). Le bassin peint n'est donc pas la vasque au pied de la grande roche, mais un plan d'eau cartographié, à distance du coffre. »
2. **§ IV.4, paragraphe « La grande roche a peut-être aussi un portrait ».** Ajouter : « L'étang où tombe l'eau n'est pas, lui, au pied de la roche réelle : l'auteur le dit identifiable sur une carte et loin du pile-poil (FAQ03-308). L'image rapproche des éléments distants (« pas un positionnement parfait », FAQ07-052). » Garder 30 % pour le portrait de la roche.
3. **§ V.3, nouvelle puce.** « **Le bassin de l'enluminure 9 n'est pas identifié** (FAQ03-308, 07-052, 07-196, FAQ 8). Le candidat naturel est l'étang d'Avalon, ancien vivier de 1261, à 170 m de la tour : un vivier est un réservoir à poissons, et l'identifier signe la zone sans approcher du coffre. Mais son contour ne ressemble pas au contour peint (rang 1 889 sur 2 112 plans d'eau de la région ; allongement 3,7 contre 1,6) ; aucun ruisseau ne s'y jette (le Rebouchet passe à 250 m) ; il est caché du rempart à hauteur d'homme. Confiance 20 % ; rien de mieux à moins de 3 km (rapport A61). À vérifier : la forme ancienne de l'étang (carte de l'état-major, rapport communal de 2016) et une éventuelle dérivation du Rebouchet. »
4. **§ V.4, item 3 (« Tombée par trois fois »).** Ajouter à la fin : « La lecture « rendue au lac » ne désigne aucun plan d'eau réel : l'auteur exclut la Dame du Lac de l'énigme 12 (FAQ07-034), et le retour se fait « dans son rocher » (FAQ06-210). Ni l'étang d'Avalon, ni les lacs de Sainte-Hélène, de Saint-Clair ou du Bourget ne sont désignés (rapport A61). »
5. **§ IV.3, deux corrections de précision.**
   - Après « Le carrefour K1 est à l'azimut 126,8° et à 1 062 m », ajouter « (depuis le point de la tour ; depuis la Rue du Rempart, 130,9° et 1 086 m, et le point de tierce tombe à 104-127 m de K1) ».
   - Dans « Quelle date ? », ajouter une puce : « *Les Poissons*, signe de l'enluminure 9 (17 février - 20 mars) : le soleil apparaît entre 124,5° et 101°, vu de la rue ; il n'effleure que le bas du ravin de K1 (rapport A61). »
6. **§ IV.3, ligne K5.** Ne pas réintroduire K5 dans le tableau. Si le texte le cite, ajouter aux motifs d'exclusion « FAQ02-097 (pas près d'un monument historique) et FAQ03-308 (le bassin n'est pas près du pile-poil) ».
7. **Annexe A, Lieux.** Ajouter : « **Étang d'Avalon (Le Vivier)** : retenue de 1 ha au pied de la tour, ancien vivier de 1261 ; lieu-dit « Le Chêne, la Roche et le Vivier » ; zone humide protégée. Candidat (20 %) pour le bassin de l'enluminure 9. *Énigme 12.* »
8. **Aucun pourcentage de la fin de chasse à changer.** Le bassin non identifié est un manque comparable à celui de l'épée (A55) : une raison de plus de ne pas monter K1 au-dessus de 30 %.

---

## 10. Limites

- **Le contour peint** dépend d'une segmentation par couleur. La partie ombrée de gauche y est incluse, avec une petite encoche ; sans elle, le contour serait un peu plus trapu, et l'étang d'Avalon ressemblerait encore moins.
- **Le test de forme** n'essaie que la rotation, un étirement vertical, le miroir et un changement d'échelle. Une vraie perspective (trapèze) ou une déformation libre de l'artiste ne sont pas modélisées. Il ne porte que sur les plans d'eau actuels de la BD TOPO ; l'étang de 1261 n'est pas connu.
- **La visibilité** est calculée en quelques points (la rue, le sommet de la motte, le haut de la tour) sur le MNT et le MNS LiDAR comblés par A51. L'obstacle étant à 23-42 m, quelqu'un qui s'avance au bord du plateau verrait sans doute l'eau en hiver. Ce n'est pas le « champ de vision » du narrateur au sens de FAQ05-155, qui vise l'endroit, pas l'étang.
- **Le réseau hydrographique** est celui de la BD TOPO : une rigole, un fossé ou une canalisation vers l'étang peuvent manquer.
- **L'horizon** est le profil d'A50 (MNT européen à 25 m, un seul point d'observation). La date grégorienne des signes est donnée pour 2026, à un jour près.
- **Les pourcentages** sont des degrés de conviction.
- **Reproduction.** Les données WFS ont été téléchargées dans le scratchpad de la session (`a61data/`). Pour les refaire : `https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&TYPENAMES=BDTOPO_V3:<couche>&SRSNAME=EPSG:4326&OUTPUTFORMAT=application/json&BBOX=<lon_min>,<lat_min>,<lon_max>,<lat_max>,CRS:84`, avec les rectangles suivants :
  - `surface_hydrographique` : 5.90,45.33,6.16,45.53 (proche) et 5.6,45.1,6.5,45.8 (témoin) ;
  - `troncon_hydrographique` et `detail_hydrographique` : 6.00,45.40,6.08,45.45.
- **Emplacement.** Ce rapport, ses scripts et ses figures sont écrits dans le worktree de la session (`.claude/worktrees/dazzling-chebyshev-c77c90/solutions/travail/`). Les fichiers lus (00, A10, A28…) sont ceux de main. Il faudra les recopier dans `solutions/travail/` sur main.
