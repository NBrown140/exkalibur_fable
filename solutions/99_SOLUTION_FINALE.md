# Exkalibur — Solution finale

## La réponse en cinq lignes

1. **Où.** Le coffre est près de la **tour d'Avalon**, à Saint-Maximin (Isère), à côté de Pontcharra, dans la vallée du Grésivaudan entre Grenoble et Chambéry (45.4291 N, 6.0308 E). Plus précisément : dans l'un des vallons boisés qui descendent au levant de la motte, à moins de deux kilomètres de son « chemin de rempart ».
2. **Comment on y arrive.** Les onze premières énigmes se résolvent en traçant des lignes sur une carte de l'Europe : une épée, une garde, un « royaume », des distances. La dernière ligne, « l'ultime traversée » (au cap 65°, décrypté grâce aux pierres de Machrie Moor et à l'enluminure 11), aboutit à la tour. Deux autres indices, indépendants de ces tracés, désignent le même lieu : saint Hugues d'Avalon (énigme 8) et le narrateur, le chevalier Bayard (énigme 9), que sa première biographie (1525) fait naître « auprès d'ung chasteau royal dict Avalon ».
3. **Le mode d'emploi final.** L'énigme 12 ne se résout pas avec des données de terrain, mais avec les résultats des onze premières énigmes et les éléments qui traversent tout le parchemin : c'est la fin d'un récit, qui boucle la boucle. Son premier paragraphe décrit la zone phrase par phrase. L'auteur impose un ordre : le point de départ, le chemin de rempart de la tour ; puis les « troisième et onzième », séparés de dix stades romains (1 850 m) ; puis la clairière ; le ciel ne désigne que le côté du matin. Les troisième et onzième sont les **chapitres III et XI du *Roman de la Rose*** traduit par Marteau, un livre que le parchemin cite deux fois (l'énigme 7 au chapitre XIII, l'énigme 12 dès sa première phrase au chapitre XI) : la porte du mur du verger, et la fontaine sous le pin que le soleil du matin fait briller. **L'épée**, « la dernière clé », place le troisième : sa dernière pose, l'ultime traversée, finit « aux portes d'Avalon », à la porte ouest de l'enceinte de 1266, Rachestia, située sur le cadastre de 1838. Le onzième est à dix stades de cette porte, du côté du matin, là où un ruisseau croise une jonction de chemins : il n'y en a qu'une. De la jonction, on suit l'eau jusqu'à la grande roche ; dix pas au nord, dix à l'est, la souche-majesté ; huit pas, probablement vers l'est ; le coffre à 40 cm, sans détecteur.
4. **Point de fouille.** Un seul candidat sort de cette règle : le carrefour **K7** (45.41856 N, 6.04873 E), sur la fourche du ruisseau de Rebouchet, à 1 844 m de la porte, avec une plate-forme de sol nu visible du ciel et un accès public. La droite Tintagel → Avalon, prolongée de dix stades, y arrive aussi. Il est à 30 %, pas davantage : la grande roche et la souche n'ont pas été vues. Le relief le cache du rempart, mais aucune clairière de la zone n'a son sol visible du rempart : le « champ de vision » de l'auteur est le panorama. On ne creuse pas sans la souche ; la capture vue du ciel se soumet d'abord à l'auteur, gratuitement.
5. **Confiance.** Zone de la tour d'Avalon : 60 à 65 %. Narrateur Bayard : 55 à 60 %. Résolution de l'énigme 12 par le parchemin et les énigmes 1 à 11, non par le terrain : 90 %. Troisième et onzième = chapitres III et XI du *Roman de la Rose* : 45 %. Troisième = porte Rachestia : 40 %. K7 comme clairière : 30 %. Huit pas vers l'est : 55 %. Aucun autre point au-dessus de 10 %. Le énigme 12 détaille ces estimations.

---

## Comment lire ce dossier

Le dossier tient en quatorze fichiers, chacun en Markdown et en PDF tiré du même texte. `00_Intro` présente le défi, son matériel en images entières et les fils qui traversent tout le parchemin, dont le zodiaque qui relie les textes aux enluminures. Celui-ci, `99`, est la solution complète : il se lit seul, explique pourquoi la chasse mène à la tour d'Avalon, rassemble les fils transversaux et fait le bilan. Entre les deux, les fichiers `01_…` à `12_…` traitent chacun une énigme, toujours dans le même ordre :

1. la photo du texte original et sa transcription mot pour mot (les retours à la ligne de la calligraphie ne sont pas conservés ; la photo fait foi) ;
2. l'enluminure, associée au texte par le zodiaque (§ I.3) ;
3. les **éléments utilisables** : ce que donnent le texte, l'enluminure et les fils transversaux, en un tableau ;
4. l'**interprétation** : comment ces éléments se combinent ;
5. la **solution** : le résultat, ses coordonnées, ce qu'il transmet aux énigmes suivantes, une carte sommaire qui réunit les éléments utiles, puis les limites et la confiance ;
6. au besoin, une annexe de mesures et de contrôles.

Les réponses de l'auteur sont notées `FAQ07-019` (FAQ n° 7, question 19) ou `L971` (ligne de la transcription de la FAQ 8), et les rapports de travail A1 à A77 (dans `travail/`). Toutes les distances sont mesurées de la même façon, à vol d'oiseau sur une sphère de 6 371 km de rayon, comme le font Google Maps et MyMaps, les outils des joueurs ; les écarts en pour cent sont calculés ainsi. Pour l'énigme 12, les points de fouille, leurs branches et leurs protocoles de terrain sont dans `12_points_finaux.md` et les fichiers `12_point_final_ID.md` ; les recherches sont dans le laboratoire `../e12_lab/` et dans la note `12_ad_vitam_aeternam_fondation_2026-10-27.md`.

Le plan de ce fichier :

- **Partie I — La chasse et sa logique** : le jeu, le principe du zoom, la clé du zodiaque, les douze énigmes en un tableau.
- **Partie II — Pourquoi la tour d'Avalon** : les trois chemins qui y mènent, et leurs limites.
- **Partie III — Les fils transversaux** : les éléments qui traversent tout le parchemin, et les liens entre énigmes.
- **Partie IV — Ce qui est sûr, ce qui ne l'est pas.**
- **Annexe** : méthode et sources.

<div class="pb"></div>

# Partie I — La chasse et sa logique

## I.1 Le jeu

**Exkalibur** est une chasse au trésor lancée par le Puy du Fou et Unsolved Hunts. Un coffre est enterré quelque part entre le Portugal, l'Espagne, Andorre, la France, le Royaume-Uni et l'Irlande, sur un terrain public et facile d'accès. Il contient le droit de recevoir une véritable épée, forgée à Carcassonne puis sertie et dorée par le Puy du Fou, estimée à **250 000 €**.

Le matériel tient en trois pièces : **douze énigmes calligraphiées**, une planche de **douze enluminures** (les images peintes, une par énigme) et une **carte de l'Europe médiévale**. Le règlement dit que ce matériel suffit. L'auteur des énigmes, **Étienne Picand**, répond aux questions des joueurs dans des vidéos, les **FAQ** (huit à ce jour, près de 2 000 réponses), sans jamais donner la solution. On peut lui soumettre gratuitement un emplacement à distance : s'il est juste, il rappelle dans la semaine.

<div style="display:flex; gap:6pt; align-items:flex-end; justify-content:center; page-break-inside:avoid;">
<img src="images/intro_parchemin_textes_vue_ensemble.jpg" alt="Le parchemin des textes" style="height:105mm; width:auto; margin:0;">
<img src="images/intro_parchemin_enluminures_vue_ensemble.jpg" alt="La planche des enluminures" style="height:105mm; width:auto; margin:0;">
<img src="images/intro_carte_generale_excalibur.jpg" alt="La carte de l'Europe médiévale" style="height:105mm; width:auto; margin:0;">
</div>

*Le matériel du jeu. De gauche à droite : le parchemin des douze énigmes, dont les lettrines forment le mot EXKALIBUR ; la planche des douze enluminures, traversée par l'épée ; la carte de l'Europe médiévale.*

![Le préambule « Amis aventuriers »](images/intro_preambule_amis_aventuriers.jpg)

*Le préambule « Amis aventuriers », en tête du parchemin des textes : le narrateur y annonce que la quête est « à confier à d'autres ».*

Le récit est arthurien. Un narrateur raconte la vie du **roi Arthur** et de l'épée **Excalibur**, de la forge de l'épée par la **Dame du Lac** jusqu'au départ du roi blessé vers l'île d'**Avalon**. Mais chaque épisode cache un lieu réel d'Europe, et l'ensemble mène au coffre.

## I.2 Le principe : on zoome

La chasse se joue comme un zoom sur une carte. Chaque étape réduit la zone de recherche d'un facteur dix à cent.

![Le zoom de la chasse](images/schema_zoom_echelles.png)

- **Temps 1, de l'Europe à un monument (énigmes 1 à 11).** Chaque énigme produit une pièce : un **lieu**, un **tracé** (une droite sur la carte), une **distance** ou un **nombre**. Seule, une pièce ne désigne qu'une région. Mais presque chacune resservira plus loin, et leur assemblage aboutit à un monument précis : la tour d'Avalon.
- **Temps 2, du monument au trou (énigme 12).** À partir du « chemin de rempart » de ce monument, le texte décrit un itinéraire à pied, à l'échelle du mètre : regarder le paysage au matin, trouver une clairière, suivre un ruisseau jusqu'à une roche, compter ses pas. Mais ses repères (le départ, les « troisième et onzième », la clairière) se construisent avec les résultats des énigmes précédentes et les fils qui traversent tout le parchemin, avant d'être cherchés sur la carte.

Presque rien ne se perd entre les énigmes, et c'est ce qui permet de vérifier une solution : si une pièce trouvée ne resservait jamais, ce serait suspect. Le schéma suivant montre ce que chaque énigme transmet aux suivantes. Le chemin royal de l'énigme 4, longtemps sans suite, ressert par sa direction dans l'énigme 7 (rapport A54).

![Chaîne des énigmes](images/schema_00_chaine_enigmes.png)

Exemples de réutilisation : la lame de l'épée (énigme 1) confirme le point de départ de l'énigme 11 ; les quillons déployés sur le chemin royal (énigme 4) donnent la direction de la « nouvelle garde » de l'énigme 7, qui leur est parallèle sur la carte ; le « royaume » de 5 et la garde de 7 se croisent en 9 ; la distance des « 4 C » de 6 est reparcourue en 9 ; la distance de 10 est multipliée par le nombre π de 5 en 11.

Voici le résultat des onze premières énigmes, tracé sur une vraie carte :

![Carte générale](images/carte_01_europe_tous_traces.jpg)

*Carte 1 — Les tracés des énigmes 1 à 11. Chaque couleur est une énigme. Le trait noir est « l'ultime traversée » de l'énigme 11 : elle part de Saint-Palais (Pays basque) et finit sur l'étoile dorée, la tour d'Avalon.*

## I.3 La première clé : le zodiaque relie textes et images

Les douze textes sont numérotés, mais les douze enluminures sont disposées sur la planche dans un autre ordre. Or chaque image contient des indices indispensables à son texte. Pour les associer, **chaque enluminure cache le signe du zodiaque qui donne le numéro de son énigme**, dans l'ordre des douze signes de l'année : le Bélier pour la 1, le Taureau pour la 2, et ainsi de suite jusqu'aux Poissons pour la 12 (rapport A28).

| Énigme | Signe | Enluminure | Ce que montre l'image | Force du lien |
|---|---|---|---|---|
| 1 | ♈ Bélier | 1 | un bélier couché sous l'arbre d'Éden | forte |
| 2 | ♉ Taureau | 2 | un taureau parmi neuf chevaliers | forte |
| 3 | ♊ Gémeaux | 3 | deux couples, « quatre damoiselles et damoiseaux » | moyenne |
| 4 | ♋ Cancer | 4 | un crabe au pied d'un serpent couronné | forte |
| 5 | ♌ Lion | 10 | un grand soleil à visage (le Soleil « gouverne » le Lion) | forte |
| 6 | ♍ Vierge | 7 | la Vierge en bleu et Mercure, maître de la Vierge | moyenne |
| 7 | ♎ Balance | 6 | une balance entre deux juments | forte |
| 8 | ♏ Scorpion | 12 | un ciel rouge d'orage (Mars, maître du Scorpion) | faible |
| 9 | ♐ Sagittaire | 8 | un archer et la planète Jupiter, maître du Sagittaire | forte |
| 10 | ♑ Capricorne | 5 | une cornemuse en peau de chèvre | faible |
| 11 | ♒ Verseau | 11 | une cascade qui verse ses eaux | faible |
| 12 | ♓ Poissons | 9 | deux poissons dans un étang | forte |

**Pour situer.** En astrologie ancienne, chaque signe a une planète « maîtresse » (le Soleil pour le Lion, Mars pour le Scorpion, Jupiter pour le Sagittaire…), ce qui explique que certains signes soient représentés par leur planète. Un crabe n'a rien à faire au pied d'un serpent couronné, sauf à numéroter l'énigme : sept concordances fortes sur douze, la probabilité d'un hasard est inférieure à une chance sur dix mille.

Ce zodiaque sert une deuxième fois, à la toute fin, pour lire « le jour dernier » de l'énigme 12.

## I.4 Les douze énigmes en un tableau

Chaque ligne renvoie au fichier de l'énigme. La confiance d'une énigme suppose justes celles dont elle dépend (§ IV.3).

| N° | Titre | Signe · enluminure | Résultat | Ce qu'elle transmet | Confiance |
|---|---|---|---|---|---|
| 1 | *In principio* | ♈ · 1 | l'épée : garde León → Montségur, lame Valence → Urquhart | la garde (4, 7, 11), la lame (11) | 90 % |
| 2 | *Terra incognita* | ♉ · 2 | TROIA NOVA : la Tour de Londres | le départ du tracé de 6 | 92 % |
| 3 | *Ecce homo* | ♊ · 3 | TINTAGEL | le départ du chemin royal (4) ; la croix PATERNOSTER (11, 12) | 95 % |
| 4 | *Rex Dei gratia* | ♋ · 4 | le chemin royal Tintagel → Silchester → Westminster | la direction et la longueur de la nouvelle garde (7) | lieux 90 % ; intégration 80 % |
| 5 | *Lux in tenebris* | ♌ · 10 | STANENGES et CARNAC : le royaume | le royaume (9), π (11) | 95 % |
| 6 | *Libera nos a malo* | ♍ · 7 | les 4 C (341,1 km) ; la Sainte-Chapelle | le lieu très saint (7, 8) ; la distance de 341 km (9) | 4 C 95 % ; Sainte-Chapelle 90 % |
| 7 | *Sub rosa* | ♎ · 6 | la nouvelle garde Sainte-Chapelle → Rennes → Lorient | la garde (9) | 82 % |
| 8 | *Ultima cena* | ♏ · 12 | Lincoln et Payns : Hugues d'Avalon | le deuxième chemin vers Avalon | Lincoln 90 % ; calcul → Payns 40 % |
| 9 | *Noli me tangere* | ♐ · 8 | le narrateur Bayard ; Chartres, cinquième C | Chartres (10) ; le premier chemin vers Avalon | Bayard 55-60 % ; Chartres 75 % |
| 10 | *Omnia vincit amor* | ♑ · 5 | Eilean Donan → Machrie Moor, 193,1 km ; 65 pierres | la distance et l'angle (11) | 80 % ; compte 60 % |
| 11 | *Consummatum est* | ♒ · 11 | Saint-Palais → 606,7 km au cap 65° → la tour d'Avalon | le point de départ (12) | Saint-Palais 50 % ; π 80 % ; angle 55 % |
| 12 | *Ad vitam aeternam* | ♓ · 9 | porte Rachestia → dix stades → K7 ; la roche, la souche, les huit pas | le coffre | K7 30 % |

<div class="pb"></div>

# Partie II — Pourquoi la tour d'Avalon

Aucune énigme seule ne prouve la tour d'Avalon. Ce qui la rend crédible, c'est qu'on y arrive par trois chemins différents.

![Trois chemins vers la tour d'Avalon](images/schema_trois_chemins_avalon.png)

1. **Par le narrateur (énigmes 9 et 12).** Le narrateur est Bayard, identifié par les réponses de l'auteur sans utiliser son lieu de naissance (énigme 9). Sa première biographie le fait naître « auprès d'ung chasteau royal dict Avalon » (Champier, 1525) ; il possède depuis 1521 des terres à Saint-Maximin et demande à être enterré à Grignon, à 1,3 km de la tour. Le roi trahi « rejoint les fées » et « laisse son épée aux portes d'Avalon » (texte de l'énigme 12). C'est le raccourci que l'auteur promet à qui comprend le jour de honte, et qui « évite d'autres étapes plus longues » (FAQ07-069), et le « lien fort et évident » entre le narrateur et la fin du jeu (FAQ07-030).
2. **Par un nom et une vie parcourue à rebours (énigmes 2, 4, 6, 8 et 11).** Hugues (de Payns) + Lincoln = saint Hugues d'Avalon, né dans ce donjon. La chasse remonte sa vie de la mort à la naissance. Il meurt à **Londres** le 16 novembre 1200, à l'Old Temple, résidence des évêques de Lincoln (énigme 2). Il a été sacré évêque à **Westminster** en 1186 (énigme 4). Son dernier voyage en France, en 1199-1200, passe par Fontevraud et la Grande-Chartreuse, et selon certaines biographies par **Cluny** et **Cîteaux** (énigme 6). Il a bâti la cathédrale et le palais épiscopal de **Lincoln** (énigme 8), après avoir été moine à la **Grande-Chartreuse** (6e C, énigme 11). Il est né à la **tour d'Avalon** (`04_rex_dei_gratia.md`). L'ordre est inversé par grandes étapes (mort, évêque, moine, naissance), avec une entorse : le sacre de 1186 vient avant le voyage de 1200. Son emblème, le cygne, nage en double au pied de la tour de l'enluminure 9. Ce chemin ne dépend ni du calcul 666 ni de l'énigme 11.
3. **Par la géométrie (énigme 11).** Saint-Palais, 193,1 km × π, cap 65° : le château Bayard à la bonne distance à 0,02 % près (606,6 km pour 606,7), puis la tour 1,1 km plus loin le long de cette droite. L'angle est décrypté sur l'enluminure 11 (pierres de Machrie Moor), et le château Bayard le confirme.

D'autres indices vont dans le même sens. Le nom même : Avalon vient d'un mot celte qui signifie « la pommeraie », comme l'île des pommes de la légende ; le préambule du parchemin invite à « croquer la pomme au bord de l'eau », et l'enluminure 9 montre un arbre aux pommes d'or. La première phrase de l'énigme 12 est un vers du chapitre XI du *Roman de la Rose* dans la traduction de Marteau (vers 1524, Gutenberg n° 16816), et l'énigme 7 cite mot pour mot le chapitre XIII de la même traduction : l'auteur a travaillé avec ce texte, « facilement accessible sur Internet » (L149-153). L'enceinte de 1266 avait réellement deux portes, Rachestia et Dreytaz (Jagodzinski, 2016) : « les portes d'Avalon » existent à la lettre. Ogier, emmené à Avalon par Morgane, est un candidat au « dernier chevalier ». « Dieu sut se montrer favorable », première phrase de l'énigme 12, est selon l'auteur un « confirmateur crucial » de la zone, laissé exprès en français dans la version anglaise (FAQ07-088). L'auteur ajoute qu'il n'est « pas obligatoire » d'avoir trouvé Montsalvage pour trouver le coffre (FAQ 8), ce qui laisse leur poids aux chemins 1 et 2 si l'énigme 11 est fausse. Enfin, il a dit en juin 2026 que plus de vingt joueurs avaient trouvé « le rempart » et que les trois équipes de tête avaient, « dans au moins une de leurs résolutions », un point à moins de 150 m du coffre, sans que personne ait le « pile-poil ».

**Les limites.** Le premier chemin vaut ce que vaut l'identification du narrateur : 55 à 60 %. Elle a été éprouvée dans des sessions isolées, qui ne savaient rien d'Avalon. Sans date, Bayard et Christophe Colomb y font jeu égal. Avec la fenêtre de rédaction, que d'autres sessions isolées ont fixée sans partir d'un narrateur (entre 1516 ou 1522 et 1548), Bayard sort premier, de justesse (rapports A72 à A75). Si le narrateur n'est pas Bayard, aucun de ses rivaux (Jean Parisot de La Valette, Thomas More) n'a de lien avec Avalon. Le troisième chemin n'est pas indépendant : le compte de pierres qui donne 65° a été cherché en connaissant l'arrivée, et il tomberait sur 65 par hasard dans 13 à 15 % des cas. « Hugues + Lincoln » est une concaténation trouvée après coup. « Aux portes d'Avalon » est une formule qu'on attendrait dans n'importe quel récit arthurien. Et rien ne dit que le rempart des vingt joueurs est le nôtre. C'est pourquoi la zone est à 60-65 %, pas davantage.

Les deux solutions de repli, Winchester → Urquhart (si Montsalvage est Winchester) et Avallon dans l'Yonne (par homonymie), ne bénéficient d'aucune de ces convergences.

<div class="pb"></div>

# Partie III — Les fils transversaux

## III.1 Le tableau macro

L'auteur recommande de dresser un « tableau macro » des éléments qui traversent tout le parchemin (FAQ06-160). Rien d'utile ne se perd : un élément déclaré utile et absent des onze premières solutions doit servir dans la douzième, ou être une fausse piste assumée. Détail dans les rapports A27, A28, A30, A31, A32, A34, A65, A66 et dans la note de fondation.

| Élément | Ce que c'est | Où ça sert |
|---|---|---|
| **Le zodiaque** | Chaque enluminure porte le signe de son énigme (§ I.3) | Associer textes et images ; lire « le jour dernier » (fin des Poissons, début du Bélier : l'équinoxe, plein est) |
| **Les planètes et les couleurs** | Deux tables : l'héraldique du héraut Sicile (couleur, pierre, planète, jour) et le code des lettrines (chaque texte porte la couleur de la planète maîtresse de son signe, vérifié) | Le ciel de l'enluminure 9 (40 %) ; la charnière souche → traverser l'arbre → jour dernier ; la couleur « métallique » du prix de la trahison, qui est celle du jour de gloire (énigme 12) |
| **Les titres** | Six des douze viennent de l'Évangile de Jean ; « Dieu sut se montrer favorable » est le sens du prénom Jean ; « une clé pour un élément crucial » (L965-966) | Confirmateur de zone ; les titres 3 et 11 sont les deux seuls tirés de Jean 19 ; le titre 8 est Jean 13, le titre 9 Jean 20 (énigme 12) |
| **Le carré SATOR et la croix PATERNOSTER** | Le carré de l'enluminure 3 se réordonne en PATERNOSTER écrit deux fois en croix, A et O de reste ; le chemin de pierres de l'enluminure 11 est cette croix | Lier les rangs 3 et 11 ; « Tout commence et tout s'achève » ; « une action à faire » non élucidée (énigme 12) |
| **Le *Roman de la Rose* (traduction Marteau)** | L'énigme 7 cite le chapitre XIII, l'énigme 12 le chapitre XI ; texte « facilement accessible sur Internet » | Les troisième et onzième : la porte (III) et la fontaine sous le pin (XI) ; le XIII mène aux lieux de l'énigme 7 (énigme 12) |
| **Les chaînes d'or** | 38 ou 39 maillons sur quatorze porteurs ; « précieux pour la onzième ou la douzième énigme » ; « compter, associer » ; « à un ou deux près, pas grave » | Avec l'écu rouge et l'émeraude du frontispice, les armes de Navarre : Saint-Palais (énigme 11) ; trois porteurs de trois maillons dans les enluminures des textes 3, 9 et 11 (travaux d'Hercule, 25 %) ; rôle final non trouvé |
| **Les livres chiffrés** | I, II, III, VI, peut-être X et XII, tenus par les personnages auréolés : « le même livre » | Énigme 8 : chapitres de Luc, vers Tibère (35 %), ou de l'Apocalypse (30 %) |
| **L'épée réelle et l'épée peinte** | Pommeau octogonal gravé N, E, S, O ; calice entre les pattes des dragons, « crucial en fin de chasse », « la même chose » que la coupe de l'enluminure 9 ; fissure de la lame | Confirmer le secteur nord-est de l'angle (énigme 11) ; la dernière pose de la garde désigne la porte du troisième (énigme 12) ; « ma boussole » et l'aide de la rose (énigme 12) ; la fissure (§ III.3) |
| **Les têtes casquées** | Les quatre valets du jeu de cartes français : Lancelot, Hector, Ogier, La Hire | Identifier le chevalier (Lancelot 11♣ au nord-est, Ogier ♠ à Avalon) |
| **La carte** | Rose des vents à chiffres romains (I = nord, III = est, V = sud, VII = ouest), droite, sous le doigt d'une femme ; quatre vagues décroissantes et un disque pâle, « une partie du ciel » ; blasons de villes ; « au moins un élément crucial pour la fin » | La direction des huit pas (énigme 12) ; les vagues et le disque sans emploi |
| **Le narrateur et ses jours** | Bayard ; le jour de honte (la trahison, trente pièces d'argent) et le jour de gloire, de même couleur, daté au jour près | Borner la date du parchemin (écrit avant le 30 avril 1524, 60 %) ; le nombre trente est une date, pas une quantité (énigme 12) |
| **Le préambule** | « Quand tout t'apparaîtra… je te céderai le siège… croquer la pomme au bord de l'eau… rayonnera d'un trait glorieux » | L'énigme 12 racontée à l'envers : le matin au rempart, la souche-siège, le coffre, Avalon, la honte changée en gloire (énigme 12) |
| **Les deux chronologies** | La chasse suit l'histoire d'Arthur dans l'ordre : conçu à Tintagel (3), sacré (4), la Table ronde (5), mort à Camlann (9), Avalon (12). Elle suit la vie de saint Hugues à rebours, de sa mort à Londres (2) à sa naissance à Avalon (12) (partie II). L'ordre des énigmes « respecte une chronologie » (FAQ02-256), et il y en a « plusieurs » (FAQ03-328). L'inversion revient ailleurs : ROMA et AMOR (énigme 10), A et O de la croix PATERNOSTER, le préambule | Avalon est le point où les deux chronologies se croisent : la fin d'Arthur, le début de Hugues. C'est le sens le plus littéral de « Tout commence et tout s'achève ». Pour l'énigme 12 : « le jour dernier » comme direction (lever des 16 et 17 novembre, 136,0-136,5°) est réfuté ; la fin près du donjon natal tient, et désigne les abords de l'étang du Vivier ; remonter les eaux et les huit pas au cap 136° se vérifient sur place |

![Les lettrines : signe, planète maîtresse, couleur](images/e12_lettrines_signes_planetes.jpg)

*Les lettrines : chaque texte porte la couleur de la planète maîtresse de son signe.*

## III.2 Les liens entre énigmes

| Lien | Verdict |
|---|---|
| La nouvelle garde (E7) et le parallélogramme de 341 km avec le chemin royal (E4) | **Retenu, environ 80 %.** En E4, les quillons pivotent à 74,05° (Mercator) / 75,87° (Londres) sur une longueur de 340,1 km (`Tintagel → Londres`, 341,1 km WGS84 = distance des 4 C, FAQ07-160), puis sont translatés de 341 km vers le sud en E6–E7 (`Londres → Sainte-Chapelle` = 341,6 km, `X4 → X7` = 339,3 km, `Stonehenge → Rennes` = 341,2 km, `Tintagel → Camors / Lorient` = 340,1 / 339,7 km), ce qui atteint Brocéliande à 340,1 km et évite le piège de Dol (85,1° ≈ garde d'E1 à 84,6°). Voir `04_rex_dei_gratia.md`. |
| Le carré SATOR (E3) et le chemin de pierres (E11) | **Vérifié.** Le chemin aux quatre R est la croix PATERNOSTER du carré, R aux positions 5 et 11 ; l'auteur parle d'« une action à faire » (FAQ07-098). Les lettres de reste, A et O, sont « Tout commence et tout s'achève » (E12). |
| Le *Roman de la Rose* de Marteau (E7 et E12) | **Retenu, 45 %.** E7 cite le chapitre XIII (v. 1777-1778), E12 ouvre sur le vers 1524 du chapitre XI. Les chapitres III (la porte du mur) et XI (la fontaine sous le pin) sont les troisième et onzième ; le XIII mène aux lieux d'E7 ; les VIII et XVI ne désignent pas de lieu (énigme 12). |
| « Tombée par trois fois » (E12) | Les trois poses de la garde (E1, E4, E7) et son retour sur la lame avec la même longueur (E11) ; Excalibur rendue au lac au troisième essai. La dernière pose finit à la porte ouest d'Avalon : elle place le troisième (énigme 12). Aucune règle ne donne l'angle. |
| La droite Tintagel → Avalon (E3, E11) prolongée de dix stades (E12) | **Seconde voie, 15 %.** La droite de la vie du roi arrive au cap 129,8° ; prolongée de 1 850 m depuis la porte Rachestia, elle tombe à 12 m de K7, le point que donnent la porte et l'anneau de dix stades (énigme 12). |
| « Encore dans son rocher » (E1) et « la grande roche » (E12) | Lien narratif : pas de rocher à trouver sur la carte (FAQ01-137), aucun calcul ne relie l'épée aux roches. |
| La croisée des chemins (E9) et la jonction des chemins (E12) | La seule autre jonction du jeu est l'intersection de deux tracés ; hypothèse sans règle. |
| Les 24 chevaliers (E5) et les 24 cases du plateau (E6) | Aucun lien : 3 552 correspondances testées, rien au-dessus du hasard. |
| Les nombres convertis en lettres | Seul « 1F » = π ressort (environ 4 % de hasard) ; ni les pierres de l'enluminure 11, ni les livres, ni les pions bleus ne donnent de mot. |

## III.3 La fissure de la lame

Sur la lame peinte, le long des enluminures 7 et 8, court une fine fissure noire en zigzag ; l'auteur dit qu'elle « donne un élément » (L986-989), qu'elle peut être tournée de 180° (FAQ06-161) et qu'elle aurait pu être ailleurs (FAQ03-059). Elle a l'allure d'un cours d'eau, mais elle n'en copie aucun : relevée au pixel près, puis comparée à l'itinéraire de l'énigme 12, aux ruisseaux autour de la tour, à 152 fleuves, aux côtes de la carte, à l'horizon vu du rempart et aux eaux des 27 lieux de la chasse, elle ne fait jamais mieux que des fissures tirées au hasard (rapport A52). Lecture probable (25 %) : une épée fêlée est l'**épée brisée du Graal** de Chrétien de Troyes, que Perceval reçoit du Roi Pêcheur après être monté par une gorge « qui fend la roche ». Conséquence pratique au mieux : sur place, regarder si la grande roche est fendue.

![La garde de l'épée peinte : le calice entre les pattes des dragons](images/e12_fable_planche_garde_calice.jpg)

<div class="pb"></div>

# Partie IV — Ce qui est sûr, ce qui ne l'est pas

## IV.1 Le bilan

- **Solide** : les lieux des énigmes 1 à 6 (85 à 95 %), parce que les décodages produisent des mots exacts (TROIA NOVA, TINTAGEL, STANENGES, CARNAC, CLAIRVAUX) et que les distances tombent à moins de 1 %. Pour l'énigme 12 : le cadre fixé par l'auteur (une intuition, plusieurs voies, le parchemin et Google Maps suffisent), l'ordre des opérations, le caractère topographique du premier paragraphe, et le fait que le parchemin relie trois fois les rangs 3 et 11 (titres, carré SATOR et sa croix PATERNOSTER, lettrines). Les citations du *Roman de la Rose* de Marteau sont exactes (chapitre XIII dans l'énigme 7, chapitre XI dans l'énigme 12), et les deux portes de l'enceinte sont situées sur le cadastre de 1838 à 10-15 m près. Le lieu-dit cadastral **« Le Chêne, la Roche et le Vivier »** au pied de la tour est un confirmateur documentaire de l'enluminure 9. Une fois la roche vue, le vecteur roche → coffre est fiable à ± 8 m.
- **Défendable, avec réserves explicites** : le « compte-les » de l'énigme 10 (60 %) et l'angle de 65° de l'énigme 11 (55 %, 13 à 15 % de chance de tomber sur 65 par hasard) ; les troisième et onzième, chapitres III et XI du *Roman de la Rose* (45 %), le troisième à la porte Rachestia (40 %) et K7 comme clairière (30 %) ; « dans le champ de vision » au sens du panorama (85 %) ; les huit pas vers l'est (55 %) ; le jour de gloire au 30 avril 1524 (60 %).
- **Fragile ou partiel** : la droite du roi comme seconde voie vers K7 (15 %), le calcul 666 → Payns (40 %), le narrateur Bayard (55-60 %), Montsalvage = Saint-Palais (50 %), le ciel de l'enluminure 9 (40 %), le siège du préambule comme souche (45 %), le chant du cygne (40 %).
- **Non résolu** : la confirmation de la règle par l'auteur ; le tracé exact de l'enceinte de 1266 ; la grande roche et la souche, à voir sur place. K7 est à 30 % ; aucun autre point ne dépasse 10 %.

## IV.2 Ce qui ferait tomber la solution

- **Si Montsalvage est Winchester.** C'est la lecture la plus littérale de l'indice officiel, mais elle ne mène à aucune arrivée cohérente ; Hugues d'Avalon (énigme 8) et le raccourci de l'énigme 9 tiennent sans l'énigme 11.
- **Si « Avalon » est Avallon (Yonne).** Ses armes sont peintes sur la carte, mais l'énigme 12 n'y trouve ni clairière convenable, ni ruisseau visible, ni terrain public (rapport A41).
- **Si le narrateur n'est pas Bayard.** C'est le risque principal : la zone tient d'abord au narrateur. Ses rivaux les plus sérieux, Jean Parisot de La Valette et Thomas More, n'ont aucun lien avec Avalon ; il resterait Hugues d'Avalon (énigme 8) et une géométrie qui n'est pas indépendante. L'ordre des opérations et la lecture des troisième et onzième ne dépendent pas de lui.
- **Si l'Avalon de la chasse est Glastonbury.** La lame de l'énigme 1 passe à 1,25 km de Glastonbury Tor, l'Avalon de la légende. Ce site n'a pas été confronté à l'énigme 12, et aucun narrateur identifié n'y mène.
- **Si les troisième et onzième ne sont pas les chapitres III et XI du *Roman de la Rose*.** La droite du roi et les séries de Jean et de l'Apocalypse désignent le même tronçon de ruisseau ; une série non encore testée pourrait placer les deux points ailleurs ; la grille des contraintes (énigme 12) permettrait de la juger vite.
- **Si « champ de vision » veut dire que le sol de la clairière se voit du rempart.** Aucune clairière de la zone ne le permet (énigme 12) : c'est alors la zone qu'il faudrait revoir, pas seulement K7.

## IV.3 Comment lire les pourcentages

Ce sont des degrés de conviction, pas des probabilités calculées. Pour les énigmes 1 à 11, chaque pourcentage suppose justes les énigmes dont elle dépend : « Chartres 75 % » veut dire 75 % *si* la garde et le royaume sont justes, et ces chiffres ne se multiplient pas. Pour l'énigme 12, les éléments sont notés un à un.

| Élément | Confiance |
|---|---|
| Zone de la tour d'Avalon | **60-65 %** |
| Le narrateur est Bayard | 55-60 % |
| Le parchemin est écrit entre 1516 ou 1522 et 1548 | 70 % |
| L'énigme 12 se résout par les résultats des énigmes 1 à 11 et les transversales, non par le terrain | 90 % (l'auteur le dit cinq fois) |
| L'ordre des opérations (énigme 12) | sûr |
| Le premier paragraphe est topographique | sûr (FAQ06-069) |
| Le parchemin relie les rangs 3 et 11 par les titres, les enluminures et les lettrines | vérifié |
| Les troisième et onzième sont les chapitres III et XI du *Roman de la Rose* de Marteau | 45 % |
| Le troisième est la porte ouest de l'enceinte, Rachestia, où finit l'ultime traversée | 40 % |
| La porte Rachestia est où la rue ouest de 1838 franchit la limite du bourg (45.42928, 6.03071, ± 15 m) | 85 % |
| « Dans le champ de vision » désigne le panorama, pas le sol de la clairière | 85 % si la zone est juste |
| K7 est la clairière | 30 % |
| Les troisième et onzième sont les lieux des énigmes 3 et 11 (droite du roi) | 15 % |
| Les troisième et onzième sont un seuil de pierre et la grande roche (séries de Jean et de l'Apocalypse) | 10 % |
| La grande roche est le ressaut du bras est de K7, à gauche | 10 % |
| Le parchemin ne contient pas d'azimut du rempart à la clairière | 85 % |
| Huit pas vers l'est (III) | 55 % ; nord 25 % |
| Le jour de gloire est la mort de Bayard, le 30 avril 1524 | 60 % |
| Le siège du préambule est la souche ; le chant est celui du cygne | 45 % ; 40 % |
| Un autre point existant (la jonction du Tapon, K1, M2, M4) est le bon | moins de 10 % chacun |

Ce qui ferait le plus monter ces chiffres : la validation à distance de K7 par l'auteur, la grande roche et la souche vues sur place.

## IV.4 Ce qui reste ouvert

- **La confirmation de la règle** : la chaîne épée → porte Rachestia → dix stades → K7 (énigme 12) tient à 30 % tant que l'auteur ne l'a pas validée et que la grande roche et la souche n'ont pas été vues.
- **Le tracé exact de l'enceinte de 1266** : 360 m selon le rapport de 2016, pour un contour de 410 à 530 m sur le cadastre de 1838 ; la porte Rachestia est sur la rue ouest dans tous les cas (énigme 12).
- **La Roche du lieu-dit** : une roche réelle au pied de la motte, ou un simple nom de parcelle.
- **Saint Hugues à rebours dans l'énigme 12** (`e12_lab/hypotheses/hugues_a_rebours_2026-11-01/`) :
  - **« Le jour dernier » comme direction depuis la tour : réfuté.** Aucune jonction au bord de l'eau ne se trouve à 20 m du rayon du lever des 16 et 17 novembre (136,0-136,5°).
  - **« On finit là où il est né » : tient.** Hors de la ville, les seules jonctions à 500 m au plus de la tour et au bord de l'eau sont quatre carrefours autour de l'étang du Vivier (231-259 m, publics) et le bout du chemin de la Scierie. Aucune n'est une clairière en forêt, et l'étang n'a pas de ruisseau cartographié.
  - **Restent à voir sur place** : l'écoulement de l'étang, la grande roche en amont de la jonction, et les huit pas au cap 136°.
- **La gardienne de lumière et la couleur commune** : la « gardienne de lumière » que le combat d'une vie a coûtée au narrateur (FAQ05-104) et la couleur que partagent le jour de honte et le jour de gloire (FAQ05-129) n'ont pas d'explication documentée chez Bayard. Les meilleures lectures sont la dame de Fluxas, perdue à cause de l'expédition de Naples (*Loyal Serviteur*, chap. XIII), et l'argent des trente deniers (rapports A76, A77).
- **La date exacte du parchemin** : avant le 30 avril 1524, à une date « très particulière » qui n'est pas établie (énigme 12) ; la date de la peinture de la Table de Winchester (1516 ou 1522) fixe le début de la fenêtre.
- **Les éléments que l'auteur désigne « pour la fin » et qui n'ont pas de rôle** : les anneaux d'or (39 maillons, 14 porteurs, « précieux pour la onzième ou la douzième », L619-622), les quatre vagues et le disque pâle de la carte (« une partie du ciel », FAQ06-151), les six C reliés (un arc, sans angle, rapport A33), le livre jaune de l'enluminure 7, le calice entre les pattes des dragons de l'épée, le crypto EXKALIBUR des lettrines.
- **Le rôle complet du ciel de l'enluminure 9** : la lecture héraldique éclaire la fin de séquence (ancre = souche, traverser l'arbre, jour dernier) mais laisse l'étoile et l'arc-en-ciel hors table.
- **L'identité nominale du « dernier chevalier »** (Ogier, Lancelot, Perceval, Bayard) : l'angle de 65° est décrypté et confirmé par le château Bayard, mais plusieurs lectures coexistent.
- **Des détails secondaires** : l'édifice modèle du bâtiment au cheval blanc de l'enluminure 4 et son appariement avec la ruine de l'enluminure 12 (FAQ07-139, voir `04_rex_dei_gratia.md`), le nombre exact de maillons (38 ou 39), l'égalité des deux diagonales de l'enluminure 11, le revers haute définition de l'épée réelle.
- **Le dragon blanc à trois têtes**, peint sur l'enluminure 1 (la bête du Loch Ness, au bout de la lame) et sur l'enluminure 11. C'est voulu (FAQ01-086, FAQ 8), mais l'auteur refuse de dire pourquoi. Lecture retenue (≈ 40 %) : un renvoi de l'énigme 11 vers la lame de l'énigme 1, d'où part l'ultime traversée.

![Les deux créatures blanches à trois têtes : enluminure 1 (gauche) et enluminure 11 (droite)](images/dragons_enl1_enl11.jpg)

<div class="pb"></div>

# Annexe — Méthode et sources

Les énigmes 1 à 11 ont été résolues à partir des textes, des enluminures, de la carte et des FAQ 1 à 7 (transcrites intégralement, 1 959 réponses) et 8 (transcription du live du 4 juin 2026), avec des agents indépendants pour chaque point difficile, puis vérification croisée. Les rapports A27 à A35 portent sur les indices que l'auteur déclare utiles : audit complet des FAQ (A31, 152 éléments), chaînons (A27), ciel et zodiaque (A28), séries numérotées (A29), angle (A30), narrateur et jour de honte (A32), épée et six C (A33), titres, lettrines, têtes casquées et préambule (A34), heures de la parabole (A35). Les rapports A36 à A48 sont des contre-vérifications de l'énigme 11 (résolutions séparées, Avallon, dates solaires). Les rapports A49 à A51 traitent de l'énigme 4 et du carrefour K7 (lever du soleil sur le vrai relief, visibilité au LiDAR HD). Le rapport A52 traite de la fissure de la lame peinte (§ III.3). Le rapport A53 décode le plateau de l'énigme 6 (CLAIRVAUX). Les rapports A54 à A63 examinent les liens entre énigmes du § III.2. Le rapport A64 étudie le chemin de croix et la Vigile pascale. Le rapport A65 établit la séparation des trois cryptos de l'enluminure 11 et la dérivation de l'angle de 65° par le « compte-les » de Machrie Moor. Le rapport A66 lit le ciel de l'enluminure 9 et ses deux plans d'eau. Les rapports A67 à A70 testent les règles de placement des troisième et onzième et concluent qu'aucune n'est au-dessus du hasard. Les rapports A72 à A75 testent le narrateur et la date du parchemin dans des sessions isolées, sans mémoire du projet ni accès à ses conclusions, avec des seuils écrits avant les résultats. Les rapports A76 et A77 cherchent dans les sources de 1525-1527 les liens entre Bayard, Arthur et Avalon. Le placement du troisième, le test du champ de vision et le relevé de la porte Rachestia sur le cadastre de 1838 sont dans le laboratoire, `../e12_lab/hypotheses/lieu_du_troisieme_2026-10-31/`.

L'énigme 12 est traitée selon la règle du laboratoire `../e12_lab/` : le parchemin et les réponses de l'auteur d'abord ; toute hypothèse est écrite sous forme de prédiction avant tout calcul ; une seule réponse de l'auteur contredite la tue ; chaque maillon doit pouvoir être trouvé avec le parchemin, des recherches en ligne et Google Maps ; les couches de terrain (IGN BD TOPO, RGE ALTI, LiDAR HD, orthophotos, cadastre, fichiers fonciers, forêts ONF) servent à éliminer une prédiction, jamais à en produire une. La note `12_ad_vitam_aeternam_fondation_2026-10-27.md` rassemble les réponses de l'auteur sur la fin du jeu, la grille des troisième et onzième, l'inventaire des éléments encore sans emploi et le programme ; les dossiers `../e12_lab/hypotheses/` contiennent les prédictions et leurs vérifications sur Google Maps (séries méta, règle de cap, nombre trente). Le dépôt communautaire guuigs/exkalibur a été consulté pour la FAQ 8 et les photos haute définition ; ses conclusions ont été re-vérifiées. Le dossier voisin exkalibur_astra n'a pas été lu.

**Sources des images.** Cartes 1, 2, E1, E9 et E11 : fond OpenStreetMap (ODbL), encart de la carte E11 sur le plan IGN, script `travail/scripts/cartes_explication.py`. Vitrail du Zodiaque de Chartres : photo de Michelet-密是力, Wikimedia Commons (« Vitrail Chartres-028-g.jpg »), domaine public. Rose de l'Apocalypse de la Sainte-Chapelle : photo de Thomon, Wikimedia Commons (« Rose occidentale Sainte-Chapelle.jpg »), CC BY-SA 4.0, réduite en vignette par `travail/scripts/annoter_rose_patmos.py`. Schéma de l'énigme 8 : `travail/scripts/schema_e8.py`. Figures de l'enluminure 9 : `travail/scripts/a66_enluminure9_et_parcours_final.py`. Détails de l'enluminure 11, de la carte, de la planche et des lettrines : photos du parchemin dans `../Photos/`, recadrées dans `images/`. Enluminures : photos du parchemin, réduites dans `images/enluminures/` ; textes originaux transcrits dans `../liste_12_indices_excalibur.md` (la photo fait foi pour la calligraphie). Schémas : `travail/scripts/schema_chaine.py`, `travail/scripts/schemas_lecture.py`, `travail/scripts/a65_enluminure11_angle_10stades.py`. Cartes sommaires des énigmes : fond OpenStreetMap (ODbL) ou plan IGN, scripts `travail/scripts/cartes_sommaires.py` et `travail/scripts/carte_sommaire_NN.py`. PDF : `travail/scripts/construire_pdf.py`, qui construit les quatorze fichiers (ou ceux qu'on lui nomme, par exemple `construire_pdf.py 00 12 99`) avec `md_to_pdf.py` ; les pages HTML intermédiaires sont dans `travail/html/`.
