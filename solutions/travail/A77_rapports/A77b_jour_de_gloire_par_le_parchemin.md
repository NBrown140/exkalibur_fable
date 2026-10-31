# A77b — Le jour de gloire tiré du parchemin, sans candidat

31 octobre 2026. Deux temps imposés : d'abord les règles et les dates tirées du seul parchemin, ensuite la comparaison avec des vies réelles. Script : `solutions/travail/scripts/a77b_jour_de_gloire.py` (`python3 -I … 1` puis `… 2`). Calendrier julien pour toutes les dates (la France passe au grégorien en décembre 1582). Aucun fichier existant modifié. Rien lu dans `../exkalibur` ni `../exkalibur_astra`. Aucune recherche sur la chasse elle-même ; le web n'a servi qu'à vérifier des dates historiques.

## Résultats en bref

1. **Le parchemin donne trois morceaux de date, pas une date entière.** Le **jour du mois : le 30** (le prix de la trahison), le plus net. Une **époque** : l'écriture vers 1537-1542 (mille ans après Camlann), la gloire après ; fenêtre retenue 1522-1560. Une **couleur, l'argent**, dont le sens calendaire reste ambigu : lundi (planète du jour) ou signe de la Lune (code des lettrines).
2. **Dates candidates écrites avant toute comparaison.** « Un 30, entre 1522 et 1560 » : 429 dates. Classement des mois : **juin** (argent → Lune → Cancer, et le 30 est le dernier jour de juin), puis **novembre** (texte 9 = Sagittaire) et **septembre** (texte n° 9), puis **avril** (seulement « le 30 est un dernier jour »). Si l'argent désigne un jour : un **lundi**. Exemples : 30 juin 1533, 1539, 1544, 1550 ; 30 novembre 1534, 1545 (tous des lundis). Au total 23 règles élémentaires essayées.
3. **Comparaison.** Sur 9 faits d'armes datés de Bayard, **un seul tombe un 30 : sa mort, le samedi 30 avril 1524.** Il remplit « le 30 », l'époque et « dernier jour du mois ». Il **échoue aux deux règles de la couleur** : ce n'est pas un lundi, et le Soleil est dans le Taureau (Vénus, sinople), pas dans un signe d'argent. Les trois contrôles (La Valette, Thomas More, La Palice et La Trémoille) ne tombent pas un 30.
4. **Taux de hasard.** Une vie de 9 faits datés tirés au hasard contient au moins un 30 dans **29 %** des cas, un 30 d'avril, juin, septembre ou novembre dans **11 %**. Si l'on fixe d'avance « la gloire est le jour de la mort », le hasard tombe à **3 %**. Aucune date comparée ne remplit « le 30 + l'argent ».
5. **Les fêtes ne comptent pas.** Bayard touche aussi Pâques (Ravenne, 11 avril 1512) et l'Exaltation de la Croix (Marignan, 14 septembre 1515). Trois règles rares à la fois : 1 % des vies au hasard. Mais j'ai écrit ces règles en connaissant ces deux dates. Le test n'est donc pas aveugle sur ce point. Les contrôles tombent aussi sur des fêtes absentes de la liste (Nativité de la Vierge, saint Matthias).
6. **Verdict.** Le parchemin désigne « un 30 » ; il ne désigne ni le mois ni l'année. Le 30 avril 1524 est **compatible**, pas **désigné**. Le gain pour Bayard est modeste : rapport de vraisemblance d'environ 3,5 (n'importe lequel de ses faits) à 33 (jour de la mort fixé d'avance). Point faible : si la couleur doit se lire comme un jour de semaine, le 30 avril 1524 ne convient pas.

## 1. Ce que dit l'auteur (FAQ relues avec la question entière)

| Fait | Source |
|---|---|
| Le parchemin donne des informations précises sur le jour de gloire avant d'identifier le narrateur | FAQ08-L391-392 |
| Gloire : une date jour, mois, année ; « un jour important » ; reliée à un événement à cette date exacte | FAQ07-163, 07-206, 04-101 |
| Gloire dans la biographie du narrateur ; c'est un indice pour l'identifier | FAQ06-048 |
| Gloire postérieure à la rédaction ; le narrateur écrit en partie parce que « son temps est compté » | FAQ06-040, 06-129 |
| Une « dernière longue bataille » ; il a « donné sa vie pour sa cause » ; pas « malgré lui » ; « à sa mort ? » : pas de réponse | FAQ06-087, 06-128, L310-311, L665-667 |
| Gloire de la même couleur que la honte ; prix de la trahison : valeur numérique et couleur métallique ; prix et couleur : même trahison | FAQ05-129, 07-022, 05-033 |
| Identifier le traître sert à se souvenir du prix et de sa couleur ; « utiles pour toute la chasse » | FAQ03-023, 05-168 |
| La phrase « millénaire… prix… couleur » permet-elle de trouver une date ? « Excellente question », sans réponse | FAQ05-030 |
| Millénaire : mille ans écoulés ; « pas à une vache près » ; 900 ans, « vous vous éloignez » ; « aide temporelle » ; indice clé pour le narrateur | FAQ03-006, 04-107, 07-060, 06-194, 06-024 |
| Honte ≠ gloire ; honte réelle, non vécue par le narrateur ; pas utile « à la minute près » | FAQ06-224, L131, L747, 06-095, L865 |
| Plusieurs sens de lecture ; double ou triple lecture des événements | L586-587, FAQ07-044 |
| Ni le ciel (« se tourner vers le ciel »), ni la carte, ni ses vagues n'aident pour la gloire ; connaître le narrateur n'aide pas à lire le ciel de l'enl. 9 | FAQ06-115, L357, 07-015, 07-145 |
| « Qui dit dernier jour dit aussi premier jour » (à propos du « jour dernier » d'E12) | FAQ07-107 |
| Couleurs : signification « communément admise », codes secrets depuis le Moyen Âge ; « le jeu des couleurs est assez important » | FAQ02-088, 07-273 |

## 2. Étape 1 — sans candidat

### 2.1 Ce que le parchemin offre pour une date

- **« le prix de la trahison »** (texte 9) : trente pièces d'argent (Mt 26,15). Seul nombre de la phrase. Couleur métallique : l'argent.
- **« Un millénaire a passé »** depuis le coup mortel du roi. Camlann : 537 (Annales Cambriae) ou 542 (Geoffroy). Écriture vers 1537-1542. La lecture « roi = Christ » donnerait 1033 ; elle est exclue, le narrateur pouvant faire imprimer (FAQ06-241, après 1450).
- **Les codes de couleur du parchemin** (relevés du projet, faits) : table héraldique planète / couleur / jour (argent = Lune = lundi ; or = Soleil = dimanche) ; lettrines colorées selon la planète maîtresse du signe du texte (argent pour les textes 3, 4, 6 : Gémeaux, Cancer, Vierge).
- **Le zodiaque des enluminures** : le texte 9 est le Sagittaire (archer et Jupiter de l'enl. 8). La nappe de l'enl. 5 reprend un calendrier signes / mois (vitrail de Chartres selon le projet) : Cancer ↔ juin, Sagittaire ↔ novembre.
- **Le ciel de l'enl. 9** : croissant de lune pâle à droite du tronc, en forme de C sur mon recadrage (lecture incertaine). L'auteur le rattache à la fin du jeu, pas à la gloire.
- **« Le jour dernier » / « premier jour »** : dernier jour du mois, du Christ (25 mars, aussi premier jour de l'an), des Poissons (équinoxe), de la semaine.
- **Lectures chrétiennes** de « transformer ce jour de honte en jour de gloire » : Vendredi saint → Pâques ; « ce qui jadis fut meurtri rayonnera d'un trait glorieux » (préambule ; = la honte, FAQ06-168) → la Croix glorifiée ; « je monterai haut dans le ciel » → Ascension.

### 2.2 Les 23 règles essayées (taux de base : part des jours 1480-1570)

| Code | Règle | Composante | Base |
|---|---|---|---|
| D1 | prix = 30 → le 30 du mois | jour | 3,0 % |
| D2 | 30 → 30e jour de l'an (30 janvier) | jour | 0,3 % |
| W1 | argent → Lune → lundi | semaine | 14 % |
| W2 | si la couleur est l'or → dimanche (« premier jour ») | semaine | 14 % |
| W3 | honte = Vendredi saint, « même couleur » = même jour → vendredi | semaine | 14 % |
| W4 | Jupiter de l'enl. 8 ; Jeudi saint → jeudi | semaine | 14 % |
| M1 | texte n° 9 → septembre | mois | 8 % |
| M2 | texte 9 = Sagittaire → novembre | mois | 8 % |
| M3 | argent → Lune → Cancer → juin | mois | 8 % |
| M4 | lettrines d'argent (3, 4, 6) → mai, juin, août | mois | 25 % |
| M5 | le 30 est un dernier jour → avril, juin, septembre, novembre | mois | 33 % |
| S1 | Soleil dans le Sagittaire | signe | 8 % |
| S2 | Soleil dans le Cancer (Lune, argent) | signe | 9 % |
| F1 | honte = Vendredi saint → gloire = Pâques | fête | 0,3 % |
| F2 | la gloire tombe un Vendredi saint | fête | 0,3 % |
| F3 | 25 mars (dernier jour du Christ, premier jour de l'an) | fête | 0,3 % |
| F4 | Croix glorifiée : Exaltation, 14 septembre | fête | 0,3 % |
| F5 | Invention de la Croix, 3 mai | fête | 0,3 % |
| F6 | « je monterai haut dans le ciel » → Ascension | fête | 0,3 % |
| F7 | fin des Poissons / début du Bélier (équinoxe ± 1 j) | fête | 0,6 % |
| L1 | croissant de lune (montant ou descendant) | lune | 37 % |
| Y1 | millénaire ± 15 ans, gloire après l'écriture : 1522-1560 | année | — |
| Y2 | millénaire ± 60 ans : 1477-1602 | année | — |

Règles fortes (tirées mot à mot de la phrase du prix et de sa couleur) : D1, Y1, puis W1 ou M3 pour l'argent, et M5. Les fêtes F1 à F7 sont des lectures possibles, non demandées par le texte.

### 2.3 Dates candidates sorties de l'étape 1 (fenêtre 1522-1560)

| Composite | Règles | Nombre | Lundis (si l'argent est un jour) |
|---|---|---|---|
| un 30 et un lundi | D1 + W1 | 62 | tous |
| **30 juin** | D1 + M3 + M5 (+ S2) | 39 | 1522, 1533, 1539, 1544, 1550 |
| **30 novembre** | D1 + M2 + M5 (+ S1) | 39 | 1523, 1528, 1534, 1545, 1551, 1556 |
| **30 septembre** | D1 + M1 + M5 | 39 | 1527, 1532, 1538, 1549, 1555, 1560 |
| 30 avril | D1 + M5 seulement | 39 | 1526, 1537, 1543, 1548, 1554 |

Le Soleil est dans le Cancer le 30 juin et dans le Sagittaire le 30 novembre, au calendrier julien comme au grégorien. Aucune règle ne fixe l'année à l'unité : le millénaire donne une époque, pas un millésime.

## 3. Étape 2 — comparaison

### 3.1 Dates vérifiées

| Fait | Date retenue | Vérification |
|---|---|---|
| Fornoue | 6 juillet 1495 | Wikipédia fr, « Pierre Terrail de Bayard » |
| Garigliano | 29 décembre 1503 (bataille) ; le pont tenu par Bayard n'est pas daté | Wikipédia fr, « Bataille du Garigliano (1503) » |
| Agnadel | 14 mai 1509 | Wikipédia fr (Bayard) |
| Brescia | 19 février 1512 (nuit du 18 au 19 ; Bayard blessé le 19) | estampe du Louvre, Vikidia |
| Ravenne | 11 avril 1512 (dimanche de Pâques, comput julien vérifié) | Wikipédia fr (Bayard) |
| Marignan | 13-14 septembre 1515 ; adoubement du roi le 15 selon Wikipédia fr | Wikipédia fr (Bayard) |
| Mézières | levée fin septembre 1521, 26 ou 27 selon la tradition locale ; **non confirmé** (Wikipédia ne date pas la levée ; l'armée royale arrive le 26) | testés tous deux |
| Mort de Bayard | 30 avril 1524, Romagnano Sesia ou Rovasenda | Wikipédia fr (Bayard) |
| La Valette | 8 septembre 1565 (levée du siège de Malte ; une source dit le 11) | Wikipédia en, « Great Siege of Malta » |
| Thomas More | 6 juillet 1535 (exécution) | Wikipédia en ; Anne Boleyn Files |
| La Palice, La Trémoille | 24 février 1525 (Pavie) | historyofwar.org ; Wikipédia en (La Palice) |

### 3.2 Résultat date par date

| Fait | Jour | Soleil | Lune (âge) | Règles remplies |
|---|---|---|---|---|
| Fornoue 06/07/1495 | lundi | Cancer | 13,8 j | W1, S2, Y2 |
| Garigliano 29/12/1503 | vendredi | Capricorne | 11,1 j | W3, Y2 |
| Agnadel 14/05/1509 | lundi | Gémeaux | 25,0 j | W1, M4, L1, Y2 |
| Brescia 19/02/1512 | jeudi | Poissons | 2,5 j | W4, L1, Y2 |
| Ravenne 11/04/1512 | dimanche | Taureau | 24,9 j | W2, M5, **F1 (Pâques)**, L1, Y2 |
| Marignan 13/09/1515 | jeudi | Vierge | 5,1 j | W4, M1, M5, L1, Y2 |
| Marignan 14/09/1515 | vendredi | Balance | 6,1 j | W3, M1, M5, **F4 (Exaltation)**, L1, Y2 |
| Adoubement 15/09/1515 | samedi | Balance | 7,1 j | M1, M5, L1, Y2 |
| Mézières 26/09/1521 | jeudi | Balance | 24,9 j | W4, M1, M5, L1, Y2 |
| Mézières 27/09/1521 | vendredi | Balance | 25,9 j | W3, M1, M5, L1, Y2 |
| **Mort 30/04/1524** | **samedi** | **Taureau** | 26,9 j | **D1**, M5, L1, **Y1**, Y2 |
| La Valette 08/09/1565 | samedi | Vierge | 13,2 j | M1, M5, Y2 |
| More 06/07/1535 | mardi | Cancer | 6,1 j | S2, L1, Y1, Y2 |
| Pavie 24/02/1525 | vendredi | Poissons | 2,0 j | W3, L1, Y1, Y2 |

Lecture :

- **Le 30.** Seule la mort de Bayard le remplit, sur 14 jours testés.
- **L'argent.** Aucune date ne remplit « le 30 + lundi » ni « 30 juin ». Fornoue est la seule date « d'argent » par les deux codes (lundi, Soleil dans le Cancer), mais elle est de 1495, quarante ans avant l'époque du millénaire, et ce n'est pas un 30. Thomas More est « d'argent » par le signe seulement.
- **L'époque.** Y1 ne retient que la mort de Bayard (1524, au bord), More (1535) et Pavie (1525). Mézières (1521) est juste dehors. La Valette (1565) n'y est pas.
- **Les règles faibles** (jour de semaine, mois, lune) touchent tout le monde : Bayard en remplit 14 sur 23 avec ses 9 faits, chaque contrôle 3 ou 4 avec un seul.

## 4. Le taux de hasard

Calculs du script, jours tirés au hasard entre 1490 et 1530 ; une vie de 9 faits dont 2 sur deux jours, comme la liste de Bayard ; 20 000 tirages.

| Question | Hasard |
|---|---|
| Un fait isolé tombe un 30 | 3,0 % |
| Une vie de 3 faits en a au moins un le 30 | 8,8 % |
| Une vie de 9 faits en a au moins un le 30 | 28,6 % |
| … un 30 d'avril, juin, septembre ou novembre | 11,2 % |
| … au moins 3 règles rares (moins de 5 %) parmi D1, D2, F1-F7 | 1,0 % |
| Nombre attendu de vies qui « collent » sur le 30 parmi les quatre comparées (Bayard + 3 contrôles) | 0,38 (observé : 1) |

Ce qu'il faut en retenir :

- **Le 30 seul ne distingue presque pas.** Un homme de guerre aux faits nombreux a une chance sur trois d'avoir un 30 dans sa liste. Le rapport de vraisemblance est d'environ 1 / 0,29 ≈ 3,5.
- **Fixer d'avance « la gloire est la mort »** (appuyé par FAQ06-129, 06-087, 06-128, 06-040, mais l'auteur n'a pas répondu à « à sa mort ? ») ramène le hasard à 3 % et le rapport à environ 33. C'est le meilleur cas pour Bayard ; il dépend d'un choix que le parchemin n'impose pas.
- **Les 1 % des fêtes ne valent rien ici.** Je connaissais Ravenne (Pâques) et Marignan (14 septembre) avant d'écrire F1 et F4. Toute date d'Ancien Régime tombe sur une fête : 8 septembre, Nativité de la Vierge (La Valette) ; 24 février, saint Matthias (Pavie). Ajouter ces fêtes après coup ferait « coller » les contrôles.
- **Souplesse des codes.** Un code de couleur « par signe » au lieu de « par mois » ferait passer Agnadel, Marignan et La Valette dans l'argent (Gémeaux, Vierge). Je ne l'ai pas compté : il n'était pas écrit à l'étape 1. Il montre combien ces lectures se plient.

## 5. Limites

- **L'étape 1 n'est pas tout à fait aveugle.** Je connaissais Bayard et la conclusion du projet (30 avril 1524) avant de commencer. Garde-fous : chaque règle cite sa phrase ; les règles qui donnent juin, novembre, septembre et lundi ont été écrites et classées avant la comparaison ; elles placent avril en dernier.
- **La couleur reste mal traduite.** « Même couleur » peut vouloir dire le métal lui-même (l'argent des deniers), sans jour ni signe. Dans ce cas, la couleur ne donne aucune composante de date et seul « le 30 » reste.
- **L'époque dépend de Camlann** (537 ou 542) et de la tolérance du millénaire, que l'auteur refuse de chiffrer (FAQ06-153).
- **Mézières** n'est pas daté au jour sur une source relue ; les deux jours ont été testés, sans effet sur le résultat.
- **Astronomie** basse précision : signe du Soleil à quelques heures près, âge de la Lune à moins d'un jour. Aucun cas limite ne change une conclusion.
- **Non testé** : 30 comme âge ou comme écart d'années (pas de composante de date sans candidat) ; jour de honte anniversaire (le jour de honte n'est pas daté, FAQ07-163).

## 6. Fichiers

- Script : `/Users/nbrown/code/personnal/exkalibur_fable/solutions/travail/scripts/a77b_jour_de_gloire.py` (`1` : règles et dates candidates ; `2` : comparaison, taux de base, Monte-Carlo).
- Sorties de travail (hors dépôt) : `etape1.txt`, `etape2.txt` et le recadrage du croissant `moon.png` dans le scratchpad de la session, dossier `a77b/`.
- Sources web : [Bayard, Wikipédia fr](https://fr.wikipedia.org/wiki/Pierre_Terrail_de_Bayard) ; [Garigliano 1503, Wikipédia fr](https://fr.wikipedia.org/wiki/Bataille_du_Garigliano_(1503)) ; [Prise de Brescia, Louvre](https://collections.louvre.fr/en/ark:/53355/cl020531657) ; [Siege of Mézières, Wikipédia en](https://en.wikipedia.org/wiki/Siege_of_M%C3%A9zi%C3%A8res) ; [Great Siege of Malta, Wikipédia en](https://en.wikipedia.org/wiki/Great_Siege_of_Malta) ; [Thomas More, Wikipédia en](https://en.wikipedia.org/wiki/Thomas_More) ; [Battle of Pavia, historyofwar.org](https://www.historyofwar.org/articles/battles_pavia.html) ; [Jacques de La Palice, Wikipédia en](https://en.wikipedia.org/wiki/Jacques_de_La_Palice).
