# A62 — Le plateau de l'enluminure 7 : pions bleus, jeton T, dessins et cases vides

Travail du 19 octobre 2026, demandé par la session principale. A53 a décodé le camp rouge : le *Pater* (PATER NOSTER QUI ES IN CAELIS) posé dans l'ordre de lecture, les 7 rouges, le jeton « 5 » (V) et le « 10 » (X) donnent CLAIRVAUX. Restent sans rôle : les 7 pions bleus (P T E R T I E), le jeton bleu T posé hors du plateau, les dessins de 3 bleus et les 10 intersections vides. La question est de savoir s'ils portent un message.

**Sources lues** : `00_SOLUTION_FINALE.md` (énigme 6, § V.3, § V.4), `A53_plateau_moulin.md` et `A53_plateau_releve.png`, `A57_table_winchester_plateau.md`, `A58_nombres_en_lettres.md` § 3.7, `A3_les_C.md`, `A31_audit_FAQ_indices.md` (ligne 03-265 / 04-189), `liste_12_indices_excalibur.md`, `faq_1_a_7_transcription.txt`, la transcription de la FAQ 8 et la photo `Photos/enluminure_07_r4_gauche_moulin_harold_1066.jpg` (recadrages ×3 à ×4 des pions illustrés et des jetons). Les dossiers `exkalibur/` et `exkalibur_astra/` n'ont pas été ouverts.

**Scripts** (dans `travail/scripts/`) :
- `A62_lettres_bleus_vides.py` : anagrammes, autres ordres de pose, autres textes, initiales, Monte-Carlo ;
- `A62_partie_moulin.py` : menaces de moulin et jeu parfait par recherche alpha-bêta ;
- `A62_figure.py` : produit l'image [`A62_plateau_partie.png`](A62_plateau_partie.png).

---

## 0. Résultat

**Aucun message n'est trouvé dans les bleus, le T, les dessins ou les cases vides.** Plus de 6 000 combinaisons ont été essayées (§ 6). Tout ce qui en sort reste au niveau du hasard.

1. **Lettres.** Aucun dieu, lieu ou nom ciblé ne sort au-dessus du hasard.
   - Sur les 42 ordres de pose × 2 graphies, avec 36 combinaisons de lettres (bleus seuls ou avec T, X, V ou S ; bleus illustrés ; bleus nus ; vides), 21 ordres sur 84 donnent un nom de la liste ciblée. Le hasard en donne 18,2.
   - Les cases vides (N O S E Q E S I N S) sont illisibles : elles contiennent le Q mais pas le U, qui est sous un pion rouge.
   - Bernard, Hugues, Payns, Troyes, Temple et Templiers sont impossibles à former : le Pater n'a ni B, ni D, ni H, ni G, ni Y, ni M.
2. **La partie.** La position, lue avec les règles du jeu du moulin, est nette (figure ci-dessous).
   - Aucun moulin n'est formé.
   - Les bleus ont une case, n° 6 (N), qui ferme **deux moulins d'un coup**.
   - Les rouges ont **deux menaces séparées**, aux n° 17 (I) et n° 24 (S).
   - Chaque camp a donc un moulin imparable au coup suivant. C'est banal : 40 % des positions tirées au hasard sont dans ce cas.
   - Avec un jeu parfait (9 demi-coups), la partie est **égale** si les jetons T et 5 sont des pions encore en main. S'ils sont des pions déjà pris (phase de déplacement), **les bleus gagnent de force s'ils ont le trait**. Ils jouent n° 14 → n° 6, puis font basculer un pion entre les n° 5 et n° 2, ce qui ferme à chaque coup un moulin, alternativement P-A-T et E-R-N.
   - L'auteur a toutefois dit qu'il suffit d'observer la partie (FAQ03-332). Cette lecture n'est donc pas une piste prouvée.
3. **Le jeton T.** Je n'ai trouvé aucun rôle démontrable. La seule lecture qui lui donne un sens est **TRIPETTE**, déjà relevée par A53 : bleus + T = TRIPETTE, et « ne pas valoir tripette » veut dire « ne rien valoir ». Ce serait un clin d'œil de l'auteur sur le camp bleu, une hypothèse impossible à prouver. Avec 7 ou 8 lettres tirées du Pater, on forme un mot français une fois sur trois.
4. **Les dessins.** On voit un oiseau, une épée pointe en bas et un personnage debout. Plusieurs identifications restent possibles (§ 4), mais aucune ne se vérifie par les lettres :
   - P T E R T I E ne sont les initiales d'aucune liste de 7 dieux, planètes ou jours (0 à 2 lettres communes) ;
   - seule une liste gauloise que j'ai composée moi-même, après coup, en partage 4.
5. **Une remarque qui touche `00`.** La FAQ04-189 répond « Oui » à deux questions posées ensemble : « le jeu donne-t-il des anagrammes exacts ? » et « reste-t-il des lettres de côté ? ». `00` en tire « sans lettre de reste, comme l'annonce l'auteur ». C'est trop affirmer : ce « Oui » peut tout aussi bien dire qu'il reste des lettres de côté (les bleus, les vides), ce qui correspond exactement à la situation observée.

**Conclusion.** Après A53, A57, A58 et ce rapport, l'hypothèse la plus économique est celle-ci : les bleus et les vides sont le « reste » du Pater, ce qui permet au camp rouge d'être lisible. Le plateau « sert une seule fois » (FAQ 8), et il a servi pour CLAIRVAUX. Le T et la FAQ03-265 (« à quoi ou à qui chacun correspond… très utile ») restent un point ouvert, mineur.

![La position lue comme une partie](A62_plateau_partie.png)

---

## 1. Ce que disent l'auteur et le relevé

| Source | Contenu | Conséquence |
|---|---|---|
| Énigme 6 | « Observe la partie, preux contre dieux. Commencera le Père, et finiront les cieux. » | Deux camps ; un texte qui va de *Pater* à *caelis* |
| FAQ03-332 | « On vous demande simplement d'observer la partie » | Pas de coups à jouer |
| FAQ03-264 | Faut-il apprendre les règles ? « Je ne peux pas répondre » | Les règles ne sont ni exigées ni exclues |
| FAQ03-326 | « Vous partiez du principe que c'est le jeu du moulin » | L'auteur ne confirme pas qu'il s'agisse du jeu du moulin ; FAQ06-217 : « n'est donc pas forcément un jeu » |
| FAQ03-257 | Les deux couleurs « auraient pu être d'autres couleurs » | Une couleur n'a pas de sens propre : rouge ≠ Mars, bleu ≠ Jupiter |
| FAQ03-265 | Pions bleus non illustrés : trouver « à quoi ou à qui chacun correspond » ? « ça pourrait vous être très utile » | Seule réponse qui pousse vers les bleus |
| FAQ03-354 | Le T bleu et le jeton rouge ne pouvaient pas porter une autre lettre | Le jeton rouge est expliqué (V, CLAIRVAUX) ; le T ne l'est pas |
| FAQ03-233 | Le T du jeton est-il le dernier T de *Rex interfectus est* ? « Ce n'est pas relié » | Le T ne vient pas de l'inscription de l'arbre |
| FAQ03-085 | Le moulin donne-t-il un seul C ou les quatre ? Sans réponse | A53 : il en donne un |
| FAQ04-189 | « Reste-t-il des lettres de côté ? » « Oui. L'anagramme vous permet de correctement identifier le lieu… Pas forcément que le lieu » | « Oui » ambigu (§ 0, point 5) ; « pas que le lieu » = saint Bernard (A53) |
| FAQ 8 | Le jeu de l'enluminure 7 sera utile « une seule fois » | Il a servi pour CLAIRVAUX |
| FAQ 8 | « Certains éléments du jeu ont une double lecture » | Ouvre la porte à une seconde lecture, sans la désigner |

**Relevé** (repris d'A53 et revu sur la photo), numéros dans l'ordre de lecture :
- **Bleus** : n° 1 P (oiseau), 3 T (épée), 4 E (personnage debout), 5 R, 9 T, 14 I, 21 E.
- **Vides** : n° 6 N, 7 O, 8 S, 10 E, 12 Q, 15 E, 16 S, 17 I, 18 N, 24 S.
- **Position des jetons** : le jeton T est posé sur le tabouret de l'ange, juste au-dessus du coin n° 24 (vide, S). Le jeton 5 est au-dessus de l'auréole de l'ange, près du n° 15 (vide, E). Ces deux voisinages relèvent de la composition de l'image ; je n'en tire rien.

---

## 2. Les lettres

### 2.1 Dans l'ordre de lecture (T1, 36 combinaisons)

Les lettres sont comparées à cinq lexiques :
- une liste ciblée de 445 noms : dieux romains, grecs, gaulois, nordiques et égyptiens ; planètes et jours en français, en latin et en anglais ; Templiers, Bernard, Hugues, Payns, Troyes ; saint Pierre et l'Église ; lieux de la chasse ; personnages arthuriens ;
- un lexique latin de 267 formes, fait à la main ;
- les communes françaises ;
- les mots français ;
- les mots anglais.

| Groupe | Lettres | Ce qui sort |
|---|---|---|
| Bleus | E E I P R T T | latin REPETIT ; en deux mots latins, PETRI + ET, PETIT + RE ; anglais PETTIER |
| Bleus + T | E E I P R T T T | **TRIPETTE** ; en latin, PETIT + TER (« il demande trois fois ») |
| Bleus + S (le 5 lu S) | E E I P R S T T | PÉTRÎTES ; en latin, PETRI + EST |
| Bleus illustrés + S | E P S T | SEPT (dans la liste ciblée : « planètes et jours ») |
| Bleus nus (± T, X, V, S) | E I R T… | RITE, TIRE, TITRE, TRISTE, VITRÉ (commune), TREIX (commune)… |
| Vides (± T, X, V, S) | E E I N N O Q S S S | **rien** : un Q sans U |

**Lecture.**
- Ces résultats n'ont aucune valeur. Le lexique latin a été écrit **après** avoir vu les lettres : *repetit*, *petit* et *ter* y figurent pour cette raison. Il sert à montrer qu'on trouve toujours quelque chose, pas à prouver quoi que ce soit.
- SEPT (les 3 bleus illustrés plus le 5 lu S) est joli : 7 bleus, 7 planètes. Mais il exige de lire le jeton rouge comme un S, alors que CLAIRVAUX exige un V. Et il tombe à la fréquence du bruit (§ 2.2).

### 2.2 Les 84 ordres de pose (T2) et le bruit

Sur 84 ordres × 4 groupes × 9 ajouts (aucun, T, X, TX, V, S, TV, TS, TVX), **21 ordres** donnent au moins un nom de la liste ciblée :
- ARES et EROS (bleus nus) ;
- SET (bleus illustrés) ;
- VENUS, VESTA, VALI (avec le V) ;
- TOUR, TOURS, SENS, ISEUT, SEPT.

Le Monte-Carlo (20 000 affectations aléatoires des 24 lettres) donne **21,7 % par ordre**, soit **18,2 ordres attendus sur 84**. Le résultat observé est exactement celui du hasard.

### 2.3 Autres textes de 24 lettres (T3)

- ***Notre Père qui êtes aux cieux*** a lui aussi 24 lettres. En ordre de lecture, il donne : rouges O U E X C E U, bleus N T R E E T I, vides P E R Q I E S A U X. Aucun nom.
- **Toutes les fenêtres de 24 lettres du Pater latin complet** (224 fenêtres), dont la fin *… sed libera nos a malo amen* qui rejoint le titre de l'énigme et le « Amen » du toit :
  - en dehors de CLAIRVAUX (fenêtre 1), seules deux fenêtres donnent un nom : SANCTUS (bleus, fenêtre 16-39) et VULCANUS (rouges + V, fenêtre 61-84) ;
  - le hasard en attend 2,0 (0,9 % par texte) ;
  - les fenêtres de la fin ne donnent rien.

Le titre et le « Amen » ne fournissent donc pas de second texte pour les bleus. Ils encadrent la prière, et le plateau en porte le premier verset (A53).

### 2.4 Bernard, Hugues, Payns, les Templiers (« et pas que »)

Les lettres du plateau sont A2 C1 E4 I3 L1 N2 O1 P1 Q1 R2 S3 T2 U1, plus T, V et X hors plateau. Avec elles :
- BERNARD, HUGUES, PAYNS (ou PAYENS), TROYES, TEMPLE, TEMPLIER, MILITES, SALOMON, CITEAUX et CLUNY sont **impossibles** ;
- la seule trace de saint Bernard est CLAIRVAUX lui-même.

Le « pas forcément que le lieu » de la FAQ04-189 se lit donc par l'histoire : Bernard, Cîteaux, la règle des Templiers (A53 § 5). Il ne se lit pas par les lettres restantes. Le lien avec l'énigme 8 (Hugues de Payns, premier maître du Temple) reste thématique, sans aucune lettre commune.

### 2.5 Une structure, sans valeur de preuve (T4)

Dans l'ordre de lecture, les couleurs se répartissent ainsi sur les mots du Pater :
- PATER (n° 1-5) : B R B B B, soit 4 bleus et 1 rouge ;
- NOSTER (n° 6-11) : surtout des vides ;
- QUI ES IN (n° 12-18) : 6 vides sur 7 ;
- CAELIS (n° 19-24) : 4 rouges, 1 bleu et 1 vide.

On pourrait y lire « Commencera le Père (les dieux, en haut), et finiront les cieux (les preux, en bas) ».

**Hasard.**
- Une fois les rouges fixés, la probabilité que les 4 lettres non rouges de PATER soient toutes bleues est de C(13,3)/C(17,7) = **1,5 %**.
- Mais ce motif a été remarqué après coup. Si l'on accepte n'importe quel mot du Pater d'au moins 3 cases non rouges qui serait tout bleu ou tout vide, la probabilité monte à **14 %**.

C'est une description du dessin. Elle ne livre aucun message.

---

## 3. La partie (« observe la partie »)

### 3.1 Ce qu'on voit sans jouer

Les 16 lignes du plateau ont été examinées (script `A62_partie_moulin.py`) :
- **aucun moulin n'est formé** ;
- **les bleus** ont la case **n° 6 (N)**, qui ferme à la fois E-R-N (côté haut du carré médian) et N-I-E (côté droit du carré médian) : c'est un **double moulin** ;
- **les rouges** ont **n° 24 (S)**, qui ferme L-I-S (côté bas du carré extérieur), et **n° 17 (I)**, qui ferme I-A-I (rayon du bas) : deux menaces que l'adversaire ne peut pas parer toutes les deux ;
- chaque camp tient donc un moulin imparable au coup suivant.

**Hasard.** Sur 100 000 positions aléatoires (7 rouges, 7 bleus, 10 vides), 55,5 % n'ont aucun moulin formé. Parmi celles-ci :
- 40 % donnent un moulin imparable aux deux camps ;
- le motif exact observé (un double moulin d'un côté, deux menaces simples de l'autre) apparaît dans 1,2 % des cas.

Ce dernier motif n'a été remarqué qu'après coup.

**Les lettres des cases clés** sont N, I et S (« SIN », « NIS »). Les lettres des moulins menacés sont E R N, N I E, L I S et I A I. Rien d'utile, sinon que L-I-S donne « lis » (le lys), une coïncidence parmi des dizaines de triplets possibles.

### 3.2 Jeu parfait

Méthode : recherche alpha-bêta à 9 demi-coups, avec les règles classiques (prendre un pion hors moulin, perdre à 2 pions ou si l'on est bloqué), avec ou sans « vol » à 3 pions. Une profondeur de 7 demi-coups donne les mêmes conclusions, aux effets d'horizon près.

| Hypothèse sur les jetons T et 5 | Trait aux rouges (preux) | Trait aux bleus (dieux) |
|---|---|---|
| 2 pions en main chacun (jeu à neuf, aucune prise) | + 1 pion pour les rouges | + 1 pion pour les bleus |
| 1 pion en main chacun (le jeton est ce pion) | égal | égal |
| 0 en main (les jetons sont des pions pris ; phase de déplacement) | + 1 pion pour les bleus | **gain forcé des bleus** (sans vol) ; + 4 pions avec vol |

**Ligne gagnante des bleus** :
1. n° 14 (I) → n° 6 (N) ferme E-R-N ; les bleus prennent le rouge du n° 2 (A).
2. Le bleu du n° 5 monte au n° 2 et ferme P-A-T (côté haut du carré extérieur, entre les deux pions illustrés, l'oiseau et l'épée).
3. Il redescend au n° 5 et ferme E-R-N, puis recommence. C'est un moulin à bascule : chaque coup prend un rouge, jusqu'à ce que les rouges tombent à 2 pions en 9 demi-coups.

**Lecture.**
- C'est le seul résultat « de partie » non trivial : si l'on compte les jetons comme des pions pris et que les bleus ont le trait, **les dieux gagnent**, et ils le font en occupant P-A-T-E-R-N.
- Mais trois raisons empêchent d'en faire une piste :
  1. l'auteur demande seulement d'observer (FAQ03-332) ;
  2. il refuse de confirmer que c'est le jeu du moulin (FAQ03-326, 06-217) ;
  3. le résultat dépend de deux choix arbitraires : le trait, et le statut des jetons.
- Aucun lieu ni aucune lettre nouvelle n'en sort.

**Confiance que la partie, jouée, porte un indice : < 5 %.**

---

## 4. Les dessins des bleus et les « dieux »

**Ce qu'on voit au zoom ×4** (contraste renforcé) :
- n° 1 : un **oiseau** aux ailes déployées, tête et bec en haut, une aile en éventail à droite. Rapace probable ; impossible de trancher entre aigle et corbeau ;
- n° 3 : une **épée pointe en bas**, avec garde et pommeau rond. Le pommeau, à deux points, pourrait être un visage ;
- n° 4 : un **personnage debout** en tunique, avec peut-être une aile ou un manteau derrière l'épaule, et un objet tenu à hauteur de taille.

**Identifications possibles (aucune démontrable)** :

| Hypothèse | Oiseau | Épée | Personnage | Ce qu'elle donne pour les 4 bleus nus | Vérifiable ? |
|---|---|---|---|---|---|
| Planètes, ordre chaldéen depuis Jupiter (A53 § 8.2) | Jupiter (l'aigle) | Mars | Soleil (Apollon) | Vénus, Mercure, Lune, Saturne | Non : initiales 0/7 en français, 1/7 en latin |
| Dieux des jours anglais | — | Tiw / Tyr (le T du n° 3) | — | Woden, Thor (T), Frigg, Saturne | 2/7 : bruit |
| Triade gauloise de Lucain (Teutatès, Ésus, Taranis) | — | Teutatès (T) | Ésus (E) | Taranis (T au n° 9) | 4/7 avec une liste que j'ai complétée moi-même ; pour une triade prise au hasard, 1,2 % que ses 3 initiales soient parmi les bleus, environ 10 % sur une dizaine de triades connues ; aucun lien avec la chasse |
| Tétramorphe et apôtres | Jean (l'aigle) | Paul (l'épée) | Matthieu (l'homme ailé ?) | Marc, Luc… | Lettres sans rapport (P, T, E) ; « dieux » ne convient pas |
| « Le Père » = Jupiter (*Iu-pater*, *Diespiter*) | l'aigle sur le P de *Pater* | — | — | — | C'est la seule correspondance entre un dessin et une lettre. Elle est jolie, mais compte pour un seul cas sur 3 dessins |

**Conclusion.** « Dieux » suffit à expliquer les dessins : ils montrent que le camp bleu est celui des dieux. Je n'ai trouvé aucune identification qui produise une lettre, un nom ou un lieu. La FAQ03-265 reste sans application démontrée : dans le mécanisme d'A53, chaque pion « correspond » à une lettre du Pater, et cela suffit à rendre la réponse de l'auteur exacte.

**Une curiosité sur les chiffres hébreux (non testée).** Le toit porte de l'hébreu (אמן). En chiffres hébreux, 10 = י (yod) et 5 = ה (hé), ce qui forme יה, *Yah*, abréviation du nom divin. Ce serait une « double lecture » (FAQ 8) des deux nombres déjà utilisés en chiffres romains pour CLAIRVAUX. Elle ne concerne pas les bleus et ne mène à aucun lieu. Je ne la retiens pas.

---

## 5. Le jeton bleu T

| Lecture | Pour | Contre |
|---|---|---|
| Pion bleu en main, dont la lettre n'a pas de rôle | Il fait pendant au jeton rouge | La FAQ03-354 dit qu'on ne pouvait pas mettre une autre lettre |
| Bleus + T = **TRIPETTE** (« ne pas valoir tripette ») : clin d'œil sur le camp bleu, qui ne vaut rien | Seule lecture qui rende le T nécessaire ; l'auteur aime les anagrammes et les jeux de mots (FAQ 8) | 6 lettres sur 26 donnent un mot français avec les bleus (A53) ; le sens « sans valeur » n'est pas mesurable |
| Bleus + T = PETIT TER (latin, « il demande trois fois ») | Écho à « tombée par trois fois » (E12, A56) | Lexique latin fait à la main, après coup : aucune valeur |
| Tau ou Tav : la croix en T, ou la dernière lettre hébraïque, « finiront » | Thème chrétien ; hébreu sur le toit | Aucun calcul ; ne donne rien |
| Un des T d'*interfectus est* | — | Exclu par l'auteur (FAQ03-233) |
| Jeton posé près du n° 24 : bleu qui bloque le moulin rouge L-I-S | Position du dessin | Composition de l'image ; à la FAQ03-332, l'auteur dit seulement d'observer |

**Verdict** : point ouvert, mineur. TRIPETTE est la moins mauvaise lecture (20 %), sans preuve possible.

---

## 6. Combien d'essais, et le hasard

| Test | Nombre d'essais | Résultats | Attendu par hasard |
|---|---|---|---|
| T1 : ordre de lecture, 4 groupes × 9 ajouts, 5 lexiques + paires de mots latins | 36 combinaisons × 5 lexiques | des mots courants (TRIPETTE, RITE, TITRE…) ; aucun nom ciblé en dehors de SEPT | un mot français pour 1 tirage sur 3 environ |
| T2 : 84 ordres × 36 combinaisons, liste ciblée | 3 024 | 21 ordres avec un nom | 18,2 |
| T3 : 225 textes (dont 224 fenêtres du Pater), 14 combinaisons chacun | 3 150 | 3, dont CLAIRVAUX (fenêtre 1) | 2,0 hors CLAIRVAUX |
| T4 : mots du Pater par couleur | 1 motif remarqué | PATER bleu | 1,5 % exact, 14 % une fois le choix après coup compté |
| T5 : initiales de 9 listes de dieux | 9 | au mieux 4/7, avec une liste ajustée | bruit |
| Partie : 3 hypothèses sur les jetons × 2 traits × 2 règles de vol | 12 | 1 gain forcé (bleus) | position du type « moulin imparable des deux côtés » : 40 % |

Aucun résultat ne dépasse le hasard une fois le nombre d'essais compté. C'est la même conclusion qu'A53 § 4, A57 et A58 § 3.7, obtenue cette fois avec plus de lexiques, d'autres textes et la lecture de la partie.

---

## 7. Points ouverts

1. **La FAQ03-265.** Que l'auteur juge « très utile » de savoir à quoi correspondent les bleus non illustrés reste sans application concrète. La lecture d'A53 (chaque pion correspond à une lettre) suffit à rendre sa réponse exacte, mais elle n'explique pas pourquoi il insiste.
2. **Le T bleu** (FAQ03-354). Aucune lecture démontrable.
3. **Antériorité.** Je n'ai fait aucune recherche web pour savoir si la communauté a déjà proposé une lecture des bleus.

---

## 8. Ce qu'il faudrait changer dans `00_SOLUTION_FINALE.md` (non modifié ici)

1. **Énigme 6, liste « Clairvaux, par le plateau de jeu »**, troisième puce : remplacer « On obtient l'anagramme exacte de CLAIRVAUX, sans lettre de reste, comme l'annonce l'auteur (« l'anagramme vous permet de correctement identifier le lieu », FAQ04-189) » par :

   > « On obtient l'anagramme exacte de CLAIRVAUX, sans lettre de reste. L'auteur confirme que l'anagramme “permet de correctement identifier le lieu” (FAQ04-189) ; son “Oui” répondait aussi à “reste-t-il des lettres de côté ?”, ce que sont les bleus et les vides. »

2. **Énigme 6, légende de l'image du plateau** : remplacer « leur rôle n'est pas éclairci » par :

   > « Ils ne donnent rien au-dessus du hasard, ni dieu, ni lieu, ni nom (plus de 6 000 combinaisons ; rapport A62) : ce sont les lettres de côté du Pater. Lue comme une partie, la position donne à chaque camp un moulin imparable, sans indice à en tirer. »

3. **§ V.3**, ajouter une puce :

   > « Le jeton bleu T (FAQ03-354) et les trois pions bleus illustrés (oiseau, épée, personnage, FAQ03-265) : aucun rôle démontré. La seule lecture qui donne un sens au T est un jeu de mots, bleus + T = TRIPETTE, “sans valeur” (A53, A62). »

4. **§ V.4, point 4**, fin : remplacer « Les pions bleus, le jeton T et les 10 cases vides restent inexpliqués » par :

   > « Les pions bleus, le jeton T et les 10 cases vides ne codent rien de ce qui a été testé : dieux, planètes, jours, Templiers, autres textes du Pater, partie jouée (A62). »

5. **Confiance** : aucun changement. Clairvaux reste à 98 % et la chaîne des 4 C à 95 %. Ce rapport ne renforce ni n'affaiblit CLAIRVAUX : les bleus et les vides n'apportent aucun message concurrent.
6. **Hors de `00`** : dans `A31_audit_FAQ_indices.md`, ligne 03-265 / 04-189, compléter le statut par « bleus, vides et dessins testés sans résultat (A62) ; T bleu non expliqué ».

---

## Annexe — reproduction

```bash
cd solutions/travail/scripts
# fr_words.json et communes.json : mêmes fichiers qu'A53 (dépôt words/an-array-of-french-words ; geo.api.gouv.fr)
python3 A62_lettres_bleus_vides.py fr_words.json communes.json 20000   # T1 à T5 et Monte-Carlo (environ 3 s)
python3 A62_partie_moulin.py 9      # menaces et jeu parfait, 12 cas (environ 4 min ; profondeur 7 : 14 s)
python3 A62_figure.py               # A62_plateau_partie.png
```
