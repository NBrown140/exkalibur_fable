# A67 — Les troisième et onzième comme atouts du tarot (III l'Impératrice, XI la Force)

20 oct. 2026. On teste une hypothèse : les « troisième et onzième » d'*Ad vitam æternam* seraient deux atouts du tarot. Le XIII (la Mort) « ne mènerait pas au bon endroit », le VIII et le XVI « auraient été incorrects », et le jeu de cartes de l'enluminure 11 servirait « pour autre chose ».

**Sources lues** (lecture seule) :
- `12_ad_vitam_aeternam.md`, `08_ultima_cena.md` ;
- FAQ 1 à 7 (`faq_1_a_7_transcription.txt`) et FAQ 8 (scratchpad `faq8_lines.txt`, découpée en phrases ; numéros de ligne cités « FAQ 8 l. n ») ;
- rapports `A21`, `A29` (§ 5), `A64`, `A65`, `A66` ;
- photos `Photos/enluminure_09_*`, `enluminure_11_zoom_00_vue_complete.jpg`, `enluminure_12_*`, `00_parchemin_enluminures_vue_ensemble.jpg`.

**Données** :
- lieux-dits du cadastre Etalab de 16 communes à moins de 9 km de la tour (38314, 38426, 73141, 38027, 38268, 73075, 38062, 73159, 73324, 38100, 73240, 38166, 38417, 38439, 73215, 38006 ; 73099 et 38075 n'ont rien renvoyé) ;
- toponymes BD TOPO du scratchpad ;
- OpenStreetMap (Overpass, rayon de 9 km) ;
- les 1 367 jonctions de `scripts/a64_jonctions.json`.

**Scripts** :
- `scripts/a67_variantes.py` : ordres des atouts, cadrans ;
- `scripts/a67_toponymes.py` : cadastre et BD TOPO ;
- `scripts/a67_osm_noms.py` : OSM ;
- `scripts/a67_geometrie.py` : constructions testées contre les jonctions et K1.

Les lots de jonctions sont ceux d'A64 :
- **souple** (57) : visible du rempart, ruisseau à 100 m au plus, aucun bâtiment à moins de 100 m ;
- **strict** (8) : lot souple et terrain public.

## 0. Résultats en bref

1. **La lecture « atouts » ne résiste pas aux réponses physiques de l'auteur.** On « marche surtout sur l'une des deux » (FAQ06-247), et l'on peut se prendre une écharde pieds nus sur le onzième, pas sur la troisième (FAQ07-068). Une carte, ou la figure de la Force, ne se foule pas et ne donne pas d'écharde. Pour sauver l'hypothèse, il faut une seconde clé, de l'atout vers un objet du terrain, et rien ne la fournit.
2. **Ni l'Impératrice ni la Force ne figurent sur la planche.** On n'y voit ni femme couronnée à l'aigle, ni femme au lion. Le seul lion est celui du frontispice, couché, sans femme. Or « tout est codé » pour les trouver (FAQ04-027), et les voir sur les enluminures est « l'une des clés » (FAQ05-093). Les échos de tarot réels de la planche portent sur **d'autres** atouts :
   - l'Étoile et la Lune dans le ciel de l'enluminure 9 ;
   - un vieillard au bâton en enluminure 11, proche de l'Hermite ;
   - une tour frappée par la foudre en enluminure 12, proche de la Maison-Dieu ;
   - un soleil à visage en enluminure 10.
3. **Aucun toponyme d'atout utile.** Dans un rayon de 9 km, sur 1 797 toponymes (cadastre et BD TOPO) et dans OSM :
   - ni « Impératrice » ni « Force » ;
   - « Roche Morte » (XIII ?) à 3,1 km au cap 205° ;
   - « Chemin des Deux Soleils » à 1,5 km au cap 79° ;
   - « Chemin de l'Empereur » à 2,5 km au cap 283° ;
   - la résidence moderne « Atout Cœur » à Pontcharra, à 1,07 km.

   **Aucune paire d'atouts n'est à 1 850 m ± 1 %.**
4. **Aucune construction géométrique ne place III et XI sur deux jonctions plausibles.** On a testé :
   - les cadrans de 21, 22, 24, 25, 41 et 78 positions, à orientation fixe ou libre, depuis la tour ou la rue ;
   - la rangée linéaire depuis le rempart, avec le Mat au point 0 (pas de 231,25 m) ;
   - les sièges 3 et 11 de la table de Winchester.

   Sur les 200 à 217 paires de jonctions « isocèles » à 1 850 m, **aucune** n'a deux jonctions du lot souple. Dans le seul angle de tarot qui retient l'œil (22 positions), aucune ne contient même une jonction souple.
5. **Le ciel de l'enluminure 9 ne s'unifie pas avec le tarot.** Le tarot n'explique que 2 ou 3 des 7 éléments (étoile, croissant, à la rigueur le loup). Il ne dit rien des paires âne + émeraude et diamant + ancre, qui identifient chacune « une seule chose » (FAQ07-143). L'ordre étoile, soleil, lune du ciel n'est pas l'ordre XVII, XVIII, XIX. La lecture des sept jours (A66) reste bien meilleure.
6. **Ce qui plaide pour le tarot, et ce que cela pèse.**
   - Le XIII existe et c'est la Mort, ce qui donne un bon mot à FAQ06-133.
   - L'auteur emploie spontanément le masculin (« le onzième », « le treizième », « un de chaque »), comme pour *atout* ou *arcane*.
   - « Associer des couleurs » est inutile (FAQ07-244). Or les atouts sont justement hors des quatre « couleurs ».
   - Ce n'est pas un ensemble de 52 (FAQ07-156).
   - « Sortir l'Excuse » vaut « très bonne question » (FAQ05-143).

   Chacun de ces points s'explique aussi bien par d'autres séries, à une exception près : le masculin, qui gêne la lecture « stations » d'A64 (voir § 1, remarque).

**Verdict.**
- Les « troisième et onzième » sont des atouts du tarot : **≈ 5 %**.
- Le tarot fournit la règle de placement depuis le rempart : **< 2 %**.
- K1 n'est ni renforcé ni affaibli.

## 1. Cohérence avec les réponses de l'auteur, mot à mot

Hypothèse de base : tarot de Marseille, III l'Impératrice et XI la Force.

| Réponse | Texte (résumé) | Atouts III et XI | Note |
|---|---|---|---|
| FAQ06-009, 06-142 | de même nature | deux atouts | ✔ (trivial) |
| FAQ06-216 | « il n'y en a qu'un de chaque » (la question disait « dans cette zone ») | une carte de chaque, mais la question les situe **dans la zone** | ~ |
| FAQ05-074, 07-063 | deux points précis, un pour le 3e et un pour le 11e | il faut une règle carte → point ; aucune trouvée (§ 4) | ✘ non démontré |
| FAQ07-120, 07-180 | « quels sont-ils » et « comment les positionner par rapport à un point de départ » | le tarot dit *quoi*, pas *où* | ~ |
| FAQ04-115 | « directement de la 3e à la 11e », mais « des étapes intermédiaires » | IV à X : 7 atouts intermédiaires | ✔ (vaut pour toute série) |
| FAQ06-247 | « il faudra marcher surtout sur l'une des deux » | on ne marche pas sur une carte | **✘** |
| FAQ07-068 | pieds nus : pas d'écharde sur la 3e, « sur le onzième, oui, c'est possible » | la Force (femme et lion) n'a ni bois ni support où marcher | **✘** |
| FAQ06-133 | un treizième existe, mais « ne vous mènerait pas au bon endroit » | XIII = la Mort, l'arcane sans nom | ✔ (bon mot, mais toute série de plus de 12 éléments a un XIII) |
| FAQ 8 l. 566 | 8e et 16e « auraient été incorrects » | VIII la Justice et XVI la Maison-Dieu existent : « incorrect » au sens de faux | ✔ neutre |
| FAQ07-156 | pas un ensemble de 52 | 22 atouts, 78 cartes | ✔ (faible) |
| FAQ04-051 | ordre différent de celui du numéro 1 d'*Ultima cena* (Tibère, Lc 3,1) | ordre des atouts ≠ ordre de Luc | ✔ (faible) |
| FAQ07-244 | associer des couleurs ? « Non » | les atouts sont hors couleurs (♥ ♦ ♣ ♠) | ✔ (ambigu : couleur peut vouloir dire teinte) |
| FAQ07-065 | ils ne désignent pas un chevalier | le Cavalier n'est pas un atout | ✔ |
| FAQ07-293 | pas des monuments | ✔ | ✔ |
| FAQ07-201 | « Dieu sut se montrer favorable » pas nécessairement utile | ✔ | — |
| FAQ04-124 ; 04-114 ; FAQ 8 l. 624 | introuvables sur Maps, mais trouvables de chez soi | ✔ pour la nature ; la position reste à construire | ~ |
| FAQ06-227 | « se voient sur Maps ? des remparts ? » → « vous n'avez pas encore correctement identifié ce que peuvent être » | va dans le sens d'objets abstraits | ✔ (faible) |
| FAQ06-292 | difficiles | — | — |
| FAQ04-027 ; 05-093 ; 07-239 | codés dans les enluminures ; les y voir est « l'une des clés » ; l'enluminure 11 en place « une partie » | **ni Impératrice ni Force sur la planche** (§ 3) ; les chiffres 3 et « ? » = 11 de l'enluminure 11 restent, mais ce sont des cercles de Machrie Moor (A65) | **✘** |
| FAQ 8 l. 160 | jeu de cartes : « vous en aurez besoin, mais pour autre chose » | compatible, mais déjà expliqué par E11 : FAQ07-071, les valets et le dernier chevalier | ~ |
| FAQ05-143 | « lequel, ou préfères-tu sortir l'Excuse ? » → « Très bonne question » | l'Excuse n'existe qu'au tarot ; non-réponse | ~ |
| FAQ06-257 ; 07-100 ; 07-106 | pas d'enseignes d'autres pays ; oui aux ancêtres français ; noms des figures connus dès les XVe et XVIe s. | le tarot de Marseille a des enseignes **italiennes** ; le tarot nouveau, à enseignes françaises, est de la fin du XIXe s. | ✘ (léger) |
| FAQ03-293 | « c'est les deux » (masculin ou féminin) ; « il n'y a que deux étapes » | carte (f.) ou atout (m.) | ✔ neutre |
| FAQ 8 l. 874, 882, 630 | série culturelle ou construite ? texte vieux de 1 500 ans ? matériaux différents ? | sans réponse | — |
| FAQ06-166 | « l'astre glorieux vous indique où aller, c'est là que les 3e et 11e seront utiles » | le Soleil (XIX) et l'Étoile (XVII) sont des atouts, mais ni le III ni le XI | ~ |

**Bilan.** Deux contradictions franches : on marche sur l'un, et l'écharde. Une contradiction de fond : ils sont absents des enluminures. Une contrainte non satisfaite : aucune règle de placement. Les accords sont réels mais génériques. Le seul accord propre au tarot, le XIII « Mort », reste un bon mot et ne fait pas preuve.

**Remarque sur le genre, utile aussi pour A64.** Dans ses propres phrases, l'auteur dit « le onzième » (06-133, 07-068), « le treizième » (06-133), « il n'y en a qu'un de chaque » (06-216) et « ils sont de même nature » (06-009). Il ne dit « l'une des deux » (06-247) et « de la troisième à la onzième » (04-115) qu'en reprenant la question. Il pense donc spontanément à un nom **masculin** : atout, arcane, siège, signe, titre, texte… Le pluriel « ils » et « un de chaque » se prête mal aux **stations** (féminin) et aux **heures** (féminin) de la lecture A64/A35. Pour A64, c'est un indice faible mais réel, que le § IV.3 de `00` ne signale pas.

## 2. Variantes d'ordre (`a67_variantes.py`)

| Jeu | III | VIII | XI | XIII | XVI |
|---|---|---|---|---|---|
| Marseille (type C, milanais, XVIIe s.) | Impératrice | Justice | **Force** | sans nom (la Mort) | Maison-Dieu |
| Besançon (XVIIIe s. ; II Junon, V Jupiter) | Impératrice | Justice | Force | Mort | Maison-Dieu |
| Rider-Waite (1909) | Empress | Strength | **Justice** | Death | Tower |
| Minchiate (Florence, 41 atouts) | **Imperatore** (Empereur) | Giustizia | **Gobbo / Tempo** (le Temps, figure d'ermite) | Morte | Speranza |
| Tarot nouveau (Wüst puis Grimaud, fin XIXe s.) | Jeunesse | Soir | Eau / Feu (canotage sur le lac) | Achats | Printemps |
| Le Mat | non numéroté (0 par convention) ; s'il comptait comme 1er, la « troisième » carte serait la Papesse et la « onzième » la Roue | | | | |

Ce que chaque variante ajoute :

- **Rider-Waite** : la Justice en XI aurait un écho dans la balance de l'enluminure 6. Mais le jeu date de 1909, l'Empress (III) reste absente de la planche, et la Justice est sans bois.
- **Minchiate** : le III est l'Empereur. « Chemin de l'Empereur » existe dans la plaine à 2,5 km au cap 283°, mais il n'y a aucun XI (le Temps, le Bossu) à 1 850 m (§ 4). Le XVI est l'Espérance, et rien ne la rend « incorrecte ».
- **Tarot nouveau** : c'est le seul où l'on « sort l'Excuse » avec des enseignes françaises (FAQ05-143, 06-257). Les atouts 6 à 9 y sont les parties du jour : matin, après-midi, soir, et nuit avec « la ronde de nuit ». Le 11 est le canotage sur le lac, soit l'eau et la barque. L'écho avec la « dernière veille » puis le « matin » d'E12 est amusant. Mais le jeu est anachronique (FAQ07-106 renvoie aux XVe et XVIe s.), ses atouts n'ont pas de nom, et le 3 (Jeunesse) ne donne rien. Noté pour mémoire (≈ 1 %).
- **Ordres anciens italiens** (types A et B de Dummett, Ferrare et Bologne) : les vertus y changent de rang. La Force n'y est pas toujours XI, ce qui affaiblit encore une lecture qui dépendrait de la Force.

Aucune variante ne règle les deux points physiques (marcher, écharde) ni l'absence sur les enluminures.

## 3. Iconographie : enluminures et texte de l'énigme

**Atouts III et XI.** On a parcouru la planche complète (`00_parchemin_enluminures_vue_ensemble.jpg`) :

- aucune femme trônant avec sceptre et écu à l'aigle (Impératrice) ;
- aucune femme maîtrisant un lion (Force) ;
- le lion du frontispice est couché, une boule verte sous la patte (armes de Navarre, A27) ;
- les lions de l'écu de Winchester (enluminure 10) sont héraldiques.

**Autres atouts visibles.** Ce sont des rapprochements, pas des correspondances numérotées :

| Enluminure | Motif | Atout évoqué | Explication déjà retenue ailleurs |
|---|---|---|---|
| 1 | soleil rouge, Adam et Ève nus sous l'arbre | VI les Amoureux, XIX le Soleil | Genèse (*In principio*) |
| 6 | balance sous la tente | VIII (XI chez Rider-Waite) la Justice | balance des enluminures et signe zodiacal (A28) |
| 9 | étoile ; croissant de lune ; loup ; bassin sous une cascade ; arbre et oiseau blanc | XVII l'Étoile (eau versée, arbre, oiseau) ; XVIII la Lune (canidé, bassin) | sept jours de la semaine (A66) |
| 10 | soleil à visage | XIX le Soleil (visage au tarot de Marseille) | le Soleil maître du Lion (A28) |
| 11 | vieillard nimbé, capuchonné, au bâton, pieds nus | IX l'Hermite | saint ou mage de l'enluminure (A29, A65) |
| 12 | tour en ruine frappée par la foudre, pluie de feu ; Christ sortant du tombeau ; rayons d'un astre | XVI la Maison-Dieu ; XX le Jugement | « la plus haute tour » aux deux yeux d'*Ultima cena* (Babel) ; Résurrection (A64) |

Aucun de ces rangs ne correspond au numéro de l'enluminure : l'enluminure 3 n'a rien de l'Impératrice, l'enluminure 11 rien de la Force, l'enluminure 9 rien de l'Hermite. Chaque motif a déjà une explication propre dans la chasse. Ce sont des motifs chrétiens et astraux communs, que le tarot a lui-même empruntés. **Ce n'est pas un code de tarot.**

**Le texte d'E12 lu en atouts.** On peut aligner :

| Texte | Atout |
|---|---|
| « Tout commence et tout s'achève » | le Bateleur et le Monde, ou le Mat |
| « J'entends le chant retentir » | la trompette de l'ange du Jugement (XX) |
| « au matin, illuminé par l'astre glorieux » | XIX le Soleil |
| « les eaux enchantées » | XVII l'Étoile, XVIII la Lune |
| « le jour dernier » | XX, le Jugement dernier |

Cela forme une descente XXI → XVII assez jolie. Mais la Vigile pascale (A64 § 5) explique les mêmes phrases avec la même précision, et elle ne fait intervenir **ni le III ni le XI**. Le « jour dernier » est « un jour » (FAQ07-186) qu'on trouve sans lever la tête (FAQ 8 l. 466) : la carte XX ne donne aucun cap.

## 4. Placer deux atouts à 1 850 m « par rapport au point de départ »

### 4.1 Toponymes (`a67_toponymes.py`, `a67_osm_noms.py`)

On a cherché les noms des 22 atouts et leurs motifs (lion, aigle, ange, trompette, chien, loup, écrevisse, atout, tarot, carte, roi, dame, cavalier, valet) dans 1 797 lieux-dits (cadastre de 16 communes et BD TOPO) et dans OSM, sur 9 km autour de la tour.

| Atout | Toponyme | Position | Distance et cap depuis la tour |
|---|---|---|---|
| X la Roue | Impasse de la Roue (voie de service) | 45.43009, 6.03162 | 128 m, 30° |
| XIX le Soleil | Chemin des Deux Soleils (lotissement) | 45.43167, 6.04924 | 1 467 m, 79° |
| IV l'Empereur (III Minchiate) | Allée et Chemin de l'Empereur (plaine) | 45.43408, 6.00000 | 2 466 m, 283° |
| VI les Amoureux | « Les Amoureux », Fontaine des Amoureux | 45.39632, 6.07376 | 4,9 km, 137° |
| XIII la Mort | Roche Morte (hameau ; aussi au cadastre) | 45.40410, 6.01380 | 3 080 m, 205° |
| motif « loup » | Tire-Loup (bois) et Tire Loup et les Tâches (cadastre 38426) | 45.42679, 6.05105 | 1 601 m, 99° |
| « atout » | Atout Cœur (résidence, BD TOPO 2015) | 45.43193, 6.01774 | 1 066 m, 287° |
| XV, XVII, XXI, lion, aigle | Pont du Diable, Gouffre de l'Étoile, Monde Vieux, Tête du Lion, Aigle | — | 8 à 9 km |

**Ni « Impératrice », ni « Force », ni « Justice », ni « Hermite », ni « Temps ».** Aucune paire de toponymes d'atouts n'est à 1 850 m ± 1 %. « Roche Morte » (XIII, à 3,1 km au sud-ouest, vers la plaine) « ne mènerait pas au bon endroit » : c'est un clin d'œil involontaire, Roche Morte étant un nom banal. La carte de Cassini et le cadastre napoléonien n'ont pas été dépouillés : ce sont des images non indexées, à faire à la main (§ 6).

### 4.2 Constructions géométriques (`a67_geometrie.py`)

On compte **8 950 paires** de jonctions à 1 850 m ± 1 %. Parmi elles, 15 ont deux jonctions du lot souple et aucune n'a deux jonctions du lot strict.

**A1. Cadrans à orientation fixe.** Centre : la tour. Le Mat ou le I est au nord, sens horaire ou anti-horaire, N = 21, 22, 24, 25, 41 ou 78. Sur 24 configurations, le III et le XI tombent toujours à 14-317 m d'une jonction quelconque, et jamais sur deux jonctions du lot souple. Seule exception : N = 78, I au nord, sens anti-horaire, où le XI tombe à 74 m d'une jonction souple, à 2,9 km au nord-ouest. **Négatif.**

**A2. Cadrans à orientation libre.** On cherche les paires de jonctions équidistantes du départ (± 50 m) et séparées de 1 850 m.

| Départ | Paires isocèles | avec 1 jonction souple | avec 2 souples | N = 22 (130,9°) | N = 21 (137,1°) | N = 24 (120°) |
|---|---|---|---|---|---|---|
| tour | 200 | 9 | **0** | 0 paire | 0 | 3, aucune souple |
| rue du Rempart | 217 | 15 | 1 (N équivalent 57, sans sens) | 3, aucune souple | 1, non souple | 0 |

Au hasard, on attendrait environ 0,35 paire doublement souple : le résultat est conforme au hasard. Une curiosité : avec 22 arcanes, l'angle III-XI vaut 130,9°, soit un demi-angle de **65,45°**, proche des 65° d'E11 (A65). Le rayon est alors de 1 017 m, et K1 (1 060 m) est dans l'anneau à 43 m près. Mais le point XI correspondant tombe à 62 m d'une jonction non retenue, au cap 258° (45.42709, 6.01752) : dans la plaine, hors de toute jonction retenue. **Négatif.**

**B. Rangée linéaire.** Le Mat est au rempart et les atouts sont rangés tous les 231,25 m, de sorte que le III est à 694 m et le XI à 2 544 m sur une même droite. Depuis la tour, on trouve 14 paires alignées (± 3°). Les 7 qui contiennent une jonction souple partent toutes vers le nord-ouest (cap 310-313°) : le XI tombe sur une jonction souple de la plaine (45.44373, 6.00581), le III jamais. La direction est l'opposé du matin. Avec le I ou le II au rempart : 4 et 1 paires, aucune souple. **Négatif.** K1 est à 4,58 pas de 231,25 m, ce qui n'est pas un nombre entier : **K1 ne peut être ni le III ni le XI d'une rangée partant du rempart.**

**C. K1 pris comme III ou XI** (cadrans de 21 à 25 positions, rayon de K1) : l'autre point tombe dans la plaine ou au nord du bourg, à 24-101 m d'une jonction jamais retenue. Sur le cercle de 1 850 m autour de K1, il y a 17 jonctions, **aucune** souple. **K1 n'a pas de partenaire à 10 stades parmi les jonctions plausibles.**

**D. Table de Winchester, sièges 3 (Gauvain, 48,05°) et 11 (Lucan, 159,8°)** (A21, Arthur au nord). Cette lecture est exclue d'avance par FAQ07-065 (« pas un chevalier »). Testée quand même : angle de 111,75°, rayon de 1 117 m. Le siège 3 tombe à 86 m d'une jonction et le siège 11 à 190 m, aucune retenue. K1 serait dans le siège 9 (Blubrys). **Négatif.**

## 5. Ciel de l'enluminure 9 et atouts XVII à XIX

| Élément du ciel (de gauche à droite) | Lecture « tarot » | Lecture A66 (jours) |
|---|---|---|
| loup + glyphe | XVIII la Lune (canidé ; mais un seul, dans le ciel, avec un glyphe) | Mars, mardi |
| étoile | XVII l'Étoile | Mercure, mercredi |
| arc-en-ciel | — | Jupiter, jeudi |
| émeraude + âne | — | Vénus, vendredi |
| diamant + ancre noire | — | Saturne, samedi |
| arbre aux fruits d'or | XIX le Soleil ? (pas de soleil peint) | Soleil, dimanche |
| croissant de lune | XVIII la Lune | Lune, lundi |

Au sol, le bassin, la cascade, l'arbre et l'oiseau blanc rappellent l'Étoile (XVII). La tour sur la colline et le bassin rappellent la Lune (XVIII). Mais il n'y a ni femme aux deux cruches, ni deux chiens, ni écrevisse : deux poissons et deux cygnes en tiennent lieu. Le tarot ne lit que 2 ou 3 éléments sur 7, dans le désordre. Il n'explique pas les paires verticales imposées (FAQ07-143), ni le loup « important » (FAQ 8 l. 835). **Pas d'unification des deux cryptos.** Le ciel ne contient d'ailleurs ni le III ni le XI.

## 6. Verdict et ce qui trancherait

**Confiance** :
- les « troisième et onzième » sont des atouts du tarot (toutes variantes confondues) : **≈ 5 %**, dont Marseille, III l'Impératrice et XI la Force, ≈ 3 % ;
- le tarot fournit la règle qui les place depuis le rempart : **< 2 %** ;
- effet sur les lectures concurrentes :
  - chemin de croix (A64) : inchangé, mais à pondérer par la remarque sur le masculin (§ 1) ;
  - K1 : inchangé.

**Ce qui tuerait l'hypothèse** (elle est déjà presque morte) :
- une réponse confirmant que les 3e et 11e sont des objets physiques du terrain, ce que suggèrent déjà FAQ06-247 et 07-068 ;
- l'identification de leur nature par une autre série cohérente avec l'écharde, comme le bois de la 11e station ou un titre ;
- un « non » à une question fermée : « Les troisième et onzième ont-ils un lien avec le tarot ? »

**Ce qui la relancerait** :
- une Impératrice ou une femme au lion trouvée sur une enluminure (relecture à la loupe des enluminures 3, 5 et 7, où figure une femme en bleu nimbée, et des marges) ;
- un « Clos de l'Impératrice », « la Force » ou « l'Ermite » sur le cadastre napoléonien de Saint-Maximin ou de Pontcharra (Archives départementales de l'Isère) ou sur la carte de Cassini, à 1 850 m d'un autre nom d'atout et visible du rempart ;
- un objet de bois, sur lequel on marche, nommé d'après un atout près du vallon du Rebouchet ;
- une réponse de l'auteur liant l'Excuse ou le tarot à *Ad vitam æternam*, et non à *Consummatum est*.

**À retenir pour la suite, indépendamment du tarot :**
1. Le masculin spontané de l'auteur (« le onzième », « le treizième », « un de chaque ») est un critère simple pour trier les séries candidates. Il défavorise les stations et les heures.
2. Le demi-angle de 65,45° du cadran à 22 positions est une coïncidence numérique. Il ne donne aucun point (§ 4.2 A2) et ne doit pas être réutilisé sans règle d'orientation.
