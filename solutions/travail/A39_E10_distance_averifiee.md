# A39 — Énigme 10 (*Omnia vincit amor*) : la distance, revérifiée sans présupposé

Scripts : `scripts/a39_anagrammes_iles.py`, `scripts/a39_osnames_extract.py`, `scripts/a39_canmore_extract.py`, `scripts/a39_distances.py`. Sorties : `A39_anagrammes_resultats.txt`, figure `A39_carte_iles_ecosse.png` (zoom de `carte_full_view.jpg` sur les îles d'Écosse). Données : GeoNames GB/IM/IE, OS Open Names (GB, oct. 2026), Canmore Points (HES, oct. 2026).

## Résultats en bref

1. **La distance d'E10 est 193,1–193,5 km** (Eilean Donan → cercles de Machrie Moor, Arran), **confiance 90 %**. La lecture MACHRIE MOOR = ROMAMOR + C + IEH tient à l'anagramme parfaite de 11 lettres ; testée sur **53 030 toponymes** de 26 îles au sud d'Eilean Donan (GeoNames + OS Open Names + Canmore), avec 9 noyaux « Rome/Amour » × 2 lettres de 10e père × 60 trigrammes de Dieu, **c'est l'unique solution** (attendu par hasard ≈ 0,001). Aucune île plus proche (Skye, Petites Îles, Mull, Iona, Staffa, Lismore, Colonsay…) ne donne la moindre anagramme, même en relâchant complètement les quatre lettres ajoutées.
2. **16 × D est incompatible avec la carte** : 16 × 193,2 = **3 091 km**, alors que la plus longue corde possible entre deux points des six pays est 2 523 km (Tarifa → John o' Groats) ; depuis un Montsalvage « sur la carte » vers une arrivée dans les six pays, le réalisable est ≤ ~2 450 km. Pour qu'un ×16 tienne, il faudrait D ≤ 158 km, donc une île entre Skye et Colonsay — or aucune n'a de lieu compatible avec les lettres. Si ιϚʹ = 16 est la bonne lecture du symbole, **l'opération n'est pas une multiplication simple** (D/16 = 12,07 km ; 1,6 × D = 309 km ; 16 comme autre chose qu'un facteur). Avec D = 193 km, les seuls facteurs géométriquement possibles sont k ≤ 12,5 (k = 6 → 1 159 km ; k = 10 → 1 932 km, quasi la diagonale de la carte).
3. Vérifié par le web : Vitruve III,1 dit bien que 6 et 10 réunis donnent « *perfectissimum* » = 16 (seize doigts dans le pied) ; le prologue de la Règle du Temple (concile de Troyes) liste Matthieu d'Albano, Reims, Sens, Soissons, Paris, Troyes, Orléans, Auxerre, Meaux, **Châlons (10e)**, Laon, Beauvais → **C** ; nom de Dieu en latin de la Vulgate/Renaissance **IEHOVAH → IEH**. Le palindrome ROMA|AMOR (« tournoyer l'une autour de l'autre, se consumer et revenir ») se nomme d'un seul trait, A commun : ROMAMOR (7 lettres) + C + IEH = 11 lettres = MACHRIE MOOR. Avec ROMA + AMOR séparés (12 lettres) : aucun toponyme.
4. **La FAQ 8 confirme indépendamment la nature du lieu** : « il s'agit d'une vue Maps, uniquement un point, mais quand vous zoomez vous découvrez plus qu'un seul élément » (= le POI Google « Machrie Moor Stone Circles », six cercles au zoom), « elles sont à proximité immédiate », « objets non vivants », « dans quel état doit-on se trouver pour croiser ses aïeux » (= mort : les cercles sont des monuments funéraires à cistes ; le « roi » = *Suidhe Coire Fhionn*, « siège du chaudron de Fingal », cercle 5), « la distance est suffisante pour être multipliée ». Et l'enluminure 11 porte des rochers numérotés 1, 3, 5 et « ? » : les cercles de Machrie Moor sont numérotés 1, 2, 3, 4, 5 et 11 (Canmore ajoute 10, la géophysique 12) — l'auteur : « l'endroit sur l'île au sud aide à décoder l'enluminure 11 ».
5. Arran apparaît bien sur la carte du jeu (deux îles dessinées dans le Firth of Clyde : Arran et Bute ; voir figure), conformément à FAQ07-054.

## 1. Contraintes FAQ relues (grep, FAQ 1–7 + FAQ 8)

| Réf. | Contrainte | Conséquence pour la distance |
|---|---|---|
| 03-074 | « elles » sont sur l'île, pas dans la mer | lieu terrestre |
| 03-079, 07-147, FAQ 8 | « compte-les » et « mesure » = deux résultats ; la distance seule « est suffisante pour être multipliée » ; « le compte-les vous sert autrement » | D = distance brute elles → château |
| 03-224, 06-061, 06-172, 07-097 | D d'E10 = D d'E11 ; à vol d'oiseau ; « trajets en barque sur de courtes distances ? Oui, … vu du ciel » | ligne droite ; 193 km reste « court » à l'échelle de la carte |
| 04-025, 04-141 | « du château de la gardienne » équivaut à « de la gardienne » ; elle est dans son château | point d'arrivée = Eilean Donan |
| 04-079, 05-159, 06-144, 07-054 | vraie île, au sud du château, direction générale, **dessinée sur la carte** | Arran/Bute/Man/Islay-Jura/Mull/Skye visibles ; Arran et Bute sont les deux îles dessinées dans la Clyde |
| 04-100, 05-056, 06-046, FAQ 8 | visibles sur Maps ; un point qui, au zoom, montre plusieurs éléments ; proximité immédiate | POI « Machrie Moor Stone Circles » |
| 05-098, 06-173, 07-224 | les lettres (pas dans l'ordre, rien ne manque) donnent un endroit sur l'île, qui identifie « celles qui entourent le roi » | anagramme parfaite → nom du site |
| 05-177 | « pas beaucoup d'îles candidates » | — |
| 06-120 | résultat dans la langue du lieu (ex. espagnol si château en Andorre) | nom anglais/gaélique |
| 07-053, 07-076, FAQ 8 | « elle », objets non vivants ; « dans quel état doit-on se trouver pour croiser ses aïeux » | pierres d'un monument funéraire ; roi mort parmi les tombes |
| 07-208 | on ne voit pas le château depuis le lieu | exclut un lieu de Skye face à Lochalsh |
| FAQ 8 | « aurait-on pu enlever “très parfaitement” sans changer le résultat du calcul ? Oui, mais le terme vous aide » ; « Dans Consummatum, nous faisons *une fois* la distance d'Omnia… — Le compte-les vous sert autrement » (le « une fois » du joueur n'est pas corrigé) | l'opération vient du symbole seul ; « très parfaitement » n'est qu'un indice de lecture |
| 03-066, 06-199, FAQ 8 | les joueurs transcrivent le symbole « mm », « 1F' », « if » | compatible avec ιϚʹ (iota-stigma-kéraia) |

## 2. Îles au sud d'Eilean Donan : visibles sur la carte et réelles

Lecture de `carte_full_view.jpg` (figure `A39_carte_iles_ecosse.png`) : chaîne des Hébrides extérieures au NO (avec la barque), masse de Skye collée à la côte sous la barque, deux ou trois îlots des Hébrides intérieures au niveau de Mull/Islay-Jura, **deux îles nettes dans le Firth of Clyde (Arran, allongée N-S, et Bute au-dessus)**, l'île de Man en losange dans la mer d'Irlande, l'Irlande. Candidats réels testés (boîtes lat/lon dans le script) : Skye, Raasay, Soay, Canna, Rum, Eigg, Muck, Coll, Tiree, Mull, Iona, Staffa, Ulva, Lismore, Kerrera, Luing/Seil, Colonsay/Oronsay, Jura, Islay, Gigha, Arran, Bute, Cumbrae, Ailsa Craig, Man, Rathlin.

## 3. Lieux « le roi parmi ses aïeux » par île, et distance au château (`a39_distances.py`, géodésique WGS84)

| Île | Lieu (le roi / les aïeux) | « elles » | D (km) | 16 D | D/16 |
|---|---|---|---|---|---|
| **Arran** | **Machrie Moor** : cercle 5 *Fingal's Cauldron Seat* (NR 90878 32353) + cercles 1, 2, 3, 4, 11 à cistes | pierres : 8+15 (c. 5), 11, 7–8, 9, 4, 10 | **193,38–193,48** (c. 5 : 193,48 ; site Canmore 192,65–194,06) | 3 094 | 12,09 |
| Arran | King's Cave (Robert Bruce) / Torr Righ Mòr | — | 195,7 | 3 130 | 12,2 |
| Arran | Auchagallon (cercle-cairn) | 15 pierres | 191,2 | 3 059 | 11,9 |
| Bute | Kingarth / St Blane's | — | 171,9 | 2 750 | 10,7 |
| Islay | Finlaggan (Seigneurs des Îles, tombes) ; Cultoon ; Kildalton | — | 162 / 182 / 179 | 2 596–2 916 | — |
| Colonsay/Oronsay | Prieuré d'Oronsay | — | 147,4 | 2 358 | 9,2 |
| **Iona** | **Reilig Odhrain**, « Ridge of the Kings » (48 rois d'Écosse selon l'inventaire de 1549 ; Kenneth MacAlpin → Macbeth) | dalles : aucune des tombes royales ne subsiste, alignement de 1868 | **117,5** | 1 880 | 7,3 |
| Staffa | Fingal's Cave | colonnes | 106,5 | 1 703 | 6,7 |
| Mull | Lochbuie (cercle de 9 pierres) | 9 | 104,1 | 1 665 | 6,5 |
| Lismore | Tirefour | — | 84,2 | 1 347 | 5,3 |
| Skye | Dunvegan / Kilmuir (Flora MacDonald) | — | 67 / 64 | 1 079 / 1 022 | — |
| Eigg | Kildonnan | — | 56,9 | 911 | 3,6 |
| Man | King Orry's Grave / Tynwald / Meayll | — | 346–359 | 5 530–5 749 | 22 |
| Rathlin | — | — | 224 | 3 589 | 14 |

Iona est le seul concurrent sérieux au plan narratif (« le roi parmi ses fiers aïeux » = cimetière des rois), mais : aucune anagramme (REILIG ODHRAIN / IOMAIRE NAN RIGH / ST ORAN'S n'ont ni les deux M ni les deux O requis), aucune pierre « entourant » un roi précis, et 16 × 117,5 = 1 880 km reste dans la carte mais sans lettres. Staffa (Fingal) et Lochbuie : pas d'anagramme non plus.

## 4. Anagrammes (`a39_anagrammes_iles.py`)

- Noyaux testés : ROMAMOR (palindrome, A commun), ROMA+AMOR, ROME+AMOUR, ROMA+AMOUR, ROME+AMOR, ROMA+EROS, ROMA+VENUS, ROMA+CUPIDO, ROME+LOVE.
- Lettre du 10e père : C (Chaalons, texte français de la Règle, 10e père du concile en comptant le légat Matthieu d'Albano), M (Meaux, ordre latin / sans le légat). Vérifié sur le prologue (éd. Fordham/Upton-Ward) : Albano, Reims, Sens, Soissons, Paris, Troyes, Orléans, Auxerre, Meaux, Châlons, Laon, Beauvais.
- 60 trigrammes de Dieu (IEH, JEH, YAH, JAH, DEU, DEO, DIO, DIA, DUW, GOD, GOT, ELO, ELI, ADO, THE, ZEU, BOG, ALL, JUP, IOV, DOM, ODI, WOD, AMO, ISI, IAO, IAH…).
- Corpus : 4 424 noms GeoNames + 16 396 OS Open Names + Canmore (dont les noms après virgule « ARRAN, MACHRIE MOOR 5 » et sans chiffres) = **53 030 noms** sur 26 îles.
- **Strict** (noyau + C/M + trigramme) : **uniquement MACHRIE MOOR** (ROMAMOR + C + IEH), 30 entrées Canmore (cercles 1, 2, 3, 4, 10, 11, cairns, cistes), D = 192,65–194,06 km.
- **Large** (noyau + 4 lettres libres) : 5 faux positifs seulement — Home Farm Road (Skye, reste DEFH), Struanmore (reste NNTU), Talisker Moor (IKLT), Ardmore House (DEHU), Drumadoon Farm (Arran, DDFN) — aucun ne respecte C/M + Dieu. Taux de coïncidence large ≈ 5/53 030 ; la contrainte stricte divise encore par ~(26/2)·(17 576/60) ≈ 3 800 → **≈ 0,001 coïncidence attendue** ; Machrie Moor est donc à ~1 000 × le hasard.
- Note « étymologie » (FAQ06-007) : l'auteur prévient qu'un terme « varie selon les langues et les zones » — *Moor* / *Mor* / *Mòr* ; l'anagramme n'en a pas besoin, elle est exacte.

## 5. Compatibilité avec « 1F' = ιϚʹ = 16 »

- Cordes maximales de la zone des six pays : Tarifa → John o' Groats 2 523 km ; Cap Saint-Vincent → Cap Wrath 2 420 km ; Cabo da Roca → John o' Groats 2 256 km ; Tarifa → Malin Head 2 157 km.
- **16 × 193,2 = 3 091 km : impossible** quel que soit le départ (dépasse de 570 km la plus longue corde).
- Pour qu'une multiplication par 16 tienne : D ≤ 158 km (théorique), ≤ ~140 km en pratique (départ Montsalvage sur la carte, arrivée dans les six pays, et il faudrait un axe Portugal ↔ nord de l'Écosse). Îles concernées : Skye, Petites Îles, Coll/Tiree, Mull/Iona/Staffa/Ulva, Lismore, Kerrera, Luing/Seil, Colonsay/Oronsay. **Aucune n'a de lieu compatible avec les lettres**, et aucune n'a un POI « un point / plusieurs éléments au zoom » entourant un « roi » aussi net que *Fingal's Cauldron Seat*.
- Donc, si ιϚʹ = 16 est juste (lecture plausible : trois transcriptions de joueurs « mm », « 1F' », « if » ; l'auteur dit que « les guillemets » [la kéraia] indiquent la nature du terme), **l'opération n'est pas D × 16**. Alternatives à chiffrer en E11 : **D / 16 = 12,07 km** (traversée courte : cohérent avec « barque », « on passe tout proche d'un avant-dernier C », « 1 % d'écart ») ; 1,6 × D = 309 km ; 16 pris autrement (16 directions ? 16e partie du cercle = 22,5° — à rapprocher de « appliquer l'opération au centre du cercle », 07-031, et de « il vous faudra un rapporteur »). Avec D = 193 km, un facteur entier k n'est possible que pour k ≤ 12 ; k = 6 (nombre parfait des mathématiciens chez Vitruve) → 1 159 km ; k = 10 (nombre parfait des anciens) → 1 932 km, quasi la diagonale.
- Rappel FAQ 8 : « très parfaitement » peut être enlevé « sans changer le résultat du calcul » — le 16 (ou autre) doit sortir du symbole seul ; Vitruve ne sert qu'à le reconnaître.

## 6. Essais négatifs

- GeoNames seul (4 424 noms d'îles) : 0 anagramme — GeoNames n'a pas « Machrie Moor » (seulement Machrie, Machrie Water, Tormore).
- OS Open Names (16 396 noms) : 0 anagramme stricte ; « Machrie Moor » absent aussi (Machrie Bay/Wood/Water présents).
- Overpass OSM : overpass-api.de et miroirs injoignables depuis la session (connexion réinitialisée), overpass.osm.ch ne couvre que la Suisse → OSM non testé ; compensé par Canmore (88 628 sites de l'ouest de l'Écosse, 34 000 sur les îles).
- ROMA + AMOR séparés (12 lettres), ROME/AMOUR, EROS, VENUS, CUPIDO, LOVE : 0 toponyme.
- Iona : REILIG ODHRAIN, IOMAIRE NAN RIGH, ST ORAN'S CHAPEL, CLADH AN DISEIRT — aucune n'a 2 M.
- Man : KING ORRY'S GRAVE, TYNWALD, MEAYLL — pas d'anagramme, et D = 346–359 km (16 D = 5 500 km).
- Lieux « King/Righ/Fingal » des îles (GeoNames) : Portree (Port Rìgh), Kingsburgh, Beinn an Rìgh (Skye) ; Kingscross, King's Caves, Torr Righ Mòr (Arran) ; Kingarth (Bute) ; Loch Rìgh (Jura) ; Eilean an Rìgh (Ulva) ; Fingal's Cave (Staffa) ; Fionn Ard (Lismore) — aucun ne porte les lettres ni n'est « entouré » d'objets comptables.
- Lecture « 1F' = 16 » × 193 km : hors carte (voir §5).

## 7. Conclusion

Distance d'E10 = **193,4 km ± 0,2** (cercle 5 → Eilean Donan : 193,48 km ; barycentre des cercles 1–5 et 11 : 193,42 km ; tolérance 1 % de l'auteur = ± 1,9 km). Confiance 90 % (les 10 % restants : la gardienne serait ailleurs qu'Eilean Donan, acquis non retesté ici). **Le facteur 16 appliqué en multiplication est exclu par la géométrie de la carte** ; la lecture ιϚʹ reste possible seulement si l'opération est autre (division : 12,07 km ; ou 16 pris comme angle/partition au centre du cercle).
