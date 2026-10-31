# A75 — Les trois premiers candidats et leurs problèmes ouverts : protocole et critères (écrits le 31 octobre 2026, avant tout résultat)

## Pourquoi ce test

Après A74, le greffier classe Bayard (40 %), Jean Parisot de La Valette (14 %) et Thomas More (5 %), et laisse un tiers à « un autre » parce que plusieurs réponses de l'auteur sont mal expliquées par chacun. L'utilisateur demande de chercher à résoudre les problèmes ouverts des trois premiers, dans l'espoir que l'un ressorte largement devant.

Une première version de ce protocole, écrite pour Bayard seul, a été abandonnée avant tout résultat : ses quatre enquêtes tournaient en sous-agents, qui voient la mémoire du projet (elle tient Bayard pour le narrateur), et sa consigne partait de « Bayard 55-60 % ». Elles ont été arrêtées sans avoir rien écrit.

## Dispositif

- **Trois candidats** : Pierre Terrail de Bayard (v. 1476-1524), Jean Parisot de La Valette (1494-1568), Thomas More (1478-1535). Colomb n'en fait pas partie : la fenêtre de rédaction 1522-1548 (A73) l'écarte, sauf anachronisme de la borne de 1522.
- **Quatre enquêtes identiques par candidat**, soit douze sessions :
  - **T1 — le lien avec le mythe d'Arthur** : FAQ06-031, 07-140, 04-116 et voisines ; recherche en texte intégral dans les sources anciennes de la vie du candidat ;
  - **T2 — la « gardienne de lumière » et le combat** : FAQ05-104 et voisines ; « trouvé son combat », « dernière longue bataille pour racheter ses fautes », « pas grand-chose à se reprocher », « donné sa vie pour sa cause », « actes lâches », la pureté consensuelle ;
  - **T3 — jour de honte, jour de gloire, date de rédaction**, avec la fenêtre 1522-1548 ;
  - **T4 — l'audit complet** : toutes les réponses de l'auteur sur le narrateur, notées ✓ / ~ / ✗.
- **Des sessions vierges** (`claude -p`, Fable 5.1), lancées depuis un dossier du scratchpad, sans mémoire du projet ni git. Chaque session ne connaît que son candidat. Elle ne sait ni quels sont les deux autres, ni quel candidat le projet préfère. Elle a le même dossier que pour A74 (textes mot pour mot, FAQ 1 à 8 avec un mot masqué, fenêtre 1522-1548 et règles de lecture d'A74), et la même consigne que les autres, au nom près.
- **Enquête à charge et à décharge** : la consigne dit que la session n'est pas l'avocat de son candidat, et qu'un « non résolu » honnête vaut mieux qu'une résolution forcée.
- **Un greffier final**, vierge lui aussi. Il relit les douze rapports, vérifie dans les FAQ et dans les sources chaque fait et chaque citation qui sert à noter un problème « résolu » ou une contradiction directe, et applique les critères de la même façon aux trois.
- **Audit** des treize sessions comme pour A72-A74.

## Ce qui compte comme une résolution

Chaque problème de T1 à T3 reçoit l'une de ces notes :

- **Résolu** : un fait **documenté** dans une source de la vie du candidat ou dans une biographie de référence, qui répond **à la lettre** de la réponse de l'auteur, et qui est **spécifique**, c'est-à-dire qu'il ne conviendrait pas aussi bien à la plupart des hommes de la même époque et du même milieu.
- **Partiel** : un fait documenté mais générique ; ou spécifique mais attesté seulement par une source tardive ou légendaire ; ou une lecture qui demande une interprétation non triviale de la réponse de l'auteur.
- **Non résolu** : aucun fait documenté ne répond à la réponse de l'auteur.

Deux règles contre la fabrication de concordances :

- **Compter les essais** : pour chaque résolution, le nombre de lectures ou de pistes essayées avant de la trouver.
- **Contre-épreuve** : toute résolution « spécifique » est testée sur deux autres hommes de la même époque et du même milieu ; si elle leur va aussi bien, elle n'est que « partielle ».

Pour T2, la note qui compte est celle de la gardienne de lumière. Les autres points de T2 (racheter ses fautes, donné sa vie, actes lâches, pureté) ne comptent que s'ils produisent une contradiction directe.

## Seuils, fixés avant les résultats

Après le greffier, un candidat est **largement devant** si :

1. il n'a **aucune contradiction directe** ;
2. **au moins deux de ses trois problèmes** (T1, T2, T3) sont **résolus** ;
3. chacun des deux autres a **au moins une contradiction directe**, ou **au plus un problème résolu**.

| Issue | Narrateur Bayard | Zone d'Avalon |
|---|---|---|
| Bayard largement devant | ≈ 65-70 % | ≈ 60-65 % |
| La Valette ou More largement devant | ≈ 30 % | ≈ 40 % |
| Personne largement devant | 55-60 % (inchangé) | 55-60 % (inchangé) |

La zone suit P(zone) ≈ P(Bayard) × 0,8 + (1 − P(Bayard)) × 0,25, comme en A74.

## Biais connus

- Toutes les sessions sont le même modèle avec le même savoir. Bayard est plus connu en France et ses sources (*Loyal Serviteur*, Champier) sont faciles à trouver en ligne. Celles de More (Roper, ses œuvres) aussi. Celles de La Valette (Bosio, Balbi di Correggio, Vertot) sont surtout en italien et en anglais. Une différence de « résolutions » peut venir de l'accès aux sources ; le greffier devra le dire.
- La fenêtre 1522-1548 pénalise La Valette, dont le jour de gloire tombe en 1565 : c'est une donnée d'A73, pas une réponse de l'auteur.

## Modification du 31 octobre 2026, avant la lecture des rapports

Quatre sessions (T3 et T4 de Bayard et de More) ont buté sur la limite d'usage de Fable sans rien produire. À la demande de l'utilisateur, la fin de l'exercice passe sur Opus 5.5. Pour que chaque enquête soit faite par le même modèle pour les trois candidats, T3 et T4 sont relancées sur Opus pour les trois, La Valette compris ; ses versions Fable sont écartées et n'entrent pas dans la comparaison. T1 et T2 restent sur Fable pour les trois. Le greffier tourne sur Opus. Les critères et les seuils ne changent pas.
