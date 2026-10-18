# A41 — L'énigme 12 à Avallon (Yonne) ? Test de l'hypothèse « ultime traversée au cap 38° »

Rapport du 18 octobre 2026. Scripts : `scripts/a41_*.py`. Images : `A41_carte_avallon_plan.png`, `A41_carte_avallon_ortho.png`, `A41_ortho_{G1,R1,C1,PP}.png`. Table des 233 carrefours : `A41_jonctions_avallon.csv`. Données brutes (BD TOPO, RGE ALTI 25 m et 5 m, cadastre Etalab des 8 communes, DGFiP personnes morales 2025 du 89, PatriNat, PLU) dans le scratchpad `…/51994a6f…/scratchpad/avallon/`.

## 0. Résultats en bref

| # | Question | Réponse | Confiance |
|---|---|---|---|
| 1 | Avallon est-il une arrivée acceptable pour l'ultime traversée ? | **Géométriquement limite.** Saint-Palais (43,3292 ; −1,0325) → Tour de l'Horloge d'Avallon (47,48677 ; 3,90708, Wikidata) : **601,75 km au cap 38,09°** ; écart **−0,96 %** sur 193,4 × π = 607,6 km (−0,81 % sur 193,1 × π). C'est « un peu moins d'un pour cent » (FAQ03-060), mais à la limite ; la tour d'Avalon (Isère) est à **+0,02 %**. Le cap 38,1° est dans le secteur de Lancelot **seulement** avec le modèle à 26 unités de la Table de Winchester (27,7°–41,5°, centre 34,6°, rapport A37) ; il en sort avec le modèle à 25 unités (21,6°–36°, A36). Rien de « quasiment parfait » (FAQ07-267). | arrivée E11 = Avallon : **8 %** |
| 2 | Quels « chemins de rempart » publics ? | Trois promenades sur les remparts, toutes **sites classés** (PatriNat) : **Petite Porte (PP)** 47,4842–47,4861 N / 3,9059–3,9081 E (chemin de ronde sous l'échauguette, lacets au pied des remparts : topoguide PNR Morvan) ; **Terreaux Vauban (TV)** 47,4894–47,4901 / 3,9053–3,9078 ; **Capucins (CAP)** 47,4902–47,4921 / 3,9092–3,9098 ; plus la **Tour de l'Horloge (TH)** 47,48677 ; 3,90708 (1456, 17 m dans la BD TOPO ; la coordonnée du brief, 47,4895 ; 3,9080, est fausse : c'est la place des Terreaux). Accessibles toute l'année : oui. Seule **PP** domine la vallée du Cousin ; TV et CAP regardent au nord/ouest sur la ville. | identification : 90 % |
| 3 | Carrefours de chemins à < 2,5 km avec ruisseau < 100 m, visibles d'un rempart, bâtiment > 100 m, côté soleil du matin (cap 90–135°) | **Aucun.** 233 carrefours (≥ 3 branches dont ≥ 2 chemins/sentiers) ; 3 seulement ont ruisseau < 100 m + bâtiment > 100 m + visibilité : **G1** (Grenetière, cap 145°, 1 124 m de PP), **W1** (Cousin aval, cap 257°, côté couchant), **N1** (Potot, cap 6°, champs). Le seul candidat sérieux est **G1 = 47,47590 ; 3,91653** (3 chemins, forêt, la Grenetière à 40–45 m, maisons à 126 m) : visible de PP et de TH **à 1,4–2,5 m de marge seulement** (profil RGE ALTI 5 m : visée rasante par-dessus la crête de la Côte Camelin), à **19° du rayon de tierce** et **5–13 % au-delà** de l'anneau de dix stades ; Natura 2000 + ZNIEFF 1. | G1 = clairière d'E12 : **4 %** |
| 4 | Constructions des 3e/11e (rayon de tierce 126,4° à l'équinoxe pour 47,49° N ; anneau 1 005–1 068 m) | Le rayon de tierce depuis la Petite Porte tombe sur le **plateau des Grandes Chaumes** : **R2 = 47,47982 ; 3,91740** à 24 m du point de 1 005 m, **R1 = 47,47868 ; 3,91876** à 37–82 m des points de 1 068 m (PP, bastion T3). Coïncidence de 1,8 % par tirage, mais 12 tirages (6 observateurs × 2 rayons) → ≈ 20 % d'en obtenir une : **sans valeur probante**, et surtout **sans ruisseau** (Cousin à 285–321 m, premier thalweg de 1 ha à 78 m, sec). R1 est en forêt communale (parcelle C 51), R2 en zone agricole. Depuis TV/CAP le rayon tombe dans le lotissement des Chaumes (maisons à 9–12 m). | 3e/11e à Avallon : **3 %** |
| 5 | La grande roche | Les roches existent, mais au mauvais endroit : **Rocher du Cousin** (site d'escalade, 47,48094 ; 3,91263), **Cousin-la-Roche**, **Sous Roche**, **Pont Claireau** (47,47959 ; 3,91118 : « barrières rocheuses naturelles et cascade du Cousin », Wikipédia) ; le tout dans le **site classé « Rochers de la vallée du Cousin » (FR3201559)** et dans le hameau (maisons à 11–34 m), **caché** de tous les remparts (−24 m). Près de G1 : lieu-dit **« la Rochette »** (47,47559 ; 3,91847), pas de bloc cartographié. « La Grosse Pierre » (47,47323 ; 3,93605) et les rochers du Crot de la Foudre (47,46265 ; 3,94729) sont à 2–4 km, hors champ. | — |
| 6 | Foncier et protections | Bon point pour Avallon : la **forêt communale d'Avallon** (ONF) couvre les deux versants du Cousin (parcelles E 16–18, 34, 79, 80 ; C 44, 47, 50, 51, 77, 370, 606 ; D 53… : « COMMUNE D'AVALLON », DGFiP 2025). Mauvais point : toute la vallée est **Natura 2000 (SIC FR2600987 Morvan)**, **ZNIEFF 1 (260008510)**, **PNR du Morvan**, géosite INPG, et les rochers/promenades sont **sites classés** — ce que FAQ 8 exclut (« tant que ce ne sont pas des zones protégées »). G1 touche deux parcelles privées (C 166, C 167) et deux communales (D 53, C 370) ; ses berges aval sont privées (C 8, C 578). | — |
| 7 | Avallon vs Isère | **Avallon satisfait moins bien l'énigme 12.** Isère/K1 : carrefour à 1 062 m et cap 127° de la tour = **sur le rayon de tierce et sur l'anneau**, ravin visible sur 740 m dans l'axe du matin, bâtiment à 161 m, seulement ZNIEFF 2 (inventaire) ; chaîne E8 (Hugues d'Avalon) → E9 (Bayard) → E11 (+0,02 %) → E12 (« portes d'Avalon » historiques). Avallon : distance à −0,96 %, angle hors du secteur de Lancelot dans un des deux modèles, **aucun carrefour sur le rayon de tierce avec de l'eau**, le candidat le plus proche (G1) à 19° et +10 %, visibilité rasante, Natura 2000. Pour Avallon : chemins de ronde littéraux et toute-saison, blason d'Avallon sur la carte du jeu (A8), forêt communale, « Cousin-la-Roche ». | Avallon = fin de chasse : **5 %** (Isère : inchangé) |

## 1. L'hypothèse et sa géométrie

- Point de départ : Saint-Palais (43,3292 ; −1,0325), cap et distance géodésiques (`a41_fetch.py` + calcul inline, WGS 84). Résultats : Tour de l'Horloge 601,75 km / 38,09° ; bastion de la Petite Porte (« remparts d'Avallon » Wikidata 47,4847 ; 3,90718) 601,58 km / 38,11° ; Terreaux Vauban 602,02 km / 38,08°. Comparaison : tour d'Avalon (Isère) 607,70 km / 64,97°, château Bayard 606,6 km / 64,99°.
- Tolérance : FAQ03-060 « un peu moins d'un pour cent » ; FAQ03-049 « un pour cent maximum ». Avallon est à −0,96 % (193,4 × π) ou −0,81 % (193,1 × π) : recevable de justesse, alors que l'Isère tombe au vingt-millième.
- Angle : l'hypothèse appelle 38,2° « siège de Lancelot ». Sur la Table de Winchester, Lancelot (siège 2) occupe 27,7°–41,5° (centre 34,6°) dans le modèle à 26 unités mesuré en A37, ou 21,6°–36,0° (centre 28,8°) dans le modèle à 25 secteurs de 14,4° (A36). 38,1° est donc à 3,5° du centre d'un modèle et hors secteur dans l'autre. Aucun rapport (A36–A40) n'a dérivé 38° ; le cap est, comme 65° en Isère, **mesuré sur l'arrivée**.
- Pour mémoire, Vézelay (47,4664 ; 3,7483) est à 592,2 km / 37,4° (−2,5 %) : hors tolérance.

## 2. Les chemins de rempart d'Avallon

Sources : polygones des sites classés PatriNat (`patrinat_sc`), BD TOPO (bâtiments « Tour, donjon », murs), Wikidata (P131 = Q207572), Wikipédia, topoguide « Avallon Découverte » du PNR du Morvan (PDF extrait, `dl/avallon_decouverte.pdf`).

| Code | Lieu | Emprise / point | Hauteur d'observation retenue | Ce qu'il domine |
|---|---|---|---|---|
| PP | Promenade de la Petite Porte + bastion (1590) + chemin de ronde sous l'échauguette, « lacets bétonnés » au pied des remparts | 47,4842–47,4861 N, 3,9059–3,9081 E ; pointe sud ≈ 47,4844 ; 3,9072 (z 244–253 m) | 3 m (6 m pour le bastion T3 47,48471 ; 3,90718) | la vallée du Cousin au sud (vue « sur les paysages du Morvan »), le ruisseau des Minimes à l'est (98–511 m), le ruisseau du Potot à l'ouest (455–515 m), le Cousin à Cousin-le-Pont (515–900 m, caps 172–229°) et la Grenetière (1,3–1,4 km, cap 154–157°) |
| TV | Promenade des Terreaux Vauban (bastion nord-ouest, statue de Vauban) | 47,4894–47,4901 N, 3,9053–3,9078 E (z 258–260) | 3 m | le Potot au nord-ouest, la ville ; rien vers le sud-est (crête de la ville à +1 m) |
| CAP | Promenade des Capucins (rue de Lyon) | 47,4902–47,4921 N, 3,9092–3,9098 E (z 257–259) | 3 m | le vallon des Minimes à l'est |
| TH | Tour de l'Horloge (1456) | 47,48677 ; 3,90708 (z sol 262 ; 17 m BD TOPO, 49 m selon Wikipédia) | 25 m | tout le sud et l'est |

Points notés : le texte d'E12 (« dernière veille au chemin de rempart ») et FAQ 8 (« chemin d'un mur ou d'une tour ») collent littéralement à PP + TH. Mais « le chemin de rempart est un point précis » (FAQ07-268) : à Avallon il faudrait choisir entre 500 m de promenades et une tour, sans critère.

## 3. Carrefours, ruisseaux, bâtiments, visibilité (`a41_analyse.py`, `a41_3e11e.py`, `a41_profils.py`)

Méthode identique à l'Isère (§ 4 de `12_ad_vitam_aeternam.md`) : BD TOPO complète (2 150 tronçons de route, 246 tronçons hydrographiques, 5 662 bâtiments, 655 zones de végétation), MNT RGE ALTI au pas de 25 m (241 × 241, rayon 3 km, `a41_dem.py`), graphe des voies, 233 carrefours à ≥ 3 branches dont ≥ 2 chemins/sentiers/routes empierrées à < 2,7 km de TH ; visibilité ligne de visée depuis 40–49 points de chaque promenade et depuis les tours ; contrôle des visées critiques sur profils RGE ALTI à 5 m (service `elevationLine`) ; contrôle orthophoto 20 cm.

Filtre « ruisseau < 100 m, bâtiment > 100 m, visible d'au moins un rempart » → **3 carrefours sur 233** :

| Code | Carrefour | Depuis PP (dist., cap) | Ruisseau | Bâtiment | Visibilité (MNT 25 m / profil 5 m) | Foncier, protections | Verdict |
|---|---|---|---|---|---|---|---|
| **G1** | **47,47590 ; 3,91653**, 3 chemins, forêt, z 198 m, lieu-dit la Côte Guillaume / la Rochette | 1 124 m, **145°** (T3 : 1 205 m, 144° ; TH : 1 400 m, 149°) | **la Grenetière** (permanent) à 40 m ; thalweg 5 m à 45 m | 126 m (la Tour au Crible) | PP : −2 m / **+1,4 à +2,4 m** (rasant, crête à 45 m de l'observateur) ; TH : +2,5 m ; TV, CAP : caché | chemin non cadastré ; C 166, C 167 **privées**, D 53 et C 370 **commune d'Avallon** ; **Natura 2000 SIC FR2600987**, ZNIEFF 1, PNR, PLU N, hors ONF | meilleur candidat, mais 19° et +5–13 % hors des constructions de tierce ; visibilité douteuse à travers la forêt |
| W1 | 47,48302 ; 3,89634, 3 sentiers, forêt, z 205 | 870 m, **261°** (côté couchant) | le Cousin à 92 m | 132 m | PP : −1 m / **−0,7 m (caché)** ; T3 : +1,7 m | **commune d'Avallon E 80** (forêt communale, taillis) ; Natura 2000, ZNIEFF 1 | contraire à l'« astre glorieux… au matin » (ouest), visibilité nulle |
| N1 | 47,50386 ; 3,91083, chemin + 2 routes, champs, z 250 | 2 042 m, 9° | ru du Potot (intermittent) à 65 m | 195 m | TV, CAP, TH : oui | zone A (agricole), non cadastré | au nord, en plaine agricole : incompatible |

Quasi-candidats écartés (table complète dans le CSV) :
- **M1** 47,48650 ; 3,91132 (3 sentiers, bois des Jardins-terrasses, 238 m de TH, **cap 112°**, « très proche du rempart ») : ruisseau des Minimes à 125 m, **maison à 63 m** ; le vallon des Minimes est la lisière urbaine (lycée, parc des Chaumes).
- **Cousin-la-Roche / Pont Claireau** (47,47949 ; 3,91322 ; 47,47994 ; 3,91372 ; 47,48072 ; 3,91384) : le Cousin à 33–135 m mais **maisons à 13–34 m** et **gorge cachée** de PP, TH, TV, CAP (−7 à −24 m) ; PLU Ns1a.
- **R1 / R2** (plateau des Grandes Chaumes, voir § 4) : pas d'eau.
- Vallon de l'Aillon (sud-ouest, 47,470 ; 3,885, carrefours à 4–54 m du ruisseau, bâtiments à 600–1 150 m, forêts communales d'Avallon et de Pontaubert) : **tous cachés** (−10 à −38 m) et à 2,3–2,7 km, cap 215–245°.
- Cousin aval vers les Isles de la Baume (47,482–47,486 ; 3,875–3,885) : cachés (−40 à −60 m), cap 250–275°.

Ruisseaux visibles depuis PP (3 m) : Minimes 55/72 points (98–511 m, caps 45–178°), Potot 29 points (455–515 m), Cousin à Cousin-le-Pont 23–61 points (515–900 m, caps 172–229°), Grenetière 48/209 points (1 323–2 450 m, caps 154–160°), ru intermittent des Chaumes (47,48351 ; 3,91350, 604–625 m, **caps 127–136°** : dans l'axe du matin, mais lotissement à < 60 m). **Aucun ruisseau visible n'a de carrefour isolé des bâtiments.**

## 4. Les troisième et onzième appliqués à Avallon

Conventions de l'Isère (A35) transposées à 47,49° N : à l'équinoxe, soleil à l'heure de tierce (9 h solaires) au **cap 126,4°**, à la onzième heure (17 h) au **cap 258,8°** ; deux points sur ces rayons à 1 850 m l'un de l'autre sont à **1 005 m** du rempart ; trigone à 120° : **1 068 m**.

| Observateur | Point de tierce 1 005 m | Point de tierce 1 068 m | Carrefour le plus proche | Eau |
|---|---|---|---|---|
| PP (centroïde) | 47,47970 ; 3,91766 (z 271) | 47,47936 ; 3,91834 | **R2** 47,47982 ; 3,91740 à **24 m** ; R1 47,47868 ; 3,91876 à 82 m | Cousin à 321 / 285 m ; aucun thalweg > 1 ha à < 78 m |
| T3 bastion | 47,47933 ; 3,91793 | 47,47900 ; 3,91861 | R2 à 67 m ; **R1 à 37 m** | idem |
| TH | 47,48139 ; 3,91783 | 47,48106 ; 3,91851 | 47,48189 ; 3,91614 à 139 m (maison à 151 m) | ru intermittent à 260 m |
| TV | 47,48436 ; 3,91730 | 47,48403 ; 3,91798 | 47,48428 ; 3,91658 à 55 m (**maison à 12 m**, lotissement) | aucun |
| CAP | 47,48572 ; 3,92027 | 47,48538 ; 3,92095 | 47,48601 ; 3,91860 à 130 m (maison à 9 m) | aucun |

- **R1** (47,47868 ; 3,91876) : croisée route empierrée / sentier / route en lisière d'une futaie résineuse communale (parcelle C 51, 4 346 m², commune d'Avallon ; C 52 voisine privée), au bord d'une coupe rase avec piste (clairière réelle, cf. `A41_ortho_R1.png`), z 275 m, bâtiment à 270 m, **visible de PP/T3/TH à +1,8 m**. Mais pente douce vers l'ouest (−9,8 m sur 50 m) et aucune eau : le premier thalweg drainant 1 ha est à 78 m (47,47918 ; 3,91803), le ravin de 5 ha à 178 m, le Cousin à 285 m, 85 m plus bas. **R2** (47,47982 ; 3,91740) : zone A, bâtiment à 178 m, Cousin à 321 m. Le rayon de tierce vise donc un plateau sec.
- Hasard : 233 carrefours sur 22,9 km² (10,2/km²) → P(carrefour à < 24 m d'un point donné) = 1,8 %, < 60 m : 11,5 %, < 100 m : 32 %. Avec 12 tirages (6 observateurs × 2 rayons), obtenir un écart ≤ 24 m au moins une fois a ≈ 20 % de chances. La coïncidence R2 ne vaut rien ; celle de K1 en Isère (26–61 m pour **un seul** observateur, et avec le ravin) reste la seule « structurée ».
- Onzième heure (cap 259°) : points à 47,4833 ; 3,8938 (PP) ou 47,4850 ; 3,8940 (TH) = versant de la Morlande au-dessus de Cousin-le-Pont (forêt communale E 79/E 80), sans objet remarquable.
- Anneau 950–1 120 m dans le secteur 90–140° : 5 carrefours seulement (R1 ×2, R2, 47,47723 ; 3,91850 caché −11 m, et un carrefour urbain des Chaumes). G1 est hors anneau (1 124–1 205 m) et hors secteur (144–149°).

## 5. La grande roche, les eaux enchantées

- Toponymie officielle (BD TOPO, cadastre) : **Cousin-la-Roche** (faubourg, 47,4822–47,4845 ; 3,907–3,911), **Cousin-sous-Roche / Sous Roche** (camping, 47,48019 ; 3,91382), **Rocher du Cousin** (site d'escalade, 47,48094 ; 3,91263), **le Pont Claireau** (47,47959 ; 3,91118), **la Rochette** (47,47559 ; 3,91847), **la Grosse Pierre** (47,47323 ; 3,93605), **le Crot Pierre** (47,46918 ; 3,92962), **le Crot de la Foudre** (rochers, 47,46265 ; 3,94729), « Pavé la Roche » (place en ville), « la Roche Verte » (47,48726 ; 3,90383, ville). « Rocher de la Morlande » et « les Alleux » : la Morlande est le quartier ouest (escarpements urbanisés), « les Alleux » une parcelle privée (D 142, 1,85 ha, « LES ALLEUX ») sur le versant sud du Cousin à 47,4789 ; 3,9039, sans carrefour-ruisseau.
- La roche « qui barre le passage le long du ruisseau » et la « cascade » existent **au Pont Claireau** (barres rocheuses naturelles dans le lit du Cousin, Wikipédia) et au Rocher du Cousin : c'est le secteur le plus « arthurien » du site. Mais il est (a) dans le **site classé FR3201559**, (b) dans le hameau, (c) **invisible** de tous les remparts (gorge encaissée, −24 m sous la crête de la Côte Camelin), (d) sans carrefour de chemins loin des maisons. Il échoue sur quatre contraintes FAQ (05-107, 05-155, 06-025, FAQ 8).
- Le Cousin n'est pas un « ruisseau » (module 3,9 m³/s) ; les « eaux enchantées » seraient la Grenetière (G1), les Minimes ou le Potot.

## 6. Statut foncier et protections (`a41_fetch_layers.py`, `a41_pm_lookup.py`)

- Cadastre Etalab 2026 des communes 89025 Avallon, 89011 Annéot, 89159 Étaule, 89235 Magny, 89306 Pontaubert, 89378 Sauvigny-le-Bois, 89203 Island, 89433 Vault-de-Lugny (19 301 parcelles) ; fichier DGFiP des parcelles des personnes morales, situation 2025, Yonne (`PM_25_NB_890.csv`, 174 506 parcelles).
- **Forêt communale d'Avallon** (ONF, BD TOPO `foret_publique`) : versant nord du Cousin (les Quatre Coupes, E 16–18, 34, 79, 80), Bois Dieu (C 66–86), Grandes Chaumes (C 44–51, 603, 606), Côte Guillaume (C 370–372), Bois des Courtois (D 53), Pont Claireau (AK 215 « landes », 1,3 ha = le Rocher du Cousin). C'est un atout réel d'Avallon par rapport au vallon de Rebouchet (Isère), où seuls K4/N1 sont sur terrain public.
- Protections (PatriNat) touchant la vallée du Cousin au sud d'Avallon : **Natura 2000 SIC FR2600987** « Milieux humides, forêts, pelouses et habitats à chauves-souris du Morvan » (G1, R1, R2, W1, Pont Claireau tous dedans), **ZNIEFF 1 260008510** « Forêts riveraines et de ravin, prairies humides de la vallée du Cousin », ZNIEFF 2 260014888, **PNR du Morvan**, **géosite INPG BOU0009**, **sites classés** FR3201559 (rochers), FR3201562-65 (trois promenades, square Houdaille). PLU d'Avallon : zone N partout dans la vallée, Ns1a à Cousin-la-Roche, « espace de bon fonctionnement du cours d'eau » le long du Cousin et de la Grenetière, EBC sur plusieurs bois. En Isère, K1/K2/K4/N1 ne sont qu'en ZNIEFF 2 (inventaire, aucune protection), hors Natura 2000.
- Lecture FAQ 8 (« partout dans le domaine public, tant que ce ne sont pas des zones protégées ou des terrains privés ») : à Avallon, le domaine public existe (forêt communale) mais **tout le secteur utile est en zone protégée** (Natura 2000 + site classé pour les rochers).

## 7. Comparaison avec l'Isère et conclusion

| Critère (FAQ) | Isère — tour d'Avalon / K1 | Avallon (Yonne) — PP / G1 |
|---|---|---|
| Distance E11 (193,4 × π) | +0,02 % | −0,96 % (limite) |
| Angle E11 | 65° mesuré, non dérivé | 38,1° mesuré, non dérivé ; Lancelot seulement en modèle 26 u |
| Chaîne narrative | Hugues d'Avalon (E8) né au donjon, Bayard (E9) né à 1 km, « portes d'Avalon » (enceinte de 1266) | blason d'Avallon sur la carte (A8) ; aucun lien E8/E9 ; « Avallon » ≠ Avalon mais homonymie forte |
| Chemin de rempart précis, toute l'année | rue du Rempart + chemin de ronde de la motte | promenades classées, chemin de ronde de la Petite Porte (plusieurs points possibles) |
| Clairière = jonction visible, très proche, rempart pas l'un des chemins | K1 à 1 062 m, visible (74/86 points du ravin) | G1 à 1,12–1,4 km, visible à 1,4–2,5 m près (rasant), 19° hors axe |
| Ruisseau éclairé par le soleil du matin | ravin de Rebouchet plein sud-est (127°) | Grenetière à 145° ; ruisseaux dans l'axe (Minimes, ru des Chaumes) en zone urbaine |
| Dix stades / tierce | K1 sur le rayon de tierce (1,3°) et sur l'anneau (26–61 m) | rayon de tierce → plateau sec (R1/R2) ; G1 hors rayon et hors anneau |
| Loin de tout bâtiment | 161 m (K1), 618–823 m (K4, N1) | 126 m (G1), 270 m (R1) |
| Domaine public, hors zone protégée | privé (K1) ou communal (K4, N1) ; ZNIEFF 2 seulement | communal possible ; **Natura 2000 + ZNIEFF 1** partout, sites classés sur les rochers |
| Grande roche cartographiée | cascades M3/M4 du LiDAR (A11) | Rocher du Cousin / Pont Claireau : site classé, hameau, invisible |

**Conclusion.** Avallon (Yonne) n'est pas une alternative crédible à la tour d'Avalon pour l'énigme 12 : la traversée y arrive à la limite de la tolérance, l'angle n'est pas dérivé, et surtout **aucune jonction de chemins n'y réunit ruisseau + isolement + visibilité + axe du matin + dix stades**, alors que K1 les réunit toutes (avec la réserve foncière connue). Les seules pièces en faveur d'Avallon sont littéraires (chemins de ronde, blason sur la carte, « Cousin-la-Roche ») et foncières (forêt communale), et elles sont annulées par les protections (Natura 2000, sites classés). Confiance que la fin de chasse soit à Avallon : **5 %**. À conserver si une dérivation indépendante de 38° apparaissait : G1 (47,47590 ; 3,91653) puis la Grenetière vers l'amont (sud-est), à senestre en arrivant de la Petite Porte.

## 8. Sources, scripts, essais négatifs

Scripts (tous dans `solutions/travail/scripts/`) : `a41_fetch.py` (BD TOPO WFS, 22 couches, 8 communes), `a41_dem.py` (RGE ALTI 25 m, 58 081 points), `a41_fetch_layers.py` (ONF, PatriNat, PLU wfs_du, parcellaire express, cadastre Etalab des 8 communes), `a41_analyse.py` (graphe, 233 carrefours, visibilité 7 observateurs, foncier, protections → `junctions.json` / `A41_jonctions_avallon.csv`), `a41_3e11e.py` (constructions de tierce, anneau, visibilité des ruisseaux), `a41_profils.py` (48 profils de visée à 5 m), `a41_thalweg.py` (grilles 5 m, accumulation D8 autour de R1 et G1), `a41_pm_lookup.py` (DGFiP 2025, propriétaires), `a41_carte.py` (WMTS Plan IGN / ortho), `a41_overpass.py` (OSM, **échec**).

Sources externes : géoplateforme IGN (WFS `data.geopf.fr/wfs/ows`, altimétrie REST `ign_rge_alti_wld`, WMTS) ; cadastre.data.gouv.fr (Etalab) ; data.economie.gouv.fr « fichier des parcelles, situation 2025, dpts 57 à 976 » (171 Mo) ; Wikidata (Q207572 : remparts 47,4847 ; 3,90718, Tour de l'Horloge 47,486766 ; 3,907077) ; Wikipédia « Avallon » (fortifications 1404–1590, Pont Claireau, hydrographie) ; topoguide « Avallon Découverte » (PNR Morvan, geotrek) ; FAQ 1–7 (03-049, 03-060, 05-107, 05-155, 05-172, 06-020, 06-025, 07-120, 07-267, 07-268, 07-287) et FAQ 8 (« domaine public… zones protégées… terrains privés »).

Essais négatifs :
- Overpass (overpass-api.de, kumi.systems, private.coffee) : connexion réinitialisée / HTTP 500 sur toutes les requêtes, même minimales → remparts pris dans PatriNat/Wikidata/BD TOPO au lieu d'OSM.
- `BDTOPO_V3:toponymie_*` : HTTP 400 ; noms pris dans `cours_d_eau`, `lieu_dit_non_habite`, cadastre `lieux_dits`.
- Wikidata SPARQL avec Q214475 (mauvais QID) : 0 résultat ; corrigé avec Q207572. Page Wikipédia « Liste des monuments historiques d'Avallon » : 404.
- Coordonnée « Tour de l'Horloge 47,4895 ; 3,9080 » du brief : fausse de 300 m (Terreaux) ; corrigée.
- Carrefours de Cousin-la-Roche / Pont Claireau : cachés et dans le hameau. Vallon des Minimes : urbain. Vallon de l'Aillon et Cousin aval (ouest) : cachés, côté couchant. Potot (nord) : champs. R1/R2 sur le rayon de tierce : sans eau (thalweg 1 ha à 78 m, 5 ha à 178 m). G1 : hors rayon (19°) et hors anneau (+5–13 %), visée rasante.
- Lancelot à 38,1° : seulement avec le modèle à 26 unités ; aucun des 12 100 combos d'A36 n'a produit Avallon.
