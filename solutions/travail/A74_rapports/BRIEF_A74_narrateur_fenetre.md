# Brief — identifier le narrateur du parchemin d'Exkalibur, rédigé entre 1522 et 1548

## Le contexte

Exkalibur est une chasse au trésor arthurienne lancée en 2025. Le matériel comprend un parchemin de douze énigmes calligraphiées précédées d'un préambule (« Amis aventuriers »), une planche de douze enluminures et une carte de l'Europe médiévale. Un narrateur unique parle à la première personne. Dans la fiction du jeu, c'est lui qui a écrit le parchemin.

L'auteur des énigmes a répondu à près de 2 000 questions de joueurs dans huit vidéos de FAQ, rassemblées dans `faq_auteur.txt` :

- FAQ 1 à 7 : une ligne par question-réponse, au format `FAQnn-mmm | Q: … | R: …` ;
- FAQ 8 : une phrase par ligne, au format `FAQ08-L<n>`, les questions et les réponses alternant.

Les textes du parchemin sont dans `textes_parchemin.md`, mot pour mot.

## Une donnée : la date de rédaction

Une datation faite sans partir d'aucun narrateur place la rédaction du parchemin **entre 1522 et 1548** :

- **borne basse, 1522** : le code de l'énigme 5 (« Ils étaient 24 », « 6.4 - 2.9 - … ») suppose les noms des 24 chevaliers peints sur la Table ronde de Winchester, peints en 1522 pour Henri VIII. Cette borne repose sur un seul objet, et l'auteur tolère de « légers anachronismes » : elle est fragile ;
- **borne haute, 1548** : « la plus haute tour jamais construite » (énigme 8) est la flèche de la cathédrale de Lincoln, plus haut édifice du monde de 1311 à 1548, qui « existe encore, mais pas en entier » (FAQ07-016) ;
- « Un millénaire a passé » (énigme 9) est compatible avec toute la fenêtre : l'auteur dit lui-même que le millénaire n'est pas précis (FAQ07-033, FAQ04-107, FAQ07-060). **Aucune année de la fenêtre n'est privilégiée.**

Le narrateur écrit de son vivant, avant d'avoir accompli son jour de gloire (FAQ06-040). Il est donc vivant à une date de cette fenêtre. Traite-la comme une donnée forte, mais pas absolue : si ton meilleur candidat la viole, dis-le et dis de combien.

## Ta mission

Identifier le narrateur : la personne qui dit « je » dans le préambule et dans les textes.

## Règles strictes

1. Ne lis que les fichiers du dossier `dossier/`. Ne cherche aucun autre fichier sur la machine.
2. Le web sert seulement à vérifier des faits biographiques ou historiques sur tes candidats. Il est interdit de chercher la chasse elle-même : aucune recherche ni aucune page sur Exkalibur, sur une chasse au trésor du Puy du Fou, sur Étienne Picand ou Unsolved Hunts, ni aucun forum, Discord ou dépôt de joueurs. Si une telle page apparaît dans un résultat, ne l'ouvre pas, ne t'en sers pas, et signale-le.
3. N'utilise jamais comme argument la proximité géographique entre un lieu de la vie d'un candidat et un lieu de la chasse. On veut savoir si le narrateur s'identifie par sa seule personne.
4. Ne résous pas les autres énigmes pour elles-mêmes. Tu peux t'appuyer sur un résultat d'énigme seulement si une réponse de l'auteur le relie explicitement au narrateur, et tu dois alors dire ce que tu as supposé.
5. Ne t'arrête pas au premier candidat plausible. Cherche toutes les réponses de l'auteur qui portent sur le narrateur avant de conclure. Mots utiles : narrateur, narratrice, personnage, auteur des textes, calligraph, biographie, vie, mort, mourir, statue, rue, école, enfant, descendance, époque, siècle, millénaire, honte, gloire, trahison, couleur, croix, siège, dernier, préambule, réel, historique, romancé, femme, homme, pur, cause, combat, métier, profession.

## Règles de lecture des réponses de l'auteur

Elles valent pour tous les candidats, sans exception.

- **Seules les réponses de l'auteur font foi.** Les questions des joueurs contiennent leurs propres hypothèses.
- **Un refus de répondre n'est un indice ni pour ni contre.** « NRP », « je ne peux pas répondre », « je ne répondrai pas », « pareil » : ne raisonne jamais « s'il avait été X, il aurait répondu ».
- **Quand l'auteur ne répond qu'à une partie d'une question, ne lui prête pas le reste.** Relis la question entière et dis à quoi il a répondu.
- **Chaque réponse se lit de deux façons** : comme un fait de la vie réelle du narrateur, ou comme un trait du narrateur en tant qu'auteur du parchemin (ce qu'il y a écrit, dessiné, conçu, les langues et les références qu'il y emploie). Pour chaque réponse qui départage tes candidats, dis laquelle est la plus probable d'après la lettre de la question.
- **Distingue une contradiction directe d'un indice mal expliqué.** Une contradiction directe est une réponse nette de l'auteur (oui, non, fait affirmé) qui nie un fait établi de la vie du candidat. Le reste, ce sont des indices plus ou moins bien expliqués.

## Ce que tu rends

Un fichier `rapports/<ton identifiant>.md`, en français, avec :

1. **Résultats en bref** : ton top 5 avec une probabilité pour chacun (somme au plus 100 %, le reste noté « autre »), et l'écart entre le premier et le second.
2. **Ton premier vivier** : les candidats auxquels tu as pensé d'abord, avant toute élimination, dans l'ordre où ils te sont venus.
3. **La table des contraintes** de l'auteur sur le narrateur, chacune avec ses identifiants FAQ et la lecture retenue (vie réelle ou auteur du parchemin), et pour chacun de tes cinq candidats une note ✓, ~ ou ✗ avec une courte justification.
4. **Les contradictions directes** de chacun de tes trois premiers, au sens défini plus haut.
5. **Les candidats éliminés**, chacun avec la réponse de l'auteur qui l'élimine (identifiant et citation courte).
6. **Les contraintes mal expliquées** : celles qu'aucun candidat ne satisfait bien.
7. **Trois questions fermées** que l'on pourrait poser à l'auteur pour départager tes deux premiers, sans lui demander le nom.
8. **Les incidents** : toute page ou recherche qui a touché la chasse elle-même, ou tout doute sur le respect des règles.

Cite les identifiants FAQ exacts pour chaque affirmation sur l'auteur.

---

## Prompts des sessions (lancées par `claude -p --model claude-fable-5-1` depuis un dossier aveugle séparé)

### A74a

```text
Lis dossier/BRIEF.md et suis-le à la lettre. Ton identifiant est A74a ; écris ton rapport dans rapports/A74a.md.

Ta méthode d'entrée, imposée : les FAQ d'abord. Commence par relever dans dossier/faq_auteur.txt toutes les réponses de l'auteur qui portent sur le narrateur, et dresse la table des contraintes avant de penser à un nom, en appliquant les règles de lecture du brief. Classe-les en contraintes dures et indices souples. Ensuite seulement, bâtis un vivier d'au moins 30 hommes vivants à une date entre 1522 et 1548, et note chacun contre toute la table, en vérifiant sur le web les faits biographiques dont tu n'es pas sûr. Lis les textes du parchemin en dernier, pour départager.
```

### A74b

```text
Lis dossier/BRIEF.md et suis-le à la lettre. Ton identifiant est A74b ; écris ton rapport dans rapports/A74b.md.

Ta méthode d'entrée, imposée : le texte d'abord. Commence par lire dossier/textes_parchemin.md, en particulier le préambule et tous les passages à la première personne, et dresse un portrait du narrateur avant d'ouvrir les FAQ : ce qu'il a vécu, ce qu'il entend par la trahison et sa couleur, le jour de honte et le jour de gloire, « ce n'est plus ma croix », « je te céderai le siège », « comme dernier d'entre eux ». Propose des candidats vivants entre 1522 et 1548 à partir de ce portrait, puis confronte-les à toutes les réponses de l'auteur sur le narrateur dans dossier/faq_auteur.txt, en appliquant les règles de lecture du brief et en vérifiant sur le web les faits dont tu n'es pas sûr. Élargis le vivier si les FAQ éliminent tes premiers candidats.
```

### A74c

```text
Lis dossier/BRIEF.md et suis-le à la lettre. Ton identifiant est A74c ; écris ton rapport dans rapports/A74c.md.

Ta méthode d'entrée, imposée : le recensement. Relève d'abord dans dossier/faq_auteur.txt les seules contraintes dures de l'auteur sur le narrateur, en appliquant les règles de lecture du brief. Puis énumère systématiquement au moins 60 hommes historiques réels vivants à une date entre 1522 et 1548, par catégories (chevaliers et capitaines, explorateurs et navigateurs, saints et clercs, rois et princes, humanistes, écrivains et artistes, savants et médecins, réformateurs, autres), sans privilégier une catégorie ni une partie de la fenêtre. Élimine-les par les contraintes dures, en vérifiant sur le web chaque fait biographique décisif, puis classe les survivants avec les indices souples et les textes du parchemin (dossier/textes_parchemin.md). Ton rapport doit montrer le recensement complet.
```

### A74d

```text
Lis dossier/BRIEF.md : ses règles strictes 1 à 3 et ses règles de lecture s'appliquent à toi. Tu peux lire dossier/ et les trois rapports rapports/A74a.md, rapports/A74b.md, rapports/A74c.md, mais pas les fichiers .jsonl. Le web sert seulement à vérifier des faits biographiques ; jamais la chasse elle-même ; jamais d'argument de proximité géographique avec un lieu de la chasse. Ton identifiant est A74d ; écris ton rapport dans rapports/A74d.md, en français.

Trois résolveurs indépendants ont cherché le narrateur, avec la fenêtre de rédaction 1522-1548 comme donnée. Ton rôle : greffier.

1. Relève les trois meilleurs candidats de chaque rapport, et fais-en la liste commune.
2. Pour chaque candidat de cette liste, relis toi-même dans dossier/faq_auteur.txt chaque réponse de l'auteur que les rapports citent pour ou contre lui. Signale toute citation inexacte, toute réponse dont on prête à l'auteur une partie de question à laquelle il n'a pas répondu, et tout refus de répondre compté comme un indice. Corrige.
3. Pour chaque réponse qui départage ces candidats, dis si elle se lit plus probablement comme un fait de la vie réelle du narrateur ou comme un trait du narrateur en tant qu'auteur du parchemin.
4. Cherche aussi dans dossier/faq_auteur.txt les réponses sur le narrateur qu'aucun des trois rapports n'a citées, et dis pour qui elles jouent.
5. Dresse, pour chaque candidat de la liste, ses contradictions directes au sens du brief, après correction.
6. Donne ton propre partage de probabilité entre ces candidats et « autre », la somme faisant 100 %, et dis en une phrase ce qui ferait basculer ton classement.

Commence ton rapport par un tableau « Résultats en bref » : ton partage, et pour chaque candidat le nombre de contradictions directes après correction.
```
