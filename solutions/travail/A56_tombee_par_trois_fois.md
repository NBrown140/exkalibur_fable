# A56 — « Tombée par trois fois » (énigme 12)

Rédigé le 19 octobre 2026. Ce rapport traite le lien transversal n° 3 du § V.4 de `00_SOLUTION_FINALE.md` (version de la branche main, commit 4f70b9c).

**Sources.** Photo `Photos/indice_12_texte_ad_vitam_aeternam.jpg` et vue d'ensemble des enluminures. FAQ 1 à 7 (`faq_1_a_7_transcription.txt`), cherchées sur « tomb », « trois fois », « jamais cessé », « revenu », « rocher », « lac », « épée », « garde », « quillons ». La FAQ 8 n'est connue que par les citations des rapports A31, A33 et A52. Rapports relus : A20 (caps et angles des droites), A49 et A50 (E4, longueur de la garde), A52 (fissure de la lame, sur la branche `claude/peaceful-pasteur-99cfef`, en lecture seule), A9 et A35 (troisième et onzième), A8 (portraits en marge), le dossier `12_ad_vitam_aeternam.md`. Les rapports A54, A55, A57 et A58 n'existent pas encore sur main.

**Web, en lecture seule.** Quelques recherches pour vérifier les textes médiévaux (§ 3, avec liens). Rien n'a été téléchargé.

**Script.** `scripts/A56_trois_chutes_angles.py` : les règles « trois chutes » de la garde donnent-elles le cap de 65° ? Avec un témoin.

Les dossiers `exkalibur/` et `exkalibur_astra/` n'ont pas été ouverts.

---

## 0. Résultats en bref

1. **La leçon est bien « Tombée par trois fois ».** On le lit sans ambiguïté sur la photo du parchemin (§ 1). La forme « Confiée » ne subsiste que dans l'archive `travail/archive/00_SOLUTION_FINALE_2026-10-19.md` (l. 437). `00` (l. 657) et `liste_12_indices_excalibur.md` (l. 524) ont été corrigés depuis A49. Deux joueurs citent d'ailleurs « tombée trois fois » en FAQ (03-148, 07-136).
2. **L'auteur n'a rien dit du sens de la phrase.** Il refuse de dire si l'épée est revenue « à la position tracée en énigme une » (FAQ07-136). Interrogé sur « le lieu où est retournée l'épée », il répond à côté : « les 3e et 11e vous rapprochent grandement du trésor » (FAQ05-068). Il admet que, « dans le jeu », l'épée n'a « jamais cessé d'être plantée dans le rocher » (FAQ06-210, formule du joueur, reprise d'E12). Il annonce un rocher absent de la carte « à ce stade du jeu en tout cas » (FAQ01-137).
3. **Lecture légendaire, la plus probable comme source de la formule (50 %).** C'est la fin d'Excalibur.
   - Dans la *Mort le roi Artu*, Girflet jette trois fois quelque chose au lac : sa propre épée, puis le fourreau, puis Escalibor.
   - Chez Malory, Bédivère va trois fois à l'eau et ne jette l'épée qu'au troisième essai. Une main la saisit et « *shook it thrice* ».
   - L'épée retourne ainsi à la Dame du Lac qui l'avait donnée. Or, dans la chasse, c'est la Dame du Lac qui la forge (E1), et l'enluminure 1 la montre tenant l'épée hors de l'eau. La phrase suivante d'E12 dit justement : « Tout commence et tout s'achève. »
4. **Lecture interne, la plus utile (40 %) : la garde a été « posée » trois fois.** Elle l'est en E1 (León → Montségur), en E4 (quillons déployés sur le chemin royal) et en E7 (nouvelle garde). En E11, elle revient sur l'épée d'E1 :
   - Saint-Palais est sur la lame, à 0,2 km (A20) ;
   - la traversée a la longueur de la garde, 606,6 km contre 606,5 km (A50).

   Cette lecture fait d'E4 un maillon compté du récit, et elle sert de légende à la confirmation d'A50. Mais elle **ne produit aucun nombre nouveau**.
5. **Les autres lectures sont faibles.** L'épée brisée du Graal (Chrétien et ses continuateurs, Wolfram) répond à « la dernière clé de la quête du Graal », mais n'a pas de « trois » (15 %). L'épée du rocher de Robert de Boron est remise trois ou quatre fois dans sa pierre, mais « remise » n'est pas « tombée » (10 %). Restent les autres chutes de Malory (5 %), les trois chutes du Christ (5 %), Bayard (3 %), les enluminures et la lettrine (3 %), Durendal (2 %). Ces chiffres sont des degrés de conviction, non exclusifs : l'auteur superpose souvent deux sens, et les lectures 3 et 4 sont compatibles.
6. **L'angle de 65° : négatif.**
   - Parmi 47 règles « chronologiques » de trois chutes de la garde, une seule tombe à moins de 0,25° de 64,97°. C'est 65,21° (2,5 km à côté de la tour), alors qu'un cap tiré au hasard en trouve au moins une dans 12 % des cas.
   - La garde reposée sur la lame à Saint-Palais ne donne 65° qu'en mélangeant deux repères (le cap d'E4 compté depuis le nord, puis appliqué depuis la lame). C'est la coïncidence déjà jugée « sans valeur » par A20.
7. **Ni lieu, ni distance, ni repère de l'énigme 12.** Le seul apport possible à la fin de chasse est sémantique : « là où elle n'avait jamais cessé d'être » renvoie à « son rocher » (E1), donc peut-être à « la grande roche » (E12). Cela relève du rapport A55, et ne déplace aucun point.

---

## 1. La leçon exacte

Recadrage de la photo `indice_12_texte_ad_vitam_aeternam.jpg`, lignes 6 à 8 du texte :

> … Là était la dernière clé
> de la quête du Graal. **Tombée par trois fois**, elle était revenue
> là où elle n'avait jamais cessé d'être.

- On lit un **T** majuscule calligraphié, puis « ombée » avec un **é** final accentué : « Tombée ». Ni « Confiée », ni « Tournée ».
- **« Confiée »** vient sans doute d'une contamination par le préambule (« la quête, sans doute, est à confier à d'autres que moi »). L'erreur est corrigée dans `00` et dans la liste des indices. Elle reste dans l'archive du 19 octobre (sans conséquence) et dans le rapport A49 (qui la signalait).
- **Grammaire.** « Tombée » est au féminin et se rapporte à « elle ». L'antécédent le plus naturel est « l'épée », sujet de tout le passage. On peut aussi lire « la dernière clé », mais l'épée *est* cette clé : le sens ne change pas.
- **Ordre du récit.** La phrase vient juste après « le roi avait rejoint les fées, et laissé son épée aux portes d'Avalon », et juste avant « Tout commence et tout s'achève ». Elle fait la jonction entre la mort d'Arthur et la fin de la quête.

---

## 2. Ce que dit l'auteur

| Réf. | Question → réponse (abrégées ; citations exactes entre guillemets) | Ce que j'en tire |
|---|---|---|
| FAQ03-148 | « Quand l'épée est tombée trois fois, est-ce que c'est toi qui ramasse une et la remet à son rocher aux portes d'Avalon, juste derrière le onzième ? » → « je ne suis pas le narrateur… Donc non. » | Le « non » porte sur l'auteur-narrateur, pas sur le contenu. La lecture « tombée » est déjà admise par les joueurs. |
| FAQ07-136 | « l'épée est tombée trois fois et revient là où elle n'a jamais cessé d'être. Est-elle revenue à la position tracée en énigme une ou est-elle localisée ailleurs ? » → « Là-dessus, je ne pourrais pas vous répondre non plus. » | Refus. Il n'écarte pas la position d'E1. |
| FAQ05-068 | les 3e et 11e permettent-ils de trouver « le lieu géographique où est retournée l'épée » ? → « Les 3eme et 11ème vous rapprochent grandement du trésor. » | Réponse oblique. Il ne dit pas qu'un tel lieu existe, mais il ne le nie pas. Si le lieu du retour était le trésor, ce serait cohérent. |
| FAQ06-210 | « encore » (E1) : l'épée n'a-t-elle « réellement jamais cessé d'être plantée dans le rocher » ? → « vous pouvez faire… tout à fait comme si c'était le cas dans le jeu… pas réellement d'une épée physique. » | Le joueur emploie la formule d'E12 pour l'épée d'E1, et l'auteur l'accepte : « là où elle n'avait jamais cessé d'être » = « dans son rocher ». |
| FAQ01-137 | « Elle est encore dans son rocher » : un vrai rocher ? → « Il s'agit d'une métaphore. Il n'y a pas de rocher à trouver sur la carte du jeu. A ce stade du jeu en tout cas. » | Un rocher pourrait venir plus tard (la grande roche d'E12 ? voir A55). |
| FAQ01-115 | le tracé de l'épée sera-t-il « modifié, déformé » ? → « la réponse est oui. » | L'épée change de tracé. |
| FAQ01-245 | « Le mouvement de l'épée implique-t-il plusieurs tracés » ? → « Pour l'instant, vous n'avez pas plusieurs tracés à faire. » | « Pour l'instant » (FAQ 1) : d'autres tracés de la même épée viendront. |
| FAQ04-063 | le déplacement des quillons implique-t-il celui de l'épée entière ? → « Non. » | Seule la garde se déplace (E4, E7). |
| FAQ03-260 | Sub rosa : lame et pommeau à tracer ? → « Non. Juste la garde. » | Même chose. |
| FAQ03-123 ; FAQ02-200, 03-026 (via A50) | l'épée garde-t-elle sa dimension quand on la déplace ? → « Je ne répondrais pas » ; « trop tôt » | Refus répétés. La longueur de la garde sert plus tard (A50 : 606,5 contre 606,6 km). |
| FAQ07-040 | faut-il distinguer l'épée du rocher et Excalibur ? → selon les auteurs, deux épées ou une seule ; « dans le jeu, vous cherchez Excalibur » | Les deux traditions sont admises : la fusion « épée du rocher = Excalibur » est permise. |
| FAQ04-088 | cherchons-nous le Graal ou l'épée ? → « Vous cherchez le Graal » | L'épée est la clé, pas l'objet de la quête (« la dernière clé de la quête du Graal »). |
| FAQ01-155 ; FAQ03-339 ; FAQ 8 (≈ 24 700, via A33) | « L'épée est capitale… à vous d'en déterminer le sens exact » ; « très importante » ; l'épée réelle et l'épée représentée sont « très utile[s]… pour la dernière énigme » | L'épée sert encore en E12. Cela peut passer par « tombée… revenue », mais pas seulement. |
| FAQ05-124 | lettrine d'*Ad vitam* : « une des 3 colonnes, celle qui tombe dans le calice, n'a pas de socle » → « ça n'a pas d'importance. » | Écarte une lecture picturale de « tombée ». |
| FAQ06-289 | placement du pommeau, des quillons et de la pointe sur les enluminures 1, 3-4, 12 ? → « Non. » | Écarte une « chute » de l'épée peinte sur la planche. |
| FAQ01-111 ; FAQ02-180 (via A52) | « mon inspiration principale ça va être Chrétien de Troyes » ; Chrétien et Geoffroy de Monmouth | Malory et la Vulgate ne sont pas des sources déclarées, mais Montsalvage (Wolfram, E11) montre que l'auteur ne se limite pas à Chrétien. |

Aucune autre réponse des FAQ 1 à 7 ne parle de « tomber », de « trois fois » ni du retour de l'épée.

---

## 3. Inventaire des lectures

### (a) Lectures légendaires

**a1. Excalibur rendue au lac au troisième essai : 50 % comme source de la formule.**
- ***La Mort le roi Artu*** (Vulgate, vers 1230). Arthur, blessé à mort, ordonne à Girflet de jeter Escalibor dans le lac. Girflet le trompe deux fois : il jette d'abord **sa propre épée**, puis **le fourreau**. La troisième fois, il jette Escalibor. Une main sort de l'eau, la saisit et la brandit « trois ou quatre fois » (J. Grisward, « Le motif de l'épée jetée au lac », *Romania* 90, 1969, [Persée](https://www.persee.fr/doc/roma_0035-8029_1969_num_90_359_2702)). Trois objets « tombent » donc au lac. Girflet finit ermite.
- **Malory, *Le Morte d'Arthur*, XXI, 5.** Bédivère cache deux fois l'épée (sous un arbre, puis encore), puis la jette. Une main la saisit, « *shook it thrice and brandished* », et disparaît avec elle ([Standard Ebooks](https://standardebooks.org/ebooks/thomas-malory/le-morte-darthur/text/chapter-21-5)). Le *Stanzaic Morte Arthur* dit aussi « *thrice braundished* » ([UBC](https://faculty.arts.ubc.ca/sechard/344death.htm)).
- **Accord avec le texte.**
  - « Par trois fois » : trois envois à l'eau, et trois moulinets de la main.
  - « Revenue là où elle n'avait jamais cessé d'être » : l'épée rejoint la Dame du Lac qui l'avait donnée. Dans la chasse, c'est la Dame du Lac qui la forge « à même le continent » (E1). L'enluminure 1 la peint dans l'océan, à l'ouest de la carte, **l'épée brandie hors de l'eau** : la scène finale de la légende est placée au début. D'où « Tout commence et tout s'achève ».
  - Le texte d'E9 suit le même épisode. Le roi reçoit un « coup mortel », dit « Adieu mes frères », et le narrateur « jur[e] de garder l'objet tant convoité, et [se] reti[re] » : c'est le rôle du dernier compagnon, Girflet ou Bédivère, qui finit ermite.
- **Désaccords.** L'E12 de l'auteur ne parle pas de lac : le roi « laisse son épée aux portes d'Avalon ». C'est une réécriture assumée, qui transfère l'épée à Avalon, le lieu final. Ni la Vulgate ni Malory ne sont des sources déclarées. Et le détail des deux ruses varie selon les versions (épée et fourreau, ou deux cachettes).
- **Ce que ça apporte.** Rien de géométrique : ni lieu, ni distance, ni angle. C'est la clôture narrative de l'épée, et la justification de « L'épée, depuis toujours ! ».

**a2. L'épée brisée du Graal (Chrétien, continuateurs, Wolfram) : 15 % pour « trois fois » ; voir A52 pour la fissure (25 %).**
- Elle explique bien « **la dernière clé de la quête du Graal** ». Dans la *Deuxième Continuation*, Perceval doit ressouder l'épée brisée pour obtenir les secrets du Graal, et une fêlure reste. Chez Gerbert, il doit revenir réparer l'entaille (A52, § 4.8).
- Le texte le plus proche d'E12 est celui de **Wolfram von Eschenbach**, qui est aussi la source de « Montsalvage » (E11). Dans *Parzival*, livre V, Sigune annonce que l'épée d'Anfortas tiendra au premier coup et se brisera au second. Pour la refaire, il faut « *take the blade where it was born* », à la source Lac près de Karnant, et ne puiser l'eau que là où elle sourd « *beneath the rock* », « *before tis lit by light of dawn* » ([trad. Kline, livre V](https://www.poetryintranslation.com/PITBR/German/ParzivalBookV.php)).
  - Trois échos : retour au lieu de naissance (« revenue là où… » ; E1 : « la lame, née dans le tombeau de Pyrène ») ; eau sous la roche (« les eaux enchantées jusqu'à la grande roche ») ; avant l'aube (« l'endroit m'est apparu au matin »).
- **Limites.** Il n'y a pas de « trois » : l'épée se brise une fois. Et « tomber » ne veut pas dire « se briser ».
- **Ce que ça apporte.** Au mieux un confirmateur sur place : une grande roche d'où sort ou sous laquelle passe l'eau. C'est déjà presque dans le texte (FAQ : la roche est mouillée, l'eau va « jusqu'à la grande roche et au-delà »), et ça ne départage pas les carrefours.

**a3. L'épée du rocher remise dans sa pierre (Robert de Boron, *Merlin*) : 10 %.**
- Arthur tire l'épée à Noël. Les barons exigent de nouvelles épreuves : il la **remet dans la pierre** et la retire à la Chandeleur, à Pâques, puis à la Pentecôte, où il est couronné ([résumés : maryjones.us](https://www.maryjones.us/jce/swordstone.html) ; les fêtes varient selon les versions). Entre deux épreuves, l'épée retourne trois fois « dans son rocher ».
- **Accord.** Cette lecture suit E1 (« Elle est encore dans son rocher ») et FAQ06-210 (« jamais cessé d'être plantée »). La fusion de l'épée du rocher et d'Excalibur est admise (FAQ07-040).
  - Curiosité : la **Chandeleur** est aussi la date dont le lever de soleil, vu du rempart, suit l'axe du ravin du Rebouchet (§ IV.3 de `00`).
- **Limites.** « Remise » n'est pas « tombée ». Le compte (trois ou quatre remises) dépend de la version. Le rapprochement avec la Chandeleur n'est pas une dérivation, les dates des épreuves n'étant pas fixes.

**a4. Les autres « chutes » d'Excalibur chez Malory : 5 %.**
- I, 23 : contre Pellinore, l'épée d'Arthur est « *smote… in two pieces* » ([texte](https://standardebooks.org/ebooks/thomas-malory/le-morte-darthur/text/chapter-1-23)). La tradition y voit l'épée du rocher ; Malory ne le précise pas. Merlin mène ensuite Arthur au lac recevoir Excalibur.
- IV, 10 : « *the sword Excalibur fell out of Accolon's hand to the earth* » ([texte](https://standardebooks.org/ebooks/thomas-malory/le-morte-darthur/text/chapter-4-10)), et Arthur la reprend.
- XXI, 5 : Excalibur jetée au lac.
- Cela fait trois « chutes » possibles, mais c'est une compilation faite après coup. Elle ne vient pas d'une source déclarée et ne donne rien.

**a5. Durendal : 2 %, curiosité.** Avant de mourir, Roland frappe trois fois son épée sur la pierre pour la briser, sans y parvenir (*Chanson de Roland*, laisses 171 à 173). La légende y rattache la Brèche de Roland, dans les Pyrénées (« tombeau de Pyrène »), et l'épée plantée dans le rocher de Rocamadour. C'est le même motif (trois fois, le rocher), mais pas la même épée : « vous cherchez Excalibur » (FAQ07-040).

**a6. Les trois chutes du Christ : 5 %.** Dans le chemin de croix, Jésus tombe aux stations 3, 7 et 9. Cette lecture (H1 du dossier 12, A9) allait avec les « troisième et onzième » lus comme des stations, et elle a été remplacée par les heures de la parabole (A35). Les titres d'E3 et d'E11 (*Ecce homo*, *Consummatum est*) gardent une couleur Passion, mais « Tombée » s'accorde avec l'épée, pas avec le Christ. Coïncidence notée : E7 et E9 sont deux des énigmes de la garde. E3 (Tintagel) ne parle pas de l'épée.

### (b) Lectures internes à la chasse

**b1. La garde posée trois fois, puis revenue sur l'épée d'E1 : 40 %.**

| Pose | Énigme | Tracé | Ce que dit l'auteur |
|---|---|---|---|
| 1 | E1 *In principio* | garde León → Montségur, 606,5 km, sur l'épée entière | « vois l'épée. Elle est encore dans son rocher » |
| 2 | E4 *Rex Dei gratia* | « La Dame du Lac déploya les quillons sur ce chemin royal » : Tintagel → Silchester → Westminster | seuls les quillons bougent (04-063) |
| 3 | E7 *Sub rosa* | « trace la nouvelle garde » : Sainte-Chapelle → Rennes → Lorient | « Juste la garde » (03-260) |
| retour | E11 *Consummatum est* | départ de Saint-Palais, **sur la lame d'E1** (0,2 km, A20), pour **la longueur de la garde** (606,6 contre 606,5 km, A50) | refus sur la conservation de la taille (03-123, 02-200, 03-026) ; refus sur le retour « à la position tracée en énigme une » (07-136) |

- **Accord.** Le compte est juste : il y a exactement trois poses de la garde, et l'épée « tombe » sur la carte comme un point « tombe » sur un tracé. Ce tableau rejoint plusieurs réponses : le tracé « modifié, déformé » (01-115), les « plusieurs tracés » à venir (01-245), les refus de 03-123 et de 07-136.
  - Le retour se fait « là où elle n'avait jamais cessé d'être » : sur l'épée d'E1, qui « est encore dans son rocher » et n'a « jamais cessé d'être plantée » (06-210). En E11, on repart en effet d'un point de la lame, avec la longueur de la garde.
  - E9 réutilise la garde d'E7 (« entre la garde et le royaume ») sans la reposer : ce n'est pas une quatrième chute.
- **Ce que ça apporte.**
  - Une raison narrative de compter E4. Le chemin royal devient la deuxième des trois chutes, alors que son tracé n'est réutilisé nulle part : réponse partielle à FAQ03-115 (A49).
  - Une légende pour la confirmation d'A50 : « L'épée, depuis toujours ! », la traversée finale *est* la garde, reposée sur la lame.
  - Un appui de plus, mais faible, pour Saint-Palais. La lame passait déjà par là (A20) ; la lecture « revenue sur l'épée d'E1 » explique pourquoi le point de départ d'E11 doit être sur la lame.
- **Ce que ça n'apporte pas.**
  - **Pas d'angle** (§ 5) : les trois poses n'ont pas une rotation régulière, et aucune règle simple n'en tire 65°.
  - **Pas de lieu final.** L'épée d'E1 ne passe pas près d'Avalon (la lame est à 7° de longitude à l'ouest). Le « retour » est celui du point de départ d'E11, pas du coffre.
- **Réserve.** « Tombée » est un mot fort pour « déployée » ou « tracée ». La lecture a1 explique mieux le choix du verbe. Les deux peuvent coexister : la formule légendaire, recyclée pour résumer la mécanique de la garde.
- **Note pour A54.** Le § énigme 7 de `00` dit que la nouvelle garde est « parallèle à la première garde ». C'est faux à 13-15° près (A20 : 15,2° ; § V.4 item 1 : 87,1° contre 73,8-74,4°). La nouvelle garde est parallèle au chemin royal (E4), pas à la garde d'E1. Pour la lecture b1, cela veut dire que la troisième pose reprend l'orientation de la deuxième.

**b2. Trois positions ou trois chutes de l'épée peinte : 3 %.** Inventaire de la planche :
- enl. 1 : la Dame du Lac tient l'épée hors de l'eau, et Adam et Ève y figurent la Chute ;
- enl. 6 : un chevalier couronné à quatre pattes, le roi blessé d'E7 ;
- enl. 7 : « HAROLD REX INTERFECTVS EST », un roi qui tombe ;
- enl. 8 : un duel à l'épée, sans épée qui tombe ;
- marge gauche : Arthur tire l'épée du rocher (A8, § 6.3).

Aucune image ne montre une épée qui tombe trois fois. La colonne de la lettrine « qui tombe dans le calice » est sans importance (05-124), et le placement de l'épée centrale sur la grille ne compte pas (06-289). La seule image utile est celle de l'enluminure 1, déjà comptée en a1.

**b3. Trois apparitions de l'épée dans les textes : 3 %.** L'épée apparaît dans E1 (forgée), E5 (« sortit d'un fourreau sang et or une large épée ») et E12 (laissée aux portes d'Avalon) ; le préambule ajoute « l'épée s'offrira à ton bras ». Ce sont des apparitions, pas des chutes, et elles ne servent à aucun calcul.

### (c) Lecture biographique ou historique : Bayard, 3 %

- Le lendemain de Marignan (15 septembre 1515), Bayard aurait adoubé François Ier, puis baisé son épée en lui adressant quelques mots. Le récit est de Symphorien Champier ; des historiens comme J. Heers y voient une légende ([Herodote.net](https://www.herodote.net/Le_bon_chevalier_sans_peur_et_sans_reproche_-synthese-3350.php)). L'accolade abaisse l'épée sur l'épaule, mais je n'ai trouvé aucune source qui fixe trois coups dans ce récit.
- À sa mort (30 avril 1524), Bayard tient la garde de son épée comme une croix.
- Je n'ai trouvé aucun épisode d'une épée de Bayard « tombée trois fois ». L'auteur rappelle qu'il n'est pas le narrateur (03-148).
- Cette lecture n'apporte rien et n'est pas retenue.

### (d) Autres lectures

- **La Table de Winchester (pour A57), curiosité sans valeur.** Le siège 8 est *Bedwere*, Bédivère, celui qui rend l'épée chez Malory. Le siège 11 est *Lucane*, l'autre survivant de Camlann chez Malory. Or l'auteur dit que « huitième et seizième » auraient été incorrects (FAQ 8) et que les troisième et onzième sont les bons. Le siège 3 est Gauen, Gauvain. Je n'en tire rien.
- **« Tombée » et « tombeau ».** La lame est « née dans le tombeau de Pyrène » (E1), et l'épée de Wolfram doit retourner « là où elle est née » (a2). Mais le lieu de naissance, le croisement de la garde et de la lame (42,83 N, 0,94 O, A20), n'a aucun rôle connu. Saint-Palais est sur la lame, 56 km plus au nord. Rien à calculer.
- **« Là » = Avalon.** « Laissé son épée aux portes d'Avalon… Là était la dernière clé » : le lieu où l'épée « n'avait jamais cessé d'être » peut aussi être Avalon même, au sens de la légende, où l'île d'Avalon forge Caliburn chez Geoffroy de Monmouth. C'est cohérent avec la zone finale, mais ce n'est pas un nouvel appui : c'est le même mot « Avalon » (Partie III de `00`, chemin 2).

---

## 4. Ce que chaque lecture apporte à la solution

| Lecture | Conviction | Lieu | Distance | Angle de 65° | Repère d'E12 (clairière, roche, souche, 8 pas) | « là où elle n'avait jamais cessé d'être » |
|---|---|---|---|---|---|---|
| a1 Excalibur rendue au lac au 3e essai | 50 % | — | — | — | — | la Dame du Lac, l'origine (enl. 1) : « tout commence et tout s'achève » |
| b1 garde posée trois fois (E1, E4, E7), revenue en E11 | 40 % | Saint-Palais sur la lame (déjà A20) | longueur de la garde = traversée (déjà A50) | **non** (§ 5) | — | la lame d'E1, « encore dans son rocher » |
| a2 épée brisée du Graal (Wolfram, continuations) | 15 % | — | — | — | confirmateur possible : l'eau sous la grande roche | le lieu de naissance de la lame |
| a3 épée du rocher (Boron) | 10 % | — | — | — | la Chandeleur (déjà au § IV.3), sans dérivation | « son rocher » → la grande roche ? (A55) |
| a4 chutes chez Malory | 5 % | — | — | — | — | — |
| a6 trois chutes du Christ | 5 % | — | — | — | — | — |
| c Bayard | 3 % | — | — | — | — | — |
| b2, b3, a5, d | ≤ 3 % | — | — | — | — | — |

Aucune lecture ne désigne un lieu nouveau, une distance nouvelle, l'angle de 65° ou un repère de l'énigme 12. Les deux principales confirment des éléments déjà en place (l'épée d'E1, Saint-Palais, la longueur de la garde) et donnent un sens à la phrase.

---

## 5. Le test chiffré : les trois chutes donnent-elles 65° ?

**L'idée.** Si la garde « tombe » trois fois en tournant d'un même angle, l'angle de l'ultime traversée en sortirait. C'est l'angle qui manque à E11 (§ V.3 de `00`).

**Méthode.** `scripts/A56_trois_chutes_angles.py` reprend les caps des gardes donnés par A20, une convention à la fois : cap au départ sur la sphère, cap au plus près de Saint-Palais, cap à l'écran. Il essaie les progressions régulières (de a à b en n chutes, puis la 3e chute ou la chute suivante), trois fois l'écart entre deux gardes, la répétition de la dernière rotation et la moyenne. Cela fait 77 valeurs distinctes, dont 47 respectent l'ordre E1 → E4 → E7. Le témoin applique les mêmes règles à 5 000 caps cibles tirés au hasard.

**Les trois poses ne tournent pas régulièrement :**

| Convention | E1 | E4 | E7 |
|---|---|---|---|
| départ | 84,58° | 72,27° (−12,31) | 75,95° (+3,68) |
| au plus près de Saint-Palais | 87,68° | 72,70° (−14,98) | 71,92° (−0,78) |
| écran | 87,09° | 74,06° (−13,03) | 73,80° (−0,26) |

**Résultats :**

| Famille | Coïncidences à ± 0,25° de 64,97° | Hasard (cap tiré au hasard, au moins autant) |
|---|---|---|
| Toutes les règles (77 valeurs) | 2 : 64,91° (E7 → E4, sens inverse) ; 65,21° (E1 → E4 compté pour deux chutes, puis une troisième) | 4 % |
| Règles chronologiques (47 valeurs) | 1 : 65,21°, qui saute E7 | **12 %** |

La seule règle chronologique qui touche ignore E7, donc elle contredit la lecture « trois poses ». Elle arrive à 2,5 km de la tour. Pour toucher la tour à 500 m près, il faut 0,05° (530 m à 607,7 km).

**La garde reposée sur la lame à Saint-Palais** (cap de la lame : 352,46°) :

| Angle appliqué depuis la lame | Cap obtenu | Écart avec 64,97° | Écart à la tour |
|---|---|---|---|
| angle garde E1 × lame (84,8°), même repère | 77,26° | +12,3° | 129 km |
| angle quillons E4 × lame (82,6°), même repère | 75,06° | +10,1° | 107 km |
| cap E4 au départ (72,27°), compté depuis le nord puis appliqué depuis la lame | 64,73° | −0,24° | 2,5 km |
| cap E4 au plus près de Saint-Palais (72,70°), même mélange | 65,16° | +0,19° | 2,0 km |
| cap E7 au plus près de Saint-Palais (71,92°), même mélange | 64,38° | −0,59° | 6,3 km |
| perpendiculaire à la lame | 82,46° | +17,5° | 183 km |

Les variantes cohérentes, où l'angle est mesuré et appliqué dans le même repère, manquent de 10 à 17°. Celles qui approchent mélangent deux repères. Elles dépendent en plus de l'endroit où l'on mesure le cap d'E4 : il varie de 72,3° à Tintagel à 75,9° à Westminster. C'est la coïncidence « 72,5° = cap des quillons d'E4 » déjà notée par A20, et jugée sans valeur parce que sa famille de tests donne 2 coïncidences pour 2,7 attendues. **Verdict : négatif.** « Tombée par trois fois » ne fournit pas la règle de l'angle.

---

## 6. Conclusion

- **Le sens.** « Tombée par trois fois, elle était revenue là où elle n'avait jamais cessé d'être » est d'abord **la fin d'Excalibur dans la légende**. Elle est rendue au lac au troisième essai (Girflet dans la Vulgate, trois objets jetés ; Bédivère chez Malory, trois allers à l'eau) et retourne à la Dame du Lac, qui l'avait forgée. L'enluminure 1 montre cette Dame l'épée hors de l'eau, dès le début, d'où « Tout commence et tout s'achève ».
- **Le double sens.** Dans la mécanique de la chasse, la phrase résume très probablement le **parcours de la garde** : posée trois fois (E1, E4, E7), elle « revient » en E11 sur l'épée d'E1, puisqu'on part de Saint-Palais, sur la lame, pour la longueur exacte de la garde. C'est la légende de la confirmation d'A50, et elle donne à E4 un rôle narratif compté.
- **L'apport.** Aucune lecture ne produit de lieu, de distance, d'angle ou de repère de terrain. Le test des « trois chutes » sur les caps est au niveau du hasard (12 %). « Là où elle n'avait jamais cessé d'être » renvoie au mieux à « son rocher » (E1), qu'on peut rapprocher de « la grande roche » (E12) : cela relève d'A55.
- **Bilan.** Le lien transversal n° 3 est expliqué comme confirmation narrative, pas comme dérivation. Il ne change aucun pourcentage de la chaîne.

---

## 7. Ce qu'il faudrait changer dans `00`

*(Rien n'a été modifié ici.)*

1. **§ V.4, item 3.** Remplacer le texte actuel par :
   « **« Tombée par trois fois » (E12) — expliqué comme confirmation (rapport A56).** La leçon « Tombée » est vérifiée sur la photo. Deux sens se superposent : (1) la fin d'Excalibur, rendue au lac au troisième essai (Girflet dans la *Mort Artu*, qui jette sa propre épée, puis le fourreau, puis Escalibor ; Bédivère chez Malory), qui retourne à la Dame du Lac qui l'avait forgée, celle que l'enluminure 1 montre l'épée hors de l'eau (« tout commence et tout s'achève ») ; (2) la garde posée trois fois (E1, E4, E7), puis reposée en E11 sur la lame d'E1 (Saint-Palais à 0,2 km) pour sa longueur exacte (606,5 / 606,6 km). Aucune règle « trois chutes » ne donne l'angle de 65° (12 % par hasard) ; aucun lieu ni repère nouveau. »
   On pourrait ensuite faire passer ce point du § V.4 (« à explorer ») au § V.3 ou à la partie VI (« fils cachés »), comme élément expliqué.
2. **Énigme 11, paragraphe « Une confirmation par l'épée ».** Ajouter à la fin : « C'est aussi le sens de « Tombée par trois fois, elle était revenue là où elle n'avait jamais cessé d'être » : posée trois fois (énigmes 1, 4 et 7), la garde repart, dans l'énigme 11, d'un point de la lame d'E1 (rapport A56). »
3. **Énigme 4, « Ce qu'on garde ».** Ajouter une puce : « **Le chemin royal est la deuxième des trois « chutes » de l'épée** (E12 : « Tombée par trois fois »), entre E1 et E7 : un rôle narratif, pas géométrique (rapport A56). »
4. **§ IV.1, « Pour situer ».** Ajouter, pour le lecteur qui découvre : « « Tombée par trois fois » rappelle la mort d'Arthur dans les romans : le roi ordonne à son dernier compagnon (Girflet dans la *Mort le roi Artu*, vers 1230 ; Bédivère chez Malory, 1485) de jeter Excalibur dans un lac ; le chevalier n'obéit qu'à la troisième fois, et une main sort de l'eau pour reprendre l'épée. L'épée retourne ainsi à la Dame du Lac, qui l'avait donnée. »
5. **Annexe A, Personnages.** Ajouter **Girflet** (compagnon d'Arthur qui, dans la *Mort le roi Artu*, jette Excalibur au lac et finit ermite) et **Bédivère** (même rôle chez Malory ; siège 8, *Bedwere*, de la Table de Winchester).
6. **Énigme 7, « Le résultat » (pour A54).** « Elle est parallèle à la première garde » contredit A20 (15,2°) et le § V.4, item 1 (87,1° contre 74°). Écrire « parallèle au chemin royal de l'énigme 4 » si A54 le confirme, sinon « presque perpendiculaire à la lame ».
7. **Aucun pourcentage à changer.** Ne pas présenter « Tombée par trois fois » comme une piste pour l'angle de 65° : c'est testé et négatif.

---

## 8. Limites

- La FAQ 8 n'a pas été relue en entier : seules ses citations dans A31, A33 et A52 ont servi. Une réponse sur « tombée » ou « trois fois » a pu échapper.
- Le texte en ancien français de la *Mort Artu* n'a pas été lu. Le détail des trois jets (épée de Girflet, fourreau, Escalibor) vient de Grisward (1969) ; d'autres résumés parlent seulement de deux retours mensongers. Pour Malory et Wolfram, j'ai lu des éditions anglaises en ligne (Standard Ebooks, trad. Kline).
- Les caps des gardes viennent d'A20 et n'ont pas été recalculés. Le test du § 5 dépend de la liste de règles choisie. Une règle plus tordue trouverait 65°, mais elle ne vaudrait pas mieux que le hasard.
- Les pourcentages sont des degrés de conviction, pas des probabilités calculées.
- **Emplacement.** Ce rapport et son script sont écrits dans le worktree de la session (`.claude/worktrees/dazzling-chebyshev-c77c90/solutions/travail/`), dont la branche part du commit « init ». Les fichiers lus (00, A20, A49, A50…) sont ceux de la branche main (commit 4f70b9c). Il faudra recopier les deux fichiers dans `solutions/travail/` sur main.
