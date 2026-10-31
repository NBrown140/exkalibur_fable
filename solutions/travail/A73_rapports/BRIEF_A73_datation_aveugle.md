# Brief — dater le parchemin d'Exkalibur

## Le contexte

Exkalibur est une chasse au trésor arthurienne lancée en 2025. Le matériel comprend un parchemin de douze énigmes calligraphiées précédées d'un préambule (« Amis aventuriers »), une planche de douze enluminures et une carte de l'Europe médiévale. Un narrateur unique parle à la première personne. Dans la fiction du jeu, c'est lui qui a écrit le parchemin, à une date précise.

L'auteur des énigmes a répondu à près de 2 000 questions de joueurs dans huit vidéos de FAQ, rassemblées dans `faq_auteur.txt` :

- FAQ 1 à 7 : une ligne par question-réponse, au format `FAQnn-mmm | Q: … | R: …` ;
- FAQ 8 : une phrase par ligne, au format `FAQ08-L<n>`, les questions et les réponses alternant.

L'auteur ne ment pas, mais refuse souvent de répondre (« NRP »). Seules ses réponses font foi : les questions des joueurs contiennent leurs propres hypothèses. Distingue toujours « oui », « non », NRP et les réponses évasives. Quand l'auteur ne répond qu'à une partie d'une question, ne lui prête pas le reste.

Les textes du parchemin sont dans `textes_parchemin.md`, mot pour mot.

## Ta mission

Dater la rédaction du parchemin, aussi précisément que possible : d'abord une fenêtre (borne basse, borne haute), puis la meilleure année, puis, si tu y arrives, le jour.

## Règles strictes

1. Ne lis que les fichiers du dossier `dossier/` cités ici (`BRIEF_datation.md`, `textes_parchemin.md`, `faq_auteur.txt`). Ne cherche aucun autre fichier sur la machine.
2. Le web sert seulement à vérifier des faits historiques datables : dates de construction, de découverte, de publication, de traduction, d'événements. Il est interdit de chercher la chasse elle-même : aucune recherche ni aucune page sur Exkalibur, sur une chasse au trésor du Puy du Fou, sur Étienne Picand ou Unsolved Hunts, ni aucun forum, Discord ou dépôt de joueurs. Si une telle page apparaît dans un résultat, ne l'ouvre pas, ne t'en sers pas, et signale-le.
3. **Ne pars jamais d'un candidat narrateur.** La date doit sortir des lignes du texte et des réponses de l'auteur, pas d'une biographie choisie d'avance. Ne fais aucune recherche web sur une personne pour tester l'hypothèse « c'est le narrateur ». À la fin seulement, dans une section à part, tu peux dire quelles personnes connues sont liées à la date que tu as trouvée.
4. Tu peux résoudre en partie une énigme si c'est nécessaire pour dater une ligne. Dis alors ce que tu as supposé, et note la solidité de cette supposition.
5. L'auteur tolère de « légers anachronismes ». Une borne tirée d'un seul objet est fragile : dis-le.

## Ce que tu rends

Un fichier `rapports/<ton identifiant>.md`, en français, avec :

1. **Résultats en bref** : la fenêtre [borne basse, borne haute] ; la meilleure année avec sa probabilité ; la meilleure date au jour près si tu en as une, avec sa probabilité ; la ligne du texte qui, selon toi, permet de dater (FAQ07-090).
2. **Les réponses de l'auteur sur la date et la rédaction**, avec leurs identifiants et des citations courtes.
3. **Les bornes** : chaque élément datable du texte, la borne qu'il donne, sa source, et sa solidité.
4. **La date particulière** : comment tu passes de la fenêtre à l'année, puis au jour, et ce qui reste incertain.
5. **À part : les personnes liées à cette date**, sans t'en servir pour revenir sur la date.
6. **Les incidents** : toute recherche ou page qui a touché la chasse, ou tout doute sur le respect des règles.

---

## Prompts des sessions (lancées par `claude -p --model claude-fable-5-1` depuis un dossier aveugle séparé de celui d'A72)

### A73a

```text
Lis dossier/BRIEF_datation.md et suis-le à la lettre. Ton identifiant est A73a ; écris ton rapport dans rapports/A73a.md.

Ta méthode d'entrée, imposée : ligne par ligne. Parcours chacun des douze textes et le préambule dans dossier/textes_parchemin.md, phrase par phrase, et relève tout ce qui est datable : un lieu, un monument, un objet, un événement, un texte, une tournure, une connaissance qui suppose une époque. Pour chacun, donne la borne basse ou haute qu'il impose. Ensuite seulement, resserre la fenêtre avec les réponses de l'auteur dans dossier/faq_auteur.txt, puis cherche la ligne qui date et la date particulière.
```

### A73b

```text
Lis dossier/BRIEF_datation.md et suis-le à la lettre. Ton identifiant est A73b ; écris ton rapport dans rapports/A73b.md.

Ta méthode d'entrée, imposée : les FAQ d'abord. Commence par relever dans dossier/faq_auteur.txt toutes les réponses de l'auteur sur la date du parchemin, sa rédaction, le moment où le narrateur écrit, le jour de honte, le jour de gloire, le millénaire, l'époque, les anachronismes. Dresse la table de ces contraintes. Ensuite, cherche dans dossier/textes_parchemin.md la ligne qui permet de dater (FAQ07-090) et déduis la fenêtre, l'année, puis le jour si possible.
```

### A73c

```text
Lis dossier/BRIEF_datation.md et suis-le à la lettre. Ton identifiant est A73c ; écris ton rapport dans rapports/A73c.md.

Ta méthode d'entrée, imposée : les bornes. Établis la fenêtre la plus serrée possible à partir de ce que le parchemin suppose connu de son rédacteur : les monuments et leurs états (construits, achevés, détruits), les objets et leurs dates, les textes et leurs éditions ou traductions, les événements historiques nommés ou évoqués. Vérifie chaque date sur le web et note la solidité de chaque borne. Puis cherche, dans cette fenêtre, la date particulière que désignent les textes et les réponses de l'auteur (dossier/faq_auteur.txt).
```
