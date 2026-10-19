# A47 - Machrie Moor : angles entre monuments (positions WGS84 sourcées)

Agent A47, 19 octobre 2026. Scripts : `scripts/a47_mm_data.py`, `scripts/a47_mm_stats.py` ; données brutes `scripts/a47_data/` (cm.json = Canmore, ov4.json = OSM). Non répété : A18/A38/A46. Sources web traitées comme données.

## Verdict : RIEN. Aucun angle de 65/25/115 n'est au-dessus du hasard ; aucune lecture "angle par rapport à un cercle" ne survit.

## 1. Positions
- **Canmore (couche Canmore_Points de HES, inspire.hes.scot, NGR à 1 m)**, converties OSGB36 vers WGS84 avec pyproj : MM1 55.540490 -5.310915 ; MM2 55.540650 -5.311975 ; MM3 55.540929 -5.313965 ; MM4 55.540012 -5.313967 ; MM5 55.539941 -5.315911 ; MM6 55.540030 -5.318265 (10 m) ; MM7 55.541499 -5.319800 ; MM8 55.539962 -5.320796 (10 m) ; MM9 55.540502 -5.321413 (pierre "possible", sans trace) ; MM10 55.542298 -5.329112 ; MM11 55.540739 -5.310667. MM12 (cercle enfoui) : NR 91068 32427.
- Recoupement : Wikipedia/Wikidata (NGR 10 m, centre 55.54089 -5.31326) et OSM (noeuds MM1 à MM3, MM11 à 5-30 m près) concordent ; Canmore est retenu (le plus précis).
- **Pierres individuelles** : seulement MM5 (28 contours OSM : anneau ext. 15 pierres, centre 55.539922 -5.315834, r = 9,25 m ; anneau int. r = 6,15 m, 13 contours dont des pierres de remplissage) et MM4 (5 contours, centre 55.540034 -5.313906, r = 3,9 m). Pour MM1, MM2, MM3, MM11 : aucune donnée en ligne (OSM vide, canmore.org.uk bloqué par un WAF). Rayons publiés : MM1 ellipse 12,7x14,6 m ; MM2 d 13,7 ; MM5 d 12,0 et 18,0 ; MM11 d ~13 (Wikipedia/HES). Hut circles : ~20 entrées Canmore dans `cm.json`, **non testées** (voir 4).
- Les NGR n'ont que 1 m (10 m pour MM6, MM8) : sur des bases de 30 à 200 m, l'angle a une incertitude de 0,1 à 4° (MC, sigma NGR/2), donc des hits à ±0,3° n'ont souvent aucun sens.
- Grille vs vrai nord : convergence -2,73 ici. Tous les caps ci-dessous sont géodésiques (nord vrai). MM5 vers MM3 = 48,17 deg (A18 : 48,2, cohérent).

## 2. Résultats (cible 65, 25, 115 +/-0,3)
| Test | Essais | Hits | Attendu (simulation) | Verdict |
|---|---|---|---|---|
| (a) angles aux sommets, 11 monuments (495 triplets x 3 cibles) | 1 485 | 5 | 4,2 (points uniformes) ; 5,0 (jitter 100 m) ; p(>=5) = 0,39 / 0,55 | hasard |
| (b) cap des 55 droites, 65/115 vs N, 25/155 (=65 vs E) | 220 | 0 | 0,73 | rien |
| (c) droites vs axes connus (MM11 ellipse 48/228 ; MM5 vers MM3) | 110 | 0 | ~1,5 | rien |
| (d) droites dirigées vs azimuts lever/coucher soleil et lune (13 valeurs x 2 ; lat 55,54 ; epsilon 2026 et -2000) | 8 580 | 23 | 28,7 (rotation globale) ; p(>=23) = 0,80 | hasard |
| (e) angle en X entre Eilean Donan et Y (110) + droites vs ligne ED (110) | 220 | 0 | ~2,6 | rien |
**Total : 10 615 essais** (simulations : 2 000 par modèle nul pour (a), 20 000 pour (b) et (d)).

Détail des 5 hits de (a), les seuls pris à la lettre : MM1 entre MM3 et MM5 = 25,21 deg (sigma 0,19) ; MM5 entre MM7 et MM9 = 25,04 (sigma 0,13) ; MM4 entre MM7 et MM8 = 24,95 (sigma 0,69) ; MM8 entre MM2 et MM9 = 115,04 et MM8 entre MM9 et MM11 = 115,16 (sigma 4,3, MM8 n'est connu qu'à 10 m : sans valeur). Aucun hit à 65 deg. Les deux seuls fiables sont à 25 deg, pas à 65, impliquent MM9 (monument disparu) ou MM7 (pierre isolée), et sont au niveau du bruit (4 à 5 hits attendus).

## 3. Alignements, astronomie, Eilean Donan
- (c) MM2 : aucune coordonnée de pierre. MM5 : anneaux quasi circulaires (rapport d'axes 1,12 à 1,15), donc pas d'axe exploitable. MM11 : ellipse d'axe 48/228 (théodolite, lunarsites-scotland.net), écart 0,17 deg avec la visée MM5 vers MM3 (48,17), le "couloir" vers Machrie Glen (notch NE, lever du soleil au solstice d'été selon HES/Wikipedia, non mesuré selon lunarsites). **Cette direction vaut 48 deg, pas 65.**
- (d) Azimuts à lat 55,54, horizon plat, bord supérieur : solstice d'été 43,6 (2026) / 42,3 (-2000) ; solstice d'hiver 136,4 ; lune majeure N 29,1 ; mineure N 54,3 ; équinoxe 90. Rien à 65 : un lever à 65 demanderait une déclinaison de 13,8 deg, sans signification solaire ou lunaire. Les 23 coïncidences de (d) (liste dans la sortie du script) sont de la combinatoire d'azimuts choisis.
- (e) ED = 57,274167 -5,516111 (Wikidata). Cap Eilean Donan vers le centre de Machrie Moor (moyenne MM1-5, 11) = **176,20 deg** (retour 356,37 deg), distance 193,45 km : l'E10 (176,2) est donc exactement la direction ED vers les cercles (176,15 à 176,36 selon le cercle). Le milieu de la route (56,407 N, 5,412 O) est sur la même droite. Aucun angle au sommet ni aucune droite inter-cercles ne fait 65/25/115 avec cette ligne.

## 4. Limites (honnêtes)
- Jeu de base = les 11 monuments numérotés. Je n'ai **pas** testé les ~20 hut circles et autres entrées Canmore : à 30 points, ~12 000 triplets x 3 cibles donneraient ~100 hits par pur hasard, et aucune règle a priori ne dit lesquels retenir. Tout hit venant de cette extension serait écarté d'avance.
- Pierres de MM1, MM2, MM3, MM11 : manquantes ; les centres Canmore sont des points de fiche, pas des centres ajustés (écart de 4 m avec OSM pour MM5).
- Les modèles nuls (points uniformes dans la boîte, jitter 100 m, rotation globale) sont simples ; ils suffisent car les hits observés sont déjà au niveau ou en dessous de l'attendu.

## 5. Conclusion pour E11
Machrie Moor ne fournit **aucun** angle de 65 deg (ni 25/115) interprétable "par rapport à un cercle". Les directions réellement signifiantes du site sont 48 deg (axe MM11 et visée MM5 vers MM3) et 176,2/356,4 deg (E10) ; l'angle d'E11 ne sort pas de là. Confiance sur la dérivation de l'angle : inchangée (< 10 %). Piste restante hors périmètre : un angle entre l'enluminure et la carte MyMaps, pas entre monuments.
