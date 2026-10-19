# A44 — Angles entre points validés, vus de Saint-Palais (et de Winchester)

Rédigé le 19 octobre 2026. Script : `scripts/a44_angles_points_valides.py` (geographiclib WGS84, `uv run --with geographiclib --with numpy python -I`). Coordonnées reprises de la solution finale et des scripts A20/A36 ; N = 31 points : Saint-Palais, Winchester, Tintagel, Silchester, Westminster, Tour de Londres, Battle, Sainte-Chapelle, Payns, Chartres, Eilean Donan, Machrie Moor, Urquhart, León, Rennes-le-Château, Montségur, Foix, Valence, Stonehenge, Carnac, Clairvaux, Cîteaux, Cluny, Clermont, Lincoln, Lorient, Rennes, Paimpont, Camors, Chartreuse, « tombeau de Pyrène ».

**Cibles :** 65°, 25°, 115° (tolérance ±0,3° ; la tolérance de l'énoncé est ±0,6°). **Hasard :** 1 000 jeux de 29 points tirés uniformément dans la boîte lat/lon des vrais points, Saint-Palais et Winchester fixés, même procédure exacte.

## 0. Verdict : rien ne ressort

| Famille | Essais | Coïncidences observées | Hasard (moy. ± σ, max) | P(hasard ≥ obs) |
|---|---|---|---|---|
| (a) séparation angulaire de deux points vue de Saint-Palais | 435 | 5 | 4,8 ± 2,3 (13) | 0,52 |
| (a') idem vue de Winchester | 435 | 4 | 4,2 ± 2,1 (12) | 0,60 |
| (b) angle au sommet, tous triplets (sommet quelconque) | 13 485 | 159 | 149 ± 14 (195) | 0,25 |
| (c) azimut de chaque droite ordonnée vs méridien (65° ou 25°) | 930 | 16 | 11,1 ± 3,3 (25) | 0,10 |
| (d) angle sous-tendu par E10 (Eilean Donan–Machrie Moor) | 29 sommets | 0 | — | — |

Total : environ 15 300 essais, 184 coïncidences à ±0,3°, pour ≈ 175 attendues. Les familles (a), (a'), (b) sont exactement au niveau du hasard. (c) est un peu haut (16 contre 11) mais à P = 0,10 et sans lecture possible (voir 3). Aucun résultat retenu.

## 1. Les coïncidences vues de Saint-Palais (famille a), les 5 seules

| Paire (sommet = Saint-Palais) | Angle | Lecture |
|---|---|---|
| Tintagel / Battle | 25,05° | Aucune : deux points d'une même chasse, mais Battle est à 3° de l'axe de Tintagel et sans rapport avec « le dernier chevalier ». |
| Battle / Carnac | 25,21° | Aucune. |
| Sainte-Chapelle / Cîteaux | 24,75° | Aucune. |
| Rennes-le-Château / Camors | 114,72° | Aucune. |
| Clermont / Camors | 65,23° | Aucune (Camors = croisée garde × royaume, Clermont = 1er C : angle à Saint-Palais sans signification géométrique). |

Vue de Winchester : Battle/RLC 65,20°, Payns/Paimpont 64,71°, Lorient/Chartreuse 65,29°, Lorient/Pyrène 24,71°. Rien d'interprétable.

## 2. Triplets (b) : les plus tentants, à ±0,1° et sommet Saint-Palais

Tintagel–Battle 25,05° ; Machrie Moor–Westminster 24,98° ; Urquhart–Clairvaux 24,97° ; Valence–Payns 25,05° ; Paimpont–Carnac 64,95°. Ce sont des paires sans lien textuel. Avec 13 485 triplets, 159 hits sont banals (taux de 1,2 %, celui du hasard : 2 × 0,6° × 3 cibles / 180° ≈ 1,2 %).

## 3. Droites et méridien (c)

La seule ligne issue de Saint-Palais proche de 65° est Saint-Palais → Chartreuse (cap 65,08°) : c'est la traversée d'E11 elle-même (la Grande-Chartreuse est à 0,4 km de la droite vers Avalon). Circulaire : elle utilise l'arrivée, pas une dérivation. Les autres hits (15) sont des azimuts de départ d'une droite entre deux points quelconques, sans que la droite appartienne à la chasse ; A20 avait déjà testé les 18 droites réelles (épée, quillons, chemin royal, déroute de Conan, garde) : 9 hits pour 9,3 attendus. Je ne l'ai pas refait.

## 4. Angle sous-tendu par E10 (d)

Eilean Donan–Machrie Moor (193,1 km, azimut 176,2°/356,4°) vue de : Stonehenge 6,13° ; Winchester 6,59° ; Saint-Palais 1,34° ; Westminster 8,94° ; Chartres 5,08° ; Sainte-Chapelle 5,90°. Seul Urquhart donne un grand angle (70,0°) et Lincoln 15,4° : sans intérêt (Urquhart est à 80 km d'Eilean Donan). Aucun angle d'E10 n'est proche de 65°/25°/115°. L'azimut de la droite E10 (176,2°) donne 3,8° au méridien : rien.

## 5. Conclusion honnête

- Piste testée : ≈ 15 300 mesures (31 points, 4 familles). Taux observé = taux du hasard (1 000 simulations). Aucune coïncidence n'est à la fois significative et lisible dans « angle du dernier chevalier » ou « par rapport à un cercle ».
- Les points « validés » sont trop nombreux et trop répartis dans 12° de latitude pour que 65° (±0,6°, soit ≈ 1,3 % de la plage) ne sorte pas d'eux par pur hasard : on y trouve donc toujours des 65°.
- Seule remarque structurelle (déjà connue) : Chartreuse est sur le cap 65,08° depuis Saint-Palais, ce qui confirme la mesure, pas la dérivation.
- Confiance que l'angle vienne d'une séparation entre points validés : < 2 %.

## Fichiers
- `solutions/travail/A44_angles_points_valides.md` (ce rapport)
- `solutions/travail/scripts/a44_angles_points_valides.py` (copie du script ; l'original est dans le scratchpad de session, lancer sans argument = 1 000 simulations, `python -I a44.py 3` pour un test rapide)
