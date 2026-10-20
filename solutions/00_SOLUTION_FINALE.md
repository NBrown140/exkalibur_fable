# Exkalibur — Solution finale

## La réponse en cinq lignes

1. **Où.** Le coffre est près de la **tour d'Avalon**, à Saint-Maximin (Isère), à côté de Pontcharra, dans la vallée du Grésivaudan entre Grenoble et Chambéry (45.4291 N, 6.0308 E). Plus précisément : dans le vallon boisé du ruisseau de Rebouchet, au sud-est de la tour, à environ un kilomètre de son « chemin de rempart ».
2. **Comment on y arrive.** Les onze premières énigmes se résolvent en traçant des lignes sur une carte de l'Europe : une épée, une garde, un « royaume », des distances. La dernière ligne, « l'ultime traversée » (au cap 65°, décrypté grâce aux pierres de Machrie Moor et à l'enluminure 11), aboutit à la tour. Deux autres indices, indépendants de ces tracés, désignent le même lieu : saint Hugues d'Avalon (énigme 8) et le chevalier Bayard, né à un kilomètre (énigme 9).
3. **Le mode d'emploi final.** Depuis le rempart, les « troisième et onzième » séparés de dix stades romains (1 850 m) et la vue du matin désignent une clairière à un carrefour de sentiers : **K1 (45.42337 N, 6.04166 E)**, seule clairière ouverte visible du ciel (sous la tranchée électrique) et unique jonction située à dix stades plein est du château Bayard (`1 852,5 m` jusqu'au ruisseau). On descend au ruisseau et on le suit jusqu'à une grosse roche mouillée qui barre le passage : **en aval à gauche (« à senestre » face à l'eau), le ressaut M2 (45.42496 N, 6.04075 E, chute de 3,8 m)**, ou **en amont, le ressaut M4 (45.42288 N, 6.04469 E, chute de 2,8 m, seul ressaut ayant au LiDAR un objet aux dimensions d'une souche à 5,2 m N et 9,5 m E)**. Dix pas au nord, dix pas à l'est : la souche-majesté (l'ancre du ciel de l'enluminure 9). On « traverse l'arbre » (côté est de la souche) et l'on fait huit pas **plein est (90°)**. On creuse à 40 cm, sans détecteur de métaux : le coffre n'est pas détectable.
4. **Points de fouille prioritaires (ex aequo) : Cible 1A (aval M2) `45.42503 N, 6.04092 E` et Cible 1B (amont M4 + souche LiDAR) `45.42295 N, 6.04486 E`**, soit 7,5 m au nord et 13,5 m à l'est de chaque roche avec un pas de 0,75 m (l'ancienne cible M3, `45.42371 N, 6.04419 E`, étant rétrogradée car située à 51 m d'une maison).
5. **Confiance.** Zone de la tour d'Avalon : 75 %. Vallon du Rebouchet : 65 %. Clairière K1 : 60 % si le vallon est juste (environ 38 % au total). Coffre sur l'une des cibles du ravin de K1 (M2, M4, M1, M3) : environ 25 à 30 % ; sur l'ensemble du parcours du protocole (K1, K4, N1) : environ 35 %. Le § V.3 détaille ces estimations.

---

## Comment lire ce document

Les réponses de l'auteur sont notées `FAQ07-019` (FAQ n° 7, question 19) et les rapports de travail A1 à A66 (dans `travail/`). Chaque énigme s'ouvre sur un paragraphe **« Pour situer »** qui présente les personnages, les lieux et les références nécessaires.

Les textes originaux du parchemin sont reproduits en citation, mot pour mot ; les retours à la ligne de la calligraphie ne sont pas conservés ; la photo du texte est à côté. Toutes les distances sont mesurées de la même façon, à vol d'oiseau sur une sphère de 6 371 km de rayon, comme le font Google Maps et MyMaps, les outils des joueurs ; les écarts en pour cent sont calculés ainsi. Le plan :

- **Partie I — La chasse et sa logique** : le jeu, le principe du zoom, la clé du zodiaque.
- **Partie II — De l'Europe à une tour** : les énigmes 1 à 11.
- **Partie III — Pourquoi la tour d'Avalon** : les trois chemins qui y mènent, et leurs limites.
- **Partie IV — De la tour au coffre** : l'énigme 12, pas à pas, et le protocole de terrain.
- **Partie V — Ce qui est sûr, ce qui ne l'est pas.**
- **Partie VI — Les fils cachés du parchemin.**
- **Annexe** : méthode et sources.

Les fichiers `01_…` à `12_…` restent la référence détaillée de chaque énigme.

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

<div class="pb"></div>

# Partie II — De l'Europe à une tour : les énigmes 1 à 11

Chaque énigme suit le même plan : le signe ; la photo du texte et sa transcription côte à côte, puis l'enluminure ; **Pour situer** (personnages, lieux, références) ; **La clé** (comment on décode), avec une figure quand elle aide ; **Le résultat** et ce qu'il apporte à la suite ; **Limites** ; **Confiance**. Pour les énigmes 1 à 11, la confiance suppose que les énigmes dont elle dépend sont justes (voir § V.3).

## Énigme 1 — *In principio* : l'épée posée sur l'Europe

**Signe : ♈ Bélier — enluminure 1** (bélier couché sous l'arbre d'Éden).

<div style="display:flex; gap:10pt; align-items:flex-start; page-break-inside:avoid;">
<img src="images/textes/indice_01_texte_in_principio.jpg" alt="Texte 1" style="width:46%; height:auto; margin:0;">
<blockquote style="flex:1; margin:0; font-size:9.5pt;">
<p style="margin:0;">Les Asturies dansaient avec les voiles, épuisées de chaleur et noyées d'espace. C'est ici que débute ta quête. La Dame du Lac avait reçu en héritage la mission des Celtes : féconder la terre d'Europe d'un idéal, après Rome et Athènes. De sa magie, la fée forgea une épée si belle, si rayonnante, et si puissante, que seule une âme pure, intègre et preuse pouvait avoir l'honneur de la porter. Elle la forgea à même le continent, débutant le flanc Ouest de la garde en la « belle lionne » de Leon, et les quillons, maîtres du feu, prirent forme, se jetant à l'Est entre l'Aragon et le Midi, jusqu'à près de 11 lieues vers le Couchant depuis Rennes-le-Château, dans ce château où brûle la mémoire du pays cathare. Le pommeau brillait au Sud, dans les terres du Cid, où le preux devint prince, en ce lieu saint des chants maures oubliés, qui, dans l'orgue qui préféra le Dieu latin, perpétue le récit du calice de la porte des Apôtres. La Dame prit la poignée, et la lame, née dans le tombeau de Pyrène, se dressa dans la féerie d'un geste de révolte, traversant la Guyenne, l'Anjou, la Bretagne, les Cornouailles, le pays de Galles, et franchissant jusqu'au mur d'Hadrien, dans l'une de ces ruines de la poésie écossaise, bordant le Loch Nis, où Colomba en son temps arrêta la bête sortie des eaux. Fais tes tracés, et vois l'épée. Elle est encore dans son rocher.</p>
</blockquote>
</div>

![Enluminure 1](images/enluminures/enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg)

**Pour situer.** La **Dame du Lac** est la fée qui remet l'épée Excalibur au roi Arthur. Une épée a une **lame**, une **garde** (la barre transversale, dont les deux bras sont les **quillons**), une poignée et un **pommeau**. Le texte place chaque partie sur un lieu réel par une périphrase :

- la « belle lionne » : la cathédrale de **León** (Espagne), surnommée *Pulchra Leonina* ;
- le château « où brûle la mémoire du pays cathare » : **Montségur** (Ariège), au pied duquel plus de 200 cathares furent brûlés en 1244 ;
- « les terres du Cid, où le preux devint prince » : **Valence**, prise par le Cid en 1094, dont la cathédrale garde le *Santo Cáliz*, vénéré comme le Graal, et la Porte des Apôtres ;
- la ruine « bordant le Loch Nis, où Colomba arrêta la bête » : le château d'**Urquhart**, au bord du Loch Ness ;
- le « tombeau de Pyrène » : les Pyrénées, où la légende ensevelit la princesse Pyrène.

**La clé.** On trace deux droites. La garde va de León à Montségur ; Montségur est bien à 35,6 km à l'ouest de Rennes-le-Château, et « près de 11 lieues » de Paris font 35,7 km (FAQ01-002). La lame va de Valence, le pommeau, à Urquhart.

![L'épée posée sur l'Europe](images/carte_e1_epee.jpg)

**Le résultat.** Les deux droites se croisent au cœur des Pyrénées (42.83 N, 0.94 O) : la lame « naît dans le tombeau de Pyrène », ce qui confirme le tracé. L'enluminure 1 montre la même géométrie en pointillés sur une carte rouge. « Elle est encore dans son rocher » est une métaphore, pas un lieu (FAQ01-137). Pour la suite, seule la **garde** se déplacera (énigmes 4 et 7), jamais la lame ni le pommeau (FAQ04-063) ; la **lame** servira d'axe de contrôle : Saint-Palais, point de départ de l'énigme 11, est à 0,2 km d'elle.

**Confiance : 90 %.**

<div class="pb"></div>

## Énigme 2 — *Terra incognita* : la Tour de Londres

**Signe : ♉ Taureau — enluminure 2** (taureau parmi neuf chevaliers, tour blanche).

<div style="display:flex; gap:10pt; align-items:flex-start; page-break-inside:avoid;">
<img src="images/textes/indice_02_texte_terra_incognita.jpg" alt="Texte 2" style="width:46%; height:auto; margin:0;">
<blockquote style="flex:1; margin:0; font-size:9.5pt;">
<p style="margin:0;">« Rome orpheline, fille d'Énée, toi le berceau du monde, où rêveront les enfants ! Mon premier pour Hélène perdit ses remparts. Mon second fut un Lion, au cœur rouge de gloire. Mon troisième est premier de l'Empire de Rome. Mon quatrième eut l'aile brûlée en plein vol. Mon cinquième, le Grand, prit Perse par le fer. Mon sixième mit l'Arche par-dessus les mers. Ma septième, épopée, conta l'Ithaque libre. Mon huitième, d'Auvergne, jeté dans le Tibre, plia devant César, qui mit en mon dernier, la couronne posthume aux feuilles de lauriers. Trouve mon tout, dit LAC. Au centre, dès Guillaume, la Tour-Krak boréale s'éleva, et les joyaux du trône. »</p>
</blockquote>
</div>

![Enluminure 2](images/enluminures/enluminure_02_r1_droite_neuf_chevaliers_tour.jpg)

**Pour situer.** Une légende médiévale, reprise par Geoffroy de Monmouth, fait descendre les Bretons de **Brutus**, arrière-petit-fils du Troyen Énée, qui aurait fondé sur la Tamise une « Nouvelle Troie », *Troia Nova* : Londres. **Guillaume le Conquérant**, roi d'Angleterre en 1066, fit bâtir la **Tour de Londres**, où sont gardés les joyaux de la Couronne. « Krak » renvoie aux grandes forteresses comme le krak des Chevaliers.

**La clé.** C'est une charade dont on garde l'initiale de chaque réponse : **T**roie (Hélène), **R**ichard Cœur de Lion, **O**ctave (premier empereur), **I**care, **A**lexandre le Grand, **N**oé, l'**O**dyssée, **V**ercingétorix (l'Arverne mort à Rome), **A**uguste.

**Le résultat.** **TROIA NOVA**, Londres ; « au centre, dès Guillaume, la Tour-Krak » : la **Tour de Londres** (51.5081 N, -0.0759 E), que l'enluminure peint en tour blanche à quatre tourelles. Elle sert de point de départ au tracé de l'énigme 6.

**Confiance : 92 %.**

<div class="pb"></div>

## Énigme 3 — *Ecce homo* : Tintagel

**Signe : ♊ Gémeaux — enluminure 3** (deux couples, un pont, une grille de lettres).

<div style="display:flex; gap:10pt; align-items:flex-start; page-break-inside:avoid;">
<img src="images/textes/indice_03_texte_ecce_homo.jpg" alt="Texte 3" style="width:46%; height:auto; margin:0;">
<blockquote style="flex:1; margin:0; font-size:9.5pt;">
<p style="margin:0;">La terre était prête à border le nouveau-né. L'espérance est toujours fille d'amour. Je voyais les quatre damoiselles et damoiseaux comparaître sur le promontoire des Cornouailles, chacun devant prouver sa valeur, pour être digne du don de l'autre. L'un d'eux combattit un géant, abattit un dragon, et gagna, par le précieux breuvage, trois années durant, l'amour de sa belle (__). Le second compagnon, traître à l'amour de son roi, mais fidèle à son cœur, vola sa dame jusqu'au milieu des flammes (__). Complète le carré, et trouve la place forte (________). Ici, Pendragon conçut son garçon, et changea la face du monde.</p>
</blockquote>
</div>

![Enluminure 3](images/enluminures/enluminure_03_r2_gauche_biche_pont_grille.jpg)

**Pour situer.** Deux couples de la légende : **Tristan et Iseut**, liés par un philtre bu par erreur (trois ans chez Béroul), après que Tristan a tué le géant Morholt et un dragon ; **Lancelot et Guenièvre**, que Lancelot arrache au bûcher. **Uther Pendragon** conçoit Arthur avec Ygerne au château de **Tintagel**, promontoire de Cornouailles. Le **carré SATOR** est un carré magique latin (SATOR AREPO TENET OPERA ROTAS) qui se lit de la même façon dans les quatre sens.

**La clé.**

- Les initiales des couples remplissent les deux blancs « (__) » : **TI** (Tristan et Iseut) et **LG** (Lancelot et Guenièvre).
- Le carré de l'enluminure a 25 cases : les 12 lettres peintes sont toutes les occurrences de S, O, R et P du carré SATOR ; les 13 cases vides contiennent seulement quatre lettres différentes, **A, T, E, N**. « Complète le carré », c'est trouver ces lettres manquantes, chacune une fois.

```
Carré peint (12 lettres)     Carré complété (+ 13 lettres)

  S  ·  ·  O  R                S  a  t  O  R      SATOR
  ·  R  ·  P  O                a  R  e  P  O      AREPO
  ·  ·  ·  ·  ·                t  e  n  e  t      TENET
  O  P  ·  R  ·                O  P  e  R  a      OPERA
  R  O  ·  ·  S                R  O  t  a  S      ROTAS
```

- TI + LG + ATEN donne huit lettres, l'anagramme exacte de **TINTAGEL**, qui remplit le blanc de huit caractères (anagramme confirmée par l'auteur, FAQ03-058).

**Le résultat.** **Tintagel** (50.6683 N, -4.7598 E), « où Pendragon conçut son garçon », point de départ du chemin royal de l'énigme 4.

**Confiance : 95 %.**

<div class="pb"></div>

## Énigme 4 — *Rex Dei gratia* : le chemin royal

**Signe : ♋ Cancer — enluminure 4** (crabe au pied d'un serpent couronné).

<div style="display:flex; gap:10pt; align-items:flex-start; page-break-inside:avoid;">
<img src="images/textes/indice_04_texte_rex_dei_gratia.jpg" alt="Texte 4" style="width:46%; height:auto; margin:0;">
<blockquote style="flex:1; margin:0; font-size:9.5pt;">
<p style="margin:0;">L'aurore, pleine de promesses, embrassait le royaume, et dans l'élan d'un seul cœur le peuple celte, dans sa grande humilité qui confinait à l'innocence, acclamait en ce jour béni le roi que Dieu leur avait donné. Le garçon, descendant de Rome, fit halte par deux fois. Il s'en alla d'abord quérir l'anneau du sacre, à 181 milia vers l'orient, puis fit bénir son règne à Thorn Ey. La Dame du Lac déploya les quillons sur ce chemin royal.</p>
</blockquote>
</div>

![Enluminure 4](images/enluminures/enluminure_04_r2_droite_serpent_couronne_saint.jpg)

**Pour situer.** *Rex Dei gratia* : « roi par la grâce de Dieu ». **Geoffroy de Monmouth** (*Historia regum Britanniae*, vers 1136) fait couronner Arthur à **Silchester**, ville romaine où l'on a trouvé en 1785 l'**anneau de Silvianus**, bague maudite qui aurait inspiré Tolkien. **Thorney Island** (*Thorn Ey*, « l'île aux ronces ») porte l'abbaye de **Westminster**, lieu des sacres anglais. Le mille romain (*milia passuum*) vaut environ 1 480 m.

**La clé.** 181 milles romains font 268,2 km, et Silchester est exactement à 268,2 km à l'est de Tintagel ; Thorn Ey est Westminster.

**Le résultat.** Tintagel → Silchester → Westminster : trois points alignés (azimut géodésique 72,0–72,3° au départ, 75,87° à Westminster ; cap 74,05° sur la carte Mercator), sur lesquels la Dame du Lac « déploie les quillons ». L'enluminure 4 montre Westminster sous la neige, l'anneau suspendu à la garde peinte, l'écurie royale d'où sort le cheval blanc (porte verte à deux chaînons d'or) et le crabe qui numérote l'énigme. Quatre liens intègrent cette énigme à la suite (démonstration complète dans `04_rex_dei_gratia.md`) :

- **le parallélogramme de 341 km et l'évitement du piège de Dol (énigmes 6, 7 et 9)** : en E4, les quillons pivotent à 74,05° (Mercator) / 75,87° (Londres) et prennent une longueur de **340,1 km** (`Tintagel → Londres`, 341,1 km WGS84), égale à la **distance des 4 C** (341,1 km, qui sert « à plusieurs reprises » hors d'E6 et d'E9 selon FAQ07-160). Translatée vers le sud de cette même distance de 341 km (`Londres → Sainte-Chapelle` = 341,6 km ; `X4 → X7` sur la lame = 339,3 km ; `Stonehenge → Rennes` = 341,2 km ; `Tintagel → Camors / Lorient` = 340,1 / 339,7 km), la garde d'E4 devient la « nouvelle garde » d'E7 (75,95° à Paris / 74,4° Mercator, atteignant Brocéliande à 340,1 km), ce qui écarte la fausse piste de **Dol** (85,1°, trompeusement parallèle à la première garde d'E1 à 84,6°) ;
- **le pont vers saint Hugues d'Avalon (énigme 8, FAQ07-139)** : Westminster est l'abbaye où **Hugues d'Avalon** fut sacré évêque de Lincoln en 1186, et les deux seules marges d'enluminures dotées d'un bâtiment derrière l'apôtre au livre (l'écurie royale au cheval blanc en enl. 4 et la ruine du palais épiscopal d'Hugues d'Avalon à Lincoln / donjon d'Avalon en enl. 12) sont explicitement appariées par l'auteur (FAQ07-139) ;
- **trois alignements géodésiques (< 0,2 %)** : `Eilean Donan → Machrie Moor` (E10) vise **Tintagel** à 0,18 % près ; `Tintagel → Carnac` (E5) vise **Saint-Palais** (E11) à 0,17 % près ; et **Westminster** est aligné à 80 m près entre **Urquhart** (E1) et **Clermont** (1er C, E6) et à 70 m près avec **Battle** et **Cluny** (2e C) ;
- **l'anticipation de l'énigme 12** : elle introduit les unités romaines (milles, puis pieds en 8 et stades en 12), fournit la deuxième des trois poses de la garde (« Tombée par trois fois », avant son retour à 606,7 km sur la lame en E11), date l'aube d'hiver par la neige, et figure la **« souche-majesté »** par le serpent couronné enroulé sur « un mix entre un animal et une souche » (FAQ03-358).

**Confiance : 90 % pour les lieux ; 80 % pour l'intégration géométrique et structurelle (détail : `04_rex_dei_gratia.md`).**

<div class="pb"></div>

## Énigme 5 — *Lux in tenebris* : Stonehenge et Carnac

**Signe : ♌ Lion — enluminure 10** (grand soleil à visage, cheval blanc cabré, cercle de pierres).

<div style="display:flex; gap:10pt; align-items:flex-start; page-break-inside:avoid;">
<img src="images/textes/indice_05_texte_lux_in_tenebris.jpg" alt="Texte 5" style="width:46%; height:auto; margin:0;">
<blockquote style="flex:1; margin:0; font-size:9.5pt;">
<p style="margin:0;">Des hommes en armure fendant l'air, panache au vent, soulevaient le sable et la terre sous le galop de leurs montures. Ils étaient 24, et rejoignaient le roi, qui les invita autour d'une table en bois parfaitement ronde, à la décimale près. Le roi, dernier arrivé, sortit d'un fourreau sang et or une large épée. À cette vue, les chevaliers posèrent genou en terre, et le roi les embrassa comme ses frères. Il leur montra les pierres dressées, et leur dit : « nobles compagnons, de l'Armorique à la Bretagne, sur ces pierres, je bâtirai mon royaume. »</p><p style="margin:4pt 0 0;">6.4 - 2.9 - 1.2 - 5.4 - 23.7 - 14.9 - 1.1 - 24.6 - 9.7</p><p style="margin:4pt 0 0;">9 - 1 - 7x9 - 1&2 - 3 - C</p><p style="margin:4pt 0 0;">ηὕρηκα!</p>
</blockquote>
</div>

![Enluminure 10](images/enluminures/enluminure_10_r5_droite_cheval_blanc_soleil_menhirs.jpg)

**Pour situer.** La **Table ronde de Winchester** est un plateau de chêne de 5,5 m de diamètre, fabriqué vers 1290 et repeint vers 1522 avec Arthur en majesté et les noms de **24 chevaliers**. **Stonehenge** est le grand cercle de pierres du Wiltshire ; **Carnac** (Morbihan), ses alignements de menhirs. Au Moyen Âge, l'« Armorique » est la Bretagne continentale et la « Bretagne » la Grande-Bretagne. « ηὕρηκα » (*eurêka*) est le cri d'**Archimède**, qui a calculé les premières décimales de **π**.

**La clé.** Les deux lignes de chiffres se décodent chacune par un des deux indices du texte : les 24 chevaliers, et la table « parfaitement ronde, à la décimale près ».

![Les deux décodages de l'énigme 5](images/schema_e5_decodages.png)

**Le résultat.** **STANENGES**, nom médiéval de Stonehenge, et **CARNAC**. « De l'Armorique à la Bretagne, sur ces pierres, je bâtirai mon royaume » : la droite **Carnac → Stonehenge** (409 km) est **le royaume**. Seule, elle ne désigne rien ; l'énigme 9 la croise avec la garde de l'énigme 7 (carte de l'énigme 9). L'énigme laisse aussi **π**, multiplicateur de l'énigme 11, et la numérotation des 24 chevaliers.

**Confiance : 95 %.**

<div class="pb"></div>

## Énigme 6 — *Libera nos a malo* : les 4 C et la Sainte-Chapelle

**Signe : ♍ Vierge — enluminure 7** (pape mitré, clochers, mort d'Harold à Hastings).

<div style="display:flex; gap:10pt; align-items:flex-start; page-break-inside:avoid;">
<img src="images/textes/indice_06_texte_libera_nos_a_malo.jpg" alt="Texte 6" style="width:46%; height:auto; margin:0;">
<blockquote style="flex:1; margin:0; font-size:9.5pt;">
<p style="margin:0;">« Il est des forces occultes en ce monde, dit le roi, qui ne dorment jamais. Nous autres, pauvres chevaliers, avons une mission : les combattre. C'est à jamais notre devoir. » Sur ces dires, le roi fit convier l'enchanteur, et celui-ci les avertit : « preux chevaliers, un avenir m'est apparu, et cet avenir est funeste. Le Sépulcre court un grand danger. Il vous faudra porter la guerre très loin de vos terres, pour protéger la coupe de Vie. Vous en serez les dépositaires. Voilà votre quête, qui ne connaîtra pas de fin. » Observe la partie, preux contre dieux. Commencera le Père, et finiront les cieux. Tu as les 4 C, relie-les une à une. Depuis la tour-Krak, en passant par le champ de bataille, parcours la même distance, jusqu'à te recueillir dans ce lieu très Sainte.</p>
</blockquote>
</div>

![Enluminure 7](images/enluminures/enluminure_07_r4_gauche_moulin_harold_1066.jpg)

**Pour situer.** « L'enchanteur » est **Merlin**, qui prédit ici les croisades. Le pape **Urbain II** prêche la première croisade au concile de **Clermont** en 1095. **Cluny** (910) est la grande abbaye bénédictine dont Urbain II avait été prieur ; **Cîteaux** (1098), la mère de l'ordre cistercien ; **Clairvaux** (1115), l'abbaye de saint Bernard, qui donna leur règle aux Templiers, les « pauvres chevaliers » du texte. Le « champ de bataille » est **Hastings** (1066), où s'élève la ville de **Battle**. La **Sainte-Chapelle**, à Paris, fut bâtie par Saint Louis pour la couronne d'épines.

**La clé.** Chaque C vient d'un élément différent de l'énigme.

- **Clermont, par le prélat et le discours.** Le prélat porte une mitre marquée **MXCV** (1095) et les clés du pape : c'est Urbain II. Merlin reprend son appel de Clermont (« le Sépulcre court un grand danger », « porter la guerre très loin de vos terres »).
- **Cluny, par les clochers.** Les trois clochers peints ont été identifiés un à un à Cluny : la Tour des Fromages, le clocher de Notre-Dame et celui de l'Horloge.

![Clochers de Cluny](images/clochers_comparaison_cluny.jpg)

- **Clairvaux, par le plateau de jeu.** « Commencera le Père, et finiront les cieux » : on pose *PATER NOSTER QUI ES IN CAELIS*, 24 lettres, une par intersection du plateau, dans l'ordre de lecture. Les sept pions rouges couvrent A, R, U, C, A, L, I ; avec le jeton rouge « 5 » (V) et le « 10 » du centre (X), on obtient l'anagramme exacte de **CLAIRVAUX** (« l'anagramme vous permet de correctement identifier le lieu », FAQ04-189). Par hasard, 1,7 chance sur 100 000. Le titre et le mot hébreu אמן (« Amen ») sur le toit sont la fin de la même prière.

![Le plateau de l'enluminure 7](images/e6_plateau_clairvaux.jpg)

- **Cîteaux, l'abbaye-mère de Clairvaux.** L'anagramme désigne « le lieu, et pas que » : saint Bernard, venu de Cîteaux pour fonder Clairvaux. C'est aussi le seul lieu notable en C qui ferme la chaîne à la bonne longueur (sur 345 testés).

L'ordre sans aller-retour suit le sud vers le nord et la chronologie : **Clermont → Cluny → Cîteaux → Clairvaux, 341,1 km**.

![Les 4 C](images/carte_e6_quatre_c.jpg)

**Le résultat.** Depuis la Tour de Londres (énigme 2), en passant par Battle (à 0,4 km de la droite), la même distance mène à la **Sainte-Chapelle** (341,6 km, écart 0,14 %) ; le « e » de « très Sainte » la désigne. L'énigme laisse le lieu (départ des énigmes 7 et 8) et la **distance de 341 km**, reparcourue en 9.

**Limites.** Cîteaux a été choisi en partie parce qu'il ferme la chaîne à la bonne longueur : l'accord de 0,14 % ne confirme vraiment que les trois autres C. Les pions bleus et les cases vides ne forment aucun lieu (rapports A57, A62).

**Confiance : 4 C 95 % (Clairvaux 98 %, Cluny 95 %, Clermont 90 %, Cîteaux 85 %) ; Sainte-Chapelle 90 %.**

<div class="pb"></div>

## Énigme 7 — *Sub rosa* : la nouvelle garde

**Signe : ♎ Balance — enluminure 6** (tente rouge, cerf, balance entre deux juments).

<div style="display:flex; gap:10pt; align-items:flex-start; page-break-inside:avoid;">
<img src="images/textes/indice_07_texte_sub_rosa.jpg" alt="Texte 7" style="width:46%; height:auto; margin:0;">
<blockquote style="flex:1; margin:0; font-size:9.5pt;">
<p style="margin:0;">Bayeux Evad.Ecfv</p><p style="margin:4pt 0 0;">Parti au combat, et blessé d'un coup de lance, le roi la récupéra, non sans l'avoir essuyée, et l'offrit à sa dame après le combat. « Vous êtes blessé mon roi ? » Mais non, le trait qui l'a percé, goutte de sang n'avait versé. Depuis le lieu très saint, suis la déroute devant le Conquérant, et trace la nouvelle garde. Elle s'achève à l'Orient, à travers les bois qui mènent à la cité de l'Autre Monde.</p>
</blockquote>
</div>

![Enluminure 6](images/enluminures/enluminure_06_r3_droite_tente_cerf_balance.jpg)

**Pour situer.** La **tapisserie de Bayeux** est une broderie du XIe siècle qui raconte la conquête de l'Angleterre ; une scène montre Guillaume poursuivant le duc **Conan II de Bretagne**, qui fuit de Dol vers **Rennes**. *Sub rosa* signifie « en secret ». **Brocéliande**, la forêt de Merlin, est identifiée à la forêt de Paimpont, près de Rennes ; l'**Autre Monde** est, chez les Celtes, le royaume des fées et des morts.

**La clé.** « Evad.Ecfv » sont les initiales de la légende latine de la scène, *Et venerunt ad Dol, et Conan fuga vertit* (« et ils vinrent à Dol, et Conan prit la fuite ») ; la scène suivante porte le mot **REDNES**, Rennes. L'enluminure 6 reproduit la motte de Rennes telle que la tapisserie la dessine.

**Le résultat.** Depuis « le lieu très saint » (la Sainte-Chapelle), la droite vers Rennes, prolongée, traverse Brocéliande (Paimpont à 1 km, Tombeau de Merlin à 340,1 km) et finit à **Lorient** (« l'Orient »). C'est la garde de l'énigme 4 (cap 74,05° Mercator / 75,87° à Londres, longueur ~340 km) translatée de Londres à Paris de **341 km** (la distance des 4 C : `Londres → Sainte-Chapelle` = 341,6 km, `X4 → X7` sur la lame = 339,3 km, `Tintagel → Camors / Lorient` = 340,1 / 339,7 km). Ce pivotement préalable en E4 déjoue le piège principal de *Sub rosa* (FAQ 8) : sans E4, un joueur cherchant une parallèle à la première garde d'E1 (84,6°) viserait **Dol** (85,1°, nommé dans *Et venerunt ad Dol*). Voir la démonstration complète dans `04_rex_dei_gratia.md` et le rapport A54. L'énigme 9 croise cette nouvelle garde avec le royaume.

![Carte détail](images/carte_02_detail_manche_bretagne_paris.jpg)

*Carte 2 — Entre Cornouailles, Bretagne et Paris : chemin royal (vert), royaume (cyan), Tour de Londres → Battle → Sainte-Chapelle (pointillés bleus), nouvelle garde (violet), île de la Cité → Payns (brun), croisée → Chartres (rose).*

**Limites.** Le parallélisme est celui de l'écran (projection de Mercator) ; en géométrie stricte, l'écart est de 1,7°, et un accord aussi bon arrive par hasard dans 0,4 à 3 % des cas. L'auteur dit que c'est l'énigme qui envoie le plus souvent sur de fausses pistes ; le contrôle par l'énigme 9 (Chartres à 0,2 %) rassure.

**Confiance : 82 %** (ancrage à Rennes, et non à Dol, environ 88 %).

<div class="pb"></div>

## Énigme 8 — *Ultima cena* : Lincoln, Payns, et le premier nom d'Avalon

**Signe : ♏ Scorpion — enluminure 12** (tour à deux yeux, ciel rouge). Le lien zodiacal est faible ; l'association tient par la tour aux deux yeux.

<div style="display:flex; gap:10pt; align-items:flex-start; page-break-inside:avoid;">
<img src="images/textes/indice_08_texte_ultima_cena.jpg" alt="Texte 8" style="width:46%; height:auto; margin:0;">
<blockquote style="flex:1; margin:0; font-size:9.5pt;">
<p style="margin:0;">L'un d'eux l'avait trahi. À l'heure la plus grave, le roi convoqua les braves, mais deux manquaient à l'appel. Il leur demanda d'aller bâtir la plus haute tour jamais construite, et d'y accoler ses deux yeux. Ainsi, jamais plus, du nord au sud, de l'entrée du Styx aux grilles de Saint-Pierre, de cette frontière entre le ciel et la Terre, il ne se verrait trompé par l'un de ses frères.</p><p style="margin:4pt 0 0;">Compte les pétales de la fleur de Patmos, et l'an de grâce qui vit mourir le numéro 1. Multiplie-les au carré, car il y a deux monstres dans ton épopée, et depuis l'île sainte, en mesure de pèlerin, marche vers la Jérusalem terrestre. Tu trouveras l'humble serviteur du Graal.</p>
</blockquote>
</div>

![Enluminure 12](images/enluminures/enluminure_12_r6_droite_tour_yeux_tombe_saint.jpg)

**Pour situer.** *Ultima cena* : la Cène, où le Christ annonce la trahison de Judas. **Patmos** est l'île où saint Jean écrivit l'Apocalypse, qui compte deux bêtes (celle de la mer et celle de la terre) et fait de 666 le nombre de la Bête. **Hugues de Payns** (vers 1070-1136) fonde vers 1120 les « pauvres chevaliers du Christ », futurs **Templiers**. **Saint Hugues de Lincoln**, dit **Hugues d'Avalon** (vers 1140-1200), naît au château d'Avalon, à Saint-Maximin (Isère) ; chartreux, il devient évêque de Lincoln en 1186 et y reconstruit la cathédrale.

**La clé.** Il faut identifier « une chose dans l'énigme et une chose dans l'enluminure, et en les concaténant, on obtient quelque chose de très précieux » (FAQ07-019).

![Énigme 8 : de Lincoln et Payns à Hugues d'Avalon](images/schema_e8_hugues_avalon.png)

*Photo de la rose : Thomon, Wikimedia Commons, CC BY-SA 4.0.*

- **L'image donne Lincoln.** « La plus haute tour jamais construite » est la tour de la **cathédrale de Lincoln**, plus haut édifice du monde de 1311 à 1548 ; elle « existe encore, mais pas en entier » (FAQ07-016). « Ses deux yeux » sont ses rosaces, le *Dean's Eye* au nord et le *Bishop's Eye* au sud, qu'une vie de saint Hugues associe au diable et au Saint-Esprit : « de l'entrée du Styx aux grilles de Saint-Pierre ». L'enluminure peint la tour en chantier, un œil rouge reptilien et un œil vert humain.
- **Le texte donne deux nombres.** La « fleur de Patmos » est la rose de l'Apocalypse de la **Sainte-Chapelle** (FAQ04-009) : 6 grands pétales autour du centre, puis 12 autour d'eux, les « deux tours de pétales » de l'indice vidéo, soit **18**. « Le numéro 1 » est **Tibère**, nommé en tête de Luc 3,1, verset auquel conduit l'indice vidéo (« l'un des deux absents » est Luc, « les chiffres bien classés » une référence chapitre-verset) ; « numéro un colle tout à fait » (FAQ06-154). Tibère meurt en **37**. Les livres chiffrés de la planche (I, II, III, VI), lus comme des chapitres de Luc, vont dans le même sens (rapport A24).
- **Le calcul donne Payns.** 18 × 37 = 666 ; « au carré, car il y a deux monstres » : 443 556 ; « en mesure de pèlerin » : le pied romain (0,2957 m, cinq au pas), soit **131,2 km**. Depuis l'île de la Cité, vers Jérusalem (cap 112°), on arrive à 48.3918 N, 3.9891 E, en limite de **Payns** (Aube), à 1,4 km du musée Hugues-de-Payns. « L'humble serviteur du Graal » est Hugues de Payns : dans le *Parzival* de Wolfram, des templiers gardent le Graal.
- **La concaténation donne Avalon.** **Hugues** (le texte) + **Lincoln** (l'image) = saint Hugues de Lincoln, c'est-à-dire **Hugues d'Avalon**. Le prénom ne dépend pas de la précision du calcul : le fondateur des « pauvres chevaliers » s'appelle Hugues même si le point tombe un peu à côté.

**Le résultat.** Saint Hugues d'Avalon, né dans le donjon sur lequel les Chartreux ont relevé la tour actuelle en 1895. C'est le premier des trois chemins vers Avalon (partie III), indépendant de l'énigme 11.

**Limites.** Le compte de 18 pétales se justifie surtout à rebours (12 ou 36 se défendent), et Tibère n'est « numéro 1 » que dans Luc 3,1. L'écart latéral du point d'arrivée (1,0 %) est à la limite du seuil que l'auteur juge « très mauvais signe » (FAQ02-277). Compté en coudées, 666² tombe à 1 km de Clairvaux, mieux ajusté ; Clairvaux est écarté parce qu'il est déjà l'un des 4 C et que l'énigme demande un lieu nouveau (FAQ03-036). Détail et tests : dossier `08_ultima_cena.md`.

**Confiance : Lincoln 90 % ; Hugues d'Avalon 95 % comme fait historique ; calcul 666 → Payns 40 %.**

<div class="pb"></div>

## Énigme 9 — *Noli me tangere* : le narrateur, la honte et la gloire, le cinquième C

**Signe : ♐ Sagittaire — enluminure 8** (géant à trois têtes, archer, planète Jupiter).

<div style="display:flex; gap:10pt; align-items:flex-start; page-break-inside:avoid;">
<img src="images/textes/indice_09_texte_noli_me_tangere.jpg" alt="Texte 9" style="width:46%; height:auto; margin:0;">
<blockquote style="flex:1; margin:0; font-size:9.5pt;">
<p style="margin:0;">Il combattit vaillamment jusqu'à ce que l'adversaire lui porte un coup mortel. « Adieu mes frères. N'abandonnez pas la quête. Souvenez-vous toujours, dans les moments de doute, de vous tourner vers le ciel. » Je jurai de garder l'objet tant convoité, et me retirai. Un millénaire a passé, et tout ce dont je me souviens, c'est le prix de la trahison, et sa couleur. Pour en conjurer le sort, je transformerai ce jour de honte en jour de gloire. D'ici là, j'arrivai à la croisée des chemins, entre la garde et le royaume, et parcourus la même distance des 4 C, vers l'Est, jusqu'à l'avant-dernier C.</p>
</blockquote>
</div>

![Enluminure 8](images/enluminures/enluminure_08_r4_droite_geant_trois_tetes_jupiter.jpg)

**Pour situer.** *Noli me tangere* (« ne me touche pas ») : parole du Christ ressuscité à Marie-Madeleine. Le roi Arthur meurt à la bataille de **Camlann**, trahi par **Mordred**. **Pierre Terrail de Bayard** (vers 1476-1524), né au château Bayard à Pontcharra (Isère), à un kilomètre de la tour d'Avalon, est « le chevalier sans peur et sans reproche » ; il est mortellement blessé le 30 avril 1524 face à l'armée où sert le **connétable de Bourbon**, grand seigneur français passé à l'ennemi en 1523. **Judas** livra le Christ pour trente deniers ; l'art médiéval l'habille de jaune.

**La clé.** Le texte est écrit à la première personne : il faut identifier ce « je », puis suivre son chemin.

![Énigme 9 : le narrateur et le raccourci vers Avalon](images/schema_e9_narrateur.png)

- **Le narrateur est Bayard.** « Un millénaire a passé » depuis la mort du roi (Camlann, vers 540) : le narrateur écrit vers 1500-1550, après l'imprimerie (FAQ06-241) et avant la chute de la flèche de Lincoln en 1548 (énigme 8). Il se souvient d'une trahison et veut changer « ce jour de honte en jour de gloire ». L'auteur a laissé passer une quarantaine de traits sur lui (rapport A32) : un personnage réel « de premier ordre » à la vie romancée, enseigné à l'école, avec des rues et une statue ; au moins un enfant ; « pur », mais ni saint ni béatifié ; mort pour sa cause après des actes lâches ; peut-être « le dernier chevalier » (FAQ07-222). Bayard les remplit tous : « sans reproche », surnommé « le dernier chevalier », tué d'un tir d'arquebuse dans le dos face au traître Bourbon, romancé dès 1527 par le *Loyal Serviteur*, statufié à Grenoble, Pontcharra et Mézières, père d'une fille. Dix-huit autres candidats butent chacun sur au moins un trait.
- **La trahison et sa couleur** sont les trente deniers et le jaune de Judas, vêtu de jaune sur l'enluminure 8. Le jour de honte est le Vendredi saint, lu aussi comme Camlann et comme la trahison de Bourbon ; le jour de gloire est une date de Bayard (Mézières en 1521, ou sa mort en 1524).
- **Le chemin mène à Chartres.** La garde (énigme 7) et le royaume (énigme 5) se croisent en forêt de **Camors** (Morbihan). De là, les 341 km des 4 C, reparcourus vers l'est, tombent sur la cathédrale de **Chartres** (340,3 km, −0,2 %), cinquième C. La lettrine en labyrinthe et la nappe de l'énigme 10 désignent aussi Chartres ; Chambord, à la même distance (−0,6 %), n'a aucun de ces appuis.

![La croisée des chemins et le cinquième C](images/carte_e9_croisee_chartres.jpg)

**Le résultat.** **Chartres** (48.4478 N, 1.4875 E), qui permet de lire la nappe de l'énigme 10 ; le narrateur **Bayard**, dont la maison natale est le « lieu du dernier chevalier » de l'énigme 11 ; et un raccourci vers la fin, que l'auteur appelle « un pas de géant » (FAQ07-069) : le nom d'Avalon, où les fées emmènent le roi trahi, et la maison de Bayard tombent au même endroit. C'est le **deuxième chemin vers Avalon** (partie III).

**Limites.** Aucun texte ne relie Bayard à un roman arthurien précis (FAQ04-116), et la FAQ 8 laisse entendre que le « dernier chevalier » et le narrateur pourraient être deux personnes. Bayard est identifié sans utiliser sa naissance près d'Avalon, sinon le raccourci tournerait en rond. Le vitrail du Zodiaque de Chartres est assez célèbre pour avoir été choisi indépendamment de l'énigme 9. Détail : dossier `09_noli_me_tangere.md`, rapports A14 et A32.

**Confiance : Bayard 65 %, Chartres 75 % (Chambord 10 %), Camors 60 %.**

<div class="pb"></div>

## Énigme 10 — *Omnia vincit amor* : l'Écosse et une distance

**Signe : ♑ Capricorne — enluminure 5** (table à nappe ornée, bannière, joueur de cornemuse). Le lien zodiacal est faible ; l'association tient par la nappe et la barque.

<div style="display:flex; gap:10pt; align-items:flex-start; page-break-inside:avoid;">
<img src="images/textes/indice_10_texte_omnia_vincit_amor.jpg" alt="Texte 10" style="width:46%; height:auto; margin:0;">
<blockquote style="flex:1; margin:0; font-size:9.5pt;">
<p style="margin:0;">Le roi allait rejoindre en barque le château de la gardienne de lumière. Ils avaient tournoyé tous deux, tels des papillons de nuit, l'une autour de l'Amour, l'autre autour de Rome, deux flammes aussi brûlantes, jusqu'à se consumer par le feu, et revenir à la Terre. Rome et Amour. Nomme-les. Respecte la règle à la lettre, et prononce le nom de la Terre du 10ème père. (_) Prononce enfin le nom de Dieu. Garde ses trois premières lettres. (___) Sur l'île au sud, elles entouraient le roi, parmi ses fiers aïeux. Compte-les, et mesure la distance qui les sépare de la gardienne.</p>
</blockquote>
</div>

![Enluminure 5](images/enluminures/enluminure_05_r3_gauche_table_blasons_musicien.jpg)

**Pour situer.** *Omnia vincit amor* (« l'amour triomphe de tout ») est un vers de Virgile ; **ROMA** lu à l'envers donne **AMOR**. La **Règle du Temple**, adoptée au concile de Troyes en 1129, numérote les pères présents. **Eilean Donan** est un château des Highlands sur un îlot, jadis accessible seulement en barque. **Machrie Moor** est un ensemble de six cercles de pierres néolithiques sur l'île d'**Arran**, au sud.

**La clé.**

- **La nappe donne SCOTLAND.** La nappe bleue de l'enluminure copie le **vitrail du Zodiaque de Chartres** (baie 28a), que l'énigme 9 vient de désigner, avec ses colonnes couchées : une rangée de mois, une rangée de signes, des quadrilobes entre elles. Huit médaillons ont été remplacés. Des sabliers prennent la place d'**A**vril, d'**O**ctobre, de **N**ovembre et de **D**écembre ; des étoiles celle du **T**aureau, du **C**ancer, du **L**ion et du **S**agittaire. Les huit initiales forment l'anagramme exacte de **SCOTLAND**, la « réponse intermédiaire » de la nappe (FAQ07-213).

![La nappe de l'enluminure 5, annotée](images/enluminure_05_nappe_annotee.jpg)

![Le vitrail du Zodiaque de Chartres, annoté](images/vitrail_chartres_zodiaque_annote.jpg)

*En haut, la nappe : sabliers cerclés de rouge, étoiles cerclées de jaune. En bas, le vitrail couché vers la droite : les mêmes cercles marquent les mois et les signes que les intrus remplacent, lus sur les inscriptions latines. Photo du vitrail : Michelet-密是力, Wikimedia Commons, domaine public.*

- **La bannière donne le château.** FAC ET SPERA (« agis et espère ») est la devise du clan Matheson, fondateur d'**Eilean Donan** : « le château de la gardienne de lumière ».
- **Les lettres donnent les cercles.** **ROMAMOR** (« Rome et Amour, nomme-les ») + **C** (Châlons, « la Terre du 10e père » dans la Règle du Temple en français) + **IEH** (les trois premières lettres d'*Iehova*) : ces onze lettres forment l'anagramme exacte de **MACHRIE MOOR**, la seule de ce type parmi 93 554 noms de lieux britanniques et irlandais.

**Le résultat.** Les cercles de Machrie Moor « entourent le roi » sur « l'île au sud ». Eilean Donan → Machrie Moor : **193,1 km**, la « même distance » de l'énigme 11 ; multipliée par π, elle tombe sur le château Bayard à 0,02 % près.

**Le « compte-les ».** L'auteur annonce deux résultats différents : compter, puis mesurer (FAQ07-147). Le compte est « un résultat intermédiaire » qui « va vous servir plus tard » (FAQ07-064, 07-151), « autrement » que la distance (FAQ 8). Ce sont les pierres des six cercles de Machrie Moor, données par les notices en ligne (« vous trouverez toutes les informations dans vos recherches en ligne », FAQ05-021) : **11** (cercle 1), **8** (cercle 2), **9** (cercle 3), **4** (cercle 4), **23** (cercle 5, le siège de Fingal, 8 + 15) et **10** (cercle 11). Leur total, **65**, donne l'angle de l'énigme 11, à travers la carte de Machrie Moor peinte sur l'enluminure 11 (rapport A65).

**Limites.** Castle Stalker, autre château écossais sur un îlot, reste possible (environ 20 %). ROMAMOR a été trouvé en partant de la réponse, et le texte latin de la Règle donne M (Meaux) au lieu de C, avec lequel rien ne fonctionne (environ 20 %). Pour le compte, le cercle 2 avait « sept ou huit » dalles : parmi les manières naturelles de compter, une sur neuf environ tombe sur 65. Détail : dossier `10_omnia_vincit_amor.md`.

**Confiance : 80 % ; usage du « compte-les » 60 %.**

<div class="pb"></div>

## Énigme 11 — *Consummatum est* : l'ultime traversée vers Avalon

**Signe : ♒ Verseau — enluminure 11** (ermite, chemin de pierres en croix, cascade, dragon blanc à trois têtes). Le lien zodiacal est faible ; l'association tient par les trois croix du Golgotha (*Consummatum est*).

<div style="display:flex; gap:10pt; align-items:flex-start; page-break-inside:avoid;">
<img src="images/textes/indice_11_texte_consummatum_est.jpg" alt="Texte 11" style="width:46%; height:auto; margin:0;">
<blockquote style="flex:1; margin:0; font-size:9.5pt;">
<p style="margin:0;">La Table Ronde n'est plus. Il est temps de suivre l'angle du dernier chevalier, et de jeter l'ancre, depuis Montsalvage, en laissant le palais s'éloigner à l'horizon. Monte à bord de la barque, parcours la même distance, 1F fois très parfaitement, et prépare l'obole pour ton ultime traversée.</p>
</blockquote>
</div>

![Enluminure 11](images/enluminures/enluminure_11_r6_gauche_dragon_blanc_pierres_mage.jpg)

**Pour situer.** *Consummatum est* (« tout est accompli ») : dernière parole du Christ en croix. **Montsalvage** est le château du Graal dans le *Parzival* de Wolfram von Eschenbach (vers 1210). **Saint-Palais** (Pyrénées-Atlantiques) fut la capitale de la Basse-Navarre, dont les armes sont des chaînes d'or sur fond rouge, une émeraude au centre. L'**obole** paie Charon, le passeur des morts : l'« ultime traversée » est le passage vers l'au-delà, comme celui d'Arthur vers Avalon.

**La clé.**

![Énigme 11 : le calcul de l'ultime traversée](images/schema_e11_calcul.png)

- **Montsalvage est Saint-Palais**, « le palais » qu'on laisse « s'éloigner à l'horizon ». L'indice de la FAQ 8 (« Montsalvage, l'ancienne capitale : son écu se dresse à dextre du cheval ») renvoie au frontispice, le bandeau doré de la planche des enluminures : un cheval noir à la chaîne d'or, un écu rouge vide et un lion qui tient une boule verte recomposent les armes de Navarre. Les 39 maillons d'or dispersés sur la planche sont la même chaîne, et la lame de l'énigme 1 passe à 0,2 km de la ville.

![Le frontispice : cheval noir, écu rouge, lion](images/frontispice_navarre.jpg)

- **« 1F fois très parfaitement » veut dire « π fois ».** Le symbole se lit en numération grecque, ιϜʹ = 16, et la 16e lettre de l'alphabet grec est π, rappel de la table « parfaitement ronde, à la décimale près » de l'énigme 5. 193,1 km × π = **606,7 km**.
- **L'angle se lit sur l'enluminure 11.** L'enluminure contient plusieurs cryptos distincts (FAQ07-190, 07-035) : la croix de pierres aux quatre R, quatre pierres à enseignes de cartes (♥ D, ♣ C, ♦, ♠) et quatre pierres chiffrées (3, 5, 1, ?), ces deux dernières séries étant « deux cryptos différentes » (FAQ 8). La croix découpe l'image en quatre quadrants, chacun avec une enseigne et un chiffre (FAQ07-127). L'auteur décrit le mécanisme : une aide pour « confirmer que vous êtes dans la bonne zone de l'angle », puis « repréciser au sein de cette zone quel est le bon rayon » (FAQ07-086).
  - *La zone* : le quadrant nord-est, 0° à 90°, où se trouvent ♣ C et le « ? ». Le « ? » vaut 11, et le 11 de trèfle est le valet, ou chevalier, de trèfle : Lancelot, qui siège dans le quart nord-est de la Table de Winchester. « N'oubliez pas l'épée » (FAQ05-101) : le pommeau de l'épée réelle porte la rose N, E, S, O, et son octogone place une arête entre le nord-est et l'est vers 64 à 67°.
  - *Le rayon* : les chiffres 1, 3, 5 et « ? » sont les numéros de quatre cercles de Machrie Moor, disposés comme sur le plan du site (« carte rudimentaire », FAQ 8). Ils sont « à corriger, à compléter, à agréger » (FAQ06-150) : on remplace chaque numéro par le nombre de pierres du cercle (11, 9, 23, 10), on complète avec les deux cercles centraux absents du dessin (8 et 4), et l'on additionne : 11 + 8 + 9 + 4 + 23 + 10 = **65°**. L'auteur dit que les quatre chiffres « ne se suffisent pas à eux-mêmes » et laisse « compter par vous-même » (FAQ06-100, 07-294).

![Enluminure 11 : les quatre quadrants, la zone et le rayon de l'angle](images/a65_enluminure11_quadrants.png)

- **Le dernier chevalier confirme l'angle.** Depuis Saint-Palais, au cap 65°, la droite passe à 606,6 km du départ (azimut 64,995°, écart 0,02 % avec 193,1 × π) au **château Bayard**, maison natale du narrateur, puis atteint 1,1 km plus loin la tour d'Avalon. L'auteur précise l'ordre des choses : on arrive « au lieu qui a été découvert grâce au dernier chevalier », et le dernier chevalier, « par son emplacement », est bien « un confirmateur de la méthode de décryptage de l'angle » (FAQ 8). L'angle est donc décrypté d'abord, et Bayard le confirme ensuite. Le dernier chevalier lui-même est « un mythe » (FAQ07-222), sans doute Ogier le Danois, valet de pique, emmené à Avalon par la fée Morgane.

![L'ultime traversée](images/carte_e11_ultime_traversee.jpg)

*Carte E11 — L'ultime traversée, de Saint-Palais à la tour d'Avalon (encart). En rouge pointillé, la lame de l'épée de l'énigme 1, qui passe à 0,2 km de Saint-Palais.*

**Le résultat.** La **tour d'Avalon**, « chemin de rempart » de l'énigme 12. En chemin, la traversée passe à 0,3 km de la Grande-Chartreuse, sixième et dernier C, où Hugues d'Avalon fut moine. Sa longueur (606,7 km) est aussi, à 0,3 % près, celle de la garde de l'énigme 1 (604,9 km) : la troisième garde « revient » sur l'épée restée en place, ce qui est une lecture possible de « Tombée par trois fois, elle était revenue là où elle n'avait jamais cessé d'être » (énigme 12).

**Limites.**

- **Le comptage de l'angle dépend des conventions.** Selon qu'on compte les pierres d'origine, les pierres debout ou les seuls cercles peints, on obtient neuf sommes naturelles (20 à 65) ; l'une d'elles tombe sur 65 par hasard dans 13 à 15 % des cas. Ce qui rend la lecture probante, c'est qu'elle explique à la fois le « compte-les », les quatre chiffres qui « ne se suffisent pas », et les trois verbes « corriger, compléter, agréger » (rapport A65).
- **« À dextre » ne colle pas.** Sur le frontispice, l'écu est à la gauche propre du cheval (à senestre) ; seule la lecture « à droite sur l'image » fonctionne. Trois résolutions menées sans connaître l'arrivée ont lu Montsalvage comme **Winchester**, dont l'écu est vraiment à la dextre du cheval blanc de l'enluminure 10, mais depuis Winchester aucun multiplicateur ne mène à un rempart crédible. Saint-Palais vient du dépôt communautaire guuigs.
- **ιϜʹ = π** a été trouvé après coup ; une coïncidence de ce genre arrive environ 4 fois sur 100.
- **Pistes écartées** : le lever du soleil du 30 avril 1524 à Saint-Palais (65° à 0,5° près, mais contraire à la FAQ 8) ; Avallon (Yonne), visé par le siège de Lancelot à la Table ronde, mais sans terrain compatible avec l'énigme 12 (rapport A41).

Détail : dossier `11_consummatum_est.md`, rapports A16, A36 à A48, A58 et A65.

**Confiance : Saint-Palais 50 %, π 80 %, angle de 65° 55 % ; arrivée à Avalon par cette énigme 75 %.**

<div class="pb"></div>

# Partie III — Pourquoi la tour d'Avalon

Aucune énigme seule ne prouve la tour d'Avalon. Ce qui la rend crédible, c'est qu'on y arrive par trois chemins différents.

![Trois chemins vers la tour d'Avalon](images/schema_trois_chemins_avalon.png)

1. **Par un nom et une vie parcourue à rebours (énigmes 4, 8 et 11).** Hugues (de Payns) + Lincoln = saint Hugues d'Avalon, né dans ce donjon. En fait, la chasse remonte à l'envers toute sa trajectoire historique : sacré évêque à **Westminster** (énigme 4), bâtisseur de la cathédrale et du palais épiscopal de **Lincoln** (énigme 8), visiteur de **Cluny** et **Chartres** (énigmes 6 et 9), moine de la **Grande-Chartreuse** (6e C, énigme 11) et né à la **tour d'Avalon** (`04_rex_dei_gratia.md`). Ne dépend ni du calcul 666 ni de l'énigme 11.
2. **Par l'histoire (énigmes 9 et 12).** Le jour de honte est la trahison ; le roi trahi « rejoint les fées » à Avalon et « laisse son épée aux portes d'Avalon » (texte de l'énigme 12) ; le narrateur Bayard est né à 1,15 km. L'auteur dit que ce raccourci « évite d'autres étapes plus longues ».
3. **Par la géométrie (énigme 11).** Saint-Palais, 193,1 km × π, cap 65° : le château Bayard à la bonne distance à 0,02 % près (606,6 km pour 606,7), puis la tour 1,1 km plus loin le long de cette droite. L'angle est décrypté sur l'enluminure 11 (pierres de Machrie Moor), et le château Bayard le confirme.

D'autres indices vont dans le même sens. Le nom même : Avalon vient d'un mot celte qui signifie « la pommeraie », comme l'île des pommes de la légende ; le préambule du parchemin invite à « croquer la pomme au bord de l'eau », et l'enluminure 9 montre un arbre aux pommes d'or. L'enceinte de 1266 avait réellement deux portes, Rachestia et Dreytaz (Jagodzinski, 2016) : « les portes d'Avalon » existent à la lettre. Ogier, emmené à Avalon par Morgane, est un candidat au « dernier chevalier ». « Dieu sut se montrer favorable », première phrase de l'énigme 12, est selon l'auteur un « confirmateur crucial » de la zone, laissé exprès en français dans la version anglaise (FAQ07-088). L'auteur ajoute qu'il n'est « pas obligatoire » d'avoir trouvé Montsalvage pour trouver le coffre (FAQ 8), ce qui laisse leur poids aux chemins 1 et 2 si l'énigme 11 est fausse. Enfin, il a dit en juin 2026 que plus de vingt joueurs avaient trouvé « le rempart » et que les trois équipes de tête avaient, « dans au moins une de leurs résolutions », un point à moins de 150 m du coffre, sans que personne ait le « pile-poil ».

**Les limites.** Ces trois chemins sont moins indépendants qu'ils n'en ont l'air. « Aux portes d'Avalon » est une formule qu'on attendrait dans n'importe quel récit arthurien, qu'un lieu nommé Avalon existe ou non. Le chemin 2 dépend de l'identification du narrateur (65 %). « Hugues + Lincoln » est une concaténation trouvée après coup. L'angle du chemin 3 repose sur un comptage de pierres qui tomberait sur 65 par hasard dans 13 à 15 % des cas. Et rien ne dit que le rempart des vingt joueurs est le nôtre. C'est pourquoi nous donnons la zone à 75 %, pas davantage.

Les deux solutions de repli, Winchester → Urquhart (si Montsalvage est Winchester) et Avallon dans l'Yonne (par homonymie), ne bénéficient d'aucune de ces convergences.

<div class="pb"></div>

# Partie IV — De la tour au coffre : l'énigme 12

## IV.1 Le texte, l'enluminure 9 et les deux temps de la fin

**Signe : ♓ Poissons — enluminure 9** (soldat romain, grande roche fendue, coupe rayonnante, deux poissons dans un bassin, lac aux deux cygnes au pied d'une tour sur sa motte, pommier d'or et six symboles dans le ciel).

<div style="display:flex; gap:10pt; align-items:flex-start; page-break-inside:avoid;">
<img src="images/textes/indice_12_texte_ad_vitam_aeternam.jpg" alt="Texte 12" style="width:46%; height:auto; margin:0;">
<blockquote style="flex:1; margin:0; font-size:9.5pt;">
<p style="margin:0;">Dieu sut se montrer favorable ; dix stades romains séparaient les troisième et onzième. Le roi avait rejoint les fées, et laissé son épée aux portes d'Avalon. L'épée, évidemment. L'épée, depuis toujours ! Là était la dernière clé de la quête du Graal. Tombée par trois fois, elle était revenue là où elle n'avait jamais cessé d'être. Tout commence et tout s'achève. J'entends le chant retentir. J'ai fait une dernière veille au chemin de rempart, et l'endroit m'est apparu au matin, illuminé par l'astre glorieux qui magnifiait le ruisseau. Dans la clairière, à la jonction des chemins, j'ai suivi à senestre les eaux enchantées jusqu'à la grande roche, puis fis dix pas au nord, autant à l'est. Arrivé à la souche-majesté, je fis huit derniers pas, et ma boussole suivait le jour dernier. Là, tu trouveras la coupe du charpentier.</p>
</blockquote>
</div>

![Enluminure 9](images/enluminures/enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg)

**Pour situer.** *Ad vitam aeternam* : « pour la vie éternelle ». La **« coupe du charpentier »** est le Graal, la coupe du Christ, fils de Joseph le charpentier : c'est le trésor (FAQ07-005). **Senestre** veut dire « gauche ». Le **stade romain** vaut environ 185 m : dix stades font **1 850 m** à 1 % près (FAQ05-172). La **« veille »** est un tour de garde de nuit ; le narrateur a veillé sur le rempart jusqu'au matin. **« Tombée par trois fois »** rappelle la mort d'Arthur dans les romans : le roi ordonne à son dernier compagnon (Girflet dans la *Mort le roi Artu*, vers 1230 ; Bédivère chez Malory, 1485) de jeter Excalibur dans un lac ; le chevalier n'obéit qu'à la troisième fois, et une main sort de l'eau pour reprendre l'épée, qui retourne ainsi à la Dame du Lac. Dans la mécanique de la chasse, la phrase décrit aussi l'**aller-retour de la garde le long de la lame fixe d'E1**, rythmé par les signes cardinaux du zodiaque : partie du bas de la lame aux Pyrénées en **E1** (♈ Bélier, équinoxe de printemps, à 376 km de Valence), la garde monte tout au nord en Angleterre lors du sacre d'**E4** (♋ Cancer, solstice d'été, à 1 302 km), redescend de 340 km en France en **E7** (♎ Balance, équinoxe d'automne, à 962 km), puis « revient » à sa base pyrénéenne en **E11** à Saint-Palais (432 km de Valence) avec sa longueur initiale de 606,7 km pour pointer vers Avalon (`04_rex_dei_gratia.md`, rapports A55 et A56).

**Les phrases d'ouverture du texte et leur rôle.**

| Phrase | Lecture retenue | État |
|---|---|---|
| « Dieu sut se montrer favorable » | Confirmateur crucial de la zone, laissé volontairement en français dans la version anglaise (FAQ04-182, 07-088, 07-218) : sens étymologique du prénom **Jean** (*Yohanan*, « Dieu a fait grâce »), en écho aux six titres tirés de l'Évangile de Jean et au prieuré Saint-Jean-Baptiste d'Avalon au pied de la motte (A9, A34) ; renvoie aussi au maître généreux de la parabole des ouvriers de la vigne (Matthieu 20 : embauche aux 3e et 11e heures) et au trigone de 120°, l'aspect « favorable » de l'astrologie (A28) | confirmateur de zone |
| « L'épée, évidemment. L'épée, depuis toujours ! Là était la dernière clé » | Donne une « dernière intuition » (FAQ 8), sans qu'il faille retracer une épée sur la carte : la troisième garde (l'ultime traversée) mène au rempart d'Avalon, et le pommeau gravé N, E, S, O de l'épée réelle fournit la boussole finale (rapports A55 et A60) | § IV.3 et IV.5 |
| « Tout commence et tout s'achève. J'entends le chant retentir. » | Le cycle du zodiaque, du Bélier (énigme 1, *In principio*) aux Poissons (énigme 12), qui se referme sur l'équinoxe (A28), et la liturgie de la **Vigile pascale** (la « dernière veille » de nuit où retentit le chant de l'*Exultet* annonçant l'astre du matin, rapport A64) | cadrage calendaire |
| « Les eaux enchantées » | Le ruisseau (FAQ03-152), « merveilleuses » (FAQ05-025), à voir sur place (FAQ06-060) ; elles coulent jusqu'à la grande roche **et continuent au-delà** (FAQ03-082) | § IV.4 |

**Les deux plans d'eau de l'enluminure 9 : le lac aux deux cygnes et le vivier aux deux poissons.**
L'auteur précise que l'enluminure 9 n'a « pas un positionnement topographique parfait », mais qu'il faut s'intéresser « au contour de ces eaux » (FAQ07-052) : qui identifie correctement le bassin sur une carte « n'est pas proche du pile-poil, mais s'est grandement rapproché de la résolution de la chasse » (FAQ03-308). Quant à l'étang aux deux poissons, il est « très important pour cette énigme », à la fois à l'origine ou à la confirmation d'un décryptage (FAQ 8). L'image comprime en effet **deux plans d'eau distincts** correspondant aux deux échelles de l'énigme (rapport A66) :

1. **Au second plan, au pied même de la motte portant la tour carrée et son pan de rempart (`la Tour d'Avalon`)**, s'étend un **plan d'eau très allongé (allongement 3,05 en perspective)** où nagent **deux cygnes** : c'est **l'Étang d'Avalon (`Le Vivier`, allongement réel 3,73, 225 × 66 m)**, situé à 170 m au sud-est de la tour, exactement entre la tour et le vallon du Rebouchet. L'identifier sur la carte valide la zone finale d'Avalon tout en restant à environ 1 km du coffre (« pas proche du pile-poil »).
2. **Au premier plan, au pied de la grande roche fendue** d'où tombe le ruisseau (*les eaux enchantées*), se trouve le **bassin où sautent deux poissons**, devant lequel rayonne la coupe du Graal et à gauche duquel le soldat romain sans ailes (Mars / saint Martin devant le miracle de l'arbre abattu, FAQ04-070, 04-175) désigne du doigt un tronc coupé (la souche-majesté). Ce bassin remplit une double fonction :
    - **Comme confirmateur de la zone :** un bassin où l'on garde des poissons vivants s'appelle en français **un vivier** — or l'étang d'Avalon est l'ancien vivier seigneurial creusé en 1261, et la parcelle communale qui le borde (`B 1969`) porte sur le cadastre le nom de lieu-dit **« Le Chêne, la Roche et le Vivier »**, réunissant dans un seul toponyme l'arbre, la roche et le bassin à poissons peints sur l'enluminure ! De plus, le contour complet du bassin peint épouse à `IoU = 0,86` celui de la commune de **Saint-Maximin** ;
    - **Comme origine d'un décryptage :** les **deux poissons** sont le signe des **Poissons (`♓`, 12e et dernier signe du zodiaque)**, qui associe l'enluminure 9 à l'énigme 12 et donne, sans avoir à lever la tête vers le ciel (FAQ 8), la clé du **« jour dernier »** (§ IV.5 : la fin des Poissons = début du Bélier = l'équinoxe de printemps → **plein est, 90°**).

![Enluminure 9 : la Tour d'Avalon sur sa motte et les deux plans d'eau](images/a66_enluminure9_plans_eau.png)

L'énigme s'exécute alors en deux temps et cinq repères emboîtés :

| Étape | Repère | Distance au repère précédent | Comment on le trouve | Confiance |
|---|---|---|---|---|
| 1 | **Le chemin de rempart** | — | arrivée de l'énigme 11 : la **Tour d'Avalon** (`45.4291 N, 6.0308 E`) | 75 % |
| 2 | **La clairière** (« à la jonction des chemins ») | ~ 1 km | les « troisième et onzième » à 10 stades (`1 850 m`), vue du rempart au matin et visible du ciel (FAQ07-078) : **`K1` (`45.42337 N, 6.04166 E`)** | 60 % si le vallon est juste (38 % absolu) |
| 3 | **La grande roche** | ~ 150 à 290 m | en suivant le ruisseau depuis `K1` : **ressaut aval `M2`** (`45.42496 N, 6.04075 E`, « à senestre » face à l'eau) ou **ressaut amont `M4`** (`45.42288 N, 6.04469 E`, avec souche LiDAR) | repérées au LiDAR HD |
| 4 | **La souche-majesté** | ~ 10 m | 10 pas au nord, 10 pas à l'est de la roche (5e symbole du ciel : *l'ancre*, « avant-dernière étape », FAQ06-181) | détectée au LiDAR à `M4` (`1,4 × 1,0 m`) |
| 5 | **Le coffre** | ~ 6 m | « traverser l'arbre » (se placer à l'est de la souche, FAQ03-027, 06-226) et faire 8 pas « suivant le jour dernier » (**plein est, 90°**) | ± 6 m une fois la roche vue |

## IV.2 Le point de départ : le chemin de rempart de la tour d'Avalon

La **tour d'Avalon** (`45.4291 N, 6.0308 E`) a été rebâtie en 1895 par les Chartreux sur la motte du donjon des seigneurs d'Avalon, où naquit saint Hugues d'Avalon. Une voie publique, la **Rue du Rempart** (`45.42977 N, 6.03118 E`), longe la motte à 80 m. C'est bien un « chemin d'un mur ou d'une tour » (FAQ 8), accessible toute l'année (FAQ06-020), sur lequel l'auteur est lui-même monté (FAQ05-155). Le château Bayard (`45.42341 N, 6.01857 E`) est à 1,15 km au sud-ouest.

**Un point précis.** Le chemin de rempart est « un point précis » (FAQ07-268), et « ce qui compte, c'est le point de départ » (FAQ07-078). Que l'on prenne le sommet de la motte au pied de la tour (`45.4291 N, 6.0308 E`) ou la Rue du Rempart (`45.42977 N, 6.03118 E`), la direction générale vers le ravin du Rebouchet reste comprise entre `126,8°` et `131,0°` et la distance à `K1` entre `1 061 m` et `1 084 m`.

![Zone finale](images/carte_03_zone_avalon.jpg)

*Carte 3 — Vue générale de la zone finale sur le plan IGN : la tour d'Avalon (étoile), la droite de l'énigme 11 passant par le château Bayard (trait noir), l'anneau de 1 068 m (cercle doré) et le vallon boisé du ruisseau de Rebouchet au sud-est.*

## IV.3 Du rempart à la clairière `K1` : les « troisième et onzième » à dix stades (1 850 m)

**Ce que l'auteur impose — et la fausse piste de l'azimut solaire.**
La clairière est une jonction de chemins, un seul lieu, restée une vraie clairière « de nos jours », sur des chemins que le narrateur aurait pu parcourir (FAQ05-165, 03-274, 06-197). Elle est dans le champ de vision depuis le chemin de rempart, « très proche », et « tout près » du coffre (FAQ05-155, 06-025, 05-051). Le coffre est éloigné de tout bâtiment, public ou privé (FAQ05-107).
Surtout, l'auteur a explicitement écarté l'idée de chercher la clairière par un azimut solaire au degré près :

- **FAQ07-132** : *« Quand vous parlez de direction donnée par l'astre glorieux, je ne comprends pas très bien ce que vous voulez dire. Quand on parle d'astre glorieux, on parle du ciel qui va vous guider, mais **je ne parlerai pas de direction en tant que telle**. »*
- **FAQ07-180** : ***« Ne soyez pas obnubilé par la direction de l'astre glorieux… Ce qui compte, c'est de vraiment identifier les troisième et onzième et de voir ce que vous en faites avec la distance [10 stades romains = 1 850 m], le point de départ qui vous est donné [le chemin de rempart]. Et je pense qu'à partir de ces éléments-là, vous y verrez beaucoup plus clair. »***

« L'endroit m'est apparu au matin, illuminé par l'astre glorieux qui magnifiait le ruisseau » signifie donc simplement que, depuis le rempart, **on regarde vers le levant (le versant sud-est éclairé au matin, où le soleil se lève dans l'axe du ravin du Rebouchet en hiver, rapport A50)**, tandis que **ce sont les « troisième et onzième » et les dix stades romains (`1 850 m`) qui fixent géométriquement la clairière** (FAQ07-133).

**Ce que sont les « troisième et onzième » dans le parchemin et sur l'enluminure 11.**
Six réponses des FAQ définissent leur nature :

1. Ils sont visibles sur les enluminures : *« Est-ce que la troisième et la onzième sont visibles sur les enluminures ? — **C'est l'une des clés de la dernière énigme, je ne pourrai pas vous répondre là-dessus** »* (FAQ05-093), et **l'enluminure 11 aide à en placer « une partie »** (FAQ07-239) ;
2. On peut dire **le** troisième et **le** onzième ou **la** troisième et **la** onzième, et *« il n'y a que deux étapes : une intermédiaire plus la destination finale »* (FAQ03-293) ;
3. *« Vous allez directement de la troisième à la onzième, mais en fait ça va vous amener à **passer par des étapes intermédiaires** »* (FAQ04-115) ;
4. *« Il faudra **marcher surtout sur l'une des deux** »* (FAQ06-247) ; pieds nus, *« **pas d'écharde sur la troisième, par contre, sur le onzième, oui, c'est possible** »* (FAQ07-068) ;
5. Un **treizième** existe mais *« ne vous mènerait pas au bon endroit »* (FAQ06-133), tandis que **huitième et seizième** auraient été incorrects (FAQ 8).

Or, sur le parchemin (qui compte **13 textes et 13 lettrines** avec le préambule `FAQ01-044` — d'où l'existence d'un 13e et l'absence de 16e) comme sur **l'enluminure 11** (`A65`), le couple **3 / 11** désigne la même dualité **pierre (où l'on marche sans écharde) / bois (où l'on peut se prendre une écharde)** :

- Dans les textes et le Chemin de Croix (14 stations, pas de 16e), la **3e** est *Ecce homo* (Jean 19,5 : Jésus sur le dallage de pierre du Lithostrotos / 3e station = 1re chute sur le pavé) et la **11e** est *Consummatum est* (Jean 19,30 : Jésus cloué sur le **bois** de la croix / 11e station = écharde !), tandis que la 13e station (la descente de croix) dépasse le Calvaire ;
- Sur **l'enluminure 11** (`FAQ05-093`, `FAQ07-239`), une fois le `?` remplacé par **`11`**, les deux rochers chiffrés du haut de l'image sont le **`3`** (en haut à gauche, posé **au pied du château à remparts sur sa colline** = le chemin de rempart en pierre où l'on marche sans écharde) et le **`11` (`?`)** (à droite, posé sur **la grande roche grise au-dessus de la souche d'arbre en bois et sous les trois croix en bois** = la zone finale où l'on peut se prendre une écharde), séparés au milieu par **le ruisseau/cascade** et **la croisée des chemins** !

**Comment les dix stades romains (`1 850 m`) placent la clairière en `K1` (`45.42337 N, 6.04166 E`).**
Trois constructions géométriques indépendantes de `1 850 m` se recoupent sur le carrefour **`K1`** :

1. **Par l'orientation de l'enluminure 11 (`FAQ07-239` : *« aide à en placer une partie »*) :**
    Sur l'enluminure 11 (nord en haut), en allant du **`3` (le château à remparts)** vers le **`11` (`?`, la grande roche et la souche)**, on passe par **le centre de la croix de pierres (la croisée des chemins)** à l'azimut **`128,73°`** et à **46 %** du parcours (soit ~`850 à 1 000 m` sur `1 850 m`). Or, depuis le rempart d'Avalon, l'azimut réel du ravin du Rebouchet et du carrefour **`K1`** est de **`126,9°` (depuis la tour) à `131,0°` (depuis la Rue du Rempart), moyenne `128,9°`**, et `K1` se trouve à **`1 060 m`** !
2. **Par le triangle d'Avalon (`A65`, dix stades plein est depuis le château Bayard) :**
    Le carrefour **`K1` (`45.42337 N, 6.04166 E`)** est situé **plein est** du **château Bayard (`45.42341 N, 6.01857 E`)**, lieu du narrateur (entouré de vignes aux échalas de bois), à la même latitude à 4 m près : azimut **`90,13°`**, distance **`1 802 m`** (`1 846,5 m`, soit **−0,19 %**, depuis la terrasse ouest du château). Et le point du **ruisseau face à `K1` (`45.42380 N, 6.04230 E`)**, où l'on rejoint les eaux enchantées, est à **`1 852,5 m`** au cap **`88,65°`**, soit **dix stades romains (`1 850 m`) à +0,13 % près** ! Sur les **1 367 jonctions** de chemins de la BD TOPO dans un rayon de 3,4 km autour de la tour, **`K1` est l'unique jonction** située à moins de 3 % de `1 850 m` et de 3° du plein est du château Bayard (rapport A65).
3. **Par le cadran de 12 secteurs depuis la tour (`A9`, `A28`, `A35`) :**
    Sur un cadran de 12 secteurs centré sur la tour d'Avalon (les 12 signes du zodiaque ou les 12 heures de la parabole de la vigne où le maître embauche aux **3e** et **11e** heures), les 3e et 11e secteurs forment un angle de **120°** (le trigone « favorable »). Deux points situés sur ces deux rayons (l'un au sud-est vers `K1`, l'autre à l'ouest-sud-ouest vers le château Bayard) et séparés par une corde de dix stades (`1 850 m`) se trouvent sur l'anneau de rayon **`1 068 m`** autour de la tour : **`K1` (`1 061 m`, cap `126,9°`) est l'unique carrefour éligible de cet anneau**.

![Le triangle d'Avalon : tour, château Bayard et K1](images/a65_triangle_avalon.png)

**Le critère visuel décisif (`FAQ07-078` et `FAQ03-274`) : seule `K1` est une vraie clairière visible du ciel.**
Dans **`FAQ07-078`**, l'auteur demande aux joueurs qui soumettent leur solution à distance d'envoyer ***« des captures d'écran vues du ciel de la clairière que vous pouvez identifier »***, et confirme que la clairière est restée une vraie clairière de nos jours (FAQ03-274) où l'on voit les chemins se joindre sur Google Maps (FAQ06-234).
Or, sur les vues satellites Google Maps et les orthophotos IGN, les carrefours plus hauts dans le vallon (`K2`, `K4`, `N1`) sont tous sous une **futaie fermée continue** sans aucune trouée dans la canopée, tandis que **`K1` se trouve exactement dans une large trouée déboisée permanente (la tranchée de la ligne haute tension)** où la clairière et le croisement des trois sentiers se voient immédiatement du ciel (rapport A66).

| Candidat | Coordonnées | Pour | Contre | Confiance si le vallon est juste |
|---|---|---|---|---|
| **`K1`**, trois sentiers dans la trouée au-dessus du ravin | **`45.42337 N, 6.04166 E`** (1 061 m) | **seule vraie clairière ouverte visible du ciel (FAQ07-078)** ; unique jonction sur 1 367 à 10 stades plein est du château Bayard (`1 852,5 m` au ruisseau) ; sur l'anneau de 1 068 m et l'azimut `128,7°` de l'enl. 11 ; ruisseau visible du rempart | parcelles cadastrales en indivision privée (bois non clos, lit du ravin en partie non cadastré) ; ruisseau noté intermittent | **60 %** |
| **`K4`**, trois chemins en haut du vallon | `45.41707 N, 6.05150 E` (2 100 m) | seul carrefour en forêt communale ONF ; aucun bâtiment à 618 m ; cascade de 14,7 m à 87 m en aval | **aucune clairière visible du ciel** (futaie fermée) ; 2,1 km du rempart (contre FAQ06-244) ; cascades multiples | 18 % |
| **`N1`**, deux chemins et un sentier | `45.41630 N, 6.05584 E` (2 415 m) | parcelle communale ; ruisseau à 4 m | **aucune clairière visible du ciel** ; 2,4 km et 945 m d'altitude ; ressaut de 1,8 m seulement | 12 % |
| **`K2`**, croisée de la piste forestière | `45.42204 N, 6.04783 E` (1 545 m) | isolé des bâtiments ; ruisseau traversant la piste | **aucune clairière visible du ciel** ; parcelles privées ; ressaut de 2,8 m seulement | 5 % |

Il reste 5 % pour un autre carrefour (`K7`, à 1 849 m de la Rue du Rempart, est masqué du rempart par 36 à 44 m de relief au LiDAR HD et n'a pas de clairière, rapport A51).

## IV.4 De la clairière `K1` à la grande roche : le sens de « à senestre », le LiDAR et le reclassement de `M2` et `M4`

**Ce que l'auteur impose sur la grande roche.**
C'est une roche unique « très difficile à manquer » (FAQ03-211), mouillée, qui « vous bloquera vraiment le chemin » comme un mur (FAQ06-195, FAQ 8) ; on se mouille les pieds avant la roche, pas après (FAQ06-090) ; les eaux coulent jusqu'à elle et continuent au-delà (FAQ03-082). Une fois à la souche, on ne la voit plus (FAQ06-167), et le lieu du coffre est **« éloigné de tout bâtiment, qu'il soit public ou privé »** (FAQ05-107). Sur l'enluminure 9, elle est peinte comme un gros bloc fendu d'où l'eau tombe dans le bassin aux poissons.

**Pourquoi l'ancienne cible `M3` est rétrogradée au profit de `M2` (aval) et `M4` (amont).**
Depuis la clairière `K1` (`45.42337 N, 6.04166 E`), le sentier descend vers le nord-est jusqu'au ruisseau de Rebouchet (`45.42380 N, 6.04230 E`, à 64 m). Dans le nuage de points LiDAR HD (25 points/m², 5 points sol/m² dans le ravin de `K1`, rapport A11), trois marches rocheuses franches de 2,8 à 3,8 m barrent le lit du torrent autour de `K1`.
Or la cascade amont **`M3`** (`45.42364 N, 6.04402 E`, chute de 3,6 m à 190 m en amont), retenue jusqu'ici comme point n° 1, présente **deux défauts majeurs** révélés par la vérification BD TOPO (rapport A66) :

1. **Elle viole `FAQ05-107` (éloignement des bâtiments)** : la cascade `M3` est à **`52,3 m`** et son point de fouille (`45.42371 N, 6.04419 E`) à **`51,0 m`** seulement d'une maison habitée (`45.42402 N, 6.04375 E`) !
2. **Elle est à droite en arrivant à l'eau** : lorsqu'on débouche du sentier de `K1` face au ruisseau (qui coule du sud-est vers le nord-ouest), **la gauche (*« à senestre »*) est l'aval (`M2`)**, tandis que l'amont (`M3`, `M4`) est à droite.

En revanche, **deux marches rocheuses du ravin de `K1`** respectent l'éloignement des bâtiments et couvrent les deux lectures possibles de *« à senestre »* :

1. **Cible prioritaire n° 1A — Le ressaut aval `M2` (lecture littérale de « à senestre » face au ruisseau) :**
    - En tournant **à gauche (*« à senestre »*)** dès qu'on atteint le ruisseau depuis `K1`, on descend le fil de l'eau sur 150 m jusqu'au ressaut **`M2` (`45.42496 N, 6.04075 E`)**, une marche rocheuse franche de **3,8 m de chute** sur 3 m (suivie 30 m plus bas d'un second ressaut `M7` de 2,2 m).
    - Le point de fouille associé (**`45.42503 N, 6.04092 E`**) est en plein bois, à **`133,5 m`** du bâtiment le plus proche (presque trois fois plus loin que `M3`).
2. **Cible prioritaire n° 1B — Le ressaut amont `M4` (lecture « ravin à senestre du chemin montant de la tour » + souche détectée au LiDAR) :**
    - Si *« à senestre »* signifie qu'en montant de la tour vers `K1` on prend le ravin situé à main gauche et qu'on remonte le ruisseau, à 99 m en amont de `M3` (290 m en amont du point face à `K1`) se dresse le ressaut **`M4` (`45.42288 N, 6.04469 E`)**, une marche rocheuse franche de **2,8 m de chute** bien appuyée au LiDAR (150 points sol).
    - Il est à **`150,3 m`** du bâtiment le plus proche (trois fois plus loin que `M3`).
    - Surtout, **`M4` est le seul ressaut de toute l'étude LiDAR (`A11`, sur les trois ravins `K1`, `K2`, `K4`) qui possède, à `5,2 m au nord` et `9,5 m à l'est` (tout près des 10 pas N + 10 pas E = 7,5 m N + 7,5 m E), un objet solide compact de `1,4 m de haut sur 1,0 m de large` (7 derniers retours laser, sans tronc au-dessus) ayant exactement les dimensions d'une souche-majesté !** Son point de fouille plein est est à **`45.42295 N, 6.04486 E`**.

**Pourquoi le trio de tête était « à moins de 150 m du coffre » en juin 2026 (`FAQ 8`).**
La distance entre la fouille de `M3` et celle de `M4` est de **`99,4 m`**, et la distance entre le premier ressaut face à `K1` (`M1`, `45.42397 N, 6.04181 E`) et `M2` est de **`137,7 m`**. Un joueur qui a identifié la bonne clairière **`K1`** mais s'arrête au premier ressaut `M1` ou à la cascade `M3` (trop proche de la maison) au lieu d'aller à `M2` ou `M4` propose automatiquement un point situé **entre 99 et 138 m du coffre** — ce qui correspond exactement au constat de l'auteur en FAQ 8 (*« les trois équipes en tête sont toutes à moins de 150 m du coffre, mais personne n'a identifié le pile-poil exact »*).

![De la Tour d'Avalon à la clairière K1 et aux deux cibles retenues M2 et M4](images/a66_carte_K1_cibles.png)

## IV.5 Le ciel de l'enluminure 9, la souche-majesté et les huit derniers pas

**Le décodage complet des 7 éléments célestes de l'enluminure 9 (rapport A66).**
Dans le haut de l'enluminure 9 courent de gauche à droite six symboles — trois paires verticales et trois symboles simples — auxquels s'ajoute **l'Arbre aux pommes d'or** qu'il faut *« traverser »* pour passer du 5e au 6e symbole (FAQ06-226). L'auteur précise que chaque paire verticale doit être décodée ensemble pour donner *« une seule chose »* (FAQ07-143, FAQ 8), que *« le loup n'aurait pas pu être remplacé par un autre animal sauvage »* (FAQ 8), qu'*« un seul élément permet de comprendre la majorité des signes »* avec l'aide des *« différents astres présents dans les enluminures »* (FAQ 8), que *« l'ancre est l'avant-dernière étape »* (FAQ06-181) et que l'ensemble donne *« un déclic en fin de jeu »* (FAQ07-198).

![Le ciel de l'enluminure 9 : les 7 éléments de gauche à droite](images/a66_enluminure9_ciel.png)

Cet « élément unique » est la **table de correspondance héraldique médiévale** (codifiée au XVe siècle par le héraut Sicile dans *Le Blason des couleurs*, FAQ02-088), qui associe à chacune des **7 couleurs du blason** une **pierre précieuse**, un **astre (planète)** et un **jour de la semaine** (chaque jour portant le nom latin de sa planète). En corrigeant la lecture du premier signe sous le loup (qui comporte une pointe en `V` à gauche, une boucle à droite et une croix en bas = `♏` Scorpion, domicile de **Mars**, dont l'animal sacré est **le Loup**) et en incluant **l'Arbre d'or** qu'on traverse, les **7 éléments alignés de gauche à droite** donnent à la fois **les 7 jours de la semaine dans l'ordre exact sans aucun trou (de Mardi à Lundi)** et **les étapes successives de l'énigme 12** :

![Zooms haute résolution et comparaison des symboles du ciel de l'enluminure 9](images/a66_comparaison_symboles_ciel.png)

1. **`1. Loup + glyphe (♏/♂)` → MARS (Gueules / Rubis) = MARDI (*Martis dies*) | 1re étape : la dernière veille au chemin de rempart** (la garde militaire de nuit, « entre chien et loup », au-dessus du soldat romain en manteau rouge = Mars sans ailes, FAQ04-070).
2. **`2. Étoile blanche` → MERCURE (Pourpre / Améthyste) = MERCREDI (*Mercurii dies*) | 2e étape : l'apparition au matin de la clairière `K1`** (Mercure est l'étoile du matin, et une jonction de sentiers forestiers forme une « étoile »).
3. **`3. Arc-en-ciel` → JUPITER (Azur / Saphir) = JEUDI (*Jovis dies*) | 3e étape : le ruisseau magnifié par l'astre (*les eaux enchantées*)** (Jupiter est le dieu du ciel et de la pluie, et l'arc-en-ciel naît de la lumière du soleil matinal dans l'eau du torrent).
4. **`4. Émeraude (verte) + Âne` → VÉNUS (Sinople = Émeraude) = VENDREDI (*Veneris dies*) | 4e étape : la grande roche** (dans la table médiévale, l'émeraude verte est la pierre de Vénus = Vendredi ; l'âne rappelle les Rameaux et le Vendredi saint, et décrit sur le terrain la grosse roche mouillée/moussue en **dos d'âne** qui barre le ruisseau).
5. **`5. Diamant + Ancre noire` → SATURNE (Sable/noir = Diamant) = SAMEDI (*Saturni dies*) | 5e et avant-dernière étape (`FAQ06-181`) : la souche-majesté** (dans la table médiévale, le diamant est la pierre du Sable = noir et de Saturne, d'où l'ancre peinte en **noir** ; Samedi est le Sabbat où l'on s'arrête et « jette l'ancre », et sur le terrain c'est la **souche-majesté**, atteinte après 10 pas N et 10 pas E).
6. **`6. [Traverser l'Arbre aux pommes d'or]` (`FAQ06-226`) → SOLEIL (Or) = DIMANCHE (*dies Solis*) | Traverser la souche et suivre « le jour dernier » (plein est, 90°)** :
    - Entre Samedi (5e, l'ancre) et Lundi (7e, le croissant de lune), on traverse **l'Arbre d'or = Or = Soleil = Dimanche**. Or le Dimanche est à la fois le **dernier jour** de la semaine civile et le **premier jour** de la semaine liturgique chrétienne (*Noli me tangere*, Jean 20,1), ce qui répond mot pour mot à **`FAQ07-107`** (*« Qui dit dernier jour dit aussi premier jour »*) !
    - Cette lecture calendaire converge exactement avec la lecture zodiacale de l'étang aux **deux poissons (`♓`)** : le dernier jour des Poissons (énigme 12) est aussi le premier jour du Bélier (énigme 1), c'est-à-dire **l'équinoxe de printemps**, jour où le soleil se lève **plein est (`90°`)** en tout lieu, sans qu'il soit besoin de lever la tête vers le ciel (FAQ 8).
    - Sur le terrain, arrivé à la **souche-majesté** (qui est un arbre coupé !), **on traverse la souche** pour se placer de son côté **est** (`FAQ03-027` : *« le premier pas va vous donner une direction ; si vous commencez au nord, vous vous placez au nord de la souche »*), et l'on marche **8 pas plein est (`90°`)** à la boussole (gravée N, E, S, O sur le pommeau de l'épée réelle, et `III = Est` sur la rose de la carte).
7. **`7. Croissant de lune` (caché dans le feuillage à droite du tronc, `x = 2052, y = 418`) → LUNE (Argent / Perle) = LUNDI (*Lunae dies*) | 6e et dernière étape : le coffre**, enterré à 40 cm sous terre au bout des 8 pas comme le croissant bleu pâle est caché dans les feuilles du pommier (FAQ05-097, 06-258).

**Récapitulatif des coordonnées de fouille** (vecteur roche → coffre pour le cap **90° plein est** : **7,5 m au nord et 13,5 m à l'est** de la roche avec un pas de 0,75 m ; doubler à 14,8 m N et 26,6 m E avec un *passus* romain de 1,48 m) :

| Priorité | Clairière | Grande roche supposée | Coordonnées de la roche | Point de fouille (pas 0,75 m, cap 90° E) | Dist. bâti | Confiance relative |
|---|---|---|---|---|---|---|
| **1A (ex aequo)** | **`K1`** (`45.42337, 6.04166`) | **Ressaut aval `M2` (3,8 m)**, 150 m en aval (*« à senestre »* face au ruisseau) | `45.42496 N, 6.04075 E` | **`45.42503 N, 6.04092 E`** | 134 m | **35 %** |
| **1B (ex aequo)** | **`K1`** (`45.42337, 6.04166`) | **Ressaut amont `M4` (2,8 m)**, 290 m en amont (+ **objet LiDAR `1,4 × 1,0 m` taille souche** à 5,2 m N / 9,5 m E) | `45.42288 N, 6.04469 E` | **`45.42295 N, 6.04486 E`** | 150 m | **35 %** |
| **2** | **`K1`** (`45.42337, 6.04166`) | **Ressaut `M1` / bosses `R2-R4`**, 67 m au NE (juste en face de `K1`) | `45.42397 N, 6.04181 E` | **`45.42404 N, 6.04198 E`** | 105 m | 10 % |
| **3 (repli public)** | **`K4`** (`45.41707, 6.05150`) | **Cascade de 14,7 m** (ou ressaut de 4 m), 87 m en aval (forêt communale ONF) | `45.41678 N, 6.05047 E` | **`45.41685 N, 6.05064 E`** | 618 m | 10 % |
| **4 (repli public)** | **`N1`** (`45.41630, 6.05584`) | **Ressaut de 1,8 m**, 40 m en amont (parcelle communale `B 2303`) | `45.41639 N, 6.05619 E` | **`45.41646 N, 6.05636 E`** | 823 m | 5 % |
| **5 (rétrogradé)** | **`K1`** (`45.42337, 6.04166`) | **Cascade amont `M3` (3,6 m)**, 190 m en amont (maison à 51 m, contre FAQ05-107) | `45.42364 N, 6.04402 E` | `45.42371 N, 6.04419 E` | **51 m** | 5 % |

*Variantes de cap des 8 derniers pas depuis la souche (toutes comprises dans un rayon de 6 m autour de la souche avec un pas de 0,75 m)* : **1. Plein est 90°** (55 % : équinoxe / dimanche, jour du Soleil) ; **2. Nord 0°** (25 % : `I` de la rose des vents = « premier jour ») ; **3. Nord-Ouest 315° ou Ouest 270°** (15 % : `VIII` ou `VII` de la rose) ; **4. 63,5°** (5 % : lever du 30 avril 1524).

![Schéma des pas](images/schema_06_pas_roche_souche_coffre.png)

## IV.6 Protocole de terrain

1. **Depuis la Rue du Rempart (`45.42977 N, 6.03118 E`) ou la motte de la Tour d'Avalon (`45.4291 N, 6.0308 E`)**, regarder vers le sud-est (azimut ~128°) pour repérer le ravin du Rebouchet, puis monter par les chemins du hameau du cimetière jusqu'à la clairière **`K1` (`45.42337 N, 6.04166 E`)**, sous la tranchée déboisée de la ligne électrique.
2. **Descendre au ruisseau** par le sentier qui part au nord-est (64 m, jusqu'à `45.42380 N, 6.04230 E`, en contrôlant au passage le ressaut `M1` face au carrefour).
3. **Branche 1A (aval, « à senestre » face à l'eau) :** suivre le ruisseau vers la gauche (aval, nord-ouest) sur 150 m jusqu'au **ressaut `M2` (`45.42496 N, 6.04075 E`, chute de 3,8 m)** et au ressaut voisin `M7` (30 m plus bas). Identifier la grande roche mouillée qui barre le passage (vérifier si elle est fendue) et chercher la **souche-majesté** à **10 pas au nord puis 10 pas à l'est** (tester 7,5 m N / 7,5 m E et 14,8 m N / 14,8 m E ; depuis la souche, on ne doit plus voir la roche, FAQ06-167).
4. **Branche 1B (amont, souche LiDAR) :** remonter ensuite le ruisseau depuis l'accès de `K1` sur 190 m (cascade `M3`, à contrôler rapidement bien qu'à 51 m de la maison), puis **100 m plus haut jusqu'au ressaut `M4` (`45.42288 N, 6.04469 E`, chute de 2,8 m)**, et inspecter en priorité l'objet détecté au LiDAR à **`5,2 m au nord et 9,5 m à l'est`** (`1,4 m` de haut sur `1,0 m` de large).
5. **À la souche-majesté :** « traverser l'arbre » en se plaçant sur le flanc **est** de la souche (FAQ03-027), viser **plein est (90° vrai, soit ~87,5° à la boussole)**, compter **8 pas** (6,0 m avec le pas de 0,75 m, ou 11,8 m avec le pas romain) et sonder à la tige jusqu'à 40 cm de profondeur (**sans détecteur de métaux**, le coffre étant non métallique, FAQ01-200). Si négatif à l'est, tester 8 pas au nord (0°), puis au nord-ouest (315°).
6. **Si rien dans le ravin de `K1` :** monter par la piste jusqu'à **`K4` (`45.41707 N, 6.05150 E`)** en forêt communale (cascade à 87 m en aval, fouille `45.41685 N, 6.05064 E`), puis **`N1` (`45.41630 N, 6.05584 E`)** 350 m plus haut (ressaut à 40 m en amont, fouille `45.41646 N, 6.05636 E`). Reboucher soigneusement et respecter les lieux.

L'autre voie, immédiate et sans déplacement, est la **validation gratuite à distance** proposée par l'auteur (en joignant la capture d'écran vue du ciel de la clairière `K1` et la description du parcours final, conformément à `FAQ07-078`).

<div class="pb"></div>

# Partie V — Ce qui est sûr, ce qui ne l'est pas

## V.1 Le bilan

- **Solide** : les lieux des énigmes 1 à 6 (85 à 95 %), parce que les décodages produisent des mots exacts (TROIA NOVA, TINTAGEL, STANENGES, CARNAC, CLAIRVAUX) et que les distances tombent à moins de 1 %. Une fois la roche vue, le vecteur roche → coffre est fiable à ± 6 m (± 12 m avec le pas romain).
- **Résolu, avec recoupements multiples** : le « compte-les » de l'énigme 10 (60 %) et l'angle de 65° de l'énigme 11 (55 %), tous deux tirés des pierres des six cercles de Machrie Moor (rapport A65) ; le ciel de l'enluminure 9 en 7 éléments consécutifs de Mardi à Lundi et les deux plans d'eau de l'enluminure 9 (65 à 70 %, rapport A66) ; la clairière `K1` (60 % conditionnellement au vallon), seule trouée visible du ciel (FAQ07-078) et unique jonction à dix stades plein est du château Bayard.
- **Fragile** : le calcul 666 → Payns (40 %), le narrateur Bayard (65 %), Montsalvage = Saint-Palais (50 %).
- **À vérifier sur place** : le choix entre les deux grandes roches candidates du ravin de `K1` — le ressaut aval `M2` (« à senestre » face à l'eau) et le ressaut amont `M4` (avec l'objet LiDAR aux dimensions d'une souche) — et la souche-majesté elle-même.

## V.2 Ce qui ferait tomber la solution

- **Si Montsalvage est Winchester.** C'est la lecture la plus littérale de l'indice officiel, mais elle ne mène à aucune arrivée cohérente ; Hugues d'Avalon (énigme 8) et le raccourci de l'énigme 9 tiennent sans l'énigme 11.
- **Si « Avalon » est Avallon (Yonne).** Ses armes sont peintes sur la carte, mais l'énigme 12 n'y trouve ni clairière convenable, ni ruisseau visible, ni terrain public (rapport A41).
- **Si le narrateur n'est pas Bayard.** Le « jour de gloire » changerait, mais pas le nom d'Avalon (énigme 8).
- **Si la clairière n'est pas K1.** Le risque est ramené à 40 % dans le vallon ; les candidats de repli en forêt publique (`K4`, `N1`) sont dans le même ravin, et le protocole les couvre en une journée.
- **Si le cap des huit pas est autre.** Les lectures plausibles tiennent dans 6 m.

## V.3 Comment lire les pourcentages

Ce sont des degrés de conviction, pas des probabilités calculées. Pour les énigmes 1 à 11, chaque pourcentage suppose justes les énigmes dont elle dépend : « Chartres 75 % » veut dire 75 % *si* la garde et le royaume sont justes, et ces chiffres ne se multiplient pas. La fin de chasse est donnée en probabilités absolues, obtenues en enchaînant les étapes ; c'est pour cela qu'elles baissent vite.

| Étape | Si l'étape précédente est juste | Absolue |
|---|---|---|
| Zone de la tour d'Avalon | — | 75 % |
| Vallon du Rebouchet | 85 % | 64 % |
| Clairière K1 | 60 % | ≈ 38 % |
| Bonne grande roche identifiée dans le ravin de K1 (`M2`, `M4`, `M1`, `M3`) | ≈ 80 % | ≈ 30 % |
| Bon cap des huit pas (rayon de 6 m) | ≈ 85 % | ≈ 26 % |
| **Cibles prioritaires 1A (`M2`) ou 1B (`M4`)** | | **≈ 10–12 % chacune (20–25 % pour la paire)** |
| **Coffre sur l'ensemble du parcours du protocole (`K1`, `K4`, `N1`)** | 90 % pour les carrefours, roche ≈ 80 %, cap ≈ 85 % | **≈ 35 %** |

Ce qui ferait le plus monter ces chiffres : la visite de terrain (vérification visuelle des roches `M2` et `M4` et de l'objet-souche de `M4`) ou la validation gratuite à distance par l'auteur.

## V.4 Les liens entre énigmes

Cinq liens possibles ont été examinés (rapports A54 à A63).

| Lien | Verdict |
|---|---|
| La nouvelle garde (E7) et le parallélogramme de 341 km avec le chemin royal (E4) | **Retenu, environ 80 %.** En E4, les quillons pivotent à 74,05° (Mercator) / 75,87° (Londres) sur une longueur de 340,1 km (`Tintagel → Londres`, 341,1 km WGS84 = distance des 4 C, FAQ07-160), puis sont translatés de 341 km vers le sud en E6–E7 (`Londres → Sainte-Chapelle` = 341,6 km, `X4 → X7` = 339,3 km, `Stonehenge → Rennes` = 341,2 km, `Tintagel → Camors / Lorient` = 340,1 / 339,7 km), ce qui atteint Brocéliande à 340,1 km (ou Trécesson à 1 km par décalque) et évite le piège de Dol (85,1° ≈ garde d'E1 à 84,6°). Voir `04_rex_dei_gratia.md`. |
| « Encore dans son rocher » (E1) et « la grande roche » (E12) | Lien narratif seulement : pas de rocher à trouver sur la carte (FAQ01-137), aucun calcul ne relie l'épée aux cascades. |
| « Tombée par trois fois » (E12) | Confirmation : Excalibur rendue au lac au troisième essai (50 %), ou la garde posée trois fois, aux énigmes 1, 4 et 7 (40 %). Aucune règle ne donne l'angle. |
| Les 24 chevaliers (E5) et les 24 cases du plateau (E6) | Aucun lien : 3 552 correspondances testées, rien au-dessus du hasard. |
| Les nombres convertis en lettres | Seul « 1F » = π ressort (environ 4 % de hasard) ; ni les pierres de l'enluminure 11, ni les livres, ni les pions bleus ne donnent de mot. |

## V.5 Ce qui reste ouvert

- **L'identité nominale du « dernier chevalier »** (Ogier, Lancelot, Perceval, Bayard) : l'angle de 65° est décrypté et confirmé par le château Bayard, mais plusieurs lectures du chevalier coexistent.
- **Le point de départ exact sur le rempart**, « un point précis » (FAQ07-268) : la tour et la Rue du Rempart donnent des résultats qui diffèrent de 25 à 80 m.
- **Le rôle complet des six C** : l'auteur demande de les « relier » (FAQ 8) ; reliés, ils dessinent un arc (un C renversé autour du Sancerrois) traversé par la flèche Chartres → Grande-Chartreuse, sans donner ni angle ni distance nouveaux (rapport A33).
- **Les livres chiffrés** (chapitres de Luc ou de l'Apocalypse) et le livre jaune de l'enluminure 7, « utile, mais pas dans un passage aléatoire » (FAQ06-091).
- **Des détails secondaires non tranchés** : l'édifice exact ayant servi de modèle au bâtiment du cheval blanc de l'enluminure 4 (Royal Mews de Windsor/Westminster ou manoir Tudor de The Vyne ; son appariement avec la ruine du palais épiscopal d'Hugues d'Avalon à Lincoln en enluminure 12, FAQ07-139, est détaillé dans `04_rex_dei_gratia.md`), le nombre exact de maillons d'or (39), le revers haute définition de l'épée réelle.
- **Le dragon blanc à trois têtes**, peint sur l'enluminure 1 (la bête du Loch Ness, au bout de la lame) et sur l'enluminure 11. C'est voulu (FAQ01-086, FAQ 8), mais l'auteur refuse de dire pourquoi. Lecture retenue (≈ 40 %) : un renvoi de l'énigme 11 vers la lame de l'énigme 1, d'où part l'ultime traversée. Détail : dossier 11.

![Les deux créatures blanches à trois têtes : enluminure 1 (gauche) et enluminure 11 (droite)](images/dragons_enl1_enl11.jpg)

<div class="pb"></div>

# Partie VI — Les fils cachés du parchemin

L'auteur recommande de dresser un « tableau macro » des éléments qui traversent tout le parchemin (FAQ06-160). Détail dans les rapports A27, A28, A30, A31, A32, A34, A65 et A66.

| Élément | Ce que c'est | Où ça sert |
|---|---|---|
| **Le zodiaque** | Chaque enluminure porte le signe de son énigme (§ I.3) | Associer textes et images ; lire « le jour dernier » (fin des Poissons = équinoxe = plein est) |
| **Les planètes, pierres et couleurs** | En héraldique médiévale (héraut Sicile), chaque couleur correspond à une pierre, un astre et un jour de la semaine | Décoder les 7 éléments du ciel de l'enluminure 9 (Mardi à Lundi) et les étapes finales d'E12 (§ IV.5) |
| **Les chaînes d'or** | 39 maillons d'or dispersés sur la planche ; leur nombre est « important » | Avec l'écu rouge et l'émeraude du frontispice, les armes de Navarre : Saint-Palais (énigme 11) |
| **Les livres chiffrés** | I, II, III, VI, peut-être X et XII, tenus par les personnages auréolés : « le même livre » | Énigme 8 : chapitres de Luc, vers Tibère (35 %), ou de l'Apocalypse (30 %) |
| **L'épée réelle et l'épée peinte** | Pommeau octogonal gravé N, E, S, O (et ~52 traits = 52 cartes sur l'épée peinte) ; calice entre les pattes des dragons et fissure | Confirmer le secteur NE de l'angle (énigme 11) ; « ma boussole » de l'énigme 12 ; la fissure (§ VI.1) |
| **Les titres** | Six des douze titres latins viennent de l'Évangile de Jean ; « Dieu sut se montrer favorable » est le sens du prénom Jean | Confirmateur de zone ; « Jour dernier » = dimanche, premier jour de la semaine ; paire 3 / 11 (Jean 19) |
| **Les têtes casquées** | Les quatre valets du jeu de cartes français : Lancelot, Hector, Ogier, La Hire | Identifier le chevalier (Lancelot 11♣ au NE, Ogier ♠ à Avalon) |
| **La carte** | Rose des vents à chiffres romains (I = nord … III = est) ; blasons de villes | Les directions des huit pas |
| **Le préambule** | Lever du soleil ; « croquer la pomme au bord de l'eau » ; « ce qui jadis fut meurtri rayonnera d'un trait glorieux » | Annonce la fin : le rempart au matin, la pommeraie d'Avalon, la honte changée en gloire |

## VI.1 La fissure de la lame

Sur la lame peinte, le long des enluminures 7 et 8, court une fine fissure noire en zigzag ; l'auteur dit qu'elle « donne un élément » (FAQ 8). Elle a l'allure d'un cours d'eau, mais elle n'en copie aucun : relevée au pixel près, puis comparée à l'itinéraire de l'énigme 12, aux ruisseaux autour de la tour, à 152 fleuves, aux côtes de la carte, à l'horizon vu du rempart et aux eaux des 27 lieux de la chasse, elle ne fait jamais mieux que des fissures tirées au hasard (rapport A52). Lecture probable (25 %) : une épée fêlée est l'**épée brisée du Graal** de Chrétien de Troyes, que Perceval reçoit du Roi Pêcheur après être monté par une gorge « qui fend la roche ». Conséquence pratique au mieux : sur place, regarder si la grande roche est fendue (§ IV.6).

<div class="pb"></div>

# Annexe — Méthode et sources

Les énigmes 1 à 11 ont été résolues à partir des textes, des enluminures, de la carte et des FAQ 1 à 7 (transcrites intégralement, 1 959 réponses) et 8 (transcription du live du 4 juin 2026), avec des agents indépendants pour chaque point difficile, puis vérification croisée. Les rapports A27 à A35 portent sur les indices que l'auteur déclare utiles : audit complet des FAQ (A31, 152 éléments), chaînons (A27), ciel et zodiaque (A28), séries numérotées (A29), angle (A30), narrateur et jour de honte (A32), épée et six C (A33), titres, lettrines, têtes casquées et préambule (A34), heures de la parabole (A35). Les rapports A36 à A48 sont des contre-vérifications de l'énigme 11 (résolutions aveugles, Avallon, dates solaires). Les rapports A49 à A51 traitent de l'énigme 4 : son rôle dans la chaîne (A49), sa réutilisation par la neige, les quillons et l'enluminure, avec le calcul du lever du soleil sur le vrai relief (A50, figures `A50_rayons_lever_soleil.png` et `A50_zoom_rebouchet.png`), et la vérification au LiDAR HD du carrefour K7 (A51). Le rapport A52 traite de la fissure de la lame peinte : relevé sur une photo haute définition, comparaison de sa forme à l'itinéraire de l'énigme 12, aux ruisseaux, aux fleuves, aux côtes de la carte, à l'horizon et aux eaux et côtes des lieux de la chasse, chaque fois contre des fissures tirées au hasard (§ VI.1). Le rapport A53 décode le plateau de l'énigme 6 (CLAIRVAUX). Les rapports A54 à A58, puis A59 à A63, examinent les liens entre énigmes du § V.4. Le rapport A64 étudie le chemin de croix et la Vigile pascale. Le rapport A65 établit la séparation des trois cryptos de l'enluminure 11, la dérivation de l'angle de 65° par le « compte-les » de Machrie Moor (*corriger, compléter, agréger*) et le triangle des dix stades plein est entre le château Bayard et `K1`. Le rapport A66 décrypte la chaîne complète des sept éléments célestes de l'enluminure 9 (Mardi à Lundi), distingue les deux plans d'eau de l'enluminure 9 (lac aux cygnes et vivier aux poissons) et reclasse les cibles `M2` et `M4` autour de `K1`. L'énigme 12 s'appuie sur les données IGN (BD TOPO, RGE ALTI, LiDAR HD brut, orthophotos), un calcul de visibilité, le cadastre, les fichiers fonciers, les forêts ONF, les PLU et les inventaires naturalistes (A10, A11). Le dépôt communautaire guuigs/exkalibur a été consulté pour la FAQ 8 et les photos haute définition ; ses conclusions ont été re-vérifiées. Le dossier voisin exkalibur_astra n'a pas été lu.

**Sources des images.** Cartes 1, 2, E1, E9 et E11 : fond OpenStreetMap (ODbL), encart de la carte E11 sur le plan IGN, script `travail/scripts/cartes_explication.py`. Vitrail du Zodiaque de Chartres : photo de Michelet-密是力, Wikimedia Commons (« Vitrail Chartres-028-g.jpg »), domaine public. Rose de l'Apocalypse de la Sainte-Chapelle : photo de Thomon, Wikimedia Commons (« Rose occidentale Sainte-Chapelle.jpg »), CC BY-SA 4.0, réduite en vignette par `travail/scripts/annoter_rose_patmos.py`. Schéma de l'énigme 8 : `travail/scripts/schema_e8.py`. Cartes 3 à 5 : IGN géoplateforme (plan, LiDAR HD, orthophotos). Enluminures : photos du parchemin dans `../Photos/`, réduites dans `images/enluminures/` ; textes originaux transcrits dans `../liste_12_indices_excalibur.md` (la photo fait foi pour la calligraphie). Schémas : `travail/scripts/schema_chaine.py`, `travail/scripts/schemas_lecture.py`, `travail/scripts/a65_enluminure11_angle_10stades.py`, `travail/scripts/a66_enluminure9_et_parcours_final.py`. PDF : `travail/scripts/md_to_pdf.py 00_SOLUTION_FINALE.md 00_SOLUTION_FINALE.pdf`.
