# A84 — La biche de l'enluminure 3 à l'aveugle : synthèse (22 novembre 2026)

Protocole et seuils, écrits avant les résultats : `A84_biche_aveugle_protocole.md`. Rapports, brief et consignes : `A84_rapports/`. Journaux JSONL laissés dans le scratchpad de la session.

**Résultat en une ligne.** Échec trouvable pour Élaine : un seul résolveur la cite (A84c, n° 40 de son recensement) et l'élimine ; elle est hors du top 3 chez les trois. Selon le seuil fixé d'avance, la lecture « biche = Élaine » passe de 45-55 % à **30-35 %**. Les trois résolveurs mettent **Ygerne**, la mère d'Arthur, en tête.

## 1. Les tops 5

| Rang | A84a (l'image d'abord) | A84b (les FAQ d'abord) | A84c (le recensement) |
|---|---|---|---|
| 1 | Ygerne, 22 % | Ygerne, 30 % | Ygerne, 25 % |
| 2 | saint Gilles, 18 % | Passion : « biche de l'aurore » du psaume 22, 12 % | biche de Cérynie, 20 % |
| 3 | une femme de la vie du narrateur (sa fille Jeanne, la dame perdue), 12 % | la biche de César (Pétrarque, Wyatt, Pline), 11 % | saint Gilles, 11 % |
| 4 | Pétrarque / Wyatt, 9 % | une figure liée au narrateur, 8 % | Pétrarque / Wyatt, 9 % |
| 5 | biche de Cérynie, 6 % | saint Gilles, 5 % | psaume 22, 5 % |
| autre | 33 % | 34 % | 30 % |

- **E (Élaine).** Absente chez A84a et A84b. A84c la recense (« Elaine, rapprochée du gallois *elain* (« faon ») : mère de Lancelot, et mère de Galaad, conçu par ruse ») et l'élimine : « Elaine et Galaad sont absents du texte 3 ». Il n'envisage pas l'Élaine de Tintagel, fille de Gorlois et d'Ygerne. C'est une observation, pas une raison d'adoucir le verdict.
- **G (lien biche ↔ gardienne de lumière de l'énigme 10).** Trouvé par aucun. A84c a cherché « gardienne » dans les FAQ sans faire le lien ; la « gardienne » d'A84a est celle du narrateur (FAQ05-104).

## 2. Verdict selon les seuils

| Seuil | Condition | Constat |
|---|---|---|
| Confirmation forte | E premier chez ≥ 2, p ≥ 30 % | non |
| Confirmation partielle | E premier chez 1, ou top 3 chez ≥ 2 | non |
| **Échec trouvable** | E cité par ≥ 1, hors top 3 chez ≥ 2 | **oui** (cité par A84c ; hors top 3 chez les trois) |
| Échec introuvable | E absent chez les trois | non |

Élaine : 45-55 % → **30-35 %**. Une même rivale, Ygerne, est première chez les trois : elle est examinée ci-dessous avant la révision de 03.

## 3. L'examen d'Ygerne

**Ce qui la soutient.**
- Le texte 3 : « Ici, Pendragon conçut son garçon » ; la seule femme du texte qui n'est ni nommée ni peinte en humaine est la mère d'Arthur. La biche est femelle (FAQ05-026), couchée : le lit de la conception, la terre « prête à border le nouveau-né ».
- Les animaux peuvent figurer des personnages légendaires (FAQ02-082).
- La biche désirée de l'imagerie courtoise (Pétrarque, Wyatt) : Uther « chasse » la femme de Gorlois.

**L'argument propre à Ygerne ne tient pas.** A84a et A84b relèvent que la tête de dragon d'or qui termine le quillon gauche de l'épée peinte est tournée vers la biche, et que Geoffroy de Monmouth glose *Pendragon* par « tête de dragon » ; A84b y voit la raison de FAQ03-212. Mais :
- FAQ06-289 : « l'épée sur le parchemin des enluminures a le pommeau sur l'enluminure une, les quillons sur les trois et quatre et la pointe sur la douze. Est-ce important que [ils] soient précisément placés sur ces enluminures-là ? » → « Non ». Aucun résolveur n'a vu cette réponse.
- Dans l'enluminure 4, l'autre tête de quillon fait face, de la même façon, au serpent couronné : c'est la mise en page de la garde, pas un face-à-face voulu.
- FAQ03-212 tient au lieu (le bout « Tintagel » de la garde, A84b), pas à la personne.

**Ce qu'elle n'explique pas.** Aucune tradition ne fait d'Ygerne une biche (les trois résolveurs le disent). Le refus de répondre sur le lien avec le narrateur (FAQ06-122) reste ouvert, comme pour Élaine ; l'auteur répond « Non » quand il n'y a pas de lien avec le narrateur (FAQ07-282).

**Estimation.** Ygerne reste dans la fourchette donnée par les résolveurs, **20-30 %**, sans hausse : leur seul argument distinctif tombe, et une estimation au-dessus de la leur serait une nouvelle estimation non aveugle. Élaine (30-35 %) et Ygerne (20-30 %) restent deux lignes séparées ; aucune somme « dame de Tintagel » n'est retenue.

## 4. Ce que le test apprend aussi

- Saint Gilles revient chez les trois (rangs 2, 3, 5 ; 5 à 18 %), toujours par la « potentielle absence » du saint (FAQ02-066) et l'exclusion du cerf.
- Pétrarque / Wyatt revient chez les trois (9-11 %), affaibli par la biche blanche à bois d'or et par FAQ08-L592.
- Une « femme de la vie du narrateur » apparaît chez A84a (12 %) et A84b (8 %), par FAQ06-122 et FAQ05-104.
- Les maillons : tous les trois lisent FAQ06-176 et FAQ08-L620 (crypto « précieux pour la résolution de la onzième ou de la douzième énigme ») ; aucun ne tire le nombre trois de la biche elle-même.

## 5. Biais

Même modèle trois fois : erreurs corrélées. Le verdict défavorable à Élaine dit qu'elle n'est pas la lecture qui vient d'elle-même ; il ne réfute pas le jeu de mots, qu'une partie de la communauté a trouvé (Discord, A83 § 6). Trois incidents de lancement (faux positifs « reasoning_extraction »), décrits dans le protocole ; aucune contamination : pas de recherche sur la chasse, lectures limitées au dossier, au rapport du résolveur et à ses propres sorties d'outils ; le premier `Glob` de chacun a affiché des noms de fichiers voisins (consignes, journaux), sans les ouvrir.

## 6. Décision (22 novembre 2026)

Le dossier retient une seule solution par question, avec des lectures secondaires notées sans pourcentage. Pour la biche, la solution principale est **Élaine** :

- Ygerne explique qu'il faille une femelle, mais pas pourquoi une biche plutôt qu'un autre animal femelle : aucune tradition ne la figure en biche, et son seul argument d'image (la tête de dragon du quillon) est annulé par FAQ06-289.
- Élaine explique la biche elle-même : c'est le rébus du prénom (gallois *elain*, « faon » ; « éclat du soleil, biche, faon »). Elle explique aussi le sexe (FAQ05-026), le lieu (la fille de Gorlois et d'Ygerne, à Tintagel), l'écho avec la conception de Galaad, et elle relie la biche à la gardienne de lumière de l'énigme 10 (Eilean / Elaine).
- Le test montre qu'Élaine n'est pas la lecture qui vient d'elle-même à un résolveur neuf ; il ne lui oppose aucun fait.

Lectures secondaires : Ygerne, saint Gilles. Reporté dans 03, 10 et F08.
