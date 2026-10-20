# A70 — Tests du ciel de l’enluminure 9, des troisième/onze et de la concaténation

20 octobre 2026. Revue contradictoire de `A24`, `A28`, `A29`, `A34`, `A64`–`A67` et de `12_ad_vitam_aeternam.md`. Les fichiers existants ont été lus en lecture seule. Script reproductible : `solutions/travail/scripts/a70_ciel_et_3e_11e_tests.py` (exécuté avec `/Users/nbrown/miniconda3/bin/python3`).

## Conclusion en bref

1. **Le modèle « mardi → lundi = six étapes du récit » d’A66 n’est pas confirmé.** Il attribue aux paires plusieurs réponses séparées (Mars au loup, Vénus à l’émeraude, Saturne au diamant), malgré la règle explicite « une paire = une seule chose » ; étoile = Mercure et arc-en-ciel = Jupiter sont des remplissages de la suite planétaire, pas des correspondances établies. La lecture peut constituer une piste de déclic, mais elle ne donne actuellement ni cap ni point nouveau et contrevient à « ils ne racontent pas une histoire » si on la plaque sur les étapes narratives. **Confiance dans le décodage intégral d’A66 : faible, environ 10–20 %** (estimation de travail, non fréquence mesurée).
2. **L’enluminure 11 encode réellement une géométrie remarquable :** les diagonales des roches 3–11 et 5–1 mesurent respectivement environ 1 402,04 et 1 401,86 px (écart 0,013 %). Mais aucune règle sans choix libre n’en fait deux jonctions du terrain à 1 850 m du bon départ. La mise à l’échelle 3–11 = 1 850 m et le nord en haut donne depuis le rempart un 11e théorique à environ 145 m de la jonction BD TOPO la plus proche ; le centre de croix aligné sur K1 ne satisfait pas l’échelle.
3. **Le « 10 stades plein est depuis le château Bayard » n’est pas une solution stricte.** Château-centre → K1 = 1 802,0 m, soit −2,59 %, hors de la tolérance de ±1 %. Le ruisseau voisin donne 1 852,5 m, mais ce point a été choisi après coup, n’est pas une jonction de l’inventaire et n’est pas identifié comme le 3e ou le 11e. Parmi 1 367 jonctions, 22 sont dans l’anneau strict autour de Bayard, mais aucune n’est à moins de 1° de l’est.
4. **La « concaténation » est vraisemblablement une combinaison de résultats, mais sa grammaire n’est pas établie.** Les FAQ ne disent ni quels objets concaténer ni si l’opération est textuelle, arithmétique ou cartographique. La seule conclusion sûre est qu’il faut réunir plusieurs découvertes d’E12 pour produire une jonction ; aucun assemblage testé ne justifie encore une jonction précise.

---

## 1. Le ciel de l’enluminure 9 et les astres du parchemin

### 1.1 Inventaire, sans confondre numéro d’enluminure et numéro d’énigme

Le tableau ci-dessous reporte les motifs astraux relevés dans `A28`/`A34` et le lien enluminure–énigme de `A34`. « Non relevé » signifie qu’aucun astre n’est identifié dans ces rapports, et non qu’une nouvelle inspection exhaustive a prouvé son absence.

| Enluminure | Énigme associée (`A34`) | Astre / motif céleste observé | Couleur décrite | Lettrine de l’énigme associée |
|---:|---:|---|---|---|
| 1 | E1 | Disque rouge, soleil ou lune (FAQ : la couleur importe ; l’identification est laissée au joueur) | Rouge | I, gueules |
| 2 | E2 | Aucun astre identifié dans A28/A34 | — | T, sinople |
| 3 | E3 | Lune/disque lunaire | Bleu | E, argent |
| 4 | E4 | Aucun astre identifié dans A28/A34 ; neige et crabe | — | R, argent |
| 5 | E10 | Nappe étoilée / zodiaque | Étoiles sur fond sombre | O, sable |
| 6 | E7 | Aucun astre identifié dans A28/A34 | — | S, sinople |
| 7 | E6 | Mercure ailé ; figure de la Vierge également relevée | Tunique dorée, manteau rouge ; ailes vertes | L, argent |
| 8 | E9 | Planète identifiée comme Jupiter dans A34/A28 | Rose-pourpre | N, « bleu royal tirant vers le violet » (azur/pourpre non tranché) |
| 9 | E12 | Glyphe sous le loup, étoile blanche, arc-en-ciel, croissant de lune ; arbre aux pommes d’or à traverser | Glyphe/étoile pâles, arc multicolore, croissant gris-bleu, fruits d’or | A, arc-en-ciel |
| 10 | E5 | Soleil à visage | Or | L, or |
| 11 | E11 | Ciel rouge ; aucun corps céleste identifié sans ambiguïté | Rouge | C, sable |
| 12 | E8 | Rayons de lumière par la porte | Non déterminée | U, gueules |

Le relevé des **lettrines par énigme** (et non par numéro d’image) est donc : E1 gueules, E2 sinople, E3 argent, E4 argent, E5 or, E6 argent, E7 sinople, E8 gueules, E9 bleu royal tirant vers le violet, E10 sable, E11 sable, E12 arc-en-ciel. Le A d’ouverture du préambule est or sur fond sinople. Cette transcription suit la vérification photographique d’A34 § 2 et 4.

Deux limites importantes à l’argument « astres colorés → émaux → planètes » :

- Le disque de l’enluminure 3 est décrit comme une **lune bleue**, alors que l’azur est associé à Jupiter dans la table héraldique usuelle. La nature de l’objet et sa couleur ne pointent donc pas vers la même planète.
- La planète de l’enluminure 8 est identifiée comme **Jupiter**, mais sa teinte est rose-pourpre ; le pourpre est associé à Mercure dans la table d’A24/A28. Inversement, E9 a une lettrine bleu-violet dont l’identification azur/pourpre reste ouverte.

Les autres astres aident à reconnaître un vocabulaire planétaire (Mercure ailé en 7, Jupiter en 8, Soleil en 10, astres colorés en 1 et 3), mais ne valident pas une table univoque « couleur de l’astre = planète = lettrine » pour l’ensemble.

### 1.2 Les contraintes et le test « une paire = une chose »

Contraintes déterminantes : lecture de gauche à droite (`FAQ05-019`) ; les signes en paire se décodent ensemble (`FAQ07-143`) et donnent finalement **une seule chose** (FAQ 8) ; le loup ne pouvait pas être remplacé (`FAQ 8`) ; les astres des autres enluminures aident, et un élément unique explique la majorité des signes (FAQ 8) ; code universel, non phonétique (`FAQ06-059`, `06-138`) ; les symboles ne racontent pas une histoire et identifient un élément crucial (`FAQ07-134`, `07-198`). L’ancre est l’avant-dernière étape (`FAQ06-181`) et l’arbre doit être traversé pour atteindre le dernier symbole (`FAQ06-226`).

Le résultat ne doit être ni un lieu ni un personnage (FAQ 8) ; le ciel est à interpréter une fois la zone connue (`FAQ06-067`), et n’est pas une description du soldat rouge. Ce sont donc des contraintes d’identification d’un élément final, pas une autorisation à attribuer chaque motif à une étape du trajet.

| Position | Signe(s) | Lecture la plus favorable à la table planétaire | Test strict de la paire / de l’élément | Évaluation |
|---:|---|---|---|---|
| 1 | Loup + glyphe | Si le glyphe est le Scorpion, le domicile astrologique de Mars, et si le loup est l’animal de Mars, les deux peuvent converger vers Mars. | Le glyphe a aussi été lu ☿ (Mercure) par A24/A28 et ♀ (Vénus) ailleurs ; E7 donne bien un Mercure ailé, mais aucun lien universel établi ne fait du loup un attribut de Mercure. La lecture Scorpion → Mars dépend d’une lecture graphique contestée et d’une convention astrologique supplémentaire. | Possible, non tranchée ; la paire ne désigne pas sûrement une seule chose. |
| 2 | Étoile blanche à cinq branches | Mercure / mercredi dans A66, parce que ce jour suit le mardi supposé. | Une étoile seule n’est pas, dans la table de Sicile, un synonyme univoque de Mercure. C’est une complétion de la séquence des jours, pas un décodage direct du signe. | Non démontré. |
| 3 | Arc-en-ciel | Jupiter / jeudi dans A66, par Iris et/ou pour compléter la suite. | Ni la couleur de l’arc-en-ciel, ni le tableau des sept émaux ne l’identifient à Jupiter. La justification mythologique n’est pas une règle cosmologique universelle. | Non démontré. |
| 4 | Âne + émeraude verte | L’émeraude = sinople = Vénus (et, dans la semaine planétaire, vendredi). | L’émeraude fournit à elle seule la correspondance à Vénus ; le rôle de l’âne n’est pas expliqué par cette table. Le « dos d’âne » et la roche mouillée/moussue sont des lectures du paysage final, pas une équivalence universelle âne + gemme = un objet. | Échec du critère « une seule chose » en l’état. |
| 5 | Ancre noire + diamant | Diamant = Saturne ; noir = sable, également associé à Saturne. | C’est la meilleure paire : les deux indices convergent vers Saturne, ou le jour correspondant, sans jeu de mots. L’affirmation que l’ancre serait l’avant-dernière étape est indépendante et compatible, mais la souche n’est pas impliquée par la seule table. | Cohérente comme correspondance, destination sur le terrain non prouvée. |
| arbre à traverser | Pommier / pommes d’or | Or = Soleil ; A66 insère dimanche entre samedi et lundi. | L’arbre n’est pas une des six paires, même si FAQ06-226 impose de le traverser. « Arbre d’or = dimanche » est plausible comme emblème, mais la direction est ne découle pas de la couleur seule. | Charnière possible, direction non déduite. |
| 6 | Croissant de lune | Lune / argent ; lundi dans la semaine planétaire. | Identification de la Lune directe. « Lundi » est une conversion en jour de semaine, qui ne fournit pas en soi un point final ni une direction. | Solide pour Lune, non pour l’usage final. |

**Résultat :** la table héraldique explique nettement émeraude/Vénus et diamant/sable/Saturne, et peut expliquer le croissant/Lune. Elle ne suffit pas à décoder les six unités conformément aux contraintes de paires. À l’inverse, A66 obtient la chaîne mardi–lundi seulement en combinant Mars inféré du loup, Mercure inféré de l’étoile, Jupiter inféré de l’arc-en-ciel, puis trois correspondances planétaires, et le Soleil inséré par l’arbre. Ce résultat utilise les sept jours sans trou, mais il est **construit par la chaîne** et ne signifie pas que chaque paire identifie une seule chose.

La partie qui identifie la **coupe** du ciel à six étapes du récit (« veille → clairière → ruisseau → roche → souche → coffre ») est encore plus fragile : elle transforme les symboles en histoire, précisément ce que `FAQ07-134` nie. `FAQ07-198` autorise une aide ou un déclic de fin de jeu, pas cette séquence narrative exacte.

### 1.3 Les signes désignent-ils six énigmes / lettrines ?

Test de correspondance simple « planète/couleur → émail de lettrine → numéros d’énigme », à partir d’A34 :

| Indice de couleur ou planète | Énigmes candidates par leur lettrine | Unicité |
|---|---|---|
| Mars / rouge / gueules | E1, E8 | 2 |
| Vénus / vert / sinople | E2, E7 | 2 |
| Lune / blanc / argent | E3, E4, E6 | 3 |
| Soleil / or | E5 | 1 |
| Saturne / noir / sable | E10, E11 | 2 |
| Jupiter / azur ou Mercure / pourpre | E9 (couleur elle-même ambiguë) | 1, mais planète non fixée |
| Arc-en-ciel | E12 | 1, tautologique avec la lettrine finale |

La frise ne donne donc pas une application bijective des six symboles à six énigmes. Les seules images astrales nommant explicitement une planète sont surtout Mercure (enl. 7) et Jupiter (enl. 8) ; les autres associations de couleurs à des lettrines ont deux ou trois solutions. Les chiffres des livres d’A24 (`I, II, III, VI, X, II/XII`) ne sont pas positionnés en correspondance univoque avec les symboles d’E9 ; les chaînons d’or d’A34 n’ont pas de règle d’extraction commune ; et les directions romaines I–VIII de la rose des vents n’ont aucun ordre donné pour indexer la frise. Une extraction par initiales n’est pas recevable comme preuve : elle dépend de la langue et viole le caractère universel/non phonétique.

Contrôle explicite des extractions : les six substantifs français donnent `L-E-A-Â-A-C` (normalisé `LEAAAC`) ; en anglais, `W-S-R-D-A-C`. Ni l’un ni l’autre ne produit de mot stable entre langues. Les lettrines déjà testées par A34 donnent `ITERLLSUNOCA`, sans suite nette ; les émaux donnent des classes de plusieurs énigmes (table ci-dessus), pas des numéros uniques. Les livres chiffrés recensés par A24 donnent les valeurs I, II, III, VI, X, avec un second II probable en enluminure 11 (variantes XII ou VIII) ; le rapport les rattache à une crypto d’E8, non à des index du ciel d’E9. Les chaînons comptés par A34 varient selon les images et n’occupent pas les six positions de la frise ; les chiffres romains de la rose ne sont pas assignés aux symboles. **Aucun de ces essais ne produit un résultat non aléatoire avec une règle préalable et reproductible.** Vu le nombre d’extractions possibles, une ressemblance trouvée après coup aurait de toute façon besoin d’un test de hasard corrigé des essais multiples.

**Bilan du volet 1.** Le noyau utile à conserver est : *les astres des autres enluminures rendent plausible un vocabulaire planétaire ; l’ancre noire + diamant est une paire à correspondance convergente ; la Lune est directement identifiée ; la traversée de l’arbre et l’ancre avant-dernière sont des contraintes opératoires explicites.* En revanche, ni le calendrier complet d’A66 ni le rattachement aux six étapes du texte ne sont établis. Ne pas utiliser « mardi → lundi » pour choisir un cap ou une jonction tant que les paires 1, 2, 3 et 4 n’ont pas une lecture unique.

---

## 2. Nature et placement des « troisième et onzième »

### 2.1 Contraintes cumulées (A64 + A67 + FAQ)

| Contrainte explicite | Référence / portée |
|---|---|
| Même nature, un seul de chaque ; deux points à placer précisément, dans l’ordre 3 puis 11 | `FAQ06-009`, `06-142`, `06-216`, `FAQ05-074`, `FAQ07-063` |
| Séparés **en ligne droite** par 10 stades romains, **1 850 m ±1 %** = 1 831,5–1 868,5 m ; déterminer ce qu’ils sont et les placer relativement au départ | `FAQ05-172`, `FAQ07-120` |
| On ne les identifie pas sur Maps mais tout se trouve de chez soi ; les éléments sont codés dans les énigmes, la carte et les enluminures | `FAQ04-124`, `04-114`, FAQ 8, `FAQ04-027` |
| La 11e enluminure aide à en placer « une partie » | `FAQ05-093`, `FAQ07-239` |
| Aller directement du 3e au 11e fait passer par des étapes intermédiaires ; seulement deux étapes au sens de la fin (une intermédiaire + destination) | `FAQ04-115`, `FAQ03-293` |
| Il faut marcher surtout sur l’une ; pieds nus, pas d’écharde sur le 3e, écharde possible sur le 11e | `FAQ06-247`, `FAQ07-068` — forte indication d’un support physique, sans identifier sa nature |
| Un 13e existe mais mène au mauvais endroit ; 8e et 16e auraient été incorrects | `FAQ06-133`, FAQ 8 ; cela contraint la numérotation mais ne prouve pas à lui seul que le 16e existe |
| L’ordre qui définit le numéro 1 d’*Ultima cena* n’est pas celui des troisième/onzième ; on ne les trouve pas sans les énigmes précédentes | `FAQ04-051`, `FAQ05-115` |
| Pas un ensemble de 52 sur le chemin de rempart ; pas un chevalier ; les couleurs n’aident pas | `FAQ07-156`, `07-065`, `07-244` |
| Le chemin de rempart est le départ ; l’astre guide ensuite, mais il ne faut pas lui attribuer hâtivement un azimut | `FAQ06-166`, `FAQ07-132`, `07-180` |
| La paire 3/11 ne dépend pas nécessairement de « Dieu sut se montrer favorable » ; elles sont difficiles, et leur nature/position n’était pas encore trouvée par les équipes interrogées | `FAQ07-201`, `FAQ06-292`, `06-109`, `07-236` |
| La recherche se fait après l’ultime traversée ; Montsalvage et l’arrivée de cette traversée sont deux points, puis les 3e/11e servent à finir / trouver la clairière | `FAQ04-134`, `FAQ06-029`, `FAQ07-133`, FAQ 8 |
| La « dernière idée / intuition » est cruciale pour trouver **la clairière** ; l’épée est mise en avant dans l’enluminure 11 | FAQ 8 (« dernière clé »), `FAQ05-101` |
| Plusieurs résultats de la dernière énigme, une fois trouvés et « concaténés », donnent la jonction des chemins | `FAQ06-206` |

**Genre grammatical : indice faible, pas critère éliminatoire.** A67 relève que l’auteur emploie spontanément « le onzième », « le treizième », « il n’y en a qu’un de chaque ». Cela peut favoriser un nom masculin (atout, arcane, élément, signe, texte), et défavoriser légèrement les stations ou les heures. Mais `FAQ03-293` dit expressément qu’on aurait pu dire **le troisième / le onzième ou la troisième / la onzième**. En français, l’ordinal substantivé masculin peut aussi être générique ; le masculin ne tranche donc pas la nature. De plus, dans `FAQ04-115`, le féminin apparaît dans la question reprise par l’auteur. Le chemin de croix d’A64 garde un ajustement sémantique intéressant (3e station, 11e station en bois, 13e station), mais sa probabilité ne peut pas reposer sur ce genre grammatical.

**Précision sur `FAQ07-172` (A64).** La question mélange « sont-ils de même nature ? » et « sont-ils physiques aujourd’hui, peut-on les voir et les toucher ? ». La réponse commence par « Oui », puis l’auteur dit qu’il ne peut pas répondre : le « oui » confirme la première proposition, pas la seconde. Il ne faut donc pas citer cette FAQ comme confirmation qu’ils sont visibles/tangibles. Les indices de marche et d’écharde restent pertinents, mais leur formulation ne nomme pas le support.

### 2.2 Séries candidates : compatibilité vs placement

- **Stations du chemin de croix (A64).** Bon ajustement à « tomber trois fois », à l’écharde possible de la station 11 en bois, à un 13e existant, et aux étapes entre 3 et 11. Le féminin est autorisé, pas imposé. Faiblesses : aucune règle ne place les stations depuis le rempart ; les 14 stations ne fournissent pas littéralement un 16e ; le recomptage d’A64 trouve 19–20 pierres sur le chemin peint, pas 14. Candidat sémantique, pas solution géométrique.
- **Atouts du tarot (A67).** Les rangs III, XI, XIII, VIII et XVI existent bien, et le masculin convient. Mais on ne marche pas sur une carte, la Force ne donne pas d’écharde, et les cartes ne donnent aucun point physique sans une seconde règle inventée. Les atouts III et XI ne sont pas identifiés dans la planche. A67 teste déjà cadrans, rangées, sièges de Winchester et placements sur les jonctions : aucun couple plausible. **Faible (<5 % pour la nature ; <2 % pour la règle de placement).**
- **Parcelles forestières lettrées A–P (A29).** La série de 16 rend naturellement disponibles 3e=C, 11e=K, 13e=M, 8e=H et 16e=P ; le 13e est adjacent mais hors de la zone visée ; la droite C–K traverse D, E, F, G, H, J ; le bois et la marche sont plausibles. Mais les centroïdes C/K sont à 2 026 m (+9,5 %), la bande 1 850 m touche un bout arbitraire des polygones, aucun couple de points n’est désigné par une indication du parchemin et K n’est pas visible du rempart. **Hypothèse structurelle intéressante, distance non satisfaite par des points déterminés.**
- **Titres / Passion (A34).** Les textes 3 et 11 donnent *Ecce homo* et *Consummatum est*, deux passages de Jean 19 associés à la pierre/dallage et au bois. Cela rapproche du vocabulaire « marcher / écharde », mais ne satisfait pas le test de deux points physiques dans une même série ni la règle de placement. La « nature commune » peut être celle des supports, mais c’est une hypothèse.

Le masculin spontané n’écarte aucune de ces options. Le critère discriminant le plus fort reste l’ensemble **support réel + deux lieux précis + distance dans la tolérance + construction reproductible depuis le départ**.

### 2.3 Tests géométriques sans orientation ou échelle ajustée après coup

Le script A70 lit les **1 367 jonctions** de `a64_jonctions.json`, calcule les distances géodésiques et teste la bande stricte 1 831,5–1 868,5 m. Pour les schémas sur carte, il fixe le nord en haut, ou emploie l’angle déjà mesuré sur l’image ; toute rotation libre est signalée séparément comme recherche exploratoire, pas comme solution.

#### A. Bayard → jonction, plein est

| Segment | Distance | Écart à 1 850 m | Cap |
|---|---:|---:|---:|
| Château Bayard centre → K1 | 1 802,0 m | **−2,593 %** | 90,13° |
| Château Bayard centre → ruisseau près de K1 | 1 852,5 m | +0,134 % | 88,65° |

Le premier est **hors tolérance**. Le second est dans la tolérance mais ce n’est ni le centre du carrefour ni une jonction de la liste : le choix du point de ruisseau à 64 m de K1 n’est pas fourni par une règle qui nommerait le 3e ou le 11e. Parmi les 1 367 jonctions, 22 tombent dans l’anneau strict de Bayard (1,61 %), et **zéro** dans cet anneau à cap 90° ±1°. Les plus proches de l’est, tout en respectant la distance, sont aux caps 74,84° et 105,29°.

Conclusion : la quasi-colinéarité est réelle ; elle n’établit pas « Bayard = 3e, K1 = 11e ». Le ruisseau choisi après coup répare la distance mais pas l’identification ni l’unicité.

#### B. Enluminure 11 comme carte métrique

Centres des roches relevés dans A29 (en distinguant le centre de la roche du chiffre peint) : 3=(952,300), ?/11=(2250,830), 5=(830,1020), 1=(2190,1360), croisée=(1472,717). Résultats reproductibles :

- diagonale 3–11 = **1 402,04 px** ; diagonale 5–1 = **1 401,86 px** ; différence relative = **0,013 %**. À l’échelle qui rend la diagonale 3–11 égale à 1 850 m, 1 px vaut 1,3196 m ; la seconde diagonale vaut alors ≈1 849,8 m. C’est un fait géométrique net de l’illustration.
- Cette égalité ne définit pas un rectangle ni une orientation géographique ; elle ne suffit pas à choisir quelle diagonale utiliser, ni ce qui ancre les roches sur la carte.
- Avec **3 = Tour d’Avalon**, nord de l’image = nord, 11 tombe à 45.42281 N, 6.05275 E ; la jonction BD TOPO la plus proche est à **145 m**. Avec la rue du Rempart comme 3, la jonction la plus proche est à **132 m**. C’est la construction A29, et elle ne produit pas deux jonctions.
- La direction 3 → centre de croix est 128,73° ; le centre → 11 est ≈98,26°. Si l’on met le centre de croix sur le rempart, les deux points 3 et 11 sont à environ 880 m et 1 037 m du départ, non à 1 850 m chacun. Si l’on identifie le centre à K1, l’échelle/position des autres roches ne donne pas deux cibles démontrées.
- K1 est à environ 1 060 m de la Tour et à 126,9° ; l’alignement de l’angle 3→centre (128,7°) est un **indice angulaire**. Mais à l’échelle imposée par la diagonale, 3→centre vaut environ 880 m, soit ≈180 m de moins que Tour→K1. Recaler l’échelle pour faire coïncider ces deux longueurs donne une diagonale de ≈2 230 m, **20,5 %** au-dessus des 1 850 m. L’angle concorde mieux que la distance, mais la géométrie complète ne ferme pas.
- Les placements paramétrés testés par A29/A70 montrent une proximité isolée : en ancrant la roche « 1 » au rempart et en reportant 1→5 à 1 850 m, une jonction est à 8,8 m du point projeté. Rien ne justifie pourtant 1 = départ plutôt que 3, ni ne fournit le point partenaire ou une seconde confirmation. C’est une coïncidence à garder dans le journal, pas une règle.

#### C. Machrie Moor et les angles connus de la chasse

- Les offsets approximatifs d’A65 placent Machrie 3 à (−67,+52) m et Machrie 11 à (+141,+31) m par rapport à Machrie 1 : le vecteur 3→11 vaut ≈209 m, cap 95,77°. Normalisé à 1 850 m (facteur ≈8,85) puis reporté du départ, le 11 théorique est à 60,8 m de la jonction la plus proche depuis la Tour, 127,2 m depuis la rue, 151,1 m depuis Bayard. L’orientation et l’ancrage sont fixes, mais rien dans la chasse ne dit que le cercle 3 doit être superposé au rempart ; résultat négatif pour ce placement.
- Le trigone zodiacal d’A28/A64 (écart angulaire 120°) donne bien un rayon géométrique **1 068,1 m** si la corde est 1 850 m. En orientation nord en haut, les cibles à cette distance du départ ne sont pas des jonctions proches : depuis la Tour, les plus proches sont à 34 et 65 m des deux points théoriques ; depuis la rue, 74 et 81 m. La paire trouvée en autorisant une rotation libre n’est pas doublement dans le lot souple. L’orientation libre est précisément le paramètre manquant.
- A70 teste aussi, comme sensibilités motivées par les rapports antérieurs, des écarts 65°, 90°, 128,73°, 130,9° (cadran tarot de 22) et 180° : pour un centre au départ et des points à égale distance, les rayons déduits de la corde valent respectivement ≈1 722, 1 308, 1 026, 1 017 et 925 m. Aucun placement à orientation fixée ne donne deux jonctions dans la bande stricte. Quelques paires apparaissent sous rotation libre (dont 1 trigone depuis la Tour, 1 paire à 128,73° et 2 à 130,9° depuis la rue) ; aucune ne satisfait un filtre de terrain strict, conformément au test A67/A64.
- **Test de fréquence de base :** le recalcul indépendant retrouve 8 950 paires de jonctions à 1 850 m ±1 % parmi 1 367 points ; 15 paires ont leurs deux jonctions dans le lot souple A64 et aucune paire dans le lot strict. La distance seule crée donc des milliers de candidats et n’est pas une signature. Le lot souple lui-même comporte 57 points ; toute règle doit réduire fortement ce choix par des informations indépendantes.

Ces tests couvrent les constructions identifiées dans A29, A64, A65 et A67 : ancrage des roches, vecteurs de Machrie 3/11, cordes sous angles de l’enluminure ou de la chasse, trigone, placements tarot, rayons depuis les départs possibles. Cela ne prétend pas énumérer toute formule mathématique imaginable ; toute construction supplémentaire devra déclarer d’avance son ancrage, son orientation, son échelle et sa tolérance, pour éviter l’ajustement a posteriori.

### 2.4 L’épée, « dernière intuition » et passage au terrain

L’épée est une piste de **règle**, pas une preuve de position des 3e/11e. `FAQ05-101` demande de ne pas l’oublier pour la crypto de l’enluminure 11 ; A65 relève la rose des vents sur le pommeau réel et des indices sur l’angle E11. La FAQ 8 dit que la « dernière idée / intuition » est cruciale pour trouver la clairière. Cela autorise à tester si l’épée apporte une orientation ou une opération de carte. Mais :

1. E11 distingue déjà la **zone** et le **rayon exact** pour son angle (`FAQ07-086`) ; il n’est pas dit que cet angle est celui qui place les deux objets d’E12.
2. A65 utilise l’épée/Machrie pour dériver 65° dans E11, mais ne déduit pas à partir de là deux objets distants de 1 850 m.
3. `FAQ07-180` met en garde contre l’obsession de convertir l’astre en cap : il faut identifier les deux éléments, puis combiner leur distance et le point de départ.

La bonne suite n’est donc pas de faire pivoter encore le dessin jusqu’à K1 : il faut une correspondance nominative et reproductible pour les deux éléments, puis seulement reporter leur géométrie.

---

## 3. « En concaténant, vous trouverez la jonction des chemins »

### 3.1 Ce que la formulation permet d’affirmer

`FAQ06-206` : plusieurs choses doivent être trouvées dans E12 ; en les « concaténant », on obtient la jonction des chemins. `FAQ07-019` précise une autre chaîne : un élément d’*Ultima cena* et un élément de l’enluminure 12, chacun à identifier, se concatènent pour donner « quelque chose de très précieux » qui peut faire gagner du temps. Ce sont deux indications de composition, pas nécessairement la même concaténation : l’une parle des résultats d’E12 ; l’autre combine E8 et une image d’E12.

Le sens minimal et le plus prudent de « concaténer » est **mettre plusieurs résultats en relation jusqu’à obtenir un emplacement**. Le mot peut désigner une concaténation littérale, mais la FAQ ne précise ni chaînes de caractères ni ordre. En cartographie, la combinaison de contraintes (direction + distance + repères + point de départ) peut aussi « concaténer » des découvertes.

### 3.2 Hypothèses testables et état

| Interprétation | Exemple dans le dossier | Test / statut |
|---|---|---|
| **Intersection géographique de contraintes** | point de départ du rempart + troisième/onze + distance + résultat du ciel + repère d’E11 | C’est le sens cartographique le plus compatible avec « trouver la jonction ». Aucune chaîne n’est complète : le ciel n’a pas de direction validée, et les 3e/11e n’ont pas de nature/placement établi. |
| **Concaténation de directions et distances** | angle (épée/E11), 1 850 m, directions de la rose, trajet « à senestre » | Exige que chaque composante soit déterminée indépendamment. Le 65° d’E11 ne peut être réutilisé comme azimut d’E12 sans indice ; l’astre n’est pas un cap selon FAQ07-132/180. Pas de point obtenu strictement. |
| **Concaténation de noms / toponymes** | « Chêne, Roche, Vivier », Avalon, ruisseau, arbre et roche | Le lieu-dit cadastral est un bon confirmateur de zone, mais aucun assemblage phonétique ou de noms ne mène seul à une jonction précise ; la chasse exige un code non phonétique pour le ciel. |
| **Concaténation de nombres / coordonnées** | 3, 11, 10 stades, chiffres de livres, chiffres 1/3/5/? de l’enluminure 11 | Aucune règle ne définit ordre, base, format de coordonnées ou opérations. Toute chaîne telle que 3-11, 311, 1850 ou des degrés/minutes serait sélectionnée après coup. Non retenu. |
| **Concaténation des éléments d’E8 et de l’enluminure 12** | FAQ07-019 | C’est une instruction explicite, mais les deux identifications ne sont pas établies ici de façon à donner un résultat « précieux ». À traiter comme un sous-crypto transversal distinct, sans lui prêter un résultat. |
| **Ciel d’E9 + enluminure 11** | arbre à traverser, ancre avant-dernière, roches 3/?=11, croisée | Interaction plausible : l’ancre et l’arbre peuvent guider la fin, et E11 donne une partie du placement. Les tests métriques ci-dessus ne produisent pas de couple de jonctions strict ; le lien reste qualitatif. |

### 3.3 Conclusion opérationnelle

Ne pas appeler « concaténation » une somme de coïncidences. Pour qu’une hypothèse soit validée, il faut publier avant le test : (1) les résultats élémentaires à concaténer ; (2) l’opération exacte et son ordre ; (3) l’ancrage au point de départ ; (4) le point de jonction attendu ; (5) l’incertitude permise. Aucune des pistes actuelles n’atteint ces cinq critères.

---

## 4. Bilan des preuves et prochaines discriminations

| Piste | Appui objectif | Lacune décisive | Statut |
|---|---|---|---|
| Table planétaire du ciel | FAQ confirme l’aide des astres ; ancre noire + diamant se renforce ; lune visible | quatre symboles/paires n’ont pas une lecture unique ; séquence des jours complétée par inférence | Piste partielle, pas un mode d’emploi |
| A66 : chaîne 7 jours / étapes | ordre visuel ; ancre avant-dernière ; arbre à traverser | paires ne donnent pas toutes une chose ; histoire interdite ; aucun cap neuf | Réviser à la baisse |
| Chemin de croix | écharde/bois, chutes, 13e, étapes | placement depuis rempart absent, série de 14 ne rend pas compte de 16 | Sémantique plausible, géométrie nulle |
| Tarot | 13, 8, 11, 16 et masculin disponibles | pas de marche ni écharde ; rangs III/XI absents ; aucune paire physique | Très faible |
| Parcelles ONF C/K | série A–P, étapes, bois, 13e hors cible | points précis hors tolérance ; visibilité ; ancrage absent | Structure intéressante, pas solution |
| Diagramme E11 / K1 | diagonales égales ; orientation 3→centre voisine du cap de K1 | échelle de la distance incompatible ; points mappés ne sont pas des jonctions | Indice visuel seulement |
| Bayard → K1 | quasi-est ; ruisseau à 1 852,5 m | K1 à −2,59 % ; ruisseau choisi après coup ; aucune identité 3/11 | Hors règle stricte |

Les données et le script ne modifient aucun des rapports existants. Le script ne fait pas de recherche d’orientation libre et ne choisit pas de point sur le contour des roches ou du ruisseau ; ces choix sont précisément les degrés de liberté à éviter.

### Références de travail

- `solutions/travail/A24_livres_et_ciel.md`, § 2 ; `A28_ciel_crabe_jour_dernier.md`, § 1–4.
- `solutions/travail/A29_troisieme_onzieme_series.md`, § 3 et 5 ; `A34_tableau_macro_titres_lettrines_preambule.md`, § 2 et 4.
- `solutions/travail/A64_troisieme_onzieme_chemin_de_croix.md`, § 1–5 quater ; `A65_enluminure11_angle_et_10stades.md`, § 4 ; `A66_enluminure9_etang_et_parcours_final.md`, § 1 et 5 ; `A67_tarot_troisieme_onzieme.md`, § 1 et 4.
- Transcriptions : `solutions/travail/faq_1_a_7_transcription.txt`, `solutions/travail/faq8_guuigs.txt`.
- Données de jonctions : `solutions/travail/scripts/a64_jonctions.json` ; script A70 : `solutions/travail/scripts/a70_ciel_et_3e_11e_tests.py`.
