# A49 — L'énigme 4 ne mène nulle part : faille, interprétation manquante ou faux problème ?

Rédigé le 19 octobre 2026. Question posée : dans le schéma d'enchaînement, E4 (*Rex Dei gratia*) est un cul-de-sac. Manque-t-il une lecture qui la relie au reste, ou ce cul-de-sac met-il en péril l'hypothèse de la solution finale (tour d'Avalon) ?

Sources : `04_rex_dei_gratia.md`, `00_SOLUTION_FINALE.md`, `faq_1_a_7_transcription.txt` (1 959 Q/R), notes FAQ 8 (A19, A31), rapports A8, A14, A20, A27, A44 ; calculs géodésiques (script scratchpad `geo_e4.py`, formule de Haversine, R = 6 371 km).

## 1. Verdict en trois phrases

1. **Le cul-de-sac est réel et il contredit une règle explicite de l'auteur** : « il est très rare que des solutions finales ne soient pas réutilisées » (FAQ03-115) ; « des résultats en latence attendent d'être exploités » (FAQ07-102) ; et surtout « vous saurez si c'est une fausse piste au moment où vous aboutissez à un cul-de-sac » (FAQ02-131). Dans la chaîne retenue, ni le lieu d'E4 (Westminster), ni la garde redéployée (Tintagel → Silchester → Westminster), ni l'anneau ne servent à rien en aval. Le dossier 00 n'en retient que « la validation des unités romaines », ce qui n'est pas une réutilisation au sens de l'auteur.
2. **Aucune des sept lectures de raccordement testées ici ne tient** (§ 3) : quatre sont fermées par une réponse de FAQ, trois échouent au calcul. L'interprétation manquante, si elle existe, n'est pas géométrique au premier degré ; les deux seuls éléments d'E4 que l'auteur déclare « utiles » sans que nous les utilisions sont le bâtiment d'où sort le cheval blanc (FAQ07-139) et la neige (FAQ02-330).
3. **Le cul-de-sac ne met pas la zone finale en péril, mais il abaisse la confiance dans la chaîne telle que nous la comprenons.** Rien de ce qui désigne Avalon (E8 Hugues d'Avalon, E9 Bayard et le raccourci, E10 × π depuis Saint-Palais en E11) ne consomme E4. Une erreur sur E4 ne peut donc pas se propager jusqu'au coffre. En revanche, E4 est le symptôme le plus visible d'une faiblesse générale : **les tracés des énigmes 1 à 9 ne contraignent pas la tour d'Avalon**, ils ne font que se confirmer entre eux ; Avalon est obtenu par association de noms, puis l'angle d'E11 est mesuré sur l'arrivée au lieu d'être dérivé. Estimation : E4 mal résolue 30 % ; E4 juste mais réutilisation non trouvée 70 % ; probabilité que la réutilisation manquante change la zone finale ≈ 5 %.

## 2. Ce que produit E4 et ce que les FAQ en disent

| Élément | Lecture retenue | Appui FAQ | Réutilisé ? |
|---|---|---|---|
| Point de départ | Tintagel (E3 nécessaire) | FAQ03-219 : « oui, tout à fait » | — (entrée) |
| 181 milia vers l'orient | Silchester (268,2 km attendus, 268,2 mesurés, az. 72°) | FAQ02-319 confirme « 181 milia » ; FAQ02-340 : « des étapes avant d'arriver au lieu final » | non |
| Thorn Ey | Westminster, **le seul lieu à trouver** | FAQ02-314 : « il n'y en a qu'un » | **non** |
| Quillons déployés sur le chemin royal | droite Tintagel → Westminster (336 km, az. 72,3°) | garde = quillons « par abus de langage » (FAQ03-193) ; pas l'épée entière (FAQ04-063) ; taille conservée ? « trop tôt » (FAQ02-200), « trop précis » (FAQ03-026) ; alignés ? NRP (FAQ04-052) ; « ceux que l'on doit construire ? » NRP (FAQ02-212) ; chemin royal « en partie » inventé (FAQ02-220) | **non** |
| Anneau pendu au quillon | anneau de Silchester (Tolkien) | « motif à identifier… confirmation très importante » (FAQ02-243) ; « fait partie de l'enluminure 4 » (FAQ03-220/375) | confirmation seulement |
| Bâtiment d'où sort le cheval blanc | façade des Royal Mews de Windsor reconnue, rôle inconnu | **« vous pouvez identifier le bâtiment… ces deux éléments [avec la ruine de l'enl. 12] vous seront utiles »** (FAQ07-139) ; sur cette partie « deux chaînons dorés, porte verte, ouverte, un cheval en sort : les seuls éléments dont vous avez besoin » (FAQ02-306) | **non** |
| Neige | couronnement à la Noël | « importante » (FAQ02-330) | non |
| Crabe | Cancer = 4e signe, numérote l'énigme | « c'est un crabe » (FAQ02-329) | oui, transversal (A28, jour dernier) |
| Serpent couronné, créature grise qui crie | non lus | pas une racine (FAQ02-206) ; « un mix entre un animal et une souche » (FAQ03-358) ; pas Ouroboros ; le choix du serpent n'est pas une liberté de l'illustratrice (FAQ07-012) | non |
| Le roi | Arthur, **le même roi qu'en E7** | FAQ04-036, FAQ07-197 | lien narratif E4 → E7 |

Deux incohérences internes du dossier, à corriger :
- `04_rex_dei_gratia.md` et `00` donnent **85 %** à E4 ; la table de revue du 14 octobre dans `liste_12_indices_excalibur.md` (ligne 47) la laisse à **50 %** (« fonction de ce lieu et déploiement des quillons non résolus »). Le 85 % mesure l'identification des lieux ; le 50 % mesure l'énigme résolue au sens de l'auteur (résultat exploité). Les deux chiffres sont défendables, mais il faut le dire.
- Le texte d'E12 est transcrit « **Confiée** par trois fois » dans `liste_12_indices_excalibur.md` (l. 524) et dans `00` (l. 437), mais « **Tombée** par trois fois » dans `12_ad_vitam_aeternam.md`. La photo `Photos/indice_12_texte_ad_vitam_aeternam.jpg` dit **Tombée** (et un joueur cite « l'épée est tombée trois fois », FAQ03-148). La liste des indices et la solution finale sont fausses sur ce mot.

## 3. Sept raccordements testés

### 3.1 La garde d'E4 est « la garde » d'E9 (croisée garde × royaume) — rejeté (A14, confirmé)

E4 dit « l'aurore embrassait **le royaume** » et la droite Tintagel → Westminster passe à **4,3 km** de Stonehenge (1,3 % de sa longueur) : c'est tentant. Mais la croisée de cette garde avec Carnac → Stonehenge tombe à 5 km de Stonehenge, sur le royaume lui-même, et 341 km « vers l'Est » depuis ce point mènent sur la côte belge (51,12 N, 3,09 E à 90° ; 51,76 N, 3,05 E à 78°) : aucun C notable (Comines +0,2 %, Corbie −0,7 %, cf. A14). La croisée d'E7 (Camors → Chartres, −0,03 %) reste la seule productive. Le passage près de Stonehenge n'est pas une confirmation au sens de l'auteur (< 1 %).

### 3.2 Thorn Ey est « l'île sainte » d'E8 — rejeté

FAQ03-275 : l'île sainte est identifiée dans une énigme précédente ; FAQ04-012 : « toujours une île, à ce jour, oui ». Thorney n'est plus une île. Et 131,16 km depuis Westminster vers Jérusalem (az. 113,6°) tombent en Manche au large de Douvres (51,01 N, 1,59 E). L'île de la Cité reste la seule lecture.

### 3.3 La nouvelle garde d'E7 reprend la longueur de la garde d'E4 (« elle s'achève à l'Orient ») — ≤ 10 %

Si « trace la nouvelle garde » voulait dire « reporte la garde d'E4, même longueur, depuis la Sainte-Chapelle vers Rennes », son extrémité serait à 336,4 km, au point 48,04 N, −2,05 E : **9 km à l'est de Paimpont, à la lisière orientale de Brocéliande** (Rennes à 28 km, Lorient à 103 km). Lecture séduisante (« s'achève… à travers les bois »), mais FAQ04-026 la ferme : « c'est un tracé en droite, votre tracé n'a pas de fin, vous poursuivez aussi longtemps que vous voulez ». Avec la longueur d'E1 (606,5 km) on finit en mer ; avec la demi-garde (303 km) on tombe à 5 km de Rennes, ce qui n'apprend rien. Sans effet sur E9 (Camors est entre Rennes et Lorient dans tous les cas).

### 3.4 « Le palais » d'E11 est le palais de Westminster (lieu d'E4) — rejeté

Lecture possible du texte (« en laissant le palais s'éloigner à l'horizon » : on s'éloigne du lieu d'E4). FAQ05-112 tranche : « Le Palais et Montsalvage désignent le même lieu ». Pour mémoire, depuis Saint-Palais l'azimut de Westminster est 4°, et « s'en éloigner » mène en Espagne ; depuis Winchester, 59°, et s'en éloigner mène dans l'Atlantique.

### 3.5 E4 fournit l'angle d'E11 — rien trouvé (A20, A44)

A20 a testé le cap des quillons d'E4 (72,3°–72,7°), l'angle garde E1 / garde E4 (15,1°), lame / quillons (82,6°), quillons / royaume (61,2° : depuis Saint-Palais, Ontex en Savoie, 37 km au nord d'Avalon, hors tolérance) ; A44 a balayé 31 points dont Tintagel, Silchester, Westminster : taux de coïncidences égal au hasard. Le seul chiffre naturel d'E4 est 181 ; 181° ou 18,1° ne donnent rien non plus (A20).

### 3.6 E4 → E12 : échos de texte sans géométrie

- « Rex **Dei gratia** » / « le roi que **Dieu** leur avait donné » ↔ « **Dieu** sut se montrer favorable » (E12) : même thème de la grâce divine. Déjà noté en A8 ; la lecture retenue des 3e/11e (parabole des ouvriers, Mt 20) ne passe pas par E4. Les FAQ excluent que l'ordre des 3e/11e soit celui du « numéro 1 » d'E8 (FAQ04-051) et qu'il mène à un chevalier (FAQ07-065) ; rien ne dit qu'il vienne d'E4.
- Le roi couronné d'E4 est celui qui « avait rejoint les fées » en E12 : bouclage narratif (sacre → Avalon), pas une clé.
- « Tombée par trois fois » : la lecture Passion (trois chutes, A-dossier 12 H1) est la plus naturelle. Une lecture « la garde posée trois fois sur la carte (E1, E4, E7) » ferait d'E4 un maillon obligatoire du compte, mais elle ne produit aucun point.

### 3.7 Le dernier C et « le lieu de l'anneau du sacre » (FAQ 8, 42:56)

Un joueur a demandé si le dernier C et le lieu de l'anneau du sacre (Silchester) « jouent le même rôle » : « Non ». L'auteur ne dit pas que Silchester n'a pas de rôle ; il dit seulement qu'il n'a pas celui du 6e C. C'est la seule trace, dans tout le corpus, d'un joueur cherchant à réemployer le lieu d'E4, et elle est négative.

## 4. L'interprétation manquante la plus probable

Elle n'est pas dans le tracé mais dans les **éléments déclarés utiles et laissés de côté** :

1. **Le bâtiment du cheval blanc (FAQ07-139).** L'auteur le met au même rang que la ruine de l'enluminure 12, c'est-à-dire un élément de fin de jeu. La façade reconnue est celle des Royal Mews de Windsor ; l'auteur admet des « éléments modernes pour éviter que la plupart ne trouvent pas le lieu » (FAQ03-181). Ce qu'on en tire aujourd'hui : rien. Pistes : le mot *mews* (fauconnerie, « mue »), les écuries royales de Charing Cross (Westminster), le cheval blanc comme emblème (Kent, Hanovre, Uffington), ou simplement « le roi part à cheval » = le chemin royal se parcourt. Aucune n'a été travaillée.
2. **La neige (FAQ02-330)** : lue comme « sacre de Noël », elle pourrait plutôt dater quelque chose (un « jour béni » à côté du jour de honte et du jour de gloire d'E9 et du jour dernier d'E12). Non exploré.
3. **La taille des quillons (FAQ02-200, FAQ03-026, FAQ02-212).** Trois refus de répondre sur une question précise : c'est le signe que la question compte. Si les quillons ont une taille et un centre, la garde d'E4 est un **segment** et non une droite, et ses extrémités sont des points (centrée sur Westminster avec 606,5 km : 50,60 N −4,22 E près de Bodmin et 52,25 N 4,12 E en mer du Nord ; centrée sur Silchester : 50,46 N −5,17 E en mer et 52,11 N 3,15 E en mer). Aucune extrémité ne tombe sur un lieu ; mais la lecture « segment » n'a jamais été croisée avec l'enluminure 11 ni avec « compte-les » d'E10.

## 5. Ce que cela change pour la solution finale

- **Zone (tour d'Avalon, 60 %) : inchangée.** Les trois chemins vers Avalon sont indépendants d'E4. Même si E4 était entièrement fausse (Thorn Ey ailleurs, quillons ailleurs), Lincoln → Hugues d'Avalon, Bayard → Pontcharra et Saint-Palais × π → château Bayard resteraient.
- **Chaîne géométrique 5-6-7-9 : inchangée mais fragile pour la même raison.** E4 n'est pas le seul cul-de-sac : le royaume (E5), la nouvelle garde (E7) et Chartres (E9) ne servent qu'à se confirmer mutuellement et ne contraignent pas Avalon. La flèche E9 → E11 du schéma est narrative (Bayard), pas géométrique. Le schéma devrait distinguer les deux types de flèches.
- **Ce que le cul-de-sac d'E4 signale vraiment** : d'après la règle de l'auteur, une solution finale inutilisée est soit fausse, soit en latence. Comme E4 est la première énigme dont le résultat n'est pas repris, et que l'angle d'E11 et la clairière d'E12 sont justement les deux dérivations qui nous manquent, l'hypothèse la plus économique est que la « réutilisation en latence » d'E4 (et de l'enluminure 4 : cheval, écurie, neige, serpent) intervient dans l'une de ces deux dérivations. Ce n'est pas démontré ; c'est l'endroit où chercher.
- **À faire dans les documents** : (a) ajouter au § IV.3 de `00` une ligne « le résultat de l'énigme 4 n'est réutilisé nulle part, contre FAQ03-115 » ; (b) harmoniser 85 % / 50 % ; (c) corriger « Confiée » → « Tombée » dans `liste_12_indices_excalibur.md` et `00` ; (d) dans `schema_chaine.py`, marquer E4 → E7 (même roi, garde → nouvelle garde) en pointillé et typer les flèches (géométrique / narrative).
