# A15 — Énigme 10 (Omnia vincit amor) : avocat du diable

Établi le 15 octobre 2026. J'ai testé les alternatives à la chaîne retenue (nappe → SCOTLAND → Eilean Donan → ROMA/AMOR + C (Châlons) + IEH → Machrie Moor → environ 193 km).

Les sources sont la FAQ 1 à 7 (`faq_1_a_7_transcription.txt`), la FAQ 8 (transcription `scratchpad/faq8dl/faq8.txt`, issue du dépôt guuigs/exkalibur), l'édition Curzon de la Règle du Temple (1886, OCR archive.org), le texte latin de la Règle (ora-et-labora.net, ldysinger.com), GeoNames (dumps GB, IE et IM) et OpenStreetMap.

Les scripts sont dans `scratchpad/e10/` : `solver.py`, `solver2.py`, `solver3.py`, `fp.py`, `fp2.py`, `fp3.py`, `key.py` et `dist.py`.

> **Verdict en une phrase.** Aucune alternative ne fait mieux que la chaîne actuelle. Deux points changent pourtant :
> 1. L'anagramme « MACHAIRE MOOR » est une graphie inventée, introuvable en ligne. La même solution sort **parfaitement**, avec la **vraie** graphie *Machrie Moor*, si « Rome et Amour » donne le palindrome **ROMAMOR** (7 lettres, ROMA et AMOR soudés sur leur A commun). C'est le **seul** résultat de tout le corpus.
> 2. Le « 10e père » dépend de la version de la Règle. Le texte **français** donne Châlons (C). Le texte **latin** insère l'évêque de Chartres et donne **Meaux (M)**. La chaîne n'est cohérente qu'avec la version française.

---

## 1. Le 10e père

### 1.1 Règle du Temple : texte français et texte latin

La source est l'édition Curzon, *La Règle du Temple*, 1886, §6, p. 16-17. Le titre de la liste est littéralement « **Les nons des peres qui furent au concile** » ; en latin, « *Nomina patrum residentium in consilio* ». Le mot « pères » est donc **dans le texte**, ce qui appuie fortement la piste de la Règle du Temple (cf. FAQ06-074, où l'auteur juge « dommage » de dire si « père » est un titre).

| Rang | Texte français (Curzon ; Upton-Ward le traduit) | Texte latin (même page Curzon ; ora-et-labora ; Dysinger) |
|---|---|---|
| 1 | Mathe, évêque d'Albane, légat | Matthaeus Albanensis |
| 2 | R[enaut], archevêque de Rains | R[ainaldus] Remensis |
| 3 | H[enri], archevêque de Sens | He[nricus] Senonensis |
| 4 | G[ocelin], évêque de Soissons | **G[aufridus] Carnotensis (Chartres)** |
| 5 | évêque de Paris | G[oslenus] Suessonum (Soissons) |
| 6 | évêque de Troies | Parisiacensis |
| 7 | évêque d'Orliens | Trecensis |
| 8 | évêque d'Ausuerre | Aurelianensis |
| 9 | évêque de Meaus | Autisiodorensis |
| **10** | **évêque de Chaalons → C** | **Meldensis (Meaux) → M** |
| 11 | évêque de Loon | N. Catholonensis (Châlons) |

Curzon le dit en note : « *Le texte français omet ici l'évêque de Chartres, Geoffroi de Lèves* ».

- **Avec le texte français**, la Terre est *Chaalons*, *Catalaunum* ou *Champagne* : la lettre est C, quelle que soit la langue retenue pour la Terre. C'est robuste.
- **Avec le texte latin**, la Terre est *Meaux*, *Meldis* ou *Meldensis* : la lettre est M. On pourrait aussi lire *Brie* (B). Le solveur ne trouve **aucun** toponyme avec M (voir le §2). La branche latine ne mène donc nulle part, ce qui plaide pour la version française. Clin d'œil gênant : la nappe reproduit le vitrail de **Chartres**, et c'est justement l'évêque de Chartres qui fait basculer le décompte.

Les autres contraintes sont toutes respectées par Châlons et Meaux : personne réelle (FAQ06-008), moins de 500 ans de vie (FAQ05-142), Terre = lieu de « travail », c'est-à-dire le siège épiscopal (FAQ05-011), et dix sièges tous différents (FAQ06-050).

Si l'on comptait seulement les « suffragants », la liste française n'en compte que 9. Cette lecture est impossible.

### 1.2 Autres listes de « pères » : toutes éliminées par la FAQ

| Liste | 10e | Lettre | Verdict |
|---|---|---|---|
| Patriarches de la Genèse (Adam … **Noé**) | Noé, Terre = Ararat | A | **Exclu** : Noé vit 950 ans (FAQ05-142, moins de 5 siècles) et n'est pas une « vraie personne » (FAQ06-008) |
| Papes (Pierre … Pie Ier) | Pie Ier, Rome | R | **Exclu** : les 10 Terres doivent être différentes, or tous les papes travaillent à Rome (FAQ06-050) ; Pie est hors sujet (« numéro 1 », FAQ05-069) |
| Abbés de Cîteaux ou de Clairvaux | — | — | **Exclu** : tous ont la même Terre (FAQ06-050) |
| Grands maîtres du Temple (Hugues de Payns … **Gérard de Ridefort**) | Ridefort | J (Jérusalem) | **Exclu** : même Terre pour tous (FAQ06-050) ; ce sont des « maîtres », pas des « pères » |
| Règle de saint Benoît ou de Cîteaux (« respecter la règle à la lettre » est la devise cistercienne) | aucune liste de pères numérotée | — | Pas de 10e père identifiable |
| Pères de l'Église | aucun ordre canonique | — | Ne passe pas FAQ06-294 (il faut des cryptos antérieurs) |

**Conclusion.** La Règle du Temple est la seule liste qui satisfait toutes les contraintes FAQ. Le C repose sur le texte français. **Confiance que la lettre est C : 75 %** (M : 20 %, autre : 5 %).

---

## 2. Solveur d'anagrammes

### 2.1 Méthode

Le corpus compte **93 554 noms** :
- GeoNames GB, IE et IM, restreint à la boîte 53-59,5° N et 8,6-2° O, avec les noms alternatifs ;
- OpenStreetMap, avec tous les objets nommés (`name`, `name:*`, `alt_name`, `old_name`) d'Arran, Bute, Cumbrae, Mull, Skye, Eigg, Canna et South Uist. Overpass a renvoyé des erreurs 502 en série pour Islay, Jura, Iona, Man et Anglesey, qui ne sont couvertes que par GeoNames.

Les noms ont été découpés en sous-séquences de mots, pour attraper par exemple « Machrie Moor » dans « Machrie Moor Stone Circle 2 ».

La recherche :
- 24 préfixes de Dieu : IEH, JEH, YAH, JAH, YHW, JHV, ELI, ELO, ADO, DEU, DEI, DIE, DIO, DIA, DUW, GOD, GOT, THE, ALL, BOG, ELY, SHA, DIU, TEO ;
- les **26** lettres possibles pour le père ;
- plusieurs « noms » de Rome/Amour : ROMA+AMOR (8 lettres), ROMAMOR (7), ROME+AMOUR, ROMA+AMORE, ROMA seul, AMOR seul ;
- anagramme **parfaite** exigée (FAQ04-174), puis tolérance de ±1 lettre pour les variantes.

### 2.2 Résultats

| Base Rome/Amour | Toponyme | Lettre + Dieu | Situation | Verdict |
|---|---|---|---|---|
| **ROMAMOR (7)** | **Machrie Moor** (Arran) | **C + IEH** | 193,1 km, cap 176° depuis Eilean Donan | **Seule solution** de toute la base avec cette base (5 noms contiennent ROMAMOR, un seul se décompose en lettre + Dieu) |
| ROMA+AMOR (8) | Memorial Road (Mull) | ELI+D, DEI+L, DIE+L | 80 km, cap 205° | Une route ; il n'y a pas de père en D ou en L ; rien n'« entoure un roi ». Faux positif |
| ROMA+AMOR (8) | Tom a' Mhoraire (Perthshire) | IEH+T, THE+I | Continent, cap 136° | Pas sur une île. Faux positif |
| ROMA+AMOR (8) | « MACHAIRE MOOR » (solution actuelle) | C + IEH | — | **Graphie inexistante** : aucune occurrence en ligne ; le gaélique est *Sliabh Mhacharaidh* et OSM donne *Mhacharaidh* |
| ROMA ou AMOR seul | Baile Mòr (Iona, ELI+B), Eachroim (Irlande, IEH+C), Ormidale (ELI+D) | divers | — | Base trop courte : plus de 30 faux positifs, et l'auteur dit que Rome **et** Amour sont nommés |
| ROMA+AMOR ou ROMAMOR **+ M** (texte latin de la Règle) | aucun | — | — | **Aucun résultat** |

**Points clés :**
- Avec ROMA+AMOR, aucun toponyme réel ne passe avec C. La solution actuelle n'existe qu'à condition d'écrire « Machaire ». C'est la plus grosse faiblesse de la rédaction actuelle. FAQ06-007 et FAQ06-171 (« ça dépend de l'étymologie ») peuvent la couvrir, mais ces réponses portent sur l'« anagramme imparfait de l'enluminure 5 », probablement SCOTLAND.
- **ROMAMOR** répare tout. C'est un palindrome : les deux mots qui « tournoient » et « reviennent » sont lus ROMA puis, demi-tour sur le A, AMOR. Il compte 7 lettres ; FAQ07-275 dit que ce nombre est « trouvable », et FAQ05-042 que c'est « à vous d'en déterminer le nombre et le détail ». La FAQ 8 confirme que le narrateur « a écrit des palindromes ». Avec C et IEH, on obtient **exactement MACHRIE MOOR** (11 lettres : A, C, E, H, I, M×2, O×2, R×2) : anagramme parfaite, graphie officielle.
- **Biais à signaler.** ROMAMOR a été trouvé en partant de la cible. L'argument reste fort parce que c'est la seule décomposition sur près de 94 000 noms et qu'elle redonne C, la lettre obtenue indépendamment par la Règle (texte français).

### 2.3 Les autres dieux

Le reste de MACHRIE MOOR après ROMAMOR et C est {E, H, I}. Le seul nom de Dieu possible est **IEH** (Iehova ou Iehovah, forme latine de la Renaissance). En FAQ 8, à « faut-il utiliser le nom latin de Dieu ? », l'auteur répond « ça fait partie de l'énigme », ce qui est compatible.

ELI, DEU, DIA, GOT et les autres ne produisent **aucun** toponyme insulaire avec C, ni d'ailleurs avec aucune autre lettre. La seule exception est Memorial Road, déjà écartée.

Faiblesse restante : FAQ07-237 décrit « un dieu familier dans le contexte de la chasse ». Iehova n'apparaît pas explicitement dans les énigmes ; il faudrait trouver où (Tétragramme dans une enluminure ?).

---

## 3. Autres châteaux « jadis accessibles uniquement par bateau »

Rappel des contraintes : le pays doit être SCOTLAND ; la bannière porte FAC ET SPERA (cimier Matheson) ; l'accès n'était possible que par bateau « à l'époque », donc il ne l'est plus aujourd'hui (FAQ07-083) ; il faut un lien avec le Graal (FAQ07-112) ; il y a un clin d'œil geek (FAQ06-105) ; il n'y a « qu'un bon château » (FAQ06-145).

| Château | Clan | Accès | Compatibilité avec la bannière et la nappe | Île au sud et distance × π | Verdict |
|---|---|---|---|---|---|
| **Eilean Donan** | **Matheson** (légende de fondation, connétable en 1539) | Îlot, pont des années 1920 | ✓✓ | Arran à 176° ; Machrie Moor à 193,4 km | **Retenu** |
| Castle Stalker | Stewart d'Appin | Îlot (encore aujourd'hui par bateau ou à gué) | ✗ (pas Matheson) ; clin d'œil Monty Python fort | Aucune île plein sud pertinente ; 0 objet dans la tolérance de 1 % | Écarté |
| Kisimul (Barra) | MacNeil | Toujours par bateau | ✗ ; contredit « à l'époque » | Arran est à 137° (sud-est) ; 10 % des points d'Arran entrent dans 1 % | Écarté |
| Castle Tioram | Clanranald | Île à marée | ✗ | 0 | Écarté |
| Lochleven | Douglas (Marie Stuart) | Toujours par bateau | ✗ | Aucune île au sud | Écarté |
| Threave | Black Douglas | Toujours par bateau (île de la Dee) | ✗ ; contredit « à l'époque » | **Anglesey à 185° : Bryn Celli Ddu (tombe à couloir) à 193,56 km, soit 0,02 %** | **Faux positif instructif**, écarté par la bannière |
| Kilchurn | Campbell | Ancienne île | ✗ | 0 | Écarté |
| Urquhart | Grant | Promontoire, pas une île | ✗ (et déjà utilisé en E1) | Arran ou Islay 1-10 % | Écarté |
| **Lews Castle** (Stornoway) | **Matheson** (Sir James Matheson, 1847) | Sur l'île de Lewis, donc toujours par bateau | Bannière Matheson ✓, mais construit au XIXe siècle et contredit « à l'époque » | Mull à 173° : Macquarie Mausoleum à 0,1 % | Alternative la plus sérieuse, **écartée** (anachronisme, aucune anagramme) |
| Caisteal Maol (Kyleakin) | MacKinnon | Promontoire | ✗ | Arran (Machrie) à 0,7 % | Écarté |

Eilean Donan reste le seul château qui réunit Matheson, un îlot rattaché au XXe siècle et *Highlander*. **Confiance : 80 %** (Lews Castle 5 %, Stalker 5 %, autre 10 %).

---

## 4. La distance et le test de faux positifs

### 4.1 Valeurs (Eilean Donan, 57.2740 N, 5.5161 O)

| « Elles » | WGS84 | × π | Écart avec Saint-Palais → château Bayard (607,96 km) | Sphère (MyMaps) | × π | Écart avec la sphère (606,59 km) |
|---|---|---|---|---|---|---|
| Cercle 1 | 193,44 | 607,7 | −0,04 % | 193,17 | 606,9 | +0,04 % |
| Cercle 3 | 193,38 | 607,5 | −0,07 % | 193,11 | 606,7 | +0,01 % |
| Cercle 5, siège de Fingal | 193,48 | 607,8 | −0,02 % | 193,21 | 607,0 | +0,07 % |
| Point Maps « Machrie Moor Standing Stones » | 193,49 | 607,9 | −0,02 % | 193,22 | 607,0 | +0,07 % |

Pour la tour d'Avalon (609,07 km en WGS84, 607,70 km sur la sphère), l'écart est d'environ −0,2 % en WGS84 et de −0,1 % sur la sphère. C'est dans la tolérance de 1 %, mais **moins bon que le château Bayard**. Le cap 65° n'est pas dérivé : il est **ajusté** sur l'arrivée (E11 §3). La seule coïncidence réellement indépendante est donc **une** égalité de longueurs.

### 4.2 Combien de combinaisons donneraient une coïncidence comparable ?

Test 1 (`fp2.py`, OSM). Parmi les 56 objets historiques ou archéologiques nommés d'**Arran**, vus d'Eilean Donan :
- **19 (34 %)** tombent dans ±1 % de 607,96 km ;
- **11 (20 %)** tombent dans ±0,1 %.

Ces derniers sont les cercles de Machrie, mais aussi Dunan Beag, la pierre levée de Ballymichael, Clauchland Point… Les sites sont regroupés au centre-ouest de l'île, qui tombe pile dans la bande. **Une fois Eilean Donan et Arran choisis, la distance ne discrimine presque pas le site.**

Test 2 (`fp3.py`, GeoNames, toutes les îles au sud de chaque château). Part des points d'une île qui tombent dans la tolérance :

| Château → île | Dans 1 % | Dans 0,1 % |
|---|---|---|
| Eilean Donan → Arran | 10 % | 1,2 % |
| Eilean Donan → Islay | 3 % | 0,3 % |
| Kisimul → Arran (137°) | 10 % | 1,8 % |
| Threave → Anglesey | 17 % | 0,9 % |
| Lews → Mull | 12 % | 1,2 % |
| Lews → Tiree | 32 % | 2,7 % |
| Lews → Lismore | 30 % | 5,5 % |
| Caisteal Maol → Arran | 12 % | 2,4 % |
| Loch an Eilein → Arran | 15 % | 4,2 % |
| Lochindorb → Bute | 30 % | 2,7 % |
| Urquhart → Arran | 10 % | 1,2 % |
| Urquhart → Islay | 8 % | 0,9 % |
| Stalker, Tioram, Kilchurn, Lochleven | 0 | 0 |

- Sur **12 châteaux insulaires ou quasi insulaires** testés, **8** ont au moins une île au sud où un site tombe dans la tolérance de 1 %.
- **3** combinaisons tombent dans 0,1 % sur un site « notable » : Eilean Donan → Machrie Moor, **Threave → Bryn Celli Ddu**, et Lews Castle → Macquarie Mausoleum, à la limite.
- Un tirage au hasard (château, île au sud, site) passe la tolérance du jeu (1 %) dans environ 10 % des cas, et la tolérance 0,05 % dans environ 1 % des cas.

Il faut ajouter l'effet « regarder ailleurs » :
- 6 cercles au choix (étalés sur 0,1 km) ;
- deux arrivées possibles (Bayard ou Avalon) ;
- sphère ou ellipsoïde ;
- multiplicateur π, φ ou 16 ;
- Montsalvage = Saint-Palais ou Winchester.

La probabilité de trouver « une » coïncidence à 0,1 % par hasard est donc de l'ordre de **5 à 10 %**.

### 4.3 Lecture

- La coïncidence D × π ≈ Saint-Palais → château Bayard **confirme bien le couple (Eilean Donan, centre-ouest d'Arran)**, avec un rapport de vraisemblance de l'ordre de 10 à 20. Elle **ne prouve pas** Machrie Moor en particulier : un cairn voisin donnerait le même résultat.
- Ce qui désigne Machrie Moor, c'est l'anagramme (ROMAMOR + C + IEH, unique) et la sémantique : cercles de pierres **autour** du « siège de Fingal », roi légendaire, au milieu de cairns funéraires (les « aïeux », FAQ07-076). La FAQ 8 précise qu'il faut compter « elles », pas les aïeux, et qu'« elles » sont à proximité immédiate. La FAQ 8 dit aussi que « la distance [château → île] est suffisante pour être multipliée », ce qui colle à D × π.
- **Contre-exemple utile.** Threave → Bryn Celli Ddu (Anglesey, « île des rois » de Gwynedd, tombe à couloir) donne 0,02 %, aussi bien que Machrie. Il n'est écarté que par la bannière, par « à l'époque » et par l'absence d'anagramme. La coïncidence de distance seule **ne suffit donc pas**.

---

## 5. Faiblesses restantes (par ordre de gravité)

1. **Texte français ou latin de la Règle.** C n'est valable qu'avec le texte français, qui omet Chartres. Si l'auteur a compté sur le latin, le 10e père est Meaux (M) et toute la chaîne s'effondre. Contre-argument : le solveur ne trouve rien avec M.
2. **« MACHAIRE » est une graphie inventée.** Il faut remplacer l'argument dans `10_omnia_vincit_amor.md` par **ROMAMOR (7 lettres) + C + IEH = MACHRIE MOOR**, anagramme parfaite et unique. C'est à proposer ; je n'ai pas modifié le fichier.
3. **IEH comme Dieu « familier dans la chasse »** (FAQ07-237) : je n'ai trouvé aucune occurrence de Iehova dans les énigmes.
4. **Le cap 65° est ajusté**, pas dérivé. La confirmation d'E11 se réduit à une égalité de longueurs, avec environ 1 % de chance d'être fortuite à 0,05 % près, et environ 10 % en tenant compte de l'effet « regarder ailleurs ».
5. **Couverture du corpus.** Overpass a échoué pour Islay, Jura, Iona, Man et Anglesey, qui ne sont couvertes que par GeoNames (moins de micro-toponymes). Il faudrait refaire passer `solver3.py` quand Overpass répond.
6. **Arran ne figure pas explicitement sur la carte du jeu** (FAQ07-054 : l'île y « apparaît bien »). C'est à vérifier visuellement sur `00_carte_generale_excalibur.jpg`.

## 6. Confiance révisée

| Élément | Avant | Après | Motif |
|---|---|---|---|
| Nappe → SCOTLAND | 85 % | 85 % | Non retesté |
| Château = Eilean Donan | 70 % | **80 %** | Seul château Matheson compatible avec « à l'époque » ; seul à produire une anagramme |
| 10e père = Châlons (C) | — | **75 %** | Le texte français le confirme (« Les nons des peres ») ; le texte latin donne M (risque de 20 %) |
| Dieu = IEH | — | **65 %** | Seul compatible avec Machrie Moor ; « familier » non démontré |
| Rome/Amour = ROMAMOR (7) plutôt que ROMA+AMOR (8) | — | **60 %** | Seule lecture qui donne une graphie réelle |
| Lieu = Machrie Moor | 65 % | **75 %** | Anagramme parfaite et unique sur environ 94 000 noms, plus le siège de Fingal |
| Distance ≈ 193,1 km sur la sphère (193,4 en WGS84) | 65 % | **70 %** | Dépend des points précédents ; la cohérence avec D × π est réelle mais peu discriminante |
| **Chaîne E10 complète** | ~55 % | **≈ 65 %** | |

**Recommandation.** Réécrire le §3 de `10_omnia_vincit_amor.md` : remplacer « MACHAIRE MOOR » par **ROMAMOR + C + IEH = MACHRIE MOOR**, citer explicitement Curzon §6 (« Les nons des peres qui furent au concile », texte français sans Chartres), et signaler le risque du texte latin (Meaux, M).
