# A25 — Le narrateur écrit des palindromes et aime les anagrammes (FAQ 8) : conséquences pour Bayard, E9 et E12

Établi le 15 octobre 2026. Point de départ : `A24_livres_et_ciel.md` § 5, qui relève dans la FAQ 8 (4 juin 2026) deux réponses jugées incompatibles avec Bayard, narrateur retenu dans `solutions/09_noli_me_tangere.md` à 60 %.

Sources : vidéo FAQ 8 (https://www.youtube.com/watch?v=jHOenwb2H6I), ses sous-titres automatiques (piste `fr`, récupérée avec yt-dlp), son audio (piste m4a) transcrit localement avec Whisper (faster-whisper, modèles small, medium et large-v3), la transcription automatique `outils_scratch/faq8.txt` du dépôt public guuigs/exkalibur (retéléchargée, 76 973 octets), les FAQ 1 à 7 (`faq_1_a_7_transcription.txt`), le brief, A1, A14, A24, les livrables 09, 10, 12 et 00. Aucun fichier des dossiers voisins `exkalibur` ou `exkalibur_astra` n'a été lu. Les scripts (`vtt2txt.py`, `whisper_segs.py`, `sunrise.py`) sont dans le scratchpad de la session. Aucun livrable n'a été modifié.

---

## 0. Résultats en bref

1. **Les deux réponses sont authentiques.** Trois transcriptions indépendantes (dépôt guuigs, sous-titres YouTube, Whisper sur l'audio) donnent à 52 min 15 s « *Le narrateur [a-t-il écrit / aime-t-il écrire] des palindromes ? — C'est une très bonne question et la réponse est oui* » et à 1 h 21 min 48 s « *Quand tu dis que le narrateur aime faire des palindromes, aime-t-il aussi faire des anagrammes ? — Oui, tout à fait* ». Seul le verbe de la première question reste flou (voir § 1) ; le sens ne change pas.
2. **Mais ces réponses portent très probablement sur le narrateur en tant qu'auteur du parchemin, pas sur la biographie de la personne réelle** (lecture A, 70 %). Trois raisons : (a) les deux questions sont posées *après* que l'auteur a annoncé, à 22 min 09 s puis encore à 1 h 20 min 54 s, qu'il « ne répondrait plus à aucune question sur le narrateur » ; il répond pourtant, comme il répond ensuite « le narrateur est l'auteur global de toutes les énigmes » et « il a tout conçu » ; (b) le parchemin *contient* des palindromes et des anagrammes : le carré SATOR d'Ecce homo est un palindrome, « Rome et Amour » d'Omnia (ROMA / AMOR) en est un, et les « papillons de nuit » qui « tournoient » et « se consument par le feu » sont la devinette du plus célèbre palindrome latin, *In girum imus nocte et consumimur igni*, dont la réponse est la phalène ; TINTAGEL (E3), le plateau de Libera (FAQ04-189) et MACHRIE MOOR (E10) sont des anagrammes ; (c) FAQ04-168 : le narrateur « a dû apprendre d'autres langues *pour les besoins de la chasse* » : l'auteur attribue volontiers au narrateur des compétences de jeu.
3. **Sous la lecture biographique (lecture B, 30 %), aucun candidat ne tient.** Aucun auteur de palindromes n'est attesté en France entre 1480 et 1560 : Pierre de Laudun écrit encore en 1597 qu'il « n'a vu point d'autheurs qui en ayent usé », et le premier recueil de jeux de lettres (Tabourot, *Bigarrures*) date de 1583. Les anagrammistes connus de la période (Rabelais, Nostradamus, Scève, Daurat) tombent chacun sur au moins une contrainte dure : mort pour sa cause, pureté consensuelle, lien arthurien ou descendance. Le signal de la FAQ 8 est donc **neutre pour Bayard** : il ne le confirme pas, il ne l'infirme pas. **Confiance Bayard inchangée : 60 %.**
4. **Effet sur E12 : négligeable.** Le « jour dernier » pris comme dernier jour du narrateur donne un lever de soleil entre 57° et 72° pour tous les candidats plausibles (Bayard 63°) : sur huit pas, l'écart est inférieur à 1 m (pas de 0,75 m) ou 1,3 m (pas de 1,48 m). Même les extrêmes (Servet, 112° ; plein est, 90°) déplacent le point de 3 à 5,5 m. La zone, la clairière, la roche et la souche ne dépendent pas du narrateur.
5. **Effet sur E9 et E11 : c'est là que se joue le narrateur.** Changer de narrateur ne change rien à la croisée ni à Chartres, mais fait perdre la convergence « Saint-Palais → cap 65° → château Bayard » (606,6 km, écart 0,02 %). Aucun lieu lié aux autres candidats n'est sur cette ligne (§ 4). La zone d'Avalon resterait tenue par Hugues d'Avalon (E8) et « aux portes d'Avalon » (E12) seulement.

---

## 1. Vérification des deux passages

### 1.1 Méthode

- `faq8.txt` retéléchargé depuis `https://raw.githubusercontent.com/guuigs/exkalibur/main/outils_scratch/faq8.txt` (identique au fichier cité par A24).
- Sous-titres YouTube : `yt-dlp --write-auto-subs --sub-langs fr` ; piste `fr` et `fr-orig` identiques ; conversion en texte horodaté.
- Audio : piste m4a (80 Mo) ; segments 52:05–52:27, 1:21:44–1:22:00, 6:08–6:22 et 1:20:46–1:21:02 décodés et transcrits avec faster-whisper (small, medium, large-v3, langue forcée `fr`).

### 1.2 Résultats

| Passage | Dépôt guuigs | Sous-titres YouTube (horodatage) | Whisper medium | Whisper large-v3 |
|---|---|---|---|---|
| Palindromes | « Le narrateur a-t-il écrire des palindromes ? C'est une très bonne question et la réponse est oui. » | 00:52:15 « Le narrateur est-imé écrire des palindromes ? C'est une très bonne question et la réponse est oui. » | « Le narrateur a timé écrire des palindromes. C'est une très bonne question et la réponse est oui. » | « Le narrateur est-il mis à écrire des palindromes ? C'est une très bonne question et la réponse est oui. » |
| Anagrammes | « Quand tu dis que le narrateur aime faire des palindromes, aime-t-il aussi faire des anagrammes ? Oui, tout à fait. » | 01:21:48 « Quand tu dis que le narrateur aime faire des baindromes, aimait-il aussi faire des anagrammes ? Oui, tout à fait. » | « Tu dis que le narrateur aime faire des palindromes, aime-t-il aussi faire des anagrammes ? Oui, ça fait. » | (segment sauté par le modèle) |
| Contrôle : Grèce antique | « Le narrateur porte-t-il un certain intérêt à la Grèce antique ? Oui. » | 00:06:12 (le « Oui » manque dans les sous-titres) | « … à la Grèce antique ? Oui. » | « … à la Grèce antique ? Oui. » |

Constat :

- **Réponse 1 : « oui », certain.** Le verbe de la question est la seule incertitude : « a-t-il écrit », « aime-t-il écrire », « est-il amené à écrire ». L'auteur l'a lue à voix haute depuis une question écrite, et le joueur suivant, qui a entendu la réponse en direct, la reformule « tu dis que le narrateur *aime faire* des palindromes ». Les trois lectures reviennent au même : le narrateur fait des palindromes.
- **Réponse 2 : « oui, tout à fait », certain** (deux transcriptions complètes, la troisième saute le segment).
- Le fichier du dépôt guuigs est fiable sur ces passages : il est même meilleur que les sous-titres YouTube, qui perdent le « Oui » de la question sur la Grèce antique (confirmé par Whisper medium et large).

### 1.3 Contexte immédiat, utile pour l'interprétation

- 22 min 09 s : « *De façon générale, je ne vais plus répondre à aucune question sur le narrateur ou sur des éléments cruciaux de l'énigme douze.* »
- 52 min 15 s : question palindromes, réponse « très bonne question, oui ». Question suivante, enchaînée : « *Y a-t-il plusieurs sens de lecture pour le jour de honte et le jour de gloire ? — Oui, tout à fait.* »
- 1 h 20 min 54 s : « *Je ne répondrai plus aux questions sur le narrateur, juste pour vous prévenir.* »
- 1 h 21 min 34 s : « *Est-ce que le narrateur a également conçu les enluminures ? — Oui, il a tout conçu.* »
- 1 h 21 min 48 s : question anagrammes, « oui, tout à fait ».
- Plus loin : « *Est-ce que le narrateur a signé une enluminure ? — Le narrateur est l'auteur global de toutes les énigmes.* » Et : « *Le narrateur sera-t-il d'accord avec la version arthurienne de Monmouth ? — Non, pas particulièrement.* »

Entre ces deux annonces de silence, l'auteur a refusé toutes les questions réellement biographiques (humaniste, couronne de laurier, Zénith, calendrier grégorien, mort à plus de 69 ans, prendre les armes, œuvres à connaître, lien arthurien démontrable, nom encore prononcé). Il a répondu à celles qui portent sur le parchemin et sa fabrication (palindromes, anagrammes, enluminures, auteur global, Monmouth, Grèce antique en début de séance). Les questions palindromes et anagrammes sont rangées de fait par l'auteur dans la seconde catégorie.

---

## 2. Deux lectures possibles

### Lecture A (70 %) : le narrateur-auteur du parchemin écrit des palindromes et des anagrammes

C'est le narrateur de fiction, « auteur global de toutes les énigmes », qui a composé les textes. Les textes contiennent :

| Énigme | Palindrome | Anagramme |
|---|---|---|
| 03 Ecce homo | Le carré SATOR / AREPO / TENET / OPERA / ROTAS (seules S, R, O, P sont laissées) : palindrome parfait dans les quatre sens | T, I, L, G + A, T, E, N → TINTAGEL (FAQ03-058 : anagrammes parfaites) |
| 06 Libera nos a malo | — | Le plateau donne « un lieu, et pas que » par anagramme (FAQ04-189) |
| 10 Omnia vincit amor | « Rome et Amour » = ROMA / AMOR, l'un lu à l'envers donne l'autre ; les « papillons de nuit » qui tournoient autour de deux flammes « jusqu'à se consumer par le feu » décrivent la devinette *In girum imus nocte et consumimur igni* (« nous tournons en rond dans la nuit et sommes consumés par le feu », réponse : la phalène), palindrome latin le plus célèbre ; la lecture ROMAMOR du livrable 10 est elle-même un palindrome de 7 lettres | ROMAMOR + C + IEH → MACHRIE MOOR (anagramme parfaite, unique sur 93 554 toponymes, A15) |
| 09 Noli me tangere | La question « plusieurs sens de lecture pour le jour de honte et le jour de gloire ? — oui, tout à fait » suit immédiatement celle des palindromes : les deux jours ont peut-être une lecture « dans les deux sens » (double lecture Christ/Arthur déjà admise, FAQ07-044 ; ou lecture de date à l'envers, non explorée) | — |

Dans cette lecture, « c'est une très bonne question » est un clin d'œil de l'auteur : les palindromes sont un mécanisme du jeu (le carré SATOR et ROMA/AMOR sont déjà résolus ; la phalène d'*In girum* confirme la lecture ROMAMOR du livrable 10). Le narrateur « aime faire des anagrammes » comme il « a dû apprendre d'autres langues pour les besoins de la chasse » (FAQ04-168). Bayard, qui n'a rien écrit, n'est pas concerné : le parchemin est une fiction placée sous son nom (FAQ06-031 : « la chasse a une part de symbolique et de fiction »).

Point faible de la lecture A : l'auteur aurait pu répondre « c'est le parchemin qui en contient », comme il le fait souvent (« ça fait partie de la fiction de la quête » pour « le dernier d'entre eux »). Il dit « la réponse est oui » sans nuance.

### Lecture B (30 %) : la personne réelle a écrit des palindromes et aimait les anagrammes

Alors le narrateur est un lettré, et l'identification de Bayard tombe. Cette lecture est examinée au § 3. Elle se heurte à un fait historique : entre 1480 et 1560, les palindromes de lettres sont presque inexistants en français. Les Grands Rhétoriqueurs pratiquent la « rime rétrograde » (vers lisibles mot à mot à l'envers), que Sébillet (1548) juge sans attrait ; Pierre de Laudun d'Aigaliers (1597) définit le vers « rétrograde lettre par lettre a rebours » en précisant qu'il « n'a vu point d'autheurs qui en ayent usé » et ne cite que le latin *Roma tibi subito motibus ibit amor* (attribué à Sidoine Apollinaire, évêque de Clermont, l'un des 4 C). Le premier livre français consacré aux jeux de lettres (anagrammes, palindromes, rétrogrades, chronogrammes) est *Les Bigarrures* d'Étienne Tabourot, 1583. En latin, la tradition (*In girum*, *Signa te signa*, le SATOR) est médiévale et anonyme. Un narrateur « de premier ordre », mort avant 1560, dont on sache qu'il a écrit des palindromes, n'existe pratiquement pas. C'est un argument fort en faveur de la lecture A.

---

## 3. Lecture B : candidats 1480-1560 auteurs de palindromes ou d'anagrammes

### 3.1 Contraintes dures retenues (FAQ 1 à 8)

H homme (07-225) · I imprimé possible de son vivant (05-057) · M « un millénaire » après 537/542, 100 ans d'écart déjà trop (07-060) · Desc enfants (FAQ 8) · St statue (07-265) · Rue rue prénom + nom en France (06-249, 07-047) · Éc enseigné à l'école (06-281) · Pur pur par consensus, « pas bienheureux au sens strict » (06-116, 07-026) · Vie « a donné sa vie pour sa cause » (06-128 ; l'auteur ne confirme pas une mort tragique) · Lâche a subi des actes lâches (07-119) · Mét « métier » assez commun, modernisé, plusieurs métiers dont un seul connu (06-051, 07-081, FAQ 8) · Arth lien très fort avec le mythe arthurien et un texte arthurien médiéval majeur l'a fortement inspiré (07-140, 04-116) · Ciel a souvent regardé le ciel (07-241) · Grèce intérêt pour la Grèce antique (FAQ 8) · Pal/Ana palindromes et anagrammes attestés (FAQ 8, lecture B). La borne « avant 1548 » (chute de la flèche de Lincoln) n'est **pas** dure : la tour « la plus haute jamais construite » reste vraie de Lincoln jusqu'en 1884, et l'auteur a refusé de dire si elle était « encore la plus haute » au moment de la rédaction (FAQ 8).

### 3.2 Tableau

Légende : ✓ compatible, ✓✓ très spécifique, ~ discutable, ✗ éliminatoire, ? inconnu.

| Candidat | Pal/Ana attestés | H I M | Desc | St Rue Éc | Pur | Vie | Lâche | Mét | Arth | Ciel Grèce | Verdict (lecture B) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Bayard** (v. 1476–1524) | ✗ aucun écrit | ✓ ~ ✓ | ✓ | ✓✓ ✓ ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓ | ~ | ✓ ? | Éliminé par Pal/Ana seul |
| **Rabelais** (v. 1483/94–1553) | ✓✓ anagrammes (Alcofribas Nasier 1532, Séraphin Calobarsy) ; palindromes non attestés | ✓ ✓✓ ✓ | ✓ (3 enfants naturels) | ✓ ✓✓ ✓✓ | ✗ (nul consensus sur sa « pureté ») | ✗ (mort naturelle à Paris) | ~ (condamnations de la Sorbonne, fuite à Metz 1546) | ✓✓ (médecin ; moine, médecin, écrivain : connu pour un seul) | ✓✓ (*Pantagruel* ch. 30 : « Lancelot du lac estoit escorcheur de chevaulx mors. Tous les chevaliers de la table ronde estoient… » ; *Grandes chroniques gargantuines* : Gargantua créé par Merlin pour Arthur) | ✓ ✓✓ (helléniste) | **Meilleur candidat B**, mais ✗ Pur, ✗ Vie |
| **Nostradamus** (1503–1566) | ✓✓ anagrammes (Rapis, Nersaf, Chyren) ; palindromes non attestés | ✓ ✓✓ ✓ (1555 : 1013 ans) | ✓ (6 enfants) | ✓ ✓ ~ | ✗ (figure controversée) | ✗ (mort de maladie) | ~ (dénoncé à l'Inquisition 1538) | ✓✓ (apothicaire → pharmacien ; médecin, astrologue) | ✗ | ✓✓ ✓ | ✗ Arth, ✗ Vie, ✗ Pur ; mais la « gardienne de lumière » perdue dans « le combat de sa vie » (sa première femme et ses enfants morts de peste vers 1534 pendant qu'il combattait la peste) est troublante |
| **Étienne Dolet** (1509–1546) | ✗ (calembour sur son nom au bûcher, pas de palindrome) | ✓ ✓✓ ✓✓ | ✓ (un fils) | ~ ✓✓ ~ | ✓ | ✓✓ (brûlé place Maubert) | ✓✓ (dénoncé, trahi) | ✓✓ (imprimeur) | ✗ | ? ✓✓ (traducteur de Platon) | ✗ Pal/Ana, ✗ Arth ; noter : brûlé le 3 août 1546, jour de ses 37 ans (« qui dit dernier jour dit aussi premier jour ») |
| **Thomas More** (1478–1535) | ~ (jeux de mots grecs d'*Utopia* ; pas de palindrome ni d'anagramme attestés) | ✓ ✓✓ ✓✓ | ✓ | ~ ~ ~ | ✗ (saint, FAQ07-026) | ✓✓ | ✓✓ | ✓ (avocat) | ✗ | ✓ ✓✓ | Éliminé (saint, Arth) |
| **Clément Marot** (1496–1544) | ~ (rimes équivoquées ; pas de palindrome attesté) | ✓ ✓✓ ✓ | ✓ | ✓ ✓✓ ✓✓ | ~ | ✗ (mort d'épuisement à Turin) | ✓ (Placards 1534, exils) | ✓ (valet de chambre, poète) | ✗ | ? ✓ | ✗ Vie, ✗ Arth |
| **Maurice Scève** (v. 1501–v. 1564) | ✓ (Délie = « l'idée ») | ✓ ✓✓ ✓ | ✗ | ✗ ~ ~ | ~ | ✗ | ✗ | ~ | ✗ | ? ✓ | Éliminé |
| **Jean Daurat** (1508–1588), « père de l'anagramme française » (Rose de Pindare) | ✓✓ | ✓ ✓✓ ~ | ✓ | ✗ ~ ✗ | ~ | ✗ | ✗ | ✓ (professeur) | ✗ | ? ✓✓ | Éliminé |
| **Étienne Tabourot** (1549–1590), *Bigarrures* 1583 | ✓✓ | ✓ ✓✓ ~ | ✓ | ✗ ~ ✗ | ~ | ✗ | ✗ | ✓ (avocat) | ✗ | ? ~ | Éliminé (trop tard, pas de premier ordre) |
| Rhétoriqueurs à rimes rétrogrades : Molinet (†1507), Crétin (†1525), Jean Marot (†1526), Jean Bouchet (1476–1557), Lemaire de Belges (†v. 1525) | ✓ (rétrogrades) | ✓ ✓ ~ | ? | ✗ ✗ ✗ | ~ | ✗ | ✗ | ✓ | ~ (Lemaire : Troie, pas Arthur) | ? ? | Éliminés (aucun n'est de premier ordre) |
| **Léonard de Vinci** (1452–1519), écriture en miroir, rébus | ~ (miroir ≠ palindrome) | ✓ ✗ ✓ | ✗ | ✓ ✓ ✓✓ | ✓ | ✗ | ~ | ✓ | ✗ | ✓✓ ✓ | Éliminé (Desc, Vie) |
| **Michel Servet** (1511–1553) | ✗ (pseudonyme Villeneuve) | ✓ ✓✓ ✓ | ✗ | ✓ ✓ ~ | ✓ | ✓✓ (brûlé à Genève) | ✓✓ (dénoncé par Calvin) | ✓✓ (médecin) | ✗ | ✓✓ (astrologie) ✓ | Éliminé (Desc, Arth) |
| **Camões** (v. 1524–1580) | ✗ | ✓ ✓✓ ~ | ✗ | ✓ ✓ ✓ (Portugal) | ✓ | ~ | ✓ | ✓ (soldat) | ~ | ✓ ✓ | Éliminé (Desc, trop tard) |
| **Bernard Palissy** (v. 1510–1590) | ✗ | ✓ ✓✓ ~ | ✓ | ✓✓ ✓✓ ✓✓ | ✓✓ | ✓ (mort à la Bastille pour sa foi) | ✓ | ✓✓ (potier) | ✗ | ✓✓ (« je n'ai eu d'autre livre que le ciel et la terre ») ✗ | Éliminé (Pal/Ana, Arth, trop tard) |

### 3.3 Conclusion de la lecture B

Sous la lecture biographique, le seul candidat qui cumule anagrammes attestées, lien arthurien textuel et métier commun est **Rabelais**, et il est éliminé deux fois (pureté consensuelle, mort pour sa cause). **Nostradamus** satisfait le ciel, le métier, la descendance et la gardienne de lumière de façon frappante, mais il n'a aucun lien arthurien et n'est ni pur ni mort pour sa cause. Personne ne satisfait tout. Comme le brief impose que le narrateur soit unique et que l'auteur confirme que « plusieurs dizaines » de joueurs l'ont identifié (FAQ 8), une contrainte aussi sélective que « auteur de palindromes » devrait désigner quelqu'un d'évident : ce n'est pas le cas. C'est la raison principale de préférer la lecture A.

**Classement final des narrateurs (toutes lectures confondues)**

| Rang | Candidat | Confiance | Commentaire |
|---|---|---|---|
| 1 | **Bayard** | **60 %** (inchangé) | Seul compatible avec toutes les contraintes dures sous la lecture A ; faiblesses connues (Arth non documenté, jour de honte non tranché, dernier chevalier ≠ narrateur selon FAQ 8) |
| 2 | Rabelais | 10 % | Si la lecture B est la bonne et si « donné sa vie pour sa cause » admet une mort naturelle (l'auteur n'a pas confirmé une mort tragique, FAQ06-128) ; « pur » resterait un obstacle |
| 3 | Nostradamus | 5 % | Lecture B, sans lien arthurien |
| 4 | Dolet | 3 % | Jour dernier = premier jour ; mais ni palindromes ni Arthur |
| — | Autres | ≤ 2 % chacun | |
| — | Narrateur non encore envisagé | ~20 % | L'unicité de Bayard n'est démontrée que sur un ensemble fini de candidats (A14 § 1.2) |

---

## 4. Ce que chaque candidat changerait à E12 et à E9/E11

### 4.1 E12 : le cap des huit pas

Hypothèse du livrable 12 : « le jour dernier » = dernier jour du narrateur, et la boussole suit le soleil levant de ce jour (63,5° pour le 30 avril 1524 julien, à la tour d'Avalon). Azimuts du lever (horizon plat, réfraction −0,833°, dates juliennes converties en grégorien proleptique, 45,4291 N) :

| Narrateur | Dernier jour | Azimut du lever | Écart angulaire / Bayard | Déplacement du point après 8 pas (0,75 m / 1,48 m) |
|---|---|---|---|---|
| **Bayard** | 30/04/1524 (jul.) | **63,3°** | — | — |
| Dolet | 03/08/1546 (jul.) | 68,4° | +5° | 0,5 m / 1,0 m |
| Rabelais | 09/04/1553 (jul., date traditionnelle) | 72,3° | +9° | 0,9 m / 1,9 m |
| Thomas More | 06/07/1535 (jul.) | 57,8° | −5,5° | 0,6 m / 1,1 m |
| Nostradamus | 02/07/1566 (jul.) | 56,9° | −6,4° | 0,7 m / 1,3 m |
| Marot | ~12/09/1544 (jul.) | 88,5° | +25° | 2,6 m / 5,1 m |
| Servet | 27/10/1553 (jul.) | 112,1° | +49° | 5,0 m / 9,8 m |
| Jugement dernier (plein est) | — | 90° | +27° | 2,8 m / 5,5 m |
| Jour de la semaine → rose des vents (A24 H3) | — | 315° ou 0° | | ≈ 10 m / 19 m |

Conclusion : pour tous les candidats plausibles, le narrateur déplace le point final de moins d'un mètre, c'est-à-dire moins que l'incertitude sur la longueur du pas ou sur la position de la souche. **Le narrateur n'est pas un enjeu pour les huit pas.** L'enjeu réel pour le cap reste le choix entre « dernier jour du narrateur » (63°), « Jugement dernier » (90°) et la lecture « jour de la semaine » (315°/0°), traité dans A24. L'ordre de sondage sur le terrain (63,5°, 90°, 315°, 0°) ne change pas.

### 4.2 E9 : le premier paragraphe

Le narrateur n'intervient dans E9 que par le jour de honte et le jour de gloire (non utilisés géométriquement) ; la croisée, la distance des 4 C et Chartres n'en dépendent pas. Rien ne change pour le livrable 09 sous aucun candidat. En revanche, la réponse « plusieurs sens de lecture » pour les deux jours mérite d'être relue à la lumière des palindromes (voir § 5).

### 4.3 E11 et la zone finale : le vrai point de dépendance

Le lieu « intrinsèquement lié au narrateur » (FAQ07-165) est le pivot de la fin de chasse. Avec Bayard, la droite Saint-Palais → cap 65° passe à 50 m du château Bayard (606,6 km, cible 606,7 km) puis par la tour d'Avalon. Pour les autres candidats, les lieux liés sont loin de cette ligne (depuis Saint-Palais) :

| Lieu | Distance | Cap | Compatible E11 (606,7 km, 65°) ? |
|---|---|---|---|
| Château Bayard | 606,6 km | 65,0° | **oui** |
| La Devinière / Chinon (Rabelais) | 438 km | 12,7° | non |
| Meudon (Rabelais) | 660 km | 21,3° | non |
| Lyon (Rabelais, Dolet) | 538 km | 57,8° | non |
| Salon-de-Provence / Saint-Rémy (Nostradamus) | 496 / 475 km | 84° / 82° | non |
| Orléans / place Maubert (Dolet) | 558 / 667 km | 23° / 22° | non |
| Vienne / Genève (Servet) | 529 / 650 km | 60,5° / 58° | non |
| Londres (More) | 912 km | 4° | non |

Donc, si le narrateur n'était pas Bayard, la convergence « distance d'Omnia × π = château Bayard » deviendrait une coïncidence (environ 4 % de hasard, cf. 00), et la zone d'Avalon ne tiendrait plus que par Hugues d'Avalon (E8) et « aux portes d'Avalon » (E12), soit deux voies au lieu de trois. Inversement, aucun candidat alternatif ne produit de zone concurrente par E11. C'est un argument supplémentaire, interne à la chaîne, pour Bayard, mais il est circulaire (Saint-Palais vient du dépôt public et l'angle de 65° n'est pas dérivé).

---

## 5. Recommandations (aucun livrable modifié)

1. **Ne pas changer le narrateur.** Ajouter au livrable 09, dans la liste des faiblesses, une ligne : « FAQ 8 : “le narrateur a écrit des palindromes / aime faire des anagrammes” : lu comme portant sur le parchemin (SATOR, ROMA/AMOR, *In girum*, TINTAGEL, MACHRIE MOOR), pas sur la biographie ; sous la lecture biographique aucun candidat ne satisfait les FAQ. » Confiance 60 % maintenue.
2. **Livrable 10** : ajouter que les papillons de nuit qui se consument renvoient au palindrome *In girum imus nocte et consumimur igni* ; cela étaye ROMAMOR (palindrome de 7 lettres) et explique « très bonne question ».
3. **Livrable 12** : inchangé ; noter que le cap des huit pas est insensible au narrateur (< 1 m).
4. **Piste à ouvrir** (pas faite ici) : « plusieurs sens de lecture pour le jour de honte et le jour de gloire » juste après la question des palindromes. Tester une lecture « à rebours » des deux dates (jour/mois/an inversés, ou lecture Christ/Arthur) pour voir si l'une donne la date du parchemin (FAQ07-090 : la date se lit dans les textes) ou le jour de gloire de Bayard.
5. **Si l'équipe veut lever l'ambiguïté A/B**, la seule voie est une question écrite à l'auteur pour la FAQ 9 : « Les palindromes du narrateur sont-ils ceux du parchemin, ou en a-t-il écrit dans sa vie réelle ? » Il refusera probablement (règle annoncée), mais un « ça fait partie de la fiction » trancherait.

---

## 6. Sources

- Vidéo FAQ 8, 4 juin 2026 : https://www.youtube.com/watch?v=jHOenwb2H6I (sous-titres automatiques `fr` ; audio m4a transcrit localement avec faster-whisper small / medium / large-v3).
- Dépôt public guuigs/exkalibur, `outils_scratch/faq8.txt` (données de tiers, recoupées ci-dessus).
- FAQ 1 à 7 : `faq_1_a_7_transcription.txt` (entrées citées).
- Rabelais, *Pantagruel*, éd. Nourry 1530/1532, ch. XXX (Épistémon aux enfers) : « Lancelot du lac estoit escorcheur de chevaulx mors. Tous les chevaliers de la table ronde estoient… » (fr.wikisource.org, recherche plein texte).
- Pierre de Laudun d'Aigaliers, *L'Art poétique françois* (1597), sur la rétrograde « lettre par lettre a rebours » et *Roma tibi subito motibus ibit amor* ; Sébillet, *Art poétique françois* (1548) : via le chapitre « La fin de l'assonance et des végétations médiévales », Presses universitaires de Provence (OpenEdition), et le *Dictionnaire* Universalis, article « palindrome ».
- Étienne Tabourot, *Les Bigarrures* (1583), premier recueil français de jeux de lettres (Wikipédia ; Word Ways, « An early French book of wordplay »).
- Jean Daurat / « Rose de Pindare » : Encyclopædia Universalis, article « Dorat ».
- Alcofribas Nasier : Brewer's *Dictionary of Phrase and Fable* ; article Leiden University Scholarly Publications sur l'anagramme de *Pantagruel* (1532).
- *In girum imus nocte et consumimur igni* : Wikipédia « Palindrome » ; williambader.com/ingirum.html (devinette de la phalène).
- Nostradamus, anagrammes : Wikipédia « Chiren (Nostradamus) » ; Futura-Sciences, fiche Nostradamus.
- Calculs : `sunrise.py` (algorithme solaire NOAA simplifié, conversion julien → grégorien), distances et caps grand-cercle (sphère R = 6 371 km) dans le scratchpad.
