# A72 — Le narrateur à l'aveugle : résultats (28 octobre 2026)

Protocole et seuils, écrits avant les résultats : `A72_narrateur_aveugle_protocole.md`. Consigne et prompts : `A72_rapports/BRIEF_A72_narrateur_aveugle.md`. Rapports : `A72_rapports/A72a_narrateur_aveugle_faq_dabord.md`, `A72_rapports/A72b_narrateur_aveugle_texte_dabord.md`, `A72_rapports/A72c_narrateur_aveugle_recensement.md`, `A72_rapports/A72d_narrateur_aveugle_avocat.md`. Scripts : `scripts/a72_audit_sessions.py`, `scripts/a72_test_colomb.py`.

## Résultats en bref

- **Verdict selon les seuils fixés avant : échec.** Bayard n'est premier que chez un résolveur sur trois (A72c, 27 %, sans la marge exigée). Colomb est premier chez les deux autres (A72a 32 %, A72b 45 %).
- **La correction des lectures fautives ne change pas le verdict.** Après la relecture de l'avocat (A72d) et la vérification des rues dans la Base Adresse Nationale, Bayard et Colomb sont à égalité, environ un tiers chacun, et « un autre » garde le dernier tiers. Bayard reste sous le seuil de 45 %.
- **Narrateur Bayard : environ 35 %**, au lieu de 60-65 %. **Zone de la tour d'Avalon : 45-50 %**, au lieu de 65-70 %, comme le prévoit le protocole.
- **Test Colomb : négatif, mais peu probant.** Aucun lieu de sa vie n'est à moins de 100 km d'un point de la chaîne E1-E11. Mais l'auteur dit qu'il n'y a pas, en général, de correspondance entre la biographie du narrateur et la quête (FAQ07-051).

## 1. Ce qui a été fait

- **Le dossier aveugle** : les douze textes et le préambule mot pour mot, les FAQ 1 à 8 avec un seul mot masqué (« de la Savoie », FAQ03-307), et une consigne commune. Aucun résultat d'énigme n'y figure. Contrôle fait : aucune occurrence de Bayard, Terrail, Pontcharra, Isère, Hugues ou Lincoln dans les FAQ.
- **Des sessions séparées** (`claude -p`, Fable 5.1), lancées depuis un dossier du scratchpad. Contrôle fait avant : ni index de mémoire, ni git, ni mot sensible dans leur contexte. Les sous-agents de l'outil Agent, eux, reçoivent l'index de mémoire et le git status, qui nomment Avalon et Bayard : ils ne sont pas aveugles. **Les tests « aveugles » A36-A38 de l'énigme 11 ont été menés par sous-agents et sont donc probablement contaminés.**
- **L'audit des quatre sessions** : aucune lecture hors du dossier, aucune recherche sur la chasse elle-même. Trois requêtes contenaient « Pontcharra », pour vérifier les statues et les rues de Bayard ; aucun rapport n'en tire un argument de proximité.
- **Le coût indiqué** : 55,61 $ (A72a 16,28 ; A72b 11,14 ; A72c 21,09 ; A72d 7,10).

## 2. Les classements

| | 1er | 2e | 3e | Bayard dans le premier vivier |
|---|---|---|---|---|
| A72a (FAQ d'abord) | Colomb 32 % | Napoléon 16 % | Bayard 14 % | 14e sur 58 |
| A72b (texte d'abord) | Colomb 45 % | Bayard 15 % | Charles le Téméraire 5 % | 10e |
| A72c (recensement) | Bayard 27 % | Thomas More 21 % | Colomb 17 % | 1er |
| A72d (avocat, après relecture) | Colomb 33 % | Bayard 30 % | autre 37 % | — |

## 3. Ce que l'avocat a corrigé

Les deux rapports qui placent Colomb en tête reposent en partie sur des lectures que les FAQ ne permettent pas :

- **FAQ05-009** : l'auteur répond « oui, il l'a fait » à la première moitié de la question, mais jamais que le jour de gloire « a changé la face du monde ». C'était l'argument central pour 1492.
- **Des refus comptés comme des indices contre Bayard** (FAQ04-001 sur la langue maternelle, 07-289 sur la nationalité, 07-262, 07-228, 05-110, 04-187, 05-038, 05-158). Un refus n'est ni un oui ni un non, et à partir de la FAQ 7 l'auteur refuse toute question biographique (FAQ08-L309).
- **Les palindromes, les anagrammes, la Grèce antique et les langues apprises « pour les besoins de la chasse »** (FAQ08-L585, L957, L55, FAQ04-168) se lisent le plus probablement comme des traits du narrateur en tant qu'auteur du parchemin : le carré SATOR, les anagrammes du jeu, ηὕρηκα, le Styx. Ils ne départagent personne.
- **FAQ06-031**, omise par les trois rapports : le narrateur est « très attaché au mythe d'Arthur et au mythe de la chevalerie en général ». C'est la réponse la plus favorable à Bayard.
- **FAQ08-L131** (vérification faite ici) : l'auteur dit seulement que le jour de honte est « lié à un événement réel ». Il ne dit pas qu'il précède la naissance du narrateur, contrairement à ce qu'écrit A72a.
- **La descendance de Bayard** est établie : Jeanne, fille reconnue, mariée en 1525 à François de Bocsozel.
- **Les rues au prénom et au nom** (FAQ07-047), seule quasi-contradiction restante pour Bayard selon l'avocat, sont vérifiées dans la Base Adresse Nationale : rue Pierre Bayard (Alençon), rue Pierre de Bayard (Perpignan, Saint-Nazaire), quai Pierre Bayard (Chambéry), rue Pierre du Terrail Seigneur de Bayard (Béziers), impasse Pierre du Terrail (Charvieu-Chavagneux), places Pierre du Terrail (Pontcharra) et Pierre Terrail (La Chapelle-du-Bard). La quasi-contradiction tombe ; selon la règle de l'avocat, Bayard rejoint Colomb.

Ce qui reste, une fois ce ménage fait :

- **Pour Colomb** : « bienheureux » refusé seulement « au sens strict » (FAQ07-026 ; une cause de béatification a été ouverte en 1866), « racheter ses fautes » (FAQ06-087), l'aspect romanesque « en décorrélant de sa profession » (FAQ07-094), plusieurs métiers (FAQ08-L339), le ciel (FAQ07-241), les voiles, la boussole et « Terra incognita » dans les textes.
- **Pour Bayard** : la chevalerie (FAQ06-031), une pureté sans discussion (FAQ04-094, 06-116, 07-235, 04-103), « donné sa vie pour sa cause » au sens propre et « actes lâches » (FAQ06-128, 07-119), le « dernier chevalier » (FAQ07-222), le siège, la croix et le « dernier d'entre eux » du préambule.
- **Pour aucun des deux** : la « gardienne de lumière » perdue par le combat d'une vie (FAQ05-104), le prix chiffré et coloré d'une trahison (FAQ07-022, 05-129, 06-095), l'ordre rédaction puis jour de gloire (FAQ06-040, 06-129). C'est pourquoi « un autre » garde un tiers.

## 4. Le test Colomb

Prévu par le protocole, puisque Colomb est premier chez deux résolveurs. Les lieux de sa vie (Calvi, Gênes, Palos, La Rábida, Moguer, Huelva, Séville, Valladolid, Santa Fe, Grenade, Cordoue, Salamanque, Barcelone, Lisbonne, Porto Santo, Baiona, Cadix, Sanlúcar, Burgos) ont été comparés aux 25 points et aux 9 tracés de la chaîne E1-E11.

- Le point le plus proche est Valladolid, à 126 km de León.
- Le seul tracé proche passe à 3,5 km de Burgos, mais sur le prolongement de l'énigme 11 en arrière de Saint-Palais, hors de la traversée.
- Pour comparaison, le château Bayard est à 1,15 km de la tour d'Avalon, et à 0,27 km du tracé de l'énigme 11. Mais ce tracé a été mesuré vers lui : seule la distance de l'énigme 8 (Hugues d'Avalon) et le rapport 193,1 × π sont indépendants.

Ce négatif pèse peu. Selon l'auteur, il n'y a pas, « de façon générale », de correspondance entre la biographie exacte du narrateur et la quête (FAQ07-051). Il a aussi refusé de dire si le narrateur est lié à un lieu à identifier, comme son lieu de naissance (FAQ08-L95-97).

## 5. Ce que ça change pour la zone

L'audit du 28 octobre écrivait P(zone) ≈ P(Bayard) × 0,9 + (1 − P(Bayard)) × 0,25. Deux réponses de l'auteur jouent en sens contraire sur le premier coefficient :

- **FAQ07-051** l'affaiblit : un narrateur Bayard n'oblige pas l'auteur à finir près de sa maison natale.
- **FAQ06-192** le soutient : une fois le narrateur identifié, son récit se déduit « principalement de sa biographie réelle », qui est « une information clé qu'il faut exploiter ».

Avec P(Bayard) ≈ 0,35 et un coefficient entre 0,75 et 0,9, la zone tombe entre 42 et 48 %. Ce qui ne dépend pas du narrateur reste : Lincoln et Hugues d'Avalon (énigme 8), la distance 193,1 × π au château Bayard à 0,02 %, et Bayard comme « dernier chevalier » dont le lieu confirme l'angle (FAQ 8), même s'il n'est pas le narrateur. Cet appui est en partie circulaire, puisque l'angle a été mesuré vers ce lieu. **La zone est retenue à 45-50 %, la valeur fixée par le protocole.**

## 6. Ce qui départagerait

Questions fermées jamais posées à l'auteur (vérifié dans les FAQ 1 à 8), qui ne révèlent pas le nom :

1. « Le narrateur est-il mort les armes à la main ? » (oui pour Bayard, non pour Colomb)
2. « Le narrateur a-t-il traversé un océan ? » (non pour Bayard, oui pour Colomb)
3. « Le parchemin est-il daté d'avant 1500 ? » Le parchemin se date par une ligne du texte (FAQ07-090), et sa date a un point commun avec le narrateur (FAQ03-370). Notre datation au 30 avril 1524 est tirée de Bayard : elle tourne en rond, et un test de datation à l'aveugle serait un autre moyen de trancher.

## 7. Limites

- Les quatre sessions sont le même modèle, avec le même savoir : leurs erreurs sont corrélées. Les méthodes d'entrée différentes ne corrigent qu'en partie, et l'avocat est le même modèle.
- La règle de seuil s'appliquait à des classements bâtis en partie sur des lectures fautives. La conclusion tient quand même, parce que le décompte corrigé donne le même résultat : Bayard autour d'un tiers, sous 45 %.
- Le dossier ne contenait pas les enluminures. L'auteur dit que le portrait est peint « selon son époque » (FAQ06-159), et A72a signale que l'œil rouge de l'enluminure 12, connu du vivant du narrateur (FAQ06-018), pourrait dater le narrateur.
