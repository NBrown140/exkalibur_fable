# A18 — Énigme 11 : peut-on dériver l'angle du dernier chevalier sans regarder l'arrivée ?

Rédigé le 15 octobre 2026. Les dossiers `exkalibur/` et `exkalibur_astra/` n'ont pas été lus.

**Sources**
- FAQ 1 à 7 : `faq_1_a_7_transcription.txt`.
- FAQ 8 : transcription automatique du dépôt public guuigs/exkalibur (`outils_scratch/faq8.txt`, copie locale dans le scratchpad `faq8dl/faq8.txt`), citée « FAQ8 » avec la position du caractère.
- Photo de travail : `Photos/enluminure_11_zoom_00_vue_complete.jpg` (prise presque de face).
- Machrie Moor : Wikipedia (*Machrie Moor Stone Circles*), Stone Pages (MM1), Canmore (NGR de MM1 à MM5 et MM11, via les résumés de moteur ; canmore.org.uk redirige vers trove.scot).
- Vitruve, *De architectura* III, 1 : texte latin de The Latin Library.

**Scripts** (scratchpad `chantier1/`, à lancer avec `/Users/nbrown/miniconda3/bin/python3`)
- `enum_angles.py` : énumération « comptes → angle », avec test du hasard ;
- `arrivees.py` : arrivées depuis Saint-Palais et Winchester (sphère de 6 371 km, géocodage inverse Nominatim) ;
- `mm.py` : caps réels entre les cercles de Machrie Moor ;
- `enl.py` : relevés et caps sur l'enluminure 11 ;
- `fit.py` : calage de l'enluminure sur le plan de Machrie Moor ;
- `annot.py` : image annotée ;
- `mult.py` : multiplicateurs 16, 31, 1,6, φ, 1/16.

Image produite : `solutions/travail/A18_enluminure11_angles.png`.

---

## 0. Verdict

| Question | Résultat |
|---|---|
| A. « Compte-les » → angle | **Échec.** 2 468 constructions testées (811 valeurs distinctes). Deux seulement tombent à ±0,1° de 65°, et aucune n'est naturelle : 65 = total des pierres *d'origine* des six cercles (non visibles sur Maps), et atan(15/7) (avec « ? » = 7). Le hasard prévoit 0,7 valeur distincte en moyenne pour une cible entière ; en obtenir 2 n'a rien de significatif. |
| B. Enluminure 11 au rapporteur | **Échec.** 552 directions et 6 072 angles au sommet ont été mesurés. Le nombre de directions proches de 65° est exactement celui qu'on attend du hasard. La croix de pierres n'est pas une croix plane vue en perspective (ses bras ne sont pas alignés), donc impossible de la redresser. Le calage sur le plan de Machrie Moor donne une rotation d'environ −14°, pas 65°. |
| C. Multiplicateurs 16, 31, 1,6, φ, 1/16 | **16 et 31 sont éliminés de façon rigoureuse** : 16 × D = 3 090 km dépasse la plus grande distance possible entre deux points des six pays visibles sur la carte (2 783 km, de Tarifa à Muckle Flugga). 1,6 et φ (≈ 310 km) ne mènent à rien de crédible au cap 65° (causse de Rodez). D/16 = 12 km est absurde. π reste le seul multiplicateur qui survit. |
| Confiance E11 | Dérivation de l'angle **toujours non établie (< 10 %)**. L'arrivée Avalon reste à **65 %**, sans changement. Le multiplicateur π passe de 70 à **75 %**, puisque 16 est maintenant formellement exclu. |

**Nombre total d'essais : environ 9 100.** Ce chiffre est la meilleure mesure du risque de sur-ajustement de toute coïncidence citée ci-dessous.

---

## 1. Rappel des contraintes

**Angle :**
- angle en degrés « par rapport à un cercle » (FAQ04-059) ;
- une direction, pas un intervalle (FAQ07-128) ;
- toujours le même (FAQ05-083) ;
- « quasiment parfait » (FAQ07-267) ;
- ne se trouve pas dans une énigme précédente (FAQ06-088) ;
- l'enluminure 11 aide à confirmer la **zone** de l'angle puis à « repréciser le **rayon** » (FAQ07-086) ;
- il faut un rapporteur sur une impression MyMaps (FAQ07-141).

**FAQ 8 :**
- « vous aurez besoin d'un rapporteur… de calculer un angle » (≈ 29 360) ;
- « pas de maths de très haut niveau… ce qui compte, c'est d'avoir la bonne idée » (≈ 61 256) ;
- l'angle ne se déduit pas d'un nombre de la bio du chevalier ni de son lien avec la Table : « Aucun des deux » (≈ 69 062) ;
- « direction » est trop flou, « le terme de **rayon** pourrait se rapprocher » (≈ 11 276) ;
- l'emplacement du dernier chevalier « confirme la méthode de décryptage de l'angle » (≈ 22 179) ;
- l'enluminure 11 peut se lire comme une « carte rudimentaire » (≈ 73 197) et aide à identifier le dernier chevalier (≈ 26 735) ;
- on ne trouve pas le dernier chevalier avec la seule table de *Lux* (≈ 68 088).

**Opération et distance :**
- « très parfaitement » permet d'appliquer l'opération « au centre du cercle à partir duquel nous suivons l'angle » (FAQ07-031) ;
- on aurait pu l'écrire « très exactement » (FAQ07-231, 07-279) ;
- on aurait pu l'enlever « sans changer le résultat du calcul », mais il aide (FAQ8 ≈ 21 131) ;
- la distance est celle d'*Omnia* (FAQ03-224).

**« Compte-les » :**
- résultat intermédiaire, à prendre en compte dans un calcul (FAQ07-064) ;
- il sert « plus tard » (FAQ07-151) ;
- c'est un résultat distinct de la distance (FAQ07-147) ;
- **FAQ8 ≈ 12 217**, question « le compte-les entre-t-il dans le calcul [de la distance d'E11] ? » : réponse « **Le compte-les vous sert, on va dire, autrement** » ;
- l'île au sud est utile « pour leur nature, pour leur nombre, pour la distance » (≈ 15 500) ;
- on compte « elles » et non les aïeux (≈ 55 153) ; elles sont « à proximité immédiate » (≈ 52 097) et visibles sur Maps (FAQ05-056) ;
- **FAQ8 ≈ 43 707** : « l'endroit sur l'île au sud peut[-il] nous aider à décoder l'enluminure onze ? — **Oui, tout à fait** ».

**Pierres numérotées de l'enluminure 11 :**
- le « ? » vaut un **nombre** (FAQ05-163) ;
- « orientez-vous » pour compléter (FAQ05-091) ;
- « les trois chiffres vous aiguillent… vers le nombre important… **je vous laisse compter** » (FAQ06-100, FAQ07-294) ;
- la place des pierres est imposée (FAQ07-229, 06-058).

**Lecture qui en découle (interprétation, pas un fait).** Le « compte-les » sert *autrement* que dans la distance, et l'endroit de l'île aide à décoder l'enluminure 11, dont le « ? » est un nombre qu'on obtient en « comptant ». Le débouché le plus probable du compte est donc **le « ? » de l'enluminure 11**, plutôt qu'un angle. Rien dans les FAQ ne relie explicitement le compte à l'angle.

---

## 2. Tâche A : les comptes à Machrie Moor

### 2.1 Chiffres retenus

| Compte | Valeur | Source | Visible sur Maps ? |
|---|---|---|---|
| Cercles de pierres | **6** (MM1 à MM5 et MM11) ; un 7e enfoui (MM12) a été annoncé en juin 2025 | Wikipedia, HES (« six stone circles ») | Cinq sont visibles ; MM11 est enfoui sous la tourbe |
| Siège de Fingal (MM5), cercle intérieur | **8** blocs de granite | Wikipedia (« consists of eight granite boulders »), Stone Pages, ancient-scotland | Oui |
| Siège de Fingal, cercle extérieur | **15** blocs de granite | idem (« formed of fifteen granite boulders ») | Oui |
| Siège de Fingal, total | **23** | 8 + 15 | Oui |
| MM1 | 11 (6 granites et 5 grès alternés ; 12 à l'origine ?) | Wikipedia, Stone Pages | Oui |
| MM2 | 7 ou 8 à l'origine, **3** encore debout | Wikipedia ; Canmore 39702 | 3 debout |
| MM3 | 9 à l'origine, 1 debout et 3 souches | Wikipedia | 1 debout |
| MM4 | 4 | Wikipedia | Oui |
| MM11 | 10 pierres (fouilles 1978-1979) | Wikipedia | Non (enfoui) |
| Total « d'origine » des six cercles | **64 ou 65** (selon que MM2 en comptait 7 ou 8) | somme des lignes ci-dessus | **Non** |
| Cairns nommés | 2 (MM6, MM8) | Wikipedia | partiellement |

« Elles entouraient le roi » désigne le plus naturellement les pierres qui entourent le **siège de Fingal** : **23** (8 + 15). Le compte « 6 cercles » reste possible.

### 2.2 Constructions testées (`enum_angles.py`)

Pour chacun des 14 comptes n : 360/n ; k × 360/n pour tout k < n ; n degrés ; 90 − n, 180 − n, 360 − n ; n-ième secteur d'une rose à 8, 16 ou 32 rumbs ; n × 15 (24 sièges) ; centre du siège n sur 24 ; n × 14,4 (25 secteurs) ; n × 360/26 et centre de secteur sur la table réelle ; 360 × {24, 25, 8}/n ; n × e, n + e et 360 × e/n pour e ∈ {1, 3, 5, 7, 9, 11} ; atan(n).

Pour tous les couples (a, b) tirés des comptes et de {1, 3, 5, 7, 16, 24, 25} : atan(a/b), 360a/(a+b), 360a/b, 180a/b, 90a/b.

Pour les pierres 1, 3, 5 et « ? » (avec « ? » = 7, 9 ou 11) : somme, produit, 360/somme, 360 × ?/somme, concaténation, somme × ?.

**Total : 2 468 constructions, soit 811 valeurs distinctes.**

| Tolérance autour de 65° | Constructions trouvées | Valeurs distinctes | Attendu par hasard (cible entière quelconque) |
|---|---|---|---|
| ±0,5° | 14 | 6 | 2,3 en moyenne ; P(≥ 1) = 85 % |
| ±0,1° | 4 | **2** | 0,66 en moyenne ; P(≥ 1) = 52 % |

Les deux valeurs à moins de 0,1° :
1. **65 = total des pierres d'origine des six cercles** (11 + 8 + 9 + 4 + 23 + 10, avec MM2 = 8), lu directement en degrés. Les objections sont lourdes :
   - le total dépend du nombre d'origine de MM2 (7 ou 8), que les archéologues ignorent ;
   - il inclut les 10 pierres de MM11, **invisibles sur Maps**, contre FAQ05-056 ;
   - il compte des pierres disparues de MM2 et MM3 ;
   - « elles entouraient le roi » vise le siège de Fingal, pas les six cercles ;
   - « n degrés » n'a rien d'une « bonne idée » demandant un rapporteur et un calcul.
   - **Confiance < 3 %.**
2. **atan(15/7) = 64,98°**, avec les 15 pierres extérieures et « ? » = 7 (rose de la carte, A2). C'est l'appariement de deux choix libres sans justification : du **bruit**.

Le reste, à ±0,5°, comprend 2 × 360/11 = 65,45° (déjà écarté dans A16 : 4,8 km d'écart latéral), 180 × 9/25 = 64,8° et des combinaisons aléatoires.

**Aucune construction naturelle avec 23, 6, 8 ou 15 ne donne 65°.**

### 2.3 Constructions naturelles qui donnent un autre angle (`arrivees.py`, D·π = 606,7 km)

| Angle | Construction | Arrivée depuis Saint-Palais | Arrivée depuis Winchester |
|---|---|---|---|
| 60° | 360/6 (6 cercles) | 45.862 N, 5.759 E, Culoz (Ain) : rien | Groningue (Pays-Bas) : hors des 6 pays |
| 45° | 360/8 | 47.054 N, 4.631 E, près de Beaune : rien | mer du Nord |
| 24° | 360/15 | Loiret (Pithiviers) : rien | mer du Nord |
| 15,65° | 360/23 | Eure-et-Loir (Dreux) : rien | mer du Nord |
| 23° | 23 degrés | Loiret (Sermaises) : rien | mer du Nord |
| 6°, 8°, 15° | n degrés | Orne et Eure-et-Loir : rien | mer du Nord |
| 67° | 90 − 23 | 45.244 N, 6.109 E, Le Haut-Bréda (Belledonne, 21 km au sud-est d'Avalon) : rien | Drenthe (Pays-Bas) |
| 337° | 360 − 23 | Hanvec (Finistère) : rien | 56.03 N, 5.13 O, Argyll (rive du Loch Fyne) : aucun rempart identifié |
| 225° | secteur VI de la rose (6 cercles) | Estrémadure (Plasenzuela) : rien | Atlantique |
| 30°, 32,7° | 360/12, 360/11 | Loiret, Yonne : rien | mer du Nord |
| 65,00° (pour mémoire) | — | 45.4233 N, 6.0204 E : à environ 140 m du château Bayard ; la tour d'Avalon est à 607,7 km sur le même cap | Veendam (Pays-Bas) |

Aucune lecture concurrente ne mène à un chemin de rempart crédible. Depuis Winchester, presque tout tombe en mer du Nord ou aux Pays-Bas.

---

## 3. Tâche B : l'enluminure 11 au rapporteur

### 3.1 Méthode

- Image de travail : `enluminure_11_zoom_00_vue_complete.jpg` (2 560 × 1 920 px), photo presque frontale.
- Correction de rotation de **+0,6°** : le bord haut du cadre doré monte d'environ 0,5° vers la droite, et le bord gauche penche d'environ 0,8°. Il reste une incertitude d'environ ±0,5° sur cette correction, plus ±1 à 3° sur les relevés de position selon la longueur de la base.
- Axe : **haut de l'image = nord**, comme sur la carte du jeu (rose : I = nord en haut) et sur une carte rudimentaire.
- 24 éléments relevés à l'œil (centres en pixels, liste dans `enl.py`) :
  - les pierres 1, 3, 5 et « ? » ;
  - les pierres ♠ et ♦, les roches ♥D et ♣C ;
  - le centre et les quatre R de la croix, ainsi que les extrémités des bras ;
  - le château, les trois croix, la tête et le livre du mage, le dragon et sa tête centrale ;
  - le village.

### 3.2 La croix de pierres (le « chemin »)

| Bras (depuis le centre) | Cap |
|---|---|
| Haut (vers les trois croix) | 18,2° (R adjacent : 8,4°) |
| Droit (R au 5e pavé) | 117,3° |
| Bas (R au 5e pavé) | 213,2° |
| Gauche (R adjacent) | 261,9° |

Angles entre bras consécutifs : 99,1° ; 95,9° ; **48,7°** ; 116,3°.

Les bras haut et bas ne sont pas alignés (18° contre 33° + 180°), pas plus que les bras gauche et droit (262° contre 117° + 180°). Ce n'est donc **pas** une croix plane vue en perspective, puisqu'une perspective conserve les droites : c'est un chemin sinueux peint librement. Impossible de le redresser pour obtenir une vraie « rose », et aucun angle entre bras ne vaut 65°.

La disposition PATERNOSTER (R adjacent au centre en haut et à gauche, R au 5e pavé à droite et en bas) est confirmée sur cette photo.

### 3.3 Directions proches de 65° (`enl.py`)

276 paires d'éléments, soit 552 directions. Sous l'hypothèse d'un tirage uniforme, on attend 552 × 6/360 ≈ **9,2** directions dans la bande 62–68°. On en observe **10** :

| Cap | Direction |
|---|---|
| **64,6°** | pierre 5 → centre de la croix |
| 64,4° | pierre ♠ → roche ♣C |
| 64,4° | roche ♥D → croix centrale |
| 64,3° | tête du mage → tête centrale du dragon |
| 65,8° | livre du mage → village |
| 63,9°, 66,6°, 63,3°, 62,6°, 67,9° | divers |

Angles au sommet (angle entre deux éléments vus d'un troisième) à 65° ± 0,5° : **37 sur 6 072**, pour 33,7 attendus par hasard.

La seule direction à première vue « signifiante » est **pierre 5 → centre de la croix (64,6°)**. Elle est noyée dans le bruit : un sur-ajustement typique. Elle n'est pas retenue.

### 3.4 L'enluminure comme plan de Machrie Moor (`mm.py`, `fit.py`)

Caps réels entre les cercles, calculés depuis les NGR Canmore (MM2 et MM4 n'ont qu'une référence à 4 chiffres) :

| Direction | Cap réel |
|---|---|
| MM5 → MM3 | 48,2° |
| MM5 → MM1 | 80,1° |
| MM5 → MM11 | 75,0° |
| MM3 → MM11 | 95,8° |
| MM4 → MM11 | 67,6° |
| MM4 → MM2 | 59,0° |
| MM1 → MM11 | 21,7° |

**Aucun ne vaut 65°.**

Calage par similitude des pierres 5, 3, 1 et « ? » de l'image sur MM5, MM3, MM1 et MM11 : rotation de **−14,4°**, résidu relatif de 37 %. Les variantes donnent −15,9° si « ? » = MM2 et −10,4° si « ? » = MM4, avec un moins bon résidu. La topologie notée dans A9 tient grossièrement (5 à l'ouest, 3 au nord-ouest, 1 à l'est). L'orientation obtenue n'a rien de remarquable, et la peinture est trop libre pour en tirer un angle au degré près.

### 3.5 Image annotée

`A18_enluminure11_angles.png` montre :
- en rouge, les 24 points relevés ;
- en jaune, les bras de la croix avec leurs caps ;
- en cyan, une droite de référence à 65° depuis le centre de la croix ;
- en magenta, les trois coïncidences à environ 64,5°.

La droite de référence à 65° ne passe par **aucun** élément : elle file entre le village et la roche ♣C.

---

## 4. Tâche C : le multiplicateur 16 (ΙϜʹ) et les autres lectures de « 1F' »

D = 193,125 km (FAQ03-224, sphère de MyMaps).

| Lecture | D × k | Verdict |
|---|---|---|
| ΙϜʹ = **16** | **3 090 km** | **Éliminé.** La plus grande distance entre deux points des six pays visibles sur la carte est de **2 783 km** (Tarifa – Muckle Flugga, Shetland). Ont été testés 21 points extrêmes, dont Cabo da Roca, Achill, St Kilda, Lauterbourg, le cap Corse, Bonifacio et Minorque. Quelle que soit Montsalvage sur la carte, une arrivée à 3 090 km sort du territoire de la carte. Seules les Canaries, les Açores et Madère (Espagne et Portugal) seraient à portée depuis certains départs, mais elles **ne figurent pas sur la carte**, et le coffre ne peut être que sur un territoire « donné par la carte fournie » (FAQ02-227). La boîte englobante elle-même (35,9–60,9 N, 10,7 O–9,6 E) n'a qu'une diagonale de 3 128 km : seuls deux de ses coins opposés, en pleine mer, dépassent 3 090 km. |
| 0x1F = **31** | 5 987 km | Éliminé, *a fortiori*. |
| **1,6** (ou 16/10) | 309,0 km | Au cap 65° depuis Saint-Palais : 44.450 N, 2.496 E (Salles-la-Source, causse de Rodez), aucun rempart pertinent ; depuis Winchester : mer du Nord. Avec un cap libre, la lecture n'est pas testable seule ; croisée avec les « derniers chevaliers », elle ne donne rien (A16 : Narbonne × φ → tombeau de Bayard, sans rempart). **< 3 %** |
| **φ** = 1,618 | 312,5 km | Même résultat (Salles-la-Source ; mer du Nord). **< 3 %** |
| **1/16** | 12,1 km | L'« ultime traversée » ferait 12 km, autour de Montsalvage même : incompatible avec une arrivée « au lieu découvert grâce au dernier chevalier » (FAQ8 ≈ 40 431), vers lequel on ferait une traversée. **< 1 %** |
| **π** | 606,7 km | Seule lecture qui survit (château Bayard à −0,02 %, A16). **75 %** |

### Le parallèle Vitruve

Vérifié sur le texte latin, *De architectura* III, 1 :
- **§ 3** : « *corporis centrum medium naturaliter est umbilicus. Namque si homo conlocatus fuerit supinus manibus et pedibus pansis circinique conlocatum centrum in umbilico eius* ». C'est l'homme inscrit dans le cercle, dont le centre est le nombril.
- **§ 7** : « *aereos signatos uti asses ex aequo sex, quos obolos appellant* » : la drachme vaut six **oboles**.
- **§ 8** : « *et sex et decem, utrosque in unum coiecerunt et fecerunt perfectissimum decusis sexis* » : 6 et 10 réunis font le nombre « très parfait », **seize** ; « *ut habeat pes sedecim digitos* ».

**La coïncidence est réelle et remarquable.** Un seul chapitre réunit l'**obole**, le superlatif **perfectissimum** (« très parfaitement ») et l'**homme au centre du cercle**. Or FAQ07-031 dit que l'opération se fait « au centre du cercle à partir duquel nous suivons l'angle ».

**Ce que le parallèle impliquerait :**
1. si l'auteur s'appuie sur Vitruve, « 1F' » = ΙϜʹ = 16 serait le multiplicateur voulu ;
2. or 16 × D est géographiquement impossible (ci-dessus) ;
3. il faudrait donc soit que D ne soit pas 193 km (la chaîne E10 entière tomberait ; il faudrait D ≤ 174 km pour rester dans la carte, et environ 38 km pour atteindre Avalon depuis Saint-Palais), soit que le parallèle soit une coïncidence ou un simple clin d'œil.

La FAQ 8 (≈ 21 131 : on pourrait enlever « très parfaitement » « sans changer le résultat du calcul ») dit que **tout le multiplicateur est porté par « 1F' »**, et que « très parfaitement » n'est qu'une aide. Cela s'accorde mal avec une lecture où *perfectissimum* fait lui-même partie du calcul (6 + 10).

**Conclusion : le parallèle Vitruve n'est pas retenu comme mécanisme de distance.** Un clin d'œil reste possible sur l'**obole** et sur le « centre du cercle » (l'homme de Vitruve au centre, comme le joueur au centre de la Table à Montsalvage), sans effet sur le calcul. Une piste n'a pas été testée : l'angle des membres de l'homme vitruvien. L'angle des bras levés jusqu'au sommet de la tête n'est pas défini numériquement chez Vitruve ; ce serait de la pure spéculation.

---

## 5. Risque de sur-ajustement

| Bloc | Essais |
|---|---|
| Comptes → angle | 2 468 constructions (811 valeurs) |
| Directions sur l'enluminure | 552 |
| Angles au sommet sur l'enluminure | 6 072 |
| Caps réels à Machrie Moor | 30 |
| Calages | 6 |
| Multiplicateurs | 7 |
| **Total** | **≈ 9 100** |

Avec un tel volume, on trouve forcément des « 65° » : 2 valeurs à 0,1° près dans les comptes, une dizaine de directions à ±3° et 37 angles au sommet à ±0,5° sur l'image. Tous sont **au niveau du hasard**. Aucune n'est retenue, et les plus jolies (65 = total des pierres ; pierre 5 → centre de la croix = 64,6°) sont signalées précisément pour qu'on ne les « découvre » pas plus tard comme des solutions.

---

## 6. Impact sur la confiance d'E11

| Élément | Avant | Après | Motif |
|---|---|---|---|
| Dérivation de l'angle | < 10 % | **< 10 %** | Aucune construction naturelle à partir des comptes ni de l'image |
| Multiplicateur π | 70 % | **75 %** | 16 et 31 sont formellement exclus par la géographie de la carte ; 1,6, φ et 1/16 ne mènent à rien |
| Arrivée château Bayard / tour d'Avalon | 65 % | **65 %** | Inchangée : elle repose sur D·π, Bayard et Hugues d'Avalon (E8), pas sur l'angle |
| Usage du « compte-les » | non utilisé | Hypothèse : il sert à remplir le « ? » de l'enluminure 11 (FAQ8 ≈ 12 217, ≈ 43 707 ; FAQ07-294), donc **pas** à l'angle | à vérifier dans le dossier E12 (troisième et onzième) |
| **E11 dans son ensemble** | 55-60 % | **≈ 58-60 %** | |

## 7. Pistes restantes pour l'angle (non testées ici)

1. **Une figure tracée sur la carte au rapporteur.** Par exemple, l'angle entre deux droites de la chasse qui se coupent à Montsalvage, mesuré au rapporteur et non « calculé » depuis un nombre. A16 n'a testé que les caps vers des lieux, pas les angles entre droites passant par Saint-Palais. Une contrainte gêne : FAQ06-088 dit que l'angle ne se trouve pas dans une énigme précédente.
2. **Le « rayon » de la Table de Winchester mesuré sur la table réelle**, au rapporteur sur une photo (FAQ8 : « rayon » ; FAQ05-108 : « même table, cela devrait vous aider »). Ce serait une mesure, et non un nombre tiré du « lien avec la Table », ce qui pourrait concilier la FAQ 8 et la FAQ 5. Il faut d'abord identifier le chevalier sur la table : les cartes à jouer (valets d'époque) et l'enluminure 11 en sont l'entrée prévue.
3. **Une photo de l'enluminure 11 en haute définition**, prise strictement de face, pour lire le « ? ». C'est le préalable à toute lecture chiffrée.

## Sources web
- [Machrie Moor Stone Circles — Wikipedia](https://en.wikipedia.org/wiki/Machrie_Moor_Stone_Circles)
- [Stone Pages — Machrie Moor 1](https://stonepages.com/ancient_scotland/sites/machri_1.htm)
- [Ancient Scotland — Machrie Moor 5](https://ancient-scotland.co.uk/site/224)
- [Canmore 39702 (MM2)](https://canmore.org.uk/site/39702), [Canmore 39705 (MM5)](https://canmore.org.uk/site/39705), [Canmore 39700 (MM3)](https://canmore.org.uk/site/39700)
- [HES — Machrie Moor Standing Stones](https://www.historicenvironment.scot/visit-a-place/places/machrie-moor-standing-stones/)
- [Live Science — cercle enfoui découvert en 2025](https://livescience.com/archaeology/ancient-ring-discovered-underground-in-scotland-could-be-a-stonehenge-like-monument)
- [Vitruve, *De architectura* III (The Latin Library)](https://www.thelatinlibrary.com/vitruvius/vitruvius3.html)
- Nominatim (OpenStreetMap) pour le géocodage inverse des arrivées
