# A72 — Le narrateur à l'aveugle : protocole et seuils (écrits le 28 octobre 2026, avant tout résultat)

## Pourquoi ce test

L'audit du 28 octobre (« Avalon par chance ? ») conclut que la zone de la tour d'Avalon repose surtout sur le narrateur : si le narrateur est Bayard, né à 1,15 km de la tour, l'auteur n'a pas pu laisser par mégarde un tel renvoi vers « Avalon » dans une chasse arthurienne. En ordre de grandeur, P(zone) ≈ P(Bayard) × 0,9 + (1 − P(Bayard)) × 0,25. Le rapport A1 (14 oct.) a identifié Bayard à 60 % à partir d'un brief sans Avalon, mais l'équipe connaissait déjà la chasse. Ce test refait l'identification sans rien de nos conclusions.

## Dossier fourni (et rien d'autre)

Dans le scratchpad de la session, `narrateur_aveugle/dossier/` :

- `textes_parchemin.md` : les douze textes et le préambule, mot pour mot (extraits des blocs `text` de `liste_12_indices_excalibur.md`, sans les notes ni les solutions de travail).
- `faq_auteur.txt` : les FAQ 1 à 8 de l'auteur (copie de `e12_lab/dossier/faq/faq_complet.txt`). Contrôle fait : aucune occurrence de Bayard, Terrail, Pontcharra, Isère, Grenoble, Grésivaudan, Dauphiné, Chambéry, Saint-Maximin, Hugues, Lincoln, Marignan, Mézières, Sesia, « Loyal Serviteur », « sans peur », « sans reproche ». Un seul mot masqué : « de la Savoie » dans la question FAQ03-307, remplacé par « de [une région] ».
- `BRIEF.md` : la consigne commune.

Aucun résultat des énigmes 1 à 11 n'est donné. Interdits : lire autre chose que le dossier, chercher sur le web la chasse elle-même (Exkalibur, Puy du Fou, Étienne Picand, forums, dépôts de joueurs), et utiliser comme argument la proximité entre un lieu de la vie d'un candidat et un lieu de la chasse. Le web sert seulement à vérifier les biographies.

## Les agents

Trois résolveurs indépendants, en parallèle, chacun avec une méthode d'entrée différente :

- **A72a — les FAQ d'abord** : relever toutes les réponses de l'auteur sur le narrateur, en faire une table de contraintes, puis bâtir un vivier d'au moins 30 candidats et les noter.
- **A72b — le texte d'abord** : tirer du préambule et des passages à la première personne un portrait du narrateur (époque, événements, jour de honte, jour de gloire, « croix », « siège », « dernier d'entre eux »), proposer des candidats, puis les confronter aux FAQ.
- **A72c — le recensement** : énumérer au moins 60 personnages de 1300 à 1700 par catégories (chevaliers et capitaines, explorateurs, saints et clercs, rois et princes, écrivains et artistes, savants), éliminer par les contraintes dures des FAQ, en vérifiant chaque fait sur le web.

Puis un quatrième, **A72d — l'avocat** : il reçoit le meilleur candidat des trois rapports et le meilleur rival, et défend le rival de toutes ses forces, en cherchant pour chaque réponse de l'auteur la lecture la plus favorable au rival.

Chaque résolveur rend : un top 5 avec des probabilités (somme ≤ 100 %, le reste à « autre ») ; pour chacun des cinq, la table contrainte par contrainte avec les identifiants FAQ ; les candidats éliminés avec la réponse qui les tue ; les contraintes qu'aucun candidat ne satisfait ; et s'il a pensé à Bayard dès le premier vivier.

## Seuils, fixés avant les résultats

On note r_i le rang de Bayard chez le résolveur i et p_i sa probabilité. Une « contradiction directe » est une réponse de l'auteur qui nie un fait établi de la vie du candidat (pas une lecture forcée d'un indice vague).

| Issue | Condition | Narrateur Bayard | Zone d'Avalon |
|---|---|---|---|
| **Confirmation forte** | Bayard premier chez les trois, chaque p_i ≥ 40 % et au moins le double du second du même résolveur, et l'avocat ne trouve aucun rival sans contradiction directe | ≈ 80 % | ≈ 75-80 % |
| **Confirmation moyenne** | Bayard premier chez les trois sans la marge, ou premier chez deux avec la marge et dans le top 3 du troisième ; le rival de l'avocat garde au moins une contradiction directe | 60-70 % (inchangé) | 65-70 % (inchangé) |
| **Échec** | Bayard premier chez moins de deux résolveurs, ou absent du top 3 de l'un d'eux, ou l'avocat produit un rival sans contradiction directe et de score comparable | ≤ 45 % | ≈ 45-50 % |

Si un même rival sort premier chez au moins deux résolveurs, il fera l'objet de son propre test (sa vie mène-t-elle quelque part dans la chasse ?) avant toute révision de `00`.

## Biais connus, non corrigeables

- Les modèles savent que Bayard est surnommé « le dernier chevalier », et ce mot figure dans le texte de l'énigme 11 et dans les FAQ. Le test contrôle l'ignorance d'Avalon, pas celle de Bayard.
- Les trois résolveurs sont le même modèle avec le même savoir : leurs erreurs sont corrélées. Les trois méthodes d'entrée différentes ne corrigent qu'en partie.
- Le dossier contient les questions des joueurs, qui ont leurs propres hypothèses ; seules les réponses de l'auteur font foi.
