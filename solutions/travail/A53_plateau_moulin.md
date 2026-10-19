# A53 — Le plateau de l'enluminure 7 : le Pater en ordre de lecture donne CLAIRVAUX

Travail du 19 octobre 2026, demandé par la session principale : reconstituer le mécanisme du plateau de jeu de l'enluminure 7 (énigme 6, *Libera nos a malo*), resté non décodé depuis A3 (§ 1.5 et § 6). Numéro A53 : A49 à A51 existent déjà et A52 est réservé par la session « fissure de la lame » (premier commit sous le nom A49, renommé pour éviter le doublon avec `A49_E4_impasse.md`).

Sources : photo `Photos/enluminure_07_r4_gauche_moulin_harold_1066.jpg` (2 560 × 1 920, recadrages ×2 à ×5), planche `Photos/00_parchemin_enluminures_vue_ensemble.jpg`, texte de l'énigme (`liste_12_indices_excalibur.md`), `06_libera_nos_a_malo.md`, `A3_les_C.md`, `A31_audit_FAQ_indices.md` (ligne FAQ 03-265 / 04-189 / 03-332 / 03-354 / FAQ 8), `faq_1_a_7_transcription.txt`. Les dossiers `exkalibur/` et `exkalibur_astra/` n'ont pas été ouverts.
Données externes : liste des 34 969 communes françaises (geo.api.gouv.fr, 19 oct. 2026) ; liste de 336 524 formes de mots français (dépôt public `words/an-array-of-french-words`) ; dictionnaire anglais du système (`/usr/share/dict/words`).
Scripts : `travail/scripts/a53_plateau.py` (relevé, ordres, solveur), `a53_hasard.py` (taux de hasard), `a53_annot.py` (image). Image : [`A53_plateau_releve.png`](A53_plateau_releve.png).

---

## 0. Résultat

**Le mécanisme est trouvé, pour les pions rouges.**

1. On écrit les 24 lettres de **PATER NOSTER QUI ES IN CAELIS** sur les 24 intersections du plateau. « Commencera le Père, et finiront les cieux » : le texte commence par *Pater* (le Père) et finit par *caelis* (les cieux).
2. On les pose dans l'**ordre de lecture** : ligne par ligne, de gauche à droite, de haut en bas. C'est l'ordre le plus simple, et aussi la numérotation 1 à 24 usuelle du jeu du moulin.
3. On lit les lettres sous les **7 pions rouges** : **A, R, U, C, A, L, I**.
4. On ajoute le jeton rouge hors plateau, **« 5 » = V** en chiffres romains, et le **« 10 » central = X**. On obtient **A A C I L R U V X**, soit l'anagramme exacte de **CLAIRVAUX**. Aucune lettre ne manque, aucune ne reste de côté.

**Hasard.** La probabilité de tomber sur CLAIRVAUX par hasard est de **6 / 346 104 = 1,7·10⁻⁵** pour cet ordre de pose. Sur l'ensemble des **84 essais** (42 ordres de pose × 2 graphies), elle est d'environ **0,14 %**. En majorant largement les libertés non modélisées (autres lectures possibles de 5 et de 10, autres textes), j'estime le risque que ce soit une coïncidence **entre 0,1 % et 1 %**. Clairvaux était déjà l'un des 4 C de la solution, retenu par le thème et la géométrie (A3). Le plateau le confirme par le mécanisme voulu par l'auteur.

**Limites.** Le plateau ne donne qu'**un** des 4 C. Le Pater ne contient ni M, ni Y, ni H, ni B : CLERMONT, CLUNY, CHAPELLE, HASTINGS et BATTLE sont impossibles à former. Il ne contient qu'un seul C : CÎTEAUX l'est aussi. Les **pions bleus** (P T E R T I E) et le **jeton bleu T** ne donnent aucun lieu. Leur rôle reste ouvert (§ 6).

---

## 1. Relevé du plateau

Le plateau est un jeu du moulin (trois carrés concentriques reliés par les milieux), peint en légère perspective sur une planche orangée. Les 24 intersections sont soit couvertes par un pion, soit marquées d'un point noir. Le relevé, fait au zoom, est **identique à celui d'A3 § 1.5**.

Grille 7 × 7 (colonne, ligne), origine en haut à gauche ; R = rouge (boule), B = bleu (pyramide tronquée), · = vide :

```
B . . R . . B        ligne 0   carré extérieur
. B . B . · .        ligne 1   carré médian
. . · · B . .        ligne 2   carré intérieur
· R · 10 R B ·       ligne 3   (le « 10 » cerclé occupe le centre, ce n'est pas une intersection)
. . · · · . .        ligne 4
. R . R . B .        ligne 5
R . . R . . ·        ligne 6
```

**Comptage.** 7 rouges, 7 bleus, **10 intersections vides**, autant que le « 10 » central.

**Hors plateau** :
- un **jeton rouge « 5 »**, au-dessus de la tête de l'ange ;
- un **jeton bleu « T »**, sur le tabouret de l'ange ;
- au centre, un **« 10 »** inscrit dans un cercle.

**Illustrations des pions bleus.** Trois bleus portent un dessin :
- un **oiseau** aux ailes déployées (aigle ou corbeau ; la gravure est trop floue pour trancher) ;
- un **personnage debout**, peut-être une statue, bras levé ;
- une **garde d'épée** à pommeau étoilé, lame vers le bas.

Les quatre autres bleus sont nus : ce sont les « pions non illustrés » de la FAQ03-265.

**Relevé case par case**, avec le numéro dans l'ordre de lecture et la lettre du Pater posée (rouges en gras) :

| n° | Carré | Position | (col, ligne) | Pion | Illustration | Lettre |
|---|---|---|---|---|---|---|
| 1 | extérieur | coin haut-gauche | (0, 0) | bleu | oiseau | P |
| 2 | extérieur | milieu haut | (3, 0) | **rouge** |  | **A** |
| 3 | extérieur | coin haut-droite | (6, 0) | bleu | garde d'épée | T |
| 4 | médian | coin haut-gauche | (1, 1) | bleu | personnage debout | E |
| 5 | médian | milieu haut | (3, 1) | bleu |  | R |
| 6 | médian | coin haut-droite | (5, 1) | vide |  | N |
| 7 | intérieur | coin haut-gauche | (2, 2) | vide |  | O |
| 8 | intérieur | milieu haut | (3, 2) | vide |  | S |
| 9 | intérieur | coin haut-droite | (4, 2) | bleu |  | T |
| 10 | extérieur | milieu gauche | (0, 3) | vide |  | E |
| 11 | médian | milieu gauche | (1, 3) | **rouge** |  | **R** |
| 12 | intérieur | milieu gauche | (2, 3) | vide |  | Q |
| 13 | intérieur | milieu droite | (4, 3) | **rouge** |  | **U** |
| 14 | médian | milieu droite | (5, 3) | bleu |  | I |
| 15 | extérieur | milieu droite | (6, 3) | vide |  | E |
| 16 | intérieur | coin bas-gauche | (2, 4) | vide |  | S |
| 17 | intérieur | milieu bas | (3, 4) | vide |  | I |
| 18 | intérieur | coin bas-droite | (4, 4) | vide |  | N |
| 19 | médian | coin bas-gauche | (1, 5) | **rouge** |  | **C** |
| 20 | médian | milieu bas | (3, 5) | **rouge** |  | **A** |
| 21 | médian | coin bas-droite | (5, 5) | bleu |  | E |
| 22 | extérieur | coin bas-gauche | (0, 6) | **rouge** |  | **L** |
| 23 | extérieur | milieu bas | (3, 6) | **rouge** |  | **I** |
| 24 | extérieur | coin bas-droite | (6, 6) | vide |  | S |

**Points de lecture délicats** (vérifiés au zoom ×2 à ×5) :
- Le bleu n° 9 est peint un peu au-dessus et à droite du coin haut-droit du carré intérieur. Le trait vertical du côté droit de ce carré part pourtant de sous le pion : c'est bien ce coin qu'il occupe.
- Le rouge n° 13 chevauche le cercle du « 10 », mais il est posé sur le milieu droit du carré intérieur, relié au bleu n° 14.
- Le point n° 15 est caché en partie par l'auréole de l'ange : il est vide.
- L'oiseau (n° 1) et l'épée (n° 3) débordent de la planche, mais occupent les coins du carré extérieur.

![Relevé annoté](A53_plateau_releve.png)

---

## 2. Hypothèse et méthode

**Le texte.** « Commencera le Père, et finiront les cieux » décrit une phrase qui commence par *Père* et finit par *cieux*. En latin liturgique, *Pater noster, qui es in caelis* compte **24 lettres**, autant que le plateau a d'intersections. Plusieurs indices désignent le Pater :
- le titre *Libera nos a malo* est l'avant-dernière phrase du Pater ;
- le toit porte **אמן** (« Amen »), son dernier mot (A3 § 1.1) ;
- l'énigme s'ouvre et se ferme donc sur le Pater, et le plateau en porte le premier verset.

Deux graphies ont été testées : *caelis* et *coelis*. L'ordre de la Vulgate, *qui in caelis es*, finit par *es* : il est exclu par « finiront les cieux », mais je l'ai vérifié tout de même (§ 3).

**Les ordres de pose (42 par graphie, 84 en tout).**
- **8 lectures en lignes ou en colonnes**, une par orientation du carré : lignes gauche→droite ou droite→gauche, de haut en bas ou de bas en haut ; colonnes de même.
- **2 serpentins** (boustrophédon), en lignes et en colonnes.
- **32 ordres par carrés** : de l'extérieur vers l'intérieur ou l'inverse, sens horaire ou antihoraire, en partant de chacune des 8 positions (4 coins, 4 milieux), avec le même départ sur chaque carré (spirale par anneaux).

A3 avait testé 68 ordres sans résultat, mais en lisant le jeton rouge comme un S et sans utiliser le « 10 ». C'est la lecture **5 = V, 10 = X** qui manquait.

**Les variantes de lettres (11 par ordre)** :
- rouges ; rouges + V ; rouges + V + X ; rouges + S ; rouges + S + X ;
- bleus ; bleus + T ; bleus + T + X ;
- vides ; vides + X ; vides + T.

**Les lexiques** :
- (a) une **liste ciblée** de 88 noms du jeu (85 distincts après normalisation) : les 4 C, Sainte-Chapelle, Paris, Cité, Battle, Hastings, Senlac, Londres, Jérusalem, Sépulcre, villes des croisades, abbayes cisterciennes, Cravant, dieux romains, Neuf Preux, etc. ;
- (b) les **34 969 communes françaises**, avec chaque morceau de 5 lettres ou plus des noms composés (Clairvaux n'est pas une commune, mais Clairvaux-les-Lacs et Clairvaux-d'Aveyron le sont) ;
- (c) les mots **anglais** de 6 lettres ou plus ;
- (d) pour les bleus, les **mots français**, y compris les découpages en deux mots.

**Ce que le Pater permet, avant tout calcul.** Ses lettres sont A2 C1 E4 I3 L1 N2 O1 P1 Q1 R2 S3 T2 U1.
- Sans M, Y, H, B ni V, et avec un seul C : CLERMONT, CLUNY, CÎTEAUX, SAINTE-CHAPELLE, HASTINGS et BATTLE sont **impossibles**.
- Le seul des 4 C qu'on puisse former est **CLAIRVAUX**. Il faut pour cela que ses deux lettres absentes du Pater, V et X, viennent d'ailleurs. Or le plateau porte exactement deux nombres, **5** et **10**, qui s'écrivent V et X en chiffres romains.

---

## 3. Résultats

**Un seul essai sur 84 donne un des 4 C.** C'est le premier, l'ordre de lecture avec la graphie *caelis* :

| Groupe | Lettres (ordre de lecture) | + jetons | Anagramme |
|---|---|---|---|
| Rouges | A R U C A L I | + V (« 5 ») + X (« 10 ») | **CLAIRVAUX** (exacte) |
| Rouges | A R U C A L I | + V seul | VAUCLAIR (abbaye cistercienne de l'Aisne, fille de Clairvaux, fondée par saint Bernard en 1134), mais le X resterait de côté |
| Bleus | P T E R T I E | + T | aucun lieu ; en français, TRIPETTE (bruit, § 4) |
| Vides | N O S E Q E S I N S | — | rien : un Q sans U |

**Contrôles** :
- **Graphie *coelis*** : les rouges deviennent A R U C **O** L I ; avec V et X, aucun lieu.
- **Ordre de la Vulgate** (*qui in caelis es*) : les rouges donnent A R U E L S E ; rien.
- Le résultat exige donc la forme liturgique *qui es in caelis*, celle qui finit par les cieux.
- **Autres lettres sur le jeton rouge** :
  - avec le X, **seul V** donne un lieu (CLAIRVAUX). C'est cohérent avec la FAQ03-354 : le jeton rouge ne pouvait pas porter une autre lettre ;
  - sans le X, L donnerait AURILLAC et V donnerait VAUCLAIR.
- **Autres lettres sur le jeton bleu** : aucune lettre A–Z ne donne de lieu avec les bleus. Six donnent un mot français (péterait, repentit, tripotée, prétérit, pétrîtes, tripette).
- **Bruit des autres ordres** : 17 autres essais sur 84 donnent une commune française quelconque (La Cresse, Saintes, Lesquin, Épierre, Recloses…), et 42 essais donnent au moins un mot anglais. C'est le bruit attendu (§ 4). **Aucun autre essai ne donne un nom de la liste ciblée.**

**Lecture de l'auteur.** Rien n'est à « jouer » : on observe la position (FAQ03-332), on n'a pas besoin des règles (FAQ03-264), et le plateau « n'est pas forcément un jeu » (FAQ06-217). Les couleurs ne servent qu'à séparer deux camps (FAQ03-257).

---

## 4. Taux de hasard

**Hypothèse nulle.** La disposition des pions n'a aucun rapport avec le Pater. Pour un ordre de pose donné, les lettres sous les rouges sont alors un tirage de 7 positions parmi 24.

**Calcul exact.** Pour obtenir {A, A, C, I, L, R, U}, il faut prendre les 2 A, le C, le L et le U, plus 1 des 3 I et 1 des 2 R : 6 tirages favorables sur C(24, 7) = 346 104, soit **p = 1,73·10⁻⁵**.

**Monte-Carlo.** 300 000 affectations aléatoires des 24 lettres (graine 49), testées avec les 11 variantes :

| Ce qu'on accepte comme « succès » | p par ordre | Sur 84 ordres × graphies |
|---|---|---|
| un des **4 C** | 1,67·10⁻⁵ | **0,14 %** |
| un des 83 noms de la liste ciblée | 2,0·10⁻³ | 15,5 % |
| une commune française, rouges + V + X seulement | 1,85·10⁻³ | 14,4 % |
| une commune française, 11 variantes | 0,23 | ≈ 100 % |
| un mot français, bleus + T seulement | 0,32 | ≈ 100 % |

**Lecture honnête.**
- **Ce qui rend le résultat solide.**
  1. La cible était fixée **avant** l'essai : Clairvaux est l'un des 4 C depuis A3, retenu par le thème et par la distance de 341 km.
  2. Le résultat vient du **premier ordre essayé**, le plus naturel.
  3. L'anagramme utilise **les deux nombres** du plateau et ne laisse aucune lettre de côté.

  Avec ces trois conditions, le hasard est de l'ordre de 10⁻⁵. Même en comptant les 84 essais comme s'ils avaient tous été faits à l'aveugle, il reste de **0,14 %**.
- **Ce qui ne joue pas en faveur du hasard.** Si l'on acceptait n'importe quel nom de la liste ciblée, le hasard monterait à 15 %. Mais aucun autre nom n'est sorti, et un nom quelconque n'aurait pas eu la même valeur.
- **Ce qui n'est pas modélisé.** Lire 5 = V et 10 = X est un choix d'interprétation, fait en regardant les lettres rouges du premier ordre. Ce choix est appuyé :
  - l'enluminure elle-même écrit ses dates en chiffres romains (MXCV, MLXVI) ;
  - la FAQ04-185 admet des anagrammes « pas forcément alphabétiques » ;
  - la FAQ03-058 prévient qu'il faut « parfois décomposer ».

  D'autres lectures étaient possibles (DIX, TEN, S pour 5…). Je multiplie par 10 pour ces libertés et pour d'autres textes de 24 lettres qu'on aurait pu essayer.
- **Estimation retenue** : risque de coïncidence **entre 0,1 % et 1 %**.

**Le cas des bleus.** À l'inverse, TRIPETTE (bleus + T ; « ne pas valoir tripette ») ne vaut rien : un tirage de 8 lettres du Pater forme un mot français une fois sur trois.

---

## 5. Interprétation

- **« Observe la partie, preux contre dieux. »** La partie oppose deux camps de pions.
  - **Rouges = preux.** Leur anagramme, Clairvaux, est l'abbaye de saint Bernard. Bernard a donné leur règle aux « pauvres chevaliers du Christ », les Templiers (concile de Troyes, 1129), et écrit l'*Éloge de la nouvelle chevalerie* : ce sont les « pauvres chevaliers » du texte.
  - **CLAIRVAUX a 9 lettres.** C'est le nombre de pions d'un camp au jeu du moulin à neuf (*Nine Men's Morris*), et le nombre des Neuf Preux (enl. 2). Ce n'est qu'une remarque : le « 10 » n'est pas un pion rouge.
  - **Bleus = dieux** (A3 § 6). Sous le n° 1 se trouve l'oiseau, posé sur le P de *Pater* : si c'est un aigle, c'est celui de Jupiter (*Diespiter*, « dieu-père »). « Commencera le Père » se lirait alors deux fois. Ce n'est pas démontré, et le mécanisme n'en a pas besoin.
- **« Commencera le Père, et finiront les cieux. »** C'est d'abord la consigne d'écriture : de *Pater* à *caelis*. Une seconde lecture, non démontrée, porte sur la chaîne des C :
  - quatre des sept lettres rouges (C, A, L, I) viennent de CAELIS ;
  - la chaîne commencerait au lieu du Saint-Père (Clermont, Urbain II, MXCV) et finirait au C tiré « des cieux » (Clairvaux) ;
  - c'est bien l'ordre retenu par A3 : Clermont → Cluny → Cîteaux → Clairvaux.
- **FAQ04-189** (« l'anagramme vous permet de correctement identifier le lieu… pas forcément que le lieu ») :
  - **le lieu**, c'est Clairvaux ;
  - **« et pas que »**, c'est probablement **saint Bernard de Clairvaux**. Par lui, on remonte à **Cîteaux**, son abbaye-mère, où il entra vers 1112-1113, et aux Templiers.

  Le plateau donne donc un C par l'anagramme et en suggère un deuxième par l'homme. Les deux autres viennent ailleurs de l'enluminure : **Cluny** par les trois clochers, **Clermont** par la mitre MXCV d'Urbain II. La distance de 341 km confirme l'ensemble.
- **FAQ03-265** (« à quoi ou à qui chacun [des pions bleus non illustrés] correspond… très utile ») : dans ce mécanisme, chaque pion correspond à une lettre du Pater. La réponse de l'auteur s'accorde avec cette lecture, sans la prouver.
- **FAQ03-085** (le moulin donne-t-il un seul C ou les quatre ? sans réponse) : il en donne **un**.
- **FAQ 8** (plateau « utile une seule fois », d'après A31) : cohérent.

---

## 6. Points ouverts

1. **Le jeton bleu T.** Il n'entre pas dans CLAIRVAUX. Pourtant la FAQ03-354 dit qu'on ne pouvait pas le remplacer par une autre lettre. Trois explications possibles :
   - (a) c'est simplement la lettre du pion bleu hors plateau, montrée parce qu'il n'a pas de case ; le jeton rouge montre de même la sienne (V) ;
   - (b) le T sert ailleurs ;
   - (c) la plaisanterie TRIPETTE, sans valeur statistique (§ 4).

   Aucune lettre A–Z sur le jeton bleu ne donne de lieu : le T n'a pas été choisi pour éviter une fausse piste « géographique ». Non résolu.
2. **Les dieux des pions bleus.** Les trois pions illustrés (oiseau, personnage, épée) et les quatre nus ne sont pas identifiés. Les bleus portent P, T, E, R, T, I, E. Ni leurs noms ni leurs initiales n'ont été cherchés au-delà de la liste ciblée : rien n'en est sorti.
3. **Neuvième pion.** Chaque camp montre 8 pions (7 sur le plateau, 1 hors plateau). Le jeu à neuf en exige 9. Le X central complète les 9 lettres rouges, mais pas les bleues.
4. **Antériorité.** Je n'ai pas vérifié si cette lecture est déjà publique dans la communauté (dossiers voisins interdits ; pas de recherche web faite).

---

## 7. Ce qu'il faudrait changer dans `00_SOLUTION_FINALE.md` (non modifié ici)

1. **Énigme 6, « La clé »**, après la phrase sur les clochers, ajouter : « Le plateau se lit en posant PATER NOSTER QUI ES IN CAELIS (24 lettres, de “le Père” à “les cieux”) sur les 24 intersections dans l'ordre de lecture. Les pions rouges couvrent A, R, U, C, A, L, I. Avec le jeton “5” (V) et le “10” central (X), ils forment l'anagramme exacte de **CLAIRVAUX** (hasard 1,7·10⁻⁵ pour cet ordre). » Insérer l'image `travail/A53_plateau_releve.png` (ou une version réduite).
2. **Énigme 6, « Pour situer »** : préciser que Clairvaux est donné par le plateau, Cluny par les clochers, Clermont par la mitre MXCV, et Cîteaux par saint Bernard (« pas que le lieu ») et par la géométrie.
3. **Confiance de l'énigme 6** : de 90 % à **93 %** environ. La chaîne des 4 C passe de 80 % (A3) à **95 %**, ce qu'A3 prévoyait si l'anagramme était reconstituée. La Sainte-Chapelle reste à 90 % : elle dépend de la géométrie, que le plateau ne touche pas.
4. **Bilan « Solide »** (vers la ligne 754) : ajouter **CLAIRVAUX** à la liste des mots exacts produits par les décodages (TROIA NOVA, TINTAGEL, STANENGES, CARNAC).
5. **Hors de `00`** :
   - dans `06_libera_nos_a_malo.md`, remplacer « lecture exacte de l'anagramme du plateau non reconstituée » par un renvoi à A53 ;
   - dans `A31_audit_FAQ_indices.md` (ligne 03-265 / 04-189), passer le statut de « non utilisé » à « utilisé (rouges ; T bleu non expliqué) » ;
   - `A3_les_C.md` § 6 est périmé sur ce point.

---

## 8. Clermont et Cîteaux : dans E6, ou par déduction ?

Question posée après le premier rendu. Cluny vient des clochers, Clairvaux du plateau. La Sainte-Chapelle se calcule avec E2 et n'a pas à être justifiée dans E6. Restent Clermont et Cîteaux. La FAQ03-092 dit que « les quatre C sont à identifier dans cette énigme », et le texte dit « Tu **as** les 4 C ».

### 8.1 Clermont : désigné dans E6, mais par une identification historique

Aucun nom n'est écrit. Clermont se déduit de trois éléments d'E6 :

1. **Le prélat.** Il porte une **mitre** marquée **MXCV** (1095) et des **clés** à la ceinture, attribut de saint Pierre et donc du pape. Le pape de 1095 est **Urbain II** (pape de 1088 à 1099, ancien prieur de Cluny).
2. **Le discours de l'enchanteur.** Il met dans la bouche de Merlin l'**appel de Clermont**. Le 27 novembre 1095, à la fin du concile de Clermont (18-28 novembre), Urbain II appelle à la première croisade. La version de Robert le Moine parle explicitement de délivrer le **Saint-Sépulcre** ; toutes les versions, dont celle de Foucher de Chartres, appellent à partir loin vers l'Orient en pèlerins armés. Dans l'énigme : « Le Sépulcre court un grand danger », « Il vous faudra porter la guerre très loin de vos terres ». Un pape de 1095 qui appelle à la guerre pour le Sépulcre, c'est un seul événement : **le concile de Clermont**.
3. **« Commencera le Père »** peut se lire « le Saint-Père ouvre la chaîne ». C'est l'ordre retenu, Clermont en tête. Cette lecture est secondaire, puisque la phrase sert d'abord de consigne pour le plateau (§ 5).

**Réserve.** Urbain II a fait d'autres choses en 1095 :
- il a consacré l'autel de **Cluny** (25 octobre 1095), mais Cluny est déjà donné par les clochers ;
- il a séjourné au **Puy** et à **La Chaise-Dieu** en août 1095 ; aucun des deux ne commence par C ;
- seul **Clermont** est un C, et seul l'appel de Clermont correspond au texte.

L'identification demande une culture historique ordinaire (Urbain II, croisade, 1095), mais rien hors d'E6. **Confiance : 90 %.**

### 8.2 Cîteaux : aucun indice direct trouvé dans E6

**Éléments d'E6 réexaminés, sans résultat probant :**

| Élément | Ce qu'on voit | Lien avec Cîteaux ? |
|---|---|---|
| Pions bleus (FAQ03-265 « très utile ») | lettres P T E R T I E ; illustrés : aigle, épée, personnage debout | Aucune anagramme possible (pas de C, A, U, X). Les trois illustrés suivent l'ordre chaldéen des planètes à partir de Jupiter (aigle de Jupiter, épée de Mars, Soleil debout), puis Vénus, Mercure, Lune, Saturne. C'est une piste pour « dieux », mais elle ne mène pas à Cîteaux. |
| Jeton bleu « T » | lettre T | Rien |
| La Vierge et les 4 cloches reliées | Vierge en manteau bleu, main sur la poitrine, tenant une chaîne ou un chapelet ; MLXVI | Toutes les abbayes cisterciennes sont dédiées à Notre-Dame (« Notre-Dame de Cîteaux »). Le geste rappelle de loin la lactation de saint Bernard. Suggestif seulement. Les 4 cloches sont identiques. |
| Arbre de Harold | fruits **gris** (couleur imposée, FAQ03-287), dont un jaunâtre | Les premiers cisterciens étaient les « moines gris » (laine non teinte), Cluny les « moines noirs ». Rapprochement possible mais fragile. La FAQ07-280 (« croquer une pomme… grise ») répond : « Non, mais vous pouvez sûrement boire » à chaque C. |
| Ange (robe verte, ailes orangées) et livre d'or à croix | il désigne le plateau ; livre d'or utile plus tard (FAQ06-091) | Rien |
| Mercure (casque ailé, caducée, anneau) | un « dieu » du côté bleu | Rien |
| Paysage du fond | montagnes bleues arrondies | Générique (pas de Puy de Dôme reconnaissable) |
| Texte : « pauvres chevaliers », « dépositaires » de la coupe | Templiers ; leur règle (Troyes, 1129) est inspirée de saint Bernard et de la règle cistercienne | Mène à Bernard et à Clairvaux, et indirectement à l'ordre de **Cîteaux** |

**Cîteaux vient donc d'une déduction. Celle-ci est bien encadrée :**

1. **Par le plateau.** Clairvaux, « et pas que le lieu » (FAQ04-189), renvoie à saint Bernard et à l'ordre cistercien. Clairvaux est la troisième fille de Cîteaux, fondée en 1115 par Bernard, sorti de Cîteaux. Qui a Clairvaux a l'abbaye-mère.
2. **Par la notoriété.** Sur Wikidata, les abbayes françaises en C les plus connues (nombre de Wikipédias) sont, dans l'ordre :
   - **Cluny** (51) ;
   - **Cîteaux** (29) ;
   - **Clairvaux** (29) ;
   - la Grande Chartreuse (24) ;
   - Corbie (17).

   Les trois premières sont exactement trois des 4 C.
3. **Par la géométrie, si la Sainte-Chapelle est connue par ailleurs** : le « e » de « Sainte » (FAQ03-070, 03-288) et le même lieu que dans *Sub rosa* (FAQ03-005). La longueur à atteindre est alors Tour de Londres → Sainte-Chapelle = 341,95 km. Le test (`scripts/a53_alternatives.py`) porte sur **345 lieux notables en C** : 229 abbayes, prieurés, monastères, chartreuses et cathédrales de France présents sur Wikidata avec au moins 2 Wikipédias, et 116 communes en C de plus de 10 000 habitants. Chaque quartet est relié par son plus court chemin, c'est-à-dire sans aller-retour.
   - **Clermont, Cluny et Clairvaux fixés** : seuls **2 lieux sur 345** bouclent à 1 % : **l'abbaye de Cîteaux** (341,41 km, −0,16 %) et Chevigny-Saint-Sauveur (commune de la banlieue de Dijon, sans rapport). Les candidats thématiques échouent tous :
     - chartreuse de Champmol : −1,3 % ;
     - Châtillon-sur-Seine, jeunesse de Bernard : −1,7 % ;
     - Chalon-sur-Saône : −2,0 % ;
     - Charlieu : −2,5 % ;
     - La Chaise-Dieu : +17,6 % ;
     - Conques : +39 % ;
     - Grande Chartreuse : +60 % ;
     - Chartres : +70 %.
   - **Seuls Cluny et Clairvaux fixés** (Clermont ouvert aussi), à 0,5 % : 9 paires de lieux notables. La plus connue est **Cîteaux + Chambarand** (abbaye mineure de l'Isère). La suivante est **Cîteaux + Chamalières**, commune accolée à Clermont-Ferrand. Le centre communal de Clermont-Ferrand tombe à −0,8 %, la cathédrale à −0,16 %. Même sans l'indice MXCV, la géométrie et la notoriété ramènent donc Cîteaux et la région de Clermont.

**Alternative plausible à Cîteaux ?** Aucune trouvée. Les seuls autres lieux qui ferment la chaîne sont des communes sans lien avec le thème (Chevigny-Saint-Sauveur, Chenôve, Chambarand). Les candidats qui ont un lien avec le thème ratent tous la distance de plus de 1 %.

### 8.3 Proposition pour `00`

| C | Comment E6 le donne | Confiance |
|---|---|---|
| **Clermont** | prélat MXCV aux clés (Urbain II, 1095) + discours de Merlin = appel de Clermont à la croisade | 90 % |
| **Cluny** | les trois clochers (Tour des Fromages, Notre-Dame, clocher de l'Horloge) | 95 % |
| **Cîteaux** | non montré : abbaye-mère de Clairvaux (saint Bernard, « pas que le lieu »), seul lieu notable qui ferme la chaîne de 341,95 km | 85 % |
| **Clairvaux** | le plateau (Pater + 5 + 10 = CLAIRVAUX) | 98 % |

Avec le contrôle géométrique, le quartet dans cet ordre est à **95 %**. Avec un mauvais C, les 341 km partis de la Tour de Londres par Battle n'arriveraient pas à 1,8 km de la Sainte-Chapelle.

---

## Annexe — reproduction

```bash
# lexiques (facultatifs pour le résultat principal)
curl -s "https://geo.api.gouv.fr/communes?fields=nom,code,centre&format=json" -o communes.json
curl -sL "https://raw.githubusercontent.com/words/an-array-of-french-words/master/index.json" -o fr_words.json
cd solutions/travail/scripts
python3 a53_plateau.py communes.json                  # 84 essais x 11 variantes, résultats par ordre
python3 a53_hasard.py communes.json fr_words.json 300000   # taux de hasard (≈ 10 s)
python3 a53_annot.py                                  # image A53_plateau_releve.png
uv run --with geographiclib python a53_ellipse.py communes.json   # § 8 : communes en C sur la chaîne de 341 km
# § 8.2 : lieux notables en C (wd_rel.json = requête SPARQL Wikidata abbayes/prieurés/monastères/chartreuses/cathédrales de France,
#         communes_pop.json = geo.api.gouv.fr avec population)
uv run --with geographiclib python a53_alternatives.py wd_rel.json communes_pop.json
```

Vérification à la main (ordre de lecture) :
- PATER NOSTER QUI ES IN CAELIS, numérotées 1 à 24 :
  P1 A2 T3 E4 R5 N6 O7 S8 T9 E10 R11 Q12 U13 I14 E15 S16 I17 N18 C19 A20 E21 L22 I23 S24.
- Positions rouges : 2, 11, 13, 19, 20, 22, 23, soit A R U C A L I.
- + V + X = CLAIRVAUX.
