# A74 — Le narrateur à l'aveugle, dans la fenêtre 1522-1548 : protocole et seuils (écrits le 31 octobre 2026, avant tout résultat)

## Pourquoi ce test

- A72 (narrateur à l'aveugle) laisse trois parts à peu près égales : Bayard, Colomb, un autre.
- A73 (datation à l'aveugle) place la rédaction entre 1522 (noms de la Table de Winchester, énigme 5) et 1548 (chute de la flèche de Lincoln, énigme 8). Colomb, mort en 1506, en sort sauf anachronisme. Bayard, mort le 30 avril 1524, n'y est vivant que deux ans. Le doute passe à « Bayard ou un homme vivant dans les années 1530-1540 ».

Ce test refait l'identification à l'aveugle avec la fenêtre comme donnée. Il dit si un narrateur de la fenêtre explique mieux les réponses de l'auteur que Bayard.

## Dispositif

- **Un dossier séparé**, sans aucun rapport A72 ni A73 : les textes du parchemin mot pour mot, les FAQ 1 à 8 (« de la Savoie » masqué), et une consigne propre.
- **La fenêtre est donnée avec ses sources et sa fragilité** : borne basse tirée d'un seul objet (la Table de Winchester), borne haute de la flèche de Lincoln ; le « millénaire » compatible avec toute la fenêtre, puisque l'auteur dit qu'il n'est pas précis (FAQ07-033, 04-107, 07-060). Aucune année n'est privilégiée, et rien n'est dit d'un candidat.
- **Des règles de lecture tirées des erreurs d'A72**, valables pour tous les candidats :
  - un refus de répondre n'est un indice ni pour ni contre ;
  - quand l'auteur ne répond qu'à une partie d'une question, on ne lui prête pas le reste ;
  - chaque réponse se lit de deux façons, la vie réelle du narrateur ou le narrateur en tant qu'auteur du parchemin, et on dit laquelle est la plus probable.
- **Trois résolveurs** `claude -p` (Fable 5.1), vierges de toute mémoire du projet, lancés depuis le scratchpad, chacun avec une méthode d'entrée :
  - **A74a** — les FAQ d'abord ;
  - **A74b** — le texte d'abord ;
  - **A74c** — le recensement d'au moins 60 hommes vivants à un moment entre 1522 et 1548.
- **Puis un greffier, A74d**, vierge lui aussi. Il lit les trois rapports, relit dans les FAQ chaque réponse citée pour ou contre les trois meilleurs candidats, corrige les lectures fautives, dresse la liste des contradictions directes de chacun et donne son propre partage.
- **Audit** des quatre sessions : lectures hors du dossier, recherches sur la chasse, recherches qui partiraient d'un argument de proximité géographique.

## Seuils, fixés avant les résultats

Le verdict combine le classement des trois résolveurs et le partage du greffier, pour ne pas reposer sur des lectures non vérifiées comme en A72.

| Issue | Condition | Narrateur Bayard | Zone d'Avalon |
|---|---|---|---|
| **Bayard confirmé** | Bayard premier chez au moins deux résolveurs, **et** premier chez le greffier avec au moins 40 % | ≈ 55-60 % | ≈ 55-60 % |
| **Un rival confirmé** | Un même rival premier chez au moins deux résolveurs, **et** premier chez le greffier, Bayard à 20 % ou moins chez le greffier | ≈ 15 % | ≈ 35 % |
| **Indécis** | Aucun des deux cas | 30-35 % (inchangé) | 45-50 % (inchangé) |

La correspondance avec la zone suit P(zone) ≈ P(Bayard) × 0,8 + (1 − P(Bayard)) × 0,25. Le coefficient 0,8, plus bas que le 0,9 de l'audit, tient compte de FAQ07-051 (pas de correspondance générale entre la biographie du narrateur et la quête).

**Si un rival est confirmé**, il passe le même test que Colomb en A72 : un lieu de sa vie tombe-t-il sur un point ou un tracé de la chaîne E1-E11 ? On ne touche à `00` qu'après.

**À noter sans changer l'issue** : la présence de Bayard dans le premier vivier de chaque résolveur ; le traitement de Bayard au bord de la fenêtre (vivant en 1522-1524) ; le nom des rivaux qui reviennent chez plusieurs résolveurs.

## Biais connus

- Les quatre sessions sont le même modèle avec le même savoir ; les trois méthodes d'entrée ne corrigent qu'en partie.
- La fenêtre elle-même vient de sessions du même modèle (A73). Si la borne de 1522 est un anachronisme toléré par l'auteur, la fenêtre est fausse à sa base.
- Donner la fenêtre peut pousser les résolveurs vers les années 1530-1540 et contre Bayard, vivant seulement au début. La consigne dit qu'aucune année n'est privilégiée ; l'audit vérifiera comment chaque rapport traite le bord de la fenêtre.
