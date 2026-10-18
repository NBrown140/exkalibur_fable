# A38 — Énigme 11 « à l'aveugle » : le jeu de cartes et l'enluminure 11 comme carte rudimentaire

Agent A38, 18 octobre 2026. Lecture restreinte au brief `BRIEF_E11_aveugle.md`, à `liste_12_indices_excalibur.md`, aux photos, aux FAQ 1-8 et au web. Aucun rapport `A*` ni dossier `solutions/` consulté.
Scripts : `scripts/a38_releve_e11.py` (relevé coté, produit `A38_enluminure11_releve.png`), `scripts/a38_arrivees.py` (géodésie pyproj + polygones Natural Earth 10 m).

## Résultats en bref

| # | Question | Réponse A38 | Confiance |
| --- | --- | --- | --- |
| 1 | Montsalvage | **Winchester, le Great Hall du château (51,0627 N, −1,3197 E)**, « l'ancienne capitale » de l'Angleterre. L'écu de la ville (de gueules à cinq châteaux d'argent en sautoir, deux lions d'or) est peint sur le flanc **droit** du cheval blanc cabré (« se dresse ») de l'enluminure 10 : le cheval regarde vers la droite du spectateur, on voit donc son flanc dextre. Tout concorde : « trouvable en première partie de jeu sans s'en rendre compte » (la Table ronde de Winchester, E5), « la même Table ronde que dans Lux in tenebris, cela devrait vous aider », « l'obole/l'aumône rapproche de Montsalvage » (le *Wayfarer's Dole* de l'hôpital St Cross, pain et bière donnés à qui le demande depuis le XIIe s.), « pas lié à un personnage », « le narrateur a pu le connaître », « pas trouvable avec la carte ». Concurrents notés : León (le lion à la boule verte du frontispice ; mais aucun écu à dextre du cheval noir, à sa dextre il y a le soleil), Pampelune/Nérac (écu « de gueules plain » = Albret, si l'on lit l'écu rouge vide du frontispice comme « à dextre » au sens courant). | 85 % |
| 2 | « 1F′ » et la distance | Le glyphe est un **ı** sans drapeau ni pied (différent du « 1 » de « 10ème » sur la même page), un **F** et un trait oblique en exposant : lecture **ιϜ′ / ιϛ′ = 16** en numération grecque (iota 10 + digamma/stigma 6, la *keraia* ′ étant « le guillemet » qui signale un nombre ; l'auteur emploie déjà le grec en E5). « Très parfaitement » : 16 = 4² = 2⁴, carré *très* parfait ; ou Ϝ′ = 6, premier nombre parfait. Problème : 193,2 km × 16 = 3 091 km sort de la carte, × 6 = 1 159 km (Aragon). Avec D = 193,2 km, **aucun multiplicateur naturel** {φ, 1,6, π, 6, 15, 16, 28, 31} ne fait aboutir « très finement » au lieu du dernier chevalier (voir § 4). | lecture du glyphe 55 % ; distance finale non résolue |
| 3 | Dernier chevalier et angle | **Roland**, valet de carreau des *ancêtres* des cartes françaises : dans le portrait de Rouen vers 1500 (jeu de Valery Faucil, Yale Cary Collection ; Chatto 1848) les valets se nomment **Hogier ♠, Valery F. ♥, Rolant ♦, Lancelot ♣** — c'est la « version de l'époque de la chasse plus utile que les noms d'aujourd'hui » (FAQ07-106). Roland est le chef de l'**arrière-garde** (le dernier) et le **dernier à mourir** à Roncevaux (après Olivier et Turpin), un « mythe » (FAQ07-222), absent des Neuf Preux de l'enluminure 2. Vice-versa : Roland ↔ valet de carreau ↔ la pierre au **carreau**, qui est dans le secteur **sud** de la croix de l'enluminure 11. **Règle de l'angle : plein sud, 180°** (le demi-cercle, « angle quasiment parfait »), confirmée par un fait géométrique brut : la collégiale de Roncevaux (43,0095 N, −1,3198 E) est à **180,00°** du Great Hall de Winchester (écart de longitude 0,0001°, soit 11 m sur 895 km). Le « lieu du dernier chevalier, par son emplacement, confirme la méthode » (FAQ 8) : le rayon sud passe aussi sur le Pas de Roland d'Itxassou (180,4°) et à 7 km de Saint-Jean-Pied-de-Port (179,5°). Concurrents : Lancelot (seul nom commun à la Table de Winchester et aux valets anciens, l'ermite de l'enluminure ; mais son quartier sur la table, 28,8°, envoie en mer du Nord), La Hire (♥, 1443 ; tombe à Montmorillon à 161,8°), Bayard (le narrateur présumé, « mythe du dernier chevalier » ; Pontcharra à 136°), Mordred/Galaad (quartiers 345,6°/14,4° de la table). | Roland 55 % ; angle 180° 60 % |
| 4 | Arrivée | Sur le méridien −1,32 depuis Winchester, par ordre de vraisemblance : (a) **Saint-Jean-Pied-de-Port, chemin de ronde des remparts** (porte Saint-Jacques 43,1632 N, −1,2332 E → porte de Navarre), 878 km, gisement 179,5°, « chemin d'un mur », 17 km avant Roncevaux ; (b) **Roncevaux/Burguete** (43,009 → 42,989 N, −1,32 à −1,335 E), 895-898 km, Roland « dépassé très finement » ; (c) Aoiz (42,79 N, 920 km). Aucun de ces points n'est atteint par 193,2 × {φ, π, 1,6} ; ils exigent D × k ≈ 876-925 km. | 30 % (zone), point précis non établi |
| 5 | Hasard | 348 combinaisons angle × k testées depuis Winchester, 94 à terre dans les six pays (27 %), **0** avec le jeu {φ, 1,6, π} qui passe à < 10 km d'un lieu de chevalier et s'arrête à < 30 km après lui. L'alignement Winchester–Roncevaux à ±0,03° d'un point cardinal a une probabilité ≈ 1 % sur les 22 lieux testés (4 × 0,06°/360° × 22). | — |
| 6 | Enluminure 11 | Relevé coté fait (§ 1) ; **« ? » = 11** : les pierres 1, 3, 5, ? reproduisent la disposition des cercles de **Machrie Moor** (1 à l'est, 11 juste au nord-est de 1, 3 au nord-ouest, 5 à l'ouest ; les cercles sont numérotés 1, 2, 3, 4, 5 et 11, le 11 « enfoui » découvert en 1978 d'où le « ? ») — « l'endroit sur l'île au sud aide à décoder l'enluminure 11 », « le compte-les sert autrement », « je vous laisse compter ». Les enseignes occupent une par secteur : **N cœur (D), E trèfle (C), S carreau, O pique**. | « ? » = 11 : 70 % |

## 1. Relevé de l'enluminure 11 (`A38_enluminure11_releve.png`)

Coordonnées en pixels de `Photos/enluminure_11_zoom_00_vue_complete.jpg` (2560 × 1920), gisement image (0° = haut, horaire) depuis le croisement des bras, pris en (1460, 700).

**La croix.** Quatre bras de pierres plates, en perspective (le bras du fond est raccourci) : bras haut vers la patte du dragon et les trois croix (extrémité 1660, 230 ; 23°), bras droit (2170, 1050 ; 116°), bras bas (1230, 1300 ; 201°), bras gauche (830, 800 ; 261°). Quatre pierres **R** : deuxième pierre du bras haut (1500, 600), pierre du bras gauche contiguë au centre (1300, 720), dernière pierre du bras droit (2170, 1050), dernière pierre du bras bas (1230, 1300). Environ cinq pierres par bras ; l'auteur dit qu'il n'est pas nécessaire de compléter le chemin ni la case centrale.

**Les huit pierres isolées**, deux par secteur (FAQ07-127 : « la croix sépare l'espace en quatre, deux pierres par espace »), lues à la loupe (zooms 02 à 05, `e11HD*`) :

| Secteur (entre bras) | Pierre | Position | Gisement | Détail |
| --- | --- | --- | --- | --- |
| N (261° → 23°) | chiffre **3** | roche sombre (1000, 340), chiffre blanc à (954, 237) sous le château noir | 308° | roche bleu-violet à gauche de l'aile du dragon |
| N | **cœur + D** | roche d'or (1100, 450) sous la patte gauche du dragon | 305° | cœur gravé, lettre D (FAQ03-335) |
| E (23° → 116°) | **trèfle + C** | roche d'or (2050, 550), rive droite | 76° | trèfle et « 2 à l'envers » = C (FAQ03-137) |
| E | **?** | roche grise (2250, 850), « ? » noir à (2330, 860) | 101° | un nombre à trouver (FAQ05-163) |
| S (116° → 201°) | chiffre **1** | roche orange (2200, 1400), chiffre bleu à (2260, 1270) | 133° | |
| S | **carreau** | roche blanche (1850, 1400) | 151° | losange gravé, pas de lettre |
| O (201° → 261°) | **pique** | roche blanche (900, 1150) | 231° | pique gravé, pas de lettre |
| O | chiffre **5** | roche orange (900, 1000), chiffre rose à (870, 940) | 242° | |

Autres éléments : ermite au livre rouge (560, 900), à l'ouest, marchant vers l'est ; dragon blanc à trois têtes (1400, 300) au nord, « ennemi de taille » ; château noir (780, 240) au nord-ouest ; trois croix (1850, 130) au nord-est ; souche (1950, 1050) au sud-est ; rivière horizontale derrière la croix ; cascade/rapides sous la patte du dragon.

**« ? » = 11, par Machrie Moor.** Sur la lande (grilles NR 912 324 etc., Canmore/Wikipedia) : le cercle 1 est à l'est, le **11** environ 10 m à l'est et 30 m au nord du 1 (il était « presque entièrement enfoui dans la tourbe », découvert en 1978, d'où le point d'interrogation), le 3 à 180 m à l'ouest et 50 m au nord, le 5 (siège de Fingal, deux anneaux de 8 et 15 pierres) à 330 m à l'ouest et 50 m au sud. Dans l'enluminure prise « comme carte rudimentaire » (haut = nord) : 1 à l'est-sud-est, ? à l'est légèrement au nord de 1, 3 au nord-ouest, 5 à l'ouest-sud-ouest : même topologie. Les cercles 2 et 4 (les petits) sont omis. Les « trois chiffres aiguillent sur le nombre » (1, 3, 5 sont des numéros de cercles, le quatrième est 11) et « je vous laisse compter » renvoie au « compte-les » d'Omnia. Corollaire pour E12 : « les troisième et onzième » sont les deux pierres 3 et 11 de cette carte ; l'enluminure donne leur position relative (3 au nord-ouest de la croix, 11 à l'est), ce que l'auteur confirme à demi (« l'enluminure 11 aide à placer le troisième et le onzième : une partie, oui »).

**Deux cryptos.** Chiffres (Machrie Moor, ci-dessus) et enseignes (le dernier chevalier, § 2-3) sont « deux cryptos différentes, une seule solution à la fin » : la carte rudimentaire oriente, les enseignes désignent le secteur.

## 2. Histoire des cartes françaises et identité du « dernier chevalier »

**Les noms modernes (portrait de Paris, fixés fin XVIIe)** : rois David ♠, Charles ♥, César ♦, Alexandre ♣ ; dames Pallas ♠, Judith ♥, Rachel ♦, Argine ♣ ; valets **Ogier/Hogier ♠, La Hire ♥, Hector ♦, Lancelot ♣**. Les rois sont quatre des Neuf Preux (donc exclus : « le dernier chevalier n'est pas dans l'enluminure 2 »). Les quatre valets sont des chevaliers : Hogier le Danois (pair de Charlemagne, emmené en Avalon par Morgane, gisant supposé à Saint-Faron de Meaux), La Hire (Étienne de Vignolles, 1390-1443, compagnon de Jeanne d'Arc, mort à Montauban, dalle funéraire à Montmorillon dont il était sieur), Hector (de Troie, ou Hector de Mares demi-frère de Lancelot, ou Hector de Galard), Lancelot du Lac.

**Les ancêtres (XVe-XVIe s.), ce que demande l'auteur.** Les enseignes françaises naissent vers 1480 à Lyon et Rouen. Le jeu de Rouen de **Valery Faucil (vers 1500-1516)** conservé à Yale (Cary Collection, « Rouen 1 ») porte : *Jack of Spades: Hogier ; Jack of Hearts: Valery F. [le cartier] ; Jack of Diamonds: Rolant ; Jack of Clubs: Lancelot*. Chatto (1848) lit de même « Rolant » au valet de carreau et « Valery f. » au valet de cœur, et identifie Rolant au neveu de Charlemagne. Le portrait de Rouen est celui qui, exporté, deviendra le portrait anglais. Avant l'enseigne française, les jeux à enseignes latines et le tarot ont quatre figures : **Roi, Dame, Cavalier, Valet** (R, D, C, V) ; le cavalier disparaît du jeu français à 52 cartes. Sous la Restauration seulement, les valets s'appelleront Roland, Bayard, Joinville, Crillon.

**Lecture des lettres de l'enluminure.** R (quatre fois sur la croix), D (cœur), C (trèfle) sont exactement les trois premiers rangs du tarot R-D-C-V : il manque le **V**alet, le « dernier » des honneurs — le dernier chevalier est un valet, pas un roi. Avec les ancêtres : **Hogier ♠, Rolant ♦, Lancelot ♣** (le ♥ ne porte qu'un nom de cartier). Lequel est « le dernier » ?

- **Roland** : commande l'arrière-garde (le dernier corps de l'armée) et meurt le dernier à Roncevaux ; *mythe* (FAQ07-222) ; absent des Neuf Preux ; « a-t-il fait partie de la Table ronde ? » NRP ; « historique ou fictif ? » NRP ; « pas exactement » le dernier chevalier que le narrateur ait pu connaître. L'épée (« n'oubliez pas l'épée », FAQ05-101) : Durandal. Lieux : Roncevaux/Ibañeta, le Pas de Roland (Itxassou), Blaye (tombeau selon la Chanson), Rocamadour (Durandal). Seul candidat dont le lieu est exactement au sud de Winchester.
- **Lancelot** : seul nom à la fois sur la Table de Winchester (n° 2) et chez les valets anciens (« la table de Lux seule ne suffit pas ») ; devient ermite à la fin de *La Mort le roi Artu* (l'ermite au livre rouge) ; « La Table Ronde n'est plus » ; C sur le trèfle. Mais son angle de table (quartier 2 sur 25, 21,6°-36°, centre 28,8°, « quasiment » 30 ou 28 nombre parfait) mène en mer du Nord depuis Winchester, à toute distance.
- **La Hire** : le plus récent des quatre (1443), « pas exactement » connu du narrateur (Bayard naît en 1476), D sur le cœur (Dame de cœur = Judith, sa contemporaine supposée). Tombe à Montmorillon (161,8°, 540 km). Rien ne tombe dessus avec {φ, π}.
- **Bayard** (le narrateur présumé, non utilisé pour Montsalvage) : « compliqué puisque c'est un mythe, mais excellente question dans le contexte de la chasse » ; valet… seulement en 1816. Pontcharra/Grenoble à 136-138°, 830 km.
- **Mordred / Galaad** : derniers/premiers de la table (quartiers 345,6° / 14,4°), aucune carte.

## 3. De la carte à l'angle « par rapport à un cercle »

Règles essayées (toutes codées dans `a38_arrivees.py`) :

1. **Quartiers de la Table de Winchester** : 25 quartiers de 14,4° (24 chevaliers + le roi en haut, horaire depuis la droite du roi : Galahallt, Launcelot, … Mordrede à gauche du roi ; photo Commons vérifiée). Chevalier n → n × 14,4°. Variante 24 quartiers de 15°.
2. **Secteurs de l'enluminure** (carte rudimentaire, croix = rose des vents, bras = les quatre « rayons » cardinaux ou diagonaux) : cœur N, trèfle E, carreau S, pique O ; ou gisements image bruts (305°, 76°, 151°, 231°) et bras (23°, 116°, 201°, 261°).
3. **Cercle de 52 cartes** (♠♥♦♣, as → roi, 6,92° par carte) : V♠ 72,7°, V♥ 162,7°, V♦ 252,7°, V♣ 342,7°.
4. **Rose des vents I-VIII** avec 1, 3, 5, 11 : 0°, 90°, 180°, 135°.

Ce qui ressort : la règle 2 avec Roland (♦ au sud) donne **180°**, et c'est la seule règle « confirmée par l'emplacement du lieu du dernier chevalier » : Winchester Great Hall → collégiale de Roncevaux = 180,00°, 895,3 km. « Quasiment parfait » : le demi-cercle exact (180° = π) — l'auteur a sans doute choisi Winchester et Roncevaux pour leur méridien commun (−1,3197 / −1,3198). Le « très parfaitement [permet d'appliquer l'opération] au centre du cercle » : le cercle est le cercle de rayon D × k centré sur Montsalvage, l'angle 180° s'y lit au rapporteur. L'enluminure « confirme la zone » (secteur sud, carreau) « puis reprécise le rayon » : des deux pierres du secteur sud, le carreau donne la zone et le **1** donne le rayon à suivre — le rayon n° I, c'est-à-dire le méridien (le rayon I de la rose du jeu est le nord-sud) ; lecture à 50 %.

## 4. Montsalvage × multiplicateurs × arrivées

Distances depuis Winchester Great Hall (gisement, km, D × k pour D = 193,2) : Roncevaux 180,0°/895 (×4,63) ; Burguete 180,1°/898 ; Pas de Roland 180,4°/862 (×4,46) ; Saint-Jean-Pied-de-Port 179,5°/878 (×4,55) ; Aoiz 180,3°/920 (×4,76) ; Blaye 175,5°/662 (×3,42) ; Préchacq 177,8°/813 (×4,21) ; Montmorillon 161,8°/540 (×2,80) ; Rocamadour 161,4°/730 ; Bamburgh 357,2°/507 ; Glastonbury 276°/98 ; Meaux 126°/381 ; Pontcharra 136°/830.

Rayon 180° depuis Winchester, points à terre : 250-525 km Bretagne-Vendée (k = φ : 312,6 km → Mecé, Ille-et-Vilaine, entre Fougères et Vitré, rien de remarquable sur le méridien ; k = 1,6 → Vendel ; k = 2 → Loire-Atlantique) ; 550-760 km golfe de Gascogne (k = π : 607 km en mer au large de la pointe de Grave, 12 km à l'ouest du phare de Cordouan) ; 775-895 km Landes puis Basse-Navarre (k = 4 → Contis-Plage ; k = φ^π → Iholdy) ; 895 km Roncevaux ; au-delà Navarre (k = π + φ → Aoiz ; k = 6 → Torrelacárcel, Teruel, 264 km après Roncevaux, pas « finement »). k = 15, 16, 28, 31 sortent de la carte (2 900 à 6 000 km).

Autres Montsalvage (pour mémoire) : León → Roncevaux 81°/350 km (×1,81) ; Oviedo 94,5°/370 (×1,92 ≈ 2) ; Toledo 32°/417 ; Guimarães 71°/601 (×3,11 ≈ π !) ; Caerleon 172°/964 ; Dunfermline 173°/1461. L'alignement Guimarães (première capitale du Portugal) → Roncevaux = 193,2 × π à 1 % près est une coïncidence à noter mais Guimarães ne satisfait ni l'écu, ni la Table ronde, ni l'aumône.

**Classement des arrivées** (toutes sur le méridien de Winchester, pays : France/Espagne) :

1. **Saint-Jean-Pied-de-Port**, chemin de ronde des remparts entre la porte Saint-Jacques (43,1632 N, −1,2332 E) et la porte de Navarre, citadelle sur la colline de Mendiguren (43,1624 N, −1,2340 E) : « chemin d'un mur ou d'une tour », accessible toute l'année, Nive et ruisseaux, bois et clairières autour, au pied des cols de Cize (Roncevaux à 17 km, « s'il faut le dépasser, ce sera très finement » reste conditionnel). Gisement 179,5° (« quasiment parfait »), 878 km = D × 4,55.
2. **Roncevaux – Burguete** (43,009 → 42,989 N) : on dépasse le lieu de Roland « très finement » ; mais pas de rempart connu (collégiale, chapelle du Saint-Esprit, « silo de Charlemagne »). 895-898 km = D × 4,63-4,65.
3. **Aoiz** (42,79 N, −1,37 E, 920 km = D × 4,76 = π + φ) : sans rempart notable.
4. Mecé/Vendel (Ille-et-Vilaine, k = φ ou 1,6) : à terre, mais ni rempart ni chevalier ; seul « point » qui respecte à la fois D = 193,2 et un multiplicateur du brief.

Conclusion sur la distance : si Montsalvage = Winchester et l'angle = 180°, l'arrivée doit être à 876-925 km, soit D × k ≈ 4,55-4,8. Ou bien D n'est pas 193,2 km (avec k = 16 lu dans ιϛ′, D ≈ 55-58 km ; avec k = 6, D ≈ 146-154 km ; avec k = π, D ≈ 280-294 km ; avec k = φ, D ≈ 542-572 km), ou bien l'angle/le chevalier sont autres. Je recommande de revérifier la distance d'Omnia à l'aune de ces valeurs (56 km et 150 km d'abord) plutôt que de forcer un multiplicateur exotique.

## 5. Chiffrage du hasard

- 29 angles × 12 multiplicateurs = 348 combinaisons depuis Winchester ; 94 arrivées à terre dans les six pays (27 %). Critère « passe à moins de 10 km d'un lieu de chevalier et s'arrête moins de 30 km après lui » : 3 combinaisons seulement, toutes sur des multiplicateurs forgés (φ^π, π + φ, e) ; **0** avec {φ, 1,6, π}. Le critère « à terre dans les six pays » seul est satisfait par un quart des tirages : il ne discrimine rien.
- Alignement Winchester → Roncevaux à 0,03° d'un cardinal : pour 22 lieux testés, espérance 22 × 4 × 0,06/360 = 0,015 coïncidence attendue ; observé 1. Le second alignement (Guimarães → Roncevaux = D × π à 1 %) a une espérance d'environ 8 Montsalvage × 22 lieux × P(|d/D − π| < 0,01 π) ≈ 8 × 22 × 0,0015 ≈ 0,3 : banal.
- Trois des quatre valets anciens ont un lieu au sud-sud-est de Winchester (Roncevaux 180°, Montmorillon 162°, Meaux 126°) : un tirage uniforme donnerait ~1/3 par valet dans le quart SE ; aucune signification.

## 6. Essais négatifs

- Quartiers de la Table de Winchester : Galahad 14,4° (k = φ : Yorkshire, Holderness ; k = π : mer), Launcelot 28,8°/30°/22,5° (mer du Nord à toute distance), Ector de Marys 259,2° (mer Celtique puis Atlantique), Mordred 345,6° (k = φ : Blackburn ; k = π : Perthshire près de Comrie ; aucun lieu de Mordred sur le rayon, Birdoswald à 29 km), Bors 201,6° (Côtes-d'Armor). Aucune ne passe près d'un lieu de chevalier.
- Cercle de 52 cartes : V♥ 162,7° passe à 8 km de Montmorillon (La Hire) et k = e s'arrête à Chauvigny (ville à remparts !) 17 km plus loin ; curiosité sans multiplicateur légitime, k = φ² s'arrête 35 km avant. V♣ 342,7° : Lancashire/Écosse ; V♦ 252,7° : Cornouailles ; V♠ : mer.
- Rose : 0° (k = φ : Harrogate, rien), 90° (mer), 135° (k = 4 : Bourg-en-Bresse ; k = φ^π passe à 17 km de Pontcharra, Bayard — multiplicateur forgé).
- Gisements image bruts : 151° (carreau) → Perche/Berry, 305° (cœur) → Irlande, 231° (pique) → mer, 76° (trèfle) → mer ; bras 116° → Picardie/Lorraine ; bras 201° → Côtes-d'Armor/Asturies.
- Montsalvage ≠ Winchester : León, Oviedo, Toledo, Guimarães, Caerleon, Dunfermline testés vers Roncevaux/Blaye/Montmorillon : aucun angle « parfait », une seule coïncidence de distance (Guimarães → Roncevaux = D × π).
- Lecture « 1F » hexadécimal = 31, « 15 », « 16 », « 28 », « 31 » : toutes hors carte avec D = 193,2.
- Hypothèse « ? = 7 » (1-3-5-7 = I-III-V-VII de la rose) : incompatible avec la position des pierres (1 au sud, 3 au nord, 5 à l'ouest ne forment pas une rotation de la rose) ; « ? = 2 » (Fibonacci 1-2-3-5 en antihoraire) possible mais sans appui externe ; Machrie Moor (11) explique en plus le point d'interrogation (cercle enfoui).
- La couleur des chiffres (bleu, blanc, rose, noir) et des pierres : sans importance (FAQ03-016/229/333).

## Sources

- FAQ : `faq_1_a_7_transcription.txt` (03-015/016/136/137/335, 05-091/101/143/163, 06-058/100/150/257, 07-035/050/071/086/100/106/127/190/222/229/256/267/294) ; FAQ 8 (`faq8_guuigs.txt`, phrases 140-150, 159-160, 187-190, 325-333, 366-373, 393-403, 525-528, 562-563, 809-834, 919-921, 930-932, 1002-1003).
- Yale, Cary Collection, « [Deck of Rouen playing cards] », Valery Faucil, Rouen [1500 ?] : https://collections.library.yale.edu/catalog/11495492 ; W. A. Chatto, *Facts and Speculations on the Origin and History of Playing Cards*, 1848 (Gutenberg 45584) ; wopc.co.uk/france/french-playing-cards ; cartesetcie.fr/les-figures-des-jeux-de-cartes ; fr.wikipedia « Valet (carte à jouer) ».
- Table de Winchester : mysteriouswritings.com (liste des 24 noms), photo Commons `Winchester Round Table.jpg` (25 quartiers, roi en haut), listing Historic England du Great Hall (51,0627 N, −1,3197 E).
- Hôpital St Cross, Wayfarer's Dole : en.wikipedia « Hospital of St Cross », hospitalofstcross.co.uk.
- Machrie Moor : en.wikipedia « Machrie Moor Stone Circles » (grilles NR 91203239, 91143241, 91023244, 91003235, 90873234, 91213242), megalithic.co.uk (196 m ONO vers le 3, 323 m OSO vers le 5).
- Roncevaux : en.wikipedia « Roncesvalles » ; OSM/Nominatim pour la collégiale (43,00953, −1,31984), Burguete, le Pas de Roland, la citadelle et la porte Saint-Jacques de Saint-Jean-Pied-de-Port.
- Chanson de Roland : Larousse (mort de Roland « précédée de celles d'Olivier et de l'archevêque Turpin »).
