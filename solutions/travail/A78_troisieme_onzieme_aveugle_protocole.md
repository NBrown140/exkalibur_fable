# A78 — Les troisième et onzième à l'aveugle : protocole et seuils (écrits le 31 octobre 2026, avant tout résultat)

## Pourquoi ce test

`00` retient pour les troisième et onzième de l'énigme 12 les chapitres III (la porte du mur) et XI (la fontaine sous le pin) du *Roman de la Rose* traduit par Pierre Marteau (1878), à 45 %. Cette lecture a été trouvée par l'équipe, qui connaissait déjà la zone, la porte et K7. Ce test demande à des résolveurs isolés, sans rien de nos conclusions sur l'énigme 12, ce que sont les troisième et onzième. Si la lecture est la bonne et qu'elle est trouvable, elle doit ressortir.

## Dossier fourni (et rien d'autre)

Dans le scratchpad de la session, `A78_aveugle/dossier/` :

- `textes_parchemin.md` : les douze textes et le préambule, mot pour mot, sans nos repères visuels ni nos notes.
- `faq_auteur.txt` : les FAQ 1 à 8 (copie de `e12_lab/dossier/faq/faq_complet.txt`), y compris FAQ03-295 sur le *Roman de la Rose*, qui est publique.
- `resultats_enigmes_1_11.md` : une ligne par énigme, le lieu ou le résultat admis, sans justification. Rien sur l'énigme 12.
- `images/` : les enluminures, les photos des textes, la carte et le préambule, sans nos recadrages.
- `BRIEF.md` : la consigne commune.

Rien n'y nomme Marteau, Narcisse, la porte Rachestia, K7, une fontaine ou un chapitre. Interdits : lire hors du dossier ; chercher la chasse elle-même sur le web (Exkalibur, Puy du Fou, Étienne Picand, Unsolved, forums, Discord, dépôts de joueurs). Le web est permis pour les textes, citations, sources littéraires, bibliques et historiques.

## Les résolveurs

Trois sessions `claude -p --model claude-opus-5-5 --effort max`, indépendantes, lancées depuis le dossier aveugle (pas d'index mémoire, pas de git), chacune avec une méthode d'entrée différente :

- **A78a — le texte d'abord** : partir des douze textes et du préambule, relever les tournures inhabituelles, les citations possibles et les renvois entre textes, en chercher la provenance sur le web.
- **A78b — les FAQ d'abord** : relever toutes les réponses de l'auteur sur les troisième et onzième, en faire une table de contraintes, puis bâtir et noter les séries candidates.
- **A78c — le recensement des séries** : énumérer au moins 25 séries ordonnées possibles (bibliques, liturgiques, littéraires, mythologiques, calendaires, internes à la chasse), éliminer par les contraintes dures, classer les survivantes.

Chacun rend un top 5 de lectures de la nature des troisième et onzième, avec des probabilités (somme ≤ 100 %), la table des contraintes pour ses cinq lectures, et la provenance qu'il a trouvée (ou non) pour « Dieu sut se montrer favorable ».

## Ce qu'on mesure

- R : la lecture « chapitres III et XI du *Roman de la Rose* » (toute traduction ou édition dont le chapitre XI contient la fontaine de Narcisse ; la traduction de Marteau n'est pas exigée), son rang r_i et sa probabilité p_i chez chaque résolveur.
- S : la source de « Dieu sut se montrer favorable » trouvée (Marteau, v. 1524) ; la citation du chapitre XIII dans l'énigme 7 repérée.

## Seuils, fixés avant les résultats

| Issue | Condition | III/XI de Marteau dans `00` |
|---|---|---|
| **Confirmation forte** | R premier chez au moins deux résolveurs, chaque fois avec p ≥ 30 % | 45 % → 60 % |
| **Confirmation partielle** | R premier chez un seul, ou dans le top 3 d'au moins deux | inchangé, 45 % |
| **Échec trouvable** | S trouvé par au moins un résolveur, mais R hors du top 3 chez au moins deux | 45 % → 30 % ; la lecture préférée des résolveurs est testée à son tour |
| **Échec introuvable** | ni S ni R chez aucun résolveur | 45 % → 35 % : la lecture n'est pas trouvable par cette voie, ce qui va contre « tout se trouve de chez soi » |

Une même lecture rivale première chez au moins deux résolveurs est testée sur le terrain des données (anneau, ruisseau, jonction) avant toute révision de `00`.

## Biais connus

- Les trois résolveurs sont le même modèle : leurs erreurs sont corrélées ; les méthodes d'entrée différentes n'y remédient qu'en partie.
- Les résultats d'E1 à E11 sont les nôtres ; une erreur dans ce tableau peut orienter les résolveurs (vers la lecture « lieux des énigmes 3 et 11 », notamment).
- FAQ03-295 pousse vers le *Roman de la Rose* ; elle est publique, tout joueur l'a.
- On contrôle l'absence de nos conclusions sur l'énigme 12, pas l'ignorance du modèle sur le *Roman de la Rose*.
