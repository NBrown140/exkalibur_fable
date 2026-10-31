# A73 — Dater le parchemin à l'aveugle : protocole et seuils (écrits le 29 octobre 2026, avant tout résultat)

## Pourquoi ce test

Le test A72 laisse le narrateur indécis : Bayard et Colomb ont environ un tiers chacun, et quelqu'un d'autre le dernier tiers. Notre date du parchemin, le 30 avril 1524, vient de Bayard (sa mort) et tourne donc en rond. Or l'auteur dit :

- qu'une des douze lignes de texte permet de dater le parchemin « avec une certaine précision » (FAQ07-090) ;
- que le parchemin a été écrit « à une date très particulière », reliée à un événement à cette date exacte (FAQ03-331, 04-101) ;
- que la datation est « très corrélée » au narrateur (FAQ04-033), avec qui elle a un point commun (FAQ03-370) ;
- qu'au moment de la rédaction, le jour de gloire n'était pas encore accompli (FAQ06-040), que le narrateur n'a pas vécu le jour de honte (FAQ06-095), et qu'il écrit en partie parce que son temps est compté (FAQ06-129).

Une datation obtenue sans partir d'un narrateur départage les deux candidats : Colomb meurt en 1506, Bayard en 1524.

## Dossier et sessions

- Même dossier qu'A72 : `textes_parchemin.md` (mot pour mot) et `faq_auteur.txt` (FAQ 1 à 8, « de la Savoie » masqué). Contrôle fait : la seule année entre 1400 et 1599 dans les FAQ est 1450, l'imprimerie « communément admise » (FAQ06-241).
- Une consigne propre, `BRIEF_datation.md`, mêmes règles qu'A72 (rien d'autre que le dossier ; web seulement pour des faits historiques datables ; jamais la chasse elle-même), plus une règle nouvelle : **ne jamais prendre un candidat narrateur comme point de départ**. La date doit sortir des lignes du texte et des réponses de l'auteur. À la fin seulement, et à part, la session peut dire quelles personnes connues sont liées à la date trouvée.
- Trois sessions `claude -p` (Fable 5.1), vierges de toute mémoire du projet, lancées depuis le scratchpad. Chacune a une méthode d'entrée différente :
  - **A73a — ligne par ligne** : relever dans chaque texte et dans le préambule tout élément datable (borne basse, borne haute), puis resserrer la fenêtre avec les réponses de l'auteur ;
  - **A73b — les FAQ d'abord** : relever toutes les réponses de l'auteur sur la date, la rédaction et les jours de honte et de gloire, puis chercher la ligne qui date ;
  - **A73c — les bornes** : établir les bornes les plus serrées par les monuments, objets, textes et traductions que le parchemin suppose connus, puis chercher la date particulière dans cette fenêtre.
- Chaque session rend : une borne basse et une borne haute justifiées, la meilleure année avec sa probabilité, la meilleure date au jour près si elle en trouve une, la ligne qui date selon elle, et à part, les personnes liées à cette date.
- Audit des sessions comme pour A72 : lectures hors dossier, recherches sur la chasse, et en plus toute recherche web qui part d'un nom de candidat narrateur avant d'avoir une date.

## Seuils, fixés avant les résultats

On note pour chaque session sa meilleure année A et sa fenêtre [B, H]. Colomb est mort le 20 mai 1506, Bayard le 30 avril 1524.

| Issue | Condition | Narrateur Bayard | Zone d'Avalon |
|---|---|---|---|
| **Pour Bayard** | Au moins deux sessions ont A entre 1507 et 1524, ou une borne basse B ≥ 1507 avec A ≤ 1524 | ≈ 50-55 % | ≈ 55 % |
| **Pour Colomb** | Au moins deux sessions ont A ≤ 1506 et une borne haute H ≤ 1506 | ≈ 25 % | ≈ 40 % |
| **Ni l'un ni l'autre** | Au moins deux sessions ont une borne basse B postérieure au 30 avril 1524 | ≤ 15 % | ≈ 35-40 % |
| **Dispersé** | Aucun des cas ci-dessus | ≈ 35 % (inchangé) | 45-50 % (inchangé) |

**Bonus**, à noter sans changer l'issue : une session qui trouve d'elle-même le 30 avril 1524, ou une date précise de la vie de Bayard ou de Colomb, sans être partie d'un narrateur. Si deux sessions désignent la même ligne de texte comme celle qui date, on le note aussi : c'est un signe que l'indice de FAQ07-090 a été trouvé.

## Biais connus

- Les sessions sont le même modèle avec le même savoir. Elles connaissent Bayard et Colomb ; la règle « pas de narrateur au départ » limite le biais sans l'effacer, et l'audit cherchera les recherches qui partent d'un nom.
- Plusieurs bornes possibles viennent de nos propres résolutions d'énigmes : la Table de Winchester repeinte vers 1516-1522 (énigme 5), la rose de l'Apocalypse de la Sainte-Chapelle vers 1485-1498 (énigme 8), la flèche de Lincoln tombée en 1548 (énigme 8). Elles ne figurent pas dans le dossier ; si une session les retrouve seule, c'est un résultat indépendant.
- L'auteur tolère de « légers anachronismes » (FAQ04-120) : une borne tirée d'un seul objet est fragile.
