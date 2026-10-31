# A73 — Dater le parchemin à l'aveugle : résultats (29 octobre 2026)

Protocole et seuils, écrits avant les résultats : `A73_datation_aveugle_protocole.md`. Consigne et prompts : `A73_rapports/BRIEF_A73_datation_aveugle.md`. Rapports : `A73_rapports/A73a_datation_aveugle_ligne_par_ligne.md`, `A73_rapports/A73b_datation_aveugle_faq_dabord.md`, `A73_rapports/A73c_datation_aveugle_bornes.md`.

## Résultats en bref

- **Les trois sessions convergent.** La ligne qui date est la même chez les trois : « Un millénaire a passé » (énigme 9). La fenêtre serrée est la même : **1522-1548**. La meilleure année est la même : **1542**, soit l'an 542 de Geoffroy de Monmouth plus mille ans. Aucune ne trouve de jour sûr.
- **Selon les seuils fixés avant, aucune issue n'est atteinte.** La meilleure année, 1542, tombe après la mort de Bayard, mais la borne basse, 1522, tombe avant. Les seuils n'avaient pas prévu une fenêtre qui chevauche 1524. La règle dit alors « inchangé » : **narrateur Bayard ≈ 35 %, zone d'Avalon 45-50 %.**
- **Ce que la fenêtre dit vraiment** :
  - **elle écarte Colomb**, mort en 1506, sauf anachronisme ;
  - **elle laisse Bayard au bord** : ses deux dernières années, sur une fenêtre de vingt-six ans centrée vers 1540 ;
  - **elle favorise un narrateur vivant dans les années 1530-1540.**
- Un calcul d'ordre de grandeur, donné à titre indicatif : Bayard reste vers 30 %, Colomb tombe vers 15 %, et « un autre » monte vers 55 %. Le chiffre de Bayard ne bouge presque pas ; c'est la part de Colomb qui passe à un narrateur des années 1530-1540.

## 1. Ce qui a été fait

- Même dossier qu'A72 (textes mot pour mot, FAQ 1 à 8), copié dans un dossier séparé, sans les rapports A72 qui nomment Bayard et Colomb. Consigne propre, avec une règle nouvelle : ne jamais partir d'un candidat narrateur.
- Trois sessions `claude -p` (Fable 5.1), vierges de toute mémoire du projet. Méthodes d'entrée : A73a ligne par ligne, A73b les FAQ d'abord, A73c les bornes.
- Audit : aucune lecture hors du dossier ; aucune recherche sur la chasse ; **aucune recherche web partie d'un nom de narrateur**. Les seules requêtes contenant « Avalon » portent sur l'année que Geoffroy de Monmouth donne à la blessure d'Arthur.
- Coût indiqué : 26,05 $ (A73a 6,50 ; A73b 6,72 ; A73c 12,83).

## 2. Les résultats

| | Ligne qui date | Fenêtre serrée | Meilleure année | Jour |
|---|---|---|---|---|
| A73a (ligne par ligne) | « Un millénaire a passé » (énigme 9), encadrée par « la plus haute tour » (énigme 8) | 1522-1548 | 1542 (25 % ; 1537-1547 : 65 %) | aucun |
| A73b (FAQ d'abord) | « Un millénaire a passé » (énigme 9) | 1522-1820, plus vraisemblablement 1530-1560 | 1542 (20 %) | aucun |
| A73c (bornes) | « Un millénaire a passé » (énigme 9) ; la tour pour la borne haute | 1522-1548 (large : 1450-1548) | 1542 (15 % ; 1535-1548 : 60 %) | Jeudi saint 6 avril 1542 (≈ 5 %) |

Les trois sessions ont retrouvé seules les deux bornes que nos propres solutions donnaient :

- **la borne basse, 1522** : le code de l'énigme 5 (« Ils étaient 24 », chiffre.lettre) suppose les noms des chevaliers peints sur la Table ronde de Winchester, peinture datée de 1522 pour Henri VIII. C'est une borne tirée d'un seul objet, et l'auteur tolère de « légers anachronismes » (FAQ04-120) ;
- **la borne haute, 1548** : la flèche de Lincoln, « la plus haute tour jamais construite », tombe en 1548 ; elle « existe encore, mais pas en entier » (FAQ07-016).

L'indice de FAQ07-090 est trouvé par les trois : c'est la ligne du « millénaire ». L'auteur l'appelle d'ailleurs « une aide temporelle » (FAQ06-194) et un « indice clé » (FAQ06-024).

## 3. Les limites de la date de 1542

- **Le « millénaire » n'est pas précis**, et l'auteur le dit : « si j'avais voulu être précis, j'aurais pu dire mille ans » (FAQ07-033), « on n'est pas à une vache près » (FAQ04-107), seulement 900 ans, « vous commencez à vous éloigner » (FAQ07-060). Les trois sessions citent ces réponses, mais centrent quand même leur estimation sur mille ans exactement. Un parchemin écrit en 1524 est à 982-987 ans de Camlann : l'écart ne vaut pas les 100 ans que l'auteur juge excessifs. **La ligne du millénaire ne départage donc pas 1524 de 1542 ; c'est la fenêtre 1522-1548 qui porte l'information.**
- **La borne de 1522 tient à un seul objet.** Si la Table de Winchester est un « léger anachronisme », Colomb revient.
- **Aucun jour n'est trouvé** : sans le narrateur, le texte ne donne pas la « date très particulière » (FAQ03-331), ce qui s'accorde avec FAQ04-033 (« la datation est très corrélée à son narrateur »).

## 4. Ce que ça change

Avant ce test : Bayard ≈ 1/3, Colomb ≈ 1/3, autre ≈ 1/3 (A72). Ordres de grandeur des vraisemblances de la fenêtre 1522-1548 :

- **Bayard** : vivant au début de la fenêtre. La ligne du millénaire ne le pénalise pas, mais il est au bord d'une fenêtre centrée vers 1540 : environ 0,3.
- **Colomb** : seulement par anachronisme de la Table de Winchester : environ 0,15.
- **Un autre** : la part de ce groupe vivante entre 1522 et 1548 : environ 0,6.

Ce qui donne, à titre indicatif seulement, Bayard ≈ 30 %, Colomb ≈ 15 %, autre ≈ 55 %. La règle fixée avant dit « inchangé » ; le calcul dit presque la même chose pour Bayard. **Retenu : narrateur Bayard ≈ 30-35 %, zone d'Avalon 45-50 %, sans changement.**

Ce qui change, c'est la forme du doute : il passe de « Bayard ou Colomb » à « Bayard ou un homme vivant dans les années 1530-1540 ». Le premier nom de ce groupe dans les tests A72 est **Thomas More** : deuxième d'A72c avec 21 %, exécuté le 6 juillet 1535, soit 998 ans après Camlann (537), écrivant en prison en sachant son temps compté (FAQ06-129). Les autres noms qu'avancent les sessions (Ignace de Loyola, Jacques Cartier, Henri VIII) n'ont pas été testés. Ce n'est pas un résultat, c'est la piste que le test suivant devrait trancher.

## 5. Une correction pour `00`

FAQ06-095 : le narrateur **n'a pas vécu** le jour de honte. Or `00` (énigme 9) lit le jour de honte, entre autres, comme « la trahison de Bourbon », que Bayard a vécue (1523-1524). Cette lecture est contredite par l'auteur. Le Vendredi saint et Camlann restent compatibles.

## 6. Pour aller plus loin

1. **Le narrateur à l'aveugle, avec la fenêtre 1522-1548 comme donnée**, en reprenant le dispositif d'A72 et des seuils écrits avant. Il dirait si un narrateur des années 1530-1540 explique mieux les FAQ que Bayard.
2. **Une question fermée à l'auteur**, qui ne révèle pas le nom : « Le parchemin a-t-il été écrit avant 1530 ? » Oui garde Bayard ; non l'écarte.
