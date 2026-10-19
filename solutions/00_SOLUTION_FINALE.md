# Exkalibur — Solution finale

## La réponse en cinq lignes

1. **Où.** Le coffre est près de la **tour d'Avalon**, à Saint-Maximin (Isère), à côté de Pontcharra, dans la vallée du Grésivaudan entre Grenoble et Chambéry (45.4291 N, 6.0308 E). Plus précisément : dans le vallon boisé du ruisseau de Rebouchet, au sud-est de la tour, à environ un kilomètre de son « chemin de rempart ».
2. **Comment on y arrive.** Les onze premières énigmes se résolvent en traçant des lignes sur une carte de l'Europe : une épée, une garde, un « royaume », des distances. La dernière ligne, « l'ultime traversée », aboutit à la tour. Deux autres indices, indépendants de ces tracés, désignent le même lieu : saint Hugues d'Avalon (énigme 8) et le chevalier Bayard, né à un kilomètre (énigme 9).
3. **Le mode d'emploi final.** Depuis le rempart, on repère au matin une clairière à un carrefour de chemins (meilleur candidat : K1, 45.42337 N, 6.04166 E). On suit le ruisseau à gauche jusqu'à une grosse roche mouillée qui barre le passage (deux candidates : le ressaut en aval, à 45.42496 N, 6.04075 E, ou la cascade en amont, à 45.42364 N, 6.04402 E). Dix pas au nord, dix pas à l'est : une souche. Huit pas **plein est**. On creuse à 40 cm, sans détecteur de métaux : le coffre n'est pas détectable.
4. **Point de fouille n° 1 : 45.42371 N, 6.04419 E**, soit 7,5 m au nord et 13,5 m à l'est de la roche avec un pas de 0,75 m.
5. **Confiance.** Zone de la tour d'Avalon : 60 %. Vallon du Rebouchet : 45 %. Carrefour K1 : environ 14 %. Point de fouille n° 1 : 5 à 10 %. Coffre quelque part sur le parcours des quatre carrefours candidats : environ 20 %. La zone est donc notre meilleure hypothèse, pas une certitude ; le § V.5 explique comment ces chiffres sont obtenus.

---

## Comment lire ce document

Les réponses de l'auteur sont notées `FAQ07-019` (FAQ n° 7, question 19) et les rapports de travail A1 à A63 (dans `travail/`). Chaque énigme s'ouvre sur un paragraphe **« Pour situer »** qui présente les personnages, les lieux et les références nécessaires ; un index alphabétique des personnages, des lieux et des termes techniques est en **annexe A**.

Les textes originaux du parchemin sont reproduits en citation, tels qu'ils sont calligraphiés. Toutes les distances sont mesurées de la même façon, à vol d'oiseau sur une sphère de 6 371 km de rayon, comme le font Google Maps et MyMaps, les outils des joueurs ; les écarts en pour cent sont calculés ainsi. Le plan :

- **Partie I — La chasse et sa logique** : le jeu, le principe du zoom, la clé du zodiaque.
- **Partie II — De l'Europe à une tour** : les énigmes 1 à 11, une page chacune.
- **Partie III — Pourquoi la tour d'Avalon** : les trois chemins qui y mènent, et leurs limites.
- **Partie IV — De la tour au coffre** : l'énigme 12, pas à pas, et le protocole de terrain.
- **Partie V — Ce qui est sûr, ce qui ne l'est pas.**
- **Partie VI — Les fils cachés du parchemin.**
- **Annexes** : A. Qui est qui, lieux et termes ; B. Méthode et sources.

Les fichiers `01_…` à `12_…` restent la référence détaillée de chaque énigme.

---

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
- **Temps 2, du monument au trou (énigme 12).** À partir du « chemin de rempart » de ce monument, le texte décrit un itinéraire à pied, à l'échelle du mètre : regarder le paysage au matin, trouver une clairière, suivre un ruisseau jusqu'à une roche, compter ses pas.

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

Ce zodiaque sert une deuxième fois, à la toute fin, pour lire « le jour dernier » de l'énigme 12 (§ IV.5).

---

<div class="pb"></div>

# Partie II — De l'Europe à une tour : les énigmes 1 à 11

Chaque énigme suit le même plan : le signe et l'enluminure ; le texte original ; **Pour situer** (personnages, lieux, références) ; **La clé** (comment on décode) ; **Le résultat** ; **Ce qu'on garde** pour la suite ; **Confiance**. Pour les énigmes 1 à 11, la confiance suppose que les énigmes dont elle dépend sont justes (voir § V.5).

## Énigme 1 — *In principio* : l'épée posée sur l'Europe

**Signe : ♈ Bélier — enluminure 1** (bélier couché sous l'arbre d'Éden).

> Les Asturies dansaient avec les
> voiles, épuisées de chaleur et
> noyées d'espace.
> C'est ici que débute ta quête. La Dame du Lac avait reçu en
> héritage la mission des Celtes : féconder la terre d'Europe d'un
> idéal, après Rome et Athènes. De sa magie, la fée forgea une
> épée si belle, si rayonnante, et si puissante, que seule une âme
> pure, intègre et preuse pouvait avoir l'honneur de la porter.
> Elle la forgea à même le continent, débutant le flanc Ouest de la
> garde en la « belle lionne » de Leon, et les quillons, maîtres du
> feu, prirent forme, se jetant à l'Est entre l'Aragon et le Midi,
> jusqu'à près de 11 lieues vers le Couchant depuis
> Rennes-le-Château, dans ce château où brûle la mémoire du
> pays cathare. Le pommeau brillait au Sud, dans les terres du
> Cid, où le preux devint prince, en ce lieu saint des chants
> maures oubliés, qui, dans l'orgue qui préféra le Dieu latin,
> perpétue le récit du calice de la porte des Apôtres. La Dame prit
> la poignée, et la lame, née dans le tombeau de Pyrène, se
> dressa dans la féerie d'un geste de révolte, traversant la
> Guyenne, l'Anjou, la Bretagne, les Cornouailles, le pays de
> Galles, et franchissant jusqu'au mur d'Hadrien, dans l'une de
> ces ruines de la poésie écossaise, bordant le Loch Nis, où
> Colomba en son temps arrêta la bête sortie des eaux. Fais tes
> tracés, et vois l'épée. Elle est encore dans son rocher.

![Enluminure 1](images/enluminures/enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg)

**Pour situer.** La **Dame du Lac** est la fée des romans arthuriens qui élève Lancelot et remet l'épée Excalibur au roi Arthur. Une épée se décrit en quatre parties : la **lame** ; la **garde**, barre transversale qui protège la main, dont les deux bras s'appellent les **quillons** ; la poignée ; le **pommeau**, boule qui termine la poignée. Le texte place chacune sur un lieu réel par une périphrase :

- la « belle lionne » de León : la cathédrale de León (Espagne), surnommée *Pulchra Leonina* ;
- le château « où brûle la mémoire du pays cathare » : **Montségur** (Ariège), forteresse des cathares, ces chrétiens dissidents dont plus de 200 furent brûlés au pied du château en 1244 ;
- « les terres du Cid, où le preux devint prince » : **Valence** (Espagne), prise en 1094 par le Cid, chevalier castillan héros de la Reconquista ; sa cathédrale, bâtie sur une mosquée, conserve le *Santo Cáliz*, calice vénéré comme le Graal, et possède la Porte des Apôtres ;
- la ruine « bordant le Loch Nis, où Colomba arrêta la bête » : le château d'**Urquhart**, au bord du Loch Ness (Écosse). Saint Columba, moine irlandais du VIe siècle, y aurait repoussé un monstre sorti des eaux ;
- le « tombeau de Pyrène » : les Pyrénées, du nom de la princesse Pyrène que la légende dit ensevelie par Hercule sous ces montagnes.

**La clé.** On trace les droites entre ces lieux. Montségur est à 35,6 km à l'ouest de Rennes-le-Château, et 11 lieues de Paris font 35,7 km (la lieue de Paris vaut 3,25 km ; l'auteur précise que « près de 11 » n'est pas exactement 11, FAQ01-002).

**Le résultat.** Garde León → Montségur ; pommeau à Valence ; lame Valence → Urquhart. Les deux droites se croisent au cœur des Pyrénées (42.83 N, 0.94 O) : la lame « naît dans le tombeau de Pyrène », ce qui confirme le tracé.

**Ce qu'on garde.** « Elle est encore dans son rocher » est une métaphore, pas un lieu à trouver (FAQ01-137) ; l'énigme 12 la reprend (« revenue là où elle n'avait jamais cessé d'être », FAQ06-210) et seule la garde se déplacera, jamais la lame ni le pommeau (FAQ04-063). On garde la **lame**, qui servira d'axe de contrôle (Saint-Palais, point de départ de l'énigme 11, est à 0,2 km de cette lame) ; la **garde**, que les énigmes 4 et 7 déplacent. L'enluminure 1 montre la même géométrie en pointillés sur une carte rouge.

**Confiance : 90 %.**

<div class="pb"></div>

## Énigme 2 — *Terra incognita* : la Tour de Londres

**Signe : ♉ Taureau — enluminure 2** (taureau parmi neuf chevaliers, tour blanche).

> « Rome orpheline, fille d'Énée, toi
> le berceau du monde, où rêveront
> les enfants ! Mon premier pour Hélène
> perdit ses remparts. Mon second fut un Lion, au cœur rouge de
> gloire. Mon troisième est premier de l'Empire de Rome. Mon
> quatrième eut l'aile brûlée en plein vol. Mon cinquième, le
> Grand, prit Perse par le fer. Mon sixième mit l'Arche
> par-dessus les mers. Ma septième, épopée, conta l'Ithaque libre.
> Mon huitième, d'Auvergne, jeté dans le Tibre, plia devant César,
> qui mit en mon dernier, la couronne posthume aux feuilles de
> lauriers. Trouve mon tout, dit LAC. Au centre, dès
> Guillaume, la Tour-Krak boréale s'éleva, et les joyaux du
> trône. »

![Enluminure 2](images/enluminures/enluminure_02_r1_droite_neuf_chevaliers_tour.jpg)

**Pour situer.** Une légende médiévale, reprise par Geoffroy de Monmouth, fait descendre les Bretons de **Brutus**, arrière-petit-fils du Troyen Énée, qui aurait fondé sur la Tamise une « Nouvelle Troie », *Troia Nova* : Londres. **Guillaume le Conquérant**, duc de Normandie devenu roi d'Angleterre en 1066, fit bâtir la **Tour de Londres** (la White Tower), où sont gardés les joyaux de la Couronne. « Krak » renvoie aux grandes forteresses comme le krak des Chevaliers.

**La clé.** C'est une charade dont on garde l'initiale de chaque réponse : **T**roie (Hélène), **R**ichard Cœur de Lion, **O**ctave (premier empereur), **I**care, **A**lexandre le Grand, **N**oé, l'**O**dyssée, **V**ercingétorix (Arverne, mort à Rome), **A**uguste.

**Le résultat.** **TROIA NOVA** : Londres. « Au centre, dès Guillaume, la Tour-Krak » : la **Tour de Londres** (51.5081 N, -0.0759 E). L'enluminure la montre, tour blanche à quatre tourelles.

**Ce qu'on garde.** Le point de départ du tracé de l'énigme 6.

**Confiance : 92 %.**

<div class="pb"></div>

## Énigme 3 — *Ecce homo* : Tintagel

**Signe : ♊ Gémeaux — enluminure 3** (deux couples, un pont, une grille de lettres).

> La terre était prête à border le
> nouveau-né. L'espérance est
> toujours fille d'amour. Je voyais les
> quatre damoiselles et damoiseaux comparaître sur le
> promontoire des Cornouailles, chacun devant prouver sa
> valeur, pour être digne du don de l'autre. L'un d'eux combattit
> un géant, abattit un dragon, et gagna, par le précieux breuvage,
> trois années durant, l'amour de sa belle (__). Le second
> compagnon, traître à l'amour de son roi, mais fidèle à son cœur,
> vola sa dame jusqu'au milieu des flammes (__). Complète le
> carré, et trouve la place forte (________). Ici, Pendragon
> conçut son garçon, et changea la face du monde.

![Enluminure 3](images/enluminures/enluminure_03_r2_gauche_biche_pont_grille.jpg)

**Pour situer.** Deux couples célèbres de la légende. **Tristan et Iseut** : Tristan tue le géant Morholt et un dragon d'Irlande ; un philtre d'amour, bu par erreur, lie les amants (trois ans dans la version de Béroul). **Lancelot et Guenièvre** : Lancelot, le meilleur chevalier d'Arthur, aime la reine Guenièvre et l'arrache au bûcher où elle devait être brûlée. **Uther Pendragon**, aidé par la magie de Merlin, conçoit Arthur avec Ygerne au château de **Tintagel**, promontoire de Cornouailles. Le **carré SATOR** est un carré magique latin de cinq mots de cinq lettres (SATOR AREPO TENET OPERA ROTAS), retrouvé notamment à Pompéi : il se lit de la même façon dans les quatre sens, en lignes comme en colonnes.

**La clé.**

- Les initiales des couples donnent deux paires de lettres, qui remplissent les deux blancs « (__) » du texte : **T**ristan et **I**seut (**TI**), **L**ancelot et **G**uenièvre (**LG**).
- Le carré de l'enluminure a 25 cases, dont **12 portent une lettre et 13 sont vides**. Les 12 lettres peintes sont exactement toutes les occurrences de S, O, R et P du carré SATOR ; les 13 cases vides sont toutes les occurrences de A, T, E et N. Ci-dessous, à gauche le carré tel qu'il est peint (un point = case vide), à droite le carré complété, les lettres ajoutées en minuscules :

```
Carré peint (12 lettres)     Carré complété (+ 13 lettres)

  S  ·  ·  O  R                S  a  t  O  R      SATOR
  ·  R  ·  P  O                a  R  e  P  O      AREPO
  ·  ·  ·  ·  ·                t  e  n  e  t      TENET
  O  P  ·  R  ·                O  P  e  R  a      OPERA
  R  O  ·  ·  S                R  O  t  a  S      ROTAS
```

- Les 13 cases vides contiennent quatre A, quatre T, quatre E et un N, mais seulement **quatre lettres différentes : A, T, E, N**. « Complète le carré » se lit donc comme « trouve les lettres qui manquent », chacune une fois. On ne peut pas utiliser les 13 lettres : avec TI et LG, cela ferait 17 lettres pour un blanc de huit.
- TI + LG + ATEN donne huit lettres, T, I, L, G, A, T, E, N, qui forment l'anagramme exacte de **TINTAGEL** et remplissent le blanc « (________) » de huit caractères du texte (anagramme confirmée par l'auteur, FAQ03-058).

**Le résultat.** **Tintagel** (50.6683 N, -4.7598 E), « où Pendragon conçut son garçon ».

**Ce qu'on garde.** Le point de départ du chemin royal de l'énigme 4.

**Confiance : 95 %.**

<div class="pb"></div>

## Énigme 4 — *Rex Dei gratia* : le chemin royal

**Signe : ♋ Cancer — enluminure 4** (crabe au pied d'un serpent couronné).

> L'aurore, pleine de promesses,
> embrassait le royaume, et dans
> l'élan d'un seul cœur le peuple celte,
> dans sa grande humilité qui confinait à l'innocence, acclamait
> en ce jour béni le roi que Dieu leur avait donné. Le garçon,
> descendant de Rome, fit halte par deux fois. Il s'en alla d'abord
> quérir l'anneau du sacre, à 181 milia vers l'orient, puis fit
> bénir son règne à Thorn Ey. La Dame du Lac déploya les
> quillons sur ce chemin royal.

![Enluminure 4](images/enluminures/enluminure_04_r2_droite_serpent_couronne_saint.jpg)

**Pour situer.** *Rex Dei gratia* : « roi par la grâce de Dieu », formule des souverains médiévaux. **Geoffroy de Monmouth**, clerc gallois, publie vers 1136 l'*Historia regum Britanniae*, qui fixe la biographie d'Arthur ; il y fait couronner Arthur à **Silchester** (la ville romaine de *Calleva*). On y a trouvé en 1785 l'**anneau de Silvianus**, bague romaine maudite qui aurait inspiré l'anneau de Tolkien. **Thorney Island** (*Thorn Ey*, « l'île aux ronces ») est l'îlot de la Tamise où s'élève l'abbaye de **Westminster**, lieu des sacres anglais. Le *mille romain* (*milia passuum*, mille pas) vaut environ 1 480 m.

**La clé.** 181 milles romains = 268,2 km, et Silchester est exactement à 268,2 km à l'est de Tintagel. Thorn Ey = Westminster.

**Le résultat.** Tintagel → Silchester → Westminster : trois points alignés (azimut 72°), sur lesquels la Dame du Lac « déploie les quillons » : la garde de l'épée est redéployée sur ce chemin. L'enluminure 4 montre Westminster sous la neige, l'anneau suspendu à la garde peinte, et le crabe qui numérote l'énigme.

**Ce qu'on garde.** D'abord la preuve que la chasse compte en unités romaines : milles ici, pieds en 8, stades en 12. Le lieu ne ressert pas, mais le tracé ressert par sa direction, ce qui répond à l'auteur (« il est très rare que des solutions finales ne soient pas réutilisées », FAQ03-115) :

- **La direction du chemin royal est celle de la nouvelle garde de l'énigme 7.** Sur la carte (projection de Mercator, celle de Google Maps), le chemin royal est au cap 74,05° et la nouvelle garde au cap 73,8° à 74,4°. Tracée depuis la Sainte-Chapelle avec cette seule direction, la nouvelle garde passe à 2 km de Rennes, de Paimpont et de Lorient : les quillons de l'énigme 4 sont portés de Londres à Paris (rapport A54). Si l'on fait glisser le chemin royal sur la carte jusqu'à poser Westminster sur la Sainte-Chapelle, Tintagel arrive à 1 km de Trécesson et à 2,7 km du Val sans Retour, au cœur de Brocéliande : la garde « s'achève… à travers les bois qui mènent à la cité de l'Autre Monde » (rapport A59 ; 4 à 9 % de chances par hasard, effet voulu à environ 25 %). Lien jugé réel à environ 70 %.
- **Le chemin royal est la deuxième des trois « chutes » de l'épée** de l'énigme 12 (« Tombée par trois fois »), entre l'énigme 1 et l'énigme 7 : un rôle dans le récit, pas une donnée géométrique (rapport A56).

Trois autres réutilisations ont été cherchées et retenues comme confirmations, pas comme dérivations (rapports A49 et A50) :

- **La neige date l'aube.** L'énigme 4 et l'énigme 12 sont les deux seules à décrire une aube (« l'aurore… embrassait le royaume… en ce jour béni » ; « l'endroit m'est apparu au matin, illuminé par l'astre glorieux »). L'auteur dit que la neige « a son importance » (FAQ02-330) et que, dans l'énigme 12, l'astre du matin donne la direction depuis le rempart (FAQ06-166, 07-152). Or cette direction dépend de la saison : la neige dit « hiver » (§ IV.3).
- **Les quillons gardent leur taille.** L'auteur refuse trois fois de dire si la garde déplacée garde sa longueur (« trop tôt », FAQ02-200, 03-026). Elle mesure 604,9 km (León → Montségur), et l'ultime traversée de l'énigme 11 en mesure 606,7 : écart 0,3 % (§ énigme 11).
- **L'enluminure montre la fin.** Le serpent couronné est enroulé sur « un mix entre un animal et une souche » (FAQ03-358) : une souche à couronne, la « souche-majesté » de l'énigme 12, dans la neige, avec le crabe à son pied ; la porte verte d'où sort le cheval blanc est le départ au matin (« ces deux éléments vous seront utiles », avec la ruine de l'enluminure 12, FAQ07-139).

**Confiance : 85 % pour les lieux ; direction réutilisée dans l'énigme 7.**

<div class="pb"></div>

## Énigme 5 — *Lux in tenebris* : Stonehenge et Carnac

**Signe : ♌ Lion — enluminure 10** (grand soleil à visage, cheval blanc cabré, cercle de pierres).

> Des hommes en armure fendant l'air,
> panache au vent, soulevaient le sable
> et la terre sous le galop de leurs
> montures. Ils étaient 24, et rejoignaient le roi, qui les invita
> autour d'une table en bois parfaitement ronde, à la décimale
> près. Le roi, dernier arrivé, sortit d'un fourreau sang et or une
> large épée. À cette vue, les chevaliers posèrent genou en terre,
> et le roi les embrassa comme ses frères. Il leur montra les
> pierres dressées, et leur dit : « nobles compagnons, de
> l'Armorique à la Bretagne, sur ces pierres, je bâtirai mon
> royaume. »
>
> 6.4 - 2.9 - 1.2 - 5.4 - 23.7 - 14.9 - 1.1 - 24.6 - 9.7
>
> 9 - 1 - 7x9 - 1&2 - 3 - C
>
> ηὕρηκα!

![Enluminure 10](images/enluminures/enluminure_10_r5_droite_cheval_blanc_soleil_menhirs.jpg)

**Pour situer.** La **Table ronde de Winchester** est un vrai plateau de chêne de 5,5 m de diamètre, fabriqué vers 1290 et accroché dans le Great Hall de Winchester ; il fut repeint vers 1522 avec Arthur en majesté et les noms de **24 chevaliers**, de Galaad à Mordred. **Stonehenge** est le grand cercle de pierres du Wiltshire ; Geoffroy de Monmouth raconte que Merlin y transporta les pierres d'Irlande. **Carnac** (Morbihan) est célèbre pour ses alignements de milliers de menhirs. Au Moyen Âge, l'« Armorique » est la Bretagne continentale et la « Bretagne » la Grande-Bretagne. « ηὕρηκα » (*eurêka*, « j'ai trouvé ») est le cri attribué à **Archimède**, qui a calculé les premières décimales de **π**, le nombre qui relie le tour d'un cercle à son diamètre (3,14159…).

**La clé.**

- Première ligne : chaque paire `chevalier.lettre` désigne une lettre du nom d'un chevalier de Winchester (6.4 = 4e lettre du nom du chevalier n° 6, en comptant Galaad = 1 à la droite du roi). On lit **STANENGES**, nom médiéval de Stonehenge.
- Seconde ligne : la table « parfaitement ronde, à la décimale près » et l'eurêka désignent π ; les nombres se lisent dans ses décimales et se convertissent en lettres : **CARNAC**.

**Le résultat.** « De l'Armorique à la Bretagne, sur ces pierres, je bâtirai mon royaume » : la droite **Carnac → Stonehenge** est **le royaume**.

![Le royaume Carnac–Stonehenge](images/carte_e5_royaume_carnac_stonehenge.jpg)

*Carte E5 — Le royaume (bleu) : la droite de Carnac, en Armorique, à Stonehenge, en Bretagne au sens ancien (la Grande-Bretagne), 409 km. Seule, elle ne désigne rien. Elle sert à l'énigme 9, qui demande d'aller « à la croisée des chemins, entre la garde et le royaume » : la nouvelle garde de l'énigme 7 (violet, Sainte-Chapelle → Rennes → Lorient) coupe le royaume en forêt de Camors (point rouge). De là, on reparcourt vers l'est les 341 km des 4 C de l'énigme 6 (rose) et l'on arrive à la cathédrale de Chartres, le cinquième C.*

**Ce qu'on garde.** Le royaume (croisé avec la garde en 9) ; **π** (multiplicateur de l'énigme 11) ; la numérotation des 24 chevaliers de Winchester.

**Confiance : 95 %.**

<div class="pb"></div>

## Énigme 6 — *Libera nos a malo* : les 4 C et la Sainte-Chapelle

**Signe : ♍ Vierge — enluminure 7** (pape mitré, clochers, mort d'Harold à Hastings).

> « Il est des forces occultes en
> ce monde, dit le roi, qui ne dorment
> jamais. Nous autres, pauvres
> chevaliers, avons une mission : les combattre. C'est à jamais
> notre devoir. » Sur ces dires, le roi fit convier l'enchanteur, et
> celui-ci les avertit : « preux chevaliers, un avenir m'est apparu,
> et cet avenir est funeste. Le Sépulcre court un grand danger. Il
> vous faudra porter la guerre très loin de vos terres, pour
> protéger la coupe de Vie. Vous en serez les dépositaires. Voilà
> votre quête, qui ne connaîtra pas de fin. »
> Observe la partie, preux contre dieux. Commencera le Père, et
> finiront les cieux.
> Tu as les 4 C, relie-les une à une. Depuis la tour-Krak, en
> passant par le champ de bataille, parcours la même distance,
> jusqu'à te recueillir dans ce lieu très Sainte.

![Enluminure 7](images/enluminures/enluminure_07_r4_gauche_moulin_harold_1066.jpg)

**Pour situer.** « L'enchanteur » est **Merlin**, qui prédit ici les croisades (« le Sépulcre court un grand danger »). Le pape **Urbain II** prêche la première croisade au concile de **Clermont** en 1095. Les « 4 C » sont quatre hauts lieux de l'Église de ce temps :

- **Clermont** : le concile ;
- **Cluny** : grande abbaye bénédictine fondée en 910, dont Urbain II avait été prieur ;
- **Cîteaux** : fondée en 1098, mère de l'ordre cistercien ;
- **Clairvaux** : fondée en 1115 par saint Bernard, qui donna leur règle aux Templiers, les « pauvres chevaliers » du texte.

Le « champ de bataille » est **Hastings**, où Guillaume le Conquérant bat le roi Harold en 1066 (MLXVI sur l'enluminure) ; la ville de **Battle** et son abbaye occupent le site. La **Sainte-Chapelle**, sur l'île de la Cité à Paris, fut bâtie par Saint Louis vers 1245 pour abriter la couronne d'épines du Christ.

**La clé.** Chaque C est donné par un élément différent de l'énigme.

**Clermont, par le prélat et le discours.** Le prélat porte une mitre marquée **MXCV** (1095) et des **clés** à la ceinture, l'attribut du pape : c'est Urbain II. Le discours de Merlin reprend son appel du concile de Clermont (27 novembre 1095) : « Le Sépulcre court un grand danger », « porter la guerre très loin de vos terres ». Un pape de 1095 qui appelle à la guerre pour le Sépulcre, c'est Clermont.

**Cluny, par les clochers.** Les trois clochers peints derrière le plateau ont été identifiés un à un à Cluny : la Tour des Fromages, le clocher de Notre-Dame et le clocher de l'Horloge de l'abbatiale.

![Clochers de Cluny](images/clochers_comparaison_cluny.jpg)

**Clairvaux, par le plateau de jeu.** « Commencera le Père, et finiront les cieux » : on écrit le début du Pater en latin, *PATER NOSTER QUI ES IN CAELIS*, qui commence par le Père et finit par les cieux. Ce sont **24 lettres**, une par intersection du plateau, posées dans l'ordre de lecture : ligne par ligne, de gauche à droite et de haut en bas. Le titre (*Libera nos a malo*) et le mot hébreu **אמן** (« Amen ») peint sur le toit sont la fin de la même prière.

- Les sept pions rouges couvrent **A, R, U, C, A, L, I**.
- On ajoute le jeton rouge « **5** », V en chiffres romains, et le « **10** » du centre, X.
- On obtient l'anagramme exacte de **CLAIRVAUX**, comme l'annonce l'auteur (« l'anagramme vous permet de correctement identifier le lieu », FAQ04-189). Son « oui » répond aussi à la question « reste-t-il des lettres de côté ? » : ce sont les pions bleus et les cases vides, dont aucune lecture ne dépasse le hasard sur plus de 6 000 combinaisons (rapport A62).
- Pour cet ordre de pose, la probabilité d'un tel résultat par hasard est de 1,7 sur 100 000.
- Le plateau ne sert qu'une fois (FAQ 8) ; il ne code pas la Table de Winchester : 3 552 correspondances cases ↔ sièges ont été testées, sans résultat au-dessus du hasard (rapport A57).

![Le plateau de l'enluminure 7](images/e6_plateau_clairvaux.jpg)

*Le plateau relevé intersection par intersection, avec la lettre du Pater posée sur chacune. Les lettres rouges, plus le 5 (V) et le 10 (X), donnent CLAIRVAUX. Les pions bleus (P, T, E, R, T, I, E) et le jeton bleu T ne forment aucun lieu ; leur rôle n'est pas éclairci.*

**Cîteaux, abbaye-mère de Clairvaux.** Rien dans l'enluminure ne le montre directement. Mais l'anagramme identifie « le lieu, et pas que » (FAQ04-189) : Clairvaux, mais aussi saint Bernard, venu de Cîteaux pour fonder Clairvaux, troisième fille de Cîteaux. C'est aussi le seul lieu notable en C qui ferme la chaîne à la bonne longueur. Sur 345 abbayes, cathédrales et villes en C testées, seuls Cîteaux et une banlieue de Dijon conviennent à 1 % près. Les candidats voisins par le thème ratent tous : Champmol −1,3 %, Châtillon-sur-Seine −1,7 %, Charlieu −2,5 %, Grande-Chartreuse +60 %. Limite : ce critère de longueur est celui qui sert ensuite à confirmer la Sainte-Chapelle (la chaîne des 4 C doit égaler la distance Tour de Londres → Sainte-Chapelle). Pour Cîteaux, l'accord final de 0,14 % n'est donc pas une confirmation indépendante : il a servi à le choisir. Il ne confirme vraiment que les trois autres C.

L'ordre évident, sans aller-retour, va du sud au nord et suit la chronologie (1095, 1098, 1115) : **Clermont → Cluny → Cîteaux → Clairvaux, 341,1 km**.

![Les 4 C](images/carte_e6_quatre_c.jpg)

*Carte E6 — Les 4 C reliés une à une. Clermont → Cluny : 141,4 km, cap 58,5°. Cluny → Cîteaux : 84,0 km, cap 23,1°. Cîteaux → Clairvaux : 115,7 km, cap 348,7°. Total : 341,12 km, contre 341,60 km de la Tour de Londres à la Sainte-Chapelle (écart −0,14 %). Caps géodésiques au départ de chaque segment, comptés depuis le nord.*

**Le résultat.** Depuis la Tour de Londres (la « tour-Krak » de l'énigme 2), en passant par Battle (à 0,4 km de la droite), 341 km mènent à la **Sainte-Chapelle** (341,60 km, écart 0,14 %). Le « e » de « très Sainte » est voulu : il désigne la Sainte-Chapelle.

**Ce qu'on garde.** Le lieu (point de départ des énigmes 7 et 8) et la **distance de 341 km**, reparcourue en 9. Curiosité : les quatre C sont sur un même cercle à 1 km près (centre près de Sancerre, rayon d'environ 175 km : 174,6 à 176,5 km selon le calcul, rapports A30 et A33).

**Confiance : 4 C 95 % (pris seuls : Clairvaux 98 %, Cluny 95 %, Clermont 90 %, Cîteaux 85 %) ; Sainte-Chapelle 90 %.**

<div class="pb"></div>

## Énigme 7 — *Sub rosa* : la nouvelle garde

**Signe : ♎ Balance — enluminure 6** (tente rouge, cerf, balance entre deux juments).

> Bayeux Evad.Ecfv
>
> Parti au combat, et blessé d'un coup
> de lance, le roi la récupéra, non sans l'avoir essuyée, et l'offrit à
> sa dame après le combat. « Vous êtes blessé mon roi ? »
> Mais non, le trait qui l'a percé, goutte de sang n'avait versé.
> Depuis le lieu très saint, suis la déroute devant le Conquérant,
> et trace la nouvelle garde.
> Elle s'achève à l'Orient, à travers les bois qui mènent à la cité
> de l'Autre Monde.

![Enluminure 6](images/enluminures/enluminure_06_r3_droite_tente_cerf_balance.jpg)

**Pour situer.** La **tapisserie de Bayeux** est une broderie de 70 m du XIe siècle qui raconte la conquête de l'Angleterre par Guillaume. Une de ses scènes montre Guillaume poursuivant le duc **Conan II de Bretagne**, qui fuit de Dol vers **Rennes**. *Sub rosa* (« sous la rose ») signifie « en secret ». **Brocéliande** est la forêt légendaire de Merlin et de la fée Viviane, identifiée à la forêt de Paimpont, près de Rennes ; dans les légendes celtes, l'**Autre Monde** est le royaume des fées et des morts.

**La clé.** « Evad.Ecfv » sont les initiales de la légende latine de la scène : *Et venerunt ad Dol, et Conan fuga vertit* (« et ils vinrent à Dol, et Conan prit la fuite ») ; la scène suivante porte le mot **REDNES**, Rennes. L'enluminure 6 reproduit la motte de Rennes telle que la tapisserie la dessine.

**Le résultat.** Depuis « le lieu très saint » (la Sainte-Chapelle), la droite vers Rennes, prolongée, traverse Brocéliande (Paimpont à 1 km) et finit à **Lorient** (« l'Orient »). Sur la carte, elle est parallèle au chemin royal de l'énigme 4 (cap 74,4° contre 74,05°), et non à la garde de l'énigme 1 (13° d'écart) ; elle coupe la lame à 81°. Ce sont les quillons de l'énigme 4, portés de Londres à Paris. Tracée depuis la Sainte-Chapelle avec cette seule direction, elle passe à 2 km de Rennes et de Lorient, et à 50 km de Dol : c'est un argument pour Rennes contre Dol (rapport A54). Limites : ce parallélisme est celui de l'écran ; en géométrie stricte, l'écart est de 1,7° avec le chemin royal, contre 14,3° avec la garde de l'énigme 1, et un accord aussi bon sur la carte arrive par hasard dans 0,4 à 3 % des cas. Autre limite : l'auteur dit que c'est l'énigme qui envoie le plus souvent sur de fausses pistes ; le contrôle par l'énigme 9 (Chartres à 0,2 % de la distance) rassure.

**Ce qu'on garde.** « La garde », que l'énigme 9 croise avec « le royaume ».

**Confiance : 82 %** (ancrage à Rennes, et non à Dol, environ 88 %).

![Carte détail](images/carte_02_detail_manche_bretagne_paris.jpg)

*Carte 2 — Détail entre Cornouailles, Bretagne et Paris : chemin royal (vert), royaume Carnac–Stonehenge (cyan), Tour de Londres → Battle → Sainte-Chapelle (pointillés bleus), nouvelle garde (violet), île de la Cité → Payns (brun), croisée → Chartres (rose).*

<div class="pb"></div>

## Énigme 8 — *Ultima cena* : Lincoln, Payns, et le premier nom d'Avalon

**Signe : ♏ Scorpion — enluminure 12** (tour en construction à deux rosaces, ciel rouge). Le lien zodiacal est faible ; l'association tient surtout par la tour aux deux yeux.

> L'un d'eux l'avait trahi. À l'heure
> la plus grave, le roi convoqua les
> braves, mais deux manquaient à
> l'appel. Il leur demanda d'aller bâtir la plus haute tour jamais
> construite, et d'y accoler ses deux yeux. Ainsi, jamais plus, du
> nord au sud, de l'entrée du Styx aux grilles de Saint-Pierre,
> de cette frontière entre le ciel et la Terre, il ne se verrait trompé
> par l'un de ses frères.
> Compte les pétales de la fleur de Patmos, et l'an de grâce qui
> vit mourir le numéro 1.
> Multiplie-les au carré, car il y a deux monstres dans ton
> épopée, et depuis l'île sainte, en mesure de pèlerin, marche vers
> la Jérusalem terrestre.
> Tu trouveras l'humble serviteur du Graal.

![Enluminure 12](images/enluminures/enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg)

**Pour situer.**

- *Ultima cena* : la Cène, dernier repas du Christ, où il annonce la trahison de Judas (« l'un d'eux l'avait trahi »).
- La **cathédrale de Lincoln** (Angleterre) fut le plus haut édifice du monde de 1311 à 1548, date à laquelle sa flèche s'effondra. Ses deux grandes rosaces s'appellent le *Dean's Eye* et le *Bishop's Eye* : « l'œil du doyen » et « l'œil de l'évêque ».
- **Patmos** est l'île grecque où saint Jean écrivit l'Apocalypse ; la « fleur de Patmos » est la grande rose de l'Apocalypse de la Sainte-Chapelle. Dans l'Apocalypse, 666 est le nombre de la Bête, et il y a deux bêtes : celle de la mer et celle de la terre (« deux monstres »).
- **Hugues de Payns** (vers 1070-1136), seigneur de Payns près de Troyes, fonde vers 1120 les « pauvres chevaliers du Christ », futurs **Templiers**, pour protéger les pèlerins de Jérusalem.
- **Saint Hugues de Lincoln**, dit **Hugues d'Avalon** (vers 1140-1200), est né au château d'Avalon, à Saint-Maximin (Isère). Moine chartreux à la Grande-Chartreuse, il devient évêque de Lincoln en 1186 et y reconstruit la cathédrale. La tour actuelle d'Avalon a été relevée en 1895 par les Chartreux, en son honneur, sur les ruines du donjon.

**La clé.** L'énigme se résout en quatre étapes. Les deux premières identifient deux nombres, la troisième les transforme en une distance, la quatrième fait un pas de côté qui donne le nom d'Avalon.

*Étape 1 — La tour : « bâtir la plus haute tour jamais construite, et y accoler ses deux yeux ».*

- « La plus haute tour jamais construite » : la tour centrale de la **cathédrale de Lincoln**. Avec sa flèche (environ 160 m), elle fut le plus haut édifice du monde de 1311 à 1548, date de l'effondrement de la flèche. L'auteur confirme qu'elle « existe encore, mais pas en entier » (FAQ07-016). Cela date aussi le parchemin : avant 1548.
- « Ses deux yeux » : les deux grandes rosaces de Lincoln portent un nom, le *Dean's Eye* (au nord) et le *Bishop's Eye* (au sud). Une vie de saint Hugues, écrite au XIIIe siècle, associe le nord au diable et le sud au Saint-Esprit : c'est le « du nord au sud, de l'entrée du Styx aux grilles de Saint-Pierre » du texte.
- L'enluminure 12 confirme : une tour en construction, un œil rouge reptilien (le nord, l'enfer) et un œil vert humain (le sud, le paradis), une cloche accolée.

*Étape 2 — Deux nombres : « compte les pétales de la fleur de Patmos, et l'an de grâce qui vit mourir le numéro 1 ».*

- **Les pétales : 18.** La « fleur de Patmos » n'est pas une fleur botanique (FAQ03-218) et on l'a déjà rencontrée (FAQ04-009) : c'est la grande **rose de l'Apocalypse de la Sainte-Chapelle**, le « lieu très Sainte » de l'énigme 6, dont le vitrail illustre le livre écrit par saint Jean à Patmos. Un indice vidéo officiel parle de « deux tours de pétales » : la rose a une première couronne de 6 lobes autour du centre, puis une seconde de 12 compartiments, soit 6 + 12 = **18**.
- **L'année : 37.** Le même indice vidéo dit : « De l'un des deux absents, les chiffres bien classés iront aux eaux du fils te quérir le premier. » Les « deux absents » qui « manquaient à l'appel » sont les deux évangélistes qui ne font pas partie des Douze apôtres, **Marc et Luc**. « Les chiffres bien classés » d'un évangile sont une référence chapitre-verset : **Luc 3,1**. Ce verset date le début de la prédication de Jean-Baptiste par « la quinzième année du règne de Tibère César », puis nomme dans l'ordre Pilate, Hérode et Philippe : Tibère est le « numéro 1 » de cette liste, et le chapitre conduit « aux eaux du fils », le baptême de Jésus (Luc 3,21-22). L'empereur **Tibère** est mort en **l'an 37**, une date sans controverse (FAQ04-067). L'auteur confirme que « numéro un colle tout à fait » à sa description (FAQ06-154).
- **Les livres chiffrés vont dans le même sens.** Sur la planche, plusieurs personnages auréolés tiennent un livre marqué d'un chiffre romain : I (enluminure 12), II (enluminure 2), II répété quatre fois en sautoir (enluminure 11, peut-être XII), III (enluminure 5, saint André), VI (enluminure 10) ; le livre de Judas (enluminure 8) porte un sautoir et un cercle, peut-être X. L'auteur dit que c'est « le même livre », que les chiffres comptent, et que ces livres résolvent une énigme précise en identifiant « en partie » le numéro 1 de cette énigme (FAQ06-183, FAQ07-291). Lus comme des chapitres de l'Évangile de Luc, I, II, III et VI donnent Luc 1 à 3 et 6 : le recensement d'Auguste (Luc 2,1), la liste ouverte par Tibère (Luc 3,1), le baptême, « les eaux du fils » (Luc 3,21-22), et l'appel des Douze (Luc 6,13-16). Cette lecture soutient Tibère (35 %) ; lus comme des chapitres de l'Apocalypse (I = Patmos, VI = le cavalier au cheval blanc de l'enluminure 10, XII = le dragon de l'enluminure 11), ils ne désignent pas Tibère (30 %) (rapport A24).

*Étape 3 — Le calcul : « multiplie-les au carré, car il y a deux monstres dans ton épopée, et depuis l'île sainte, en mesure de pèlerin, marche vers la Jérusalem terrestre ».*

| Ce que dit le texte | Ce qu'on fait | Résultat |
|---|---|---|
| « Multiplie-les » | 18 pétales × 37 ans | **666**, le nombre de la Bête de l'Apocalypse (Ap 13,18) |
| « au carré, car il y a deux monstres » | l'Apocalypse a deux bêtes, celle de la mer et celle de la terre : 666 × 666 | **443 556** |
| « en mesure de pèlerin » | le pèlerin va à pied ; l'indice vidéo insiste (« pas un, pas deux, pas trois, mais cinq… fais un pas ») : le pas romain vaut **cinq pieds**, l'unité est donc le **pied romain** (0,2957 m), cohérente avec les milles de l'énigme 4 | 443 556 pieds = **131,2 km** |
| « depuis l'île sainte » | l'île déjà rencontrée qui porte le « lieu très saint » : l'**île de la Cité**, où est la Sainte-Chapelle | point de départ |
| « marche vers la Jérusalem terrestre » | on part dans la direction de Jérusalem (cap 112°, vers l'est-sud-est) et l'on s'arrête après 131,2 km | point d'arrivée **48.3918 N, 3.9891 E**, à la limite des communes de Villacerf et de **Payns** (Aube), à 1,4 km du musée Hugues-de-Payns |

« Tu trouveras l'humble serviteur du Graal » : le calcul ne donne pas une ville mais un point. Le village le plus proche de ce point est **Payns** (Troyes, à une douzaine de kilomètres au sud-est, ne joue aucun rôle). Payns est le village natal d'**Hugues de Payns**, fondateur des « pauvres chevaliers du Christ », les Templiers (l'indice vidéo dit « Va, pauvre chevalier »). Dans le *Parzival* de Wolfram, ce sont des templiers qui gardent le Graal à Montsalvage : Hugues est bien un « serviteur du Graal ». Contrôle inverse : de l'île de la Cité au musée Hugues-de-Payns, il y a 130,6 km, soit 99,6 % des 666² pieds romains.

*Étape 4 — La concaténation : Hugues + Lincoln.* L'auteur explique qu'il faut identifier « une chose dans l'énigme et une chose dans l'enluminure, et en les concaténant, on obtient quelque chose de très précieux » (FAQ07-019). Dans le texte, on a trouvé **Hugues** (de Payns) ; dans l'image, **Lincoln**. Accolés : **saint Hugues de Lincoln**, plus connu sous le nom d'**Hugues d'Avalon**, né vers 1140 dans le donjon d'Avalon, à Saint-Maximin (Isère). C'est la première désignation de la zone finale. L'auteur parle d'un raccourci vers le chemin de rempart « sans passer par Montsalvage » (FAQ07-202). Le prénom **Hugues** ne dépend pas de la précision du calcul : « l'humble serviteur du Graal », fondateur des « pauvres chevaliers », désigne Hugues de Payns même si le point d'arrivée tombe un peu à côté ; et l'autre candidat proche, Hugues de Champagne, comte de Troyes devenu simple templier, porte aussi ce prénom. Seul le calcul 666 → Payns est fragile ; le passage à Hugues d'Avalon ne l'est pas.

**Les faiblesses de cette clé.**

- Le compte de **18 pétales** est compatible avec les photos de la rose, mais 12 (6 + 6) ou 36 (12 + 24) se défendent aussi ; 18 est surtout justifié à rebours, parce que 18 × 37 donne le nombre symbolique 666.
- Tibère n'est que le *deuxième* empereur romain ; sa lecture comme « numéro 1 » repose sur Luc 3,1 et sur l'indice vidéo.
- Le point d'arrivée tombe dans la commune voisine de Villacerf, à 1,4 km du musée Hugues-de-Payns : l'écart latéral (1,3 km) vaut 1,0 % de la distance, à la limite du seuil de 1 % au-delà duquel l'auteur juge l'écart « très mauvais signe » (FAQ02-277).
- Compté en coudées au lieu de pieds, le même 666² tombe à 1,0 km de **Clairvaux** (écart latéral 0,3 %), meilleur ajustement. Clairvaux est écarté parce qu'il est déjà l'un des 4 C de l'énigme 6, alors que l'énigme 8 demande un lieu nouveau (FAQ03-036). La tension est réelle : l'anagramme du plateau de l'énigme 6 désigne Clairvaux « et pas que », c'est-à-dire aussi saint Bernard, qui a écrit l'éloge des Templiers et pourrait être un « serviteur du Graal ». Nous gardons Payns pour trois raisons : la règle d'un lieu nouveau ; la « mesure de pèlerin », qui désigne le pas et donc le pied plutôt que la coudée ; et le prénom Hugues, seul à mener à Avalon avec Lincoln. Si le serviteur était Bernard, la concaténation de l'étape 4 ne fonctionnerait plus.
- Une grille de 61 750 combinaisons (nombres de pétales, « numéros 1 », unités, îles) donne 11 succès au seuil de 1 %, dont aucun sur Payns (rapport A13).

**Le résultat.** **Payns**, patrie d'Hugues de Payns ; puis, par concaténation avec Lincoln, **saint Hugues d'Avalon**, né au donjon d'Avalon. La tour actuelle d'Avalon a été relevée en 1895 par les Chartreux sur ce donjon.

**Ce qu'on garde.** Le nom de la zone finale, obtenu sans l'énigme 11 et sans dépendre de la précision du calcul 666 : Lincoln et le prénom Hugues suffisent. C'est le premier des trois chemins vers Avalon (partie III).

**Confiance : Lincoln 90 %, Hugues d'Avalon 95 % comme fait historique ; calcul 666 → Payns 40 %.**

<div class="pb"></div>

## Énigme 9 — *Noli me tangere* : le narrateur, la honte et la gloire, le cinquième C

**Signe : ♐ Sagittaire — enluminure 8** (géant à trois têtes, archer, planète Jupiter).

> Il combattit vaillamment jusqu'à ce
> que l'adversaire lui porte un coup
> mortel. « Adieu mes frères.
> N'abandonnez pas la quête. Souvenez-vous toujours, dans les
> moments de doute, de vous tourner vers le ciel. » Je jurai de
> garder l'objet tant convoité, et me retirai. Un millénaire a passé,
> et tout ce dont je me souviens, c'est le prix de la trahison, et sa
> couleur. Pour en conjurer le sort, je transformerai ce jour
> de honte en jour de gloire. D'ici là, j'arrivai à la croisée des
> chemins, entre la garde et le royaume, et parcourus la même
> distance des 4 C, vers l'Est, jusqu'à l'avant-dernier C.

![Enluminure 8](images/enluminures/enluminure_08_r4_droite_geant_trois_tetes_jupiter.jpg)

**Pour situer.**

- *Noli me tangere* (« ne me touche pas ») : parole du Christ ressuscité à Marie-Madeleine, au matin de Pâques.
- Le roi meurt à la **bataille de Camlann**, trahi par **Mordred**, son neveu (ou son fils), qui a usurpé le trône.
- **Pierre Terrail, seigneur de Bayard** (vers 1476-1524), est né au château Bayard, à Pontcharra (Isère), à un kilomètre de la tour d'Avalon. Surnommé « le chevalier sans peur et sans reproche », puis « le dernier chevalier », il arma François Ier chevalier après la victoire de Marignan (1515) et défendit Mézières en 1521. Il fut mortellement blessé le **30 avril 1524**, pendant la retraite de la Sesia en Italie, face à l'armée impériale où combattait le **connétable de Bourbon**, grand seigneur français passé à l'ennemi en 1523. La tradition rapporte que Bourbon s'apitoya sur Bayard mourant, qui lui répondit que c'était lui, le traître, qu'il fallait plaindre.
- **Judas** livra le Christ pour **trente deniers** ; l'art médiéval l'habille de **jaune**, couleur de la trahison.
- La **cathédrale de Chartres** est célèbre pour son labyrinthe dessiné au sol de la nef.

**La clé, première partie : qui parle ?** Le texte est écrit à la première personne. Il faut identifier ce « je », car son nom servira deux fois : pour le raccourci vers Avalon (plus bas) et pour le « dernier chevalier » de l'énigme 11. On procède par élimination, en trois filtres.

*Filtre 1 — l'époque, donnée par le texte.* « Il combattit vaillamment jusqu'à ce que l'adversaire lui porte un coup mortel » : c'est la mort du roi Arthur à Camlann, que la tradition place vers 537-542 (le passage se lit aussi comme la mort du Christ ; l'auteur confirme la double lecture, FAQ06-036). Puis : « Un millénaire a passé ». Le narrateur écrit donc mille ans après Arthur, vers **1500-1550** ; l'auteur insiste sur le chiffre (900 ans, « vous commencez à vous éloigner », FAQ07-060). Deux bornes le confirment : il « aurait pu » imprimer son parchemin, donc il vit après 1450 (FAQ06-241) ; et pour lui la flèche de Lincoln (énigme 8) est encore la plus haute tour du monde, donc il écrit avant sa chute en 1548.

*Filtre 2 — le profil, donné par le texte.* Le narrateur se souvient d'une **trahison** (« le prix de la trahison, et sa couleur ») et veut **réparer une honte** (« je transformerai ce jour de honte en jour de gloire »). C'est un homme d'armes, fidèle à un idéal de chevalerie arthurienne, qui a eu affaire à un traître.

*Filtre 3 — le portrait-robot, donné par l'auteur dans les FAQ.* Interrogé des centaines de fois sur le narrateur, l'auteur a laissé passer une quarantaine de traits (grille complète : rapport A32). Les plus discriminants :

| Ce que dit l'auteur | FAQ |
|---|---|
| Un personnage historique réel, « de premier ordre », dont une partie de la vie a été romancée | 04-137, 04-176, 07-077 |
| Enseigné à l'école ; des rues portent ses prénom et nom ; il a une statue | 06-281, 07-047, 07-265 |
| Il a eu au moins un enfant | 07-029 |
| « Pur », par consensus ; quelque chose à se reprocher ? « Non, pas grand-chose » ; mais pas « bienheureux » (ni saint ni béatifié) | 06-116, 04-103, 07-026 |
| Il a donné sa vie pour sa cause, et subi des actes lâches | 06-128, 07-119 |
| A-t-il pu être considéré comme « le dernier chevalier » ? « Dans le contexte de la chasse, une excellente question à se poser » | 07-222 |
| Un grand texte arthurien du Moyen Âge l'a « fortement inspiré » | 04-116 |

*Le candidat qui passe les trois filtres : **Bayard**.* Pierre Terrail de Bayard (vers 1476-1524) vit dans la bonne fenêtre. On l'appelle « le chevalier **sans reproche** » (écho direct de « pas grand-chose à se reprocher ») et « **le dernier chevalier** ». Il est mort le 30 avril 1524, frappé dans le dos par un tir d'arquebuse (un « acte lâche »), face à l'armée où servait le connétable de Bourbon, le grand **traître** de son temps. Sa vie a été romancée dès 1527 par le *Loyal Serviteur*. Il figure dans tous les manuels scolaires (Marignan, 1515), il a des statues (Grenoble, Pontcharra, Mézières), des rues Pierre-Bayard, et une fille, Jeanne. Il n'est pas canonisé.

*Les autres sont éliminés.* Dix-huit candidats ont été passés à la même grille (rapports A14 et A32) ; chacun bute sur au moins un trait. Exemples : Du Guesclin (mort en 1380) et Jacques de Molay (1314) sont trop tôt pour le « millénaire » ; Jeanne d'Arc et Thomas More sont saints, et Jeanne est une femme (le narrateur est un homme, FAQ07-225) ; Rabelais ou Ronsard ne sont pas morts pour une cause ; La Trémoille ou La Palice n'ont ni la notoriété scolaire ni les statues.

*Ce qui reste fragile.* Aucun texte ne relie Bayard à un roman arthurien précis (FAQ04-116 non vérifiée pour lui). Et la FAQ 8 laisse entendre que le « dernier chevalier » de l'énigme 11 et le narrateur pourraient être deux personnes. On n'utilise volontairement **pas** le fait que Bayard soit né à côté d'Avalon pour l'identifier : sinon le « deuxième chemin vers Avalon » ci-dessous tournerait en rond. **Confiance : 65 %.**

**La clé, seconde partie : la trahison et le chemin.**

- **Le prix de la trahison et sa couleur** : les trente deniers et le **jaune** de Judas (le personnage sans auréole, vêtu de jaune et de bleu, de l'enluminure 8). Après la trahison de Bourbon, le bourreau barbouilla d'ocre jaune les portes de son hôtel parisien.
- **Le jour de honte** est le Vendredi saint, jour de la trahison, lu à trois niveaux : Judas, Mordred à Camlann, la trahison de Bourbon. **Le jour de gloire** est une date de la vie de Bayard : Mézières (27 septembre 1521) ou sa mort (30 avril 1524).
- **La géométrie.** La garde (énigme 7) et le royaume (énigme 5) se croisent en forêt de **Camors** (Morbihan). De là, on reparcourt les 341 km des 4 C vers l'est : la cathédrale de **Chartres** (340,3 km, écart −0,2 %), cinquième C, dont le labyrinthe orne la lettrine de l'énigme. Chartres est aussi désigné par deux indices indépendants de cette géométrie : la lettrine en labyrinthe, et l'énigme suivante, dont la nappe copie le vitrail du Zodiaque de Chartres. Chambord, à la même distance mais moins précis (−0,6 % contre −0,2 %), n'a aucun de ces appuis. Limite : le vitrail de Chartres est le plus célèbre vitrail du zodiaque de France, et le zodiaque est un fil de toute la chasse ; l'auteur a pu le choisir pour ce thème, indépendamment de l'énigme 9.

![La croisée des chemins et le cinquième C](images/carte_e9_croisee_chartres.jpg)

**Le résultat.** Chartres (48.4478 N, 1.4875 E), et le narrateur Bayard.

**Ce qu'on garde.** Trois choses.

- **Chartres, pour lire l'énigme 10.** La nappe de l'enluminure suivante copie le vitrail du Zodiaque de la cathédrale de Chartres : c'est en connaissant Chartres qu'on sait à quel vitrail la comparer.
- **Le narrateur et sa maison natale.** Bayard est né au château Bayard, à Pontcharra (Isère). C'est le « lieu du dernier chevalier » qu'utilisera l'énigme 11.
- **Un raccourci vers la fin.** À la question « vaut-il mieux trouver le jour de honte ou le lieu de la dernière bataille du narrateur ? », l'auteur répond que comprendre le jour de honte est « un pas de géant », « un raccourci qui vous évite de passer par d'autres étapes plus longues » (FAQ07-069). Notre lecture de ce raccourci, en trois temps :
  1. *Le jour de honte, c'est la trahison.* Côté légende, Arthur, trahi par Mordred, est mortellement blessé à Camlann, et les fées l'emmènent à **Avalon**. Cela donne un **nom**, repris par l'énigme 12 (« laissé son épée aux portes d'Avalon ») ; mais c'est l'Avalon du mythe, pas encore un lieu sur la carte.
  2. *Le jour de gloire désigne le narrateur.* Changer « ce jour de honte en jour de gloire », c'est réparer une trahison : Bayard, mort face au traître Bourbon. Cela donne un **lieu réel** : son château natal, à Pontcharra.
  3. *Les deux se rencontrent.* À 1,15 km du château Bayard se trouve un lieu réel nommé **Avalon**, avec sa tour. Le nom du mythe et la maison du narrateur tombent au même endroit, sans avoir besoin de l'énigme 11 (Saint-Palais, π, l'angle de 65°).

  C'est le **deuxième chemin vers Avalon** (partie III). Sa solidité dépend entièrement de l'identification du narrateur (65 %), qui doit tenir sans l'argument « né près d'Avalon ».

**Confiance : Bayard 65 %, Chartres 75 % (Chambord 10 %), Camors 60 %.**

<div class="pb"></div>

## Énigme 10 — *Omnia vincit amor* : l'Écosse et une distance

**Signe : ♑ Capricorne — enluminure 5** (table à nappe ornée, bannière, joueur de cornemuse). Le lien zodiacal est faible ; l'association tient par la nappe et la barque.

> Le roi allait rejoindre en barque le
> château de la gardienne de lumière.
> Ils avaient tournoyé tous deux, tels
> des papillons de nuit, l'une autour de l'Amour, l'autre autour
> de Rome, deux flammes aussi brûlantes, jusqu'à se consumer
> par le feu, et revenir à la Terre. Rome et Amour. Nomme-les.
> Respecte la règle à la lettre, et prononce le nom de la Terre du
> 10ème père. (_)
> Prononce enfin le nom de Dieu. Garde ses trois premières
> lettres. (___)
> Sur l'île au sud, elles entouraient le roi, parmi ses fiers aïeux.
> Compte-les, et mesure la distance qui les sépare de la
> gardienne.

![Enluminure 5](images/enluminures/enluminure_05_r3_gauche_table_blasons_musicien.jpg)

**Pour situer.** *Omnia vincit amor* (« l'amour triomphe de tout ») est un vers de Virgile. **ROMA** lu à l'envers donne **AMOR** : c'est un palindrome célèbre. La **Règle du Temple** est la règle de vie des Templiers, adoptée au concile de Troyes en 1129 ; sa liste des pères présents y numérote les participants. **Eilean Donan** est un château des Highlands, sur un îlot relié aujourd'hui par un pont, jadis accessible seulement en barque. **Machrie Moor** est un ensemble de six cercles de pierres néolithiques sur l'île d'**Arran**, au sud ; l'un d'eux porte le nom du « siège de Fingal », héros gaélique (Fionn mac Cumhaill).

**La clé.**

- **La nappe donne SCOTLAND, en quatre temps.**
  1. *Le modèle.* L'énigme 9 vient de mener à Chartres. La nappe bleue de l'enluminure copie justement un vitrail de cette cathédrale : le **vitrail du Zodiaque et des travaux des mois de la cathédrale de Chartres** (baie 28a, XIIIe siècle). Ce vitrail aligne des médaillons ronds en deux colonnes et des quadrilobes au centre : d'un côté les **douze mois** (chacun illustré par le travail des champs du mois), de l'autre les **douze signes** du zodiaque. Sur la nappe, ces colonnes sont couchées à l'horizontale : deux rangées de médaillons ronds et une rangée de quadrilobes entre elles.
  2. *Les intrus.* En comparant la nappe au vitrail, on constate que huit médaillons ne montrent plus leur image d'origine. À la place d'un **mois**, l'auteur a peint un **sablier** (le temps qui passe) ; à la place d'un **signe**, une **étoile**.
  3. *Ce qui manque.* On note ce que chaque intrus remplace. Les sabliers occupent les cases d'**A**vril, d'**O**ctobre, de **N**ovembre et de **D**écembre ; les étoiles celles du **T**aureau, du **C**ancer, du **L**ion et du **S**agittaire. Ces huit cases ont été vérifiées sur les inscriptions latines du vitrail.
  4. *Les initiales.* A, O, N, D, T, C, L, S : ces huit lettres sont l'anagramme exacte de **SCOTLAND**, l'Écosse (le mot est le même en français, en latin et en anglais, FAQ02-282). L'auteur appelle cela la « réponse intermédiaire » de la nappe (FAQ07-213) : elle donne le pays où chercher le château.

![La nappe de l'enluminure 5, annotée](images/enluminure_05_nappe_annotee.jpg)

*La nappe de l'enluminure 5 : deux rangées de médaillons ronds et une rangée de quadrilobes entre elles. Cerclés de rouge, les quatre sabliers ; cerclées de jaune, les quatre étoiles. Chaque intrus porte la lettre qu'il donne.*

![Le vitrail du Zodiaque de Chartres, annoté](images/vitrail_chartres_zodiaque_annote.jpg)

*Le modèle : le vitrail du Zodiaque et des travaux des mois de la cathédrale de Chartres (baie 28a), couché vers la droite pour le comparer à la nappe. Son sommet en ogive correspond au bout arrondi de la nappe ; la rangée du haut porte les mois, celle du bas les signes, et chaque quadrilobe du milieu associe un mois et un signe. Les cercles marquent les médaillons qu'occupent, sur la nappe, les sabliers (rouge) et les étoiles (jaune). Les noms sont lus sur les inscriptions du vitrail : APRILIS, NOVEMBER, DECEMBER, OCTOBER (avec le Scorpion, dans le même quadrilobe ; le sablier remplace le mois), IUNIUS et LEO (le Lion, dans le même quadrilobe ; l'étoile remplace le signe), TAURUS, CANCER, SAGITTARIUS. Photo : Michelet-密是力, Wikimedia Commons, domaine public.*

- La bannière FAC ET SPERA (« agis et espère ») est la devise du clan Matheson, fondateur d'**Eilean Donan** : le « château de la gardienne de lumière ». Limite : Castle Stalker, autre château écossais sur un îlot, reste un candidat (environ 20 %).
- On assemble trois morceaux : **ROMAMOR** (Rome et Amour, « nomme-les ») + **C** (Châlons, « la Terre du 10e père » dans la Règle du Temple, lue en français « à la lettre ») + **IEH** (les trois premières lettres d'*Iehova*). Ces onze lettres forment exactement l'anagramme **MACHRIE MOOR**. La décomposition est unique : un solveur passé sur 93 554 noms de lieux britanniques et irlandais n'en trouve aucune autre de ce type. Limites : ROMAMOR a été trouvé en partant de la réponse ; et le « 10e père » donne C (Châlons) dans le texte français de la Règle du Temple, mais M (Meaux) dans le texte latin, avec lequel rien ne fonctionne (risque d'environ 20 %).

**Le résultat.** Les cercles de Machrie Moor « entourent le roi » sur « l'île au sud ». Eilean Donan → Machrie Moor : **193,1 km**. L'énigme 11 confirme cette distance : 193,1 km × π tombe sur le château Bayard à 0,02 % (environ 4 % de chances par hasard).

**Ce qu'on garde.** « La même distance » de l'énigme 11. Et la numérotation officielle des cercles (1 à 5, puis 11), qui sert à lire les chiffres 1, 3, 5 et « ? » de l'enluminure 11 (« ? » = 11).

**Confiance : 80 %.**

<div class="pb"></div>

## Énigme 11 — *Consummatum est* : l'ultime traversée vers Avalon

**Signe : ♒ Verseau — enluminure 11** (ermite, chemin de pierres en croix, cascade, dragon blanc à trois têtes). Le lien zodiacal est faible ; l'association tient par les trois croix du Golgotha (*Consummatum est*).

> La Table Ronde n'est plus. Il est
> temps de suivre l'angle du dernier
> chevalier, et de jeter l'ancre, depuis
> Montsalvage, en laissant le palais s'éloigner à l'horizon.
> Monte à bord de la barque, parcours la même distance, 1F fois
> très parfaitement, et prépare l'obole pour ton ultime traversée.

![Enluminure 11](images/enluminures/enluminure_11_r6_gauche_dragon_blanc_pierres_mage.jpg)

**Pour situer.**

- *Consummatum est* (« tout est accompli ») : dernière parole du Christ en croix.
- **Montsalvage** (Montsalvat) est, dans le *Parzival* de Wolfram von Eschenbach (vers 1210), le château où est gardé le Graal.
- **Saint-Palais** (Pyrénées-Atlantiques) fut la capitale de la **Basse-Navarre**. Les **armes de Navarre** sont des chaînes d'or sur fond rouge (en héraldique : « de gueules aux chaînes d'or »), avec une émeraude au centre. En héraldique, **dextre** désigne la droite du porteur de l'écu, donc la gauche du spectateur.
- L'**obole** est la pièce que les Grecs plaçaient dans la bouche des morts pour payer **Charon**, le passeur du Styx : l'« ultime traversée » est un passage vers l'au-delà, comme celui d'Arthur vers Avalon, emmené en barque par les fées.
- **Ogier le Danois** est un paladin de Charlemagne ; dans les romans tardifs, la fée Morgane l'emmène à Avalon. Il figure, comme Lancelot, Hector et La Hire, parmi les quatre valets du jeu de cartes français (Ogier est le valet de pique).
- Un **cap** (ou azimut) est une direction mesurée en degrés depuis le nord, dans le sens des aiguilles d'une montre : 90° est l'est, 180° le sud.

**La clé.**

- **Montsalvage = Saint-Palais** (« le palais »). Trois appuis : l'indice donné par l'auteur dans la FAQ 8, « Montsalvage, l'ancienne capitale : son écu se dresse à dextre du cheval » (sur le **frontispice**, le bandeau doré qui coiffe la planche des enluminures, un écu rouge vide se dresse à côté d'un cheval noir qui porte une chaîne d'or au cou, et un lion pose la patte sur une boule verte, l'émeraude : les trois éléments des armes de Navarre, à recomposer) ; les 39 maillons d'or dispersés sur toute la planche des enluminures, qui sont cette même chaîne ; et la lame de l'énigme 1, qui passe à 0,2 km de la ville. Limites : les trois résolutions menées sans connaître l'arrivée ont choisi Winchester (voir plus bas), et Saint-Palais vient du dépôt communautaire guuigs, pas d'une découverte indépendante. Surtout, le frontispice ne satisfait pas « à dextre » : le cheval noir fait face au spectateur et l'écu rouge est à sa gauche propre, donc à **senestre**, dans la convention héraldique comme dans celle de l'animal ; seule la lecture familière « à droite sur l'image » fonctionne (rapport A16). C'est le principal argument de la lecture Winchester, dont l'écu est réellement à la dextre du cheval blanc de l'enluminure 10.

![Le frontispice : cheval noir, écu rouge, lion](images/frontispice_navarre.jpg)

*Le frontispice de la planche des enluminures : le cheval noir à la chaîne d'or, l'écu rouge vide et le lion qui tient une boule verte. Réunis, ils recomposent les armes de Navarre (des chaînes d'or sur fond rouge, une émeraude au centre). L'écu est à droite du cheval sur l'image, mais à sa senestre en héraldique (voir la limite ci-dessus).*

- **« 1F fois très parfaitement » = × π**, rappel de la table « parfaitement ronde, à la décimale près » de l'énigme 5. 193,1 km × π = **606,7 km**. Le symbole lui-même se lit en numération grecque ιϜʹ, soit 10 + 6 = **16**, le nombre que Vitruve dit « très parfait » ; et, comme dans l'énigme 5 où un nombre désigne une lettre, la **16e lettre de l'alphabet grec est π**. « 1F fois très parfaitement » veut donc dire « π fois » (rapport A58). Limite : cette conversion a été trouvée après coup ; une coïncidence de ce genre arrive environ 4 fois sur 100 (12 si l'on accepte n'importe quelle constante grecque).
- **L'angle du dernier chevalier.** Depuis Saint-Palais, le **château Bayard**, maison natale du narrateur, est à 606,6 km au cap 65°, soit 0,02 % de la distance attendue. La droite, prolongée « très finement » de 1,1 km, atteint la **tour d'Avalon**. L'auteur confirme que le lieu du dernier chevalier sert à « confirmer la méthode de décryptage de l'angle ». Le dernier chevalier lui-même est « un mythe » (FAQ07-222) : la lecture la plus cohérente est Ogier le Danois, emmené à Avalon par Morgane ; Bayard, « le dernier des chevaliers », en est la lecture historique. Limite : comme l'angle est choisi parce qu'il touche Bayard, l'écart de 0,02 % ne prouve que la distance (193,1 km × π), pas l'angle.

**Le résultat.** La **tour d'Avalon**, « chemin de rempart » de l'énigme 12. Sur la traversée, on passe à 0,3 km du monastère de la **Grande-Chartreuse**, sixième et dernier C, après les quatre de l'énigme 6 (Clermont, Cluny, Cîteaux, Clairvaux) et Chartres (énigme 9). Elle prolonge aussi la série des grands monastères réformateurs, Cluny, Cîteaux, Clairvaux, et Hugues d'Avalon y fut moine (60 %).

![L'ultime traversée](images/carte_e11_ultime_traversee.jpg)

*Carte E11 — L'ultime traversée. Depuis Saint-Palais (Montsalvage), on part au cap 65° (l'angle mesuré, dont la règle de calcul reste inconnue) et l'on parcourt 193,1 km × π = 606,7 km. On arrive au château Bayard, maison natale du narrateur (606,6 km) ; en prolongeant « très finement » de 1,1 km, on atteint la tour d'Avalon (encart). En chemin, la droite passe à 0,3 km du monastère de la Grande-Chartreuse, le sixième C. En rouge pointillé, la lame de l'épée de l'énigme 1, qui passe à 0,2 km de Saint-Palais. La droite ne passe pas exactement sur le château Bayard : elle le frôle à environ 270 m.*

**Une confirmation par l'épée.** La garde de l'énigme 1 (León → Montségur) mesure **604,9 km** ; l'ultime traversée en mesure **606,7** (193,1 × π), soit 0,3 % d'écart. Les deux longueurs sont proches, sans plus. Saint-Palais étant sur la lame de l'épée, la troisième garde « revient » ainsi sur l'épée restée en place : c'est une lecture de « Tombée par trois fois, elle était revenue là où elle n'avait jamais cessé d'être » (rapports A55 et A56), pas une preuve, puisque l'ancrage sur la lame a déjà servi à choisir Saint-Palais. Si l'accord est voulu, la traversée finale a la longueur de la garde : c'est le sens de « L'épée, évidemment. L'épée, depuis toujours ! » dans l'énigme 12, et la réponse à la question que l'auteur repousse dans l'énigme 4 (les quillons gardent-ils leur taille ?). Ce n'est pas une dérivation, la distance venant de l'énigme 10, mais une confirmation indépendante de × π (rapport A50). Limite : cette confirmation et celle de Brocéliande (énigme 4) s'excluent. L'accord de longueur ici ne vaut que pour les distances au sol ; l'arrivée en Brocéliande ne vaut que pour les longueurs mesurées sur la carte, et une garde de l'énigme 1 qui garderait sa taille sur la carte arrêterait l'ultime traversée à 19 km de la tour (rapport A59).

**Ce qui manque : le calcul de l'angle.** La règle qui donne 65° (l'auteur parle d'« un rapporteur » et d'une « bonne idée ») n'a pas été trouvée. Environ 212 500 essais par programme ont échoué : sièges de la Table de Winchester, π, cartes à jouer, vagues de la carte, six C, enluminure 11, azimuts du soleil, cases du plateau de l'énigme 6, « trois chutes » de l'épée, suite des poses de la garde, valeur numérique des noms des candidats au « dernier chevalier » (OGIER = 54, BAYARD = 51, LANCELOT = 82…), lettres sur un rapporteur (rapports A18, A20-A22, A30, A35, A36-A38, A42-A48, A56, A57, A59, A63). L'auteur ferme d'ailleurs la voie d'un angle venu d'une énigme précédente (FAQ06-088). La gématrie donne AVALON = 65 (A = 1, B = 2…), mais onze mots du parchemin valent 65 et le test sur tout le texte est au niveau du hasard : ce n'est pas la règle (rapport A58). L'angle est donc mesuré sur l'arrivée, pas calculé. L'arrivée reste crédible parce que les deux autres chemins (énigmes 8 et 9) mènent au même endroit.

**Pour le spécialiste : les points ouverts de l'énigme 11.**

- *La date de mort de Bayard.* Le lever du soleil à Saint-Palais le 30 avril 1524 (calendrier julien) se fait à l'azimut 64,7° à 65,5° selon la convention d'horizon, contre 64,97° pour le cap vers la tour. Sur 28 dates testées (batailles de Bayard, Hastings, Roncevaux, Camlann…), seule celle-ci tombe dans la fenêtre de 65° ± 0,6° (rapport A48). Mais cette lecture contredit deux réponses de l'auteur : la FAQ 8 (l'angle ne se déduit ni de la biographie du chevalier ni de sa place à la Table) et la FAQ06-088 (l'angle ne se confirme pas dans une énigme précédente). Elle reste une coïncidence, pas une dérivation.
- *Winchester.* Trois résolutions menées sans connaître l'arrivée (A36-A38) ont toutes lu Montsalvage comme **Winchester** : son écu est peint sur le flanc droit du cheval blanc cabré de l'enluminure 10, c'est une ancienne capitale, et son Great Hall abrite la Table ronde. Mais depuis Winchester, aucun multiplicateur ne mène à un rempart crédible.
- *Le symbole « 1F ».* Sa lecture grecque donne ιϜʹ = 16. Ce nombre n'est pas le multiplicateur (16 × 193,1 km sort de la carte), mais le rang de π dans l'alphabet grec (voir la clé ci-dessus, rapport A58).
- *Lancelot et Avallon (Yonne).* Lancelot (valet de trèfle, siège 2 de la Table) est le « dernier chevalier » le plus cohérent avec « un mythe », « un jeu de cartes » et l'ermite de l'enluminure 11. Son siège (27,4°-41,0°) vise **Avallon (Yonne)** à 38,1° et 601,8 km (−0,8 %), ville à remparts dont les armes (une tour d'argent sur fond bleu) sont peintes sur la carte du jeu. Monument possible : la Tour de l'Horloge (1456 ; 47,48677 N, 3,90708 E) ; rempart possible : la promenade de la Petite Porte. Mais le terrain d'Avallon ne satisfait pas l'énigme 12 : un seul carrefour candidat, hors de l'anneau des dix stades et à peine visible des remparts ; roches cachées ; vallée en site classé, Natura 2000 et ZNIEFF, ce que la FAQ 8 exclut (rapport A41, 5 %). Le blason d'Avallon est donc, soit la fausse piste d'homonymie annoncée par l'auteur (FAQ03-093), soit un élément non encore lu.

**Confiance : Saint-Palais 50 %, π 80 %, arrivée à Avalon par cette énigme 50 % ; calcul de l'angle < 10 %.**

<div class="pb"></div>

# Partie III — Pourquoi la tour d'Avalon

Aucune énigme seule ne prouve la tour d'Avalon. Ce qui la rend crédible, c'est qu'on y arrive par trois chemins différents.

![Trois chemins vers la tour d'Avalon](images/schema_trois_chemins_avalon.png)

1. **Par un nom (énigme 8).** Hugues (de Payns) + Lincoln = saint Hugues d'Avalon, né dans ce donjon. Ne dépend ni du calcul 666 ni de l'énigme 11.
2. **Par l'histoire (énigmes 9 et 12).** Le jour de honte est la trahison ; le roi trahi « rejoint les fées » à Avalon et « laisse son épée aux portes d'Avalon » (texte de l'énigme 12) ; le narrateur Bayard est né à 1,15 km. L'auteur dit que ce raccourci « évite d'autres étapes plus longues ».
3. **Par la géométrie (énigme 11).** Saint-Palais, 193,1 km × π, cap 65° : le château Bayard à la bonne distance à 0,02 % près (606,6 km pour 606,7), mais à 270 m de la droite, puis la tour 1,1 km plus loin le long de cette droite. Le 0,02 % mesure la distance, pas l'angle, choisi pour toucher Bayard.

D'autres indices vont dans le même sens. Le nom même : Avalon vient d'un mot celte qui signifie « la pommeraie », comme l'île des pommes de la légende ; le préambule du parchemin invite à « croquer la pomme au bord de l'eau », et l'enluminure 9 montre un arbre aux pommes d'or. L'enceinte de 1266 avait réellement deux portes, Rachestia et Dreytaz (Jagodzinski, 2016) : « les portes d'Avalon » existent à la lettre. Ogier, emmené à Avalon par Morgane, est un candidat au « dernier chevalier ». « Dieu sut se montrer favorable », première phrase de l'énigme 12, est selon l'auteur un « confirmateur crucial » de la zone, laissé exprès en français dans la version anglaise (FAQ07-088). L'auteur ajoute qu'il n'est « pas obligatoire » d'avoir trouvé Montsalvage pour trouver le coffre (FAQ 8), ce qui laisse leur poids aux chemins 1 et 2 si l'énigme 11 est fausse. Enfin, il a dit en juin 2026 que plus de vingt joueurs avaient trouvé « le rempart » et que les trois équipes de tête avaient, « dans au moins une de leurs résolutions », un point à moins de 150 m du coffre, sans que personne ait le « pile-poil ».

**Les limites.** Ces trois chemins sont moins indépendants qu'ils n'en ont l'air. « Aux portes d'Avalon » est une formule qu'on attendrait dans n'importe quel récit arthurien, qu'un lieu nommé Avalon existe ou non. Le chemin 2 dépend de l'identification du narrateur (65 %). « Hugues + Lincoln » est une concaténation trouvée après coup. L'angle du chemin 3 est mesuré sur l'arrivée. Le rapport A17 estimait la chaîne des énigmes 8 à 11, prise maillon par maillon, à environ 15 %. Et rien ne dit que le rempart des vingt joueurs est le nôtre. C'est pourquoi nous donnons la zone à 60 %, pas davantage.

Les deux solutions de repli, Winchester → Urquhart (si Montsalvage est Winchester) et Avallon dans l'Yonne (par homonymie), ne bénéficient d'aucune de ces convergences.

---

<div class="pb"></div>

# Partie IV — De la tour au coffre : l'énigme 12

## IV.1 Le texte et son principe

**Signe : ♓ Poissons — enluminure 9** (source, coupe, arc-en-ciel, deux poissons dans un étang). L'auteur dit que cet étang est « très important pour cette énigme » (FAQ 8) ; qui identifie le bassin de l'enluminure 9 sur une carte n'est « pas proche du pile-poil », mais s'est « grandement rapproché de la résolution de la chasse » (FAQ03-308).

> Dieu sut se montrer favorable ;
> dix stades romains séparaient les
> troisième et onzième. Le roi avait
> rejoint les fées, et laissé son épée aux portes d'Avalon. L'épée,
> évidemment. L'épée, depuis toujours ! Là était la dernière clé
> de la quête du Graal. Tombée par trois fois, elle était revenue
> là où elle n'avait jamais cessé d'être.
> Tout commence et tout s'achève. J'entends le chant retentir.
> J'ai fait une dernière veille au chemin de rempart, et
> l'endroit m'est apparu au matin, illuminé par l'astre
> glorieux qui magnifiait le ruisseau.
> Dans la clairière, à la jonction des chemins, j'ai
> suivi à senestre les eaux enchantées jusqu'à la
> grande roche, puis fis dix pas au nord, autant à l'est.
> Arrivé à la souche-majesté, je fis huit derniers pas,
> et ma boussole suivait le jour dernier.
> Là, tu trouveras la coupe du charpentier.

![Enluminure 9](images/enluminures/enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg)

**Pour situer.** *Ad vitam aeternam* : « pour la vie éternelle ». La **« coupe du charpentier »** est le Graal, la coupe du Christ, fils de Joseph le charpentier : c'est le trésor. **Senestre** veut dire « gauche ». Le **stade romain** vaut environ 185 m : dix stades font 1 850 m. La **« veille »** est un tour de garde de nuit ; le narrateur a veillé sur le rempart jusqu'au matin. **« Tombée par trois fois »** rappelle la mort d'Arthur dans les romans : le roi ordonne à son dernier compagnon (Girflet dans la *Mort le roi Artu*, vers 1230 ; Bédivère chez Malory, 1485) de jeter Excalibur dans un lac ; le chevalier n'obéit qu'à la troisième fois, et une main sort de l'eau pour reprendre l'épée, qui retourne ainsi à la Dame du Lac. Dans la chasse, la phrase peut aussi désigner les trois poses de la garde (énigmes 1, 4 et 7 ; rapport A56).

**Les autres phrases du texte, et ce qu'on en fait.**

| Phrase | Lecture proposée | État |
|---|---|---|
| « Dieu sut se montrer favorable » | Le maître généreux de la parabole des ouvriers de la vigne (§ IV.3) ; aussi le sens du prénom Jean (*Yohanan*), avec le prieuré Saint-Jean-Baptiste d'Avalon au pied de la motte (A9), et le trigone, aspect « favorable » de l'astrologie entre deux signes à 120° (A28). L'auteur en fait un confirmateur de zone (FAQ07-088), et dit qu'elle ne sert « pas nécessairement » à comprendre les troisième et onzième (FAQ07-201) | trois lectures, aucune démontrée |
| « L'épée, évidemment. L'épée, depuis toujours ! Là était la dernière clé » | L'épée mène au rempart : sa troisième garde est l'ultime traversée (A60, 35 %) ; ou l'épée plantée au rempart sert de style de cadran solaire, ce qui ferait des troisième et onzième des heures (A60, 15 %) | § IV.3 |
| « Tout commence et tout s'achève » | Le cycle du zodiaque, du Bélier (énigme 1) aux Poissons (énigme 12), qui se referme sur l'équinoxe (A28) ; ou la Dame du Lac qui donne l'épée puis la reprend (A56) | lecture de cadrage |
| « J'entends le chant retentir » | Aucune lecture dans les rapports | non expliqué |
| « Une dernière veille au chemin de rempart » | La veille du narrateur sur le rempart jusqu'à l'aube ; pour Bayard, le siège de Mézières (1521), sa « dernière longue bataille » sur des remparts (FAQ06-087, A1) | lecture narrative |
| « Les eaux enchantées » | Le ruisseau (FAQ03-152), « merveilleuses » (FAQ05-025), à voir sur place (FAQ06-060) ; elles coulent jusqu'à la roche **et au-delà** (FAQ03-082) | § IV.4 |

L'énigme continue le zoom : une suite de repères emboîtés, chacun environ dix fois plus proche du précédent.

| Étape | Repère | Distance au repère précédent | Comment on le trouve | État |
|---|---|---|---|---|
| 1 | Le chemin de rempart | — | arrivée de l'énigme 11 : la tour d'Avalon | 60 % |
| 2 | La clairière, « à la jonction des chemins » | ~ 1 km | vue du rempart au matin ; les « troisième et onzième » | K1 : 30 % si le vallon est juste |
| 3 | La grande roche | ~ 100-200 m | à gauche en suivant le ruisseau | repérée au LiDAR, pas vue |
| 4 | La souche-majesté | ~ 10 m | 10 pas au nord, 10 pas à l'est de la roche | pas vue |
| 5 | Le coffre | ~ 6 m | 8 pas « suivant le jour dernier » depuis la souche (plein est retenu) | ± 6 m une fois la roche vue (pas de 0,75 m ; le double avec un pas romain) |

## IV.2 Le chemin de rempart : la tour d'Avalon

La tour (45.4291 N, 6.0308 E) a été rebâtie en 1895 par les Chartreux sur la motte du donjon des seigneurs d'Avalon, où naquit Hugues d'Avalon. Une voie publique, la **Rue du Rempart**, longe la motte à 80 m. C'est bien un « chemin d'un mur ou d'une tour » (FAQ 8), accessible toute l'année (FAQ06-020) ; l'auteur y est monté (FAQ05-155). Le château Bayard est à 1,15 km au sud-ouest, à environ 270 m de la droite de l'énigme 11.

**Un point, pas une zone.** Le chemin de rempart est « un point précis » (FAQ07-268), et « ce qui compte, c'est le point de départ » (FAQ07-078). Ce point n'est pas encore fixé : les heures de la parabole (§ IV.3) sont calculées depuis la tour, les levers de soleil sur le vrai relief depuis la Rue du Rempart, 80 m au nord-nord-est. Ce n'est pas sans effet : vu de la rue, K1 est à 130,9° et 1 086 m au lieu de 126,8° et 1 062 m, et K7 passe de 1 827 m à 1 849 m. Le plan de l'enceinte de 1266 (rapport Jagodzinski) dirait où courait le vrai chemin de ronde (A60).

![Zone finale](images/carte_03_zone_avalon.jpg)

*Carte 3 — La zone finale sur le plan IGN. Étoile : la tour d'Avalon. Trait noir : la droite de l'énigme 11, qui passe par le château Bayard. Cercle doré : l'anneau de 1 068 m (troisième et onzième à 120°). Traits violets : les heures de la parabole à l'équinoxe, vues de la tour (tierce 125,5°, onzième heure 259°). Trait orange : le lever du soleil de la Chandeleur sur le vrai relief, vu de la Rue du Rempart (132,5°). Points bleus : les carrefours candidats ; en gris, K7, écarté. Points rouges : les points de fouille, au cap plein est (§ IV.5).*

## IV.3 La clairière : les heures de la parabole

**Ce que l'auteur impose.**

- *Le lieu.* La clairière est une jonction de chemins, un seul lieu (FAQ05-165), restée une clairière « de nos jours » (FAQ03-274) ; le narrateur aurait pu « physiquement » marcher sur ces chemins (FAQ06-197), ce qui suggère des chemins anciens. Un ruisseau y coule, éclairé par le soleil du matin vu du rempart.
- *La distance.* Elle est dans le champ de vision du chemin de rempart (FAQ05-155), « très proche » sans que le rempart soit l'un de ses chemins (FAQ06-025) ; le coffre n'est pas loin du rempart (FAQ06-244 : « Non ») et la jonction est « tout près » du coffre (FAQ05-051).
- *Le terrain.* Le coffre est loin de tout bâtiment, public ou privé (FAQ05-107). Il « n'est pas enterré sur un terrain privé » (FAQ02-097) : il est sur le domaine public, hors zone protégée (FAQ01-235, FAQ 8). La « tolérance » dont parle l'auteur porte sur le fait de creuser sur le domaine public, pas sur l'usage d'une parcelle privée.
- *La méthode.* On trouve la jonction « en concaténant » (FAQ06-206) ; les troisième et onzième y aident « plus que tout » et sont « d'une aide plus que précieuse » (FAQ07-133) ; « si vous avez la bonne croisée, vous aurez votre réponse » (FAQ05-121). Il ne faut pas être « obnubilé par la direction de l'astre glorieux » : « ce qui compte, c'est de vraiment identifier les troisième et onzième », la distance et le point de départ (FAQ07-180, voir aussi FAQ07-132). L'astre indique où aller, mais en dernier. Selon la FAQ 8, « là était la dernière clé » annonce une dernière intuition, cruciale pour trouver la clairière, et l'astre ne guide « qu'en tout dernier lieu », après le retour de l'épée (rapport A55). Notre méthode trouve la clairière sans l'épée : c'est un manque, et une raison de ne pas monter K1 au-dessus de 30 %. L'épée n'y sert pas comme tracé : à la question « ai-je raison de vouloir tracer une épée en sortant de *Consummatum est* ? », l'auteur répond « Non, vous n'aurez pas besoin de tracer une épée » (FAQ 8), et 29 directions tirées de l'épée, ainsi qu'une épée peinte posée à l'échelle depuis le rempart, ne touchent les carrefours qu'au niveau du hasard (rapport A60). L'épée mène au rempart par sa troisième garde, l'ultime traversée ; c'est peut-être tout ce que dit « la dernière clé ».

**Les troisième et onzième (rapports A28 et A35).** « Dieu sut se montrer favorable » renvoie à la **parabole des ouvriers de la vigne** (Évangile de Matthieu, chapitre 20). Un maître embauche des ouvriers « vers la troisième heure » du jour, puis d'autres « vers la onzième heure », et paie tout le monde le même salaire : « les derniers seront les premiers ». Les « troisième et onzième » sont donc deux **heures du soleil**. Dans le décompte antique, la troisième heure correspond à 9 h et la onzième à 17 h. L'auteur confirme que ce sont deux choses « de même nature », une seule de chaque, à pointer depuis le point de départ ; il écarte la treizième (« ne mènerait pas au bon endroit ») et la huitième ou la seizième (« incorrects »).

**Ce que l'auteur dit aussi des troisième et onzième, et qui gêne la lecture par les heures.** Ce sont des choses qu'on peut aujourd'hui « voir et toucher » (FAQ07-172), qu'on ne peut pas identifier sur Maps (FAQ04-124), mais qu'on peut trouver de chez soi (FAQ 8). « Il faudra marcher surtout sur l'une des deux » (FAQ06-247) ; pieds nus, pas d'écharde sur la troisième, mais « sur le onzième, oui, c'est possible » (FAQ07-068). On va « directement de la troisième à la onzième » (FAQ04-115). Une heure du soleil ne se touche pas et on ne marche pas dessus : la lecture par les heures doit supposer que l'heure désigne un lieu (le point de tierce, où est la clairière, sur lequel on marche ; le point de la onzième heure, dans la vigne replantée en 2006 près du château Bayard, dont les échalas donnent des échardes, A35). C'est une explication construite après coup, et la principale faiblesse de cette lecture.

**Les lectures concurrentes**, toutes plus faibles sur le terrain :

- *Des parcelles forestières lettrées.* Les parcelles C et K de la forêt communale de Saint-Maximin, 3e et 11e lettres, avec les parcelles D à J traversées dans l'ordre (A29, 15 %). Les séries numérotées (cadastre, bornes, pylônes, ponts) ne donnent rien à 1 850 m.
- *Les pierres de l'enluminure 11* numérotées comme les cercles de Machrie Moor (énigme 10 : 1 à 5, puis 11), le « ? » valant 11 (§ IV.4). Posé à l'échelle sur le terrain, ce plan met la croix à 183 m de K1 et la pierre 1 à 66 m de K4 (A29), sans désigner un carrefour plus qu'un autre.
- *Les stations du chemin de croix* (3e : première chute ; 11e : Jésus cloué sur le bois ; 13e : descente de croix ; pas de 16e). Le thème colle, mais aucun chemin de croix n'est connu autour de la tour.

**Le calcul.** Depuis la tour, le « jour dernier » (l'équinoxe du 21 mars, voir § IV.5), le soleil de la fin de la troisième heure (9 h solaires) est à l'azimut 125,5° et celui de la onzième heure (17 h) à 259°. On cherche deux points, un sur chaque direction, à la même distance du rempart et séparés de dix stades (1 850 m). Deux rayons coexistent :

- **1 006 m**, si l'on prend les deux azimuts exacts des heures de la parabole (A35) ;
- **1 068 m**, si les troisième et onzième sont deux rangs d'un cadran à douze secteurs, donc à 120° l'un de l'autre (1 850 / √3 ; A9, A28 : c'est le trigone, l'aspect « favorable »). C'est « l'anneau de 1 068 m » dont il est question plus bas.

**Le carrefour K1 est à l'azimut 126,8° et à 1 062 m de la tour** : sur la direction de tierce, à 61 m du point à 1 006 m et à 26 m du point à 1 068 m. Depuis la Rue du Rempart, d'où partent les calculs de lever du soleil ci-dessous, l'écart passe à 104-127 m (A61). Le point de la onzième heure tombe du côté du château Bayard : « les derniers seront les premiers ».

**Ce que vaut cet accord.** Le résultat ne tient qu'avec l'équinoxe et la fin de l'heure : le début de la troisième heure donne 112°, le 30 avril 107°, le 25 mars julien 119°. Au hasard, un des 598 carrefours tombe à moins de 30 m d'un point donné dans 8 % des cas, à moins de 60 m dans 30 % (A35) ; sur l'anneau de 1 068 m, on attendait 1,6 carrefour, on en trouve un (A9). L'accord n'est donc pas significatif à lui seul ; il vaut par sa cohérence avec le zodiaque et le ruisseau.

![Les heures de la parabole vues du rempart](images/schema_parabole_heures.png)

**Le relief change les azimuts (rapports A50 et A51).** Les calculs ci-dessus supposent un horizon plat. Or, vu du rempart, le sud-est est barré par la crête du vallon de Rebouchet, à 2,7 km et 1 100 m d'altitude, qui monte à **13 à 15° au-dessus de l'horizon**. Le soleil n'y « apparaît » donc pas à l'azimut théorique mais bien plus au sud, et l'écart dépend fortement de la date (vu de la Rue du Rempart ; modèle de terrain européen à 25 m, éphéméride ; rapport A50) :

| Date | Azimut d'apparition | Heure (UTC) |
|---|---|---|
| 30 avril 1524 (mort de Bayard) | 88° | 06:23 |
| Équinoxe de printemps (21 mars) | 101° | 06:46 |
| 27 septembre (fin du siège de Mézières) | 104° | 06:38 |
| 13 octobre | 116° | 07:14 |
| 28 octobre (saint Simon et saint Jude) | 127° | 07:50 |
| 14 février | 127° | 08:19 |
| 1er novembre (Toussaint) | 129° | 07:55 |
| 2 février (Chandeleur) | 132,5° | 08:36 |
| 17 novembre (saint Hugues de Lincoln) | 136° | 08:18 |
| Noël, solstice d'hiver | 147° | 09:17 |

Le 17 novembre, fête d'Hugues d'Avalon devenu évêque de Lincoln, relierait l'aube au nom même de la tour (énigme 8) ; son rayon (136°) est 3,5° plus au sud que celui de la Chandeleur, qui suit le ravin ; il n'a pas été tracé sur le terrain. La période des Poissons (17 février - 20 mars) donne 124,5° à 101° et n'effleure que la cascade de K1 (A61).

Entre le solstice et l'équinoxe, l'azimut balaie 46°, soit 800 m de déplacement latéral à 1 km : **la date de « l'aube » est le paramètre dominant de la fin d'énigme.** Si la neige de l'énigme 4 fixe la saison, l'aube est d'hiver. Le cœur de l'hiver (Noël, Épiphanie, 145-147°) vise un versant sans ruisseau dont les carrefours sont cachés du rempart : exclu (FAQ05-155). La **fin de l'hiver (début février) ou son début (début novembre)**, à 127-133°, vise le ravin du Rebouchet : le rayon de la Chandeleur suit l'axe du ravin et passe à 31 m de **K1** et à 37 m de **K4**, tous deux donnés visibles du rempart, mais de justesse (marge de 4 m pour K1 et de 0,7 m pour K4 sur le modèle de terrain à 20 m, non revérifiée au LiDAR, alors que ce modèle sous-estime d'environ 1° la croupe qui a caché K7). C'est la seule configuration où « l'astre glorieux magnifiait le ruisseau » se lit littéralement, le soleil se levant dans l'axe du torrent. Un carrefour supplémentaire, K7 (45.41856 N, 6.04873 E), à exactement dix stades de la Rue du Rempart (1 849 m ; 1 827 m de la tour) sur ce rayon et sur le ruisseau (« dix stades » lus cette fois comme la distance au rempart, et non comme l'écart entre les points des troisième et onzième heures), a été vérifié au LiDAR HD : il est **caché du rempart de 1,5 à 1,9°** par la croupe boisée entre les deux ravins, et il est écarté (rapport A51, 5 %). Le même LiDAR confirme la **cascade de K4** (14,7 m de chute sur 9 m, haut à 45.41678 N, 6.05047 E) comme la plus grande roche du vallon, sans pouvoir voir de souche sous les résineux.

Cette lecture ne remplace pas celle des heures de la parabole : elle la recoupe. Avec un horizon plat, la tierce de l'équinoxe donne 125,5° ; avec le vrai relief, le lever de début février ou de début novembre donne 127-133°. Les deux désignent le ravin de K1 et K4, et c'est le ruisseau, pas le degré, qui fait la décision. Attention : les deux calculs ne partent pas du même point (la tour pour les heures, la Rue du Rempart pour les levers ; § IV.2), et l'auteur met en garde contre l'obsession de la direction de l'astre (FAQ07-180).

**Quelle date ? Trois lectures coexistent, et aucune n'est établie.**

- *L'équinoxe*, que donne le zodiaque pour « le jour dernier » (fin des Poissons, § I.3). Elle sert au calcul des heures de la parabole ci-dessus et au cap des huit pas (§ IV.5).
- *L'hiver*, que suggère la neige de l'énigme 4 pour l'aube où « l'endroit m'est apparu au matin » : lever du soleil de début février ou de début novembre, avec le vrai relief.
- *Le 30 avril 1524*, mort de Bayard, gardé seulement comme variante du cap des huit pas, que la FAQ 8 rend peu probable (§ IV.5).

Le texte distingue peut-être deux moments : l'aube de la « dernière veille », qui fixe la saison et la direction du ruisseau, et « le jour dernier », que suit la boussole. Les deux premières lectures désignent le même ravin ; c'est la date retenue pour la parabole (équinoxe) qui reste la plus fragile.

**Le terrain.** Pour vérifier, nous avons utilisé les données de l'IGN (routes et chemins, ruisseaux, 11 312 bâtiments, relief, photos aériennes) : 598 carrefours testés dans un rayon de 2,6 km, avec un calcul de ce qui est visible depuis le chemin de ronde et une vérification du cadastre (propriétaire de chaque parcelle). Sur l'anneau de 1 068 m, **K1 est le seul carrefour**, et son ravin est le seul ruisseau visible du rempart dans la direction du soleil du matin, sur 740 m de son cours (74 points sur 86). Les « séries numérotées » possibles (parcelles cadastrales, bornes, pylônes, ponts) ont toutes été testées à 1 850 m : aucune ne tombe, sauf, faiblement, les parcelles lettrées C et K de la forêt de Saint-Maximin (rapport A29, voir plus haut).

| Candidat | Coordonnées | Pour | Contre | Confiance si le vallon est juste |
|---|---|---|---|---|
| **K1**, trois sentiers au-dessus du ravin du Rebouchet | **45.42337 N, 6.04166 E** (1 062 m, cap 126,8°) | sur la direction de 9 h et l'anneau des dix stades ; ruisseau visible du rempart ; clairière permanente (tranchée de ligne électrique) | parcelles privées (bois non clos), contraire à FAQ02-097 ; maison à 161 m du carrefour, et **une autre à 40-60 m du point de fouille n° 1** (contraire à FAQ05-107, voir § IV.4) ; la clairière est une tranchée moderne, alors que les chemins devaient exister du temps du narrateur (FAQ06-197) ; ravin noté intermittent | **30 %** |
| **K4**, trois chemins en haut du vallon | 45.41707 N, 6.05150 E (2 100 m) | seul carrefour en forêt communale ; aucun bâtiment à 618 m ; sur le rayon du lever de début février, comme K1 ; la plus grande roche du vallon (cascade de 14,7 m) est à 87 m en aval du carrefour | 2,1 km, en tension avec « pas loin du rempart » (FAQ06-244) ; visible du rempart avec 0,7 m de marge seulement ; ravin fait de cascades successives, alors que la roche doit être unique | 25 % |
| **N1**, deux chemins et un sentier | 45.41630 N, 6.05584 E (2 415 m) | parcelle communale ; ruisseau à 4 m | 2,4 km (FAQ06-244), 945 m d'altitude ; roche candidate de 1,8 m seulement | 20 % |
| **K2**, croisée de la piste forestière | 45.42204 N, 6.04783 E (1 545 m) | bien isolé des bâtiments ; ruisseau qui traverse la piste au carrefour | parcelles privées ; l'argument de la croix tombe (trois branches d'un même côté, A60 ; et la croix de l'enluminure 11 n'est pas une vraie croix, A46) ; les ressauts vus au carrefour étaient le remblai de la piste, reste le ressaut M5 de 2,8 m, 92 m en aval | 10 % |

Il reste 15 % pour un autre carrefour. Pourquoi K1 n'est pas plus haut : le règlement officiel et l'auteur lui-même (« le coffre n'est pas enterré sur un terrain privé », FAQ02-097) placent le coffre sur un **terrain public**, or K1 est sur des parcelles privées ; et la lecture par les heures de la parabole a été trouvée alors que K1 était déjà favori, avec plusieurs paramètres libres (équinoxe, heure civile ou heure antique, anneau de 1 000 à 1 070 m). K4 et N1, seuls sur terrain communal, restent donc proches. Les trois équipes de tête citées par l'auteur ont « dans au moins une de leurs résolutions » un point « à moins de 150 m » du coffre. Les carrefours candidats sont à 350 m ou plus les uns des autres : 150 m, c'est plutôt l'écart d'une mauvaise roche ou d'un mauvais sens sur le bon ruisseau que d'un mauvais carrefour.

## IV.4 La grande roche, vue au laser

**Ce que l'auteur en dit.** C'est une roche « très difficile à manquer » (FAQ03-211), pas un ensemble de rochers ; elle est mouillée et « vous bloquera vraiment le chemin », comme un mur (FAQ 8) ; on se mouille les pieds avant la roche, pas après (FAQ06-090) ; les eaux coulent jusqu'à elle et continuent au-delà (FAQ03-082). On peut la trouver sans aller sur place (FAQ 8). Une fois à la souche, on ne la voit plus (FAQ06-167), et on ne peut pas confondre la roche et la souche (FAQ 8). Aucune carte ne la montre, et la forêt cache tout sur les photos aériennes.

**De quel côté ?** « J'ai suivi à senestre les eaux enchantées » ; à la question de savoir si le ruisseau part de la clairière ou s'il faut le chercher à gauche, l'auteur répond : « si vous avez la bonne croisée, vous aurez votre réponse » (FAQ05-121). À K1, le ruisseau coule vers le nord-ouest, à 64 m au nord-est du carrefour. Pour qui monte de la tour, le ravin est à gauche du chemin ; mais une fois au bord de l'eau, face au ruisseau, la gauche est l'**aval** (le ressaut M2, 150 m plus bas), et l'amont (la cascade M3, 190 m plus haut) est à droite. Les points de fouille ci-dessous partent de M3, la marche la plus nette ; la lecture littérale de « senestre » désigne plutôt M2. Les deux sens sont à tester.

**Pour situer : le LiDAR.** Un avion balaie le sol au laser et enregistre des millions de points (ici environ 25 par mètre carré, relevé IGN de 2021). En ne gardant que les points qui touchent le sol, on obtient le relief comme si la forêt avait disparu.

Le LiDAR ne montre aucun gros bloc isolé, mais il montre nettement des **marches rocheuses** de 2 à 4 m dans le lit des ruisseaux. Pour K1, la plus nette est une **cascade M3 de 3,6 m en lit rocheux**, à 45.42364 N, 6.04402 E, 190 m en amont du point du ruisseau face au carrefour : un mur d'eau et de roche de cette taille répond assez bien à « elle vous bloquera vraiment le chemin ». Variantes : le ressaut M4 de 2,8 m à 45.42288 N, 6.04469 E, avec, à 5 m au nord et 9,5 m à l'est, un objet de 1,4 m de haut qui a la taille d'une souche (le seul de l'étude) ; le ressaut M2 de 3,8 m à 45.42496 N, 6.04075 E, 150 m en aval (côté « senestre »). Le ravin de K4, lui, est une succession de cascades (14,7 m, puis des ressauts de 4 m), ce qui s'accorde mal avec une roche unique « très difficile à manquer ». Une souche de 50 cm ne donne qu'un à trois points laser : le LiDAR ne peut pas la voir, sauf par chance.

![LiDAR](images/carte_04_lidar_K1_K2.jpg)

*Carte 4 — Le relief LiDAR ombré du vallon de Rebouchet : les carrefours, les ravins, les marches rocheuses candidates (M2 en aval, M3 et M4 en amont pour K1 ; M5 pour K2 ; la cascade de 14,7 m pour K4) et les points de fouille correspondants, au cap plein est.*

L'**enluminure 11**, que l'auteur accepte comme « carte rudimentaire » (FAQ 8) et qui aide à placer une partie des troisième et onzième (FAQ07-239), a été lue comme un plan de la clairière : un chemin de pierres en croix autour d'un centre vide (la jonction), une cascade qui descend de la montagne sur le bras montant (les eaux enchantées), et à côté une grosse roche grise marquée « ? ». Avec la numérotation des cercles de Machrie Moor (énigme 10 : 1 à 5, puis 11), ce « ? » vaut 11. **Deux réponses de la FAQ 8 vont contre cette lecture** : à la question « le chemin de marche sur l'enluminure onze représente-t-il un lieu réel de la quête ? », l'auteur répond « euh non » ; et une fois au point de départ de l'énigme 12, on peut « l'oublier ». Les bras ne forment d'ailleurs pas une vraie croix (A46). L'enluminure sert donc sans doute avant le rempart (placer les troisième et onzième), pas comme plan de la clairière (15 %). Ses pierres portent aussi quatre R, un D et un C, et les enseignes des quatre valets : c'est le « second crypto » de l'enluminure, non déchiffré (Partie VI). L'étang peint de l'enluminure 9 n'est pas la vasque au pied de la roche : qui l'identifie n'est « pas proche du pile-poil », mais s'est « grandement rapproché de la résolution de la chasse » (FAQ03-308), et son contour compte (FAQ07-052). Il ressemble peu à l'étang d'Avalon (20 %), et l'étang ne départage aucun carrefour (rapport A61). La Dame du Lac, enfin, n'intervient pas dans l'énigme 12 (FAQ07-034). Lus comme des lettres (A = 1, chiffres romains, grec, lettres du *Pater*), les chiffres 1, 3, 5 et le « ? » ne forment aucun mot au-dessus du hasard ; le « ? » reste un nombre (FAQ05-163 ; rapport A58).

La grande roche a peut-être aussi un portrait : l'enluminure 9 montre un gros bloc fendu d'où l'eau tombe dans l'étang aux poissons, la coupe devant (30 %). Il convient aux cascades de K1 comme à celle de K4, sans les départager ; l'épée, elle, ne caractérise pas la roche (rapport A55).

![Enluminure 11 annotée](images/enluminure_11_annotee.jpg)

## IV.5 La souche et les huit pas

1. **De la roche, 10 pas au nord puis 10 pas à l'est** : la **souche-majesté**, une grosse souche sur laquelle on peut s'asseoir, au point d'arrivée des 10 pas à l'est (FAQ05-043), visible depuis la cache (FAQ04-030). L'auteur la dit « appellation très concrète » (FAQ05-008) ; l'enluminure 4 en est probablement le portrait, une souche-animal coiffée d'un serpent couronné, dans la neige, le crabe à son pied (rapport A50, 35 %). Le départ précis sur la roche importe peu : « ce n'est pas à partir de la roche que vous faites vos derniers pas », mais de l'étape d'après, et une indication du parchemin permet de comprendre sur place (FAQ06-178, FAQ03-163). Il n'y a qu'une seule unité de pas pour les 10 + 10 + 8 pas, que le narrateur pouvait connaître (FAQ06-034).
2. **De la souche, 8 pas « suivant le jour dernier ».** À la question « faut-il lever la tête vers le ciel pour trouver le jour dernier ? », l'auteur répond « Non » ; « vous avez un élément dans le parchemin qui vous permet de déterminer ces huit pas » (FAQ 8). Le jour dernier est « bien un jour, et pas un moment de la journée » (FAQ07-186). L'élément du parchemin est le **zodiaque** de la chasse (§ I.3). Les douze énigmes sont les douze signes ; la dernière est celle des Poissons. Le dernier jour des Poissons est aussi le premier du Bélier (« qui dit dernier jour dit aussi premier jour ») : c'est l'**équinoxe de printemps**, le jour où le soleil se lève **plein est**. Lecture convergente : le dimanche, jour du Soleil, dernier jour de la semaine civile et premier jour de la semaine chrétienne (*Noli me tangere* se passe « le premier jour de la semaine », et l'Évangile de Jean lie *vitam aeternam* au « dernier jour »). Le pommeau de l'épée réelle est gravé des lettres N, E, S, O, comme une boussole ; la rose des vents de la carte numérote les directions de I (nord) à VIII (nord-ouest), et III est l'est.
3. **Le premier pas donne la direction** : « si vous commencez au nord, vous vous placez au nord de la souche » (FAQ03-027). Pour le plein est, on part donc du côté est de la souche.
4. **Creuser à environ 40 cm** (FAQ01-024).

| Ordre | Cap vrai (à la boussole, retirer ≈ 2,5°) | Depuis la souche (pas de 0,75 m) | Depuis la roche | Point (roche = cascade de K1) | Confiance |
|---|---|---|---|---|---|
| 1 | **90°, plein est** | 6,0 m E | 7,5 m N, 13,5 m E | **45.42371 N, 6.04419 E** | 50 % |
| 2 | 0°, nord (I de la rose, « premier jour ») | 6,0 m N | 13,5 m N, 7,5 m E | 45.42376 N, 6.04412 E | 25 % |
| 3 | 315° NO (VIII), puis 270° O (VII) | 4,2 m N, 4,2 m O ; 6 m O | 11,7 m N, 3,3 m E ; 7,5 m N, 1,5 m E | 45.42375 N, 6.04406 E (NO) | 13 % |
| 4 | 63,5° (lever du soleil du 30 avril 1524, contraire à la FAQ 8 : il faudrait « lever la tête ») | 2,7 m N, 5,4 m E | 10,2 m N, 12,9 m E | 45.42373 N, 6.04419 E | 5 % |

Avec un pas romain de 1,48 m, doubler toutes les distances. Les points des caps 1 à 3 tiennent dans un rayon de 6 m (12 m avec le pas romain). **Le détecteur de métaux ne servira à rien** : « le coffre n'est pas détectable par un détecteur de métaux » (FAQ01-200). Il faut sonder et creuser.

**Le point n° 1 est trop près d'une maison.** Le carrefour de tête du ravin (45.42402 N, 6.04375 E), écarté pour cette raison, a une maison à 10 m ; elle est à 40-60 m du point de fouille n° 1, alors que le lieu du coffre est « éloigné de tout bâtiment, qu'il soit public ou privé » (FAQ05-107). C'est un argument contre la cascade M3 comme grande roche, et pour la roche aval M2 (côté « senestre », § IV.4), dont l'environnement bâti reste à vérifier.

**Points de fouille des autres roches** (cap plein est, pas de 0,75 m : 7,5 m N et 13,5 m E de la roche) :

| Carrefour | Roche supposée | Roche | Point de fouille |
|---|---|---|---|
| K1 | ressaut aval M2 (« senestre » littéral) | 45.42496 N, 6.04075 E | 45.42503 N, 6.04092 E |
| K1 | ressaut M4, objet de la taille d'une souche à 5 m N, 9,5 m E | 45.42288 N, 6.04469 E | 45.42295 N, 6.04486 E |
| K2 | ressaut M5, 92 m en aval | 45.42181 N, 6.04644 E | 45.42188 N, 6.04661 E |
| K4 | haut de la cascade de 14,7 m, 87 m en aval | 45.41678 N, 6.05047 E | 45.41685 N, 6.05064 E |
| N1 | ressaut de 1,8 m, 40 m en amont | 45.41639 N, 6.05619 E | 45.41646 N, 6.05636 E |

![Schéma des pas](images/schema_06_pas_roche_souche_coffre.png)

![Orthophoto K1](images/carte_05_ortho_K2_vecteur.jpg)

*Carte 5 — Le candidat n° 1 sur photo aérienne : K1, le ruisseau, la cascade prise pour la grande roche, la souche et le coffre. Sous les arbres, rien ne se voit : tout est déduit du relief LiDAR. En haut à gauche, la roche aval M2 (côté « senestre ») et son point de fouille ; en haut à droite, la maison du carrefour de tête, à 40-60 m du point n° 1.*

## IV.6 Protocole de terrain

1. Y aller le matin, à n'importe quelle saison (« vous pouvez y aller quand vous voulez », FAQ06-242) : le soleil rasant éclaire le ravin. Le ravin de K1 est noté intermittent ; or les eaux de l'énigme coulent jusqu'à la roche et au-delà (FAQ03-082). Un ruisseau à sec serait un argument contre K1, ce qui se juge mieux en saison sèche qu'après la pluie.
2. Depuis la Rue du Rempart (45.42977 N, 6.03118 E), regarder vers le sud-est et repérer le ravin éclairé. Monter par les chemins du hameau du cimetière jusqu'à **K1**.
3. Descendre au ruisseau (64 m au nord-est). Le descendre d'abord, à gauche une fois face à l'eau (« à senestre »), sur 150 m jusqu'au ressaut M2 ; puis le remonter sur 190 m au-dessus du point de départ jusqu'à la cascade M3, et encore 100 m jusqu'au ressaut M4 et à l'objet en forme de souche. La bonne roche est celle qui barre vraiment le passage, après qu'on s'est mouillé les pieds. Noter si elle est **fendue** (une brèche où passe l'eau) : ce serait un confirmateur possible tiré de la fissure de l'épée (§ VI.1, rapport A52).
4. À la roche : 10 pas au nord, 10 pas à l'est, trouver la souche (on ne doit plus voir la roche). Huit pas plein est en partant du côté est de la souche, sonder ; puis nord ; puis nord-ouest et ouest ; en dernier 63,5°.
5. Si rien à K1 : K2 (500 m par la piste, ressaut M5 à 92 m en aval), puis K4 (environ 1 km au sud-est de K1, 620 m de K2 ; cascade à 87 m en aval) et N1 (350 m plus loin et 175 m plus haut que K4). Les points de fouille sont dans le tableau du § IV.5.
6. Reboucher et respecter les lieux. Pas de détecteur de métaux : le coffre n'est pas détectable (FAQ01-200). Les parcelles de K1 sont privées (bois non clos) : la « tolérance » de l'auteur porte sur le fait de creuser sur le domaine public (FAQ01-235), pas sur les terrains privés, où il dit que le coffre n'est pas (FAQ02-097). Si le propriétaire est identifié, lui demander son accord.

L'autre voie est la validation gratuite à distance proposée par l'auteur (brouillon dans `email_validation_exkalibur.md`).

---

<div class="pb"></div>

# Partie V — Ce qui est sûr, ce qui ne l'est pas

## V.1 Solide, fragile, inconnu

- **Solide** : les lieux des énigmes 1 à 6 (85 à 95 %), parce que les décodages produisent des mots exacts (TROIA NOVA, TINTAGEL, STANENGES, CARNAC, CLAIRVAUX) et que les distances tombent à moins de 1 %. Le vecteur roche → coffre est fiable à ± 6 m une fois la roche vue (pas de 0,75 m ; ± 12 m avec le pas romain).
- **Fragile** : les maillons 7 à 11. Le calcul 666 → Payns (40 %), le narrateur (65 %), Montsalvage = Saint-Palais (50 %), et surtout l'angle de l'énigme 11, mesuré et non calculé. Et l'énigme 4, dont les lieux sont sûrs et dont la direction ressert dans l'énigme 7, sans être indispensable : la neige, les quillons et l'enluminure n'ont donné que des confirmations (rapports A49, A50, A54).
- **Inconnu** : la bonne clairière (quatre candidats sur le même versant), la grande roche et la souche, qu'il faut voir sur place.

## V.2 Ce qui ferait tomber la solution

- **Si Montsalvage n'est pas Saint-Palais.** Winchester est la lecture la plus littérale de l'indice officiel, mais elle ne mène à aucune arrivée cohérente ; Hugues d'Avalon et le texte de l'énigme 12 tiennent sans l'énigme 11.
- **Si « Avalon » est Avallon (Yonne).** Ses armes sont peintes sur la carte et le rayon de Lancelot y conduit à 1 % près, mais l'énigme 12 n'y trouve ni clairière convenable, ni ruisseau visible, ni terrain public (rapport A41). L'auteur prévient que certains blasons de la carte sont de « pires fausses pistes ».
- **Si le narrateur n'est pas Bayard.** Dix-huit candidats ont été testés (rapport A32), aucun ne satisfait les contraintes. Un autre narrateur déplacerait le « jour de gloire », mais pas Avalon (chemin 1).
- **Si la clairière n'est pas K1.** C'est le vrai risque (70 %). Les trois autres candidats sont sur le même versant ; le protocole les couvre en une journée. Le candidat K7, à dix stades du rempart sur le ruisseau, est caché du rempart au LiDAR (rapport A51) et n'entre pas dans le protocole.
- **Si le cap des huit pas est autre.** Les lectures plausibles tiennent dans 6 m.

## V.3 Ce que la solution n'explique pas encore

- **L'usage du chemin royal (énigme 4).** Il donne la direction de la nouvelle garde (énigme 7) et tranche entre Rennes et Dol, ce qui donne aussi un rôle à Tintagel (rapport A54). Il ne mène pas plus loin : lu comme la « garde » de l'énigme 9, il croise le royaume à 5 km de Stonehenge ; 341 km vers l'est mènent alors près de Bruges, sans C convaincant (rapport A14). Reportée à Saint-Palais, sa direction (73 à 75°) ne donne pas l'angle de 65° de l'énigme 11.
- **Le rôle complet des six C.** Chartres ressert en énigme 10 (le vitrail de la nappe), mais l'auteur demande aussi de « relier les six C » (FAQ 8) et de passer « tout proche » du dernier pendant l'ultime traversée. Reliés dans l'ordre, les cinq premiers C dessinent un arc ouvert vers l'ouest, un C à l'envers, et la droite Chartres → Grande-Chartreuse pointe vers Avalon ; mais aucun angle, direction ou distance exploitable n'en sort (rapport A33). C'est peut-être là que se cache la règle de l'angle de 65°.
- **Les livres chiffrés.** Leur lecture n'est pas tranchée (chapitres de Luc ou de l'Apocalypse), le rôle propre du « II » souligné par l'auteur n'est pas établi, et le livre jaune posé au sol de l'enluminure 7, que l'auteur dit « utile, mais pas dans un passage aléatoire » (FAQ06-091), n'est pas exploité.
- La règle qui calcule l'angle de 65° de l'énigme 11, l'identité exacte du « dernier chevalier » (Ogier, Lancelot, Perceval, Bayard).
- Le sens exact des « troisième et onzième » et des « dix stades ». Trois lectures coexistent dans le document : les heures de la parabole (§ IV.3), les pierres 3 et « ? » = 11 de l'enluminure 11 avec la numérotation de Machrie Moor (§ IV.4), et les titres 3 et 11 (partie VI). « Dix stades » y est lu tantôt comme l'écart entre les deux points (§ IV.3), tantôt comme la distance au rempart (K7). Dans la lecture des heures, l'équinoxe et 9 h donnent K1 ; d'autres conventions déplacent le point de 100 à 300 m sur le même versant. Et la date de l'aube de l'énigme 12 : avec le vrai relief, elle déplace le rayon de 46° entre solstice et équinoxe ; la neige de l'énigme 4 dit l'hiver, sans dire le jour.
- Le lieu de l'énigme 4 (Westminster), que rien ne réutilise ; le bâtiment d'où sort le cheval blanc, que l'auteur dit « utile » (FAQ07-139), reconnu (Royal Mews de Windsor) mais sans rôle.
- Le nombre total de maillons d'or (39) et le nombre « compte-les » de l'énigme 10, que l'auteur dit utiles ailleurs.
- L'étoile et l'arc-en-ciel du ciel de l'enluminure 9, hors de la table des planètes.
- L'épée comme « dernière clé » de la clairière (FAQ 8) : notre méthode trouve la clairière sans elle (rapport A55).
- « J'entends le chant retentir » : aucune lecture. Et la façon dont les troisième et onzième peuvent se « voir et toucher », se marcher et donner une écharde (§ IV.3) : la lecture par les heures n'y répond que par une explication construite après coup.
- Le point de départ exact sur le rempart (FAQ07-268 : « un point précis ») : la tour ou la Rue du Rempart, ce qui déplace les calculs de 25 à 100 m.
- Le rôle du calice entre les pattes des dragons (« crucial en fin de chasse », selon l'auteur) ; la face cachée de l'épée réelle n'a pas été vue.
- La fissure de la lame peinte (« la fissure vous donne un élément », FAQ 8) : ce n'est ni un tracé ni un cap ; son rôle reste une hypothèse (l'épée brisée du Graal, 25 %). Résumé au § VI.1, détail dans le rapport A52.
- **Le dragon blanc à trois têtes, présent deux fois.** Sur l'enluminure 1, la bête du Loch Ness, au bout de la lame (Urquhart), est peinte blanche à trois têtes ; sur l'enluminure 11, le dragon du rivage est blanc à trois têtes. C'est voulu : la bête est « représentée de façon différente » sur l'enluminure et sur la carte (dorée, à ondulations) « pour des raisons qui font partie du cahier des charges » (FAQ01-086), et le blanc et les trois têtes du dragon de l'enluminure 11 y sont « précisés » (FAQ 8). Interrogé sur le lien entre les deux, l'auteur refuse de répondre (FAQ 8 ; de même FAQ06-143, « une très très bonne question », FAQ02-287 et FAQ04-192) ; il dit seulement que c'est « un ennemi de taille » (FAQ05-130), et qu'un dragon n'est pas un serpent (FAQ03-250). Lecture retenue (≈ 40 %) : un renvoi de l'énigme 11 vers la lame de l'énigme 1, d'où part l'ultime traversée (Saint-Palais à 0,2 km de la lame). Autres lectures : symbole (dragon blanc saxon de Merlin, Cerbère, 20 %), retour de l'ultime traversée en Écosse (15 %, contraire à notre arrivée), simple ornement (25 %). Rien n'en sort pour l'angle ni pour la distance. Détail au dossier 11.

![Les deux créatures blanches à trois têtes : enluminure 1 (gauche) et enluminure 11 (droite)](images/dragons_enl1_enl11.jpg)

## V.4 Liens entre énigmes

Cinq liens possibles entre énigmes ont été examinés (rapports A54 à A63).

1. **La nouvelle garde (E7) est parallèle au chemin royal (E4) : lien retenu, environ 70 % (A54, A59).** Sur la carte (projection de Mercator), caps 74,05° et 73,8-74,4°, contre 87,1° pour la garde de l'énigme 1 ; en géométrie stricte, l'écart est de 1,7°. Un accord aussi bon sur la carte arrive par hasard dans 0,4 à 3 % des cas, mais c'est la seule paire de droites parallèle à moins de 1°, et le texte la désigne d'avance. Glissé sur la carte, le chemin royal pose aussi Tintagel au cœur de Brocéliande (1 km de Trécesson). Conséquences : l'énigme 4 et Tintagel servent, Rennes l'emporte sur Dol (E7 à 82 %) ; l'énigme 9 ne bouge pas ; l'angle de 65° n'en sort pas (57 règles de « quatrième pose » testées). Limite : cette confirmation, qui vaut sur la carte, exclut celle de la longueur de l'énigme 11, qui vaut au sol.
2. **« Encore dans son rocher » (E1) et « la grande roche » (E12) : lien narratif seulement (A55).** L'auteur relie lui-même les deux phrases (FAQ06-210), mais précise que ce n'est « pas une épée physique » et qu'il n'y a pas de rocher à trouver sur la carte (FAQ01-137). Aucun calcul ne relie l'épée aux cascades candidates. La lecture la plus cohérente (35 %) vise la zone : la lame n'a jamais bougé, et la troisième garde, l'ultime traversée, part de Saint-Palais sur la lame pour finir aux portes d'Avalon. L'auteur fait de l'épée la « dernière clé » de la clairière, mais exclut d'en tracer une (FAQ 8), et aucun essai ne sort du hasard (A60).
3. **« Tombée par trois fois » (E12) : une confirmation (A56).** La leçon « Tombée » est vérifiée sur la photo. Deux sens se superposent : la fin d'Excalibur, rendue au lac au troisième essai (50 %), et la garde posée trois fois, aux énigmes 1, 4 et 7 (40 %). Aucune règle des « trois chutes » ne donne l'angle de 65°. Le lac de l'épée n'est pas un plan d'eau réel de la chasse (10 %) ; l'étang de l'enluminure 9 ressemble peu à celui d'Avalon (20 %) (A61).
4. **Les 24 chevaliers de Winchester (E5) et les 24 cases du plateau (E6) : aucun lien (A57, A62).** Le nombre 24 est imposé des deux côtés (un jeu du moulin a toujours 24 intersections). Sur 3 552 correspondances cases ↔ sièges, rien ne ressort au-delà du hasard ; avec 24 sièges de 15°, tout angle est un multiple de 7,5°, donc 65° est impossible. Les pions bleus et les cases vides ne forment aucun message (plus de 6 000 combinaisons ; BERNARD, HUGUES, PAYNS ou TEMPLE sont impossibles avec les lettres du *Pater*) ; le jeton T reste inexpliqué.
5. **Les nombres convertis en lettres : « 1F » = π (A58, A63).** ιϜʹ = 16, et la 16e lettre de l'alphabet grec est π : la lecture grecque du symbole et le multiplicateur qui marche ne font qu'un (environ 4 % de hasard ; π à 80 %). Rien d'autre ne sort au-dessus du hasard : ni les pierres de l'enluminure 11, ni les livres, ni les nombres de l'énigme 12, ni le « compte-les », ni les pions bleus, ni la valeur numérique des noms des candidats au « dernier chevalier » (OGIER 54, BAYARD 51, LANCELOT 82, HECTOR 69).

## V.5 Comment lire les pourcentages

Les pourcentages sont des degrés de conviction, pas des probabilités calculées.

- **Énigmes 1 à 11 : chaque pourcentage suppose justes les énigmes dont elle dépend.** « Chartres 75 % » veut dire : 75 % *si* la garde (énigme 7) et le royaume (énigme 5) sont justes. On ne peut donc pas multiplier ces chiffres entre eux.
- **La fin de chasse est donnée en probabilités absolues**, obtenues en enchaînant les étapes. C'est pour cela qu'elles baissent vite :

| Étape | Si l'étape précédente est juste | Absolue |
|---|---|---|
| Zone de la tour d'Avalon | — | 60 % |
| Vallon du Rebouchet | 75 % | 45 % |
| Carrefour K1 | 30 % | ≈ 14 % |
| Bonne grande roche identifiée sur place | ≈ 60 % | ≈ 8 % |
| Bon cap des huit pas (rayon de 6 m) | ≈ 85 % | ≈ 7 % |
| **Point de fouille n° 1** | | **≈ 5-10 %** |
| Coffre sur le parcours du protocole (K1, K2, K4, N1) | 85 % pour les quatre carrefours, roche ≈ 60 %, cap ≈ 85 % | **≈ 20 %** |

Ce qui ferait le plus monter ces chiffres : une dérivation de l'angle de l'énigme 11 qui tombe sur 65° sans viser l'arrivée ; une raison de préférer Saint-Palais à Winchester qui ne vienne pas du dépôt guuigs ; la propriété des parcelles du Rebouchet (une demande à la mairie de Pontcharra) ; et, bien sûr, la visite de terrain ou la validation par l'auteur.

## V.6 Ce que les réponses de l'auteur imposent sur le terrain

1. **Le point de fouille n° 1 est à 40-60 m d'une maison**, alors que le coffre est « éloigné de tout bâtiment » (FAQ05-107). C'est un argument contre la cascade en amont de K1 comme grande roche (§ IV.5).
2. **« À senestre », à K1, désigne l'aval.** Face au ruisseau depuis le carrefour, la gauche est l'aval : la roche serait le ressaut M2 (fouille 45.42503 N, 6.04092 E) ; aucune maison n'est visible autour sur la photo aérienne, mais son environnement bâti n'a pas été vérifié. Le protocole teste l'aval en premier (§ IV.4 et IV.6).
3. **L'enluminure 11 n'est pas le plan de la clairière** (15 %) : le chemin peint ne représente pas un lieu réel, et on peut « l'oublier » une fois au rempart (FAQ 8).
4. **Pas de détecteur de métaux** : le coffre n'est pas détectable (FAQ01-200). Il faut sonder et creuser.
5. **Les huit pas vont plein est (50 %).** Le cap de 63,5° (lever du soleil du 30 avril 1524) n'est qu'à 5 %, parce qu'il faudrait « lever la tête », ce que la FAQ 8 exclut.
6. **Les troisième et onzième sont des choses qu'on voit, qu'on touche, sur lesquelles on marche**, et la onzième peut donner une écharde (FAQ07-172, FAQ06-247, FAQ07-068). La lecture par les heures de la parabole n'y répond qu'après coup : c'est sa principale faiblesse (§ IV.3).

**Deux points restent ouverts.** Le point de départ exact sur le rempart, « un point précis » (FAQ07-268) : la tour et la Rue du Rempart donnent des résultats qui diffèrent de 25 à 100 m (§ IV.2). Et « J'entends le chant retentir », qui n'a aucune lecture (§ IV.1).

---

<div class="pb"></div>

# Partie VI — Les fils cachés du parchemin

L'auteur recommande de dresser un « tableau macro » des éléments qui traversent tout le parchemin (FAQ06-160). Ils ne prennent sens qu'en fin de jeu. Détail dans les rapports A27, A28, A30, A31, A32 et A34.

| Élément | Ce que c'est | Où ça sert |
|---|---|---|
| **Le zodiaque** | Chaque enluminure porte le signe de son énigme (tableau du § I.3) ; sept concordances fortes, hasard < 1/10 000 | Associer textes et images ; lire « le jour dernier » (fin des Poissons = équinoxe = plein est) ; dans une des lectures, viser ce jour-là les « troisième et onzième » heures (§ IV.3, où la date reste discutée) |
| **Les sept planètes et leurs couleurs** | En héraldique ancienne, chaque couleur correspond à une planète (héraut Sicile, 1450 ; Legh, 1562) : or = Soleil, argent = Lune, gueules (rouge) = Mars, azur (bleu) = Jupiter, sinople (vert) = Vénus, sable (noir) = Saturne, pourpre = Mercure. Les astres peints suivent cette table : soleil rouge (enl. 1) = Mars, disque bleu (enl. 3) = Jupiter, astre rose (enl. 8) = Mercure, soleil d'or (enl. 10) = Soleil | Lire le ciel de l'enluminure 9 : loup + symbole de Mercure, âne + émeraude (Vénus), ancre + diamant (Saturne, samedi, « avant-dernière étape »), arbre d'or (Soleil, dimanche, « traverser l'arbre »), croissant (Lune, lundi) : les derniers jours de la semaine |
| **Les chaînes d'or** | 39 maillons d'or en 14 groupes, dispersés sur la planche des enluminures (cheval noir 5, couronne 9, biche 3, géant 3…) ; l'auteur dit que leur nombre est « important » | La chaîne d'or des armes de Navarre : avec l'écu rouge et l'émeraude du frontispice, elle désigne Saint-Palais (énigme 11) |
| **Les livres chiffrés** | Livres tenus par les personnages auréolés, marqués I (enl. 12), II (enl. 2), II ×4 en sautoir (enl. 11, peut-être XII), III (enl. 5), VI (enl. 10), peut-être X (livre de Judas, enl. 8) ; muets sur les enl. 1, 4, 6, 7. L'auteur : « le même livre », chiffres importants, « le II a de l'importance » | Énigme 8 : identifier « en partie » le numéro 1 ; lus comme chapitres de Luc (1, 2, 3, 6), ils mènent à Luc 3,1 et à Tibère (35 %) ; lecture concurrente : chapitres de l'Apocalypse (30 %) ; lus comme des lettres, ils ne donnent rien au-dessus du hasard (A58) |
| **L'épée peinte et l'épée réelle** | La planche montre l'envers de la face de l'épée photographiée par le Puy du Fou (au recto : triquetra, croix celtique, « Arthurus Pendragon » ; au verso : calice entre les pattes des dragons, dragon doré, fissure). Le pommeau réel est octogonal et gravé des lettres gothiques N, E, S, O | « Ma boussole » de l'énigme 12 ; le calice rappelle la coupe de l'enluminure 9 ; l'axe de l'épée peinte (≈ 6°) reprend presque celui de la lame de l'énigme 1 (7 à 8,5°), pointe en bas, coïncidence faible (10 à 15 %, A55) ; la fissure désigne probablement l'épée brisée du Graal (§ VI.1, rapport A52, 25 %) et ne se reporte pas sur le terrain ; le recto de l'épée réelle reste à photographier |
| **Les titres** | Six des douze titres latins viennent de l'Évangile de Jean (énigmes 1, 3, 5, 9, 11, 12) ; « Dieu sut se montrer favorable » est le sens du prénom Jean (hébreu *Yohanan*) | « Jour dernier » = dimanche, premier jour ; les titres 3 et 11 (*Ecce homo*, le dallage ; *Consummatum est*, le bois) font écho aux pierres 3 et 11 de l'enluminure 11 |
| **Les quatre têtes casquées et les cartes** | Les quatre valets du jeu de cartes français : Lancelot (trèfle), Hector (carreau), Ogier (pique), La Hire (cœur). Leurs enseignes sont sur les pierres de l'enluminure 11, dont les lettres (quatre R, un D, un C) sont les figures du tarot (Roi, Dame, Cavalier) | Identifier le « dernier chevalier » (Ogier, emmené à Avalon) |
| **La carte** | Rose des vents à chiffres romains (I = nord … VIII = nord-ouest) ; quatre vagues de tailles décroissantes dans le golfe de Gascogne, qui ressemblent à la tête de la constellation du Dragon (≈ 20 %) ; blasons de villes | La rose donne les directions (III = est) ; les vagues ne sont pas élucidées |
| **Le préambule** | Lever du soleil sous les hêtres ; « quand tout t'apparaîtra » ; « croquer la pomme au bord de l'eau » ; « ce qui jadis fut meurtri rayonnera d'un trait glorieux » | Annonce la fin : le rempart au matin, la pommeraie (Avalon) au bord de l'eau, le jour de honte changé en jour de gloire |

## VI.1 La fissure de la lame

Sur la lame de l'épée peinte, le long des enluminures 7 et 8, court une fine fissure noire en zigzag. L'auteur dit qu'elle « donne un élément » (FAQ 8), qu'elle aurait pu être placée ailleurs sur la lame (FAQ03-059) et tournée de 180° (FAQ06-161). Elle ressemble à un ruisseau ou à une côte : nous avons vérifié si elle en copiait un (rapport A52).

**Ce qui a été fait.** La fissure a été relevée au pixel près sur une photo nette de la planche, et la numérisation a été relue et corrigée à trois reprises. Sa forme a ensuite été comparée à tout ce qu'elle pourrait représenter :

| Cible | Ce qui a été comparé | Résultat |
|---|---|---|
| L'itinéraire de l'énigme 12 | du carrefour à la roche puis à la souche, construit sur le relief laser pour K1, K2 et K4 | pire que des itinéraires tirés au hasard |
| Le ruisseau du Rebouchet et les ruisseaux et chemins à 5 km de la tour | toutes les portions de 50 m à 4,8 km | au niveau du hasard |
| Les fleuves | l'Isère et 151 autres fleuves et rivières de France et des pays de la carte | aucun ne sort du lot (Isère : indice 73 sur 100, 95 = remarquable) |
| Les côtes de la carte | 13 régions, de l'Écosse à l'Andalousie | au niveau du hasard |
| L'horizon vu du rempart | sur 360° | moins ressemblant que le hasard |
| Les eaux et côtes des 27 lieux de la chasse | ruisseaux, rivières, côtes et plans d'eau à moins de 8 km de chaque lieu | aucun accord précis |

**Comment juger.** Chaque fois, 150 à 300 fissures fabriquées au hasard, de même sinuosité, ont subi exactement la même recherche. Pour le dernier test, la méthode a d'abord été vérifiée : une copie de la fissure cachée dans un faux ruisseau est retrouvée avec un écart de 0,5 à 1 % de sa longueur. Le meilleur accord réel (un ruisseau de Clermont) s'écarte de 1,3 %, et 95 % des fissures fabriquées au hasard trouvent mieux. La fissure a l'allure d'un cours d'eau, mais le tracé d'aucun.

**Ce qu'elle donne probablement.** Une lecture littéraire, non prouvée (25 %) : sur la face où les dragons tiennent la coupe, une épée fêlée est l'**épée brisée du Graal**. Chez Chrétien de Troyes, source principale de l'auteur, le Roi Pêcheur, qui pêche sur une rivière, envoie Perceval monter par une gorge « qui fend la roche » jusqu'au château ; il lui donne une épée qui se brisera, et chez les continuateurs Perceval la ressoude sans effacer la fêlure. Conséquence pratique au mieux : sur place, regarder si la grande roche est fendue (§ IV.6).

![La fissure comparée aux eaux et côtes des lieux de la chasse](images/schema_fissure_toile.png)

*Les six meilleurs accords entre la fissure (rouge) et une eau ou une côte voisine d'un lieu de la chasse (bleu) : la fissure ondule autour de la cible sans en suivre le détail. À droite, la précision obtenue par des fissures fabriquées au hasard : elles font mieux que la vraie.*

---

<div class="pb"></div>

# Annexe A — Qui est qui, lieux et termes

## Personnages

- **Archimède** (IIIe siècle av. J.-C.) : savant grec ; on lui attribue le cri « eurêka » et le premier calcul précis de π. *Énigme 5.*
- **Arthur** : roi légendaire des Bretons, fils d'Uther Pendragon et d'Ygerne, conçu à Tintagel. Blessé à mort à Camlann, il est emmené par les fées à Avalon. *Fil conducteur du parchemin.*
- **Bayard** (Pierre Terrail, seigneur de, vers 1476-1524) : chevalier dauphinois né au château Bayard à Pontcharra, « sans peur et sans reproche », surnommé « le dernier chevalier ». Mort le 30 avril 1524 face à l'armée où combattait le connétable de Bourbon, le traître. *Notre narrateur ; énigmes 9, 11, 12.*
- **Bédivère** : compagnon d'Arthur qui, chez Malory, jette Excalibur au lac au troisième essai ; siège 8 de la Table de Winchester. *Énigme 12.*
- **Bourbon** (Charles III, connétable de, 1490-1527) : premier seigneur de France après le roi, il trahit François Ier en 1523 et passe au service de Charles Quint. *Énigme 9.*
- **Brutus de Troie** : descendant légendaire d'Énée, fondateur mythique de Londres (*Troia Nova*). *Énigme 2.*
- **Charon** : passeur des morts sur le Styx, payé d'une obole. *Énigmes 8 et 11.*
- **Le Cid** (Rodrigo Díaz de Vivar, vers 1043-1099) : chevalier castillan, prince de Valence en 1094. *Énigme 1.*
- **Columba** (saint, VIe siècle) : moine irlandais, évangélisateur de l'Écosse ; il aurait repoussé un monstre de la Ness. *Énigme 1.*
- **Conan II de Bretagne** : duc de Bretagne, poursuivi par Guillaume de Dol à Rennes dans la tapisserie de Bayeux. *Énigme 7.*
- **La Dame du Lac** (Viviane, Niniane) : fée qui élève Lancelot et remet Excalibur à Arthur. *Énigmes 1 et 4.*
- **Étienne Picand** : auteur des énigmes d'Exkalibur.
- **Fingal** (Fionn mac Cumhaill) : héros gaélique ; un des cercles de Machrie Moor porte le nom de son siège. *Énigme 10.*
- **Geoffroy de Monmouth** (vers 1100-1155) : clerc gallois, auteur de l'*Historia regum Britanniae*, qui fixe la légende d'Arthur. *Énigmes 2, 4, 5.*
- **Girflet** : compagnon d'Arthur qui, dans la *Mort le roi Artu*, jette Excalibur au lac au troisième essai, puis finit ermite. *Énigme 12.*
- **Guenièvre** : épouse d'Arthur, aimée de Lancelot. *Énigme 3.*
- **Guillaume le Conquérant** (vers 1028-1087) : duc de Normandie, roi d'Angleterre après Hastings (1066), bâtisseur de la Tour de Londres. *Énigmes 2, 6, 7.*
- **Harold** : dernier roi anglo-saxon, tué à Hastings en 1066. *Énigme 6.*
- **Hugues d'Avalon** (saint Hugues de Lincoln, vers 1140-1200) : né au château d'Avalon (Isère), moine chartreux, évêque de Lincoln en 1186. *Énigme 8 ; la tour d'Avalon lui est dédiée.*
- **Hugues de Payns** (vers 1070-1136) : fondateur et premier maître de l'ordre du Temple. *Énigme 8.*
- **Iseut** : princesse irlandaise aimée de Tristan. *Énigme 3.*
- **Judas** : apôtre qui livra le Christ pour trente deniers ; vêtu de jaune dans l'art médiéval. *Énigmes 8 et 9.*
- **Lancelot** : meilleur chevalier de la Table ronde, amant de Guenièvre ; valet de trèfle du jeu français. *Énigmes 3 et 11.*
- **Merlin** : enchanteur, conseiller d'Arthur ; il rend possible la conception d'Arthur et, selon Geoffroy, transporte les pierres de Stonehenge. *Énigmes 5 et 6.*
- **Mordred** : neveu (ou fils) d'Arthur qui le trahit et le blesse à mort à Camlann ; 24e nom de la Table de Winchester. *Énigmes 5 et 9.*
- **Morgane** : fée, demi-sœur d'Arthur, qui l'emmène à Avalon ; elle y emmène aussi Ogier dans les romans tardifs. *Énigme 11.*
- **Ogier le Danois** : paladin de Charlemagne, emmené à Avalon par Morgane ; valet de pique du jeu français. *Énigme 11.*
- **Pyrène** : princesse mythique ensevelie dans les Pyrénées. *Énigme 1.*
- **Tibère** (42 av. J.-C.-37 apr. J.-C.) : empereur romain, nommé en tête de la datation de l'Évangile de Luc (Luc 3,1) ; mort en 37. *Énigme 8.*
- **Tristan** : chevalier de Cornouailles, vainqueur du Morholt et d'un dragon, amant d'Iseut. *Énigme 3.*
- **Urbain II** (pape de 1088 à 1099) : prêche la première croisade à Clermont en 1095. *Énigme 6.*
- **Uther Pendragon** : roi, père d'Arthur. *Énigme 3.*

## Lieux

- **Avalon (mythe)** : île des pommes où les fées emmènent Arthur blessé. **Avalon (Isère)** : hameau de Saint-Maximin, berceau des seigneurs d'Avalon et de saint Hugues ; la tour actuelle date de 1895. **Avallon (Yonne)** : ville homonyme de Bourgogne, fausse piste probable.
- **Battle** : ville et abbaye bâties sur le champ de bataille d'Hastings. *Énigme 6.*
- **Brocéliande** : forêt légendaire de Merlin, identifiée à la forêt de Paimpont (Ille-et-Vilaine). *Énigme 7.*
- **Camlann** : bataille où Arthur et Mordred s'entretuent. *Énigme 9.*
- **Camors** (forêt de) : Morbihan, croisement de la garde et du royaume. *Énigme 9.*
- **Carnac** : alignements de menhirs (Morbihan). *Énigme 5.*
- **Chartres** : cathédrale gothique, labyrinthe au sol, vitrail du Zodiaque. *Énigmes 9 et 10.*
- **Château Bayard** : maison natale de Bayard à Pontcharra, à 1,15 km de la tour d'Avalon. *Énigmes 9 et 11.*
- **Clermont, Cluny, Cîteaux, Clairvaux** : les « 4 C ». *Énigme 6.*
- **Eilean Donan** : château écossais sur un îlot, au confluent de trois lochs. *Énigme 10.*
- **Grande-Chartreuse** : monastère fondé par saint Bruno en 1084 (Isère), maison mère des Chartreux. *Énigme 11.*
- **León, Montségur, Valence, Urquhart** : les quatre points de l'épée. *Énigme 1.*
- **Lincoln** : cathédrale anglaise, plus haut édifice du monde de 1311 à 1548. *Énigme 8.*
- **Machrie Moor** : cercles de pierres de l'île d'Arran (Écosse). *Énigme 10.*
- **Montsalvage** : château du Graal dans le *Parzival* de Wolfram von Eschenbach. *Énigme 11.*
- **Payns** : village de l'Aube, patrie d'Hugues de Payns. *Énigme 8.*
- **Rebouchet** (ruisseau de) : vallon boisé au sud-est de la tour d'Avalon, zone du coffre. *Énigme 12.*
- **Saint-Palais** : ancienne capitale de la Basse-Navarre (Pyrénées-Atlantiques). *Énigme 11.*
- **Sainte-Chapelle** : chapelle palatine de Saint Louis, île de la Cité, Paris. *Énigmes 6, 7, 8.*
- **Silchester** : ville romaine (*Calleva*), lieu du couronnement d'Arthur chez Geoffroy. *Énigme 4.*
- **Stonehenge** : cercle de pierres du Wiltshire. *Énigme 5.*
- **Tintagel** : promontoire de Cornouailles où Arthur fut conçu. *Énigme 3.*
- **Tour de Londres** : forteresse de Guillaume le Conquérant. *Énigmes 2 et 6.*
- **Westminster** : abbaye des sacres anglais, sur l'ancienne Thorney Island. *Énigme 4.*
- **Winchester** : ancienne capitale anglaise ; son Great Hall abrite la Table ronde. *Énigmes 5 et 11.*

## Termes

- **Azimut, cap** : direction en degrés depuis le nord, dans le sens des aiguilles d'une montre (90° = est).
- **Cadastre** : registre des parcelles et de leurs propriétaires ; il permet de savoir si un terrain est public.
- **Dextre, senestre** : droite et gauche en héraldique, du point de vue du porteur de l'écu.
- **Enluminure** : peinture qui illustre un manuscrit. **Lettrine** : grande initiale ornée qui ouvre un texte.
- **Équinoxe** : jour où le jour et la nuit sont égaux ; le soleil s'y lève plein est.
- **FAQ** : vidéos où l'auteur répond aux joueurs ; `FAQ07-019` = FAQ n° 7, question 19.
- **Garde, quillons, pommeau** : parties de l'épée (voir énigme 1).
- **Gueules, azur, sinople, sable** : rouge, bleu, vert, noir en héraldique.
- **Heures antiques** : le jour est compté à partir du lever du soleil ; la troisième heure ≈ 9 h, la onzième ≈ 17 h.
- **LiDAR** : relevé du relief par laser aéroporté, qui « voit » le sol sous la forêt.
- **Lieue** : ancienne mesure ; la lieue de Paris vaut 3,25 km.
- **Mille romain** : mille pas, environ 1 480 m. **Pied romain** : environ 0,296 m. **Pas romain** : cinq pieds, environ 1,48 m. **Stade romain** : environ 185 m.
- **ONF** : Office national des forêts, qui gère les forêts publiques.
- **Orthophoto** : photo aérienne redressée pour se superposer exactement à une carte.
- **π (pi)** : rapport du périmètre d'un cercle à son diamètre, 3,14159…
- **ZNIEFF, Natura 2000** : zones naturelles protégées, où l'auteur exclut d'avoir enterré le coffre.

---

# Annexe B — Méthode et sources

Les énigmes 1 à 11 ont été résolues à partir des textes, des enluminures, de la carte et des FAQ 1 à 7 (transcrites intégralement, 1 959 réponses) et 8 (transcription du live du 4 juin 2026), avec des agents indépendants pour chaque point difficile, puis vérification croisée. Les rapports A27 à A35 portent sur les indices que l'auteur déclare utiles : audit complet des FAQ (A31, 152 éléments), chaînons (A27), ciel et zodiaque (A28), séries numérotées (A29), angle (A30), narrateur et jour de honte (A32), épée et six C (A33), titres, lettrines, têtes casquées et préambule (A34), heures de la parabole (A35). Les rapports A36 à A48 sont des contre-vérifications de l'énigme 11 (résolutions aveugles, Avallon, dates solaires). Les rapports A49 à A51 traitent de l'énigme 4 : son rôle dans la chaîne (A49), sa réutilisation par la neige, les quillons et l'enluminure, avec le calcul du lever du soleil sur le vrai relief (A50, figures `A50_rayons_lever_soleil.png` et `A50_zoom_rebouchet.png`), et la vérification au LiDAR HD du carrefour K7 (A51). Le rapport A52 traite de la fissure de la lame peinte : relevé sur une photo haute définition, comparaison de sa forme à l'itinéraire de l'énigme 12, aux ruisseaux, aux fleuves, aux côtes de la carte, à l'horizon et aux eaux et côtes des lieux de la chasse, chaque fois contre des fissures tirées au hasard (§ VI.1). Le rapport A53 décode le plateau de l'énigme 6 (CLAIRVAUX). Les rapports A54 à A58, puis A59 à A63, examinent les liens entre énigmes du § V.4. L'énigme 12 s'appuie sur les données IGN (BD TOPO, RGE ALTI, LiDAR HD brut, orthophotos), un calcul de visibilité, le cadastre, les fichiers fonciers, les forêts ONF, les PLU et les inventaires naturalistes (A10, A11). Le dépôt communautaire guuigs/exkalibur a été consulté pour la FAQ 8 et les photos haute définition ; ses conclusions ont été re-vérifiées. Le dossier voisin exkalibur_astra n'a pas été lu.

**Sources des images.** Cartes 1, 2, E5 et E11 : fond OpenStreetMap (ODbL), encart de la carte E11 sur le plan IGN, script `travail/scripts/cartes_explication.py`. Vitrail du Zodiaque de Chartres : photo de Michelet-密是力, Wikimedia Commons (« Vitrail Chartres-028-g.jpg »), domaine public. Cartes 3 à 5 : IGN géoplateforme (plan, LiDAR HD, orthophotos). Enluminures : photos du parchemin dans `../Photos/`, réduites dans `images/enluminures/` ; textes originaux transcrits dans `../liste_12_indices_excalibur.md` (la photo fait foi pour la calligraphie). Schémas : `travail/scripts/schema_chaine.py`, `travail/scripts/schemas_lecture.py`. PDF : `travail/scripts/md_to_pdf.py 00_SOLUTION_FINALE.md 00_SOLUTION_FINALE.pdf`.
