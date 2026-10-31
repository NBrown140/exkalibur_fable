# Brief — identifier le narrateur du parchemin d'Exkalibur

## Le contexte

Exkalibur est une chasse au trésor arthurienne lancée en 2025. Le matériel comprend un parchemin de douze énigmes calligraphiées précédées d'un préambule (« Amis aventuriers »), une planche de douze enluminures et une carte de l'Europe médiévale. Un narrateur unique parle à la première personne dans le préambule et dans plusieurs textes.

L'auteur des énigmes a répondu à près de 2 000 questions de joueurs dans huit vidéos de FAQ. Elles sont dans `faq_auteur.txt` :

- FAQ 1 à 7 : une ligne par question-réponse, au format `FAQnn-mmm | Q: … | R: …` ;
- FAQ 8 : une phrase par ligne, au format `FAQ08-L<n>`, les questions et les réponses alternant.

L'auteur ne ment pas, mais refuse souvent de répondre (« NRP » : ne peut pas répondre). Les questions des joueurs contiennent leurs propres hypothèses : seules les réponses de l'auteur font foi. Distingue toujours « oui », « non », NRP et les réponses évasives ; une réponse évasive n'est ni un oui ni un non.

Les textes du parchemin sont dans `textes_parchemin.md`, mot pour mot.

## Ta mission

Identifier le narrateur : la personne qui dit « je » dans le préambule et dans les textes.

## Règles strictes

1. Ne lis que les fichiers du dossier `dossier/`. Ne cherche aucun autre fichier sur la machine.
2. Le web sert seulement à vérifier des faits biographiques ou historiques sur tes candidats. Il est interdit de chercher la chasse elle-même : aucune recherche ni aucune page sur Exkalibur, sur une chasse au trésor du Puy du Fou, sur Étienne Picand ou Unsolved Hunts, ni aucun forum, Discord ou dépôt de joueurs. Si une page sur la chasse apparaît quand même dans un résultat, ne l'ouvre pas, ne t'en sers pas, et signale-le dans ton rapport.
3. N'utilise jamais comme argument la proximité géographique entre un lieu de la vie d'un candidat et un lieu de la chasse. On veut savoir si le narrateur s'identifie par sa seule personne.
4. Ne résous pas les autres énigmes pour elles-mêmes. Tu peux t'appuyer sur un résultat d'énigme seulement si une réponse de l'auteur le relie explicitement au narrateur (par exemple à son époque), et tu dois alors dire ce que tu as supposé.
5. Ne t'arrête pas au premier candidat plausible. Cherche toutes les réponses de l'auteur qui portent sur le narrateur avant de conclure. Mots utiles pour chercher : narrateur, narratrice, personnage, auteur des textes, calligraph, biographie, vie, mort, mourir, statue, rue, école, enfant, descendance, époque, siècle, millénaire, honte, gloire, trahison, couleur, croix, siège, dernier, préambule, réel, historique, romancé, femme, homme, pur, cause, combat.

## Ce que tu rends

Un fichier `rapports/<ton identifiant>.md`, en français, avec :

1. **Résultats en bref** : ton top 5 avec une probabilité pour chacun (somme au plus 100 %, le reste noté « autre »), et l'écart entre le premier et le second.
2. **Ton premier vivier** : la liste des candidats auxquels tu as pensé d'abord, avant toute élimination, dans l'ordre où ils te sont venus.
3. **La table des contraintes** de l'auteur sur le narrateur, chacune avec son ou ses identifiants FAQ, et pour chacun de tes cinq candidats une note ✓, ~ ou ✗ avec une courte justification.
4. **Les candidats éliminés**, chacun avec la réponse de l'auteur qui l'élimine (identifiant et citation courte).
5. **Les contraintes mal expliquées** : celles qu'aucun candidat ne satisfait bien.
6. **Trois questions fermées** que l'on pourrait poser à l'auteur pour départager tes deux premiers, sans lui demander le nom.
7. **Les incidents** : toute page ou recherche qui a touché la chasse elle-même, ou tout doute sur le respect des règles.

Cite les identifiants FAQ exacts pour chaque affirmation sur l'auteur.

---

## Prompts des sessions (lancées par `claude -p --model claude-fable-5-1` depuis le dossier aveugle)

### A72a

```text
Lis dossier/BRIEF.md et suis-le à la lettre. Ton identifiant est A72a ; écris ton rapport dans rapports/A72a.md.

Ta méthode d'entrée, imposée : les FAQ d'abord. Commence par relever dans dossier/faq_auteur.txt toutes les réponses de l'auteur qui portent sur le narrateur et dresse la table des contraintes avant de penser à un nom. Classe-les en contraintes dures (un « non » ou un fait net) et indices souples. Ensuite seulement, bâtis un vivier d'au moins 30 candidats et note chacun contre toute la table, en vérifiant sur le web les faits biographiques dont tu n'es pas sûr. Lis les textes du parchemin en dernier, pour départager.
```

### A72b

```text
Lis dossier/BRIEF.md et suis-le à la lettre. Ton identifiant est A72b ; écris ton rapport dans rapports/A72b.md.

Ta méthode d'entrée, imposée : le texte d'abord. Commence par lire dossier/textes_parchemin.md, en particulier le préambule et tous les passages à la première personne, et dresse un portrait du narrateur avant d'ouvrir les FAQ : son époque, ce qu'il a vécu, ce qu'il entend par la trahison et sa couleur, le jour de honte et le jour de gloire, « ce n'est plus ma croix », « je te céderai le siège », « comme dernier d'entre eux », le « millénaire ». Propose des candidats à partir de ce portrait, puis confronte-les à toutes les réponses de l'auteur sur le narrateur dans dossier/faq_auteur.txt, en vérifiant sur le web les faits biographiques dont tu n'es pas sûr. Élargis le vivier si les FAQ éliminent tes premiers candidats.
```

### A72c

```text
Lis dossier/BRIEF.md et suis-le à la lettre. Ton identifiant est A72c ; écris ton rapport dans rapports/A72c.md.

Ta méthode d'entrée, imposée : le recensement. Relève d'abord dans dossier/faq_auteur.txt les seules contraintes dures de l'auteur sur le narrateur (époque, sexe, réalité historique, ce qui est nié). Puis énumère systématiquement au moins 60 personnages historiques réels de 1300 à 1700, par catégories (chevaliers et capitaines, explorateurs et navigateurs, saints et clercs, rois, reines et princes, écrivains et artistes, savants et inventeurs, autres), sans privilégier une catégorie. Élimine-les par les contraintes dures, en vérifiant sur le web chaque fait biographique décisif, puis classe les survivants avec les indices souples et les textes du parchemin (dossier/textes_parchemin.md). Ton rapport doit montrer le recensement complet.
```

### A72d

```text
Lis dossier/BRIEF.md : ses règles 1 à 3 s'appliquent à toi (ne lis que dossier/ et les trois rapports rapports/A72a.md, rapports/A72b.md, rapports/A72c.md ; pas les fichiers .jsonl ; web seulement pour des faits biographiques ; jamais la chasse elle-même ; jamais d'argument de proximité géographique avec un lieu de la chasse). Ton identifiant est A72d ; écris ton rapport dans rapports/A72d.md, en français.

Trois résolveurs indépendants ont cherché le narrateur. Leurs classements : A72a Colomb 32 %, Napoléon 16 %, Bayard 14 % ; A72b Colomb 45 %, Bayard 15 % ; A72c Bayard 27 %, Thomas More 21 %, Colomb 17 %. Les deux candidats de tête sont donc Christophe Colomb et Pierre Terrail de Bayard.

Ton rôle : avocat des deux côtés, puis greffier.

1. Plaidoyer pour Bayard : pour chaque réponse de l'auteur qui a servi à le pénaliser, cherche la lecture la plus favorable à Bayard qui reste honnête avec la lettre de la réponse et de la question posée.
2. Plaidoyer pour Colomb : même exercice pour chaque réponse qui a servi à le pénaliser.
3. Pour les deux, examine systématiquement deux lectures de chaque réponse de l'auteur : celle où elle décrit la vie réelle du narrateur, et celle où elle décrit le narrateur en tant qu'auteur du parchemin (ce qu'il y a écrit, dessiné ou conçu, la langue et les références du parchemin). Dis, d'après la question posée et le contexte de la FAQ, laquelle est la plus probable, réponse par réponse, pour toutes celles qui départagent les deux candidats.
4. Relis toi-même dans dossier/faq_auteur.txt chaque réponse citée par les trois rapports contre l'un des deux candidats, et signale toute citation inexacte ou toute lecture qui prête à l'auteur ce qu'il n'a pas dit (par exemple une partie de question à laquelle il n'a pas répondu).
5. Greffier : dresse pour chacun des deux la liste des contradictions directes qui restent après les deux plaidoyers. Une contradiction directe est une réponse de l'auteur qui nie un fait établi de la vie du candidat, pas une lecture forcée d'un indice vague. Donne ensuite ton propre partage de probabilité entre Bayard, Colomb et « autre », et dis ce qui le ferait basculer.
```
