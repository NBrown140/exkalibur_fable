# A14 — Énigme 9 (*Noli me tangere*) : avocat du diable

Établi le 15 octobre 2026. Ce rapport met à l'épreuve la solution retenue dans `solutions/09_noli_me_tangere.md` :

- narrateur = Bayard ;
- croisée = nouvelle garde × royaume, en forêt de Camors ;
- avant-dernier C = Chartres.

Sources : brief, texte et photos de l'énigme 9, solutions 05, 06, 07, 11, rapports A1 et A3, FAQ 1 à 7 (`faq_1_a_7_transcription.txt`) et FAQ 8. La FAQ 8 provient du fichier `outils_scratch/faq8.txt` du dépôt `guuigs/exkalibur`, qui est une transcription automatique. Seul ce fichier de transcription a été lu dans ce dépôt. Les dossiers `exkalibur` et `exkalibur_astra` n'ont pas été consultés.

Les scripts sont dans le scratchpad, sous `e9/` :

| Script | Rôle |
|---|---|
| `geo.py` | Croisées et points « vers l'Est » |
| `circ.py` | Variante du royaume en cercle |
| `wd2.py`, `wd3.py`, `filt.py` | Recensement Wikidata le long de l'arc de 341 km |
| `misc.py` | Comparaison « plein est » et distance à la ligne d'E11 |

Les distances sont géodésiques (WGS84, geographiclib). La distance des 4 C vaut **D = 341,43 km** : Clermont → Cluny → Cîteaux → Clairvaux. Selon le point pris pour Clermont, elle varie de 340,95 à 341,43 km.

---

## 0. Verdicts en bref

| Élément | Confiance avant | Confiance révisée | Verdict |
|---|---|---|---|
| Narrateur = Bayard | 70 % | **60 %** | Aucun des candidats testés ne survit aux contraintes des FAQ. Bayard reste le seul compatible, mais trois points affaiblissent l'argumentaire (§1.3). |
| Croisée = garde E7 × Carnac–Stonehenge (47,8313 N, −3,0060 E) | 60 % | **60 %** | C'est la seule variante où les deux segments se croisent réellement. Les alternatives ne mènent à aucun C notable. |
| Avant-dernier C = Chartres | 55 % | **60 %** | Chartres est le C de loin le plus notable de la bande ±1 %, avec un écart de −0,03 %. La lecture « plein est strict » ne donne que des communes obscures, ce qui ressemble à du hasard. Deux réserves : la lettrine et la FAQ 8 (§4). |
| Chambord (rival principal) | 20 % | 20 % | Distance −0,38 %, azimut 92°, château contemporain du narrateur. Aucun appui de la lettrine. |
| Cravant | 35 % | **≤ 5 %** | Courbouzon, tout aussi obscur, fait mieux pour le plein est géodésique : ce type de concordance s'obtient par hasard. |

---

## 1. Le narrateur : Bayard est-il unique ?

### 1.1 Les contraintes éliminatoires (FAQ)

| Code | Contrainte | Source |
|---|---|---|
| H | Homme | FAQ07-225 |
| I | Aurait pu faire imprimer de son vivant, donc après 1450 | FAQ05-057, FAQ06-241 |
| M | « Un millénaire » après la mort du roi, avec environ 100 ans d'écart toléré au maximum : vers 1480–1600, au mieux avant 1548 si la plus haute tour est Lincoln | FAQ03-006, FAQ07-060, FAQ06-082 |
| Desc | A eu des enfants | FAQ07-029 ; FAQ 8 : « a eu un ou des enfants ? Oui » |
| St | Statue réelle | FAQ07-265 |
| Rue | Rues prénom + nom en France | FAQ06-249, FAQ07-047 |
| Éc | Enseigné à l'école | FAQ06-281, FAQ07-211 |
| Pur | Pur, consensus, bonne publicité, pas « bienheureux » au sens strict | FAQ06-116, FAQ07-235, FAQ07-026 |
| Vie | A donné sa vie pour sa cause | FAQ06-128 |
| Lâche | A subi des actes lâches | FAQ07-119 |
| Mét | « Métier » assez commun, modernisé ; plusieurs métiers, connu surtout pour l'un | FAQ06-051, FAQ07-081 ; FAQ 8 |
| Arth | Lien très fort avec le mythe arthurien ; un texte arthurien médiéval majeur l'a fortement inspiré | FAQ07-140, FAQ04-116 |
| Lum | Le combat de sa vie lui a coûté sa « gardienne de lumière » | FAQ05-104 |
| 1er | Personnage de premier ordre | FAQ07-077, FAQ07-140 |

### 1.2 Confrontation des candidats

Légende : ✓ compatible, ✗ éliminatoire, ~ discutable.

| Candidat | H | I | M | Desc | St | Rue | Éc | Pur | Vie | Lâche | Mét | Arth | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Bayard** (v. 1476–1524) | ✓ | ✓ (hypothétique, il n'a rien écrit) | ✓ (973–987 ans) | ✓ (Jeanne Terrail) | ✓ | ✓ | ✓ | ✓✓ | ✓ | ✓✓ | ✓ (homme d'armes, aujourd'hui militaire) | ~ | **Seul survivant** |
| Jeanne d'Arc | **✗** | **✗** (1431) | **✗** (≈ 890 ans) | **✗** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ~ | ✓ (Merlin) | Éliminée |
| Du Guesclin (1320–1380) | ✓ | **✗** | **✗** (≈ 840 ans) | ~ (pas de descendance légitime) | ✓ | ✓ | ✓ | ~ | **✗** (mort de maladie) | ✗ | ✓ | ✓ (« dixième Preux ») | Éliminé |
| Jacques de Molay (†1314) | ✓ | **✗** | **✗** | **✗** (moine) | ~ | ✓ | ✓ | ~ | ✓ | ✓✓ (13/10/1307) | ✗ | ~ (Templiers et Graal) | Éliminé |
| Godefroy de Bouillon (†1100) | ✓ | **✗** | **✗** | **✗** | ✓ | ✓ | ✓ | ~ | ✗ | ✗ | ✗ | ~ | Éliminé |
| Chrétien de Troyes (XIIᵉ s.) | ✓ | **✗** | **✗** | ? | ~ | ✓ | ✓ | ✓ | **✗** | ✗ | ~ | ✓✓ | Éliminé |
| Thomas Malory (†1471) | ✓ | **✗** (Caxton imprime en 1476–1485, après sa mort) | ~ (≈ 930 ans) | ✓ | ✗ | ✗ | ✗ | **✗** (viol, vols) | ✗ | ~ | ✗ | ✓✓ | Éliminé |
| Bertrand de Born (XIIᵉ s.) | ✓ | **✗** | **✗** | ✓ | ✗ | ~ | ✗ | ✗ | ✗ | ✗ | ✗ | ~ | Éliminé |
| Roland (†778) | ✓ | **✗** | **✗** | **✗** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓✓ (Ganelon) | ✓ | ~ | Éliminé ; quasi légendaire |
| Thomas More (1478–1535) | ✓ | ✓✓ | ✓✓ (998 ans) | ✓ | ✓ | ~ | ~ | **✗** : saint, donc béatifié en 1886 (FAQ07-026) | ✓✓ | ✓✓ (parjure de Rich) | ✓✓ (juriste) | ✗ | Éliminé par 07-026 et Arth |
| Cervantès (1547–1616) | ✓ | ✓✓ | ~ (≈ 1 070 ans) ; Lincoln effondrée, donc E8 tomberait | ✓ | ✓ | ✓ | ✓ (espagnol) | ✓ | **✗** | ✓ (trahi par Blanco de Paz) | ✓ | ✓✓ (Don Quichotte, « dernier chevalier ») | Éliminé : Vie, date |
| Rabelais (v. 1494–1553) | ✓ | ✓✓ | ✓ | ✓ (enfants naturels) | ✓ (Chinon) | ✓ | ✓ | **✗** (pas un « pur ») | **✗** | ~ | ✓✓ (médecin) | ✓ (*Chroniques gargantuines* : Gargantua créé par Merlin pour Arthur) | Éliminé : Vie, Pur |
| Louis de La Trémoille (1460–1525, « chevalier sans reproche ») | ✓ | ✓ | ✓ | ✓ | ? | ✗ | ✗ | ✓ | ✓ (Pavie) | ~ | ✓ | ~ | Éliminé : pas de premier ordre |
| Gaston de Foix (1489–1512) | ✓ | ✓ | ✓ | **✗** | ✓ | ~ | ~ | ✓ | ✓ | ~ | ✓ | ~ | Éliminé : descendance |
| Étienne Dolet (1509–1546, imprimeur brûlé) | ✓ | ✓✓ | ✓✓ | ✓ | ~ (statue fondue) | ✓✓ | ~ | ✓ | ✓✓ | ✓ (dénonciations) | ✓✓ | **✗** | Éliminé : Arth, premier ordre |
| Colomb, Copernic, Maximilien Iᵉʳ, Henri II, Léonard de Vinci | voir A1 ; Léonard : pas de descendance | | | | | | | | | | | | Éliminés |

**Conclusion.** Bayard reste le seul candidat compatible avec toutes les contraintes éliminatoires. Cette unicité porte toutefois sur un ensemble de candidats fini : elle ne démontre pas qu'aucun autre personnage ne conviendrait.

### 1.3 Faiblesses de Bayard (révisées)

1. **Arth (FAQ04-116).** Il faut un *texte* arthurien médiéval majeur qui l'ait « fortement inspiré ». Aucun n'est documenté pour Bayard.
2. **FAQ 8 affaiblit deux arguments de A1.**
   - « Dans l'intro, “le dernier d'entre eux”… élément de sa biographie ? — Ça fait partie de la fiction de la quête. » La phrase du préambule ne prouve donc rien.
   - « Le dernier chevalier est-il le dernier chevalier de l'époque du narrateur ? — C'est le dernier que le narrateur a pu connaître. Euh… Non, pas exactement. » Et : « lien entre le dernier chevalier et le narrateur ? — je ne pourrais pas répondre ».
   - L'équation « dernier chevalier = narrateur », sur laquelle reposent E11 (angle vers le château Bayard) et FAQ07-222, n'est donc pas confirmée. La formulation « le dernier que le narrateur a pu connaître » suggère même deux personnes distinctes. **C'est le risque majeur** pour la chaîne E9/E11.
3. **Une piste « auteur ou artiste » circule dans la FAQ 8.** Plusieurs joueurs posent des questions qui supposent un auteur ou un artiste : « une de ses œuvres », « connu des écoliers dans une autre matière que l'histoire », « remplir un Zénith par son talent », « couronne de laurier », « humaniste ». L'auteur refuse de répondre à toutes, ce qui ne prouve rien. FAQ06-038 parle de « talent artistique » dans la question, et l'auteur répond « il a trouvé son combat ». Ce n'est pas un démenti.
4. **Le couple honte/gloire.** C'est « l'aide la plus précieuse de la chasse » (FAQ05-009). Pour Bayard, il reste flou : Mézières, Marignan ou le 30 avril 1524. Aucun de ces jours n'a la force d'évidence que l'auteur suggère.

---

## 2. « Vers l'Est » : direction stricte ou générale ?

Depuis la croisée de Camors (47,8313 N, −3,0060 E), on a recensé tous les objets Wikidata situés dans la bande 341,43 km ± 1 % (338,0–344,8 km), entre les azimuts 60° et 120°. La méthode : 33 requêtes `wikibase:around` de 8 km de rayon, espacées de 2° d'azimut, soit 4 984 objets récupérés. Dans la bande, on trouve **2 101 objets, dont 42 dont le libellé commence par C**, et environ 19 communes en C.

Les C notables sont classés par nombre de liens Wikipédia (sl), qui sert d'indicateur de notoriété :

| C | Distance | Écart | Azimut | sl | Distance au point « plein est » géodésique / loxodromique |
|---|---|---|---|---|---|
| **Chartres** (ville ; cathédrale à −0,03 %) | 341,3 | **−0,03 %** | 76,7° | **104** (cathédrale : 73) | 79 / 69 km |
| **Chambord** (commune ; château 340,1 km, sl 55) | 340,3 | −0,33 % | 92,4° | 50 | 14 / 24 km |
| Caudebec-lès-Elbeuf | 338,1 | −0,97 % | 60,0° | 44 | — |
| Cierrey, Croth, Cailly-sur-Eure, Cherisy… (Eure) | | ±0,9 % | 63–71° | 40–43 | — |
| Châtillon-sur-Cher, Chémery, Couffy (Loir-et-Cher) | | +0,03 à +0,8 % | 97–99° | 34–40 | — |
| Champhol, Corancez, Challet (banlieue de Chartres) | | | 75–78° | 35–39 | — |
| **Courbouzon** (Loir-et-Cher) | 341,2 | −0,07 % | **90,5°** | 35 | **2,9 km** / 13 km |
| Charsonville | 343,1 | +0,50 % | 86,5° | 35 | 21 / 11 km |
| **Cravant** (Loiret) | 342,8 | +0,40 % | 88,3° | 32 | 10 / **1,5 km** |

Hors bande (vérification) :

| C | Distance | Écart |
|---|---|---|
| Châteaudun | 324,6 km | −4,9 % |
| Cléry-Saint-André | 356,3 km | +4,4 % |
| Cheverny | 337,3 km | −1,2 % |
| Chaumont-sur-Loire | 317,0 km | −7,1 % |
| Chenonceau | 311,8 km | −8,7 % |
| Chinon | 255,2 km | −25 % |

### Analyse

- **Lecture « plein est strict ».** Chaque convention désigne une commune obscure différente. Le point géodésique à 90° tombe à 2,9 km de Courbouzon ; le point loxodromique (même latitude) tombe à 1,5 km de Cravant. Avec environ 19 communes en C dans la bande, il est presque garanti qu'une commune en C se trouve à quelques kilomètres de n'importe quel point de l'arc. **Ces concordances ne sont donc pas informatives.** Elles contredisent aussi la FAQ 8, selon laquelle « vous êtes très nombreux à avoir identifié […] l'avant-dernier C » : un lieu trouvé par beaucoup de joueurs doit être célèbre.
- **Lecture « direction générale ».** La rose des vents du jeu a 8 branches, et III = Est. En 8 secteurs, l'Est couvre 67,5° à 112,5°. Chartres (76,7°) et Chambord (92,4°) y sont tous deux. Le texte d'E7 joue déjà sur « l'Orient » ; « vers l'Est » s'accorde naturellement avec une direction approximative.
- **Notoriété.** Les deux seuls C de premier plan dans la bande sont Chartres (sl 104, cathédrale classée au patrimoine mondial de l'UNESCO) et Chambord (sl 50/55). Chartres a l'écart de distance le plus faible de tous les C : −0,03 %. L'écart reste entre −0,02 et −0,34 % pour toutes les variantes de Carnac (Ménec, bourg, Kermario) et de garde (Rennes, Lorient).
- **Verdict.** **Chartres > Chambord ≫ Courbouzon ≈ Cravant.** Chambord n'est meilleur que sur l'azimut. Son seul atout propre est d'être un château masculin et contemporain du narrateur (§4.3).

---

## 3. Autres croisées « entre la garde et le royaume »

La FAQ05-160 (« faut-il que la garde et le royaume se touchent ? ») a reçu un NRP. La variante retenue est la seule où **les deux segments se croisent réellement**, sans prolongement. Camors est à la fois entre Rennes et Lorient sur la garde et entre Carnac et Stonehenge sur le royaume.

| Variante | Croisée | Vers l'Est à 341 km | C notable à ±1 % (60–120°) | Verdict |
|---|---|---|---|---|
| **Garde E7 (Sainte-Chapelle → Rennes / Lorient) × Carnac–Stonehenge** | 47,8313, −3,0060 (Camors) | 47,74, 1,55 | **Chartres**, Chambord | Retenue |
| Garde E7 passant par Dol × Carnac–Stonehenge | 48,449, −2,800 | 48,36, 1,81 | Aucun (Cléry +1,3 %) | Rejetée |
| **Garde E1 León–Montségur** × Carnac–Stonehenge, royaume prolongé d'environ 550 km vers le SSO à travers le golfe de Gascogne | 42,666, −4,551 (Palencia) | 42,59, −0,39 (Huesca) | Castet, Chimillas, Cuarte (sl < 40), cathédrale de Lescar (+0,7 %, nom en « N.-D. ») ; pas San Juan de la Peña ni Jaca | Rejetée : royaume artificiellement prolongé, aucun C notable |
| Lame Valence–Urquhart × Carnac–Stonehenge | 49,753, −2,349 (Manche) | 49,66, 2,38 | Aucun en C notable | Rejetée ; ce n'est pas une « garde » |
| Quillons E4 Tintagel–Westminster × Carnac–Stonehenge | 51,222, −1,810 (à 5 km de Stonehenge) | 51,12, 3,07 (près de Bruges) | Comines (+0,2 %), abbaye de Corbie (−0,7 %, az. 114°) | Rejetée : la croisée est sur le royaume lui-même, Corbie trop au sud |
| Garde E7 × Tintagel–Westminster ; garde E1 × garde E7 | Pas d'intersection en Europe | — | — | Impossible |
| Royaume = cercle de diamètre Carnac–Stonehenge, garde E7 | (a) 48,423, −0,104 ; (b) 47,702, −3,589 | (a) Champagne ; (b) 47,61, 0,95 | (a) aucun C notable ; (b) Château-Renault (−0,9 %), médiocre | Rejetée |

**Conclusion.** Aucune croisée alternative ne produit de C notable à ±1 %. La croisée de Camors se trouve aussi « à travers les bois » (forêt de Camors), ce qui est cohérent avec E7. Elle reste donc la seule lecture productive, sans être prouvée : 60 %.

---

## 4. « Avant-dernier C » et labyrinthe → Chartres : le soutien des FAQ

### 4.1 Pour Chartres

- **FAQ05-050.** « Labyrinthique affaire. Ce dédale […] m'approche-t-il du narrateur ? — *Vous vous approcherez d'un endroit, mais pas du narrateur.* » Le labyrinthe désigne donc un **lieu**. C'est le seul labyrinthe connu du parchemin : la lettrine N, bleu royal tirant vers le violet (FAQ03-046).
- **Le schéma des lettrines.** Les lettrines illustrent le lieu de leur énigme : menhirs pour Lux (Carnac/Stonehenge), rose pour Sub rosa. Un labyrinthe circulaire désigne d'abord **Chartres**, le labyrinthe de pavement circulaire le plus célèbre, de 1200 environ. FAQ02-102 : il « peut y avoir un lien » entre la lettrine et l'énigme. FAQ01-233 : les lettrines « ont toute leur place ».
- **Distance.** L'écart est de −0,03 %, et Chartres est le C le plus notable de toute la bande.
- **Notoriété.** La FAQ 8 indique que les joueurs sont « très nombreux » à avoir trouvé l'avant-dernier C.
- **Cohérence avec E10.** La nappe d'E10 reprend le vitrail du Zodiaque de Chartres. FAQ07-200 dit que l'avant-dernier C ne donne pas d'indication sur le château de la gardienne : il y a une crypto, « mais je ne pourrais pas dire à quoi c'est lié ». Cette réponse est neutre, voire une réticence révélatrice.
- **FAQ03-061.** « Vous avez trouvé tous les C jusqu'à l'avant-dernier. Il en reste deux » : cohérent avec Chartres en 5ᵉ position.

### 4.2 Contre Chartres, ou points non démontrés

1. **La lettrine n'est pas un pavement.** Elle montre un tambour cylindrique en relief, avec 5 ou 6 anneaux de murets et un grand vide central, et non le pavement plat à 11 circuits et rosace de Chartres. Les retournements dans l'axe et l'entrée axiale rappellent le type chartrain, mais l'image est stylisée. La FAQ 8 confirme ailleurs les « prises de liberté de l'illustratrice » (lettrine d'*Ad vitam*). La FAQ05-050 ne nomme pas la lettrine : « grec », « fait des manières », « tient de la tige » évoquent des typologies (crétois, etc.). Le lien lettrine → Chartres est **probable, non prouvé**.
2. **La FAQ 8 sur l'ultime traversée.** Au joueur qui craint de ne pas « survoler un dernier C », l'auteur répond : « il me semblerait important que vous […] passiez tout proche d'un **avant-dernier C** ». Prise à la lettre, la traversée d'E11 doit passer près de l'avant-dernier C. Or la ligne Saint-Palais → Avalon passe à **439 km de Chartres**, 354 km de Chambord et 374 km de Cravant. Il s'agit très probablement d'un lapsus, ou d'une erreur de la transcription automatique : la question portait sur le *dernier* C, et FAQ06-252 dit qu'on « passe dessus » le dernier. Mais si ce n'est pas un lapsus, **toute la chaîne E9/E11 est incohérente** et l'un des deux maillons est faux. À signaler.
3. **L'argument « on y boit le vin de messe » de 09 est invalide.** La FAQ07-280 exclut explicitement le dernier et l'avant-dernier C de la question (« à l'exception du dernier et avant-dernier C… vous pouvez sûrement boire à chaque fois »). L'argument du vin ne vaut que pour les 4 C et doit être retiré de 09.
4. **Le genre.** FAQ03-100 : le masculin de « l'avant-dernier C », après le féminin des 4 C, « n'est pas une erreur ». Si ce masculin désigne la *nature* du lieu (un château, un lieu), il favoriserait Chambord (« le château ») plutôt que Chartres (une ville, une cathédrale). Contre-argument : la lettre C est grammaticalement masculine, et c'est le féminin des 4 C qui est marqué. FAQ04-190 n'éclaire rien ; l'auteur s'excuse de son orthographe.
5. **FAQ06-056.** Le narrateur ne s'est pas réellement rendu à la croisée ni à l'avant-dernier C. C'est neutre : Bayard n'a pas de lien connu avec Chartres, et Chambord, commencé en 1519, aurait pu être visité par lui. Ce point est très légèrement favorable à Chartres.

### 4.3 Bilan Chartres / Chambord

| Critère | Chartres | Chambord |
|---|---|---|
| Distance | **−0,03 %** | −0,38 % |
| Est (rose à 8 secteurs) | ✓ (77°) | ✓✓ (92°) |
| Lettrine labyrinthe | **✓** | ✗ |
| Notoriété | ✓✓ | ✓ |
| Masculin (FAQ03-100) | ~ | ✓ |
| Lien avec la chasse | Vitrail d'E10 | François Iᵉʳ (adoubé par Bayard) |

→ **Chartres 60 %, Chambord 20 %, autres 20 %** (dont l'éventualité d'une croisée fausse).

---

## 5. Recommandations

1. **Corriger 09.** Retirer l'argument du vin (FAQ07-280) et ramener Cravant à ≤ 5 %. Citer Courbouzon, qui montre qu'une concordance « plein est » s'obtient par hasard.
2. **Vérifier la FAQ 8 sur le « survol de l'avant-dernier C ».** Écouter l'enregistrement original pour trancher entre lapsus et sens littéral. Si le sens est littéral, il faut revoir Montsalvage ou l'angle d'E11, ou bien l'avant-dernier C.
3. **Ré-examiner l'équation « dernier chevalier = narrateur » (FAQ 8).** C'est la faiblesse la plus sérieuse de l'identification de Bayard et de la chaîne E11.
4. Chercher dans les sources sur Bayard (Champier 1525, *Loyal Serviteur*) une lecture arthurienne attestée (FAQ04-116). Sans elle, le score de 60 % reste plafonné.
