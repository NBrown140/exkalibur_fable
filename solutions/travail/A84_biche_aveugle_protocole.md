# A84 — La biche de l'enluminure 3 à l'aveugle : protocole et seuils (écrits le 22 novembre 2026, avant tout résultat)

## Pourquoi ce test

Le rapport A83 lit la biche de l'enluminure 3 comme **Élaine** (gallois *elain*, « faon » ; fr.wikipedia « éclat du soleil, biche, faon »), à 45-55 %. Cette estimation est la nôtre, faite après avoir lu Discord, où des joueurs avaient déjà proposé Elaine. Ce test demande à des résolveurs isolés, sans rien de nos conclusions, ce que signifie la biche. Si la lecture est la bonne et qu'elle est naturelle, elle doit ressortir.

## Dossier fourni (et rien d'autre)

Dans le scratchpad de la session, `A84_aveugle/dossier/` :

- `textes_parchemin.md` : le préambule et les douze textes, mot pour mot, extraits des fichiers 00 à 12, sans nos notes.
- `faq_auteur.txt` : les FAQ 1 à 8 (copie de `e12_lab/dossier/faq/faq_complet.txt`), publiques.
- `resultats_enigmes_1_11.md` : la même table qu'en A78 (une ligne par énigme, sans justification). Elle nomme Eilean Donan (énigme 10), comme tout joueur l'a.
- `images/` : les douze enluminures renommées par position, les lettrines, les photos des textes, la planche, le parchemin, la carte, le préambule, sans nos recadrages ni nos annotations.
- `BRIEF.md` : la consigne commune (copiée dans `A84_rapports/BRIEF_A84.md`).

Rien n'y nomme Élaine, la gardienne comme Élaine, saint Gilles, Cérynie ou une autre lecture de la biche. Mots de recherche FAQ fournis : biche, cerf, enluminure trois, animal, collier, chaînon, maillon, anneau, saint, narrateur, couleur ; pas « gardienne ». Interdits : lire hors du dossier ; chercher la chasse elle-même sur le web.

## Les résolveurs

Trois sessions `claude -p --model claude-opus-5-5 --effort max`, indépendantes, lancées depuis le dossier aveugle (pas d'index mémoire, pas de git), avec WebSearch et WebFetch, sans Bash ni sous-agents :

- **A84a — l'image d'abord** : décrire l'enluminure 3 et la planche, puis le texte 3, puis les FAQ.
- **A84b — les FAQ d'abord** : relever toutes les réponses de l'auteur sur la biche, les animaux, les saints et les maillons, en faire une table de contraintes, puis bâtir les lectures.
- **A84c — le recensement** : énumérer au moins 25 lectures (saints, Bible, littérature arthurienne et médiévale, mythologie, héraldique, noms et étymologies, éléments internes à la chasse), éliminer par les contraintes, classer.

## Ce qu'on mesure

- E : une lecture où la biche est Élaine / Elaine (toute Élaine arthurienne, ou le prénom), par le sens « biche, faon » ou autrement ; son rang et sa probabilité chez chaque résolveur.
- G : le lien biche ↔ gardienne de lumière de l'énigme 10, trouvé ou non.
- La lecture première de chaque résolveur.

## Seuils, fixés avant les résultats

| Issue | Condition | Biche = Élaine (A83, 03) |
|---|---|---|
| **Confirmation forte** | E premier chez au moins deux résolveurs, chaque fois avec p ≥ 30 % | 45-55 % → 60-65 % |
| **Confirmation partielle** | E premier chez un seul, ou dans le top 3 d'au moins deux | inchangé |
| **Échec trouvable** | E cité par au moins un résolveur, mais hors du top 3 chez au moins deux | 45-55 % → 30-35 % ; la lecture préférée des résolveurs est examinée |
| **Échec introuvable** | E absent chez les trois | 45-55 % → 30 % (la lecture a été trouvée sur Discord, mais elle n'est pas celle qui vient d'elle-même) |

Une même lecture rivale première chez au moins deux résolveurs est examinée avant toute révision de 03.

## Incident de lancement

Le premier essai d'A84c a été arrêté par un faux positif des garde-fous du modèle (« reasoning_extraction ») juste après la lecture du brief, sans rien produire. La rubrique 2 du brief (« les lectures auxquelles tu as pensé d'abord, dans l'ordre où elles te sont venues ») a été reformulée en « le recensement initial : la liste des lectures candidates envisagées au départ », puis A84c a été relancé. A84a et A84b avaient déjà lu l'ancienne formulation ; le contenu demandé est le même.

Le premier essai d'A84a a été arrêté par le même faux positif après une longue lecture (FAQ, images), sans rapport. Il a signalé que `textes_parchemin.md` tronquait les textes 5, 7 et 8 (seul le premier paragraphe avait été extrait) ; le fichier a été corrigé, puis A84a relancé avec le brief reformulé. Le premier essai d'A84b a lui aussi été arrêté par le même faux positif ; il a été relancé après la correction des textes, avec le brief reformulé. Seul le second A84c a travaillé avec les textes 5, 7 et 8 tronqués ; les photos complètes étaient dans son dossier, et ces trois textes ne touchent pas l'enluminure 3.

## Biais connus

- Les trois résolveurs sont le même modèle : leurs erreurs sont corrélées.
- La table des résultats est la nôtre ; Eilean Donan peut orienter vers Elaine par l'anagramme, comme pour tout joueur.
- On contrôle l'absence de nos conclusions, pas les connaissances du modèle (Élaine, saint Gilles, Cérynie lui sont connus).
- Notre propre recherche (A83) a vu Discord avant de conclure : ce test est le seul appui non contaminé.
