# Exkalibur — Solution finale

## La réponse en cinq lignes

1. **Où.** Le coffre est près de la **tour d'Avalon**, à Saint-Maximin (Isère), à côté de Pontcharra, dans la vallée du Grésivaudan entre Grenoble et Chambéry (45.4291 N, 6.0308 E). Plus précisément : dans le vallon boisé du ruisseau de Rebouchet, au sud-est de la tour, à environ un kilomètre de son « chemin de rempart ».
2. **Comment on y arrive.** Les onze premières énigmes se résolvent en traçant des lignes sur une carte de l'Europe : une épée, une garde, un « royaume », des distances. La dernière ligne, « l'ultime traversée », aboutit à la tour. Deux autres indices, indépendants de ces tracés, désignent le même lieu : saint Hugues d'Avalon (énigme 8) et le chevalier Bayard, né à un kilomètre (énigme 9).
3. **Le mode d'emploi final.** Depuis le rempart, on repère au matin une clairière à un carrefour de chemins (meilleur candidat : K1, 45.42337 N, 6.04166 E). On suit le ruisseau à gauche jusqu'à une grosse roche mouillée qui barre le passage (deux candidates : le ressaut en aval, à 45.42496 N, 6.04075 E, ou la cascade en amont, à 45.42364 N, 6.04402 E). Dix pas au nord, dix pas à l'est : une souche. Huit pas **plein est**. On creuse à 40 cm, sans détecteur de métaux : le coffre n'est pas détectable.
4. **Point de fouille n° 1 : 45.42371 N, 6.04419 E**, soit 7,5 m au nord et 13,5 m à l'est de la roche avec un pas de 0,75 m.
5. **Confiance.** Zone de la tour d'Avalon : 60 %. Vallon du Rebouchet : 45 %. Carrefour K1 : environ 14 %. Point de fouille n° 1 : 5 à 10 %. Coffre quelque part sur le parcours des quatre carrefours candidats : environ 20 %. La zone est donc notre meilleure hypothèse, pas une certitude ; le § V.3 explique comment ces chiffres sont obtenus.

---

## Comment lire ce document

Les réponses de l'auteur sont notées `FAQ07-019` (FAQ n° 7, question 19) et les rapports de travail A1 à A63 (dans `travail/`). Chaque énigme s'ouvre sur un paragraphe **« Pour situer »** qui présente les personnages, les lieux et les références nécessaires ; un index alphabétique des personnages, des lieux et des termes techniques est en **annexe A**.

Les textes originaux du parchemin sont reproduits en citation, mot pour mot ; les retours à la ligne de la calligraphie ne sont pas conservés ; la photo du texte est à côté. Toutes les distances sont mesurées de la même façon, à vol d'oiseau sur une sphère de 6 371 km de rayon, comme le font Google Maps et MyMaps, les outils des joueurs ; les écarts en pour cent sont calculés ainsi. Le plan :

- **Partie I — La chasse et sa logique** : le jeu, le principe du zoom, la clé du zodiaque.
- **Partie II — De l'Europe à une tour** : les énigmes 1 à 11.
- **Partie III — Pourquoi la tour d'Avalon** : les trois chemins qui y mènent, et leurs limites.
- **Partie IV — De la tour au coffre** : l'énigme 12, pas à pas, et le protocole de terrain.
- **Partie V — Ce qui est sûr, ce qui ne l'est pas.**
- **Partie VI — Les fils cachés du parchemin.**
- **Annexes** : A. Qui est qui, lieux et termes ; B. Méthode et sources.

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

**Le résultat.** Tintagel → Silchester → Westminster : trois points alignés (azimut 72°), sur lesquels la Dame du Lac « déploie les quillons ». L'enluminure 4 montre Westminster sous la neige, l'anneau suspendu à la garde peinte et le crabe qui numérote l'énigme. Le lieu ne ressert pas, mais le tracé ressert :

- **sa direction est celle de la nouvelle garde de l'énigme 7**, qui lui est parallèle sur la carte (cap 74,05° contre 73,8-74,4°) : les quillons sont portés de Londres à Paris, ce qui départage Rennes et Dol (rapport A54, § V.4) ;
- **il prouve que la chasse compte en unités romaines** : milles ici, pieds en 8, stades en 12 ;
- **il annonce la fin** : la neige date l'aube de l'énigme 12 en hiver (§ IV.3) ; la garde (604,9 km) a la longueur de l'ultime traversée de l'énigme 11 (606,7 km) ; le serpent couronné est enroulé sur « un mix entre un animal et une souche » (FAQ03-358), sans doute la « souche-majesté » (§ IV.5).

**Confiance : 85 % pour les lieux ; direction réutilisée dans l'énigme 7.**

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

**Le résultat.** Depuis « le lieu très saint » (la Sainte-Chapelle), la droite vers Rennes, prolongée, traverse Brocéliande (Paimpont à 1 km) et finit à **Lorient** (« l'Orient »). Sur la carte, elle est parallèle au chemin royal de l'énigme 4 : ce sont ses quillons, portés de Londres à Paris. Tracée avec cette seule direction depuis la Sainte-Chapelle, elle passe à 2 km de Rennes et de Lorient, et à 50 km de Dol, ce qui départage les deux villes (rapport A54). L'énigme 9 la croise avec le royaume.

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

**Le résultat.** Les cercles de Machrie Moor « entourent le roi » sur « l'île au sud ». Eilean Donan → Machrie Moor : **193,1 km**, la « même distance » de l'énigme 11 ; multipliée par π, elle tombe sur le château Bayard à 0,02 % près. La numérotation officielle des cercles (1 à 5, puis 11) sert à lire les chiffres de l'enluminure 11.

**Limites.** Castle Stalker, autre château écossais sur un îlot, reste possible (environ 20 %). ROMAMOR a été trouvé en partant de la réponse, et le texte latin de la Règle donne M (Meaux) au lieu de C, avec lequel rien ne fonctionne (environ 20 %). Détail : dossier `10_omnia_vincit_amor.md`.

**Confiance : 80 %.**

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
- **L'angle du dernier chevalier.** Depuis Saint-Palais, le château Bayard, maison natale du narrateur, est à 606,6 km au cap 65° ; la droite, prolongée de 1,1 km, atteint la tour d'Avalon. Selon l'auteur, le lieu du dernier chevalier sert à « confirmer la méthode de décryptage de l'angle » ; le dernier chevalier lui-même est « un mythe » (FAQ07-222), sans doute Ogier le Danois, emmené à Avalon par la fée Morgane.

![L'ultime traversée](images/carte_e11_ultime_traversee.jpg)

*Carte E11 — L'ultime traversée, de Saint-Palais à la tour d'Avalon (encart). En rouge pointillé, la lame de l'épée de l'énigme 1, qui passe à 0,2 km de Saint-Palais.*

**Le résultat.** La **tour d'Avalon**, « chemin de rempart » de l'énigme 12. En chemin, la traversée passe à 0,3 km de la Grande-Chartreuse, sixième et dernier C, où Hugues d'Avalon fut moine. Sa longueur (606,7 km) est aussi, à 0,3 % près, celle de la garde de l'énigme 1 (604,9 km) : la troisième garde « revient » sur l'épée restée en place, ce qui est une lecture possible de « Tombée par trois fois, elle était revenue là où elle n'avait jamais cessé d'être » (énigme 12).

**Limites.**

- **L'angle n'est pas calculé.** La règle qui donne 65° (l'auteur parle d'« un rapporteur ») n'a pas été trouvée, malgré environ 212 500 essais par programme. L'angle est mesuré sur l'arrivée : l'écart de 0,02 % ne prouve que la distance. L'arrivée reste crédible parce que les énigmes 8 et 9 mènent au même endroit.
- **« À dextre » ne colle pas.** Sur le frontispice, l'écu est à la gauche propre du cheval (à senestre) ; seule la lecture « à droite sur l'image » fonctionne. Trois résolutions menées sans connaître l'arrivée ont lu Montsalvage comme **Winchester**, dont l'écu est vraiment à la dextre du cheval blanc de l'enluminure 10, mais depuis Winchester aucun multiplicateur ne mène à un rempart crédible. Saint-Palais vient du dépôt communautaire guuigs.
- **ιϜʹ = π** a été trouvé après coup ; une coïncidence de ce genre arrive environ 4 fois sur 100.
- **Pistes écartées** : le lever du soleil du 30 avril 1524 à Saint-Palais (65° à 0,5° près, mais contraire à la FAQ 8) ; Avallon (Yonne), visé par le siège de Lancelot à la Table ronde, mais sans terrain compatible avec l'énigme 12 (rapport A41).

Détail : dossier `11_consummatum_est.md`, rapports A16, A36 à A48 et A58.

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

<div class="pb"></div>

# Partie IV — De la tour au coffre : l'énigme 12

## IV.1 Le texte et son principe

**Signe : ♓ Poissons — enluminure 9** (source, coupe, arc-en-ciel, deux poissons dans un étang). L'auteur dit que cet étang est « très important pour cette énigme » (FAQ 8) ; qui identifie le bassin de l'enluminure 9 sur une carte n'est « pas proche du pile-poil », mais s'est « grandement rapproché de la résolution de la chasse » (FAQ03-308).

<div style="display:flex; gap:10pt; align-items:flex-start; page-break-inside:avoid;">
<img src="images/textes/indice_12_texte_ad_vitam_aeternam.jpg" alt="Texte 12" style="width:46%; height:auto; margin:0;">
<blockquote style="flex:1; margin:0; font-size:9.5pt;">
<p style="margin:0;">Dieu sut se montrer favorable ; dix stades romains séparaient les troisième et onzième. Le roi avait rejoint les fées, et laissé son épée aux portes d'Avalon. L'épée, évidemment. L'épée, depuis toujours ! Là était la dernière clé de la quête du Graal. Tombée par trois fois, elle était revenue là où elle n'avait jamais cessé d'être. Tout commence et tout s'achève. J'entends le chant retentir. J'ai fait une dernière veille au chemin de rempart, et l'endroit m'est apparu au matin, illuminé par l'astre glorieux qui magnifiait le ruisseau. Dans la clairière, à la jonction des chemins, j'ai suivi à senestre les eaux enchantées jusqu'à la grande roche, puis fis dix pas au nord, autant à l'est. Arrivé à la souche-majesté, je fis huit derniers pas, et ma boussole suivait le jour dernier. Là, tu trouveras la coupe du charpentier.</p>
</blockquote>
</div>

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

**Ce que l'auteur impose.** La clairière est une jonction de chemins, un seul lieu, restée une clairière « de nos jours », sur des chemins que le narrateur aurait pu parcourir (FAQ05-165, 03-274, 06-197). Elle est visible du chemin de rempart, « très proche », et « tout près » du coffre (FAQ05-155, 06-025, 05-051). Le coffre est loin de tout bâtiment, sur le domaine public, hors zone protégée (FAQ05-107, 02-097, 01-235, FAQ 8). Pour trouver la jonction, les « troisième et onzième » aident « plus que tout » (FAQ07-133) ; l'astre glorieux ne donne la direction « qu'en tout dernier lieu » (FAQ07-180, FAQ 8), et il n'y a pas d'épée à tracer (FAQ 8).

**Les troisième et onzième sont deux heures.** « Dieu sut se montrer favorable » renvoie à la **parabole des ouvriers de la vigne** (Matthieu 20) : le maître embauche des ouvriers « vers la troisième heure », puis d'autres « vers la onzième heure », et paie tout le monde le même salaire (« les derniers seront les premiers »). Dans le décompte antique, la troisième heure correspond à 9 h et la onzième à 17 h. L'auteur confirme deux choses « de même nature », à pointer depuis le point de départ, et écarte la treizième, la huitième et la seizième (rapports A28 et A35).

**Le calcul.** Le « jour dernier » (l'équinoxe, § IV.5), vu de la tour, le soleil de 9 h est à l'azimut 125,5° et celui de 17 h à 259°. On cherche un point sur chaque direction, à la même distance du rempart, séparés de dix stades (1 850 m). Le rayon vaut 1 006 m avec ces azimuts exacts, et 1 068 m si les deux heures sont deux rangs d'un cadran à douze secteurs, à 120° l'une de l'autre (le trigone, aspect « favorable » de l'astrologie). **Le carrefour K1 est à 1 062 m, cap 126,8°**, à 26 m du point à 1 068 m : c'est le seul carrefour de cet anneau. Le point de la onzième heure tombe du côté du château Bayard.

![Les heures de la parabole vues du rempart](images/schema_parabole_heures.png)

**L'aube recoupe la direction.** Vu du rempart, le sud-est est barré par une crête à 13-15° au-dessus de l'horizon : le soleil y « apparaît » bien plus au sud que sur un horizon plat, et sa direction dépend surtout de la date (rapport A50). Seules les aubes de début novembre à mi-février, à 127-133°, visent le ravin du Rebouchet ; c'est la seule configuration où « l'astre glorieux magnifiait le ruisseau » se lit à la lettre, le soleil se levant dans l'axe du torrent. La neige de l'énigme 4 dit justement l'hiver. Les heures de la parabole (horizon plat) et l'aube d'hiver (vrai relief) désignent donc le même ravin : c'est le ruisseau, pas le degré, qui décide.

![L'aube vue du rempart, selon la date](images/schema_e12_aubes.png)

*Directions d'apparition du soleil vues de la Rue du Rempart, sur le modèle de terrain européen à 25 m (rapport A50). K7, à dix stades du rempart sur le ruisseau, est caché par une croupe boisée (LiDAR HD, rapport A51) : il est écarté.*

**Les candidats.** Sur 598 carrefours testés dans un rayon de 2,6 km (visibilité depuis le rempart, cadastre, bâtiments, données IGN), quatre restent, tous dans ce ravin.

| Candidat | Coordonnées | Pour | Contre | Confiance si le vallon est juste |
|---|---|---|---|---|
| **K1**, trois sentiers au-dessus du ravin | **45.42337 N, 6.04166 E** (1 062 m) | sur la direction de 9 h et l'anneau des dix stades ; ruisseau visible du rempart ; clairière permanente (tranchée de ligne électrique) | parcelles privées (FAQ02-097) ; une maison à 40-60 m du point de fouille n° 1 (FAQ05-107) ; clairière moderne ; ravin noté intermittent ; visible du rempart à 4 m près | **30 %** |
| **K4**, trois chemins en haut du vallon | 45.41707 N, 6.05150 E (2 100 m) | seul carrefour en forêt communale ; aucun bâtiment à 618 m ; sur le rayon de février ; cascade de 14,7 m à 87 m en aval | 2,1 km, en tension avec « pas loin du rempart » (FAQ06-244) ; visible à 0,7 m près ; cascades successives plutôt qu'une roche unique | 25 % |
| **N1**, deux chemins et un sentier | 45.41630 N, 6.05584 E (2 415 m) | parcelle communale ; ruisseau à 4 m | 2,4 km, à 945 m d'altitude ; roche candidate de 1,8 m seulement | 20 % |
| **K2**, croisée de la piste forestière | 45.42204 N, 6.04783 E (1 545 m) | isolé des bâtiments ; ruisseau qui traverse la piste | parcelles privées ; ressaut de 2,8 m seulement, 92 m en aval | 10 % |

Il reste 15 % pour un autre carrefour. K1 ne monte pas plus haut parce qu'il est sur des parcelles privées, et parce que la lecture par les heures a été trouvée quand K1 était déjà favori, avec plusieurs paramètres libres (date, heure antique ou civile, rayon de 1 000 à 1 070 m). Les trois équipes de tête ont un point « à moins de 150 m » du coffre ; les carrefours étant à 350 m ou plus les uns des autres, 150 m ressemble plutôt à une mauvaise roche sur le bon ruisseau qu'à un mauvais carrefour.

**Limites.**

- L'accord de K1 n'est pas significatif à lui seul : au hasard, un des 598 carrefours tombe à moins de 30 m d'un point donné dans 8 % des cas (rapport A35). Il ne tient qu'avec l'équinoxe et la fin de la troisième heure (le début de l'heure donne 112°, le 30 avril 107°).
- Selon l'auteur, les troisième et onzième sont des choses qu'on peut « voir et toucher », sur lesquelles on marche, et la onzième peut donner une écharde (FAQ07-172, 06-247, 07-068). Une heure ne le permet pas, sauf à supposer qu'elle désigne un lieu : c'est la principale faiblesse de cette lecture. Les lectures concurrentes sont plus faibles sur le terrain : les parcelles forestières C et K de Saint-Maximin (rapport A29, 15 %), les pierres de l'enluminure 11, les stations d'un chemin de croix.
- Le calcul des heures prend l'équinoxe, celui de l'aube l'hiver : le texte distingue peut-être l'aube de la « dernière veille », qui donne la direction du ruisseau, et le « jour dernier », que suit la boussole.
- L'auteur fait de l'épée la « dernière clé » de la clairière (FAQ 8) ; cette méthode s'en passe.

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

<div class="pb"></div>

# Partie V — Ce qui est sûr, ce qui ne l'est pas

## V.1 Le bilan

- **Solide** : les lieux des énigmes 1 à 6 (85 à 95 %), parce que les décodages produisent des mots exacts (TROIA NOVA, TINTAGEL, STANENGES, CARNAC, CLAIRVAUX) et que les distances tombent à moins de 1 %. Une fois la roche vue, le vecteur roche → coffre est fiable à ± 6 m (± 12 m avec le pas romain).
- **Fragile** : les maillons 7 à 11. Le calcul 666 → Payns (40 %), le narrateur (65 %), Montsalvage = Saint-Palais (50 %), et surtout l'angle de l'énigme 11, mesuré et non calculé.
- **Inconnu** : la bonne clairière (quatre candidats dans le même ravin), la grande roche et la souche, qu'il faut voir sur place.

## V.2 Ce qui ferait tomber la solution

- **Si Montsalvage est Winchester.** C'est la lecture la plus littérale de l'indice officiel, mais elle ne mène à aucune arrivée cohérente ; Hugues d'Avalon (énigme 8) et le raccourci de l'énigme 9 tiennent sans l'énigme 11.
- **Si « Avalon » est Avallon (Yonne).** Ses armes sont peintes sur la carte, mais l'énigme 12 n'y trouve ni clairière convenable, ni ruisseau visible, ni terrain public (rapport A41).
- **Si le narrateur n'est pas Bayard.** Le « jour de gloire » changerait, mais pas le nom d'Avalon (énigme 8).
- **Si la clairière n'est pas K1.** C'est le vrai risque (70 %) ; les trois autres candidats sont dans le même ravin, et le protocole les couvre en une journée.
- **Si le cap des huit pas est autre.** Les lectures plausibles tiennent dans 6 m.

## V.3 Comment lire les pourcentages

Ce sont des degrés de conviction, pas des probabilités calculées. Pour les énigmes 1 à 11, chaque pourcentage suppose justes les énigmes dont elle dépend : « Chartres 75 % » veut dire 75 % *si* la garde et le royaume sont justes, et ces chiffres ne se multiplient pas. La fin de chasse est donnée en probabilités absolues, obtenues en enchaînant les étapes ; c'est pour cela qu'elles baissent vite.

| Étape | Si l'étape précédente est juste | Absolue |
|---|---|---|
| Zone de la tour d'Avalon | — | 60 % |
| Vallon du Rebouchet | 75 % | 45 % |
| Carrefour K1 | 30 % | ≈ 14 % |
| Bonne grande roche identifiée sur place | ≈ 60 % | ≈ 8 % |
| Bon cap des huit pas (rayon de 6 m) | ≈ 85 % | ≈ 7 % |
| **Point de fouille n° 1** | | **≈ 5-10 %** |
| Coffre sur le parcours du protocole (K1, K2, K4, N1) | 85 % pour les quatre carrefours, roche ≈ 60 %, cap ≈ 85 % | **≈ 20 %** |

Ce qui ferait le plus monter ces chiffres : une règle qui donne l'angle de 65° sans viser l'arrivée ; une raison de préférer Saint-Palais à Winchester qui ne vienne pas du dépôt guuigs ; la propriété des parcelles du Rebouchet (mairie de Pontcharra) ; la visite de terrain ou la validation par l'auteur.

## V.4 Les liens entre énigmes

Cinq liens possibles ont été examinés (rapports A54 à A63).

| Lien | Verdict |
|---|---|
| La nouvelle garde (E7) est parallèle au chemin royal (E4) | **Retenu, environ 70 %.** Seule paire de droites parallèle à moins de 1° sur la carte ; glissé jusqu'à la Sainte-Chapelle, le chemin royal pose aussi Tintagel à 1 km de Trécesson, en Brocéliande. Cette lecture, qui vaut sur la carte, exclut la confirmation de longueur de l'énigme 11, qui vaut au sol. |
| « Encore dans son rocher » (E1) et « la grande roche » (E12) | Lien narratif seulement : pas de rocher à trouver sur la carte (FAQ01-137), aucun calcul ne relie l'épée aux cascades. |
| « Tombée par trois fois » (E12) | Confirmation : Excalibur rendue au lac au troisième essai (50 %), ou la garde posée trois fois, aux énigmes 1, 4 et 7 (40 %). Aucune règle ne donne l'angle. |
| Les 24 chevaliers (E5) et les 24 cases du plateau (E6) | Aucun lien : 3 552 correspondances testées, rien au-dessus du hasard. |
| Les nombres convertis en lettres | Seul « 1F » = π ressort (environ 4 % de hasard) ; ni les pierres de l'enluminure 11, ni les livres, ni les pions bleus ne donnent de mot. |

## V.5 Ce qui reste ouvert

- **La règle de l'angle de 65°** (énigme 11) et l'identité du « dernier chevalier » (Ogier, Lancelot, Perceval, Bayard).
- **Les troisième et onzième** : la lecture par les heures ne dit pas comment on peut les « voir et toucher » ni marcher dessus (§ IV.3) ; la date de l'aube reste à fixer.
- **Le point de départ exact sur le rempart**, « un point précis » (FAQ07-268) : la tour et la Rue du Rempart donnent des résultats qui diffèrent de 25 à 100 m.
- **Le rôle complet des six C** : l'auteur demande de les « relier » (FAQ 8) ; reliés, ils ne donnent ni angle ni distance (rapport A33).
- **Les livres chiffrés** (chapitres de Luc ou de l'Apocalypse) et le livre jaune de l'enluminure 7, « utile, mais pas dans un passage aléatoire » (FAQ06-091).
- **Des détails déclarés utiles et non exploités** : le bâtiment d'où sort le cheval blanc de l'enluminure 4 (Royal Mews de Windsor ?), le nombre de maillons d'or (39), le « compte-les » de l'énigme 10, l'étoile et l'arc-en-ciel de l'enluminure 9, le calice entre les pattes des dragons, « J'entends le chant retentir ».
- **L'épée comme « dernière clé »** de la clairière (FAQ 8) : notre méthode trouve la clairière sans elle (rapport A55).
- **Le dragon blanc à trois têtes**, peint sur l'enluminure 1 (la bête du Loch Ness, au bout de la lame) et sur l'enluminure 11. C'est voulu (FAQ01-086, FAQ 8), mais l'auteur refuse de dire pourquoi. Lecture retenue (≈ 40 %) : un renvoi de l'énigme 11 vers la lame de l'énigme 1, d'où part l'ultime traversée. Détail : dossier 11.

![Les deux créatures blanches à trois têtes : enluminure 1 (gauche) et enluminure 11 (droite)](images/dragons_enl1_enl11.jpg)

<div class="pb"></div>

# Partie VI — Les fils cachés du parchemin

L'auteur recommande de dresser un « tableau macro » des éléments qui traversent tout le parchemin (FAQ06-160). Détail dans les rapports A27, A28, A30, A31, A32 et A34.

| Élément | Ce que c'est | Où ça sert |
|---|---|---|
| **Le zodiaque** | Chaque enluminure porte le signe de son énigme (§ I.3) | Associer textes et images ; lire « le jour dernier » (fin des Poissons = équinoxe = plein est) |
| **Les planètes et leurs couleurs** | En héraldique ancienne, chaque couleur est une planète (or = Soleil, gueules = Mars, azur = Jupiter…) ; les astres peints suivent cette table | Lire le ciel de l'enluminure 9 comme les derniers jours de la semaine |
| **Les chaînes d'or** | 39 maillons d'or dispersés sur la planche ; leur nombre est « important » | Avec l'écu rouge et l'émeraude du frontispice, les armes de Navarre : Saint-Palais (énigme 11) |
| **Les livres chiffrés** | I, II, III, VI, peut-être X et XII, tenus par les personnages auréolés : « le même livre » | Énigme 8 : chapitres de Luc, vers Tibère (35 %), ou de l'Apocalypse (30 %) |
| **L'épée réelle** | Pommeau octogonal gravé N, E, S, O ; au verso, un calice entre les pattes des dragons et une fissure | « Ma boussole » de l'énigme 12 ; la fissure (§ VI.1) |
| **Les titres** | Six des douze titres latins viennent de l'Évangile de Jean ; « Dieu sut se montrer favorable » est le sens du prénom Jean | « Jour dernier » = dimanche, premier jour de la semaine |
| **Les têtes casquées** | Les quatre valets du jeu de cartes français : Lancelot, Hector, Ogier, La Hire | Le « dernier chevalier » (Ogier, emmené à Avalon) |
| **La carte** | Rose des vents à chiffres romains (I = nord … III = est) ; blasons de villes | Les directions des huit pas |
| **Le préambule** | Lever du soleil ; « croquer la pomme au bord de l'eau » ; « ce qui jadis fut meurtri rayonnera d'un trait glorieux » | Annonce la fin : le rempart au matin, la pommeraie d'Avalon, la honte changée en gloire |

## VI.1 La fissure de la lame

Sur la lame peinte, le long des enluminures 7 et 8, court une fine fissure noire en zigzag ; l'auteur dit qu'elle « donne un élément » (FAQ 8). Elle a l'allure d'un cours d'eau, mais elle n'en copie aucun : relevée au pixel près, puis comparée à l'itinéraire de l'énigme 12, aux ruisseaux autour de la tour, à 152 fleuves, aux côtes de la carte, à l'horizon vu du rempart et aux eaux des 27 lieux de la chasse, elle ne fait jamais mieux que des fissures tirées au hasard (rapport A52). Lecture probable (25 %) : une épée fêlée est l'**épée brisée du Graal** de Chrétien de Troyes, que Perceval reçoit du Roi Pêcheur après être monté par une gorge « qui fend la roche ». Conséquence pratique au mieux : sur place, regarder si la grande roche est fendue (§ IV.6).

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

**Sources des images.** Cartes 1, 2, E1, E9 et E11 : fond OpenStreetMap (ODbL), encart de la carte E11 sur le plan IGN, script `travail/scripts/cartes_explication.py`. Vitrail du Zodiaque de Chartres : photo de Michelet-密是力, Wikimedia Commons (« Vitrail Chartres-028-g.jpg »), domaine public. Rose de l'Apocalypse de la Sainte-Chapelle : photo de Thomon, Wikimedia Commons (« Rose occidentale Sainte-Chapelle.jpg »), CC BY-SA 4.0, réduite en vignette par `travail/scripts/annoter_rose_patmos.py`. Schéma de l'énigme 8 : `travail/scripts/schema_e8.py`. Cartes 3 à 5 : IGN géoplateforme (plan, LiDAR HD, orthophotos). Enluminures : photos du parchemin dans `../Photos/`, réduites dans `images/enluminures/` ; textes originaux transcrits dans `../liste_12_indices_excalibur.md` (la photo fait foi pour la calligraphie). Schémas : `travail/scripts/schema_chaine.py`, `travail/scripts/schemas_lecture.py`. PDF : `travail/scripts/md_to_pdf.py 00_SOLUTION_FINALE.md 00_SOLUTION_FINALE.pdf`.
