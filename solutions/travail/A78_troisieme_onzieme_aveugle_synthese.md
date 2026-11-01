# A78 — Les troisième et onzième à l'aveugle : synthèse (31 octobre 2026)

Protocole et seuils : `A78_troisieme_onzieme_aveugle_protocole.md`, écrit avant tout résultat. Rapports, brief, consignes et feuille de résultats d'E1 à E11 : `A78_rapports/`. Les journaux `.jsonl` (≈ 20 Mo chacun) sont restés dans le scratchpad de la session.

## Contrôle de l'aveuglement

- Trois sessions `claude -p --model claude-opus-5-5 --effort max`, lancées depuis le dossier aveugle. Coût : 11,6 $, 12,6 $ et 13,1 $.
- Lectures de fichiers : le dossier, plus les sorties d'outil que chaque session a elle-même mises de côté dans son propre répertoire de session (chemin `-private-tmp-…-A78-aveugle/…`). Aucune lecture de notre mémoire ni du dépôt.
- Recherches web : aucune sur la chasse elle-même. A78b a même exclu « exkalibur » et « chasse » de ses requêtes. Pages ouvertes : Gutenberg (Marteau, tomes I et IV) et la page *Narcisse* du site des tapisseries ; A78c signale ce site par prudence, à cause du mot « CHASSE » de son adresse (c'est la *Chasse à la licorne*).

## Résultats

| Résolveur | Source de « Dieu sut se montrer favorable » | Lecture en tête | Chapitres III et XI de Marteau | Suite du top 5 |
|---|---|---|---|---|
| A78a, texte d'abord | **trouvée** (Marteau, t. I, p. 99) ; repère aussi le chapitre XIII dans E7 | **chemin de croix, 22 %** | absents ; les seules listes du roman envisagées (dix figures du mur, dix flèches) sont éliminées, faute de onzième | éléments de l'épée 11 %, franchissements du ruisseau 9 %, pierres d'un cercle 8 %, cadran 7 % |
| A78b, FAQ d'abord | non trouvée | **chemin de croix, 32 %** | absents | places de la Cène 7 %, apôtres 7 %, franchissements 6 %, Rosaire 4 % |
| A78c, recensement | **trouvée**, avec le chapitre XIII dans E7 et le soleil dans les cristaux de la fontaine | **chemin de croix, 35 %** | absents ; la phrase de Narcisse « désigne la nature de l'endroit (une fontaine ou un ruisseau enchantés, sous le soleil du matin), et non la série » | apôtres 7 %, étoiles 7 %, Rosaire 5 %, cercle de pierres 4 % |

Le chemin de croix est en tête chez les trois résolveurs, pour les mêmes raisons : « tombée par trois fois » renvoie aux trois chutes (stations III, VII et IX ; la III est la première) ; les titres 3 et 11 sont deux paroles de la Passion (Jn 19) ; l'enluminure 11 montre trois croix sur une colline et un chemin de pierres en croix ; un 13e existe (la descente de croix), un 16e non ; on marche sur un chemin de croix ; l'écharde est possible au 11e (le clouage sur la croix). Ses faiblesses, notées par les trois : les 14 stations sont fixées en 1731, après Bayard ; aucune règle ne transforme deux stations en deux points à dix stades ; la Via Dolorosa réelle mesure environ 600 m.

## Verdict selon les seuils écrits d'avance

**Échec trouvable.** La source S est trouvée par deux résolveurs, mais la lecture R est absente du top 5 des trois. Conséquences prévues par le protocole :

- « Les troisième et onzième sont les chapitres III et XI de Marteau » : **45 % → 30 %**.
- La lecture rivale, première chez les trois résolveurs, est le chemin de croix. Elle doit être testée sur les données (anneau, ruisseau, jonction) **avant toute révision de `00`**.

## Ce que cela dit de la solution

1. **Le *Roman de la Rose* reste la source sûre de la scène, pas forcément de la série.** Deux lecteurs indépendants qui trouvent la citation y lisent l'endroit : l'eau qui brille au soleil du matin, la source sous le pin. Cela appuie « le onzième est l'eau éclairée », pas « les rangs sont des chapitres ».
2. **La géométrie de K7 ne dépend pas de la série.** Elle repose sur « le troisième est à la porte » (l'épée, « aux portes d'Avalon ») et sur l'anneau de dix stades. Une lecture « chemin de croix » qui pose la première station à la porte (le prétoire) et la troisième juste après donnerait le même départ. Elle reste à écrire et à tester.
3. **Le chemin de croix n'a toujours pas de règle de placement.** Les stations à pas égal sur un rayon et les calques de la Via Dolorosa ont été testés par le laboratoire et sont au niveau du hasard (`stations_origines_osm`, rapports A64, A70). Le seul moyen de le rendre testable est un chemin de croix réel aux stations numérotées près d'Avalon. Le rapport A64 n'en a pas trouvé à 18 km, mais six croix de chemin sont recensées par OSM autour de Saint-Maximin, dont trois dans le village. Elles sont à relever sur le terrain (point V20 de `../carte_terrain/E12_K7_validations_terrain.pdf`).
4. **K7 reste à 30 %** jusqu'au test de la lecture rivale : rien dans A78 ne touche la porte, l'anneau ou le ruisseau.

## Biais

- Les trois résolveurs sont le même modèle : la convergence sur le chemin de croix est en partie corrélée.
- La feuille de résultats d'E1 à E11 vient de nous.
- Le brief parle de « séries ou ensembles ordonnés » et de « positionner par rapport à un point de départ » : il oriente vers des séries.
- Nos propres sessions ont trouvé les chapitres III et XI en connaissant déjà la zone, la porte et K7 ; A78 confirme que cette lecture ne s'impose pas à un lecteur neuf.
