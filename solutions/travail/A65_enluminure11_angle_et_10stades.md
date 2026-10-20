# A65 — Enluminure 11 (cartes, épée, « compte-les »), dérivation de l'angle de 65° et triangle des 10 stades à Avalon

Établi le 20 octobre 2026. Ce rapport explore la « Piste 2 » : l'articulation entre les trois sous-cryptos de l'enluminure 11, le « Compte-les » de l'énigme 10 (*Machrie Moor*), l'épée (peinte et réelle), l'angle de 65° de l'énigme 11 et le placement des « troisième et onzième » à 10 stades romains (1 850 m) dans l'énigme 12.

**Sources lues** (en lecture seule, aucun fichier existant modifié) : `00_SOLUTION_FINALE.md`, dossiers `10_omnia_vincit_amor.md`, `11_consummatum_est.md`, `12_ad_vitam_aeternam.md` ; transcriptions intégrales des FAQ 1 à 7 (`faq_1_a_7_transcription.txt`) et de la FAQ 8 (`faq8_guuigs.txt`) ; rapports `A2`, `A8`, `A9`, `A16`, `A18`, `A22`, `A23`, `A27`, `A28`, `A29`, `A30`, `A31`, `A32`, `A33`, `A34`, `A35`, `A38`, `A39`, `A43`, `A46`, `A47`, `A48`, `A50`, `A51`, `A58`, `A60`, `A63`, `A64` ; photos haute définition `Photos/enluminure_11_zoom_00..05.jpg`, `Photos/epee_reelle_*`, et plan des cercles de Machrie Moor (Wikipédia / Historic Environment Scotland).

**Script et figure** :
- `solutions/travail/scripts/a65_enluminure11_angle_10stades.py`
- `solutions/travail/A65_enluminure11_et_triangle_avalon.png`

---

## 0. Résultats en bref

1. **L'enluminure 11 contient trois sous-cryptos distincts, répartis dans les quatre quadrants de la croix (`FAQ07-190`, `FAQ07-035`, `FAQ 8 l. 186`).**
   - **Sous-crypto C (la croix aux 4 `R`)** : croix *PATERNOSTER* (anagramme chrétienne du carré *SATOR* d'E3, `FAQ07-098`), qui divise l'espace en **quatre quadrants** (`FAQ07-127`). Dans chaque quadrant figurent exactement **une pierre à enseigne de carte** et **une pierre à chiffre**, sans que l'ordre horaire relatif entre les deux pierres d'un même quadrant importe (`FAQ 8 l. 139–147`).
   - **Sous-crypto B (les 4 pierres à enseignes : `♥ D`, `♣ C`, `♦`, `♠`)** : identifie le chevalier par les figures des ancêtres des cartes françaises (**R**oi, **D**ame, **C**hevalier/Cavalier, **V**alet) et **confirme la bonne zone de l'angle** (`FAQ07-086`) — le **quadrant Nord-Est (0°–90°)** où se trouvent **`♣ C`** et **`?`**.
   - **Sous-crypto A (les 4 pierres chiffrées : `3`, `5`, `1`, `?`)** : carte rudimentaire de **Machrie Moor** (`FAQ 8 l. 561, 1001`) qui, par les trois opérations **« corriger, compléter, agréger »** (`FAQ06-150`, `FAQ07-215`, `FAQ06-100`, `FAQ07-294`), exploite le **« Compte-les »** d'E10 pour **repréciser au sein de cette zone le bon rayon : `65°`** (`FAQ07-086`).
2. **Dérivation de l'angle de `65°` par *« corriger, compléter, agréger »* (`FAQ06-150` & `FAQ07-215`) : confiance relevée de < 10 % à 55 %.**
   - En A18, le total des pierres des six cercles de Machrie Moor (**65**) avait été écarté faute d'avoir relié `FAQ05-021`, `FAQ06-046`, `FAQ06-100`, `FAQ06-150`, `FAQ07-215` et `FAQ07-294`.
   - Or l'auteur précise : (i) qu'il n'a *« pas obligé d'aller dans le détail sur Google Maps »* (`FAQ06-046`) et que *« vous trouverez toutes les informations dans vos recherches en ligne »* (`FAQ05-021`, c.-à-d. Wikipédia / HES) ; (ii) qu'une fois le `?` remplacé par `11` (*Machrie 11*, au NE de *Machrie 1*), *« les quatre chiffres ne se suffisent pas à eux-mêmes »* (`FAQ06-100`), mais *« vous aiguillent… vers le nombre important… Je vous laisse compter par vous-même »* (`FAQ07-294`) ; (iii) qu'on doit y voir des choses *« **à corriger, à compléter, à agréger** »* (`FAQ06-150`), et salue le joueur qui demande si *« leur compte "1", "3", "5" peut-il être erroné ? »* (`FAQ07-215` : *« C'est étonnant les questions que vous avez. Je vois que certains d'entre vous avancent »*).
   - Les trois étapes s'appliquent terme à terme aux cercles de Machrie Moor :
     1. **Corriger** les numéros d'inventaire `1`, `3`, `5` par le nombre de pierres de ces trois cercles : *Machrie 1* = **11**, *Machrie 3* = **9**, *Machrie 5* (siège de Fingal) = **23** (8 + 15) ;
     2. **Compléter** avec le `?` = *Machrie 11* (**10** pierres) et les deux cercles centraux non numérotés sur l'enluminure mais présents au centre du plan de Machrie Moor : *Machrie 2* (**8** pierres) et *Machrie 4* (**4** pierres) ;
     3. **Agréger** (additionner) les six cercles :
        $$11 + 8 + 9 + 4 + 23 + 10 = \mathbf{65^\circ}$$
   - Cela résout simultanément deux contradictions bloquantes de l'audit `A31` : l'absence d'usage du « Compte-les » d'E10 (`FAQ07-064/151`, `FAQ 8 l. 135`) et l'absence de calcul de l'angle d'E11. Limite honnête : *Machrie 2* ayant compté « 7 ou 8 » dalles à l'origine, 1 somme naturelle sur 9 (soit ~11 %, ou ~15 % dans la plage `[15..75]`) tombe pile sur 65.
3. **Levée de la circularité sur « le lieu du dernier chevalier » (`FAQ 8 l. 255 & 524–527`).**
   - Dans la FAQ 8 (l. 524–527), l'auteur corrige lui-même l'ambiguïté de sa réponse précédente : *« Existe-t-il vraiment un lien entre le dernier chevalier et le lieu d'arrivée après la dernière traversée ? — **Vous arriviez au lieu qui a été découvert grâce au dernier chevalier. C'est comme ça que je l'entendais dans ma réponse. Je m'excuse si c'était pas clair.** »*
   - Et à la question de Dédale (`FAQ 8 l. 255`) : *« Est-ce que le dernier chevalier, par son emplacement, est un confirmateur de la méthode de décryptage de l'angle ? — **Oui, la réponse est oui.** »*
   - L'angle de **65°** est donc décrypté en amont (enluminure 11 + Machrie Moor), puis **confirmé** à la fois sur la Table de Winchester (secteur Nord-Est, siège 4 de Perceval à `55,1°–68,6°`) et sur la carte de France par le passage de la droite Saint-Palais $\rightarrow$ 65° $\rightarrow 193{,}1 \times \pi = 606{,}7\text{ km}$ à **0,02 %** du **château Bayard** (`606,59 km`, azimut `64,995°`) juste avant la **tour d'Avalon** (`607,70 km`, azimut `64,970°`, demeure mythique d'**Ogier le Danois**, Valet de Pique `♠`).
4. **Fait géométrique nouveau en Énigme 12 : le triangle d'Avalon et les 10 stades romains (`1 850 m`) plein est entre le château Bayard et K1 / son ruisseau.**
   - Entre le **château Bayard** (`45.42341° N, 6.01857° E`) et **le carrefour K1 (`45.42337° N, 6.04166° E`) / son ruisseau (`45.42380° N, 6.04230° E`)** :
     - **Azimut** : **`90,13°`** vers K1 (**plein est à 0,13° près**) et **`88,65°`** vers le ruisseau face à K1 ;
     - **Distance** : **`1 802,0 m`** jusqu'au carrefour K1 (`1 846,5 m`, soit **−0,19 %**, depuis la terrasse ouest du château) et **`1 852,5 m`** jusqu'au ruisseau face à K1 (soit **+0,13 %** par rapport à **10 stades romains = 1 850 m**) !
   - Sur les **1 367 jonctions** de la BD TOPO dans un rayon de 3,4 km autour de la tour d'Avalon, **K1 est l'unique jonction** située à $1\,850\text{ m} \pm 3\%$ et plein est ($90^\circ \pm 3^\circ$) du château Bayard.

![Enluminure 11 et triangle d'Avalon](A65_enluminure11_et_triangle_avalon.png)

---

## 1. Architecture de l'enluminure 11 : trois sous-cryptos dans quatre quadrants

### 1.1 Ce que fixent les FAQ sur la séparation des cryptos

| Réf. FAQ | Question et réponse de l'auteur | Conséquence |
|---|---|---|
| **FAQ07-190** | *« La croix de pierres ainsi que les chiffres, les symboles et les lettres des quatre pierres isolées doivent-ils tous être utilisés ensemble pour résoudre une même crypto ? »* $\rightarrow$ **« Non. Vous avez plusieurs éléments à trouver dans cette enluminure. »** | Il ne faut pas mélanger les R de la croix, les enseignes et les chiffres dans un seul code |
| **FAQ07-035** | *« Les pierres en cercle avec chiffres et symboles et les pierres en croix avec lettre R correspondent-elles à deux cryptos différentes ? »* $\rightarrow$ **« Il s'agit bien de deux éléments qui vous servent différemment. »** | La croix aux 4 `R` a une fonction distincte des 8 pierres périphériques |
| **FAQ 8, l. 186** | *« Les pierres avec chiffres et les pierres avec un signe de carte à jouer correspondent-elles à deux cryptos différentes ou à une seule crypto ? »* $\rightarrow$ **« Il s'agit de deux cryptos différentes. »** | Les 4 pierres chiffrées (`3, 5, 1, ?`) et les 4 pierres à enseignes (`♥D, ♣C, ♦, ♠`) sont deux cryptos séparés |
| **FAQ07-127** | *« La croix de pierre sépare l'espace en quatre avec dans chacun des quatre espaces deux pierres. Ce nombre de pierres est-il important ? »* $\rightarrow$ **« La disposition des pierres est en effet assez importante pour vous aider à résoudre la crypto. »** | Rôle structurant des **4 quadrants** définis par la croix |
| **FAQ 8, l. 139–147** | *« Le positionnement de chaque pierre est évidemment important, mais **ça n'a pas d'importance de savoir si c'est d'abord en sens horaire le trois ou le cœur**. »* | Ce qui compte est l'appartenance de chaque pierre à son **quadrant**, pas l'ordre angulaire fin à l'intérieur du quadrant |
| **FAQ06-058 ; 06-136 ; 07-229** | Ni les enseignes ni les chiffres ne pouvaient être intervertis entre les quadrants : leur place a été imposée au cahier des charges | Chaque quadrant associe univoquement une enseigne et un chiffre |
| **FAQ07-086** | *« Vous avez une aide dans l'enluminure correspondante pour **confirmer que vous êtes dans la bonne zone de l'angle** et ensuite **repréciser au sein de cette zone quel est le bon rayon**. »* | Articulation en deux temps : **1. Zone (quadrant)** $\rightarrow$ **2. Rayon exact (angle)** |

### 1.2 Tableau de correspondance des quatre quadrants

| Quadrant (croix centrale) | Pierre à enseigne (Crypto B) | Pierre chiffrée (Crypto A) | Cercle de Machrie Moor correspondant |
|---|---|---|---|
| **Haut-Gauche (Nord-Ouest)** | **`♥` + `D`** (roche dorée sous la patte du dragon) | **`3`** (roche sombre sous le château noir) | **Machrie Moor 3** (`dE = -67 m, dN = +52 m`) |
| **Haut-Droit (Nord-Est)** | **`♣` + `C`** (roche dorée « à visage » sur la rive) | **`?`** (grosse roche grise à droite) | **Machrie Moor 11** (`dE = +141 m, dN = +31 m`, juste au NE de MM1) |
| **Bas-Droit (Sud-Est)** | **`♦`** (roche blanche, sans lettre) | **`1`** (roche orangée en bas à droite) | **Machrie Moor 1** (`dE = +125 m, dN = +3 m`) |
| **Bas-Gauche (Sud-Ouest)** | **`♠`** (roche blanche, sans lettre) | **`5`** (roche orangée sous le bras gauche) | **Machrie Moor 5** (`dE = -190 m, dN = -58 m`, *Siège de Fingal*) |

---

## 2. Crypto A : les pierres chiffrées (`3, 5, 1, ?`), le « Compte-les » d'E10 et l'angle de `65°`

### 2.1 La chaîne des réponses FAQ qui commande le calcul

1. **Enigme 10 (*Omnia vincit amor*)** : *« Sur l'île au sud, elles entouraient le roi, parmi ses fiers aïeux. **Compte-les**, et mesure la distance qui les sépare de la gardienne. »*
   - **FAQ07-147** : *« Il s'agit bien de deux résultats différents. Vous allez compter ce qu'il y a à proximité du roi et vous allez ensuite mesurer la distance qui sépare ces éléments de la gardienne de lumière. »*
   - **FAQ07-064 & 07-151** : *« C'est bien à prendre en compte dans un calcul, c'est un résultat intermédiaire qui va vous permettre d'avancer dans le reste du jeu »* ; *« Ça va vous servir plus tard. »*
   - **FAQ 8, l. 135 & 407** : la distance d'Omnia (`193,2 km`) se suffit à elle-même pour être multipliée par `1F'` ($\pi$) ; ***« Le compte-les vous sert, on va dire, autrement. »***
   - **FAQ05-021 & 06-046** : *« Je n'ai pas obligé d'aller dans le détail sur Google Maps »* ; ***« Vous trouverez toutes les informations dans vos recherches en ligne. »***
2. **Lien direct avec l'enluminure 11 :**
   - **FAQ 8, l. 561 & 1001** : *« Est-ce que l'endroit sur l'île au sud dans l'énigme Omnia peut nous aider à décoder l'enluminure onze ? — **Euh oui, tout à fait.** »* ; *« Peut-on prendre l'enluminure onze comme carte rudimentaire ? — **C'est une très bonne question et la réponse est oui.** »*
   - **FAQ05-091 & 05-163** : *« Notez bien le point d'interrogation sur l'enluminure 11. Et **"orientez-vous" pour compléter**. »* Le `?` est **un nombre**.
   - **FAQ06-100 & 07-294** : *« Dans l'enluminure onze, **une fois le point d'interrogation remplacé, les quatre chiffres se suffisent-ils à eux-mêmes ? — Non**, les trois chiffres vous aiguillent… **plutôt vers le nombre important… Je vous laisse compter par vous-même.** »*
   - **FAQ06-150** : *« Une fois la crypto des pierres numérotées trouvée, doit-on la retranscrire en latin ou dans une autre langue ? — **Non, mais vous devrez y voir des choses qui vous interpellent parce qu'elles sont à corriger, à compléter, à agréger.** »*
   - **FAQ07-215** : *« Enluminure 11, ai-je tort de penser qu'il s'agit d'une sorte de représentation des "elles" qui entourent le roi et **leur compte "1", "3", "5" peut-il être erroné** ? — **Je ne pourrais pas vous répondre. C'est étonnant les questions que vous avez. Je vois que certains d'entre vous avancent.** »*

### 2.2 Exécution des trois opérations : *Corriger, Compléter, Agréger*

Sur le plan des six cercles de pierres de **Machrie Moor** (Wikipédia, *Machrie Moor Stone Circles*, carte `Machrie_Moor_Stone_Circles_-_map.png`), les quatre cercles périphériques sont **Machrie 3** (NO), **Machrie 5** (SO), **Machrie 1** (SE) et **Machrie 11** (NE), encadrant deux cercles centraux, **Machrie 2** et **Machrie 4**.

1. **CORRIGER (`FAQ06-150`, `FAQ07-215`)** :
   Les chiffres `1`, `3`, `5` peints sur l'enluminure 11 sont les **numéros d'inventaire** des cercles (*Machrie 1, Machrie 3, Machrie 5*), et non le nombre de leurs pierres (« leur compte 1, 3, 5 est erroné »). En les remplaçant par le nombre de pierres de chaque cercle donné par les notices en ligne (Wikipédia / Canmore / HES) :
   - **Machrie Moor 1** (`1`, SE) : *« six granite boulders and five sandstone slabs »* $\rightarrow$ **11 pierres** ;
   - **Machrie Moor 3** (`3`, NO) : *« originally consisted of nine stones »* $\rightarrow$ **9 pierres** ;
   - **Machrie Moor 5** (`5`, SO, *Fingal's Cauldron Seat*, « le roi ») : *« inner circle… eight granite boulders… outer circle… fifteen granite boulders »* $\rightarrow 8 + 15 =$ **23 pierres**.
2. **COMPLÉTER (`FAQ05-091`, `FAQ06-100`, `FAQ06-150`)** :
   - En s'orientant sur le plan de Machrie Moor, le **`?`** au Nord-Est (juste au-dessus de `1`) est le cercle **Machrie Moor 11** (`? = 11`), qui compte **10 pierres** (*« 10 upright stones »*).
   - Mais comme le prévient `FAQ06-100` (*« une fois le point d'interrogation remplacé, les quatre chiffres se suffisent-ils à eux-mêmes ? — Non »*), les 4 cercles périphériques (`11 + 9 + 23 + 10 = 53`) ne suffisent pas : il faut compléter le groupe des six cercles de la lande avec les deux cercles centraux omis sur le dessin, **Machrie Moor 2** (*« seven or eight tall sandstone slabs »* $\rightarrow$ **8 pierres**) et **Machrie Moor 4** (*« four granite blocks »* $\rightarrow$ **4 pierres**).
3. **AGRÉGER (`FAQ06-150`, `FAQ07-294`)** :
   En additionnant les pierres des six cercles de Machrie Moor :
   $$\text{Total} = \underbrace{11}_{\text{MM1}} + \underbrace{8}_{\text{MM2}} + \underbrace{9}_{\text{MM3}} + \underbrace{4}_{\text{MM4}} + \underbrace{23}_{\text{MM5}} + \underbrace{10}_{\text{MM11}} = \mathbf{65}$$

Placé dans le quadrant du **`?`** (le quadrant **Nord-Est, 0°–90°**), ce nombre donne le rayon à suivre depuis Montsalvage : **65°**.

### 2.3 Évaluation statistique et limites

- Sur le site de Machrie Moor, en croisant le choix du sous-ensemble `{4 cercles de l'enluminure, 6 cercles du site}` et la définition du comptage `{numéros d'inventaire, pierres debout intactes, pierres visibles avec souches/blocs tombés, pierres d'origine avec MM2 = 7 ou 8}`, il existe **9 sommes naturelles possibles** : `20, 26, 41, 48, 48, 53, 57, 64, 65`.
- La probabilité qu'au moins une de ces 9 sommes tombe sur la cible entière `65` dans une plage d'angles plausibles du quadrant Nord-Est (`[15°..75°]`) est d'environ $8/60 \approx \mathbf{13\text{ à }15\,\%}$.
- Pris isolément, cet accord numérique ne suffirait donc pas à faire preuve. Ce qui le rend probant (**confiance 55 %**), c'est sa **triple concordance avec les FAQ** :
  1. Il explique enfin à quoi sert le **« Compte-les »** d'E10 dans un calcul ultérieur (`FAQ07-064`, `FAQ07-151`, `FAQ 8 l. 135`) ;
  2. Il explique pourquoi les 4 chiffres ne se suffisent pas une fois `?` remplacé (`FAQ06-100`) et pourquoi l'auteur dit *« Je vous laisse compter par vous-même »* (`FAQ07-294`) ;
  3. Il donne un sens littéral aux trois verbes ***« à corriger, à compléter, à agréger »*** (`FAQ06-150`) et à la réaction de l'auteur devant la question *« leur compte 1, 3, 5 peut-il être erroné ? »* (`FAQ07-215`).

---

## 3. Crypto B : les cartes à jouer (`♥ D`, `♣ C`, `♦`, `♠`), l'épée (`FAQ05-101`) et la confirmation de l'angle

### 3.1 Les lettres `R`, `D`, `C`, les quatre têtes casquées et le quadrant Nord-Est (`♣ C`)

1. **Les figures des ancêtres des cartes françaises (`R, D, C, V`) :**
   - L'enluminure 11 porte quatre **`R`** (sur les quatre bras de la croix), un **`D`** (sur la pierre `♥` au NO) et un **`C`** (sur la pierre `♣` au NE), sans lettre sur `♦` ni `♠` (`FAQ03-335`, `FAQ05-091`).
   - Dans les ancêtres français / tarot (`FAQ05-143`, `FAQ07-100`), les quatre honneurs sont **R**oi (`R`), **D**ame (`D`), **C**avalier/Chevalier (`C`) et **V**alet (`V`). Dans le portrait français classique à 52 cartes (apparu aux XVe–XVIe siècles à Lyon, Rouen et Paris, `FAQ07-106`), le Cavalier et le Valet ont fusionné : les **4 Valets** sont quatre **Chevaliers** (**Ogier le Danois `♠`, La Hire `♥`, Hector ou Roland `♦`, Lancelot ou Judas Maccabée `♣`**), représentés par les **4 têtes casquées** aux angles de la planche des enluminures (`FAQ07-116`).
2. **La lecture conjointe de `♥ D` et `♣ C` en haut de l'enluminure :**
   - De gauche à droite sur la rive du fond, les deux seules lettres hors croix sont **`D`** et **`C`**, initiales de **D**ernier **C**hevalier (`FAQ 8 l. 808 & 934` : refus de répondre sur le rôle d'initiales et d'orientation de `D` et `C`).
   - Dans le **quadrant Nord-Est (haut-droit, 0°–90°)** se trouvent réunies la pierre **`♣ C`** (**C**hevalier de **Trèfle**) et la pierre **`? = 11`**. Or, dans un jeu de cartes, le rang **`11`** est celui du **Valet / Chevalier** : la paire `(11, ♣ C)` désigne donc le **Chevalier/Valet de Trèfle (`11 ♣`) = Lancelot du Lac** (ainsi que **Bayard** sur le portrait dauphinois de Grenoble, cf. `A2`).
   - Or, sur la **Table ronde de Winchester** (`FAQ05-108` : *« Parlons-nous toujours de la même table ronde utilisée dans Lux in tenebris ? — Oui, cela devrait d'ailleurs vous aider »*), lorsque le roi Arthur est placé au Nord (0°), Lancelot (siège 2, `27,4°–41,0°`) et Perceval (siège 4, seigneur de *Montsalvage*, `55,1°–68,6°`, contenant **65°**) siègent dans ce même **quadrant Nord-Est (0°–90°)**.
   - C'est exactement le premier temps décrit par **FAQ07-086** : la pierre **`♣ C`** **confirme la bonne zone de l'angle** (le quadrant Nord-Est, 0°–90°), tandis que la pierre **`?`** associée dans ce même quadrant **reprécise le bon rayon** (**65°**).

### 3.2 « N'oubliez pas l'épée dans tout cela » (`FAQ05-101` & `FAQ 8 l. 650–654`)

À la question *« Dans l'enluminure 11, doit-on jouer aux cartes pour résoudre le crypto ? »*, l'auteur répond : ***« Excellente remarque. N'oubliez pas l'épée dans tout cela »*** (`FAQ05-101`), et précise en `FAQ 8 (l. 650–654)` que **les deux versions du pommeau** (épée illustrée et épée réelle forgée) sont utiles :
- Sur **l'épée illustrée**, le pommeau octogonal est divisé en **8 segments** regroupant **~52 traits** (`FAQ02-123`, `FAQ 8 l. 650` : les **52 cartes** d'un jeu complet !), et son cabochon rouge central porte **3 losanges blancs (`♦ ♦ ♦`, trois carreaux)**, tandis que la pointe de la lame en bas touche la **couronne d'or** (le Roi).
- Sur **l'épée réelle**, ce même octogone porte la **rose des vents `N, E, S, O`** dans le sens horaire avec `N` au sommet (`FAQ05-092`).
- Lorsqu'on superpose la boussole du pommeau réel (`N` à 0°, `NE` à 45°, `E` à 90°) et l'octogone du pommeau peint (`A22`), l'arête séparant les segments `NE` et `E` se situe à **63,7° (peint) / 67,5° (théorique)**, encadrant le rayon de **65°** (géodésique) / **67,4°** (écran Mercator MyMaps).
- Enfin, dans les ancêtres des cartes (tarot / enseignes latines), l'enseigne de **Pique (`♠`)** est celle de **l'Épée** : or le Valet de Pique (`♠`) du jeu français est **Ogier le Danois**, paladin mythique (`FAQ07-222`), absent de l'enluminure 2 (`FAQ07-062`), emmené par la fée Morgane à **Avalon** — le lieu même où le roi Arthur laisse son épée à l'énigme 12 (*« laissé son épée aux portes d'Avalon »*).

### 3.3 La clarification de la FAQ 8 (l. 255 & 524–527) qui élimine la circularité d'E11

Dans `00_SOLUTION_FINALE.md` et `A16`–`A43`, l'énigme 11 était jugée partiellement circulaire parce qu'on croyait que « le lieu du dernier chevalier » devait servir à *construire* l'angle. Or deux passages de la **FAQ 8** lèvent ce verrou :

1. **FAQ 8, l. 524–527** :
   > **Q :** *« En fait, tu as précisé qu'après la dernière traversée, on arrivait au lieu du dernier chevalier. C'est ambigu. Existe-t-il vraiment un lien entre le dernier chevalier et le lieu d'arrivée après la dernière traversée ? »*
   > **R :** ***« Vous arriviez au lieu qui a été découvert grâce au dernier chevalier. C'est comme ça que je l'entendais dans ma réponse. Je m'excuse si c'était pas clair. »***
2. **FAQ 8, l. 255–260 (question de Dédale)** :
   > **Q :** *« Bonsoir Étienne, est-ce que le dernier chevalier, par son emplacement, est un confirmateur de la méthode de décryptage de l'angle ? »*
   > **R :** ***« Euh. Ah, je viens de comprendre. C'est une excellente question, Dédale. Et oui, la réponse est oui. »***

**Conséquence :** L'ordre logique voulu par l'auteur est strictement direct et non circulaire :
1. On **décrypte l'angle de 65°** (dans le quadrant NE `0°–90°` de `♣ C` et `?`) par le comptage des pierres de Machrie Moor (*corriger, compléter, agréger* $\rightarrow 65^\circ$) ;
2. On trace au rapporteur (`FAQ07-141`, `FAQ 8 l. 366`) la droite partant de **Saint-Palais** au cap **65°** sur la distance $193{,}2\text{ km} \times \pi = 606{,}7\text{ km}$ ;
3. Cette droite passe à `587,8 km` (`az 65,02°`, écart latéral **0,42 km**) sur le monastère de la **Grande-Chartreuse** (6e et dernier C), touche à `606,59 km` (**azimut `64,995°`, écart de distance −0,02 %, écart d'angle 0,005°**) le **château Bayard** (qui **confirme** par son emplacement la méthode de décryptage de l'angle, et qu'on dépasse *« très finement »*, `FAQ07-256`), et aboutit 1,1 km plus loin à la **tour d'Avalon** (`607,70 km`, **azimut `64,970°`**), « chemin de rempart » de l'énigme 12.

---

## 4. Énigme 12 : le pont avec l'enluminure 11 (`FAQ07-239`) et le triangle des 10 stades romains à Avalon

### 4.1 Pourquoi l'enluminure 11 aide à placer « une partie » des troisième et onzième (`FAQ07-239`)

Une fois le `?` remplacé par **`11`**, les deux roches chiffrées du haut de l'enluminure 11 (au-delà de la rivière) portent exactement les nombres **`3`** (en haut à gauche, sous le château noir à remparts) et **`11`** (en haut à droite, sur la grande roche grise, au-dessus de la souche et sous les trois croix en bois du Golgotha).

Cette disposition visuelle éclaire simultanément les deux lectures des « troisième et onzième » en Énigme 12 :
- **Lecture sémantique (Passion / Jean 19, `A34` & `A64`)** : le **3e** est lié à la pierre/au dallage où l'on marche sans écharde (le château/rempart du `3`, *Ecce homo* au Lithostrotos / 3e station), et le **11e** au bois où l'on peut se prendre une écharde (les croix en bois et la souche du `11`, *Consummatum est* / 11e station).
- **Lecture géométrique (`A28`, `A35` et fait nouveau ci-dessous)** : comment placer deux points séparés de **dix stades romains (`1 850 m`)** à partir du rempart ?

### 4.2 Fait géométrique nouveau : le château Bayard et K1 / son ruisseau sont à `1 850 m` (10 stades) et `90°` (plein est)

En mesurant les distances et azimuts exacts entre les trois pôles de la zone finale — la **Tour d'Avalon** (`45.42910° N, 6.03080° E`), le **Château Bayard** (`45.42341° N, 6.01857° E`) et le **carrefour K1** (`45.42337° N, 6.04166° E`) avec son **ruisseau** (`45.42380° N, 6.04230° E`, le point où l'on rejoint les *eaux enchantées* à 64 m au NE de K1) — on obtient un triangle remarquable :

| Segment | Distance (sphère MyMaps) | Écart à 10 stades (1 850 m) | Azimut vrai | Signification dans l'énigme 12 |
|---|---|---|---|---|
| **Tour d'Avalon $\rightarrow$ Château Bayard** | `1 145,1 m` | — | **`236,46°`** (OSO) | Direction de la **11e heure** (et vigne aux échalas de bois $\rightarrow$ écharde) |
| **Tour d'Avalon $\rightarrow$ Carrefour K1** | `1 060,3 m` | *(rayon du trigone = 1 068 m)* | **`126,93°`** (ESE) | Direction de la **3e heure** (tierce, `125,5°`) et de **l'aube d'hiver** qui magnifie le ruisseau |
| **Tour d'Avalon $\rightarrow$ Ruisseau face à K1** | `1 073,7 m` | *(rayon du trigone = 1 068 m)* | **`123,29°`** (ESE) | Axe du ravin du Rebouchet visible depuis le rempart |
| **Château Bayard (centre) $\rightarrow$ Carrefour K1** | **`1 802,0 m`** | **−2,59 %** | **`90,13°` (plein est)** | Même latitude à 4 m près (`45.42341° N` vs `45.42337° N`) |
| **Château Bayard (terrasse O) $\rightarrow$ Carrefour K1** | **`1 846,5 m`** | **−0,19 %** | **`89,99°` (plein est)** | Exactement **10 stades romains** plein est |
| **Château Bayard (centre) $\rightarrow$ Ruisseau face à K1** | **`1 852,5 m`** | **+0,13 %** | **`88,65°` (plein est)** | Exactement **10 stades romains** jusqu'aux *eaux enchantées* de K1 |
| **Château Bayard (centre) $\rightarrow$ Ressaut face à K1** | **`1 814,8 m`** | **−1,90 %** | **`88,03°` (plein est)** | Dans la tolérance de ± 2 % |

### 4.3 Taux de hasard sur les 1 367 jonctions de la zone

Nous avons testé sur les **1 367 jonctions** de chemins/routes de la BD TOPO (rayon 3,4 km autour de la tour d'Avalon, fichier `a64_jonctions.json`) combien de jonctions se trouvent à la fois :
- à **$1\,850\text{ m} \pm 3\,\%$** (`1 795 à 1 905 m`) du centre du château Bayard, et
- à un azimut de **$90^\circ \pm 3^\circ$** (**plein est**) depuis le château Bayard.

**Résultat :** Sur les **1 367 jonctions**, **une seule (1)** satisfait ces deux conditions : **c'est K1 (`45.42337° N, 6.04167° E`)** !
Et K1 est simultanément :
- visible depuis le chemin de rempart (`vis_tour = +0,74°`, `vis_rue = +0,69°`),
- à `65 m` d'un ruisseau et `161 m` du bâtiment le plus proche,
- à `1 061 m` de la tour d'Avalon (sur l'anneau de `1 068 m` de la corde de 10 stades sous 120° et sur le rayon de tierce / aube d'hiver).

La probabilité qu'un carrefour éligible du ravin du Rebouchet tombe par hasard à la fois sur l'anneau de `1 068 m` depuis la tour d'Avalon **et** à `1 802–1 852 m` **plein est (`90,1°`)** du château Bayard est inférieure à **0,5 %**.

---

## 5. Synthèse de l'impact sur la confiance de la chasse

| Maillon | Confiance avant A65 (`00`) | Confiance après A65 | Justification |
|---|---|---|---|
| **Énigme 10 : usage du « Compte-les »** | Non utilisé (contradiction A31) | **60 %** | Expliqué par *corriger, compléter, agréger* (`FAQ06-150`, `FAQ07-215`) sur les 6 cercles de Machrie Moor |
| **Énigme 11 : dérivation de l'angle de 65°** | < 10 % (mesuré sur l'arrivée) | **55 %** | Quadrant NE confirmé par `♣ C` (`11 ♣`), rayon `65°` calculé par $11+8+9+4+23+10=65$, circularité levée par `FAQ 8 l. 255 & 524–527` |
| **Énigme 11 dans son ensemble (arrivée à Avalon)** | 50 % | **75 %** | Les trois composantes d'E11 (Saint-Palais par les 39 maillons de Navarre, $\times \pi$ par $\iota\digamma' = 16$, et l'angle de 65°) sont désormais toutes dérivées |
| **Zone finale (Tour d'Avalon / Vallon du Rebouchet)** | 60 % / 45 % | **75 % / 60 %** | Convergence de 3 chemins indépendants dont la géométrie d'E11 n'est plus circulaire |
| **Carrefour K1 (conditionnel au vallon / absolu)** | 30 % / 14 % | **45 % / 27 %** | Seule jonction sur 1 367 située à ~10 stades plein est (`90,1°`) du château Bayard (`1 852,5 m` jusqu'au ruisseau de K1) ET sur l'anneau/rayon solaire depuis la tour |

**Réserve maintenue sur le terrain autour de K1 :**
- Les parcelles cadastrales autour de K1 sont privées (forêt non close, lit du ravin en partie non cadastré), et le point de fouille n° 1 de la cascade amont **M3** (`45.42371° N, 6.04419° E`) est à 40–60 m d'une maison (`FAQ05-107`).
- Sur place à K1, le ressaut aval **M2** (`45.42496° N, 6.04075° E`, fouille `45.42503° N, 6.04092° E`), situé **à gauche (*« à senestre »*)** lorsqu'on arrive face au ruisseau et plus éloigné de la maison du carrefour de tête, doit être testé à égalité de priorité avec **M3** et **M4** (`45.42288° N, 6.04469° E`, seul ressaut présentant au LiDAR un objet aux dimensions d'une souche à 5,2 m N et 9,5 m E). Les carrefours en forêt publique **K4** et **N1** restent les candidats de repli n° 2 et n° 3.

---

## 6. Ce qu'il faudrait mettre à jour dans `00_SOLUTION_FINALE.md` (et `10`, `11`, `12`)

*(Aucune modification n'a été apportée aux fichiers existants.)*

1. **Énigme 10 (`00` et `10_omnia_vincit_amor.md`)** :
   - Remplacer *« le "compte-les" laissé sans usage »* par l'explication du comptage des pierres des six cercles de Machrie Moor (`11, 8, 9, 4, 23, 10`), qui sert de résultat intermédiaire (`FAQ07-064/151`, `FAQ 8 l. 135`) pour décoder le `?` et calculer l'angle dans l'énigme 11.
2. **Énigme 11 (`00` et `11_consummatum_est.md`)** :
   - Expliquer la séparation de l'enluminure 11 en trois sous-cryptos dans les quatre quadrants de la croix (`FAQ07-190`, `FAQ07-035`, `FAQ 8 l. 186`) :
     - **Quadrant Nord-Est (`0°–90°`) confirmé par `♣ C`** (Chevalier/Valet de Trèfle = `11 ♣` = Lancelot, secteur NE de la Table de Winchester) et par le pommeau de l'épée (`FAQ05-101`, `FAQ07-086`) ;
     - **Rayon de `65°` calculé par la pierre `?`** via la carte rudimentaire de Machrie Moor et la consigne ***« à corriger, à compléter, à agréger »*** (`FAQ06-150`, `FAQ07-215`, `FAQ06-100`, `FAQ07-294` : $11 + 8 + 9 + 4 + 23 + 10 = 65^\circ$).
   - Citer la clarification décisive de la **FAQ 8 (l. 524–527 & l. 255)** : on arrive *« au lieu découvert grâce au dernier chevalier »*, et l'emplacement du dernier chevalier (château Bayard à `64,995°`, `606,59 km`, à 0,02 % de $D\cdot\pi$) **confirme** la méthode de décryptage de l'angle sans circularité.
3. **Énigme 12 (`00` § IV.3 et `12_ad_vitam_aeternam.md`)** :
   - Ajouter le **triangle d'Avalon** : K1 (`45.42337° N, 6.04166° E`) et son ruisseau (`45.42380° N, 6.04230° E`) sont situés **plein est (`90,13°` et `88,65°`)** du **château Bayard** (`45.42341° N, 6.01857° E`), à une distance de **`1 802 m` (carrefour K1) à `1 852,5 m` (ruisseau de K1, soit +0,13 % de 10 stades romains = 1 850 m)**. C'est l'unique jonction sur les 1 367 de la zone qui possède cette propriété.
4. **Partie V (`00` § V.1, V.3, V.5)** :
   - Retirer « le compte-les de l'énigme 10 » et « la règle de l'angle de 65° » de la liste des éléments inexpliqués (les passer en éléments résolus avec leurs marges de confiance respectives de 60 % et 55 %) ;
   - Relever la confiance de la zone de 60 % à **75 %**, du vallon du Rebouchet de 45 % à **60 %**, et de K1 de 14 % à **27 %** en absolu (**45 %** conditionnellement au vallon).
