# A23 — Le pommeau réel : comptage des stries de la collerette et les 8 faces

Travail du 15 octobre 2026. Trois photos officielles du Puy du Fou, comparées au pommeau peint de l'enluminure 1 (A22).

Scripts : `scratchpad/chantier6/`.
- `unwrap.py`, `panels.py`, `crest.py` : photo du joaillier.
- `lowres.py`, `fitlow.py`, `perN.py`, `perN2.py`, `reg.py`, `countlow.py`, `nfit.py` : photos « roche » et « grand plan ».
- `sim.py` : test de repliement (aliasing).
- `faces.py` : tuiles des faces.

Images produites dans `travail/` :
- `A23_joaillier_stries_numerotees.png` : 35 détections numérotées. Le n° 7 est un faux positif, sur le pouce.
- `A23_roche_stries_numerotees.png` : 48 détections numérotées. Les traits rouges sont les séparateurs théoriques à 22,5° + 45k.
- `A23_faces_joaillier.png`, `A23_faces_roche.png`, `A23_faces_grand_plan.png` : faces nommées. Dans les tuiles, chaque face est tournée avec l'extérieur en haut.

## Résultat en bref

- **La collerette compte environ 50 stries : 48 à 52 probable, 46 à 56 au plus large.** Ni 64 ni 72 ne sont compatibles avec les photos.
  - Nombres « ronds » encore compatibles : **48** (6 par face, le plus « architectural »), 50 et 52 (« environ cinquante-deux traits » dans la question de la FAQ 8).
  - 56 reste marginal ; 60, 64, 72, 80 et 96 sont exclus.
- **L'hypothèse « 72 stries de 5°, donc 13 stries = 65° » tombe.**
- **Les 8 faces forment une rose des vents en lettres gothiques : N, E, S, O** (O pour Ouest, en français), sur les faces cardinales. Les quatre faces intercardinales portent des **entrelacs** (nœuds ornementaux), sans lettre lisible.
  - Le N est à l'extrémité du pommeau, opposé à la lame. Le S est côté fusée.
  - L'ordre N → E → S → O est horaire quand on regarde la face sertie. C'est conforme à FAQ05-092.
  - Les gravures ne forment ni un mot ni une suite numérique : c'est une boussole.

## 1. Comptage des stries par photo

### 1a. Photo « roche » (`epee-exkalibur-dans-la-roche…jpg`, pommeau de face, anneau entier visible)

**Géométrie**
- L'anneau strié est centré au pixel (1100,1 ; 315,3), entre les rayons ≈ 14,5 et 19,5 px.
- L'ellipse est légèrement aplatie : petit axe / grand axe ≈ 0,93-0,96.
- **Le secteur visible fait 360°.**

**Résolution**
- Le pas observé est d'environ 2,2 px au rayon 17,5.
- La limite de Nyquist à ce rayon est d'environ 55 stries par tour, donc 50 stries restent mesurables.

**Test de repliement (`sim.py`)**
- J'ai simulé des grilles radiales de N stries, floutées puis échantillonnées au même pixel.
- Pour N = 72, le pic sort à 72 et reste faible. Pour N ≥ 80, on obtient un spectre informe vers 31-47.
- **Aucun N élevé ne produit un pic propre à 50.** Le pic observé n'est donc pas un artefact de repliement.

**Spectre (`perN.py`)**
- Harmonique angulaire maximale, après recherche du centre et de l'ellipse :

  | N | 46 | 48 | 50 | 52 | 54 | 56 | 60 | 64 | 72 |
  |---|---|---|---|---|---|---|---|---|---|
  | amplitude | 2,56 | 2,78 | **2,98** | 2,60 | 2,06 | 1,69 | 1,09 | 0,64 | **0,24** |

  La bosse est large, entre 46 et 52, avec son maximum à 50.

**Comptage des crêtes (`countlow.py`, `reg.py`)**
- 48 à 49 crêtes, au pas moyen de 7,3°, soit 360/7,3 ≈ 49.
- La géométrie la plus régulière (écart-type relatif du pas 0,13) donne 48, 49 ou 50 crêtes selon le réglage.
- Deux trous d'environ 11° (en bas, en haut) cachent probablement une strie chacun : vérifié visuellement, une crête faible y apparaît.
- Deux pas courts d'environ 5° sont peut-être des doublons.
- Par octant (séparateurs à 22,5° + 45k) : 5, 6, 7, 6, 5, 6, 7, 6.

**Estimation : 50 ± 2.**

### 1b. Photo du joaillier (`…pommeau_joaillier.jpg`, macro de biais, pouce et index devant)

**Géométrie**
- La crête des stries porte des reflets blancs. Une ellipse ajustée sur 32 reflets relevés à la main a pour centre (1198, 774) et pour demi-axes 97 × 75 px.
- Il y a une forte perspective : le pas apparent varie de 5° (en haut) à 9° (sur les côtés) en angle paramétrique. Le redressement affine ne suffit donc pas.
- L'homographie complète n'est pas déterminable : les séparateurs relevés ne sont pas concourants, à cause du relief bombé de la collerette et des sommets cachés.

**Stries visibles**
- **35 à 36 stries** (34 détections justes, plus 1 ou 2 manquées).
- Elles couvrent ≈ 260° d'angle paramétrique. Le pouce masque les secteurs E et SE et une partie du S.

**Contrôle par les faces**
- Entre le séparateur SO|S (bas gauche) et le séparateur N|NE (haut droit), il y a 4 octants (SO, O, NO, N), soit 180° vrais. On y compte **24-25 stries**, d'où N ≈ 48-50.
- Le seul octant entièrement net (SO, entre les séparateurs O|SO et SO|S) contient environ 6 stries.

**Estimation : 48 ± 6.** La photo est moins précise que la « roche », mais **72 est exclu** : il faudrait 36 stries sur ces 4 octants, et on en voit 24-25.

### 1c. Photo « grand plan » (`…grand_plan.jpg`, épée à plat)

- L'anneau mesure ≈ 16-19 px de rayon. La photo est fortement renforcée en netteté et le centre est incertain (± 2 px).
- **Spectre plat entre 41 et 54**, sans pic (`perN2.py`). Valeur pour 72 : 0,20, soit rien.
- L'arc le plus net (secteur 80-150° dans la bande déroulée) donne un pas d'environ 6,5° (≈ 55). Ce pas est biaisé par l'erreur de centre.
- **Estimation : 45-58, non concluante.** Elle reste compatible avec 50 et exclut 72.

### 1d. Le dessin (enluminure 1, A22)

- **Le pommeau peint n'a pas de collerette striée.**
  - Ses 53-55 traits remplissent les 8 faces (6-7 traits par face).
  - Le centre est un disque rouge à 4 losanges blancs.
- Sur l'épée forgée, les faces portent les lettres et les entrelacs ; les « nombreux traits » (FAQ02-123 : « au moins une cinquantaine ») sont reportés sur la collerette.
- Le compte est voisin : **≈ 50 réels contre 53-55 peints.** L'idée d'un « cercle d'une cinquantaine de traits » est commune aux deux.

### Synthèse

| Photo | Stries visibles | Secteur visible | Estimation totale |
|---|---|---|---|
| Roche (de face) | 48-49 détectées (+2 probables, −0 à 2 doublons) | 360° | **50 ± 2** |
| Joaillier (macro de biais) | 35-36 | ≈ 260° ; 24-25 sur 4 octants | 48 ± 6 |
| Grand plan | non comptable proprement | 360° | 45-58 (non concluant) |
| Enluminure 1 | 53-55 traits, sur les faces | 360° | — |

**Nombre retenu : 50 (de 48 à 52), confiance ≈ 70 % pour cet intervalle.**
- 48 et 50 sont les deux candidats principaux, impossibles à départager. 48 serait plus « logique » : 6 par face, et le dessin compte 6-7 par face.
- **72 est exclu (confiance > 95 %).**

## 2. Les 8 faces

**Recalage des photos** (par la fusée et la languette sommitale) :
- roche : N en haut ;
- grand plan : N à gauche, la fusée à droite ;
- joaillier : N en haut à droite, soit une rotation de 45° dans le sens horaire.

Dans les trois photos, le sens N → E → S → O est le même : c'est donc la même face sertie, ou deux faces identiques.

| Face | Motif | Photos où elle est lisible |
|---|---|---|
| **N** (sommet, opposé à la lame) | Lettre gothique **N** (textura, deux fûts reliés, aspect « u/Ш ») | roche (nette), grand plan, joaillier (en partie) |
| NE | **Entrelacs** en S/8, à boucles, symétrique par rotation de 180°. Aucune lettre. | joaillier (très net), roche |
| **E** | Lettre gothique **E** (forme onciale arrondie) | roche, grand plan |
| SE | Entrelacs, du même type | roche, grand plan, joaillier (bord) |
| **S** (côté fusée) | Lettre gothique **S** | roche, grand plan, joaillier (très net) |
| SO | Entrelacs, du même type | joaillier (net), roche |
| **O** | Lettre gothique **O** (Ouest ; panse à bec, aspect « Ꝺ ») | joaillier, roche, grand plan |
| NO | Entrelacs | roche, grand plan |

**Orientation des lettres** : elles semblent tracées le pied vers le centre, lisibles depuis la pierre, mais ce n'est pas certain sur ces résolutions. Les tuiles `A23_faces_*.png` les montrent toutes l'extérieur en haut.

**Interprétation**
- Ce n'est ni un mot ni une suite : c'est la **rose des vents française N-E-S-O**, complétée par 4 ornements intercardinaux.
- Les entrelacs ne ressemblent ni aux pattes de dragon, ni au calice, ni aux symboles du ciel de l'enluminure 9 (loup, étoile, arc-en-ciel, âne, ancre, lune). Ils ne codent ni « NE/SE/SO/NO » ni une lettre exploitable.

**Lien avec la rose de la carte**
- Même structure à 8 directions, mais la carte remplace les lettres par **I à VIII**, avec I = N. Le pommeau donne donc la clé de lecture : I = N, III = E, V = S, VII = O.
- Rapprochement avec E12, à confirmer : « 8 pas suivant le jour dernier ». « Le jour dernier » = le 8e jour = premier jour (« qui dit dernier jour dit aussi premier jour »). Sur la rose, VIII = NO, puis I = N.

**Le N au sommet** : le N est placé à l'opposé de la lame. Épée plantée pointe en bas (la photo « roche », l'enluminure), le pommeau est une boussole nord en haut. C'est cohérent avec FAQ01-155 (« l'épée est-elle une boussole ? » – « capitale »).

## 3. Impact sur E11 et E12

**L'hypothèse « 72 stries de 5° » est réfutée par les photos.**

Avec ≈ 50 stries, la lecture robuste est **9 stries** :
- **N = 50** : 9 × 7,2° = **64,8°**. Cible géodésique 65,04° (Saint-Palais → tour d'Avalon), écart 0,24°. A22 avait déjà relevé « 9 × 360/50 = 64,80° », jugé arbitraire.
- **N = 48** : 9 × 7,5° = **67,5°**. Cible écran 67,41°. Cet angle est aussi le séparateur NE|E, déjà signalé par A20 et A22.

Les deux conventions retombent donc sur « 9 stries depuis le N » selon que N vaut 50 ou 48. Il serait tentant d'y lier les **neuf chevaliers** de l'enluminure 2. **Je ne le force pas** :
- rien dans E11 ne désigne explicitement 9 ;
- le comptage ne départage pas 48 et 50 ;
- avec 52, 9 stries donneraient 62,3°.

Confiance qu'E11 se lise ainsi : ≈ 15 %. C'est un peu plus qu'A22, sans plus. Pour trancher, il faudrait une photo haute définition de face, non retrouvée ici : le comptage exact de la collerette déciderait entre 64,8° et 67,5°.

**E12** : le pommeau confirme une boussole à 8 directions N-E-S-O. Les 8 derniers pas se règlent probablement sur une direction, via la rose (I…VIII ↔ N…NO) et « le jour dernier ». Le nombre de stries n'y intervient pas.

## 4. Limites

- Aucune photo n'est à la fois de face et en haute définition. La meilleure (la « roche ») est à 2,2 px par strie, et l'incertitude de ± 2 stries vient de là.
- La photo du joaillier montre un relief bombé et une forte perspective : les séparateurs ne sont pas concourants dans l'image, donc pas de redressement exact.
- Je n'ai téléchargé aucune nouvelle image. Je n'ai pas consulté la FAQ 8 directement : les extraits utiles viennent d'A22.
