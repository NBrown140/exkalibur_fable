# A4 — 07 « Sub rosa » : résolution proposée (14 octobre 2026)

Sources utilisées : `BRIEF_contexte.md`, `liste_12_indices_excalibur.md` (sections 04 et 07), `faq_1_a_7_transcription.txt`, les photos `indice_07_texte_sub_rosa.jpg` et `enluminure_06_r3_droite_tente_cerf_balance.jpg`, Wikipedia (« Bayeux Tapestry tituli ») et la transcription Bibliotheca Augustana. Les géocodages viennent de Nominatim (OSM). Calculs géodésiques : WGS84, `geographiclib`, sans rien d'autre (scripts dans le scratchpad de session, `a4/g.py`, `e6.py`, `e7*.py`). Rien n'a été lu dans `exkalibur/` ni dans `exkalibur_astra/`.

## Résumé

| Élément | Proposition | Confiance |
|---|---|---|
| `Bayeux Evad.Ecfv` | **E**t **V**enerunt **A**d **D**ol. **E**t **C**onan **F**uga **V**ertit, la légende de la scène 18 de la tapisserie de Bayeux | 95 % |
| « la déroute devant le Conquérant » | Fuite de Conan II de Dol vers **Rennes** (REDNES, scène 18). C'est la motte peinte sur l'enluminure entre « …TIT » et « HIC MILITES ». | 75 % |
| « le lieu très saint » | **Sainte-Chapelle (Paris)** : la droite Tour de Londres → Battle passe à 1,7–1,95 km d'elle, à 342 km. | 65 % (dépend d'E6) |
| « la nouvelle garde » | Droite **Sainte-Chapelle → Rennes → Brocéliande (Paimpont) → forêt de Camors → Lorient** | 70 % |
| « s'achève à l'Orient » | **Lorient** (« L'Orient », nom d'origine de la ville, 1666). La droite passe à **0,35 km** de l'hôtel de ville, à 441 km du départ, puis sort en mer aussitôt. | 70 % |
| « les bois qui mènent à la cité de l'Autre Monde » | Forêt de Brocéliande / Paimpont, porte de l'Autre Monde arthurien. Variante : forêt de Camors, dernier bois avant Lorient. | 50 % |

## 1. Complétion de « Evad.Ecfv »

Titulus officiel (Wikipedia, « Bayeux Tapestry tituli » ; transcription Augustana) :

- Scène 16 : HIC WILLEM[US] DUX ET EXERCITUS EIUS VENERUNT AD MONTE[M] MICHAELIS (le **Mont-Saint-Michel** est bien représenté).
- Scène 17 : ET HIC TRANSIERUNT FLUMEN COSNONIS / HIC HAROLD DUX TRAHEBAT EOS DE ARENA.
- **Scène 18 : ET VENERUNT AD DOL ET CONAN FUGA VERTIT, puis REDNES** (la motte de Rennes).
- Scène 19 : HIC MILITES WILLELMI DUCIS PUGNANT CONTRA DINANTES.
- Scène 20 : ET CUNAN CLAVES PORREXIT (Conan remet les clés de Dinan, de lance à lance).

Les initiales donnent E·V·A·D · E·C·F·V, une correspondance exacte de huit lettres. Le point placé après « Evad » coïncide avec la coupure « …AD DOL. ET CONAN… ». Cette complétion répond à FAQ03-256 (« une traduction, non ; une complétion, oui »). Elle mérite **95 %** : la seule réserve tient à l'absence de confirmation officielle.

**Lecture de l'enluminure** (recadrage du coin de la tapisserie peinte) : « …TIT : » (fin de VERTIT), puis une motte surmontée d'une tour et d'une passerelle, enfin « HIC MILITES » (FAQ03-071). Un cavalier à gauche va vers la motte ; à droite, un cavalier armé d'une lance et un poteau amorcent la scène de Dinan. La motte se trouve donc exactement **à la place de REDNES**, et le mot REDNES a été **omis** (sub rosa : le nom reste caché). D'après l'Inrap, la ville y apparaît comme « une motte couronnée d'une enceinte équipée d'une tour » : c'est la motte comtale de Rennes.

Sur la tapisserie, la déroute se lit de gauche à droite : prise de Dol, fuite de Conan (FUGA VERTIT), Rennes, puis Dinan.

## 2. Géographie de la déroute et choix du point de passage

Coordonnées : Dol (cathédrale) 48.5497, −1.7584 ; Rennes (cathédrale Saint-Pierre) 48.1116, −1.6834 ; Dinan (château) 48.4510, −2.0437.

- Dol → Rennes : environ 49 km plein sud (le seul trajet de Conan qui suive l'ordre de la tapisserie).
- Rennes → Dinan : environ 52 km vers le nord-ouest.

La « déroute » est un **lieu** : FAQ03-095 accepte « passe par la déroute ». L'enluminure met en avant **Rennes**, la seule motte copiée. Les droites tirées depuis la Sainte-Chapelle par chacun des trois points donnent ceci :

| Droite depuis la Sainte-Chapelle par… | Azimut de départ | Points remarquables à moins de 3 km sur le prolongement |
|---|---|---|
| **Rennes** | −104,0° (OSO) | **Paimpont / Brocéliande 0,9–1,0 km ; forêt de Camors 0,2–0,3 km ; Lorient (hôtel de ville) 0,35 km** |
| Dol | −94,9° | Huelgoat 1,8 km ; Yeun Elez (« porte de l'Enfer ») 3,0 km. Aucun « Orient ». |
| Dinan | −96,3° | Rien d'intéressant à moins de 8 km (Douarnenez 8,5 km ; baie des Trépassés 8 km) |

D'autres départs ont été testés : Mont-Saint-Michel, Sainte-Anne-d'Auray, Chartres. Aucun n'aboutit à un lieu nommé « Orient ». Le Mont-Saint-Michel passant par Rennes ou par Dol part vers le sud ou l'ouest, jamais vers l'est.

## 3. Le lieu très saint (rappel d'E6, vérifié ici)

Tour de Londres (51.5081, −0.0759) → Battle Abbey (50.9151, 0.4861) : **76,8 km**, azimut 149,0°. Le prolongement passe à **1,95 km** de la Sainte-Chapelle (48.8554, 2.3450), à 341,9 km de la Tour. Avec la pierre d'Harold (autel, 50.9143, 0.4877) l'écart tombe à 1,70 km. Pour Notre-Dame il est de 2,1 km. L'erreur angulaire vaut environ 0,3°, sous la tolérance de 1 %.

- « Parcours la même distance » ne vaut donc **pas** 76,8 km au-delà de Battle : on arriverait en mer, à 50.318, 1.036. La « même distance » renvoie plutôt à la distance des 4 C (environ 342 km si le lieu est la Sainte-Chapelle). Ce point reste à confirmer dans E6.
- Indices compatibles : « la rose du lieu très Sainte » (FAQ03-108, à rapprocher de la rose flamboyante de la Sainte-Chapelle et de *Sub rosa*). La Sainte-Chapelle a gardé la relique de la **Sainte Lance**, ce qui fait écho au « coup de lance ». Réserve : FAQ03-186 ne valide pas une lecture fondée sur les reliques.

## 4. La nouvelle garde : tracé proposé

**Droite géodésique Sainte-Chapelle (48.85539, 2.34499) → cathédrale de Rennes (48.1116, −1.6834)**, prolongée. Elle est continue (FAQ04-026 : « tracé en droite », sans fin), avec un départ réel au lieu très saint (FAQ04-090) et un tracé géographique (FAQ03-088). On ne trace ni lame ni pommeau (FAQ03-260, FAQ04-076).

| Distance depuis la Sainte-Chapelle | Point de la droite | Ce qu'on y trouve |
|---|---|---|
| 0 km | 48.8554, 2.3450 | Sainte-Chapelle, île de la Cité |
| 309 km | 48.1095, −1.6824 | **Rennes**, à 0,25 km de la cathédrale (droite Sainte-Chapelle–Lorient) |
| 331 km | **48.0526, −1.9691** | **Croisement avec la lame d'E1** (Valence–Urquhart) à Monterfil (lieu-dit Painvoisin). Angle garde/lame **81,0°**, contre 95,2° pour la garde d'E1 León–Montségur. La nouvelle garde coupe donc la lame presque perpendiculairement, environ 960 km au-dessus de Valence. |
| 341–360 km | 48.03, −2.08 → 47.98, −2.34 | **Forêt de Paimpont (Brocéliande)** : 1,0 km de l'abbaye de Paimpont, 1,5 km du Val sans Retour, 4,7 km de Barenton |
| 412,6 km | **47.8313, −3.0060** | Forêt de Camors (Petit Langroëz). La droite y croise **aussi l'axe Carnac–Stonehenge** (le « royaume » d'E5, si cet axe est le bon). Piste pour la « croisée des chemins » de *Noli me tangere* (FAQ05-160, NRP). |
| 441 km | **47.7515, −3.3674** | **Lorient** (hôtel de ville à 0,35 km ; Tour de la Découverte, dans l'enclos de la Compagnie des Indes, à 1,0 km) |
| 445 km | 47.740, −3.417 | Côte de Larmor / Kerpape : la droite quitte la terre. La garde « s'achève » là. |

Selon le point retenu à Rennes (cathédrale ou portes Mordelaises) et à Paris (Sainte-Chapelle ou Notre-Dame), l'écart à Lorient va de 0,35 à 0,6 km et l'écart à Paimpont de 0,85 à 1,0 km. Le résultat ne dépend pas de ces choix.

**Pourquoi « l'Orient » désigne Lorient** : la garde file plein ouest (azimut −104° → −108°). « S'achève à l'Orient » est donc un paradoxe voulu, qui se résout par le nom de la ville, **L'Orient**, graphie de la fondation en 1666 par la Compagnie des Indes orientales. FAQ03-039 (« aurait-on pu dire à l'est ? ») est resté sans réponse, et FAQ03-210 (« la direction de l'Orient communément admise sur une carte ? ») aussi : ce sont deux NRP révélateurs. FAQ04-190, où l'auteur reconnaît ne jamais savoir où mettre les majuscules aux orientations, sert de paravent pour le « O ». FAQ05-105 dit que les anglophones (« the East ») ne sont pas lésés, ce qui reste cohérent : la droite mène physiquement à Lorient quelle que soit la langue.

**Les « bois qui mènent à la cité de l'Autre Monde »** (FAQ03-191 : « dans les bois » est accepté) :

1. **Brocéliande / Paimpont**, que la droite traverse (abbaye à 1 km). C'est l'accès arthurien à l'Autre Monde : Val sans Retour de Morgane, fontaine de Barenton, palais de cristal de Viviane sous le lac de Comper. Hypothèse privilégiée.
2. **La forêt de Camors**, dernier massif avant Lorient (droite à 0,2–0,3 km), où l'axe Carnac–Stonehenge croise la garde.
3. La « cité de l'Autre Monde » pourrait désigner Lorient elle-même, porte des Indes et d'un « autre monde ». La « Ville d'Ys » ne colle pas : Douarnenez et Penmarc'h sont à plus de 25 km du prolongement.

FAQ04-085 et FAQ04-026 refusent de dire **où**, sur la droite, se trouve l'étape importante. Trois candidats se dégagent : (a) l'intersection avec la lame (48.0526, −1.9691) ; (b) la traversée de Brocéliande ; (c) l'intersection avec Carnac–Stonehenge en forêt de Camors (47.8313, −3.0060) ; (d) Lorient. Un indice ultérieur devra trancher (FAQ04-085 : « c'est le parchemin qui vous donnera la réponse »).

**Longueurs des quillons** (FAQ02-200, question encore ouverte) : la garde d'E1 mesure 606,5 km (379,5 km côté León et 227 km côté Montségur). La nouvelle garde mesure 441 km (331,3 km Sainte-Chapelle–lame et 109,8 km lame–Lorient). Les tailles ne sont pas conservées, ce qui reste admissible (FAQ03-026, NRP).

## 5. Alternatives

- **B — Déroute = Dol** : Sainte-Chapelle → Dol → Huelgoat (1,8 km : forêt, Camp et Grotte d'Artus) → Yeun Elez (3 km, « Youdig », porte de l'Enfer, donc de l'Autre Monde). Les bois collent très bien, mais rien ne correspond à « l'Orient », et l'enluminure montre Rennes plutôt que Dol. 20 %.
- **C — « Orient » = direction est** : la garde partirait vers l'est à partir de Paris (49.26, 5.01 à 200 km ; 49.60, 7.72 à 400 km). Aucun lieu « Autre Monde » convaincant sur ce trajet. Moins de 5 %.
- **D — Lieu très saint autre que Paris** (Mont-Saint-Michel, Sainte-Anne-d'Auray, Dol) : aucune droite ne passe par Lorient ou n'aboutit nettement à l'est. Sainte-Anne-d'Auray → Dinan pointe vers Carnac (0,25 km) à rebours, ce qui relève d'une coïncidence locale. Moins de 5 %.

## 6. Le récit, l'enluminure et ses symboles (FAQ03-192, 03-029, 04-149, 07-191, 06-123, 03-068, 07-066)

Constat : le roi couronné et en armure rampe, une hampe ou un fer blanc fiché au flanc. FAQ03-192 : la blessure compte, pas la posture. Une lance est appuyée derrière le rideau de gauche. Le personnage auréolé tient un **médaillon portant le visage du Christ** (le Mandylion), un livre sombre à fermoir et un manche sombre. C'est l'iconographie de **saint Jude Thaddée**, l'apôtre de cette enluminure (piste à verser au dossier « numéro 1 » et aux apôtres).

Interprétations proposées, par ordre de vraisemblance :

1. **Une lance qui ne saigne pas, inverse de la Lance qui saigne** (Chrétien, *Perceval*) **et du coup de Longin** (sang et eau). Le roi de *Rex dei gratia* et de *Sub rosa* (FAQ04-036, FAQ07-197) est blessé « sans goutte de sang » : la plaie est symbolique. On peut y voir la blessure d'amour (le « trait », la tête de cerf, *hart*/*heart*, la lance offerte à la dame) ou une plaie royale de type Roi Pêcheur. Le lien le plus utile pour le tracé est que **la Sainte-Chapelle conservait la Sainte Lance** : le roi (saint Louis) l'a « récupérée » puis « offerte » à « sa dame », la « Sainte », ce qui confirmerait le lieu très Sainte. Réserve : FAQ03-186.
2. **Lecture par les enseignes de cartes** : pique = fer de lance, carreau = trait d'arbalète, enseignes noires « sans sang » contre enseignes rouges. Le roi « piqué » serait le roi de pique (David) qui offre à sa dame (Pallas). La FAQ fait intervenir les cartes et leurs ancêtres dans E11 (pierres carreau/pique, FAQ05-091) : à garder en tête pour le dernier chevalier, faible pour E7.
3. **Balance + deux juments** : en latin *equa*, « jument », s'entend comme *aequa*, « égale ». **AEQUA LIBRA** donne *aequilibrium* (« balance égale »), et *aequa nox* donne *aequinoctium*. Le féminin est exigé parce que *libra* et *nox* sont féminins, ce qui explique FAQ04-149 et FAQ07-191 (des chevaux mâles étaient impossibles). La Balance est aussi le signe de l'**équinoxe d'automne**, le jour où le soleil se lève exactement à l'Orient. La lecture proposée est donc « équinoxe ». Elle se comprend sans le tracé (FAQ06-123) et sert probablement plus loin (FAQ03-029, NRP) : direction « le jour dernier » d'E12, astre glorieux, ou date du parchemin. Confiance 50 %.
4. **Cerf** (FAQ07-066 : c'est bien un cerf) : trophée de chasse royale, ou le Cerf blanc qui guide vers l'Autre Monde (Brocéliande). Ce serait cohérent avec les « bois » (jeu de mots possible : les bois du cerf). Spéculatif.
5. **Tente et lieu de l'action** (FAQ03-068 dit « enluminure cinq » : la numérotation du questionneur reste incertaine ; FAQ06-212) : la tapisserie suspendue dans la tente situe l'action à Rennes ou en Bretagne en 1064, sur la campagne contre Conan. La tente serait alors le camp du roi sur la nouvelle garde. Si on la « déplace au bon endroit », la candidate la plus naturelle est l'étape importante de la garde (Brocéliande ?). Non démontré.

## 7. À faire

- Confirmer la Sainte-Chapelle par le code des 4 C d'E6 (la « même distance » d'environ 342 km).
- Vérifier sur un fond IGN si 47.8313, −3.0060 se trouve bien dans la forêt domaniale de Camors.
- Retenir pour E9 (*Noli me tangere*, « garde et royaume se touchent ? », FAQ05-160) l'intersection garde × Carnac–Stonehenge, et pour la suite l'intersection garde × lame (Monterfil).
- Tester la lecture « équinoxe d'automne » (Balance et juments) dans E12 et pour la date du parchemin.
