# Exkalibur — Solution finale (état au 16 octobre 2026)

Résumé : la chasse mène à la **tour d'Avalon** (Saint-Maximin, Isère, 45.4291 N, 6.0308 E), chemin de rempart d'où part la dernière énigme. Le coffre est enterré à environ 40 cm, dans une clairière de carrefour forestier visible depuis la tour, au bord d'un ruisseau, loin de tout bâtiment, à moins de 2,5 km, vers le sud-est (vallon du ruisseau de Rebouchet). Le point de fouille exact dépend de deux repères qu'aucune carte ne montre (la grande roche et la souche-majesté) : il est donné comme un **vecteur à appliquer depuis la grande roche**, avec plusieurs carrefours candidats classés par confiance.

Le document est en quatre parties :

- **Partie I — Résumé** : la chaîne des douze énigmes en un tableau, puis les points de fouille avec leurs coordonnées. Se lit seul.
- **Partie II — Comprendre la solution, indice par indice** : comment on passe de chaque énigme à la suivante (volet A, de l'Europe à un monument), puis du monument au trou (volet B, énigme 12), avec les cartes et les enluminures.
- **Partie III — Incertitudes et points ouverts.**
- **Partie IV — Méthode et sources.**

Les douze énigmes ont chacune leur fichier de détail `01_…` à `12_…`, qui restent la référence pour les justifications complètes et les numéros de FAQ cités. Les rapports de travail sont dans `travail/`.

---

<div class="pb"></div>

# Partie I — Résumé

## I.1 La chaîne des douze énigmes

| N° | Titre | Résultat | Ce que ça apporte à la suite | Coordonnées | Confiance |
|---|---|---|---|---|---|
| 1 | In principio | Épée sur l'Europe : garde León–Montségur, pommeau Valence, lame Valence → Urquhart ; croisement dans les Pyrénées | La **lame** (axe nord-sud) et le point Urquhart ; la garde est redéployée en E4 puis retracée en E7 | 42.828, -0.945 | 90 % |
| 2 | Terra incognita | TROIA NOVA = Londres ; la **Tour de Londres** | Point de départ du tracé d'E6 | 51.5081, -0.0759 | 92 % |
| 3 | Ecce homo | Carré SATOR + TI + LG → **Tintagel** | Point de départ du chemin royal d'E4 | 50.6683, -4.7598 | 95 % |
| 4 | Rex Dei gratia | Tintagel → Silchester (181 milles romains) → **Westminster** | Les quillons déplacés sur cet axe ; confirme l'unité « milia » | 51.4994, -0.1273 | 85 % |
| 5 | Lux in tenebris | STANENGES (table de Winchester) = **Stonehenge** ; **Carnac** (décimales de π) | La droite Carnac–Stonehenge = « le royaume » (E9) ; π reviendra en E11 | 51.1789, -1.8262 / 47.593, -3.080 | 95 % |
| 6 | Libera nos a malo | 4 C : Clermont → Cluny → Cîteaux → Clairvaux (≈ 341 km) → **Sainte-Chapelle** (341,9 km de la Tour de Londres) | La distance **341 km** (E9) et le « lieu très saint » (E7, E8) | 48.8554, 2.3450 | 90 % |
| 7 | Sub rosa | Bayeux (Dol, Conan) + REDNES → **nouvelle garde** Sainte-Chapelle → Rennes → Brocéliande → Lorient | La « garde » dont l'intersection avec le royaume sert en E9 | 47.748, -3.37 | 78 % |
| 8 | Ultima cena | Tour de **Lincoln** (Dean's Eye, Bishop's Eye) ; 18 pétales × an 37 = 666, au carré, en pieds romains depuis l'île de la Cité vers Jérusalem → **Payns** (Hugues de Payns) | Hugues + Lincoln = **Hugues d'Avalon**, né dans le donjon d'Avalon : première désignation de la zone finale, indépendante du calcul 666 | 48.383, 3.975 | Lincoln 90 %, Hugues d'Avalon 98 %, calcul 666 → Payns 40 % |
| 9 | Noli me tangere | Narrateur = **Bayard** ; croisée garde × royaume (forêt de Camors) + 341 km vers l'est → **Chartres** (Chambord 20 %) | Le narrateur fixe le « lieu du dernier chevalier » (E11) et « le jour dernier » (E12) | 48.4478, 1.4875 | Bayard 60 %, Chartres 60 % |
| 10 | Omnia vincit amor | Nappe = SCOTLAND ; **Eilean Donan** (FAC ET SPERA) ; Règle du Temple, 10e père = Châlons ; ROMAMOR + C + IEH = **MACHRIE MOOR** (Arran) ; D ≈ 193,1 km | La « même distance » d'E11 ; la numérotation des cercles (1-5, 11) décode l'enluminure 11 | 57.2740, -5.5161 → 55.5408, -5.3137 | 65 % |
| 11 | Consummatum est | Montsalvage = **Saint-Palais** (armes de Navarre) ; 193,1 × π = 606,7 km au cap 65° → château Bayard → **tour d'Avalon** ; π seul multiplicateur compatible (16 et 31 éliminés) ; angle non dérivé | Le « chemin de rempart » de l'énigme 12 | 43.3292, -1.0325 → 45.4291, 6.0308 | 58-60 % |
| 12 | Ad vitam aeternam | Chemin de rempart = tour d'Avalon ; clairière de carrefour visible du rempart, ruisseau, grande roche, 10 pas N + 10 pas E, souche, 8 pas vers le soleil levant du 30 avril 1524 | Le point de fouille | voir § I.2 | zone 65 %, point < 30 % |

Enchaînement logique (chaque flèche = « est nécessaire pour ») :

![Chaîne des énigmes](images/schema_00_chaine_enigmes.png)

**Contre-vérification des énigmes 7 à 11** (15 oct. 2026, rapports `travail/A12` à `A16`, synthèse `travail/A17_synthese_contre_verification_7_11.md`). Aucune solution concurrente ne fait mieux sur aucune des cinq énigmes, mais la chaîne E8 → E11 prise maillon par maillon ne vaut pas plus de ≈ 15 %. La zone d'Avalon tient par la convergence de trois voies peu corrélées : Hugues de Lincoln = Hugues d'Avalon (E8, indépendant du calcul 666) ; « aux portes d'Avalon » (texte d'E12) ; D(E10) × π depuis Saint-Palais = château Bayard à 0,02 % (≈ 4 % de hasard si π et Bayard sont fixés a priori). Saint-Palais vient du dépôt public guuigs (Discord), pas d'une découverte indépendante. Les convergences sont détaillées à la fin du volet A (partie II).

<div class="pb"></div>

## I.2 Points de fouille, par ordre de confiance

Le mode d'emploi est le même pour chaque candidat : au carrefour, suivre le ruisseau à gauche jusqu'à une grosse roche mouillée qui barre le passage ; de la roche, 10 pas au nord puis 10 pas à l'est jusqu'à une grosse souche ; de la souche, 8 pas au cap **63,5° vrai** (soleil levant du 30 avril 1524, dernier jour de Bayard ; boussole ≈ 61° après déclinaison), soit au total **≈ 10 m au nord et 13 m à l'est de la roche** avec un pas de 0,75 m (20 m N / 25 m E avec un pas romain de 1,48 m) ; creuser à 40 cm. Variante pour le dernier cap : plein est (90°) si « le jour dernier » est le Jugement dernier. Seconde variante, issue du ciel de l'enluminure 9 (rapport `travail/A24_livres_et_ciel.md`, 15 %) : cap 315° ou 0° si « le jour dernier » se lit comme un jour de la semaine reporté sur la rose des vents de la carte, soit un écart d'environ 10 m (pas de 0,75 m) à 19 m (pas de 1,48 m) ; sonder dans l'ordre 63,5°, 90°, 315°, 0°. Le pommeau réel de l'épée (rapport `travail/A23_pommeau_reel.md`) confirme une boussole à huit directions N-E-S-O, ce qui va dans le sens d'un cap réglé sur une direction de la rose.

La grande roche a été cherchée dans les nuages de points LiDAR HD (rapport `travail/A11_lidar_roche.md`) : aucun bloc isolé n'y est visible, mais les marches rocheuses du lit (cascades, ressauts de 2 à 4 m) le sont, et ce sont elles qui servent de roche supposée. Le statut foncier de chaque carrefour a été vérifié (rapport `travail/A10_statut_foncier.md`) : seul K4 est en forêt communale et seul N1 est sur une parcelle communale ; K1 et K2 sont sur des parcelles privées, ce que l'auteur exclut en principe (« pas sur un terrain privé »). Les coordonnées sont précises au mètre **une fois la roche identifiée sur place** ; tant qu'elle ne l'est pas, l'erreur est de 50 à 300 m le long du ruisseau.

| Rang | Carrefour (clairière) | Coordonnées du carrefour | Point de fouille estimé | Confiance | Pourquoi |
|---|---|---|---|---|---|
| **1** | **K1**, carrefour de trois sentiers en forêt au-dessus du ravin du ruisseau de Rebouchet, à côté de la tranchée déboisée de la ligne à haute tension | **45.42337 N, 6.04166 E** | **45.42373 N, 6.04419 E** (roche = cascade de 3,6 m en lit rocheux ouvert à 45.42364, 6.04402, 190 m en amont du point du ruisseau face au carrefour) ; variantes : 45.42297, 6.04486 (ressaut de 2,8 m à 45.42288, 6.04469, 290 m en amont, avec un objet de 1,4 m de haut à 5 m N / 9,5 m E qui ressemble à une souche) ; 45.42505, 6.04092 (ressaut de 3,8 m à 45.42496, 6.04075, 150 m en aval) | 25 % | le ravin est le seul ruisseau visible du chemin de ronde sur toute sa longueur (740 m) dans la direction du soleil du matin (cap 118-127°) ; clairière permanente ; 1,06 km = « quelques encablures » ; repères LiDAR les plus nets des trois ravins ; **mais** parcelles privées (B 594, B 546, B 668), maison la plus proche à 161 m |
| **2** | **K4**, carrefour de trois chemins en haut du vallon de Rebouchet | **45.41707 N, 6.05150 E** | **45.41686 N, 6.05140 E** (roche = ressaut de 4 m à 45.41677, 6.05123, 40 m du carrefour) ; variante 45.41687, 6.05062 (cascade de 9 m à 45.41679, 6.05045, 90 m en aval) | 20 % | **seul carrefour en forêt communale (Pontcharra, ONF)**, parcelle communale à 46 m ; aucun bâtiment à moins de 618 m ; visible du rempart (marge 0,7 m) ; cap 130° ; **mais** 2,1 km, forêt sans trouée, ravin fait d'une succession de cascades (la « grosse roche » n'y est pas unique) |
| **3** | **N1**, carrefour de deux chemins et un sentier, 350 m au-dessus de K4 | **45.41630 N, 6.05584 E** | **45.41648 N, 6.05636 E** (roche = ressaut de 1,8 m à 45.41639, 6.05619, au pied d'une cascade sèche à 97 %, 40 m en amont) | 15 % | **parcelle communale en pleine propriété** (B 2303 « L'Adret », forêt ONF), ruisseau à 4 m, bâtiment à 823 m, visible (marge 3,1 m), cap 126° ; **mais** 2,4 km de la tour, 945 m d'altitude |
| **4** | **K2**, croisée à quatre branches de la piste forestière, où un ruisseau intermittent traverse la piste | **45.42204 N, 6.04783 E** | **45.42189 N, 6.04661 E** (roche = ressaut de 2,8 m à 45.42181, 6.04644, 92 m en aval du point face au carrefour) | 10 % | seule croisée à quatre branches (plan de l'enluminure 11), bâtiment le plus proche à 345 m, visible, cap 120° ; **mais** parcelles privées, ruisseau non référencé, et le ressaut « 65 m en aval » retenu auparavant était un artefact du MNT (remblai de la piste) |
| 5 | K3, lisière du vallon du Tapon | 45.43359 N, 6.04490 E | 45.43386 N, 6.04470 E (roche supposée 45.43377, 6.04454) | 5 % | dans l'axe du soleil levant du 30/04/1524 ; mais ZNIEFF 1, zone agricole sensible, parcelles privées, maison à 142 m |
| 6 | K6, ruisseau de la Perrière / le Rochat | 45.41428 N, 6.03015 E | 45.41465 N, 6.03057 E (roche supposée 45.41456, 6.03041) | 3 % | ruisseau à 37 m, lieu-dit « Rochat » ; versant ouest, indivision privée |
| 7 | K5, « Le Vivier », bord NE de l'étang d'Avalon | 45.42898 N, 6.03404 E | 45.42680 N, 6.03745 E (roche supposée 45.42671, 6.03729, exutoire du ravin vers l'étang) | 1 % | lieu-dit « Le Chêne, la Roche et le Vivier » et parcelles communales ; mais ENS, zone humide du PLU (affouillements interdits), ZNIEFF 1, abords du monument historique, maisons à moins de 100 m |
| 8 | Zone Winchester → Urquhart (si Montsalvage = Winchester) | château d'Urquhart, 57.3241 N, -4.4420 E | non déterminable | 5 % | l'écu de l'enluminure 10 est celui de Winchester, mais il n'est pas « à dextre du cheval » et la distance d'E10 ne mène nulle part |
| 9 | Zone Avallon (Yonne) | 47.49 N, 3.91 E | non déterminable | 3 % | homonymie ; aucune convergence avec E8-E11 |

Ordre de visite recommandé (les quatre premiers candidats sont sur le même versant, en montant) : depuis la Rue du Rempart (45.42977, 6.03118), monter vers le sud-est par les chemins qui longent le ravin (hameau du cimetière, puis forêt) jusqu'à **K1** ; descendre au ruisseau (64 m au nord-est), le **remonter** sur 190 m jusqu'à la cascade en lit rocheux ouvert (45.42364, 6.04402), puis 100 m de plus jusqu'au ressaut et à l'objet-souche (45.42288, 6.04469) ; sinon redescendre 150 m sous le point de départ jusqu'à la zone de cascade (45.42496, 6.04075). Continuer par la piste jusqu'à **K2** (500 m) et son ressaut 92 m en aval. Monter ensuite à **K4** (1,1 km de plus par la piste) et à **N1** (350 m au-dessus). Là où une grosse roche mouillée barre effectivement le passage, appliquer le vecteur des pas en recalant sur la souche réelle. Y aller après plusieurs jours de pluie, le matin : les ruisseaux sont intermittents.

---

<div class="pb"></div>

# Partie II — Comprendre la solution, indice par indice

La chasse fonctionne en deux temps, et cette partie est découpée de la même façon :

- **Volet A — de l'Europe à un monument (énigmes 1 à 11).** Chaque énigme produit un lieu ou un tracé à l'échelle du continent. Prises une à une, elles ne désignent qu'une région. Enchaînées, elles aboutissent à un monument précis : la **tour d'Avalon** à Saint-Maximin (Isère), en bord du village de Pontcharra.
- **Volet B — du monument au trou (énigme 12).** À partir du « chemin de rempart » de la tour, l'énigme 12 décrit un itinéraire à l'échelle du mètre : clairière, ruisseau, grande roche, souche, huit pas.

![Carte générale](images/carte_01_europe_tous_traces.jpg)

*Carte 1 — Tous les tracés des énigmes 1 à 11. L'étoile dorée est la tour d'Avalon, point d'arrivée de l'ultime traversée (trait noir).*

---

<div class="pb"></div>

## Volet A — De l'Europe à un monument (énigmes 1 à 11)

### Énigme 1 — In principio : l'épée posée sur l'Europe

**Le texte.** La Dame du Lac forge une épée « à même le continent » : la garde part de « la belle lionne de León », les quillons vont « à l'Est entre l'Aragon et le Midi, jusqu'à près de 11 lieues vers le Couchant depuis Rennes-le-Château, dans ce château où brûle la mémoire du pays cathare » ; le pommeau est « au Sud, dans les terres du Cid » ; la lame « née dans le tombeau de Pyrène » monte jusqu'à « l'une de ces ruines de la poésie écossaise, bordant le Loch Nis ».

**La résolution.**

- Belle lionne de León = la cathédrale de León, surnommée *Pulchra Leonina*.
- Château cathare à 11 lieues à l'ouest de Rennes-le-Château = **Montségur** (35,6 km ; 11 lieues de Paris = 35,7 km, écart 0,3 %).
- Pommeau = cathédrale de **Valence**, où le Cid devint prince, bâtie sur une mosquée, qui conserve le Santo Cáliz et possède la Porte des Apôtres.
- Pointe = château d'**Urquhart**, ruine au bord du Loch Ness, où saint Columba arrêta le monstre.
- La garde León–Montségur et la lame Valence–Urquhart se croisent à 42.83 N, 0.94 O, en plein cœur des Pyrénées : le « tombeau de Pyrène », confirmation interne.

**Ce que ça apporte.** Une région seulement (l'épée couvre l'Europe de l'Ouest), mais deux objets réutilisés : la **lame** comme axe, et la **garde**, que les énigmes 4 et 7 déplacent. L'enluminure 1 montre la même géométrie en pointillés sur une carte rouge de l'Europe.

![Enluminure 1](../Photos/enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg)

<div class="pb"></div>

### Énigme 2 — Terra incognita : Londres et sa Tour

**Le texte.** Une charade en neuf parties, « dit LAC », puis « Au centre, dès Guillaume, la Tour-Krak boréale s'éleva, et les joyaux du trône ».

**La résolution.** Les initiales des neuf réponses (Troie, Richard, Octave, Icare, Alexandre, Noé, Odyssée, Vercingétorix, Auguste) donnent **TROIA NOVA**, la Nouvelle Troie fondée par Brutus, descendant d'Énée : **Londres**. Au centre, la Tour-Krak bâtie dès Guillaume le Conquérant, qui abrite les joyaux de la Couronne : la **Tour de Londres** (White Tower).

**Ce que ça apporte.** Un lieu ponctuel, la **Tour de Londres**, utilisé comme point de départ du tracé de l'énigme 6. L'enluminure 2 (tour blanche à quatre tourelles, écu aux trois lions) le confirme.

![Enluminure 2](../Photos/enluminure_02_r1_droite_neuf_chevaliers_tour.jpg)

<div class="pb"></div>

### Énigme 3 — Ecce homo : Tintagel

**Le texte.** Deux couples à nommer (lettres à compléter), puis « Complète le carré, et trouve la place forte (________). Ici, Pendragon conçut son garçon ».

**La résolution.** Les couples sont **T**ristan et **I**seut, **L**ancelot et **G**uenièvre. Le carré de l'enluminure 3 est le carré SATOR dont on n'a gardé que S, R, O, P : les lettres manquantes sont A, T, E, N. TI + LG + ATEN = **TINTAGEL**, huit lettres pour huit cases, et c'est bien là qu'Uther Pendragon conçut Arthur.

**Ce que ça apporte.** Un lieu ponctuel, **Tintagel**, point de départ du chemin royal de l'énigme 4.

![Enluminure 3](../Photos/enluminure_03_r2_gauche_biche_pont_grille.jpg)

<div class="pb"></div>

### Énigme 4 — Rex Dei gratia : le chemin royal

**Le texte.** Le garçon « fit halte par deux fois » : « quérir l'anneau du sacre, à 181 milia vers l'orient, puis fit bénir son règne à Thorn Ey. La Dame du Lac déploya les quillons sur ce chemin royal ».

**La résolution.** 181 milles romains = 268,2 km. À 269,0 km à l'est de Tintagel se trouve **Silchester**, où Geoffroy de Monmouth fait couronner Arthur ; on y a trouvé en 1785 l'anneau de Silvianus, la bague romaine qui inspira Tolkien et que l'enluminure 4 montre suspendue à la garde. Thorn Ey = Thorney Island, l'île de **Westminster**. Les trois points sont alignés (azimut 72°).

**Ce que ça apporte.** Un tracé, Tintagel → Silchester → Westminster, sur lequel la garde de l'épée est redéployée. Il valide aussi l'usage des unités romaines (milia, puis pieds en E8 et stades en E12).

![Enluminure 4](../Photos/enluminure_04_r2_droite_serpent_couronne_saint.jpg)

<div class="pb"></div>

### Énigme 5 — Lux in tenebris : Stonehenge et Carnac

**Le texte.** Vingt-quatre compagnons autour d'une « table en bois parfaitement ronde, à la décimale près », deux lignes de codes, « ηὕρηκα ! », et « de l'Armorique à la Bretagne, sur ces pierres, je bâtirai mon royaume ».

**La résolution.**

- Première ligne : chaque paire `chevalier.lettre` renvoie aux 24 noms peints sur la **Table ronde de Winchester** ; on lit **STANENGES**, nom médiéval de **Stonehenge**.
- Seconde ligne : les décimales de π (eurêka d'Archimède, « à la décimale près ») converties en lettres donnent **CARNAC**.

**Ce que ça apporte.** Un tracé, la droite **Carnac → Stonehenge**, qui est « le royaume » croisé en E9. π reviendra en E11 (« très parfaitement »), et la Table de Winchester y est « la même Table ronde ».

![Enluminure 10](../Photos/enluminure_10_r5_droite_cheval_blanc_soleil_menhirs.jpg)

<div class="pb"></div>

### Énigme 6 — Libera nos a malo : les 4 C et la Sainte-Chapelle

**Le texte.** « Tu as les 4 C, relie-les une à une. Depuis la tour-Krak, en passant par le champ de bataille, parcours la même distance, jusqu'à te recueillir dans ce lieu très Sainte. »

**La résolution.** L'enluminure 7 montre Urbain II (mitre MXCV, 1095), les clochers de Cluny et la mort d'Harold à Hastings. Les 4 C de la réforme monastique sont **Clermont, Cluny, Cîteaux, Clairvaux** : reliés dans l'ordre, ils font **341 km**. Depuis la Tour de Londres (tour-Krak, E2), en passant par Battle (le champ de bataille d'Hastings), 341 km mènent à la **Sainte-Chapelle** de Paris (341,9 km, écart 0,15 %, Battle à 0,4 km de la droite). Le « e » de « Sainte » est volontaire.

**Ce que ça apporte.** Un lieu, la **Sainte-Chapelle** (départ d'E7, « île sainte » et « fleur de Patmos » d'E8), et une distance, **341 km**, réutilisée en E9.

![Enluminure 7](../Photos/enluminure_07_r4_gauche_moulin_harold_1066.jpg)

![Clochers de Cluny](images/clochers_comparaison_cluny.jpg)

*Les trois clochers peints derrière le plateau sont, dans l'ordre, la Tour des Fromages, le clocher de l'église Notre-Dame et le clocher de l'Horloge de l'abbatiale, tous trois à Cluny : l'image fixe ce C sans ambiguïté (détail dans le fichier de l'énigme 6).*

<div class="pb"></div>

### Énigme 7 — Sub rosa : la nouvelle garde

**Le texte.** « Bayeux Evad.Ecfv » puis « Depuis le lieu très saint, suis la déroute devant le Conquérant, et trace la nouvelle garde. Elle s'achève à l'Orient, à travers les bois qui mènent à la cité de l'Autre Monde. »

**La résolution.** Les initiales sont celles de la scène 18 de la tapisserie de Bayeux (*Et venerunt ad Dol et Conan fuga vertit*), suivie du mot **REDNES** : Rennes. La nouvelle garde est la droite **Sainte-Chapelle → Rennes**, prolongée : elle traverse **Brocéliande** (Paimpont à 1 km, les bois de l'Autre Monde) et arrive à **Lorient**, « l'Orient ».

**Ce que ça apporte.** Un tracé, « la garde » que l'énigme 9 croise avec le royaume. Son azimut est parallèle à la première garde et perpendiculaire à la lame : c'est bien la garde déplacée.

![Enluminure 6](../Photos/enluminure_06_r3_droite_tente_cerf_balance.jpg)

![Carte détail](images/carte_02_detail_manche_bretagne_paris.jpg)

*Carte 2 — Détail des énigmes 2 à 9 : chemin royal (vert), royaume Carnac–Stonehenge (cyan), Tour de Londres → Battle → Sainte-Chapelle (bleu pointillé), nouvelle garde (violet), Cité → Payns (brun), croisée → Chartres (rose).*

<div class="pb"></div>

### Énigme 8 — Ultima cena : Lincoln, Payns, et le nom d'Avalon

**Le texte.** La plus haute tour aux deux yeux ; « Compte les pétales de la fleur de Patmos, et l'an de grâce qui vit mourir le numéro 1. Multiplie-les au carré [...] et depuis l'île sainte, en mesure de pèlerin, marche vers la Jérusalem terrestre. Tu trouveras l'humble serviteur du Graal. »

**La résolution.**

- La tour : la cathédrale de **Lincoln**, plus haut édifice du monde jusqu'en 1548, dont les deux rosaces s'appellent Dean's Eye et Bishop's Eye (enluminure 12 : tour en construction, œil rouge et œil vert).
- La fleur de Patmos : la rose de l'Apocalypse de la Sainte-Chapelle, **18 pétales** (6 + 12 ; compatible avec les photos, mais 12 ou 36 se défendent aussi). Le numéro 1 : **Tibère**, mort en l'an **37** (Luc 3,1). 18 × 37 = **666**, au carré pour les deux bêtes.
- En pieds romains (le pas du pèlerin vaut cinq pieds), 666² pieds = 131,2 km depuis l'île de la Cité vers Jérusalem : on arrive à **Payns**, patrie d'**Hugues de Payns**, fondateur des « pauvres chevaliers du Christ ». Réserve : le point d'arrivée est à 1,4 km de la droite, soit 1,06 % de la distance, juste au-dessus de la tolérance de 1 % ; compté en coudées, le même 666² tombe mieux sur Clairvaux (0,50 %), écarté seulement parce qu'il est déjà l'un des 4 C.
- La FAQ demande de concaténer ce qu'on identifie dans l'énigme et dans l'enluminure 12 : **Hugues + Lincoln = saint Hugues de Lincoln, dit Hugues d'Avalon**, né dans le donjon d'Avalon (Saint-Maximin, Isère).

**Ce que ça apporte.** C'est l'énigme qui nomme la **zone finale** pour la première fois, par un chemin indépendant du tracé d'E11. Lincoln et Hugues d'Avalon sont solides ; le calcul qui mène à Payns l'est beaucoup moins, mais il n'est pas nécessaire pour arriver à Avalon. L'énigme 12 parlera de « l'épée aux portes d'Avalon ».

![Enluminure 12](../Photos/enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg)

<div class="pb"></div>

### Énigme 9 — Noli me tangere : le narrateur et le cinquième C

**Le texte.** Le roi meurt trahi ; le narrateur « jure de garder l'objet », « un millénaire a passé », il se souvient « du prix de la trahison, et sa couleur », et transformera « ce jour de honte en jour de gloire ». Puis : « j'arrivai à la croisée des chemins, entre la garde et le royaume, et parcourus la même distance des 4 C, vers l'Est, jusqu'à l'avant-dernier C ».

**La résolution.**

- Le narrateur écrit vers 1500-1550, mille ans après Arthur, avant la chute de la flèche de Lincoln (1548). Chevalier « sans reproche », mort face à une trahison : **Pierre Terrail de Bayard**, le « dernier chevalier », né au château Bayard près de Pontcharra, mort le **30 avril 1524**.
- La croisée garde (E7) × royaume (E5) tombe en forêt de **Camors** (Morbihan). 341 km vers l'est : la cathédrale de **Chartres** (340,3 km), un C, dont le labyrinthe est la lettrine de l'énigme.

**Ce que ça apporte.** Le **narrateur**, qui donne le « lieu du dernier chevalier » d'E11 (château Bayard) et le « jour dernier » d'E12 (30 avril 1524). Chartres est le cinquième C ; le sixième sera sur la route d'E11. Réserves : Bayard est le seul candidat compatible avec toutes les FAQ, mais la FAQ 8 laisse penser que le « dernier chevalier » et le narrateur pourraient être deux personnes ; Chambord, à la même distance, reste un rival (20 %).

![Enluminure 8](../Photos/enluminure_08_r4_droite_geant_trois_tetes_jupiter.jpg)

<div class="pb"></div>

### Énigme 10 — Omnia vincit amor : l'Écosse et la distance

**Le texte.** Le roi rejoint en barque « le château de la gardienne de lumière » ; « Rome et Amour, nomme-les » ; « la Terre du 10e père » ; « le nom de Dieu, ses trois premières lettres » ; « sur l'île au sud, elles entouraient le roi, parmi ses fiers aïeux. Compte-les, et mesure la distance qui les sépare de la gardienne ».

**La résolution.**

- La nappe de l'enluminure 5 reproduit le vitrail du Zodiaque de Chartres ; les mois et signes remplacés par un sablier ou une étoile donnent **SCOTLAND**.
- La bannière FAC ET SPERA est la devise du clan Matheson, fondateur d'**Eilean Donan**, îlot jadis accessible seulement en barque.
- ROMAMOR (le palindrome ROMA–AMOR) + C (Châlons, 10e père de la Règle du Temple, texte français) + IEH (Iehova) = **MACHRIE MOOR**, anagramme exacte, cercles de pierres de l'île d'**Arran**, plein sud d'Eilean Donan, autour du « siège de Fingal ».
- Eilean Donan → Machrie Moor : **193,1 km**.

**Ce que ça apporte.** La « même distance » de l'énigme 11. Et un détail qui sert dans le volet B : les cercles de Machrie Moor sont numérotés **1 à 5 et 11**, ce qui décode les chiffres 1, 3, 5 et « ? » de l'enluminure 11.

![Enluminure 5](../Photos/enluminure_05_r3_gauche_table_blasons_musicien.jpg)

<div class="pb"></div>

### Énigme 11 — Consummatum est : l'ultime traversée vers Avalon

**Le texte.** « Il est temps de suivre l'angle du dernier chevalier, et de lever l'ancre, depuis Montsalvage, en laissant le palais s'éloigner à l'horizon. Monte à bord de la barque, parcours la même distance, 1F' fois très parfaitement, et prépare l'obole pour ton ultime traversée. »

**La résolution.**

- Montsalvage, « l'ancienne capitale » dont « l'écu se dresse à dextre du cheval » (coup de pouce officiel de la FAQ 8) : **Saint-Palais**, ancienne capitale de Basse-Navarre. Sur le frontispice, à droite du cheval noir (vu du spectateur), se dresse un écu rouge vide ; le cheval porte une chaîne d'or au cou et une pierre verte est posée sous l'écu : ce sont les trois meubles des armes de Navarre (gueules, chaînes d'or, émeraude en cœur), à recomposer. Réserve : pris à la lettre, « à dextre du cheval » convient mieux à l'autre cheval du parchemin (enluminure 10), qui montre son flanc droit et porte l'écu de Winchester ; mais Winchester ne mène à aucune arrivée cohérente. Appui indépendant pour Saint-Palais : il est à 0,2 km de la lame de l'épée d'E1 (Valence → Urquhart), seule « ancienne capitale » testée à moins de 6 km.
- La même distance = 193,1 km ; « très parfaitement » = **π** (la table « parfaitement ronde, à la décimale près » d'E5) : 606,7 km. Les autres lectures du symbole « 1F' » (16 en grec, 31 en hexadécimal, 1,6, φ) mènent hors de la carte ou nulle part.
- L'angle du dernier chevalier : depuis Saint-Palais, le **château Bayard** est à 606,6 km au cap 65°. La droite, prolongée « très finement » d'un kilomètre, passe par la **tour d'Avalon**. **Point faible principal de toute la chaîne** : cet angle est déduit de l'arrivée et non calculé ; environ 24 000 essais de dérivation (compte de Machrie Moor, enluminure 11, droites de la chasse, Table de Winchester, pommeau, rose des vents ; rapports A18, A20, A21, A22) n'ont rien donné au-delà du hasard.

**Ce que ça apporte.** Le **monument** : la tour d'Avalon, donjon des seigneurs d'Avalon, lieu de naissance d'Hugues d'Avalon (E8), sur la commune natale de Bayard (E9). C'est le « chemin de rempart » d'où part l'énigme 12.

![Enluminure 11](../Photos/enluminure_11_r6_gauche_dragon_blanc_pierres_mage.jpg)

<div class="pb"></div>

### Pourquoi la tour d'Avalon et pas ailleurs : les convergences

Aucune énigme seule ne prouve la tour, et la chaîne E8 → E11 prise maillon par maillon reste fragile. Ce sont plusieurs chemins, en partie indépendants, qui s'y rejoignent :

1. **E11 géométrique** : Saint-Palais, cap 65°, 193,1 × π km, passe à 50 m du château Bayard (maison natale du narrateur) puis par la tour (écart 0,2 %).
2. **E8 onomastique** : Hugues (de Payns) + Lincoln = Hugues d'Avalon, né dans ce donjon.
3. **E12 textuel** : « laissé son épée aux portes d'Avalon » ; Avalon est le toponyme réel du lieu, et l'enceinte de 1266 avait littéralement deux portes.
4. **E9 biographique** : le narrateur Bayard est né à un kilomètre. (Le soleil se lève au cap 64,7° à Saint-Palais le 30 avril 1524, son dernier jour, proche de l'angle d'E11 ; mais la FAQ 8 exclut une dérivation de l'angle par la biographie : simple coïncidence.)
5. **Externe** : en juin 2026, l'auteur confirme que plus de vingt joueurs ont trouvé le rempart et que trois équipes sont à moins de 150 m du coffre.

Les deux solutions de repli (Winchester → Urquhart si Montsalvage est Winchester ; Avallon dans l'Yonne par homonymie) ne bénéficient d'aucune de ces convergences.

---

<div class="pb"></div>

## Volet B — Du monument au trou (énigme 12)

### Le texte

> Dieu sut se montrer favorable ; dix stades romains séparaient les troisième et onzième. Le roi avait rejoint les fées, et laissé son épée aux portes d'Avalon. [...] J'ai fait une dernière veille au chemin de rempart, et l'endroit m'est apparu au matin, illuminé par l'astre glorieux qui magnifiait le ruisseau. Dans la clairière, à la jonction des chemins, j'ai suivi à senestre les eaux enchantées jusqu'à la grande roche, puis fis dix pas au nord, autant à l'est. Arrivé à la souche-majesté, je fis huit derniers pas, et ma boussole suivait le jour dernier. Là, tu trouveras la coupe du charpentier.

![Enluminure 9](../Photos/enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg)

*Enluminure 9 — la source, la coupe du charpentier (le trésor) et les six symboles du ciel.*

L'énigme se lit comme une **suite de repères emboîtés**, chacun plus petit que le précédent :

| Étape | Repère | Échelle | Comment on le trouve | État |
|---|---|---|---|---|
| B1 | Le chemin de rempart | monument | Arrivée d'E11 : la tour d'Avalon et la Rue du Rempart qui longe la motte | solide (70 %) |
| B2 | La clairière à la jonction des chemins | 100 m | Vue depuis le rempart, le matin, vers un ruisseau qu'éclaire le soleil ; critères des FAQ ; analyse terrain IGN et statut foncier | quatre carrefours candidats sur le même versant |
| B3 | La grande roche | 10 m | À gauche en suivant le ruisseau depuis le carrefour ; roche mouillée qui barre le passage | marches du lit repérées au LiDAR, non vues |
| B4 | La souche-majesté | 1 m | 10 pas au nord puis 10 pas à l'est de la roche | non vue |
| B5 | Le coffre | 1 m | 8 pas depuis la souche vers le soleil levant du 30 avril 1524 | calculé (coordonnées en § I.2) |

### B1 — Le chemin de rempart : la tour d'Avalon

La tour (45.4291 N, 6.0308 E) a été rebâtie en 1895 sur les ruines du donjon des seigneurs d'Avalon, sur une motte ceinte d'un chemin de ronde ; la voie publique **Rue du Rempart** la longe à 80 m. C'est un « chemin d'un mur ou d'une tour », accessible toute l'année, conforme aux FAQ. Le château Bayard est à un kilomètre au sud-ouest sur la même droite d'E11.

![Zone finale](images/carte_03_zone_avalon.jpg)

*Carte 3 — La tour d'Avalon (étoile), la droite d'E11 (noir), le cercle de 1,5 km, la direction du soleil levant du 30 avril 1524 (orange), les carrefours candidats (bleu) et les points de fouille estimés (rouge).*

<div class="pb"></div>

### B2 — La clairière : ce que les FAQ imposent, et ce que le terrain permet

Les FAQ de l'auteur donnent une liste de contraintes qui, mises ensemble, filtrent fortement :

- la clairière est **la jonction des chemins**, un seul lieu, encore une clairière aujourd'hui ;
- elle est **dans le champ de vision depuis le chemin de rempart**, très proche, mais le rempart n'est pas l'un de ses chemins ;
- un **ruisseau** y coule (« les eaux enchantées »), que le soleil du matin éclaire vu du rempart ;
- le coffre est **loin de tout bâtiment**, **sur le domaine public, pas sur un terrain privé**, hors zone protégée ;
- les « troisième et onzième », à 1 850 m l'un de l'autre, se placent **par rapport au rempart avec le ciel pour référence**.

Méthode employée : données IGN complètes (BD TOPO : routes, chemins, hydrographie, végétation, 11 312 bâtiments ; RGE ALTI à 20 m et à 1 m ; LiDAR HD ; orthophotos à 20 cm) dans un rayon de 2,6 km autour de la tour, 598 carrefours testés, calcul de visibilité depuis le chemin de ronde pour chacun, contrôle visuel sur orthophoto et ombrage LiDAR, puis vérification du **statut foncier** de chaque candidat (cadastre, fichiers de la DGFiP, forêts communales ONF, PLU, inventaires et protections naturalistes).

Résultat : **aucun carrefour ne satisfait tous les critères avec marge**. Les critères physiques (ruisseau visible du rempart, soleil du matin, distance) désignent K1 ; le critère foncier désigne K4 et N1, car tout le reste est en forêt privée ; K2, seule croisée à quatre branches, est sur des parcelles privées et a perdu sa « roche » à l'examen du LiDAR brut. Quatre candidats se partagent la confiance, tous sur le même versant au sud-est de la tour, le long du vallon du ruisseau de Rebouchet (coordonnées et points de fouille en § I.2) :

| Candidat | Pour | Contre |
|---|---|---|
| **K1** croisée de 3 sentiers (rang 1, 25 %) | le ravin voisin est le seul ruisseau visible du rempart sur toute sa longueur dans l'axe du soleil du matin ; tranchée déboisée de ligne électrique (clairière permanente) ; 1,06 km ; cascade en lit rocheux ouvert et objet de la taille d'une souche repérés au LiDAR | parcelles privées ; maison à 161 m ; trois branches seulement |
| **K4** croisée de 3 chemins (rang 2, 20 %) | seul carrefour en **forêt communale** (Pontcharra, ONF) ; aucun bâtiment à moins de 618 m ; visible du rempart | 2,1 km ; forêt sans trouée ; le ruisseau est une succession de cascades |
| **N1** deux chemins et un sentier (rang 3, 15 %) | **parcelle communale** en pleine propriété ; ruisseau à 4 m ; roche de 1,8 m à 40 m ; bâtiment à 823 m ; bien visible | 2,4 km de la tour, 945 m d'altitude |
| **K2** croisée à 4 branches (rang 4, 10 %) | ruisseau qui traverse la piste au carrefour ; bâtiment le plus proche à 345 m ; **quatre branches comme la croix de l'enluminure 11** | parcelles privées ; ruisseau non référencé ; le ressaut pris pour la roche était le remblai de la piste |

![LiDAR](images/carte_04_lidar_K1_K2.jpg)

*Carte 4 — Ombrage du relief LiDAR : les quatre carrefours, le vallon de Rebouchet, et les marches rocheuses candidates pour la « grande roche » avec les points de fouille correspondants.*

<div class="pb"></div>

### B3 — L'enluminure 11 lue comme un plan de la clairière

L'enluminure 11 est, selon l'auteur, celle qui « aide à placer » une partie des repères de l'énigme 12. Lue à la loupe sur les zooms du 15 octobre, elle montre un **chemin de pierres en croix à quatre bras** autour d'un centre vide, une cascade qui descend de la montagne sur le bras montant, et à droite du carrefour une grosse roche grise isolée marquée « ? ». Quatre pierres portent un R, les autres marques ne sont pas des lettres.

![Enluminure 11 annotée](images/enluminure_11_annotee.jpg)

*Enluminure 11 annotée — lecture retenue : le centre de la croix est la jonction des chemins, le bras montant la cascade (les eaux enchantées), la roche grise « ? » la grande roche.*

Lecture retenue (30 % de confiance, cohérente avec toutes les contraintes FAQ mais non démontrable sur le papier) :

- la croix à quatre bras = la **croisée de quatre chemins** : c'est le principal argument en faveur de K2, seul carrefour à quatre branches, que le statut foncier et le LiDAR ont depuis relégué au 4e rang ;
- le bras montant vers le dragon, avec la cascade = **les eaux enchantées** que l'on suit depuis le carrefour ;
- la roche grise « ? » = **la grande roche**, à côté du carrefour ;
- les chiffres 1, 3, 5 et « ? » suivent la numérotation des cercles de Machrie Moor (1 à 5 et 11, E10), donc « ? » = **11** ; les roches 3 et 11 seraient alors les « troisième et onzième » de même nature à dix stades (1 850 m), la 11e étant celle sur laquelle on marche pour franchir le ruisseau (écharde possible).

Les lettres D et C des rochers du fond et le détail du livre de l'ermite ne sont pas lisibles sur les photos disponibles.

<div class="pb"></div>

### B4 — De la grande roche au coffre

Les trois derniers repères forment un vecteur fixe, quel que soit le carrefour retenu :

1. Depuis la jonction, suivre le ruisseau **à gauche** jusqu'à une **grosse roche mouillée qui barre le passage** (on se mouille les pieds avant la roche, pas après).
2. De la roche, **10 pas au nord, puis 10 pas à l'est** : la **souche-majesté**, grosse souche visible depuis la cache.
3. De la souche, **8 pas « suivant le jour dernier »** : le dernier jour du narrateur, le 30 avril 1524, dont le soleil se lève au cap **63,5° vrai** (boussole ≈ 61° après déclinaison). Cet angle est voisin de celui de l'ultime traversée d'E11, mais la FAQ 8 exclut d'en tirer la dérivation de l'angle : c'est une coïncidence, non une boucle de la chasse. Variantes : plein est (90°) si « le jour dernier » est le Jugement dernier ; 315° ou 0° si c'est un jour de la semaine reporté sur la rose des vents (rapport A24, 15 %). Le cap est insensible au choix du narrateur et du « jour de gloire » : moins de 2 m d'écart sur huit pas (rapports A25, A26).
4. Creuser à environ 40 cm.

![Schéma des pas](images/schema_06_pas_roche_souche_coffre.png)

*Schéma — Avec un pas de 0,75 m, le coffre est à environ 10 m au nord et 13 m à l'est de la grande roche (à 16 m au cap 52°). Avec un pas romain de 1,48 m, doubler : 20 m nord, 25 m est.*

La grande roche n'est sur aucune carte. Elle a été cherchée dans les **nuages de points LiDAR HD** de l'IGN (25 points par mètre carré, 2021) le long des ruisseaux de K1, K2 et K4 : aucun bloc isolé n'y apparaît de façon convaincante, mais le profil du lit, calculé sur les points sol, montre des **marches rocheuses** nettes de 2 à 4 m, qui sont pour une roche « très difficile à manquer » les candidats les plus crédibles. Une souche de 50 cm ne donne qu'un à trois points : le LiDAR ne peut pas la voir, sauf coup de chance.

- **K1** : cascade de 3,6 m en lit rocheux ouvert à 45.42364, 6.04402, 190 m en amont du point du ruisseau face au carrefour ; ressaut de 2,8 m à 45.42288, 6.04469, 100 m plus haut, avec à 5 m au nord et 9,5 m à l'est **un objet de 1,4 m de haut et 1 m de large**, le seul de toute l'étude qui ait les dimensions d'une souche à la bonne place ; zone de cascade à 150 m en aval (45.42496, 6.04075).
- **K4** : ressaut de 4 m à 40 m du carrefour (45.41677, 6.05123) et cascade de 9 m à 90 m en aval.
- **N1** : ressaut de 1,8 m à 40 m en amont (45.41639, 6.05619), au pied d'une cascade sèche.
- **K2** : ressaut de 2,8 m à 92 m en aval (45.42181, 6.04644).

![Orthophoto K1](images/carte_05_ortho_K2_vecteur.jpg)

*Carte 5 — Candidat n° 1 sur l'orthophoto : K1, le ruisseau, la cascade prise pour la grande roche, la souche (10 pas N, 10 pas E), le coffre (8 pas au cap 63,5°), et la variante au ressaut amont avec l'objet ressemblant à une souche. Sous la canopée, rien ne se voit : tout est déduit du relief.*

Les points de fouille qui en résultent, leur classement et l'ordre de visite sont au § I.2.

---

<div class="pb"></div>

# Partie III — Incertitudes et points ouverts

**Solide.** Les lieux des énigmes 2 à 6 (85 à 95 %), l'arrivée à la tour d'Avalon par plusieurs voies convergentes (65 %), la zone (versant sud-est de la tour, vallon de Rebouchet, 65 %), le vecteur roche → coffre (fiable à ± 3 m une fois la roche vue, à la longueur du pas et au cap près).

**Fragile.**

- **Troisième et onzième** (10 stades = 1 850 m) : non démontrés. Lecture retenue (zooms de l'enluminure 11, 15 oct.) : les roches numérotées 3 et « ? » = 11 du plan de la clairière, la 11e étant la grande roche grise à côté du carrefour, la 3e une roche à 10 stades en amont dans l'axe de la cascade (30 %). Autres hypothèses dans l'ordre : stations de la Passion, heures de la parabole des ouvriers de la 11e heure, pierres numérotées ↔ cercles de Machrie Moor, cartes, apôtres. Aucune ne produit deux objets cartographiés à 1 850 m autour de la tour (rapport A9) ; les FAQ indiquent plutôt deux rangs d'une série placée géométriquement depuis le rempart avec le ciel pour référence (cadran à 12 secteurs : 3 et 11 à 120°, rayon 1 068 m, anneau sur lequel K1 est le seul carrefour).
- **Le terrain public** est la contrainte des FAQ qui discrimine le plus : aucun carrefour sur parcelle publique, avec ruisseau, visible et loin des bâtiments, n'existe à moins de 2 km de la tour (rapport A10). Soit l'auteur tolère un bois privé non clos (K1, K2), soit la zone finale est le haut du vallon de Rebouchet (K4, N1), plus loin que « quelques encablures ». Une demande à la mairie de Pontcharra sur la propriété des parcelles du Rebouchet trancherait.
- **La clairière** n'est pas certaine : K1, K4, N1 et K2 se partagent la confiance, car les critères physiques et le critère foncier ne désignent pas le même lieu. Les trois équipes de tête citées par l'auteur sont « à moins de 150 m » du coffre, ce qui est précisément l'ordre d'erreur d'un mauvais choix de carrefour.
- **Le point au mètre près** exige d'avoir vu la grande roche et la souche. Le LiDAR brut ne montre aucun bloc isolé et ne peut pas voir une souche ; les coordonnées du § I.2 supposent la roche sur une marche du lit. Tant qu'elles ne sont pas vues, l'erreur est de 50 à 300 m le long du ruisseau.
- **Angle d'E11** : sa dérivation formelle (65°) n'est pas établie ; il est mesuré sur l'arrivée (circularité reconnue). La FAQ 8 exclut le siège de la Table ronde et la biographie. Environ 24 000 essais ont échoué : ≈ 9 100 à partir du « compte-les » d'E10 et de mesures au rapporteur sur l'enluminure 11 (rapport `travail/A18_angle_E11_derivation.md`), ≈ 7 000 sur les droites de la chasse qui se coupent à Montsalvage (A20), ≈ 1 000 au rapporteur sur la vraie table de Winchester (A21), 7 280 sur le pommeau et la rose des vents (A22). Le pommeau réel (A23) compte environ 50 stries sur sa collerette, ce qui réfute « 72 stries de 5° » ; 9 stries sur 50 donneraient 64,8° (15 %), sans que rien dans E11 ne désigne 9. Les multiplicateurs 16 (ΙϜʹ, Vitruve) et 31 (1F hexadécimal) sont éliminés : leurs distances dépassent la carte. Pistes restantes : photo haute définition de l'enluminure 11 ; photo de face du pommeau pour compter exactement les stries.
- **« Avant-dernier C » sur l'ultime traversée (déclassé)** : l'auteur dit bien « avant-dernier C » dans la FAQ 8 (live du 4 juin 2026, vers 04:59 ; deux transcriptions indépendantes), mais c'est très probablement un lapsus pour « dernier C » (≈ 85-90 %) : il reprend et confirme la question du joueur, et toutes ses autres mentions des C sont cohérentes (rapport `travail/A19_FAQ8_avant_dernier_C.md`). La chaîne E9/E11 n'est pas mise en cause. Passage écouté par l'équipe le 15 oct. 2026 : « avant-dernier C » confirmé à l'oreille, lu comme un lapsus.
- **Livres chiffrés et ciel de l'enluminure 9** (rapport `travail/A24_livres_et_ciel.md`, 15 oct.) : les six livres se lisent I, II, II (enl. 11, en sautoir ; XII possible), III, VI et X (sautoir de Judas) ; lecture retenue en chapitres de Luc 1-2-3-6 (35 %) ou de l'Apocalypse (30 %), sans effet sur E8. Le ciel de l'enluminure 9 se lit au mieux comme un blasonnement par planètes et pierres (35 %) et comme la suite des étapes finales, l'ancre étant la souche et « traverser l'arbre » le contournement de la souche (30 %) ; il ne modifie ni la zone ni le classement des carrefours, et ne fournit qu'une variante de cap pour les huit pas (315° ou 0°, 15 %).
- **Narrateur** : Bayard (60 %) ; la FAQ 8 (« le dernier chevalier… c'est le dernier que le narrateur a pu connaître… non, pas exactement ») suggère que narrateur et dernier chevalier pourraient être deux personnes. La FAQ 8 dit aussi que le narrateur « a écrit des palindromes » et « aime les anagrammes » : lu comme portant sur le parchemin lui-même (carré SATOR, ROMA/AMOR, *In girum imus nocte*, TINTAGEL, MACHRIE MOOR) et non sur la biographie, car sous la lecture biographique aucun candidat ne satisfait les FAQ (rapport `travail/A25_narrateur_palindromes.md`, 70 %). Le « jour de honte » et le « jour de gloire » ont « plusieurs sens de lecture » : lecture à trois niveaux (Passion, Camlann, biographie) ; pour le jour de gloire de Bayard, Mézières 27/09/1521 (45 %) passe devant Marignan (30 %) et le 30/04/1524 (20 %) ; date du parchemin proposée : Vendredi saint 25 mars 1524, sinon vendredi 13 septembre 1521 (rapport `travail/A26_jours_sens_de_lecture.md`, hypothèses non démontrées). Aucune de ces lectures ne change la zone ni le cap des huit derniers pas de plus de 2 m.
- **Les maillons intermédiaires** E8 (18 pétales justifiés à rebours, Payns à 1,06 % latéral) et E9 (narrateur = dernier chevalier ?) sont moins sûrs que les lieux qu'ils désignent.

Pour conclure, il faut soit une visite des marches rocheuses des quatre ruisseaux, soit la validation gratuite à distance proposée par l'auteur (brouillon dans `email_validation_exkalibur.md`), soit de nouvelles photos de l'enluminure 11 (rochers à lettres D et C, livre de l'ermite).

---

# Partie IV — Méthode et sources

Les énigmes 1 à 11 ont été résolues à partir des textes, des enluminures, de la carte et des FAQ 1-7 (transcrites intégralement) et 8, avec des agents indépendants pour les points difficiles (narrateur, Lux in tenebris, 4 C, Sub rosa, Ultima cena, Omnia, Montsalvage, éléments transversaux) puis vérification croisée. L'énigme 12 s'appuie sur les données IGN (BD TOPO complète, RGE ALTI, LiDAR HD rastérisé puis nuages de points bruts, orthophotos 20 cm), sur un calcul de visibilité depuis la tour, sur le cadastre, les fichiers fonciers de la DGFiP, les forêts ONF, les PLU et les inventaires naturalistes (rapports `travail/A10_statut_foncier.md` et `travail/A11_lidar_roche.md`). Le dépôt communautaire public guuigs/exkalibur (vault de Guilhem, juin-octobre 2026) a été consulté pour la FAQ 8 et pour la liste des pistes déjà testées ; ses conclusions ont été re-vérifiées et sont étiquetées comme telles dans les fichiers. Le dossier voisin exkalibur_astra n'a pas été lu.

**Sources des images.** Cartes 1 et 2 : fond OpenStreetMap (© contributeurs OSM, ODbL), tracés géodésiques WGS84. Cartes 3 à 5 : IGN géoplateforme (Plan IGN v2, ombrage LiDAR HD, orthophotos). Statut foncier et nuages de points LiDAR : rapports `travail/A10_statut_foncier.md` et `travail/A11_lidar_roche.md`. Enluminures : photos du parchemin dans `../Photos/`. Les scripts de génération sont dans `travail/scripts/` (`cartes_explication.py`, `enluminure_11_annotation.py`, `schema_chaine.py`) ; la version PDF se produit avec `travail/scripts/md_to_pdf.py 00_SOLUTION_FINALE.md 00_SOLUTION_FINALE.pdf`.
