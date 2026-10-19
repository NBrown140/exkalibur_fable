# A54 — La nouvelle garde (E7) est-elle le chemin royal (E4) déplacé ?

Rédigé le 19 octobre 2026. Lien transversal n° 1 du § V.4 de `00_SOLUTION_FINALE.md`. Question : la nouvelle garde d'E7 (Sainte-Chapelle → Rennes → Lorient) est-elle parallèle au chemin royal d'E4 (Tintagel → Silchester → Westminster) plutôt qu'à la garde d'E1 (León → Montségur), comme le dit la solution ? Si oui, qu'est-ce que cela change ?

Sources lues : `00_SOLUTION_FINALE.md`, `01`, `04`, `06`, `07`, `09`, `11`, rapports A4, A12, A14, A20, A49, A50, FAQ 1 à 7 (`faq_1_a_7_transcription.txt`), planche des enluminures (`Photos/00_parchemin_enluminures_vue_ensemble.jpg`).
Scripts (tous `uv run --with geographiclib python …`, dans `travail/scripts/`) :
- `a54_parallelisme.py` : caps selon cinq conventions, transport parallèle, la lame prise comme sécante, Monte-Carlo du hasard ;
- `a54_translation.py` : la nouvelle garde comme translation des quillons d'E4 ;
- `a54_parallele_seule.py` : la nouvelle garde tracée depuis la Sainte-Chapelle avec la seule direction d'E4, sans passer par Rennes.

Les distances sont calculées sur la sphère de 6 371,0088 km, et sur l'ellipsoïde WGS84 quand la conclusion en dépend. Les caps sont donnés comme des directions de droite, entre 0° et 180°.

## 0. Verdict

1. **Sur la carte, le parallélisme est réel et robuste.** Sur l'écran Mercator (Google Maps), le chemin royal est au cap 74,05°. La nouvelle garde est au cap 74,43° (Sainte-Chapelle → Rennes) ou 73,80° (Sainte-Chapelle → Lorient) : écart **0,25 à 0,38°**. Changer de point (Tintagel île ou village, Westminster abbaye, palais ou tour, Rennes cathédrale, portes Mordelaises, mairie ou Thabor, Notre-Dame au lieu de la Sainte-Chapelle) déplace ces caps de moins de 0,15°. La garde d'E1 est à **13,0°** de ces deux droites. **La solution a tort de dire la nouvelle garde « parallèle à la première garde ».** Elle n'est pas non plus « perpendiculaire à la lame » : elle coupe la lame à 80,9°.
2. **Ce parallélisme est celui de la carte, pas un parallélisme géométrique au sens strict.** L'accord de 0,09° entre les caps géodésiques (75,87° à Westminster, 75,95° à la Sainte-Chapelle) est un artefact. Ces deux caps sont mesurés en deux lieux distants de 343 km, alors que les méridiens convergent de 1,9° entre eux. Les mesures qui ne dépendent pas de la convention donnent **1,7 à 1,8°** d'écart : transport parallèle par cinq chemins, ou angle de chaque droite avec la lame d'E1. Un auteur qui trace sur Google Maps voit 0,3°. Un géomètre mesurerait 1,7°.
3. **Hasard.** Si l'on tire une direction au hasard sur 180°, la probabilité d'un accord à 0,38° près sur la carte est de **0,4 %**. Elle monte à **≈ 3 %** avec un modèle réaliste : un ancrage breton tiré au hasard autour de Dol, Rennes et Dinan, comme dans A12. Le chiffre de 00 (« environ 3 chances sur 1 000 », tiré de l'écart de 0,09°) est donc environ 10 fois trop optimiste. En revanche, la paire « garde E4 / garde E7 » était désignée d'avance par le texte (« déploya les quillons », « trace la nouvelle garde »). Elle ne sort pas d'un balayage de toutes les paires de droites, et c'est la seule paire de l'inventaire qui soit parallèle à moins de 1°. **Lien jugé réel à environ 65 %.**
4. **Le lien sert à quelque chose.** La direction d'E4, reportée depuis la Sainte-Chapelle *sans* passer par Rennes, redonne toute la nouvelle garde. Elle passe à 2,1 km de Rennes, 2,4 km de Paimpont et 2,0 km de Lorient, et sa croisée avec le royaume met Chartres à −0,15 %. Elle passe en revanche à **50 km de Dol**. Le lien tranche donc l'ambiguïté Dol / Rennes, principal point faible d'E7 (A12 : « Conan fuit *à* Dol »). Il donne aussi enfin une réutilisation à E4 et à Tintagel, ce qu'A49 cherchait.
5. **Ce qu'il ne change pas.** La droite d'E7 est la même, donc la croisée de Camors, Chartres (E9) et la suite sont inchangées. Il n'en sort aucun angle de 65° pour E11 (§ 6). Pour E12, il ne fournit aucun point : seulement un appui à la lecture des « trois chutes » (E1, E4, E7). Les essais de translation « longueur conservée » ne donnent rien de solide (§ 5).

## 1. Ce que disent les textes et les FAQ

| Source | Contenu | Portée pour le lien |
|---|---|---|
| E4 | « La Dame du Lac **déploya les quillons sur ce chemin royal** » | la garde est posée une deuxième fois, sur un axe anglais |
| E7 | « trace **la nouvelle garde** » | « nouvelle » par rapport à la dernière garde posée, qui est celle d'E4 |
| FAQ04-036, 07-197 | le roi d'E4 et celui d'E7 sont le même | lien narratif explicite E4 ↔ E7 |
| FAQ03-193 | garde = quillons « par abus de langage » | les deux mots désignent le même objet |
| FAQ02-200 ; 03-026 ; 03-123 | taille conservée ? « beaucoup trop tôt », « trop précis », « je ne répondrai pas » | la question de la **taille** est volontairement réservée (§ 5) |
| FAQ02-212 | les quillons déplacés en E4 sont-ils « ceux que l'on doit construire dans l'énigme » ? NRP | refus de dire si les quillons d'E4 sont « construits » ailleurs ; compatible avec une reprise en E7 |
| FAQ04-052 | les deux quillons restent-ils alignés, sans angle, toute la chasse ? NRP | l'orientation des quillons est un sujet que l'auteur protège |
| FAQ04-063 ; 04-076 ; 03-260 | déplacer les quillons ne déplace pas l'épée entière ; pas de nouvelle lame ; dans Sub rosa, « juste la garde » | on déplace un objet rigide, la garde seule : c'est bien une translation |
| FAQ03-209 | dans E4, les deux quillons ont-ils un lien de famille ? « Non, pas vraiment » | neutre |
| FAQ04-026 ; 04-085 ; 04-090 ; 03-088 | E7 est une droite sans fin, à tracer réellement, depuis le lieu très saint ; l'auteur ne dit pas où est l'étape importante | la nouvelle garde est une **droite**, pas un segment (§ 5) |
| FAQ03-095 | « passe par la déroute » est accepté | Rennes est un point de passage, pas l'origine |
| FAQ05-160 | la garde et le royaume doivent-ils se toucher (E9) ? NRP | sans effet si la garde est une droite |
| FAQ03-115 ; 07-102 | les solutions finales sont presque toujours réutilisées ; des résultats attendent d'être exploités | E4 ne servait à rien dans la solution (A49) |
| FAQ01-143 | « des confirmations très présentes dans le jeu » | un parallélisme visible sur la carte est une confirmation typique |
| FAQ06-289 | placement précis du pommeau, des quillons et de la pointe sur la planche : « Non » (sans importance) | limite la lecture de la planche (§ 7) |

Aucune FAQ ne dit que la nouvelle garde reprend la direction de la première. Les FAQ insistent sur les quillons *déplacés* d'E4 (taille, alignement, construction) : c'est l'objet qu'E7 reprend.

## 2. Mesures

### 2.1 Caps de chaque droite (`a54_parallelisme.py`, § 1-2)

| Droite | Mercator (écran) | Sphère, au départ | Sphère, à l'arrivée | WGS84, au départ / à l'arrivée | Longueur sphère (WGS84) |
|---|---|---|---|---|---|
| E1 garde León → Montségur | **87,09** | 84,58 | 89,61 | 84,59 / 89,62 | 604,9 (606,5) km |
| E4 Tintagel → Westminster | **74,05** | 72,26 | 75,87 | 72,30 / 75,91 | 336,4 (337,4) |
| E4 Tintagel → Silchester | 73,37 | 71,95 | 74,81 | — | 268,2 (269,0) |
| E4 Silchester → Westminster | 76,72 | 76,34 | 77,09 | — | 68,2 |
| E4 variantes : Tintagel île, village ; Westminster palais, tour | 73,94 à 74,08 | 72,15 à 72,28 | 75,75 à 75,89 | — | 336,1 à 336,7 |
| E7 Sainte-Chapelle → Rennes (cathédrale) | **74,43** | 75,95 | 72,93 | 75,99 / 72,98 | 308,2 (309,0) |
| E7 Sainte-Chapelle → Rennes : Mordelaises, mairie, Thabor | 74,42 à 74,44 | 75,93 à 75,95 | 72,92 à 72,95 | — | 307,3 à 308,4 |
| E7 Notre-Dame → Rennes | 74,50 | 76,02 | 73,00 | — | 308,5 |
| E7 Sainte-Chapelle → Lorient | **73,80** | 75,95 | 71,68 | 75,99 / 71,73 | 439,9 (441,1) |
| E7 variante Sainte-Chapelle → Dol | 83,56 | 85,10 | 82,02 | — | 303,0 |
| E5 royaume Carnac → Stonehenge | 12,85 | 12,39 | 13,34 | — | 409,0 |
| E11 Saint-Palais → Avalon | 67,41 | 64,97 | 69,91 | 65,04 / 69,98 | 607,7 (609,1) |

Écarts sur l'écran Mercator par rapport au chemin royal : Sainte-Chapelle → Rennes **+0,38°**, Sainte-Chapelle → Lorient **−0,25°**, garde d'E1 **+13,04°**, variante Dol **+9,50°**. Le tronçon Rennes → Lorient est seul à −1,75°, ce qui est normal : un segment de 132 km pris sur une géodésique courbée à l'écran.

Le choix des points ne change rien : toutes les variantes restent dans ± 0,15°. L'ellipsoïde WGS84 ne déplace les caps que de 0,04°.

### 2.2 Le piège des caps géodésiques

Sur la sphère, une droite (un grand cercle) change de cap le long de son parcours : 72,3° à Tintagel, 75,9° à Westminster. Comparer le cap du chemin royal à son extrémité est (Westminster) avec celui de la nouvelle garde à son extrémité est (Sainte-Chapelle) donne 0,08°. Mais ce chiffre dépend du choix des deux extrémités : en comparant Tintagel à Rennes, on obtient 0,67°. Il ne mesure donc pas un parallélisme. Trois mesures ne dépendent pas de la convention (§ 3 et 4 du script) :

| Mesure intrinsèque | Écart E4 / E7 | Écart E1 / E7 |
|---|---|---|
| Transport parallèle Westminster → Sainte-Chapelle (342,6 km) | 1,82° | — |
| Transport par d'autres chemins : Tintagel → Rennes, Tintagel → Lorient, Silchester → Rennes, d'un milieu à l'autre | 1,63 à 1,74° | 14,0 à 14,3° (Montségur ou León → Sainte-Chapelle) |
| Angle avec la lame d'E1 au croisement (la lame coupe les trois gardes) | E4 82,62°, E7 80,93° : **1,69°** | E1 95,19°, soit **14,3°** |
| WGS84 (transport, angles à la lame) | 1,81° ; 1,69° | 14,2° |

**Conclusion.** En géométrie stricte, la nouvelle garde fait 1,7° avec le chemin royal et 14,3° avec la garde d'E1. Sur l'écran Mercator, les chiffres sont 0,3° et 13°. Dans les deux cas, elle est **cinq à quarante fois plus proche** du chemin royal que de la garde d'E1. La phrase de 00, « parallèle à la première garde, perpendiculaire à la lame », est fausse sur les deux points : il y a 13 à 14° d'écart avec la garde d'E1, et l'angle avec la lame est de 80,9°, quand il est de 84,8° pour la garde d'E1.

### 2.3 Tracer la nouvelle garde sans Rennes (`a54_parallele_seule.py`)

Depuis la Sainte-Chapelle, on trace une droite parallèle au chemin royal, sans utiliser Rennes :

| Convention | Rennes | Dol | Paimpont | Lorient | Croisée avec le royaume → Chartres (341,4 km attendus) |
|---|---|---|---|---|---|
| (a) droite d'écran Mercator au cap de la corde d'E4 | 2,1 km | 50,4 km | 2,4 km | 2,0 km | 340,9 km, **−0,15 %** |
| (b) géodésique au cap qu'a E4 à Westminster (même cap à la boussole) | 0,5 km | 48,6 km | 1,7 km | 0,6 km | −0,16 % |
| (c) géodésique au cap transporté parallèlement | 9,8 km | 38,7 km | 9,8 km | 13,9 km | −1,86 % (échec au seuil de 1 %) |
| Rappel : Sainte-Chapelle → Rennes | 0 | 48,2 km | 1,2 km | 0,1 km | −0,15 % |

Avec la convention de la carte, (a) ou (b), la direction d'E4 suffit à reconstruire toute la nouvelle garde : Rennes, Brocéliande, Camors, Lorient et le contrôle de Chartres d'E9. Le contrôle échoue seulement avec le transport parallèle rigoureux (c), qu'aucun auteur n'utilise. Le lien fonctionne donc **dans la convention où l'auteur travaille, et seulement dans celle-là**. C'est cohérent avec le reste de la chasse : les distances de 00 sont aussi celles de Google Maps.

## 3. Probabilité d'un accord aussi bon par hasard (`a54_parallelisme.py`, § 6)

Les deux directions ont été fixées sans lien entre elles. La direction d'E4 est fixée par la légende : Tintagel, Silchester et Westminster. Celle d'E7 l'est par E6 (la Sainte-Chapelle, arrivée de la distance des 4 C) et par la tapisserie de Bayeux (la déroute, Rennes).

| Modèle du hasard | Écart ≤ 0,25° (Lorient) | Écart ≤ 0,38° (Rennes) | Écart ≤ 1° |
|---|---|---|---|
| Direction uniforme sur 180° | 0,28 % | 0,42 % | 1,1 % |
| Ancrage uniforme dans un disque de 70 km autour de Dol–Rennes–Dinan (modèle d'A12 ; caps entre 66 et 93°) | ≈ 2,3 % | ≈ 3,4 % | 9,0 % |
| Comparaison « intrinsèque » (transport ou angle à la lame), même disque | — | — | 9,4 % (≤ 1°) ; l'écart observé, 1,7°, est atteint dans ≈ 16 % des tirages |

Corrections à apporter :

- **Convention choisie après coup.** L'écart de 0,09° vient de la convention la plus favorable parmi environ quatre (corde Mercator, cap au départ, cap à l'arrivée, transport). Avec le disque breton, un écart ≤ 0,1° a 1 % de chances. Multiplié par le nombre de conventions, cela donne environ 4 %, comme pour la carte.
- **Paires regardées.** L'inventaire de A20 compte une quinzaine de droites, soit une centaine de paires. Avec des directions uniformes, la probabilité qu'*au moins une paire* soit parallèle à 0,38° près vaut environ 35 %. Si le lien avait été trouvé en balayant toutes les paires, il ne prouverait rien. Mais la paire E4 / E7 est désignée d'avance par le texte (les deux seules « gardes » déplacées, le même roi selon FAQ04-036). Il n'y avait que deux références possibles pour la nouvelle garde : la garde d'E1 ou les quillons d'E4. C'est aussi la **seule** paire de l'inventaire qui soit à moins de 1° sur l'écran ; la suivante, Camors → Chartres face au chemin royal, est à 4,3°.

**Estimation.** Pour une coïncidence fortuite, p vaut entre 0,4 % (hasard naïf) et 3 à 7 % (hasard réaliste, en comptant les deux références possibles). Si l'auteur a voulu ce parallélisme, la probabilité d'observer un tel accord à l'écran est d'environ 50 % (il devait tomber sur une ville historique, Rennes, à quelques kilomètres près). Le rapport de vraisemblance vaut donc entre 7 et 15. On part d'une probabilité a priori d'environ 25 % : les deux textes parlent de déplacer la garde, mais rien ne dit « parallèle ». On obtient alors **55 à 80 %, arrondi à 65 %** que le lien soit voulu. Le « 3 chances sur 1 000 » de 00 est à corriger.

## 4. Lecture proposée : une seule garde, posée trois fois

- **E1** : la garde est forgée sur l'Espagne et le Midi, León → Montségur, au cap 87° sur la carte.
- **E4** : la Dame du Lac la « déploie » sur le chemin royal, Tintagel → Westminster, au cap 74°.
- **E7** : depuis la Sainte-Chapelle, on « trace la nouvelle garde ». C'est la garde d'E4 portée de Londres à Paris en gardant son orientation (une translation : FAQ04-063, l'épée entière ne bouge pas ; FAQ04-076, pas de nouvelle lame). La déroute (Rennes) fixe la droite, Lorient et les bois la confirment.

Le vecteur de cette translation n'est pas arbitraire. **Westminster → Sainte-Chapelle mesure 342,6 km au cap 148,1°, et le tracé d'E6 (Tour de Londres → Battle → 341,4 km) mesure 341,6 km au cap 148,8°.** Le chemin royal finit à Londres, d'où part E6, et E6 arrive au départ d'E7. Ce n'est pas une coïncidence de plus à compter : Westminster et la Tour ne sont qu'à 3,7 km l'une de l'autre. C'est une chaîne de construction cohérente, E4 → E6 → E7.

Elle suit un même fil, celui du Conquérant :

- E2 : la Tour « dès Guillaume » ;
- E4 : Westminster sous la neige, sacre de Guillaume à la Noël 1066 (déjà évoqué dans `04`) ;
- E6 : Battle, c'est-à-dire Hastings ;
- E7 : la « déroute devant le Conquérant ».

## 5. Translations : la longueur et le centre (`a54_translation.py`)

| Hypothèse | Extrémité ouest obtenue | Lecture |
|---|---|---|
| Chemin royal reporté depuis la Sainte-Chapelle, longueur conservée (336,4 km sur la sphère) | 48,037 N, −2,046 : 6 km au-delà de la lame (croisement à 330,4 km), **9,5 km à l'est de Paimpont**, lisière est de Brocéliande | déjà vu en A49 § 3.3 |
| Même chose, translation sur l'écran Mercator (Westminster ↦ Sainte-Chapelle ; 336 km à l'écran font 355 km au sol à 48° N) | 47,977 N, −2,286 : 355 km de la Sainte-Chapelle, 0,95 km de la droite, 9,9 km au sud-ouest de Paimpont, dans la partie ouest du massif (vers Tréhorenteuc, coordonnées non vérifiées) | dans les bois |
| Translation par le vecteur exact d'E6 (Tour ↦ arrivée à 341,4 km) | 47,962 N, −2,360 ; 361 km ; 15,5 km de Paimpont | idem |
| Garde d'E1 (606,5 km) reportée depuis la Sainte-Chapelle | 47,27 N, −5,44 : en mer | rien |
| Demi-garde d'E1 (302,5 km) | à 5,7 km de Rennes | rien de nouveau |
| Glissement le long de la lame (le croisement avec la lame d'E4, X4, envoyé sur celui d'E7, X7) | Tintagel' à 44 km au-delà de Lorient (en mer) ; Westminster' à 148 km de la Sainte-Chapelle, 80 km de Chartres | rien |
| Garde d'E1 glissée le long de la lame (X1 ↦ X7) | Montségur' à 104 km de la Sainte-Chapelle, 42 km de Chartres | rien |
| Position du croisement avec la lame sur chaque garde | E1 : 378,5 / 226,4 km (62 / 38 %) ; E4 : 153,7 / 182,6 km (46 / 54 %) ; E7 : 330,4 km côté Sainte-Chapelle, 109,4 km côté Lorient | non conservée |
| Silchester' (étape intermédiaire reportée) | 68 à 78 km de la Sainte-Chapelle, à **28,6 à 30,7 km de Chartres** | rien (hors des 1 %) |

**Lecture.** Quelle que soit la convention, la garde d'E4 reportée avec sa longueur depuis Paris **finit dans Brocéliande** : entre 336 et 361 km, alors que la droite traverse le massif entre 335 et 365 km environ. On pense à « à travers les bois ». Mais trois réponses de l'auteur s'opposent à une garde qui finirait là :

- c'est une droite sans fin (FAQ04-026) ;
- elle « s'achève à l'Orient », Lorient étant à 440 km ;
- la FAQ 8 corrige « dans les bois » en « à travers les bois », ce qui empêche de conclure que la garde finit en forêt.

Une fois la droite d'E7 tracée, la chance qu'un segment de 336 km tombe en Brocéliande est d'environ 10 à 15 % : c'est une curiosité, pas une confirmation. **La taille conservée des quillons reste indécidable sur E7.** La meilleure confirmation de « taille conservée » reste celle d'A50 : la garde d'E1 mesure 606,5 km, l'ultime traversée d'E11 606,6 km. Elle ne passe pas par E4.

**Le centre.** Le milieu du chemin royal (51,107 N, −2,464) est à 14 km de la lame (croisement X4 à 14,4 km). Le milieu du segment Sainte-Chapelle → Lorient (48,339 N, −0,542, dans l'Orne) n'a rien de particulier. Aucune règle de centrage ne sort.

## 6. Conséquences sur les énigmes 9, 11 et 12

- **E9 (croisée garde × royaume → Chartres).** Rien ne change : la droite est la même. La croisée reste à 47,831 N, −3,006 en forêt de Camors, et Chartres à 340,35 km sur la sphère (−0,31 %) et à 341,32 km sur WGS84 (−0,03 %, le chiffre de 00). La conclusion ne change pas, les deux restant sous 1 %. Si l'on tient à une garde *segment* de la longueur d'E4, elle s'arrête en Brocéliande, 50 à 75 km avant le royaume, et la croisée disparaît. Cette lecture est exclue par FAQ04-026, et FAQ05-160 (« faut-il que la garde et le royaume se touchent ? » NRP) est compatible avec une droite qu'on prolonge. La garde d'E4 elle-même, prise comme « la garde » d'E9, reste rejetée (A14 : croisée à 5 km de Stonehenge, rien à 341 km vers l'est). Le lien renforce même E9 : il confirme que « la garde » d'E9 est la dernière posée, qui est le prolongement de celle d'E4.
- **E11 (l'angle de 65°).** Les directions d'E4 et d'E7, reportées à Saint-Palais, valent 73,4 à 75,2° : par la lame (Saint-Palais est sur la lame) ou par transport géodésique. L'ultime traversée est à 64,97° (géodésique) ou 67,41° (écran Mercator). L'écart est de 8 à 10°. A20 avait déjà testé ces parallèles (72,7° et 71,9° : Champoléon, La Chapelle-en-Valgaudemar). L'écart Mercator entre la garde d'E1 et celle d'E4/E7 vaut 13,0° : on a bien 5 × 13 = 65, mais c'est de la numérologie sans appui dans le texte, **écartée**. L'angle royaume × garde (59,5°) et l'angle chemin royal × royaume (61,2°) ne donnent pas 65 non plus. **Le lien n'aide pas l'angle.**
- **E12 (« Tombée par trois fois »).** Si E4 et E7 sont la même garde déplacée, la chasse pose la garde exactement trois fois : E1, E4, E7. Cela donne un sens concret à la lecture « trois chutes de la garde » (lien n° 3, A56), à côté de la lecture Passion. Mais aucun point n'en sort, et la suite du texte (« revenue là où elle n'avait jamais cessé d'être ») ne se calcule pas avec ces trois positions.
- **Remarque hors sujet, pour A55 et A56.** La lame d'E1 passe à **1,25 km de Glastonbury Tor** et à 2,3 km de l'abbaye de Glastonbury, l'« île d'Avalon » où l'on montra la tombe d'Arthur en 1191. Les quillons d'E4 la coupent à 8,5 km du Tor (51,071 N, −2,663). Ce n'est pas un test : avec une vingtaine de grands lieux arthuriens en Angleterre, il y a environ 10 % de chances qu'un d'eux tombe à 1,25 km de la lame. Mais « laissé son épée aux portes d'Avalon » mérite un regard.

## 7. L'enluminure 4 et la planche

Sur la planche (`Photos/00_parchemin_enluminures_vue_ensemble.jpg`), la garde de la grande épée peinte barre la deuxième rangée. Elle s'étend du bas de l'enluminure 3 (Tintagel, la grille SATOR) jusque dans l'enluminure 4 (Westminster sous la neige), et l'anneau de Silchester pend au quillon droit, dans l'enluminure 4. L'image dit donc littéralement « les quillons sont posés de Tintagel à Westminster, avec l'anneau du sacre ». Rien sur la planche ne relie cette garde à l'enluminure 6 (Sub rosa), et FAQ06-289 dit que le placement précis des quillons sur la planche est sans importance. C'est un appui faible à la lecture « les quillons d'E4 sont une vraie garde, réutilisable ». La neige, le cheval blanc et la souche (A50) ne sont pas concernés par ce lien.

## 8. Ce que le lien change, ce qu'il résout

| Point | Avant | Après A54 |
|---|---|---|
| E4 « cul-de-sac » (A49, contraire à FAQ03-115) | lieux sûrs, tracé inutilisé | **le tracé sert** : il donne la direction de la nouvelle garde. Tintagel (E3) en reçoit une suite. Réutilisation en partie seulement : E7 peut aussi se tracer avec Rennes seul. |
| E7, ancrage Rennes ou Dol | Rennes 80 %, Dol 12 % (Conan fuit *à* Dol) | la direction d'E4 désigne Rennes (2 km) et exclut Dol (50 km, 9,5° d'écart) : **Rennes ≈ 88 %, Dol ≈ 5 %** |
| E7, justification de « garde déplacée » | « parallèle à la première garde, perpendiculaire à la lame » (faux) | « parallèle, sur la carte, aux quillons déployés en E4 (0,3°) ; 13° de la garde d'E1 ; 81° avec la lame » |
| E7, confiance globale | 78 % | **≈ 82 %** (la lecture Dol perd du poids ; le reste ne change pas) |
| E4, confiance « déploiement des quillons » (65 % dans `04`) | lecture (a) « la droite » ou (b) « segment de 606,5 km » | lecture (a) confirmée : c'est une **direction** qu'E7 reprend ; ≈ 75 % |
| E9 | Camors → Chartres | inchangé (même droite) |
| E11, angle de 65° | non dérivé | **inchangé** : aucune piste |
| E12, « Tombée par trois fois » | deux lectures | la lecture « trois poses de la garde » gagne un appui concret, sans point nouveau |
| Taille des quillons (FAQ02-200…) | 606,5 = 606,6 km (E1 / E11, A50) | aucun apport d'E7 : la garde d'E4 portée depuis Paris finit en Brocéliande, ce qu'on ne peut pas exploiter |

Points ouverts que le lien **aide** à résoudre : le cul-de-sac d'E4 et de Tintagel ; le choix Rennes / Dol ; le sens de « nouvelle ». Points qu'il **n'aide pas** : l'angle de 65°, le symbole « 1F' », la clairière et la date de l'aube d'E12, le rôle du cheval blanc et de la neige d'E4 (ces deux derniers restent dans la lecture d'A50).

## 9. Ce qu'il faudrait changer dans 00

Les numéros de ligne sont ceux de `00_SOLUTION_FINALE.md` sur `main`, à la date de ce rapport.

1. **§ I.2, ligne 59** (« Exemples de réutilisation ») : remplacer « la garde de l'épée (énigme 1) sert de référence à la "nouvelle garde" de l'énigme 7, qui lui est parallèle » par « les quillons déployés sur le chemin royal (énigme 4) donnent la direction de la "nouvelle garde" de l'énigme 7, qui leur est parallèle sur la carte ».
2. **Énigme 7, « Le résultat » (ligne 388)** : supprimer « Elle est parallèle à la première garde et perpendiculaire à la lame ». Écrire à la place : « Sur la carte, elle est parallèle au chemin royal de l'énigme 4 (cap 74,4° contre 74,05° ; 13° de la garde d'E1 ; 81° avec la lame) : ce sont les quillons d'E4, portés de Londres à Paris. Tracée depuis la Sainte-Chapelle avec cette seule direction, elle passe à 2 km de Rennes et de Lorient, et à 50 km de Dol. » Dans « Limite », ajouter que ce parallélisme est celui de l'écran (Mercator) : en géométrie stricte, l'écart est de 1,7°.
3. **Énigme 7, « Confiance » (ligne 392)** : 78 % → **82 %**, en expliquant que l'ancrage Rennes passe à environ 88 % grâce à E4.
4. **Énigme 4, « Ce qu'on garde » (lignes 248-252)** : ajouter en tête « **La direction du chemin royal** : c'est celle de la nouvelle garde de l'énigme 7 (rapport A54) », et corriger « le lieu et le tracé, eux, ne resservent nulle part » en « le lieu ne ressert pas ; le tracé ressert par sa direction ». « Confiance » (ligne 254) : « réutilisation partielle » peut rester, précisée en « direction réutilisée en 7 ».
5. **§ V.1, « Fragile » (ligne 794)** : retirer E4 de la phrase « dont rien n'est réutilisé de façon nécessaire », ou la nuancer (« réutilisé comme direction en 7, sans être indispensable »).
6. **§ V.3, première puce (ligne 807)** : remplacer « notre nouvelle garde (énigme 7) se construit et se vérifie sans lui » par « il donne la direction de la nouvelle garde (énigme 7) et tranche entre Rennes et Dol ; Tintagel y gagne un rôle » ; garder la phrase sur l'échec de la croisée près de Stonehenge.
7. **§ V.4, point 1 (ligne 813)** : corriger les chiffres. Remplacer « en cap géodésique… 0,09° d'écart, environ 3 chances sur 1 000 par hasard » par : « l'accord de 0,09° entre les caps géodésiques est un artefact de convention ; en géométrie stricte (transport parallèle, angle avec la lame), l'écart est de 1,7°, contre 14,3° pour la garde d'E1. Probabilité d'un accord aussi bon sur la carte par hasard : 0,4 % (direction quelconque) à 3 % (ancrage breton quelconque). Lien jugé réel à environ 65 % (rapport A54). » Marquer le point comme traité.
8. **Annexe A, « Termes »**, si « garde » ou « nouvelle garde » y figure : préciser que la nouvelle garde est la garde d'E4 déplacée, non celle d'E1.
9. Hors de 00, pour mémoire (non modifiés ici) : la même correction s'applique à `07_sub_rosa.md` (« Résolution », point 3 : « quasi parallèle à la première garde ») et à `04_rex_dei_gratia.md` (ajouter une section « Réutilisations »).
