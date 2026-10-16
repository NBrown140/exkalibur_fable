# A11 — Recherche de la grande roche et de la souche dans les nuages de points LiDAR HD (ravins K1, K2, K4)

Travail du 15 octobre 2026. Question : les nuages de points LiDAR HD de l'IGN (et non plus seulement le MNT rastérisé à 1 m) permettent-ils de repérer, dans les ravins qui partent des carrefours K2 (45.42204, 6.04783), K1 (45.42337, 6.04166) et K4 (45.41707, 6.05150), la « grosse roche mouillée qui barre le passage » de l'énigme 12, puis la souche à 10 pas nord et 10 pas est ?

**Résultat net.** Le LiDAR ne montre **aucun bloc isolé** d'au moins 1 m de haut et de moins de 4 m de large posé dans le lit d'un des trois ravins avec un signal convaincant : les objets « solides » détectés près du thalweg sont des troncs, des buissons ou des bosses de 4 à 8 points sol, tous ambigus. En revanche, le profil en long du lit, calculé directement sur les points sol, montre des **marches rocheuses nettes** (cascades, ressauts de 2 à 4 m sur 3 m de long) qui sont, pour une roche « très difficile à manquer » au bord de l'eau, les candidats les plus crédibles. Le ravin de K1 est le mieux vu (5 points sol par m²) ; K2 et K4 sont sous résineux denses (1,4 à 1,8 point sol par m²) et le résultat y est moins sûr. Quatre marches sortent du lot : **K1 +205 m** (cascade de 3,6 m en lit rocheux ouvert, 400 points sol), **K1 +104 m** (ressaut de 2,8 m avec, à 5 m N / 9,5 m E, un objet de 1,4 m de haut et 1 m de large qui ressemble à une souche), **K1 +540/+570 m** (zone de cascade déjà repérée sur le MNT 1 m, précisée) et **K2 +92 m** (ressaut de 2,8 m, 111 m du carrefour K2). Aucune souche n'est identifiable avec certitude : à cette densité, une souche de 0,5 m ne donne que 1 à 3 points.

## 1. Données

- Produit : « LiDAR HD — nuages de points classés », IGN, mission **21LHD5QL2**, acquisition du **24 septembre 2021** (feuilles sur les arbres), classification automatique IGN_AUTO_V5, édition du 26 mars 2025, Lambert 93 / IGN69, format COPC-LAZ 1.4.
- Dalles téléchargées (1 km², sans clé) : `LHD_FXX_0937_6485`, `0937_6486`, `0938_6485`, `0938_6486` ; 25 à 33 millions de points par dalle (25 à 33 points/m² toutes classes). Index et URL obtenus par le flux WFS `IGNF_LIDAR-HD_METADONNEE:metadata` (attribut `url_npl`) sur `data.geopf.fr` ; l'ancien flux `IGNF_LIDAR-HD_TA:nuage-dalle` n'existe plus et la page `diffusion-lidarhd` répond 503. Attention : l'attribut `nombre_points` de ce flux est faux (il annonce 3,3 millions de points pour `0937_6486`, qui en contient 25,4).
- Classes présentes dans les bandes étudiées : 1 non classé, 2 sol, 3 végétation basse (0–50 cm), 4 végétation moyenne (50 cm–1,5 m), 5 végétation haute, 6 bâti, 64 sursol pérenne. Les classes 3/4/5 sont attribuées **par hauteur au-dessus du sol** : un bloc de 1 m est donc classé 4, un bloc de 2 m classé 5. On ne peut pas chercher les roches par leur classe.
- Densité de points sol dans la bande de 80 m autour du ruisseau : **K1 5,0 /m²** (ravin de feuillus, lit en partie ouvert), **K2 1,8 /m²**, **K4 1,4 /m²** (résineux denses). À 25 cm de maille, au mieux un quart des cellules (K1) et moins d'une sur dix (K4) contiennent un point sol : le MNT 25 cm est très majoritairement interpolé, ce qui interdit d'y lire des objets de moins de 1 m.

## 2. Méthode (scripts `travail/scripts/a11_lidar_extract.py`, `a11_lidar_analyse.py`, résultats `a11_lidar_report.json`)

1. **Bandes** : ±40 m autour de la ligne BD TOPO du ruisseau. K1 : tout le ravin (856 m) depuis le confluent avec le ruisseau de K2 jusqu'au hameau du cimetière. K2 : 200 m en amont et 500 m en aval du point le plus proche du carrefour (le ruisseau de K2 rejoint la tête du ravin de K1 à 212 m en aval : les 290 premiers mètres du ravin de K1 sont donc vus deux fois, ce qui sert de contrôle). K4 : 200 m en amont, 325 m en aval (fin du tronçon). 2,2 / 2,0 / 1,5 millions de points extraits.
2. **MNT sol 25 cm** : minimum des points de classe 2 par cellule, trous comblés par triangulation ; ombrage.
3. **Thalweg** : chemin de coût minimal dans les sections perpendiculaires (±22 m), déplacement latéral limité à 1,5 m par mètre, pour ne pas sauter d'une ravine à l'autre. Les abscisses `s` sont comptées le long de ce thalweg, positives vers l'aval. Pour K2 et K4, `s = 0` au point du ruisseau le plus proche du carrefour (58 m et 30 m). **Pour K1, `s = 0` est la tête du ravin (confluent) et le point le plus proche du carrefour K1 est `s = +393` (64 m)** : les marches à `s < 393` sont en amont du carrefour, celles à `s > 393` en aval.
4. **Profil du lit** : à chaque mètre, 10ᵉ percentile des points sol situés à moins de 1,5 m du thalweg (couverture : 95 % des stations pour K1, 85 % K2, 81 % K4). **Marche** = chute sur 3 m qui dépasse d'au moins 0,8 m la chute attendue d'après la pente médiane locale (30 m), appuyée par des points sol de part et d'autre. On note le nombre de points sol amont/aval et le déplacement latéral du thalweg dans la fenêtre (un fort déplacement peut créer une fausse marche).
5. **Objets** : points non-sol entre 0,3 et 3,5 m au-dessus du MNT lissé (5 m), regroupés en composantes de 25 cm. Un objet est « solide » (roche ou souche plutôt que buisson ou tronc) si : ≥ 80 % de derniers retours, ≥ 60 % des points dans les 70 cm du sommet (calotte), étalement vertical par cellule ≤ 0,7 m, peu de points entre le sommet et 3,5 m au-dessus (pas de tronc qui continue), et moins de 40 % des points sol attendus sous l'emprise (le laser ne traverse pas une roche). **Candidat roche** : solide, ≥ 8 points, 0,8–3,3 m de haut, 0,75–4 m de large, à ≤ 3 m du thalweg. On ajoute les **bosses du MNT sol** (résidu ≥ 0,7 m sur le lissage à 5 m, ≥ 3 points sol réels, ≤ 5 m de large) : une roche large est classée « sol » par l'IGN. « Barre le lit » = l'emprise de l'objet s'étend de part et d'autre du thalweg (≥ 0,5 m de chaque côté).
6. **Souche** : objet solide de 0,3–1,6 m de haut et 0,5–3 m de large à (7,5 m N, 7,5 m E) ± 3,5 m de la roche (pas de 0,75 m) ou à (14,8 m N, 14,8 m E) ± 4,5 m (pas de 1,48 m).
7. **Fouille** : vecteur roche → coffre de 10,2 m N et 12,9 m E (pas 0,75 m, cap 63,5°), ou 20,1 m N et 25,4 m E (pas 1,48 m).

Les figures (`images/lidar_*.png`) montrent pour chaque ravin l'ombrage 25 cm avec thalweg, marches (M, jaune) et objets (R, rouge), le profil en long, et pour les principaux candidats un zoom en plan (points colorés par hauteur) et une **vue de côté** le long du thalweg (points à ≤ 4 m du lit, par classe) qui permet de juger soi-même de la nature de l'objet.

## 3. Résultats

Les tableaux ci-dessous sont extraits de `a11_lidar_report.json` (12 marches les plus fortes et 8 objets les mieux notés par ravin). Les objets numérotés « bosse MNT » sont des reliefs du sol de 4 à 36 points ; les objets « objet » sont des amas de points non-sol.

### Marches du lit — K1

| N° | s (m) | Dist. carrefour | Coordonnées (roche) | Alt. | Chute sur 3 m | Excès / pente locale | Pente locale | Points sol amont / aval | Décal. latéral | Souche candidate (dN, dE, h, l) | Fouille (pas 0,75) | Fouille (pas 1,48) | Remarque |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | +386 | 67 m | 45.42397, 6.04181 | 470.1 m | 4.35 m | 3.73 m | 20 % | 2 / 49 | 0.8 m | — | 45.42405, 6.04198 | 45.42414, 6.04215 | peu de points sol : mal appuyé |
| M2 | +540 | 190 m | 45.42496, 6.04075 | 441.4 m | 3.82 m | 3.48 m | 12 % | 7 / 15 | 0.5 m | — | 45.42505, 6.04092 | 45.42513, 6.04109 | — |
| M3 | +205 | 187 m | 45.42364, 6.04402 | 515.4 m | 3.56 m | 2.94 m | 20 % | 191 / 209 | 2.2 m | — | 45.42373, 6.04419 | 45.42382, 6.04436 | thalweg décalé latéralement de 2.2 m dans la fenêtre |
| M4 | +104 | 243 m | 45.42288, 6.04469 | 535.0 m | 2.77 m | 2.32 m | 15 % | 41 / 106 | 1.0 m | 5.2 N, 9.5 E, h 1.4, l 1.0 (0,75) | 45.42297, 6.04486 | 45.42305, 6.04502 | — |
| M5 | +696 | 338 m | 45.42595, 6.03939 | 419.2 m | 2.71 m | 2.25 m | 15 % | 14 / 84 | 0.2 m | — | 45.42604, 6.03956 | 45.42613, 6.03972 | — |
| M6 | +348 | 105 m | 45.42421, 6.04228 | 483.5 m | 2.95 m | 2.08 m | 29 % | 15 / 69 | 4.5 m | — | 45.42429, 6.04245 | 45.42438, 6.04261 | thalweg décalé latéralement de 4.5 m dans la fenêtre |
| M7 | +570 | 225 m | 45.42523, 6.04052 | 433.2 m | 2.16 m | 1.9 m | 9 % | 12 / 43 | 4.0 m | — | 45.42532, 6.04069 | 45.4254, 6.04086 | thalweg décalé latéralement de 4.0 m dans la fenêtre |
| M8 | +375 | 78 m | 45.42404, 6.04195 | 475.4 m | 2.6 m | 1.88 m | 24 % | 33 / 74 | 2.0 m | — | 45.42413, 6.04212 | 45.42421, 6.04228 | thalweg décalé latéralement de 2.0 m dans la fenêtre |
| M9 | +798 | 425 m | 45.42635, 6.03825 | 403.7 m | 2.04 m | 1.83 m | 7 % | 342 / 170 | 0.8 m | — | 45.42644, 6.03842 | 45.42653, 6.03859 | — |
| M10 | +407 | 66 m | 45.42396, 6.04155 | 464.9 m | 2.14 m | 1.71 m | 14 % | 73 / 29 | 1.0 m | 12.3 N, 18.1 E, h 0.84, l 1.0 (1,48) | 45.42405, 6.04172 | 45.42414, 6.04188 | — |
| M11 | +743 | 381 m | 45.42619, 6.0389 | 411.5 m | 2.18 m | 1.61 m | 19 % | 2 / 44 | 2.5 m | — | 45.42628, 6.03907 | 45.42636, 6.03923 | peu de points sol : mal appuyé; thalweg décalé latéralement de 2.5 m dans la fenêtre |
| M12 | +815 | 436 m | 45.42635, 6.03804 | 400.5 m | 1.74 m | 1.51 m | 8 % | 300 / 215 | 0.0 m | — | 45.42644, 6.03821 | 45.42652, 6.03837 | — |

### Objets solides candidats « roche » — K1

| N° | s (m) | Coordonnées | Hauteur | Largeur | Points | Derniers retours | Classes IGN | Type | Barre le lit | Marche à ≤ 6 m | Souche candidate (dN, dE, h, l) | Fouille (pas 0,75) | Fouille (pas 1,48) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | +485 | 45.42447, 6.04102 | 2.25 m | 1.5 m | 8 | 0.88 | 4:1, 5:7 | objet | non | s=+489 (1.31 m), s=+482 (1.29 m) | — | 45.42456, 6.04119 | 45.42464, 6.04135 |
| R2 | +389 | 45.42392, 6.0418 | 1.76 m | 1.75 m | 4 | 1.0 | 2:4 | bosse MNT | non | s=+386 (3.73 m) | 13.8 N, 11.6 E, h 0.72, l 1.0 (1,48) | 45.42401, 6.04197 | 45.4241, 6.04214 |
| R3 | +351 | 45.42416, 6.04222 | 1.11 m | 3.0 m | 31 | 1.0 | 3:13, 4:18 | objet | non | s=+348 (2.08 m), s=+355 (0.95 m) | 9.0 N, 9.6 E, h 0.96, l 1.0 (0,75) | 45.42424, 6.04239 | 45.42433, 6.04256 |
| R4 | +387 | 45.42393, 6.04181 | 1.5 m | 1.75 m | 7 | 1.0 | 2:7 | bosse MNT | non | s=+386 (3.73 m) | — | 45.42402, 6.04198 | 45.42411, 6.04215 |
| R5 | +213 | 45.42373, 6.04398 | 1.39 m | 1.75 m | 5 | 1.0 | 2:5 | bosse MNT | non | s=+214 (1.03 m) | — | 45.42382, 6.04415 | 45.4239, 6.04432 |
| R6 | +353 | 45.42411, 6.04222 | 0.85 m | 2.0 m | 11 | 1.0 | 3:8, 4:3 | objet | non | s=+348 (2.08 m), s=+355 (0.95 m) | — | 45.4242, 6.04239 | 45.42429, 6.04255 |
| R7 | +467 | 45.42434, 6.0411 | 1.0 m | 1.0 m | 4 | 1.0 | 2:4 | bosse MNT | non | s=+462 (1.34 m) | — | 45.42442, 6.04127 | 45.42451, 6.04143 |
| R8 | +403 | 45.42399, 6.04161 | 0.94 m | 1.5 m | 5 | 1.0 | 2:5 | bosse MNT | non | s=+407 (1.71 m) | — | 45.42407, 6.04178 | 45.42416, 6.04194 |

Indices faibles (3 à 7 points, non retenus) : s=+382 h 2.93 m l 0.75 m (45.424, 6.04184); s=+335 h 2.57 m l 1.25 m (45.42421, 6.04248); s=+336 h 2.58 m l 1.0 m (45.42424, 6.04246); s=+334 h 2.49 m l 1.5 m (45.4242, 6.0425); s=+170 h 1.42 m l 1.25 m (45.42348, 6.04443); s=+681 h 1.28 m l 0.75 m (45.42582, 6.03945).

### Marches du lit — K2

| N° | s (m) | Dist. carrefour | Coordonnées (roche) | Alt. | Chute sur 3 m | Excès / pente locale | Pente locale | Points sol amont / aval | Décal. latéral | Souche candidate (dN, dE, h, l) | Fouille (pas 0,75) | Fouille (pas 1,48) | Remarque |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | +417 | 347 m | 45.42365, 6.04402 | 514.7 m | 3.95 m | 3.28 m | 22 % | 163 / 186 | 2.8 m | — | 45.42374, 6.04419 | 45.42382, 6.04436 | thalweg décalé latéralement de 2.8 m dans la fenêtre |
| M2 | +4 | 59 m | 45.42156, 6.0475 | 651.8 m | 3.74 m | 2.25 m | 49 % | 6 / 15 | 1.0 m | — | 45.42165, 6.04767 | 45.42173, 6.04783 | **traversée de la piste forestière (remblai), pas une roche** |
| M3 | +316 | 263 m | 45.42288, 6.04469 | 534.8 m | 2.66 m | 2.12 m | 18 % | 54 / 72 | 0.2 m | 4.7 N, 9.4 E, h 1.39, l 1.0 (0,75) | 45.42297, 6.04486 | 45.42305, 6.04502 | — |
| M4 | -30 | 68 m | 45.42143, 6.04789 | 671.5 m | 3.25 m | 1.5 m | 58 % | 130 / 32 | 0.0 m | — | 45.42151, 6.04806 | 45.4216, 6.04822 | **traversée de la piste forestière (remblai), pas une roche** |
| M5 | +92 | 111 m | 45.42181, 6.04644 | 609.1 m | 2.81 m | 1.48 m | 44 % | 14 / 34 | 0.5 m | 15.9 N, 12.7 E, h 0.67, l 0.75 (1,48) | 45.42189, 6.04661 | 45.42198, 6.04678 | — |
| M6 | +24 | 64 m | 45.42163, 6.04726 | 639.3 m | 2.73 m | 1.33 m | 47 % | 4 / 46 | 0.5 m | 13.3 N, 15.9 E, h 1.55, l 1.0 (1,48) | 45.42172, 6.04743 | 45.42181, 6.04759 | peu de points sol : mal appuyé |
| M7 | +129 | 146 m | 45.42191, 6.04598 | 595.5 m | 2.29 m | 1.25 m | 35 % | 72 / 30 | 0.2 m | — | 45.42199, 6.04615 | 45.42208, 6.04631 | — |
| M8 | -13 | 60 m | 45.42151, 6.0477 | 659.9 m | 2.65 m | 1.17 m | 49 % | 18 / 36 | 0.2 m | — | 45.4216, 6.04787 | 45.42168, 6.04804 | **traversée de la piste forestière (remblai), pas une roche** |
| M9 | +379 | 307 m | 45.42344, 6.04444 | 524.1 m | 1.5 m | 1.17 m | 11 % | 81 / 62 | 0.2 m | — | 45.42352, 6.04461 | 45.42361, 6.04478 | — |
| M10 | -25 | 66 m | 45.42144, 6.04783 | 667.7 m | 2.88 m | 1.13 m | 58 % | 24 / 65 | 1.0 m | — | 45.42153, 6.048 | 45.42162, 6.04816 | **traversée de la piste forestière (remblai), pas une roche** |
| M11 | +250 | 231 m | 45.42231, 6.04491 | 548.0 m | 1.61 m | 1.1 m | 17 % | 21 / 10 | 1.2 m | — | 45.4224, 6.04508 | 45.42248, 6.04524 | — |
| M12 | +79 | 100 m | 45.42178, 6.04661 | 616.2 m | 2.32 m | 1.06 m | 42 % | 44 / 21 | 0.2 m | — | 45.42187, 6.04678 | 45.42195, 6.04694 | — |

### Objets solides candidats « roche » — K2

| N° | s (m) | Coordonnées | Hauteur | Largeur | Points | Derniers retours | Classes IGN | Type | Barre le lit | Marche à ≤ 6 m | Souche candidate (dN, dE, h, l) | Fouille (pas 0,75) | Fouille (pas 1,48) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | +196 | 45.4218, 6.04505 | 0.97 m | 2.25 m | 20 | 1.0 | 3:4, 4:16 | objet | oui | — | — | 45.42189, 6.04522 | 45.42197, 6.04539 |
| R2 | -29 | 45.42142, 6.04788 | 0.8 m | 1.5 m | 7 | 1.0 | 2:7 | bosse MNT | non | s=-30 (1.5 m), s=-25 (1.13 m) | — | 45.4215, 6.04805 | 45.42159, 6.04821 |
| R3 | +424 | 45.42373, 6.04398 | 1.34 m | 1.75 m | 5 | 1.0 | 2:5 | bosse MNT | non | — | — | 45.42382, 6.04415 | 45.4239, 6.04431 |
| R4 | +326 | 45.42299, 6.04473 | 1.25 m | 3.0 m | 4 | 1.0 | 2:4 | bosse MNT | non | — | — | 45.42308, 6.0449 | 45.42316, 6.04506 |
| R5 | +199 | 45.42185, 6.04508 | 1.06 m | 3.0 m | 4 | 1.0 | 2:4 | bosse MNT | non | — | — | 45.42194, 6.04525 | 45.42202, 6.04541 |

Indices faibles (3 à 7 points, non retenus) : s=-25 h 2.75 m l 1.0 m (45.42143, 6.04779); s=+92 h 1.68 m l 1.25 m (45.42183, 6.04646); s=+82 h 1.19 m l 1.0 m (45.42181, 6.04661); s=-111 h 3.27 m l 1.0 m (45.42127, 6.04891); s=-167 h 2.81 m l 0.75 m (45.42125, 6.0496); s=-170 h 3.14 m l 1.0 m (45.42125, 6.04962).

### Marches du lit — K4

| N° | s (m) | Dist. carrefour | Coordonnées (roche) | Alt. | Chute sur 3 m | Excès / pente locale | Pente locale | Points sol amont / aval | Décal. latéral | Souche candidate (dN, dE, h, l) | Fouille (pas 0,75) | Fouille (pas 1,48) | Remarque |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | +86 | 88 m | 45.41679, 6.05045 | 726.0 m | 9.43 m | 8.18 m | 41 % | 57 / 22 | 2.0 m | — | 45.41687, 6.05062 | 45.41696, 6.05078 | thalweg décalé latéralement de 2.0 m dans la fenêtre; cascade/falaise > 6 m |
| M2 | -26 | 42 m | 45.41678, 6.05184 | 767.5 m | 4.47 m | 3.34 m | 38 % | 27 / 15 | 0.2 m | — | 45.41687, 6.05201 | 45.41695, 6.05218 | — |
| M3 | +21 | 39 m | 45.41677, 6.05123 | 750.5 m | 4.01 m | 2.67 m | 45 % | 9 / 6 | 0.0 m | — | 45.41686, 6.0514 | 45.41694, 6.05157 | — |
| M4 | +56 | 63 m | 45.41676, 6.05082 | 738.5 m | 2.94 m | 2.17 m | 26 % | 58 / 49 | 1.5 m | — | 45.41684, 6.05099 | 45.41693, 6.05116 | — |
| M5 | +181 | 151 m | 45.41705, 6.04957 | 690.8 m | 2.59 m | 1.85 m | 25 % | 31 / 90 | 1.8 m | — | 45.41714, 6.04974 | 45.41722, 6.0499 | — |
| M6 | -127 | 134 m | 45.41668, 6.05312 | 813.9 m | 2.95 m | 1.84 m | 37 % | 65 / 12 | 1.2 m | — | 45.41677, 6.05329 | 45.41685, 6.05346 | — |
| M7 | +252 | 197 m | 45.41759, 6.04909 | 673.6 m | 2.35 m | 1.84 m | 17 % | 7 / 17 | 0.5 m | — | 45.41768, 6.04926 | 45.41776, 6.04943 | — |
| M8 | -11 | 32 m | 45.4168, 6.05165 | 762.2 m | 2.23 m | 1.72 m | 17 % | 6 / 12 | 0.0 m | — | 45.41689, 6.05182 | 45.41697, 6.05199 | — |
| M9 | +6 | 31 m | 45.4168, 6.05143 | 758.4 m | 2.16 m | 1.36 m | 27 % | 164 / 110 | 0.2 m | — | 45.41689, 6.0516 | 45.41697, 6.05177 | — |
| M10 | -166 | 171 m | 45.41667, 6.05361 | 827.5 m | 2.44 m | 1.31 m | 38 % | 2 / 31 | 0.2 m | — | 45.41676, 6.05378 | 45.41684, 6.05394 | peu de points sol : mal appuyé |
| M11 | -80 | 91 m | 45.41669, 6.05253 | 790.2 m | 2.88 m | 1.16 m | 57 % | 2 / 3 | 0.8 m | — | 45.41678, 6.0527 | 45.41686, 6.05286 | peu de points sol : mal appuyé |
| M12 | +102 | 103 m | 45.41678, 6.05024 | 711.9 m | 2.59 m | 1.15 m | 48 % | 96 / 33 | 0.2 m | — | 45.41687, 6.05041 | 45.41695, 6.05058 | — |

### Objets solides candidats « roche » — K4

| N° | s (m) | Coordonnées | Hauteur | Largeur | Points | Derniers retours | Classes IGN | Type | Barre le lit | Marche à ≤ 6 m | Souche candidate (dN, dE, h, l) | Fouille (pas 0,75) | Fouille (pas 1,48) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | +298 | 45.41799, 6.04904 | 2.14 m | 4.25 m | 36 | 1.0 | 2:36 | bosse MNT | non | — | — | 45.41808, 6.04921 | 45.41816, 6.04938 |
| R2 | +103 | 45.41681, 6.05023 | 1.03 m | 1.75 m | 7 | 1.0 | 2:7 | bosse MNT | non | s=+102 (1.15 m) | — | 45.41689, 6.0504 | 45.41698, 6.05056 |
| R3 | +173 | 45.41699, 6.04964 | 1.13 m | 2.25 m | 8 | 1.0 | 4:8 | objet | non | — | — | 45.41708, 6.04981 | 45.41717, 6.04998 |

Indices faibles (3 à 7 points, non retenus) : s=+50 h 1.36 m l 0.75 m (45.41674, 6.0509); s=+19 h 0.9 m l 1.0 m (45.41675, 6.05126); s=+108 h 0.83 m l 1.25 m (45.4168, 6.05017); s=+141 h 1.54 m l 1.0 m (45.4168, 6.04982); s=-176 h 0.87 m l 0.75 m (45.41664, 6.05373).
## 4. Lecture des résultats

### K1 (ravin vers l'étang d'Avalon) — le mieux documenté

- **M3, s = +205 (45.42364, 6.04402, 515 m)** : cascade de 3,6 m sur 3 m dans une zone où le lit est **ouvert et rocheux** (400 points sol autour, voir `lidar_K1_M3.png` : vue de côté très nette, sol à 518 m puis 514 m). C'est l'objet « très difficile à manquer qui barre le passage » le plus convaincant des trois ravins. Il est à 190 m en amont du point du ruisseau le plus proche du carrefour K1 (et à 187 m à vol d'oiseau de K1). Aucun objet solide de taille de souche n'est détecté dans le quadrant 10 pas N / 10 pas E ; le seul objet solide du quadrant NE (3,5 m E, 16 m N, 3,4 m de haut) est un tronc. **Fouille : 45.42373, 6.04419** (pas 0,75) ou 45.42382, 6.04436 (pas 1,48).
- **M4, s = +104 (45.42288, 6.04469, 535 m)** : ressaut de 2,8 m (150 points sol). À **5,2 m N et 9,5 m E** de la marche, un objet solide de **1,4 m de haut et 1,0 m de large** (7 points, tous derniers retours) : c'est le seul objet de l'ensemble de l'étude qui ait les dimensions d'une « souche-majesté » à la bonne place (10 pas de 0,75 m = 7,5 m ; écart 2,3 m N, 2 m E). Avec 7 points, c'est un indice, pas une preuve : ce peut aussi être un petit bloc ou un chablis. **Fouille : 45.42297, 6.04486** (pas 0,75). Cette marche est vue aussi depuis le ravin de K2 (K2 M3, s = +316, même coordonnée, même souche à 4,7 N / 9,4 E) : c'est à 316 m en aval du point du ruisseau le plus proche de K2 (263 m à vol d'oiseau) et à 290 m en amont du point le plus proche de K1.
- **M2 et M7, s = +540 et +570 (45.42496, 6.04075 et 45.42523, 6.04052)** : zone de cascade à 150–180 m en aval du carrefour K1, déjà repérée sur le MNT 1 m (`12_ad_vitam_aeternam.md` § 5.5 : « cascade à 45.42515, 6.04046 »). Le LiDAR la précise : **deux ressauts** de 3,8 m (M2, 22 points sol) et 2,2 m (M7) à 30 m l'un de l'autre, la cascade de la solution tombant entre les deux. La « roche » serait plutôt M2, 25 m en amont du point retenu jusqu'ici. Pas de souche détectée (un objet de 3,1 m de haut à 3,4 E / 15,9 N est un tronc). Fouille : **45.42505, 6.04092** (M2) ou 45.42532, 6.04069 (M7), au lieu de 45.42524, 6.04063.
- **M1 et M8, s = +386 et +375 (45.42397, 6.04181 / 45.42404, 6.04195)** : ressauts à 65–80 m du carrefour K1, juste en face de lui, soit le « petit ressaut face au carrefour » (45.42413, 6.04198) du MNT 1 m. Le LiDAR y voit une chute de 4,3 m, mais appuyée par seulement 2 points sol en amont (dalle sous couvert dense) : **mal mesurée**. Deux bosses du MNT sol de 1,5–1,8 m (R2, R4, 4–7 points) y sont posées : compatibles avec un gros bloc classé « sol », indémontrable à cette densité. Fouille si c'est la roche : 45.42405, 6.04198.
- Autres marches (M5 +696, M9 +798, M12 +815) : bas du ravin, à 340–440 m de K1, près du hameau du cimetière ; moins pertinentes (bâtiments à moins de 150 m).
- Objets « roche » de K1 : R1 (+485, 2,25 m, 8 points, classe 5) est très probablement une branche basse ; R3 (+351, 1,1 m × 3 m, 31 points, classes 3/4, sol visible dessous à 2 points sur 7 attendus) est un buisson ou un amas de blocs ; aucun ne barre le lit.

### K2 (ruisseau qui traverse la piste au carrefour)

- Les marches M2, M4, M8, M10 (s = −30 à +4) sont la **traversée de la piste forestière** : le thalweg suit 30 m de fossé plat à 673 m puis tombe de 3–4 m dans le remblai côté aval (`lidar_K2_M4.png`, `lidar_K2_M2.png`). Ce ne sont pas des roches. Le MNT 1 m (`12_ad_vitam_aeternam.md` § 5.5) avait placé un « ressaut aval » à 45.42146, 6.04660 : à cet endroit le vrai thalweg LiDAR passe 40 m plus au nord et ne montre rien ; ce candidat doit être abandonné.
- **M5, s = +92 (45.42181, 6.04644, 609 m)** : ressaut de 2,8 m (48 points sol, lit ouvert sur la vue de côté `lidar_K2_M5.png`), **92 m en aval du point du ruisseau le plus proche de K2** (111 m à vol d'oiseau du carrefour), dans une pente de 44 %. C'est le candidat « roche » de K2 le plus solide ; M12 (+79, 2,3 m) est un second ressaut 13 m en amont. Un objet solide de 0,67 m de haut à 15,9 N / 12,7 E (5 points) pourrait être une souche avec un pas de 1,48 m. **Fouille : 45.42189, 6.04661** (pas 0,75 ; remplace 45.42155, 6.04677) ou 45.42198, 6.04678 (pas 1,48).
- **M6, s = +24 (45.42163, 6.04726)** : ressaut de 2,7 m à 25 m sous la piste, 4 points sol seulement en amont ; un objet de 1,55 m de haut à 13,3 N / 15,9 E (3 points). Faible.
- M1 (+417) et M3 (+316) sont les marches K1 M3 et K1 M4 vues depuis K2 (même coordonnées à 1 m près : bon contrôle de la méthode).
- Objets : R1 (+196, 0,97 m × 2,25 m, 20 points, « barre le lit ») est au bord du chemin qui longe le ruisseau au confluent (bande dense de points sol = chemin) et ressemble à un buisson bas, avec 0 point sol dessous sur 3 attendus : ambigu, à voir sur place (45.4218, 6.04505, 200 m de K2).

### K4 (haut du vallon, 2,1 km de la tour)

- Ravin très encaissé (pente 40 %) : **M1, s = +86 (45.41679, 6.05045)**, chute de 9,4 m sur 3 m, 80 points sol : une **cascade ou falaise** à 90 m en aval du carrefour. M2 (−26, 4,5 m) et M3 (+21, 4 m) sont deux autres ressauts à 30–40 m du carrefour, M4 (+56, 2,9 m, 107 points) un quatrième. Le ruisseau de K4 est donc une succession de marches rocheuses : la « grosse roche » n'y est pas unique, ce qui s'accorde mal avec le texte (une roche très difficile à manquer). Aucun objet de taille de souche dans les quadrants NE. Fouilles (pas 0,75) : M3 45.41686, 6.0514 ; M4 45.41684, 6.05099 ; M1 45.41687, 6.05062.
- R1 (+298, bosse de 2,1 m × 4,25 m, 36 points sol) est un bloc ou un éperon rocheux à 200 m en aval, pas dans le lit (n'en barre pas le thalweg).

## 5. Points de fouille résultants (vecteur roche → coffre : 10,2 m N, 12,9 m E ; entre parenthèses pas de 1,48 m)

| Rang | Carrefour | Roche supposée | Nature LiDAR | Appui | Souche | Fouille |
|---|---|---|---|---|---|---|
| 1 | K1 | **45.42364, 6.04402** (s +205, 190 m en amont du point face à K1) | cascade 3,6 m, lit rocheux ouvert | fort (400 pts sol) | non détectée | **45.42373, 6.04419** (45.42382, 6.04436) |
| 2 | K1 | **45.42288, 6.04469** (s +104, 290 m en amont) | ressaut 2,8 m | fort (150 pts) | **objet 1,4 m × 1 m à 5 N / 9,5 E** (7 pts) | **45.42297, 6.04486** (45.42305, 6.04502) |
| 3 | K1 | 45.42496, 6.04075 (s +540, 150 m en aval) | ressaut 3,8 m, zone de cascade | moyen (22 pts) | non | 45.42505, 6.04092 (45.42513, 6.04109) |
| 4 | K2 | 45.42181, 6.04644 (s +92, 92 m en aval du point face à K2) | ressaut 2,8 m | moyen (48 pts) | objet 0,67 m à 15,9 N / 12,7 E (pas 1,48) | 45.42189, 6.04661 (45.42198, 6.04678) |
| 5 | K1 | 45.42397, 6.04181 (s +386, face à K1, 67 m) | ressaut 4,3 m ?, 2 bosses sol 1,5–1,8 m | faible (2 pts amont) | bosse 0,72 m à 13,8 N / 11,6 E (pas 1,48) | 45.42405, 6.04198 (45.42414, 6.04215) |
| 6 | K4 | 45.41677, 6.05123 (s +21, 40 m de K4) | ressaut 4 m parmi plusieurs | faible (15 pts) | non | 45.41686, 6.0514 (45.41694, 6.05157) |
| 7 | K2 | 45.42163, 6.04726 (s +24) | ressaut 2,7 m sous la piste | faible (4 pts amont) | objet 1,55 m à 13,3 N / 15,9 E (3 pts) | 45.42172, 6.04743 (45.42181, 6.04759) |

Chaque coordonnée de roche est celle du haut de la marche sur le thalweg LiDAR (précision 1–2 m) ; le point de fouille hérite de cette précision plus celle du vecteur (± 3 m).

## 6. Limites de la méthode

- **Densité sol** : 5 points/m² (K1) et 1,4–1,8 points/m² (K2, K4). Un bloc de 2 m × 2 m reçoit 20 impacts à K1 mais 6 à K2/K4 ; une souche de 0,6 m en reçoit 1 à 2. La détection de souches est donc **impossible** à K2/K4 et aléatoire à K1 : l'absence de souche détectée ne prouve rien.
- **Classification** : un bloc large est fondu dans la classe « sol » (il devient une bosse du MNT) ; un bloc étroit est classé végétation 4/5 selon sa hauteur et ne se distingue d'un buisson que par la forme du nuage (calotte, derniers retours, absence de sol dessous), critères fragiles à moins de 10 points. Les « marches » du lit confondent roche, ressaut de dalle rocheuse et berge effondrée.
- **Date** : septembre 2021, feuilles sur les arbres (pénétration réduite). Une souche de 2026 (coupe récente) n'y est pas ; un chablis de 2021 peut avoir disparu.
- **Thalweg** : tracé automatique ; dans les tronçons où le lit est large ou double (K1 +340 à +410, K2 au niveau de la piste), il peut suivre un bras secondaire ou un fossé. Les marches avec « déplacement latéral » ≥ 2 m sont à prendre avec réserve.
- **Mesure des marches** : la chute sur 3 m est mesurée sur des points espacés d'environ 1 m ; une falaise de 9 m « sur 3 m » (K4 M1) signifie seulement que le lit perd 9 m entre deux stations encadrant une zone sans point sol.
- Les abscisses `s` de K1 partent du confluent, pas du carrefour : voir § 2, point 3.

## 7. Propositions de modification des fichiers de solution (non appliquées)

1. `12_ad_vitam_aeternam.md` § 5.5 et § 5.6, et `00_SOLUTION_FINALE.md` § 2 : pour K1, remplacer la roche « cascade 45.42515, 6.04046 » par les **deux ressauts LiDAR 45.42496, 6.04075 (3,8 m) et 45.42523, 6.04052 (2,2 m)** (fouille 45.42505, 6.04092 ou 45.42532, 6.04069), et ajouter en tête les deux candidats **amont** du même ravin : cascade **45.42364, 6.04402** (fouille 45.42373, 6.04419) et ressaut **45.42288, 6.04469** avec objet de type souche à 5 N / 9,5 E (fouille 45.42297, 6.04486). Le texte « suivre le ruisseau à gauche » depuis K1 doit être testé dans les deux sens : en arrivant de la tour (depuis le NO), le ravin est à gauche et l'amont est à droite ; les ressauts amont sont à 190–290 m, la cascade aval à 150 m.
2. Pour K2, supprimer le « ressaut aval 45.42146, 6.04660 » (artefact du thalweg RGE ALTI) et le « passage du ruisseau au carrefour » comme roche (c'est le remblai de la piste) ; les remplacer par le **ressaut 45.42181, 6.04644** (fouille 45.42189, 6.04661) à 92 m en aval du point du ruisseau face au carrefour, avec en second le ressaut 45.42163, 6.04726.
3. Pour K4, remplacer le point « ruisseau le plus proche du carrefour » (45.41679, 6.05151) par le ressaut **45.41677, 6.05123** (fouille 45.41686, 6.0514) et noter que le ravin est une succession de cascades (M1 : chute de 9 m à 90 m en aval), ce qui affaiblit K4.
4. Dans « Ce qui reste incertain » : indiquer que le LiDAR HD (25 pts/m², 2021) ne montre aucun bloc isolé convaincant dans les trois ravins et ne permet pas de voir une souche ; les marches du lit sont les seuls repères utilisables, et la reconnaissance sur place reste indispensable.
5. Ordre de visite pour K1 (sans changer le reste) : depuis K1, descendre au ruisseau (64 m, face au ressaut M1), puis **remonter** 190 m jusqu'à la cascade M3 (lit ouvert, visible) et 100 m de plus jusqu'au ressaut M4 et à l'objet-souche ; sinon redescendre jusqu'à la zone de cascade M2/M7 à 150 m en aval.

## 8. Fichiers produits

- `images/lidar_K1_ombrage.png`, `lidar_K2_ombrage.png`, `lidar_K4_ombrage.png` : ombrage MNT 25 cm, thalweg, marches, objets.
- `images/lidar_K1_profil.png`, `lidar_K2_profil.png`, `lidar_K4_profil.png` : profil en long du lit et détecteur de marches.
- Zooms (plan + vue de côté) : `lidar_K1_M3.png` (cascade +205), `lidar_K1_M4.png` (ressaut +104 et souche candidate), `lidar_K1_M2.png` (+540), `lidar_K1_M1.png` (+386), `lidar_K1_R3.png` (objet +351), `lidar_K2_M5.png` (+92), `lidar_K2_M2.png` et `lidar_K2_M4.png` (piste), `lidar_K2_R1.png` (objet +196), `lidar_K4_M1.png` (cascade), `lidar_K4_M2.png`.
- `travail/scripts/a11_lidar_extract.py` (extraction des points par bande), `a11_lidar_analyse.py` (MNT, thalweg, marches, objets, figures), `a11_lidar_tables.py`, `a11_lidar_report.json` (tous les candidats, y compris les objets solides non retenus). Les dalles LAZ (640 Mo) sont dans le scratchpad de la session, non copiées.
