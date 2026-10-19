# A46 — Enluminure 11 lue comme un schéma géométrique (cercle, rapporteur, rayon)

Agent A46, 19 octobre 2026. Image : `Photos/enluminure_11_zoom_00_vue_complete.jpg` (2560x1920), lecture visuelle + recadrages (médaillon, signature, grille 200 px). Script : `scripts/a46_annot.py`. Figure : `A46_enluminure11_geometrie.png` (centre jaune, rayons cyans = pierres, magenta = 65°, vert = cercles identifiés). Non répété : A18/A30/A38.

## Verdict : RIEN (pas de dérivation, pas de piste crédible)
Aucun cercle ne porte de figure, aucune graduation, aucune échelle. Le seul écart « tentant » (pierre trèfle/C vers 74° ; paire C–« 1 » à 64,7°) est au niveau du hasard.

## (1) Cercle ? Centre, rayon, figure sur le cercle
Cercles réels de l'image : (a) le **halo de l'ermite** (centre ≈ (500, 505), r ≈ 110 px) ; (b) le **médaillon d'angle** bas-gauche, cadre d'or rond, buste de chevalier casqué barbu (centre ≈ (320, 1693), r ≈ 143 px) ; (c) l'anneau d'or à la griffe du dragon (déjà un « chaînon », A27). Les pierres **ne sont pas sur un cercle** : ce sont des bras de chemin sinueux, pas une table ronde ni un cromlech. Aucune ligne coupant un cercle avec une figure dessus.
- Les « bras » ne forment pas une vraie croix : depuis le croisement (≈ (1570, 690) ±50 px) ils partent à 11°, 121°, 216°, 262° (gisement image, 0 = haut, horaire). Opposés : N–S écart 25° de 180°, E–O 39°. Aucun facteur de raccourci de perspective (essayé f = 1 à 0,4) ne les rend orthogonaux/colinéaires (déviation cumulée 64° à 87°, croissante) : la perspective n'explique pas la forme, c'est un chemin courbe. Donc **pas de repère de rapporteur** fiable.
- Médaillon : la droite médaillon→croisement donne **51°** (±3°), pas 65°. Regard du buste (pupilles en haut à droite) ≈ 55-75°, **incertitude ±15°**, donc non discriminant ; bord droit du chapeau ≈ 52°. Le médaillon est un des quatre médaillons casqués symétriques du cadre (E1/E2 en haut, E11/E12 en bas) : décoratif et répété (A27), pas propre à E11.
- Verticales : la lance de l'ermite penche d'environ 12° (pointe à gauche) ; l'épée posée sur le parchemin penche d'environ 5° : ni l'une ni l'autre ≠ 65°.

## (2) Graduations, chiffres, lettres
Relevé exhaustif : **R** x4 (extrémités/jalons des bras), **D** (cœur), **C** (trèfle), **?**, chiffres **3, 1, 5** (blanc, bleu, rose), carreau et pique sans lettre ; signature de l'artiste, relue en recadrant et pivotant : **« S. Chiapuso XXV »** (Sonia Chiapuso, graphiste/artiste, millésime 2025 ; cohérent avec A33), pas le 25 des secteurs de Winchester. Ni graduation sur un arc, ni échelle, ni trait de mesure. Couronne du bas : sans marque.

## (3) Table de Winchester / Machrie Moor, après rotation
- Gisements image des 8 pierres depuis le croisement : 3 = 302°, D = 297°, C = 74°, ? = 103°, 1 = 138°, carreau = 158°, pique = 236°, 5 = 245° (écart-type 2-5°, dû à la position du centre et à mon pointé ; centre A38 (1460, 700) : 308, 305, 76, 100, 133, 151, 231, 242). Aucune pierre à 65° ; la plus proche, C, est à 74° (−9°, 2σ, avec raccourci f ≈ 0,62 elle passerait à 65° mais f est alors libre : un ajustement à un paramètre pour un point ne prouve rien).
- Machrie Moor (positions relatives de A38, de seconde main, non revérifiées) : depuis le cercle 1, « 11 » à 18°, 3 à 285°, 5 à 261°. Dans l'image depuis la pierre « 1 » : ? à 8°, 3 à 311°, 5 à 287°. Rotations à appliquer : −10°, +26°, +26° : pas une rotation rigide unique (dispersion ±20°) ; distances 1→3 et 1→5 inversées (Machrie : 186 m et 334 m ; image : 1600 px et 1350 px). La topologie qualitative de A38 tient, **la géométrie à échelle non** : l'image est un croquis, pas un plan.
- Winchester (25 secteurs de 14,4°, roi au nord) : le 65° est la frontière Perceval/Lyonel (64,8°, A43) ; aucune pierre de l'image ne tombe sur une frontière de secteur de façon distinguable avec ±3°.

## (4) Le « ? » et le rayon
« ? » = roche grise isolée à l'est (≈ (2280, 850)) ; A38 : 11 de Machrie Moor, lecture plausible mais sans lien avec un angle. **Aucune indication de rayon** : pas d'échelle, pas d'objet de longueur D ou π lisible (pierre ≈ 150-200 px mais non constante en perspective ; les cercles identifiés ont r = 110 et 143 px, rapport 1,3, sans signification repérée).

## Mesures et hasard
Environ 65 mesures : 8 gisements x 2 centres, 4 bras, 3 cercles/figures (halo, médaillon, regard, chapeau, lance, épée), 28 écarts de paires, 6 valeurs du raccourci. Simulation (8 bearings aléatoires, 20 000 tirages) : nombre moyen de paires dont l'écart vaut 65° ou 115° : **0,38 à ±0,6° (P(≥1) = 31 %)** et **1,9 à ±3° (P(≥1) = 85 %)**. Observé : 1 paire (C–« 1 », 64,7°) à ±0,6°, 2 à ±3° (plus 3–pique 66°) : **exactement le niveau du hasard**. Avec une incertitude de pointé de ±3-5°, la cible ±0,6° est inaccessible sur cette image.

## Ce que l'on peut retenir (faible)
- Négatif utile : l'enluminure 11 ne contient ni cercle gradué ni rapporteur ; « rapporteur » et « cercle » de la FAQ doivent venir d'ailleurs (Table de Winchester d'E5/Lux in tenebris, plan de Machrie Moor), pas du dessin d'E11.
- Pour tester vraiment, il faudrait un plan à échelle de Machrie Moor (positions NR exactes des cercles 1, 2, 3, 4, 5, 11) et regarder si l'angle entre deux cercles vaut 65° ; cela relève de la FAQ/terrain, pas de l'image.
