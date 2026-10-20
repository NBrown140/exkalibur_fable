# A66 — Révision de l'énigme 12 à partir des indices primaires : le ciel et les deux plans d'eau de l'enluminure 9, et le parcours de la Tour d'Avalon à la fouille

Établi le 20 octobre 2026. Ce rapport reprend à zéro la logique du passage de la **Tour d'Avalon** au **point de fouille** (énigme 12, *Ad vitam aeternam*) en repartant directement des indices primaires — le texte calligraphié, l'enluminure 9 à haute définition, l'enluminure 11 et l'intégralité des réponses de l'auteur dans les FAQ 1 à 8 — sans s'appuyer sur les hypothèses fragiles des rapports antérieurs (`A24`, `A28`, `A35`, `A50`, `A61`).

**Sources lues** (aucun fichier existant modifié) : `00_SOLUTION_FINALE.md`, `12_ad_vitam_aeternam.md`, transcriptions intégrales `faq_1_a_7_transcription.txt` et `faq8_guuigs.txt`, photos haute définition `Photos/enluminure_09_r5_gauche_source_graal_arc_en_ciel.jpg`, `Photos/00_parchemin_enluminures_vue_ensemble.jpg`, `Photos/enluminure_11_zoom_00_vue_complete.jpg`, recadrage `solutions/travail/crops_A7/glyph.png`, et données IGN (BD TOPO, LiDAR HD `A11`, cadastre Etalab `A10`).

**Script et figures** :
- `solutions/travail/scripts/a66_enluminure9_et_parcours_final.py`
- `solutions/travail/A66_enluminure9_ciel_etang_et_cibles_K1.png` (vue d'ensemble : ciel annoté sans masquer les symboles, tour et plans d'eau de l'enluminure 9, et carte de la Tour d'Avalon à `K1` et aux deux seules fouilles retenues `M2` et `M4`)
- `solutions/travail/A66_comparaison_symboles_ciel.png` (zooms haute résolution des 7 éléments du ciel, localisation exacte du croissant de lune dans l'arbre, comparaison du glyphe sous le loup avec les symboles astrologiques de référence, et table explicative complète)

---

## 0. Résultats en bref : trois erreurs corrigées dans le passage de la Tour à la fouille

1. **Première correction — Le ciel de l'enluminure 9 (+ l'Arbre d'or) : une semaine complète de 7 jours consécutifs sans trou (Mardi $\rightarrow$ Lundi) et les 6 étapes du parcours final (confiance 65 %, contre 35 % en A28).**
   - Les rapports `A24` et `A28` lisaient le glyphe sous le loup comme `☿` (Mercure = mercredi), ce qui laissait un trou inexplicable le jeudi, n'utilisait ni **le loup**, ni **l'âne**, ni **l'ancre**, ni **l'étoile**, ni **l'arc-en-ciel**, et violait deux réponses explicites de la FAQ 8 : *« Le loup aurait-il pu être remplacé par un autre animal sauvage ? — **Non, c'était important que ce soit un loup** »* et *« À la fin, vous devez identifier à chaque fois quand il y a une paire, **une seule chose** »*.
   - Sur le recadrage haute définition (`crops_A7/glyph.png`), le signe sous le loup n'a pas les cornes supérieures de Mercure (`☿`) : il forme une pointe en `V` à gauche suivie d'une boucle à droite et d'une croix en bas (`♏` Scorpion, domicile nocturne de **Mars**, ou monogramme martial), placé dans la bande de marge gauche juste au-dessus du **soldat romain en manteau rouge** (**Mars**, dieu de la guerre sans ailes, `FAQ04-070`, pendant du **Mercure** ailé peint juste au-dessus en enluminure 7). Or **le Loup est l'animal sacré de Mars**. La paire `(Loup + glyphe)` identifie donc **Mars = Mardi**.
   - En incluant **l'Arbre aux pommes d'or** qu'il faut *traverser* entre le 5e et le 6e symbole (`FAQ06-226`), la frise céleste aligne de gauche à droite **7 éléments consécutifs**, qui donnent **les 7 jours de la semaine (et les 7 astres/planètes) sans aucun trou** ET **les étapes successives de l'énigme 12** :
     1. **`Loup + ♏/♂`** = **Mars $\rightarrow$ Mardi** $\leftrightarrow$ *1re étape : la dernière veille au chemin de rempart* (entre chien et loup) ;
     2. **`Étoile`** = **Mercure $\rightarrow$ Mercredi** $\leftrightarrow$ *2e étape : l'apparition au matin / la clairière* (carrefour de chemins en étoile) ;
     3. **`Arc-en-ciel`** = **Jupiter $\rightarrow$ Jeudi** $\leftrightarrow$ *3e étape : le ruisseau magnifié par l'astre* (*les eaux enchantées*, eau + lumière) ;
     4. **`Émeraude + Âne`** = **Vénus (sinople) $\rightarrow$ Vendredi** $\leftrightarrow$ *4e étape : la grande roche* (roche mouillée/moussue en dos d'âne) ;
     5. **`Diamant + Ancre noire`** = **Saturne (sable) $\rightarrow$ Samedi** $\leftrightarrow$ *5e et **avant-dernière étape (`FAQ06-181`) : la souche-majesté*** (où l'on s'ancre après 10 pas N et 10 pas E) ;
     6. **`[Traverser l'Arbre d'or]` (`FAQ06-226`)** = **Soleil (or) $\rightarrow$ Dimanche** (**dernier jour** de la semaine civile = **premier jour** de la semaine chrétienne, `FAQ07-107`) $\leftrightarrow$ *passer de l'autre côté de la souche (`FAQ03-027`) et suivre à la boussole **le jour dernier** (Soleil levant d'équinoxe = **plein est, 90°**)* ;
     7. **`Croissant de lune`** = **Lune (argent) $\rightarrow$ Lundi** $\leftrightarrow$ *6e et dernière étape : le point de fouille* (au bout des 8 derniers pas).

2. **Deuxième correction — La piste de l'étang aux deux poissons et du lac aux deux cygnes (`FAQ03-308`, `FAQ07-052`, `FAQ07-196`, `FAQ 8 l. 356` : confiance relevée de 20 % à 70 %).**
   - Le rapport `A61` avait conclu à un échec parce qu'il comparait la seule vasque ronde du premier plan (allongement `1,57`) au polygone très allongé de l'étang d'Avalon (`3,73`).
   - En réalité, l'enluminure 9 peint **deux plans d'eau distincts** en comprimant la perspective (`FAQ07-052` : *« la fontaine avec deux poissons et deux cygnes… il ne s'agit pas d'une représentation avec un positionnement parfait »*) :
     - **Au second plan, au pied même de la butte portant la tour carrée et son rempart (`la Tour d'Avalon`)**, un **grand plan d'eau très allongé (allongement `3,05` en perspective)** où nagent deux cygnes : c'est **l'Étang d'Avalon (`Le Vivier`, allongement `3,73`, à 170 m au SE de la tour)**. L'identifier sur une carte rapproche grandement de la résolution (il signe la zone d'Avalon), tout en restant à ~1 km du coffre (`FAQ03-308` : *« non, vous n'êtes pas proche du pile-poil »*) ;
     - **Au premier plan, au pied de la grande roche fendue** d'où tombe le ruisseau, le **bassin aux deux poissons** devant lequel rayonne la coupe du Graal. Conformément à la `FAQ 8` (*« Je ne pourrais pas dire si c'est à l'origine d'un décryptage ou à la confirmation d'un décryptage, mais cet étang est très important pour cette énigme »*), il cumule les deux fonctions :
       1. **Confirmateur toponymique et cartographique** : un bassin à poissons vivants est **un vivier**, nom historique (1261) et cadastral de l'étang d'Avalon, situé au lieu-dit **« Le Chêne, la Roche et le Vivier »** (parcelle communale `B 1969`, qui réunit dans un seul nom l'arbre/souche, la grande roche et le bassin aux poissons !) — et le contour du bassin peint épouse à `IoU = 0,86` celui de la commune de **Saint-Maximin** ;
       2. **Origine d'un décryptage** : les **deux poissons** sont le signe des **Poissons (`♓`, 12e énigme)**, dont le dernier jour (premier jour du Bélier, `FAQ07-107`) est **l'équinoxe de printemps**, qui fixe sans lever la tête (`FAQ 8`) le cap **plein est (`90°`)** des huit derniers pas.

3. **Troisième correction — Du chemin de rempart à la clairière `K1`, puis au point de fouille (`M2` et `M4` reclassés devant `M3`).**
   - **De la Tour à la clairière `K1` :** Les rapports `A35` et `A50` fondaient la recherche de la clairière sur un azimut solaire précis (`125,5°` ou `132,5°`), alors que l'auteur a explicitement écarté cette approche dans **`FAQ07-132`** (*« je ne parlerai pas de direction en tant que telle »*) et **`FAQ07-180`** (*« Ne soyez pas obnubilé par la direction de l'astre glorieux… Ce qui compte, c'est de vraiment identifier les troisième et onzième et de voir ce que vous en faites avec la distance, le point de départ qui vous est donné »*).
   - En suivant les FAQ :
     1. Sur l'**enluminure 11** (`FAQ07-239` : *« aide à placer une partie des troisième et onzième »*), la droite qui part de la pierre **`3`** (sous le château à remparts, en haut à gauche) vers **le centre de la croisée des chemins** (avant d'atteindre la pierre **`? = 11`** sur la grande roche grise au-dessus de la souche) a un azimut image (nord en haut) de **`128,73°`** — exactement l'azimut réel du ravin du Rebouchet et de **`K1`** depuis le rempart (`126,9°` depuis la tour, `131,0°` depuis la Rue du Rempart, moyenne **`128,9°`**) ;
     2. Sur la carte de la zone (`A65`), **`K1` (`45.42337° N, 6.04166° E`) est l'unique jonction sur 1 367** située à **10 stades romains (`1 802 m` au carrefour, `1 846,5 m` depuis la terrasse ouest, `1 852,5 m` soit +0,13 % jusqu'au ruisseau face à K1) plein est (`88,7°–90,1°`)** du **château Bayard**, tout en étant sur l'anneau de `1 068 m` (corde de 1 850 m sous 120° depuis la tour) ;
     3. Surtout, **`FAQ07-078`** demande d'envoyer ***« des captures d'écran vues du ciel de la clairière que vous pouvez identifier »*** (`FAQ03-274` : *« restée une clairière de nos jours »*). Or `K2`, `K4` et `N1` sont sous une futaie fermée continue sans aucune trouée visible du ciel, tandis que **`K1` est au cœur d'une large clairière permanente (la tranchée déboisée de la ligne haute tension)** immédiatement identifiable sur les vues aériennes Google Maps et IGN !
   - **De `K1` au point de fouille (reclassement de `M2` et `M4` devant `M3`) :**
     - L'ancien point de fouille n° 1 (**cascade amont `M3`**, `45.42371° N, 6.04419° E`) est à seulement **`51,0 m` d'une maison habitée** (`45.42402° N, 6.04375° E`), en contradiction avec **`FAQ05-107`** (*« éloigné de tout bâtiment, qu'il soit public ou privé »*), et se trouve **à droite** (amont) quand on arrive face au ruisseau depuis `K1`, et non *« à senestre »*.
     - Deux cibles du même ravin de `K1` respectent `FAQ05-107` et passent en tête à égalité de priorité :
       - **Cible n° 1A (`K1-M2`, aval « à senestre », `45.42503° N, 6.04092° E`)** : en arrivant de `K1` face au ruisseau, la gauche (*« à senestre »*) est l'aval, où le ressaut `M2` (`45.42496° N, 6.04075° E`, chute franche de **3,8 m**, `A11`) barre le lit à 150 m, à **`133,5 m`** du bâtiment le plus proche ;
       - **Cible n° 1B (`K1-M4`, amont + souche LiDAR, `45.42295° N, 6.04486° E`)** : à 99 m en amont de `M3` (si *« à senestre »* désigne le ravin situé à gauche du chemin montant de la tour), le ressaut `M4` (`45.42288° N, 6.04469° E`, chute de **2,8 m**) est à **`150,3 m`** du bâtiment le plus proche et est **le seul ressaut de toute l'étude LiDAR (`A11`) qui possède, à `5,2 m N` et `9,5 m E`, un objet solide compact de `1,4 m` de haut sur `1,0 m` de large ayant exactement les dimensions d'une souche-majesté** !
     - La distance entre `M3` et `M4` étant de **`99,4 m`** (et entre `M1` et `M2` de **`137,7 m`**), cela explique pourquoi les trois équipes de tête qui ont trouvé le ravin de `K1` mais se sont arrêtées sur `M3` ou `M1` se trouvaient en juin 2026 ***« à moins de 150 m du coffre »*** sans avoir le bon pile-poil (`FAQ 8 l. 20 & 888`).

![Ciel et plans d'eau de l'enluminure 9, et cibles autour de K1](A66_enluminure9_ciel_etang_et_cibles_K1.png)

---

## 1. Le ciel de l'enluminure 9 et le soldat romain : décodage complet

### 1.1 Toutes les contraintes FAQ sur le ciel et le soldat de l'enluminure 9

| Réf. FAQ | Question / Réponse de l'auteur | Portée |
|---|---|---|
| **FAQ05-019 ; FAQ 8 l. 975** | Lecture de gauche à droite ; décodage individuel dans l'ordre qu'on veut | Séquence ordonnée de gauche à droite |
| **FAQ05-097 ; 06-028 ; 06-258** | Il y a un 6e symbole à droite du tronc de l'arbre : **un croissant de lune** | 6 symboles + l'arbre traversé = 7 éléments |
| **FAQ06-181 ; 06-226** | **L'ancre est l'avant-dernière étape** ; pour passer de l'ancre au dernier symbole, **« il faut traverser l'arbre »** | L'arbre fait partie intégrante du parcours entre le 5e et le 6e symbole |
| **FAQ07-143 ; FAQ 8 l. 155** | Les signes en paire verticale se décodent **ensemble** et identifient à chaque fois **« une seule chose »** | Interdit de jeter le loup, l'âne ou l'ancre |
| **FAQ 8 l. 835** | *« Le loup aurait-il pu être remplacé par un autre animal sauvage ? »* $\rightarrow$ **« Non. C'était important que ce soit un loup. »** | Le loup porte l'identité du 1er élément (Mars = mardi) |
| **FAQ 8 l. 540 & 840** | Les **astres des autres enluminures** aident à comprendre les symboles ; **un seul élément** permet d'en comprendre la majorité | Système planètes / pierres / émaux / jours |
| **FAQ07-251** | *« Font-ils référence à des éléments qui seraient manquants dans l'ensemble des enluminures ? »* $\rightarrow$ **« C'est une bonne question, je ne peux pas y répondre. »** | Les autres enluminures montrent Soleil, Lune, Mars, Mercure, Jupiter ; il y manquait Vénus et Saturne |
| **FAQ06-059 ; 06-138** | Pas un rébus phonétique ; **code universel**, identique dans toutes les langues | Indépendant du français ou de l'anglais |
| **FAQ06-067 ; 06-184 ; 07-134 ; 07-198** | À interpréter une fois la zone finale trouvée ; identifie **un élément crucial** ; **déclic en fin de jeu** ; une voie de passage parmi d'autres | Confirme la mécanique finale (souche $\rightarrow$ traverser l'arbre $\rightarrow$ jour dernier $\rightarrow$ 8 pas) |
| **FAQ04-070 ; 04-175 ; FAQ 8 l. 445** | Le soldat romain n'aurait **pas** pu avoir des ailes ; il est mieux de l'identifier ; pas de lien direct avec le ciel | Soldat romain sans ailes = **Mars** (ou **saint Martin** devant l'arbre abattu), par opposition au **Mercure** ailé de l'enluminure 7 |

### 1.2 Pourquoi la paire 1 (`Loup + glyphe`) est Mars = Mardi, et le soldat romain Mars / saint Martin

Sur la planche complète des enluminures (`00_parchemin_enluminures_vue_ensemble.jpg`) :
- Onze des douze enluminures ont une colonne de marge délimitée par une barre verticale dorée. Dans dix d'entre elles figure un personnage biblique tenant un livre (les apôtres/évangélistes, dont *« deux manquaient à l'appel »*, E8 : rien en enluminure 3, et pas d'apôtre à livre en enluminure 9).
- Dans l'**enluminure 7** (juste au-dessus de l'enluminure 9), à côté de l'ange aux ailes vertes, se tient **Mercure**, vêtu d'une tunique dorée et d'un manteau rouge, coiffé d'un **casque ailé** et tenant **2 maillons d'or**.
- Dans l'**enluminure 9**, devant la barre dorée de la marge gauche, se tient un personnage en cuirasse dorée et manteau rouge (*paludamentum*), coiffé d'un **casque romain à cimier rouge sans ailes** (`FAQ04-070`) et tenant lui aussi **2 maillons d'or** :
  - Sur le plan mythologique et planétaire, c'est **Mars**, dieu romain de la guerre, dont l'animal sacré est **le Loup** (*Lupus Martius*), peint juste au-dessus de son casque dans la colonne de marge, accompagné du glyphe `♏` (Scorpion, domicile nocturne de Mars, qui numérote aussi l'énigme 8) ;
  - Sur le plan chrétien et hagiographique (`FAQ04-175`), un soldat romain au manteau rouge qui étend la main vers un **tronc d'arbre abattu** (`enl9_left_fg.png`) évoque **saint Martin**, officier romain dont le miracle le plus célèbre après celui du manteau est celui du **pin sacré abattu** (Sulpice Sévère, *Vita Sancti Martini*, XIII), qui désigne du doigt le tronc coupé au sol — c'est-à-dire **la souche-majesté** !

### 1.3 Explication détaillée de chacun des 7 éléments célestes : comment fonctionnent la table médiévale (Couleur / Pierre / Astre / Jour) et l'itinéraire final

![Zooms et comparaison des symboles du ciel de l'enluminure 9](A66_comparaison_symboles_ciel.png)

Pour comprendre pourquoi **« Émeraude + Âne = Vendredi »** ou **« Diamant + Ancre = Samedi »**, il faut partir de deux réponses de l'auteur :
1. **FAQ02-088** : *« Les couleurs ont une signification communément admise… dans les codes secrets que j'ai pu utiliser depuis le Moyen Âge. »*
2. **FAQ 8 (l. 540 & 840)** : *« Un seul élément me permet de comprendre la majorité des signes du ciel de l'enluminure neuf — **vous êtes plutôt sur la bonne piste** »* ; *« Les différents **astres** présents dans les enluminures peuvent-ils nous aider à comprendre les symboles dans le ciel de l'enluminure neuf ? — **Oui, tout à fait.** »*

Cet « élément unique » est la **table de correspondance héraldique médiévale** (codifiée au XVe siècle par le héraut Sicile dans *Le Blason des couleurs en armes, livrées et devises*, et reprise dans toute l'héraldique européenne), qui associe à chacune des **7 couleurs (émaux)** du blason **une pierre précieuse**, **un astre (planète)** et **un jour de la semaine** (chaque jour de la semaine portant le nom latin de sa planète) :

| Couleur (émail) | Pierre précieuse | Astre (planète) | Jour de la semaine (étymologie latine) |
|---|---|---|---|
| **Or** (jaune) | **Topaze** | **Soleil** (`☉`) | **Dimanche** (*dies Solis* / *Sun-day*) |
| **Argent** (blanc) | **Perle** | **Lune** (`☾`) | **Lundi** (*Lunae dies* = jour de la Lune) |
| **Gueules** (rouge) | **Rubis** | **Mars** (`♂`) | **Mardi** (*Martis dies* = jour de Mars) |
| **Pourpre** (violet) | **Améthyste** | **Mercure** (`☿`) | **Mercredi** (*Mercurii dies* = jour de Mercure) |
| **Azur** (bleu) | **Saphir** | **Jupiter** (`♃`) | **Jeudi** (*Jovis dies* = jour de Jupiter) |
| **Sinople** (vert) | **Émeraude** | **Vénus** (`♀`) | **Vendredi** (*Veneris dies* = jour de Vénus) |
| **Sable** (noir) | **Diamant** | **Saturne** (`♄`) | **Samedi** (*Saturni dies* / *Satur-day* = jour de Saturne) |

Voici alors, **élément par élément de gauche à droite** (Figure 2 ci-dessus), comment chaque dessin du ciel de l'enluminure 9 se lit à la fois dans ce système cosmique/calendaire et comme étape sur le terrain de l'énigme 12 :

1. **Élément 1 — `Loup + glyphe blanc` (dans la marge gauche, au-dessus du soldat romain en rouge) :**
   - *Comparaison visuelle du glyphe (Figure 2, en bas à gauche)* : contrairement à ce qu'affirmaient `A24`/`A28` (`☿` Mercure, qui a deux cornes posées symétriquement *sur* le cercle) ou `guuigs` (`♀` Vénus, qui n'a qu'un cercle et une croix dessous), le tracé peint comporte **une branche en `V` à gauche**, suivie d'une **boucle en haut à droite** et d'une **tige barrée d'une croix en bas**. C'est le tracé manuscrit classique de **`♏` (Scorpion)** ou **`♑` (Capricorne)**.
   - *Pourquoi cela donne **Mars = Mardi*** : dans la mythologie romaine, **le Loup** (*Lupus Martius*) est l'animal sacré du dieu **Mars** (ce qui explique pourquoi l'auteur affirme en `FAQ 8` : *« Le loup aurait-il pu être remplacé par un autre animal sauvage ? — **Non, c'était important que ce soit un loup** »*), et le **Scorpion (`♏`)** est le domicile astrologique nocturne de **Mars** (en plus d'être le signe de l'énigme 8). Or le jour de Mars (*Martis dies*) est **Mardi**.
   - *Étape sur le terrain (Énigme 12)* : **1re étape — la dernière veille au chemin de rempart** (la garde militaire de nuit, « entre chien et loup »).

2. **Élément 2 — `Étoile blanche à 5 branches` :**
   - *Dans la série des jours* : après Mardi vient **Mercredi** (*Mercurii dies*, jour de **Mercure**, la planète-étoile du matin qui précède le lever du soleil).
   - *Étape sur le terrain (Énigme 12)* : **2e étape — l'apparition au matin de la clairière à la jonction des chemins** (en foresterie et sur une carte, un carrefour où convergent plusieurs sentiers s'appelle une « étoile »).

3. **Élément 3 — `Arc-en-ciel` :**
   - *Dans la série des jours* : après Mercredi vient **Jeudi** (*Jovis dies*, jour de **Jupiter**, dieu du ciel, de la pluie et des météores, dont la messagère est Iris, l'arc-en-ciel).
   - *Étape sur le terrain (Énigme 12)* : **3e étape — le ruisseau magnifié par l'astre glorieux (*les eaux enchantées*)** (l'arc-en-ciel naît de la rencontre du rayon de soleil matinal et de l'eau de la cascade).

4. **Élément 4 — `Émeraude (verte) + Tête d'âne` :**
   - *Pourquoi « Émeraude = Vendredi »* : dans la table héraldique ci-dessus, **l'Émeraude** (pierre verte = émail *sinople*) est la pierre précieuse de la planète **Vénus**, et le jour de Vénus (*Veneris dies*) est **Vendredi** !
   - *Pourquoi l'émeraude est-elle couplée à un **Âne** (`FAQ03-022`, `FAQ07-143`)* :
     - Dans le calendrier chrétien de la Semaine sainte (qui structure les titres de la chasse : *Ecce homo*, *Ultima cena*, *Consummatum est*, *Noli me tangere*), **l'âne** est la monture du Christ entrant à Jérusalem pour sa Passion, dont le sommet est le **Vendredi saint** (le « jour de honte » de l'énigme 9, `A32`) ;
     - Sur le terrain (Énigme 12), c'est la **4e étape — la grande roche** : une grosse roche moussue/mouillée (*émeraude*, `FAQ 8` : *« la grande roche est mouillée »*) en **dos d'âne** qui barre le lit du ruisseau.

5. **Élément 5 — `Diamant + Ancre noire` :**
   - *Pourquoi « Diamant + Ancre noire = Samedi »* : dans la table héraldique ci-dessus, **le Diamant** est la pierre précieuse de l'émail **Sable (noir)** et de la planète **Saturne** (la plus lente et la plus lourde des planètes, associée au plomb et à l'arrêt). C'est pour cette raison précise que **l'ancre sous le diamant est peinte en noir** ! Or le jour de Saturne (*Saturni dies* / *Saturday*) est **Samedi**, jour du Sabbat où l'on s'arrête et « jette l'ancre ».
   - *Étape sur le terrain (Énigme 12)* : comme le confirme explicitement **`FAQ06-181`** (*« L'ancre sur l'illustration neuf est-elle la toute fin du chemin ou est-ce l'avant-dernière étape ? — **Non, c'est l'avant-dernière étape** »*), c'est la **5e et avant-dernière étape — la souche-majesté** (atteinte après 10 pas au nord et 10 pas à l'est depuis la grande roche : le diamant évoque aussi la couronne / *majesté* et la souche ancrée en terre).

6. **Élément 6 (charnière) — `[Traverser l'Arbre aux pommes d'or]` (`FAQ06-226`) :**
   - À la question *« Comment passer de l'ancre au dernier symbole ? »*, l'auteur répond en **`FAQ06-226`** : ***« Il faut traverser l'arbre. »***
   - *Dans la série des jours* : entre **Samedi** (5e élément, l'ancre) et **Lundi** (7e élément, le croissant de lune à droite de l'arbre), on traverse **l'Arbre aux fruits d'or = Dimanche (jour du Soleil = métal Or)**. Or le Dimanche est à la fois **le dernier jour** de la semaine civile et **le premier jour** de la semaine liturgique chrétienne — ce qui répond mot pour mot à **`FAQ07-107`** (*« Qui dit dernier jour dit aussi premier jour »*) ! Et le jour du Soleil (comme l'équinoxe) indique **l'orient = plein est (`90°`)**.
   - *Étape sur le terrain (Énigme 12)* : arrivé à la **souche-majesté** (qui est le reste d'un arbre !), **on traverse la souche** pour se placer de l'autre côté, du côté de la direction du premier pas (`FAQ03-027`), et l'on marche **8 pas suivant le jour dernier (plein est, 90°)**.

7. **Élément 7 — `Le Croissant de lune` (caché dans le feuillage à droite du tronc, `x = 2052, y = 418`) :**
   - *Où se trouve-t-il exactement sur l'enluminure 9 ?* Comme le montrent le cercle cyan du Panneau A (Figure 1) et les zooms 6 et 7 de la Figure 2, il est peint **à l'intérieur même de la couronne de feuilles vertes du pommier, à droite de la fourche du tronc** (autour du pixel `x = 2052, y = 418` sur l'image `2150 × 1440`), entre deux grappes de pommes jaunes : c'est un **croissant vertical gris-bleu pâle** tourné vers la gauche, strié de fines hachures horizontales (`FAQ05-097` : *« Il y a un sixième dessin, à droite du tronc de l'arbre, je dois reconnaître qu'il passe plus inaperçu que les autres »* ; `FAQ06-258` : *« Il s'agit en effet d'un croissant de lune »*).
   - *Dans la série des jours* : la **Lune** (métal : *Argent*) donne **Lundi** (*Lunae dies*), lendemain du Dimanche.
   - *Étape sur le terrain (Énigme 12)* : **6e et dernière étape — la cache du coffre**, dissimulée sous terre au bout des 8 derniers pas exactement comme le croissant est dissimulé dans le feuillage de l'arbre.

---

## 2. Les deux plans d'eau de l'enluminure 9 : le lac aux deux cygnes et l'étang aux deux poissons

### 2.1 Pourquoi l'enluminure 9 montre deux plans d'eau distincts

Le joueur de **`FAQ07-052`** demandait : *« Concernant l'enluminure avec le personnage en armure, la fontaine avec deux poissons et deux cygnes, l'image s'inscrit-elle dans une conformité topographique rigoureuse ou tend-elle vers une recomposition symbolique du réel ? »*
Et l'auteur a répondu :
> ***« En prenant le risque de répondre clairement hors sujet, il ne s'agit pas d'une représentation avec un positionnement parfait, mais vous avez raison de vous intéresser au contour de ces eaux que vous voyez sur cette enluminure. Il vous permettrait peut-être d'identifier une réponse. »***

Il y a en effet **deux étendues d'eau** sur l'enluminure 9 (Panel B de la figure) :
1. **Au second plan, au pied de la butte portant la tour carrée et son chemin de rempart (`la Tour d'Avalon`)**, un **lac allongé** où nagent **deux cygnes** :
   - Son allongement mesuré sur l'image est de **`3,05`** (et davantage une fois dépliée la perspective rasante).
   - Or, au pied sud-est de la motte de la Tour d'Avalon (`à 170 m`), se trouve **l'Étang d'Avalon (`Le Vivier`)**, dont l'allongement réel est de **`3,73`** (`225 m × 66 m`).
   - Comme le dit **`FAQ03-308`** (*« Si vous identifiez correctement le bassin de l'illustration neuf sur une carte, **non, vous n'êtes pas proche du pile-poil, mais vous vous serez grandement rapproché de la résolution de la chasse** »*), identifier cet étang sur la carte valide la **zone finale de la Tour d'Avalon**, tout en étant à environ **1 km du pile-poil** !
2. **Au premier plan, au pied de la grande roche fendue** d'où tombe le ruisseau (*les eaux enchantées*), un **bassin plus ramassé (allongement `1,57`) où sautent deux poissons**, avec la coupe du Graal qui rayonne devant la roche et le tronc abattu à gauche :
   - Ce premier plan réunit les éléments **aux alentours immédiats du coffre** (`FAQ07-196` : *« ce qui sera intéressant pour vous, c'est de localiser ce que vous cherchez, c'est-à-dire l'objectif de votre quête, et c'est là que les éléments aux alentours pourront vous être utiles »*) : la grande roche fendue mouillée par le ruisseau, la souche et la coupe.

### 2.2 Le double rôle de l'étang aux deux poissons (`FAQ 8 l. 356`)

À la question : *« L'illustration neuf, l'étang avec les deux poissons constitue-t-il un élément essentiel à décrypter ou bien c'est plutôt un confirmateur d'un décryptage ? »*, l'auteur répond en **FAQ 8 (l. 356)** :
> ***« Il s'agit en effet d'un élément important. Je ne pourrais pas dire si c'est à l'origine d'un décryptage ou à la confirmation d'un décryptage, mais cet étang est très important pour cette énigme. »***

Cette réponse s'explique par le fait que l'étang aux deux poissons remplit **les deux fonctions à la fois** :
1. **Confirmateur de la zone finale (par le sens et la carte) :**
   - Un bassin où l'on élève des poissons s'appelle en français **un vivier**. Or l'étang d'Avalon est l'ancien **vivier médiéval creusé en 1261**, et sa parcelle communale (`B 1969`, commune de Saint-Maximin) porte le nom cadastral **« Le Chêne, la Roche et le Vivier »** — qui réunit littéralement les trois motifs peints au premier plan de l'enluminure 9 : l'arbre/souche, la grande roche et le vivier aux poissons !
   - De plus, comparé aux contours administratifs de la zone, le contour complet du bassin aux deux poissons présente une concordance de forme (**IoU = 0,859**) avec le contour de la **commune de Saint-Maximin (`38426`)** elle-même.
2. **Origine d'un décryptage (par le zodiaque de la chasse) :**
   - Les **deux poissons** représentent le signe des **Poissons (`♓`, 12e et dernier signe du zodiaque)**.
   - Ils associent d'abord l'enluminure 9 à la 12e et dernière énigme (*Ad vitam aeternam* : *« Tout commence et tout s'achève »*).
   - Ils donnent ensuite, sans avoir à lever la tête vers le ciel (`FAQ 8`), la clé architecturale du **« jour dernier »** (`FAQ07-107` : *« Ça fait partie de l'architecture même de la chasse. Et qui dit dernier jour dit aussi premier jour »*) : le dernier jour du cycle zodiacal (fin des **Poissons**, énigme 12) est aussi le premier jour du **Bélier** (*In principio*, énigme 1), c'est-à-dire **l'équinoxe de printemps**, jour où le soleil se lève exactement **plein est (`90°`)**.

---

## 3. Révision de la logique générale du passage de la Tour d'Avalon à la fouille

### 3.1 Pourquoi il ne faut pas chercher un azimut solaire au degré près (`FAQ07-132` & `FAQ07-180`)

Dans `00_SOLUTION_FINALE.md` (§ IV.3), la localisation de la clairière reposait sur le calcul d'azimuts solaires (`125,5°` pour la 3e heure d'équinoxe en `A35`, ou `132,5°` pour le lever de la Chandeleur en `A50`). Or l'auteur a explicitement réfuté cette focalisation sur un azimut de « l'astre glorieux » :
- **FAQ07-132** : *« Quand vous parlez de direction donnée par l'astre glorieux, je ne comprends pas très bien ce que vous voulez dire. Quand on parle d'astre glorieux, on parle du ciel qui va vous guider, mais **je ne parlerai pas de direction en tant que telle**. »*
- **FAQ07-180** : ***« Ne soyez pas obnubilé par la direction de l'astre glorieux. Je pense que si ça se trouve, c'est moi qui ai dû vous dire ça, mais je vois ça revenir pour la quatrième fois dans vos questions. Ce qui compte, c'est de vraiment identifier les troisième et onzième et de voir ce que vous en faites avec la distance, le point de départ qui vous est donné. Et je pense qu'à partir de ces éléments-là, vous y verrez beaucoup plus clair. »***

Autrement dit : « l'astre glorieux qui magnifiait le ruisseau » indique simplement que, depuis le chemin de rempart, **on regarde vers le levant (le versant sud-est éclairé au matin) où coule le ruisseau du Rebouchet**, mais ce sont **les « troisième et onzième » et la distance de 10 stades romains (`1 850 m`)** qui fixent géométriquement la clairière.

### 3.2 Comment les « troisième et onzième » et les 10 stades (`1 850 m`) désignent `K1`

Toutes les contraintes FAQ sur les « troisième et onzième » convergent :
- On peut dire **le** troisième et **le** onzième ou **la** troisième et **la** onzième (`FAQ03-293`), un **treizième** existe mais ne mènerait pas au bon endroit (`FAQ06-133`), **huitième et seizième** auraient été incorrects (`FAQ 8`), on marche surtout sur l'une des deux (`FAQ06-247`), sans écharde sur la 3e mais avec une écharde possible sur le 11e (`FAQ07-068`), et **l'enluminure 11 aide à en placer une partie** (`FAQ07-239`).
- Sur le parchemin (qui compte **13 textes et 13 lettrines** en comptant le préambule `FAQ01-044` — d'où l'existence d'un 13e et l'absence de 16e !), la **3e** énigme (*Ecce homo*, Jn 19,5 : le dallage de pierre du Lithostrotos / 3e station, lettrine `E` au château en ruine) et la **11e** énigme (*Consummatum est*, Jn 19,30 : le bois de la croix où l'on prend une écharde / 11e station, lettrine `C` au chemin de rempart) forment la paire 3 / 11.
- Sur **l'enluminure 11** (`FAQ07-239`), cette même paire est matérialisée par la pierre **`3`** (en haut à gauche, sous le **château à remparts sur sa butte**) et la pierre **`? = 11`** (à droite, sur la **grande roche grise au-dessus de la souche en bois et sous les trois croix**), de part et d'autre de la **croisée des chemins** (`centre` de la croix).
- Or cette configuration fournit trois repères géométriques concordants qui tombent tous trois sur **`K1` (`45.42337° N, 6.04166° E`)** :
  1. **Par l'orientation de l'enluminure 11 (`FAQ07-239`)** : sur l'enluminure 11 (nord en haut), l'azimut depuis la pierre **`3` (le château/rempart)** jusqu'au **centre de la croisée des chemins** vaut **`128,73°`** — exactement l'azimut réel du carrefour **`K1`** depuis la Tour d'Avalon (`126,9°`) et la Rue du Rempart (`131,0°`, moyenne **`128,9°`**) !
  2. **Par les 10 stades romains (`1 850 m`) plein est depuis le château Bayard (`A65`)** : le carrefour **`K1`** (`1 802 m`, `1 846,5 m` depuis la terrasse ouest) et **son ruisseau** (`45.42380° N, 6.04230° E`, **`1 852,5 m`, soit +0,13 % de 1 850 m**) sont situés **plein est (`90,13°` et `88,65°`)** du **château Bayard** (`45.42341° N, 6.01857° E`). Sur les **1 367 jonctions** de la BD TOPO à moins de 3,4 km, **`K1` est l'unique jonction** qui satisfait cette relation.
  3. **Par la corde de 10 stades (`1 850 m`) vue du rempart sous 120° (`A9`, `A28`)** : deux rayons à 120° (3e et 11e secteurs d'un cadran de 12 : trigone « favorable ») séparés par une corde de `1 850 m` définissent l'anneau de rayon **`1 068 m`** autour de la Tour d'Avalon, sur lequel **`K1` (`1 061 m`) est l'unique carrefour éligible**.

### 3.3 L'argument visuel décisif de `FAQ07-078` : seule `K1` est une vraie clairière visible du ciel

Dans **`FAQ07-078`**, à un joueur qui demande comment valider sa solution à distance sans voir la souche sur Google Maps, Étienne Picand répond :
> ***« Ce que je vous invite à m'envoyer, c'est des captures d'écran vues du ciel de la clairière que vous pouvez identifier et ensuite m'expliquer par un paragraphe comment vous arrivez jusqu'au lieu final. … Une fois que vous avez trouvé la clairière, vous avez quasiment fini la chasse. »***
Et il confirme par ailleurs :
- **FAQ03-274** : *« Dans l'énigme Ad Vitam Aeternam, la clairière est-elle restée une clairière de nos jours ? — **Oui.** »*
- **FAQ06-234** : *« Puis-je observer des chemins qui se joignent dans la clairière sur Google Maps de nos jours ? — **Oui.** »*

Or, l'examen des vues aériennes Google Maps et des orthophotos IGN (`carte_05_ortho_K2_vecteur.jpg`) tranche sans appel entre `K1` et les autres candidats (`K2`, `K4`, `N1`) :
- À **`K2`**, **`K4`** et **`N1`**, la forêt est une **futaie fermée continue** sans la moindre trouée dans la canopée : sur une capture d'écran vue du ciel, on ne voit qu'un tapis d'arbres uniforme, où ni clairière ni jonction de sentiers ne sont visibles ;
- À **`K1` (`45.42337° N, 6.04166° E`)**, la jonction des trois sentiers se trouve **exactement dans la large trouée déboisée permanente de la ligne haute tension** : c'est une véritable clairière ouverte au milieu de la forêt, immédiatement identifiable sur une capture d'écran vue du ciel !

---

## 4. De la clairière `K1` au point de fouille : reclassement de `M2` et `M4` devant `M3`

### 4.1 Pourquoi la cascade `M3` (ancien point n° 1) doit être rétrogradée

Dans `00_SOLUTION_FINALE.md`, le point de fouille n° 1 (`45.42371° N, 6.04419° E`) partait de la cascade amont **`M3`** (`45.42364° N, 6.04402° E`, chute de 3,6 m à 190 m en amont du point du ruisseau face à `K1`). Or la confrontation stricte aux FAQ révèle trois défauts sur `M3` (Panel C de la figure) :
1. **Violation de `FAQ05-107` (*« le lieu final du coffre est éloigné de tout bâtiment, qu'il soit public ou privé »*)** : le calcul exact sur la couche `batiment` de la BD TOPO montre que la cascade `M3` est à **`52,3 m`** et son point de fouille à **`51,0 m`** seulement de la maison habitée située au `45.42402° N, 6.04375° E` !
2. **Inversion de *« à senestre »*** : depuis `K1` (`45.42337° N, 6.04166° E`), le sentier descend vers le nord-est jusqu'au ruisseau (`45.42380° N, 6.04230° E`, à 64 m). Lorsqu'on arrive face au ruisseau (qui coule du sud-est vers le nord-ouest), **la gauche (*« à senestre »*) est l'aval (`M2`)**, tandis que l'amont (`M3`, `M4`) est **à droite** ;
3. **Absence de souche au LiDAR** : aucun objet compact aux dimensions d'une souche n'apparaît dans le nuage de points LiDAR autour de `7,5 m N, 7,5 m E` de `M3`.

### 4.2 Les trois cibles prioritaires autour de `K1` (et l'explication du « moins de 150 m » de la FAQ 8)

| Rang révisé | Cible à partir de `K1` | Roche (lat, lon) | Nature LiDAR (`A11`) | Fouille plein est (pas 0,75 m) | Distance au bâtiment le plus proche | Arguments Pour / Contre |
|---|---|---|---|---|---|---|
| **1A (ex aequo)** | **Ressaut aval `M2` (« à senestre » littéral)** | **`45.42496° N, 6.04075° E`** *(150 m en aval)* | Marche rocheuse franche de **3,8 m** (+ `M7` 2,2 m à 30 m) | **`45.42503° N, 6.04092° E`** | **`133,5 m`** | **Pour :** respecte littéralement *« suivi à senestre »* (à gauche face au ruisseau) ; chute de 3,8 m qui bloque le passage ; presque 3 fois plus loin des maisons que `M3`. **Contre :** pas de souche visible au LiDAR (sous couvert). |
| **1B (ex aequo)** | **Ressaut amont `M4` (+ souche LiDAR)** | **`45.42288° N, 6.04469° E`** *(290 m en amont)* | Marche rocheuse franche de **2,8 m** (150 pts sol) | **`45.42295° N, 6.04486° E`** | **`150,3 m`** | **Pour :** éloigné de tout bâtiment (> 150 m) ; **seul ressaut de toute l'étude LiDAR (`A11`) présentant à `5,2 m N` et `9,5 m E` un objet solide compact de `1,4 m` de haut sur `1,0 m` de large (7 derniers retours) aux dimensions exactes d'une souche-majesté !** **Contre :** en amont (à droite face à l'eau, mais dans le ravin situé à gauche du chemin montant de la tour). |
| **2** | **Ressaut `M1` / blocs `R2-R4` face à `K1`** | **`45.42397° N, 6.04181° E`** *(67 m au NE de K1)* | Chute de 4,3 m + 2 bosses sol de 1,5 à 1,8 m | **`45.42404° N, 6.04198° E`** | **`105,2 m`** | **Pour :** point où le sentier venant de `K1` débouche sur le ravin ; souche candidate à 13,8 m N / 11,6 m E (pas romain). **Contre :** peu de points sol en amont. |
| **3 (rétrogradé)** | **Cascade amont `M3`** *(ancien n° 1)* | `45.42364° N, 6.04402° E` *(190 m en amont)* | Cascade ouverte de **3,6 m** (400 pts sol) | `45.42371° N, 6.04419° E` | **`51,0 m`** *(trop proche !)* | Très belle cascade, mais **à 51 m d'une maison** (`FAQ05-107`) et à droite en arrivant au ruisseau. |

**Explication directe du « trio de tête à moins de 150 m du coffre » (`FAQ 8 l. 20 & 888`) :**
- La distance entre `Fouille M3` et `Fouille M4` est de **`99,4 m`** ;
- La distance entre `Fouille M1` (au débouché de `K1` sur le ruisseau) et `Fouille M2` est de **`137,7 m`** (et entre `Fouille M1` et `Fouille M3` de **`176,3 m`**).
- Ainsi, un joueur qui identifie la bonne clairière **`K1`** mais choisit la mauvaise roche dans le ravin (par exemple en s'arrêtant à `M1` ou à la cascade `M3` au lieu d'aller à `M2` ou `M4`) propose un point situé **entre 99 et 138 m du coffre** — exactement le *« à moins de 150 m du coffre, mais personne n'a le pile-poil »* annoncé par l'auteur en FAQ 8 !

---

## 5. Synthèse des confiances révisées et modifications recommandées pour `00`

| Étape / Élément | Confiance avant A66 (`00`) | Confiance après A66 | Justification |
|---|---|---|---|
| **Ciel de l'enluminure 9 (7 éléments = Mardi $\rightarrow$ Lundi + étapes E12)** | 35 % (trou le jeudi, loup/âne/ancre ignorés) | **65 %** | `Loup + ♏/♂` = Mars (mardi) + `Arbre d'or` = Soleil (dimanche) donnent les 7 jours consécutifs sans trou et l'itinéraire final |
| **Plans d'eau de l'enluminure 9 (lac aux cygnes = Étang d'Avalon ; bassin aux poissons = Vivier + Poissons `♓`)** | 20 % (« non identifié ») | **70 %** | Séparation des deux plans d'eau peints (second plan allongé `3,05` = Étang d'Avalon `3,73` ; premier plan = Vivier + `♓` $\rightarrow$ équinoxe = plein est) |
| **Clairière `K1` (conditionnelle au vallon / absolue)** | 45 % / 27 % | **60 % / 38 %** | Seule jonction à 10 stades plein est de Bayard + azimut `128,7°` sur enl. 11 + **seule clairière visible du ciel (`FAQ07-078`)** |
| **Cibles de fouille à `K1` (`M2` aval + `M4` amont avec souche LiDAR)** | 5–10 % (sur `M3` seule) | **25–30 %** (en couvrant `M2` + `M4` + `M1` + `M3` sur 380 m de ravin) | Écarte l'objection de la maison à 51 m de `M3` (`FAQ05-107`) et couvre les deux sens de *« à senestre »* |

### Ce qu'il faudrait mettre à jour dans `00_SOLUTION_FINALE.md` (et `12_ad_vitam_aeternam.md`)

1. **Résumé en cinq lignes (p. 1, points 3, 4 et 5)** :
   - Mettre en co-priorité n° 1A et n° 1B le **ressaut aval `M2`** (`45.42496° N, 6.04075° E` $\rightarrow$ fouille **`45.42503° N, 6.04092° E`**, à gauche face à l'eau, à 134 m du bâti) et le **ressaut amont `M4`** (`45.42288° N, 6.04469° E` $\rightarrow$ fouille **`45.42295° N, 6.04486° E`**, à 150 m du bâti, avec l'objet LiDAR `1,4 m × 1,0 m` de taille souche à `5,2 m N, 9,5 m E`), devant la cascade `M3` (`45.42371° N, 6.04419° E`, rétrogradée en n° 3 car située à 51 m d'une maison).
2. **§ IV.1 & IV.4 (L'enluminure 9 : l'étang aux deux poissons, le lac aux deux cygnes et le soldat romain)** :
   - Remplacer *« Il ressemble peu à l'étang d'Avalon (20 %) »* par la distinction des deux plans d'eau peints sur l'enluminure 9 : au second plan, au pied de la tour, le lac allongé aux deux cygnes (allongement `3,05` contre `3,73` pour l'Étang d'Avalon, `FAQ03-308`, `FAQ07-052`) ; au premier plan, au pied de la grande roche fendue, le bassin aux deux poissons = **le Vivier** (nom historique et cadastral *« Le Chêne, la Roche et le Vivier »* + signe des **Poissons `♓`** donnant l'équinoxe = plein est, `FAQ 8 l. 356`).
   - Mentionner l'identification du soldat romain sans ailes (`FAQ04-070`, `FAQ04-175`) : **Mars** (avec son loup au-dessus du casque) / **saint Martin** (miracle de l'arbre abattu, désignant du doigt le tronc coupé = la souche).
3. **§ IV.3 (La clairière)** :
   - Citer **`FAQ07-132`** et **`FAQ07-180`** (*« Ne soyez pas obnubilé par la direction de l'astre glorieux… Ce qui compte, c'est de vraiment identifier les troisième et onzième et de voir ce que vous en faites avec la distance, le point de départ »*) ;
   - Ajouter l'azimut `3 -> centre de la croix = 128,7°` de l'enluminure 11 (`FAQ07-239`) et l'argument décisif de **`FAQ07-078`** (*« captures d'écran vues du ciel de la clairière »*) qui favorise nettement **`K1`** (seule vraie clairière ouverte visible du ciel, sous la tranchée HT) face à `K2`, `K4` et `N1` (sous futaie fermée).
4. **§ IV.5 & Partie VI (Le ciel de l'enluminure 9)** :
   - Intégrer la chaîne complète des **7 éléments célestes consécutifs** de gauche à droite (`1. Loup+♏ = Mars/mardi`, `2. Étoile = Mercure/mercredi`, `3. Arc-en-ciel = Jupiter/jeudi`, `4. Émeraude+Âne = Vénus/vendredi`, `5. Diamant+Ancre = Saturne/samedi = avant-dernière étape = souche`, `6. [Arbre d'or] = Soleil/dimanche = traverser l'arbre / jour dernier = plein est`, `7. Croissant = Lune/lundi = fouille`).
