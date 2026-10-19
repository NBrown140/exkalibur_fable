# A57 — Le plateau de l'enluminure 7 et la Table de Winchester (lien transversal n° 4)

Travail du 19 octobre 2026, demandé par la session principale (§ V.4, point 4, de `00_SOLUTION_FINALE.md`). Question : les 24 intersections du plateau de l'énigme 6 et les 24 sièges de la Table de Winchester (énigmes 5 et 11) sont-ils reliés ? En sort-il un « dernier chevalier », une explication des pions bleus et des cases vides, ou l'angle de 65° de l'énigme 11 ?

Sources lues : `A53_plateau_moulin.md` et `A53_plateau_releve.png` (relevé du plateau), `A30_angle_E11_table_cartes.md`, `A21_table_winchester_rapporteur.md` (cellules mesurées de la vraie table), `05_lux_in_tenebris.md`, `11_consummatum_est.md`, `A3_les_C.md` § 5-6, `A31_audit_FAQ_indices.md` (ligne du plateau), `faq_1_a_7_transcription.txt`, `liste_12_indices_excalibur.md`, photo `Photos/enluminure_07_r4_gauche_moulin_harold_1066.jpg`. Les dossiers `exkalibur/` et `exkalibur_astra/` n'ont pas été ouverts. Aucune donnée externe.

Scripts : `scripts/A57_table_plateau.py` (calculs ; autonome, relevé et pixels recopiés d'A53) et `scripts/A57_figure.py` (image). Image : [`A57_table_plateau.png`](A57_table_plateau.png).

---

## 0. Résultat

**Le lien n° 4 est négatif.** On ne trouve aucune correspondance entre les cases du plateau et les sièges de Winchester qui dépasse le hasard. Aucun « dernier chevalier » ne ressort, et aucun angle utilisable pour l'énigme 11 n'en sort.

1. **Le nombre 24 ne prouve rien.** Un jeu du moulin a toujours 24 intersections, et la Table de Winchester porte 24 noms depuis Henri VIII. L'auteur n'a fixé ni l'un ni l'autre. Ce qu'il a choisi, c'est le texte de 24 lettres (le *Pater*) pour aller avec le plateau, et c'est ce choix qui donne CLAIRVAUX (A53).
2. **Correspondance « du Pater »** (case n° i dans l'ordre de lecture = lettre i = siège i) :
   - sous les rouges : Lancelot, Lucan, Lamorak, Dagonet, Degaré, le Bel Inconnu, Alynore ;
   - sous les bleus : Galaad (oiseau), Gauvain (garde d'épée), Perceval (personnage debout), Lionel, Bliobéris, Bohort, Brumear ;
   - **Mordred (24) tombe sur une case vide**, le dernier S de *caelis*.

   Une seule coïncidence se remarque : les trois vainqueurs du Graal (Galaad, Perceval, Bohort) sont tous sous des pions bleus. Le hasard l'explique : 1,7 % pour un plateau quelconque, 5 % une fois les rouges imposés par CLAIRVAUX, et **34 %** de chances qu'au moins un des 6 regroupements thématiques fixés d'avance apparaisse.
3. **Autres correspondances.** J'ai testé 74 ordres de pose × 24 rotations × 2 sens, soit 3 552 correspondances. Les regroupements thématiques sortent à leur fréquence de hasard. Mordred tombe sous un rouge, un bleu ou une case vide exactement dans les proportions 7/24, 7/24, 10/24.
4. **Angle.**
   - Dans le modèle à 24 secteurs de 15°, tout angle est un multiple de 7,5°. **65° est impossible** : les plus proches sont 60° et 67,5°, à 2,5° (26 km à 607 km).
   - La seule valeur proche en convention écran est 67,5°. Elle n'est désignée par aucun pion, et la seule façon de l'obtenir passe par une convention arbitraire.
   - Sur 552 valeurs d'angle distinctes, on trouve 1 valeur à ± 0,5° de chaque cible, pour 1,5 attendue.
   - Les caps peints sur le plateau (1 404 directions) donnent 11 coïncidences pour 7,8 attendues.
   - **Trois réponses de l'auteur ferment de toute façon cette voie** : la FAQ06-088 (l'angle ne se trouve pas dans une énigme précédente, or E6 précède E11), la FAQ 8 (ni la biographie ni « son lien avec la Table ronde ») et la FAQ 8 encore (le plateau n'est utile « qu'une seule fois », d'après A31).
5. **« Preux contre dieux ».**
   - Les 9 lettres rouges (7 pions + V + X) font écho aux Neuf Preux (remarque d'A3 et d'A53), mais leurs initiales ne correspondent pas : 3 ou 4 sur 9.
   - Les lettres bleues P T E R T I E ne sont les initiales d'aucune liste de sept dieux ou planètes : 0 à 2 sur 7, alors que le hasard en donne 2 ou plus une fois sur deux.
   - Lire « rouge = Mars, bleu = Jupiter » (table héraldique de la partie VI) serait élégant, mais la FAQ03-257 dit que les couleurs auraient pu être autres.
   - **Les pions bleus, le jeton T et les 10 cases vides restent inexpliqués.**

**Confiance qu'un lien plateau ↔ Table de Winchester existe et serve la chasse : < 5 %.** Confiance qu'il donne l'angle de l'énigme 11 : **< 1 %**.

![Plateau et Table](A57_table_plateau.png)

---

## 1. Ce que disent les textes et l'auteur

| Source | Contenu | Effet sur la question |
|---|---|---|
| Énigme 6 | « Observe la partie, preux contre dieux. Commencera le Père, et finiront les cieux. » | Deux camps ; un texte qui va du Père aux cieux (le *Pater*, A53). Aucune mention de Table ni de sièges |
| Énigme 5 | « Ils étaient 24, et rejoignaient le roi » ; code `chevalier.lettre` | La Table sert à coder des lettres (STANENGES), numérotée de Galaad = 1 à Mordred = 24 |
| Énigme 11 | « La Table Ronde n'est plus. Il est temps de suivre l'angle du dernier chevalier » | Le dernier chevalier et un angle |
| FAQ05-108 | Même Table ronde dans E11 que dans *Lux* : « cela devrait d'ailleurs vous aider » | Lien E5 ↔ E11 ; **rien sur E6** |
| FAQ03-318 | Ordre préférentiel des chevaliers ? « Pour certaines énigmes, oui » | Compatible avec l'ordre de Winchester dans E5 (et peut-être E11) ; ne vise pas E6 |
| FAQ03-332 | « On vous demande simplement d'observer la partie » | Pas de coups à jouer |
| FAQ03-257 | Les deux couleurs « auraient pu être d'autres couleurs » | **Les couleurs ne portent pas de sens propre** (contre rouge = Mars, bleu = Jupiter) |
| FAQ03-265 | Pions bleus non illustrés : trouver « à quoi ou à qui chacun correspond… très utile » | Le « à qui » laisse ouverte une lecture par personnes (chevaliers ou dieux) |
| FAQ03-354 | Le T bleu et le jeton rouge ne sont pas remplaçables | Le T a un rôle, inconnu |
| FAQ04-189 | L'anagramme identifie le lieu, « pas forcément que le lieu » | Saint Bernard (A53) ; rien sur la Table |
| FAQ 8 (d'après A31) | Le plateau est utile « une seule fois » | **Il a déjà servi, pour CLAIRVAUX** |
| FAQ06-088 | L'angle d'E11 peut-il se trouver et se confirmer dans une énigme précédente ? « Non » | **E6 précède E11 : le plateau ne peut pas donner l'angle** |
| FAQ 8 (A21, A30) | L'angle ne vient ni d'un nombre de la biographie du chevalier ni de « son lien avec la Table ronde » | **Un angle tiré du siège est exclu** |
| FAQ07-062 | Le dernier chevalier n'est pas sur l'enluminure 2 (les Neuf Preux) | Mordred, Lancelot, Ogier… restent possibles |
| FAQ07-071, 07-222 | Le jeu de cartes identifie le chevalier « et vice-versa » ; le dernier chevalier est « un mythe » | L'identification passe par les cartes, pas par le plateau |

**Remarque.** Avant tout calcul, trois réponses ferment déjà la question de l'angle : FAQ06-088, la FAQ 8 sur le lien avec la Table, et la FAQ 8 « utile une seule fois ». Les tests qui suivent servent à vérifier qu'aucun résultat fort ne vient contredire ces réponses.

---

## 2. Correspondance du Pater : case i = lettre i = siège i

C'est la correspondance la plus naturelle. La case n° i dans l'ordre de lecture d'A53 porte la i-ème lettre de PATER NOSTER QUI ES IN CAELIS. Elle reçoit le chevalier du siège n° i de Winchester, dans l'ordre horaire depuis le roi. C'est la numérotation d'E5 : Galaad = 1, Mordred = 24.

| Classe | Cases (lettre, chevalier) |
|---|---|
| **Rouges** | 2 A Lancelot ; 11 R Lucan ; 13 U Lamorak ; 19 C Dagonet ; 20 A Degaré ; 22 L le Bel Inconnu ; 23 I Alynore |
| **Bleus** | 1 P Galaad *(oiseau)* ; 3 T Gauvain *(garde d'épée)* ; 4 E Perceval *(personnage debout)* ; 5 R Lionel ; 9 T Bliobéris ; 14 I Bohort ; 21 E Brumear |
| **Vides** | 6 N Tristan ; 7 O Gareth ; 8 S Bedivere ; 10 E La Cote Mal Taillée ; 12 Q Palamède ; 15 E Safir ; 16 S Pelléas ; 17 I Keu ; 18 N Hector des Mares ; 24 S **Mordred** |

**Ce qu'on lit :**
- **Initiales des noms peints** : rouges L L L D D L A ; bleus G G P L B B B ; vides T G B L P S P K E M. On n'en tire aucun mot.
- **Code d'E5** (`chevalier.lettre`). Pour chaque pion rouge, j'ai cherché si la lettre du *Pater* posée sur la case se trouve dans le nom du chevalier, comme dans le code de *Lux*. Ça marche pour Lancelot (le A de *launcelot*), puis échoue dès Lucan (aucun R dans *lucane*).
- **Les vainqueurs du Graal.** Galaad, Perceval et Bohort sont tous les trois sous des pions bleus, et les trois pions illustrés portent Galaad, Gauvain et Perceval. C'est surtout un effet de construction. À Winchester, les chevaliers les plus célèbres sont placés près du roi (sièges 1 à 4). L'ordre de lecture commence en haut du plateau, et c'est justement là que sont peints les trois pions illustrés. Les chiffres de hasard sont au § 3.
- **Pions bleus non illustrés** (FAQ03-265, « à qui ») : Lionel, Bliobéris, Bohort et Brumear. Les trois premiers sont du lignage de Ganis, les cousins de Lancelot. J'ai remarqué ce regroupement après coup : environ 3 % pour quatre sièges pris au hasard, et il ne résiste pas à la multiplicité des familles qu'on aurait pu remarquer (§ 3).
- **Mordred**, le « dernier » des 24, occupe le coin bas-droite, une case vide, sur le dernier S de *caelis*. C'est automatique : dans n'importe quel ordre, le siège 24 tombe sur la dernière case.
- **Les cibles d'E11** (64,97° et 67,41°) tombent dans la cellule réelle de Perceval (55,1–68,6°, A21). Dans cette correspondance, c'est la case 4, un pion bleu illustré (personnage debout). Le hasard est de 3/24 = 12,5 %. De plus, l'auteur exclut Perceval comme source de l'angle : FAQ07-001 (Montsalvage n'est lié au chevalier que par le point de départ) et FAQ 8.

---

## 3. Les autres correspondances et leur taux de hasard

**Familles d'ordres (74).**
- Les 42 ordres d'A53 : lignes et colonnes dans les 8 orientations, 2 serpentins, et 32 ordres « par carrés ».
- 32 ordres « **par rayons** » : on prend une direction, on y lit les trois carrés, puis on passe à la direction suivante. Si chaque carré compte 8 positions espacées de 45° et la table 24 sièges de 15°, c'est l'ordre qui entrelace les trois anneaux.
- Pour chaque ordre, on applique 24 décalages et 2 sens : **3 552 correspondances**.

**Regroupements thématiques fixés avant le calcul.** Pour chacun, j'ai mesuré la fréquence des correspondances où il tombe en entier sous une même classe.

| Ensemble | R | B | vide | total | Correspondance du Pater |
|---|---|---|---|---|---|
| Vainqueurs du Graal (Galaad, Perceval, Bohort) | 1,8 % | 0,7 % | 7,6 % | 10,1 % | **bleus** |
| Valets des cartes (Lancelot, Hector) | 7,8 % | 6,7 % | 12,9 % | 27,4 % | séparés |
| Lignage de Ganis (5 chevaliers) | 0 | 0 | 0,45 % | 0,45 % | séparés |
| Lignage d'Orcanie (Gauvain, Gareth, Bel Inconnu, Mordred) | 0 | 0 | 2,4 % | 2,4 % | séparés |
| Sarrasins (Palamède, Safir) | 8,7 % | 7,2 % | 20,9 % | 36,7 % | vides |
| Premiers compagnons (Bedivere, Lucan, Keu) | 0,6 % | 3,4 % | 8,7 % | 12,7 % | séparés |

**Taux de hasard de la seule rencontre** (Graal sous les bleus, correspondance du Pater) :
- pour un plateau quelconque : C(21,4)/C(24,7) = **1,7 %** ;
- en tenant compte de CLAIRVAUX, qui impose les rouges (il reste 17 cases pour placer 7 bleus) : C(14,4)/C(17,7) = **5,1 %** ;
- en comptant les 6 regroupements testés : un plateau aléatoire en réunit au moins un sous les rouges ou sous les bleus dans **34 %** des cas (simulation de 200 000 tirages).

**Verdict.** C'est du bruit. Rien dans le texte de l'énigme 6 n'oppose les chevaliers du Graal aux autres. Les vainqueurs du Graal ne sont pas des « dieux ». Et l'ensemble bleu contient aussi Gauvain et Lionel, qui échouent dans la quête.

**Mordred dans les 3 552 correspondances** : vide 41,7 %, bleu 29,2 %, rouge 29,2 %, exactement 10/24, 7/24 et 7/24. Aucune correspondance ne le distingue, et aucune ne distingue un autre « dernier » : le dernier rouge posé, le dernier bleu ou le dernier pion change avec l'ordre et ne coïncide avec aucun chevalier attendu (Lancelot, Hector, Ogier, qui n'est pas à Winchester, ou Mordred).

---

## 4. L'angle

### 4.1 Angle tiré d'un siège

On choisit un pion distingué : l'un des trois illustrés, le dernier rouge, le dernier bleu ou le dernier pion de l'ordre. On en tire un siège, puis un angle, selon 8 modèles de table et 8 conventions du groupe diédral (θ, 360 − θ, θ ± 90, 90 − θ, 180 ± θ, 270 − θ).

**Les modèles de table** :
- 24 secteurs de 15°, en prenant le centre, le bord bas ou le bord haut du secteur ;
- 25 secteurs avec le roi centré ;
- 26 divisions dont 2 pour le roi ;
- la table réelle mesurée par A21 (centre, bord bas, bord haut).

**Les résultats** : 1 363 968 lectures, mais seulement **552 valeurs distinctes**.

| Cible | Valeurs à ± 0,5° | Attendues si uniforme |
|---|---|---|
| 64,97° (géodésique) | 1 (64,8°) | 1,5 |
| 67,41° (écran) | 1 (67,5°) | 1,5 |

- **Ce que permet la structure.** Dans un modèle à 24 secteurs de 15°, centres et bords sont tous des multiples de 7,5°, et les 8 conventions conservent cette propriété. **65° n'est donc pas atteignable** : les valeurs les plus proches, 60° et 67,5°, en sont à 2,5° (26 km d'écart à 607 km).
- **Le cas de 67,5°.** C'est 3/16 de cercle, déjà noté par A20, A22 et A30. Il n'arrive près de Bayard qu'en convention écran.
  - Dans la correspondance du Pater, on l'obtient avec le « dernier rouge » (Alynore, siège 23, centre 337,5°) en appliquant θ + 90°. C'est une convention arbitraire.
  - Le siège dont le centre vaut 67,5° est le n° 5, Lionel, sous un bleu nu portant R. Rien ne le distingue des autres bleus nus.
- **Mordred.** Son siège ne donne 65° dans aucun modèle. Les meilleures valeurs viennent toutes de θ + 90° :
  - centre de la table réelle : 69,7° ;
  - bord bas de la table réelle : 62,5° ;
  - 24 secteurs : 75° à 90°.

  A21 avait noté 64,84° pour le « S » peint de *mordrede* + 90°, au niveau du hasard. Ce résultat n'est pas plus probant ici.

### 4.2 Angle peint sur le plateau

**Méthode.**
- Points de départ : les 24 intersections et les deux jetons (pixels d'A53), avec le « 10 » central.
- Le plateau a été redressé par une homographie vers la grille idéale. Résidu : 0,15 case en moyenne quadratique ; le « 10 » se replace en (2,99 ; 3,04).

**Caps depuis le « 10 »** :
- les 24 intersections sont toutes à un multiple de 45°, à ± 6° près. Aucune n'est entre 50° et 85° ;
- le **jeton 5** est à **74,5°** sur la photo et **72,3°** après redressement ;
- le **jeton T** est à **119,0°** et **119,5°** ;
- du jeton 5 au jeton T, le cap vaut 174,7°.

**Grille idéale.** Entre deux intersections, on obtient 72 caps distincts. Les seuls entre 60° et 72° sont 63,43° (pente 2/1), 68,20° (5/2) et 71,57° (3/1) : aucun ne vaut 65° ni 67,4°.

**Toutes les directions entre objets** (27 objets, photo et grille redressée) : 1 404 directions orientées. On en trouve **11** à ± 0,5° des deux cibles, pour **7,8** attendues. C'est le niveau du hasard ; le détail est dans la sortie du script.

**Verdict sur l'angle : rien.** La géométrie des 24 secteurs exclut 65°, les comptes sont au niveau du hasard, et trois réponses de l'auteur ferment cette voie (§ 1). Ce rapport ajoute environ **5 500 essais distincts** aux quelque 200 000 déjà faits : 3 552 correspondances, 552 valeurs d'angle et 1 404 directions peintes.

---

## 5. « Preux contre dieux »

| Lecture | Test | Résultat |
|---|---|---|
| Rouges = **Neuf Preux** (enl. 2) : 9 lettres rouges A A C I L R U V X pour 9 preux | Initiales des preux en français (H A C J D J A C G) et en latin (H A I I D I A C G) | 3 sur 9 et 4 sur 9 en commun : **aucune correspondance**. Seul reste le nombre 9, qui est aussi le nombre de pions par camp au jeu du moulin à neuf |
| Rouges = **chevaliers de Winchester** (correspondance du Pater) | Initiales et code `chevalier.lettre` | Échec (§ 2) |
| Bleus = **7 planètes / dieux** (A53 § 8.2 : aigle de Jupiter, épée de Mars, Soleil debout, en ordre chaldéen) | Initiales des 7 dans six listes : planètes (fr.), dieux (lat.), dieux (gr.), noms grecs anciens des planètes, dieux des jours (vieil anglais), jours (fr.), comparées à P T E R T I E | 0, 1, 0, 1, 2 et 0 sur 7 en commun. Le hasard en donne 2 ou plus dans 48 % des cas : **rien** |
| Couleurs = planètes héraldiques : gueules = Mars (le guerrier, donc les preux), azur = Jupiter (le roi des dieux) | Contrôle par la FAQ | Contredit par la FAQ03-257 : les couleurs auraient pu être autres |
| Bleus = **vainqueurs du Graal** | § 3 | 5 % une fois CLAIRVAUX imposé, 34 % avec les regroupements testés : bruit |

**Ce qui reste plausible**, sans lien avec Winchester :
- les deux camps du jeu du moulin sont des « preux » contre des « dieux » ;
- les trois pions bleus illustrés seraient des dieux ou des planètes, l'aigle étant le seul dont la lecture est solide (Jupiter) ;
- ce sont les pions rouges qui portent l'anagramme.

Aucun test ne permet d'aller plus loin sur les pions bleus. FAQ03-265 (« à qui chacun correspond ») reste ouverte, comme le jeton T (FAQ03-354) et les 10 cases vides.

---

## 6. Bilan honnête

| Hypothèse | Résultat | Hasard | Confiance |
|---|---|---|---|
| Les 24 intersections ont été voulues comme les 24 sièges | Le nombre 24 est imposé des deux côtés (jeu du moulin, Table d'Henri VIII) ; aucune correspondance testée ne donne de sens | — | < 5 % |
| Le « dernier chevalier » sort du plateau | Mordred tombe toujours à sa fréquence de hasard ; dans la correspondance du Pater, il est sur une case vide (dernière lettre) par construction | 10/24, 7/24, 7/24 | < 2 % |
| Un angle (15° par siège) sort du plateau, en particulier 65° | 65° est impossible en 24 secteurs ; 67,5° n'est obtenu que par convention ; tous les comptes sont au niveau du hasard ; FAQ06-088 et FAQ 8 l'excluent | 1 trouvé pour 1,5 attendu par cible | **< 1 %** |
| Pions bleus = chevaliers du Graal | Galaad, Perceval et Bohort sous les bleus | 5 % (34 % avec la multiplicité) | ≈ 3 % |
| Pions bleus = dieux ou planètes, identifiés par leurs lettres | Aucune liste d'initiales ne correspond | 48 % | < 5 % |

Pour mémoire, les rencontres à ne pas « redécouvrir » plus tard :
- Galaad, Perceval et Bohort sous les bleus ;
- Lionel, Bliobéris et Bohort sous les bleus nus ;
- Perceval, dont la cellule contient les deux cibles, sous un pion illustré ;
- le dernier rouge (Alynore) à 67,5° avec la convention θ + 90 ;
- le rouge 19 → jeton 5 à 64,65° sur la photo ;
- le vide 16 → rouge 13 à 64,92° sur la photo.

---

## 7. Ce qu'il faudrait changer dans `00_SOLUTION_FINALE.md` (non modifié ici)

1. **§ V.4, point 4.** Remplacer le paragraphe par une conclusion fermée, par exemple : « **Testé, négatif (rapport A57).** Le nombre 24 est imposé des deux côtés : un jeu du moulin a toujours 24 intersections, et la Table de Winchester porte 24 noms. Sur 3 552 correspondances cases ↔ sièges, aucun chevalier ni aucun regroupement ne ressort au-delà du hasard. Mordred tombe sur une case vide dans la lecture du Pater. En 24 secteurs, tout angle est un multiple de 7,5°, donc 65° est inaccessible. L'auteur ferme cette voie trois fois : l'angle ne vient pas d'une énigme précédente (FAQ06-088), ni du lien du chevalier avec la Table (FAQ 8), et le plateau ne sert qu'une fois (FAQ 8). » On peut aussi retirer ce point de V.4 et le citer seulement parmi les essais négatifs de l'énigme 11.
2. **Énigme 11, liste des essais de dérivation de l'angle** (et § V.3, ligne sur l'angle) : porter le total de « ≈ 200 000 » à « ≈ 205 000 essais (A18 à A48, A57) ». Ajouter que le plateau de l'énigme 6 est exclu comme source de l'angle par FAQ06-088.
3. **Énigme 6** : ajouter une demi-phrase après CLAIRVAUX, « le plateau ne sert qu'une fois (FAQ 8) ; il ne code pas la Table de Winchester (A57) ». Les pions bleus, le jeton T et les 10 cases vides restent dans les points ouverts, sans changement.
4. **Partie VI, ligne « sept planètes »** : ne pas y ajouter « rouge = Mars, bleu = Jupiter » pour les pions. La FAQ03-257 dit que les couleurs du plateau sont interchangeables.
5. **Aucune confiance chiffrée ne change** : ni l'énigme 6, ni l'énigme 11, ni la fin de chasse.

---

## Annexe — reproduction

```bash
cd solutions/travail/scripts
python3 A57_table_plateau.py   # §§ 2-6 (≈ 2 s ; numpy requis)
python3 A57_figure.py          # image A57_table_plateau.png
```

Correspondance du Pater, à la main : les cases 1 à 24 portent P A T E R N O S T E R Q U I E S I N C A E L I S. Les rouges occupent les cases 2, 11, 13, 19, 20, 22 et 23 ; les bleus les cases 1, 3, 4, 5, 9, 14 et 21 ; les autres cases sont vides. Le siège n correspond au n-ième nom de la Table de Winchester (A21 § 3.1).
