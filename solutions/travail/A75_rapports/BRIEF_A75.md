# Brief — enquêter sur un candidat narrateur du parchemin d'Exkalibur

## Le contexte

Exkalibur est une chasse au trésor arthurienne lancée en 2025. Le matériel comprend un parchemin de douze énigmes calligraphiées précédées d'un préambule (« Amis aventuriers »), une planche de douze enluminures et une carte de l'Europe médiévale. Un narrateur unique parle à la première personne. Dans la fiction du jeu, c'est lui qui a écrit le parchemin. L'auteur dit que ce narrateur est une personne réelle.

L'auteur des énigmes a répondu à près de 2 000 questions de joueurs dans huit vidéos de FAQ, rassemblées dans `faq_auteur.txt` :

- FAQ 1 à 7 : une ligne par question-réponse, au format `FAQnn-mmm | Q: … | R: …` ;
- FAQ 8 : une phrase par ligne, au format `FAQ08-L<n>`, les questions et les réponses alternant. Pour une réponse de la FAQ 8, lis toujours les lignes autour pour retrouver la question.

Les textes du parchemin sont dans `textes_parchemin.md`, mot pour mot.

## Une donnée : la date de rédaction

Une datation faite sans partir d'aucun narrateur place la rédaction du parchemin **entre 1522 et 1548** :

- **borne basse, 1522** : le code de l'énigme 5 (« Ils étaient 24 », « 6.4 - 2.9 - … ») suppose les noms des 24 chevaliers peints sur la Table ronde de Winchester, peints en 1522 pour Henri VIII. Cette borne repose sur un seul objet, et l'auteur tolère de « légers anachronismes » : elle est fragile ;
- **borne haute, 1548** : « la plus haute tour jamais construite » (énigme 8) est la flèche de la cathédrale de Lincoln, plus haut édifice du monde de 1311 à 1548, qui « existe encore, mais pas en entier » (FAQ07-016) ;
- « Un millénaire a passé » (énigme 9) est compatible avec toute la fenêtre : l'auteur dit que le millénaire n'est pas précis (FAQ07-033, FAQ04-107, FAQ07-060). Aucune année de la fenêtre n'est privilégiée.

Le narrateur écrit de son vivant, avant d'avoir accompli son jour de gloire (FAQ06-040). Traite cette fenêtre comme une donnée forte, mais pas absolue : si ton candidat la viole, dis-le et dis de combien.

## Ta mission

Des tests précédents ont retenu ton candidat (nommé dans ton prompt) parmi les candidats sérieux au rôle de narrateur. Plusieurs réponses de l'auteur restent mal expliquées pour lui. Ton prompt t'indique le groupe de réponses sur lequel tu enquêtes.

**Tu enquêtes à charge et à décharge. Tu n'es pas l'avocat de ce candidat.** Un « non résolu » honnête vaut mieux qu'une résolution forcée. Si ton enquête montre que le candidat ne convient pas, c'est un bon résultat.

## Règles strictes

1. Ne lis que les fichiers du dossier `dossier/`. Ne cherche aucun autre fichier sur la machine.
2. Le web sert seulement à vérifier des faits biographiques ou historiques, et à lire les sources anciennes de la vie de ton candidat. Il est interdit de chercher la chasse elle-même : aucune recherche ni aucune page sur Exkalibur, sur une chasse au trésor du Puy du Fou, sur Étienne Picand ou Unsolved Hunts, ni aucun forum, Discord ou dépôt de joueurs. Si une telle page apparaît dans un résultat, ne l'ouvre pas, ne t'en sers pas, et signale-le.
3. N'utilise jamais comme argument la proximité géographique entre un lieu de la vie du candidat et un lieu de la chasse.
4. Ne résous pas les énigmes pour elles-mêmes.

## Règles de lecture des réponses de l'auteur

- **Seules les réponses de l'auteur font foi.** Les questions des joueurs contiennent leurs propres hypothèses.
- **Un refus de répondre n'est un indice ni pour ni contre.** « NRP », « je ne peux pas répondre », « je ne répondrai pas », « pareil » : ne raisonne jamais « s'il avait été X, il aurait répondu ».
- **Quand l'auteur ne répond qu'à une partie d'une question, ne lui prête pas le reste.** Relis la question entière et dis à quoi il a répondu.
- **Chaque réponse se lit de deux façons** : comme un fait de la vie réelle du narrateur, ou comme un trait du narrateur en tant qu'auteur du parchemin (ce qu'il y a écrit, dessiné, conçu, les langues et les références qu'il y emploie). Dis laquelle est la plus probable, d'après la lettre de la question.
- **Une contradiction directe** est une réponse nette de l'auteur (oui, non, fait affirmé) qui nie un fait établi de la vie du candidat. Le reste, ce sont des indices plus ou moins bien expliqués.

## Comment noter un problème

- **Résolu** : un fait **documenté** dans une source de la vie du candidat ou dans une biographie de référence, qui répond **à la lettre** de la réponse de l'auteur, et qui est **spécifique** : il ne conviendrait pas aussi bien à la plupart des hommes de la même époque et du même milieu.
- **Partiel** : un fait documenté mais générique ; ou spécifique mais attesté seulement par une source tardive ou légendaire ; ou une lecture qui demande une interprétation non triviale de la réponse de l'auteur.
- **Non résolu** : aucun fait documenté ne répond à la réponse de l'auteur.

Deux obligations :

- **Compter les essais** : pour chaque résolution, dis combien de lectures ou de pistes tu as essayées avant de la trouver.
- **Contre-épreuve** : teste toute résolution « spécifique » sur deux autres hommes de la même époque et du même milieu, que tu choisis. Si elle leur va aussi bien, elle n'est que « partielle ».

## Ce que tu rends

Un fichier `rapports/<ton identifiant>.md`, en français simple, phrases courtes, 220 lignes au plus :

1. **Résultats en bref** : les notes demandées dans ton prompt ; pour chaque note, le fait retenu et sa source, le nombre d'essais, le résultat de la contre-épreuve ; et la liste des contradictions directes trouvées, s'il y en a.
2. **Le détail** : les réponses de l'auteur relues avec leur question entière, les faits et leurs sources (citations courtes, chapitre ou page, URL).
3. **Les incidents** : toute page ou recherche qui a touché la chasse elle-même, ou tout doute sur le respect des règles.
