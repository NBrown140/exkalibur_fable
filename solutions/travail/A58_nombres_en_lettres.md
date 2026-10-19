# A58 — Les nombres convertis en lettres (lien transversal n° 5)

Travail du 19 octobre 2026, demandé par la session principale (§ V.4, point 5, de `00_SOLUTION_FINALE.md`). La chasse convertit au moins deux fois des nombres en lettres : l'énigme 5 lit des décimales de π et les change en lettres (CARNAC), l'énigme 6 lit le jeton « 5 » et le « 10 » central comme V et X (CLAIRVAUX, rapport A53). La question posée : cette conversion s'applique-t-elle ailleurs ?

**Sources lues** (dans le dépôt principal `/Users/nbrown/code/personnal/exkalibur_fable`, la copie de travail de cette session ne contenant pas les rapports A27 et suivants) : `00_SOLUTION_FINALE.md`, `05_lux_in_tenebris.md`, `11_consummatum_est.md`, `liste_12_indices_excalibur.md`, rapports A2, A9, A18, A21, A24, A27, A31, A35, A38, A43, A46, A53, transcription des FAQ 1 à 7. Dossiers `exkalibur/` et `exkalibur_astra/` non ouverts.
**Lexiques** : 336 524 formes de mots français (dépôt public `words/an-array-of-french-words`) et 34 969 communes françaises (geo.api.gouv.fr), copiés depuis le dossier de travail de la session A53 ; dictionnaire anglais du système ; liste ciblée de 234 noms de la chasse (lieux, personnages, objets, termes liturgiques).
**Scripts** : `travail/scripts/A58_conversions.py` (conversions, anagrammes, taux de hasard, gématrie) et `travail/scripts/A58_gematrie_textes.py` (gématrie de tous les groupes de mots du parchemin). Commandes en annexe.

---

## 0. Résultat

1. **Un seul résultat net, et il ne vient pas des pierres ni des livres : le symbole « 1F′ » de l'énigme 11.** Lu en numération grecque, ιϜʹ vaut 10 + 6 = **16**, le nombre que Vitruve appelle « très parfait ». Or **la 16e lettre de l'alphabet grec est π**. La conversion « rang → lettre », celle de l'énigme 5, transforme donc 16 en π. Les deux lectures que `00` présente comme rivales (« 1F′ = 16, la meilleure lecture du glyphe, mais 16 × 193 km sort de la carte » ; « × π, la lecture qui marche ») sont **une seule et même lecture**. Hasard : environ 4 % qu'un nombre lu au hasard dans le glyphe tombe sur π, 12 % s'il suffit de tomber sur une constante grecque (π, τ ou φ). Confiance que ce soit le mécanisme voulu : **55 %**.
2. **Rien d'autre ne sort au-dessus du hasard.** 10 conversions appliquées à 36 jeux de nombres donnent 231 essais d'au moins quatre lettres. Un seul tombe sur un nom de la liste ciblée : **PATENA** (la patène liturgique), avec les livres I, II, II, III, VI, X et la clé du Pater de l'énigme 6. Le hasard en prévoit 0,41 sur l'ensemble des essais, soit une chance sur trois d'en avoir au moins un. Le mot ne mène à rien dans l'énigme 8. Les mots ordinaires (CAKE, CAGE, CELA, PORT, REPORTS…) sont 32, pour 34 attendus par hasard.
3. **Enluminure 11** : les chiffres 1, 3, 5 donnent A, C, E. Quelle que soit la valeur du « ? », on forme un mot français une fois sur deux (12 valeurs sur 26). La conversion ne fixe donc pas le « ? » et ne produit aucun repère. Les lettres R, D, C, lues comme nombres, ne donnent rien non plus.
4. **Livres** : aucune clé ne donne un nom lié au « numéro 1 » de l'énigme 8 ni au « II » souligné par l'auteur. La lecture par chapitres de Luc (A24) reste la seule qui produise quelque chose (Tibère).
5. **Chemin inverse (lettres → nombre, A = 1)** : AVALON vaut 65, l'angle de l'énigme 11 ; GRAAL vaut 39, le nombre de maillons d'or ; ULTIME TRAVERSÉE vaut 193, la distance de l'énigme 10. C'est frappant, mais c'est le **niveau du hasard**. Onze mots du parchemin valent 65 (AUTRE, AVOIR, CENTRE, DOUTE…). Sur tous les groupes de un à quatre mots du parchemin, on compte 11 correspondances avec un nombre de la même énigme, pour **16,9 attendues** par hasard. L'angle de 65° reste non dérivé.
6. **Rien pour les « troisième et onzième », la clairière, le « compte-les » ni les pions bleus.**

---

## 1. Ce que fixent les deux précédents

| Énigme | Conversion | Convention qu'elle impose |
|---|---|---|
| E5, CARNAC | « 9 - 1 - 7x9 - 1&2 - 3 - C » : on prend les décimales de π (d9 = 3, d1 = 1, d7 × d9 = 18, d1 d2 = 14, d3 = 1) et on les change en lettres | **rang dans l'alphabet à 26 lettres, A = 1**. C'est démontré par R = 18 et N = 14 : dans l'alphabet latin à 23 ou 24 lettres (I = J, U = V), 18 donne S et 14 donne O, d'où « CASOAC ». Opérateurs admis : produit (x) et juxtaposition (&). |
| E6, CLAIRVAUX | jeton « 5 » → V, « 10 » central → X | **chiffres romains**, nombre → lettres I V X L C D M. L'enluminure écrit d'ailleurs ses dates en chiffres romains (MXCV, MLXVI). |

L'auteur emploie aussi le grec (ηὕρηκα en E5) et la numération grecque ressort du glyphe « 1F′ » (A38).

---

## 2. Conversions essayées

**Nombre → lettre** (dix clés, toutes codées dans `A58_conversions.py`) :

| Clé | Exemple |
|---|---|
| Rang latin 26 lettres (A = 1), la clé d'E5 | 3 → C, 11 → K |
| Rang latin 24 lettres (alphabet élisabéthain, I = J, U = V, avec W) | 11 → L |
| Rang latin 23 lettres (classique) | 11 → L |
| Alphabet inversé (Z = 1), à titre de contrôle | 3 → X |
| Rang grec (α = 1 … ω = 24), translittéré | 3 → γ, 11 → λ, 16 → π, 24 → ω |
| Décimale de π n° n, puis A = 1, la clé d'E5 | 3 → d3 = 1 → A ; 11 → d11 = 8 → H |
| Chiffres romains, la clé d'E6 | 11 → XI |
| n-ième lettre de PATER NOSTER QUI ES IN CAELIS, la clé d'E6 | 3 → T, 11 → R |
| n-ième lettre du carré SATOR (enluminure 3), lu ligne par ligne | 3 → T, 11 → T |
| Initiale du chevalier n de la Table de Winchester, la clé d'E5 | 3 → Gauen, 11 → Lucane |

**Lettre → nombre** (sens inverse) : somme des rangs A = 1 (« gématrie »), et pour les lettres D, C, R la valeur en chiffres romains classiques (D = 500, C = 100) ou médiévaux (R = 80, O = 11 ; ces valeurs varient selon les sources).

**Test.** Pour chaque jeu de nombres et chaque clé, on regarde si les lettres obtenues forment, dans un ordre quelconque, un nom de la liste ciblée, un mot français, une commune ou un mot anglais. Pour mesurer le hasard, on refait le même calcul sur 2 000 tirages de nombres comparables : même quantité de nombres, même plage, même clé.

---

## 3. Résultats par famille

### 3.1 Les pierres de l'enluminure 11 (chiffres 1, 3, 5, « ? » ; lettres R × 4, D, C ; enseignes)

| Clé | 1, 3, 5, ? = 11 | Commentaire |
|---|---|---|
| A = 1 (26) | A C E K → CAKE | mot quelconque ; hasard 24 % |
| A = 1 (23 ou 24) | A C E L → CALE, CELA, LACE | hasard 28-31 % |
| Grec | α γ ε λ → ÉGAL, GALE | hasard 43 % |
| π (E5) | A A I H | rien |
| Romains | I III V XI | rien |
| Pater (E6) | P T R R | rien |
| SATOR | S T R T | rien |
| Winchester | Galahallt, Gauen, Lyonell, Lucane → G G L L | rien |

- **Le « ? » n'est pas fixé par la conversion.** Avec A = 1, les trois chiffres donnent A, C, E. Douze valeurs du « ? » sur 26 forment un mot français : 4 (CADE), 6 (FACE), 7 (CAGE), 11 (CAKE), 12 (CELA), 13 (CAME), 14 (CANE), 16 (CAPE), 18 (RACE), 19 (CASE), 20 (ACTE), 22 (CAVE). Une conversion qui réussit une fois sur deux ne prouve rien. La lecture « ? = 11 » par Machrie Moor (A9, A38) n'est ni confirmée ni infirmée.
- **Curiosités sans valeur probante.**
  - A, C, E se lit ACE, l'as en anglais : sur une enluminure de cartes, le « 1 » est un as. Mais c'est un mot de trois lettres, et un tirage de trois lettres forme un mot anglais environ une fois sur six.
  - **D et C** forment un nombre romain, DC = 600. Avec V et I, on obtient DCVI = 606, la longueur de la garde (606,5 km) et de l'ultime traversée (606,7 km). Mais avec D, C et les chiffres I, III, V, XI, on forme 32 valeurs de 400 à 620 : toute distance de cet ordre aurait trouvé sa combinaison. Par ailleurs, D et C s'expliquent déjà comme Dame et Cavalier du tarot (A35, A38).
  - D est la 4e lettre : « D C » se lit « 4 C ». C'est un jeu de mots, pas un mécanisme.
- **Lettres comme nombres** : R R R R D C donne 18, 18, 18, 18, 4, 3 (A = 1) ; reconvertis par les dix clés, rien. En chiffres médiévaux, R = 80, et quatre R font 320 ; la somme R × 4 + D + C vaut 920 : sans signification.
- **Rose des vents** : les chiffres des pierres ne suivent pas la rose de la carte (I = nord … VIII = nord-ouest). « 3 » est au nord-ouest (VIII), « 1 » au sud-est (IV), « 5 » au sud-ouest (VI) : aucun décalage constant.
- **Accord avec l'auteur.** FAQ06-150 : la crypto des pierres numérotées ne se « retranscrit » pas en une autre langue. FAQ06-100 et 07-294 : « les trois chiffres vous aiguillent sur le nombre », un nombre à « compter ». Ces réponses parlent d'un **nombre** à trouver, pas de lettres à lire. Elles vont dans le même sens que ce résultat négatif.

### 3.2 Les livres chiffrés (I enl. 12, II enl. 2, II ou XII enl. 11, III enl. 5, VI enl. 10, X ? enl. 8)

Six variantes ont été testées : avec ou sans le X de Judas ; II, XII ou VIII pour l'enluminure 11 ; les quatre chiffres sûrs seuls.

| Clé | I, II, II, III, VI, X | Commentaire |
|---|---|---|
| A = 1 | A B B C F J | rien |
| Grec | α β β γ ζ κ | rien |
| π (E5) | A D D A B E | rien |
| Romains | (les chiffres eux-mêmes) | rien |
| **Pater (E6)** | P A A T N E → **PATENA** | anagramme exacte du latin *patena*, la patène qui accompagne le calice. Hasard 0,8 % pour cette clé et ce jeu, mais 60 essais ont été faits sur les livres. Le mot n'identifie pas le « numéro 1 » d'Ultima cena (FAQ07-291) : **coïncidence** probable. |
| SATOR | S A A T A O | rien |
| Winchester | Galahallt, Launcelot, Launcelot, Gauen, Trystram, Lacotemale → G L L G T L | rien |

- **« Le II a de l'importance » (FAQ01-202).** II donne B (A = 1), β (grec), A (Pater et SATOR), D (π, d2 = 4) ou Launcelot (Winchester). Seule la dernière lecture parle : le livre de l'ermite de l'enluminure 11 porte quatre II, et le siège 2 de Winchester est Lancelot, qui finit ermite dans *La Mort le roi Artu*. De même, le livre I de l'enluminure 12, celle d'Ultima cena, désignerait Galaad, le « numéro 1 » de la Table (portrait « galaad » de l'énigme 5). Ces rapprochements sont jolis, mais ils ne donnent **aucune année** pour le calcul 18 × 37. La FAQ 8 interdit par ailleurs de tirer l'angle de la place à la Table. Je les classe comme curiosités (≤ 10 %).
- **La somme des livres vaut 24** (1 + 2 + 2 + 3 + 6 + 10), comme les 24 chevaliers et les 24 lettres du Pater. Mais deux variantes sur six donnent 24 (II avec X, XII sans X) : sans portée.
- **Conclusion** : aucune conversion en lettres ne remplace la lecture par chapitres de Luc (A24, Lc 3,1 → Tibère, 35 %).

### 3.3 Les « troisième et onzième » et la clairière (E12)

| Clé | 3 et 11 | Autres nombres d'E12 (10 stades, 10 pas, 10 pas, 8 pas) |
|---|---|---|
| A = 1 | C, K | J J H |
| Latin 23 ou 24 | C, L | K K H |
| Grec | γ, λ | κ κ θ |
| π (E5) | A, H ; à la manière d'E5, « 3&11 » = d3 d11 = 18 → R, « 3x11 » = 8 → H | E E E |
| Romains | III, XI | X X VIII |
| Pater | T, R | E E S |
| SATOR | T, T (deux des quatre T de la croix TENET) | O O E |
| Winchester | Gauen (Gauvain), Lucane (Lucan) | Lacotemale, Lacotemale, Bedwere |
| Rose des vents (I = N … VIII = NO, modulo 8) | III = est, XI ≡ III = est | — |

- Toutes les lettres des six nombres d'E12 réunies donnent, avec la clé du Pater, T R E E E S → RESTÉE, ESTRÉE (communes du Nord) : hasard 28 %.
- Aucune de ces lettres ne désigne un lieu-dit, un ruisseau ou un carrefour autour de la tour d'Avalon. La paire SATOR (T, T) se forme une fois sur huit par hasard. La rose qui envoie les deux à l'est était déjà notée par A9 (§ 5), sans suite.
- Pour mémoire : 10 + 10 + 8 = 28, le deuxième nombre parfait. C'est une addition, pas une conversion, et elle ne sert à rien.
- **Conclusion** : la conversion n'apporte rien à la clairière. La lecture par les heures de la parabole (A35) reste la seule qui place deux points.

### 3.4 Le « compte-les » d'E10

Les lectures possibles du nombre sont 6 (cercles), 23 (pierres du siège de Fingal) ou la série 1-5 et 11 (A39, `10_omnia`). Elles donnent :
- pour 6 : F, ζ, VI, N (Pater), A (SATOR), Trystram ;
- pour 23 : W (26), Z (23 lettres : la dernière lettre), Y (24), ψ, I (Pater), Alynore.

Rien n'en sort. Le seul écho est 6 = VI, le chiffre du livre de l'enluminure 10. Mais l'auteur dit que le « compte-les » est un « résultat intermédiaire » qui « sert dans un calcul » (FAQ07-064) : c'est un nombre, pas une lettre.

### 3.5 L'angle de 65° (E11)

- **Nombre → lettres** : FE (6, 5), LXV, ζε, BI (π), NR (Pater), AR (SATOR), Trystram + Lyonell (Winchester). Rien.
- **Lettres → nombre** : c'est la seule piste qui « tombe » sur 65. Le chevalier ne donne rien : OGIER 54, HOGIER 62, ROLAND 64, GARETHE 64, DAGONET 66, LIONEL 67, HECTOR 69, MORDRED 77, LANCELOT 82, PERCEVAL 82, TERRAIL 83, ARTHUR 86, BAYARD 51, LA HIRE 53. Mais **AVALON = 1 + 22 + 1 + 12 + 15 + 14 = 65**, avec l'alphabet d'E5 (60 avec un alphabet à 23 ou 24 lettres). La lecture serait : on suit « l'angle du dernier chevalier », c'est-à-dire la direction qu'il prend vers Avalon, et le nom vaut 65.
- **Taux de hasard.** 2,7 % des mots français de six lettres valent 65 : c'est le cœur de la distribution. Si l'on donne quinze mots « naturels » à l'angle (chevaliers, Montsalvage, Palais, Avalon…), au moins un vaut 65 dans **26 %** des tirages. Onze mots du parchemin lui-même valent 65 : AUTRE, AVALON, AVOIR, CENTRE, CHANTS, DOUTE, LAISSE, PRINCE, PUIS, VEILLE, VOIS. Enfin, la lecture est circulaire : elle suppose connue la destination qu'elle doit trouver. Elle ne remplit pas la condition de la FAQ 8, un angle « décrypté » puis **confirmé** par le lieu du dernier chevalier.
- **Verdict** : coïncidence (≤ 5 % qu'elle soit voulue). L'angle reste mesuré, pas dérivé.

### 3.6 Le symbole « 1F′ » (E11) : 16, donc π

**Le constat.**
- **Le glyphe.** A38 l'a relu : un ι sans drapeau ni pied, différent du « 1 » de « 10ème » sur la même page, un F, et un trait oblique en exposant. En numération grecque, c'est **ιϜʹ**. Le digamma Ϝ, qui ressemble à un F, vaut 6 ; la *kéraia* ʹ signale un nombre. On obtient ι + Ϝ = 10 + 6 = **16**. Vitruve (*De l'architecture*, III, 1) appelle 16 le nombre « très parfait », parce qu'il réunit les deux nombres parfaits 10 et 6. C'est le « 1F′ fois **très parfaitement** » du texte.
- **La conversion.** On applique à 16 la règle de l'énigme 5, « le nombre est un rang dans l'alphabet ». L'alphabet grec classique compte 24 lettres (α β γ δ ε ζ η θ ι κ λ μ ν ξ ο **π** ρ σ τ υ φ χ ψ ω) : **la 16e est π**. Dans l'alphabet latin à 26 lettres, la 16e est P, l'initiale de « pi ».
- **La conséquence.** « Parcours la même distance, 16 fois » devient « parcours la même distance, π fois ». On obtient 193,1 × π = 606,7 km, et la droite atteint le château Bayard à 0,02 % (énigme 11 de `00`).

**Pourquoi c'est cohérent avec le reste.**
1. Le texte porte deux signaux qui s'accordent : un nombre écrit en grec, et l'adverbe « très parfaitement ». Ce dernier renvoie à la fois au « très parfait » de Vitruve (16) et à la table « parfaitement ronde, à la décimale près » de l'énigme 5 (π).
2. L'énigme 5 a déjà associé le grec (ηὕρηκα, Archimède) à π, et elle a déjà converti des nombres en lettres par leur rang.
3. FAQ06-199 : « c'est à vous de déterminer ce symbole pour comprendre **ce qu'il signifie** ». FAQ07-031 : « très parfaitement » permet une opération « au centre du cercle ». FAQ07-279 : « très parfaitement » = « très exactement ». Un symbole qui signifie π répond à ces trois réponses.
4. Il n'y a plus de contradiction. La « meilleure lecture du glyphe » (16) et le « multiplicateur qui marche » (π) ne s'opposent plus, alors que `00` les oppose (« 16 × 193 km sort de la carte »).

**Limites et hasard.**
- La conversion est trouvée **après coup** : on savait déjà que π fonctionne.
- Si l'on prend au hasard un rang de 1 à 24, la probabilité de tomber sur π est de 1/24, soit environ **4 %**. Elle est de **12 %** si l'on aurait accepté aussi τ (19e, 2π) ou φ (21e, le nombre d'or).
- La lecture « 16 » du glyphe elle-même n'est pas certaine (A38 : 55 %).
- Il faut compter dans l'alphabet classique à 24 lettres. Si l'on compte le digamma comme une lettre (alphabet archaïque), la 16e lettre est ο et π devient la 17e. Ce choix est naturel : le digamma n'a survécu que comme chiffre, et c'est précisément ce que le glyphe utilise.
- En numération grecque, π vaut 80 et non 16 : la règle est bien un **rang**, comme en E5, et non une valeur numérale.

**Confiance** : **55 %** que ce soit le mécanisme voulu. Mais, et c'est le point utile, la lecture « × π » ne dépend plus d'un simple rappel thématique : π passe de 70 % à environ **80 %**.

### 3.7 Les pions bleus du plateau (P T E R T I E + jeton T)

| Ce qu'on convertit | Clé | Résultat |
|---|---|---|
| Positions 1, 3, 4, 5, 9, 14, 21 | A = 1 | A C D E I N U (+ T : INCUDATE, mot anglais rare) |
| idem | latin 23 | A C D E I O X → OXACIDE |
| idem | SATOR | S T O R P E R → REPORTS ; + T (20 → A) → PORTERAS |
| idem | Winchester | Galahallt, Gauen, Pcyvale, Lyonell, Blubrys, Bors, Brumear : rien |
| Lettres → rangs 16, 20, 5, 18, 20, 9, 5 | Pater | S A R N A T R → Sarrant, Ransart (communes) |
| idem + T | A = 1 | TRIPETTE (déjà relevé en A53) |
| Lettres en chiffres romains médiévaux | P 400, T 160, E 250, R 80, I 1 | somme 1 301 (1 461 avec le jeton T) ; ces valeurs varient selon les sources, rien |

Pour comparaison, les pions rouges (positions 2, 11, 13, 19, 20, 22, 23) et les dix cases vides ne donnent rien non plus, hormis NATATOR (anglais) avec la clé SATOR. Avec sept ou huit lettres prises dans le Pater, on forme un mot français une fois sur trois (A53 § 4). **Le rôle des pions bleus n'est pas une conversion en lettres.**

### 3.8 Les autres nombres du parchemin

| Nombre | Conversions principales | Résultat |
|---|---|---|
| MXCV (1095), MLXVI (1066) | déjà des dates en chiffres romains ; chiffres 1, 0, 9, 5 et 1, 0, 6, 6 → A, –, I, E et A, –, F, F | rien (les dates servent déjà : Clermont, Hastings) |
| 181 milia (E4) | 1, 8, 1 → AHA ; 18, 1 → RA, SA ; CLXXXI | rien |
| 24 (E5) | X (A = 1), **ω** (grec, la dernière lettre) | le 24e chevalier de Winchester est Mordred, le « dernier » de la Table : c'est l'objet d'A57 ; la FAQ 8 exclut la place à la Table pour l'angle |
| 18 × 37 = 666 (E8) | 18 → R (comme le 7x9 d'E5) ; 37 → hors alphabet ; 6, 6, 6 → FFF, VIVIVI, ζζζ | rien |
| 10e père (E10) | J (26), K (23/24), κ ; la règle du Temple donne déjà C (Châlons) | rien de neuf |
| 193,1 km (E10) | 19, 3, 1 → S C A ; 1, 9, 3, 1 → A I C A | rien |
| 10 stades, 3e et 11e, 10 pas, 8 pas (E12) | § 3.3 | rien |
| 39 maillons d'or | XXXIX ; λθ en numération grecque ; au-delà de 26 lettres. Inverse : GRAAL = 39 (A = 1) | GRAAL = 39 est au niveau du hasard : 7 mots du parchemin valent 39, dont ANGLE, DIEU, SABLE, BORD |
| 14 groupes de maillons | N | rien |
| Maillons par groupe (2, 5, 2, 2, 2, 3, 2, 1, 2, 2, 3, 2, 2, 9) | B E B B B C B A B B C B B I… | rien |
| 7 rouges, 7 bleus, 10 cases vides | G G J ; VII VII X | les 10 vides répondent au « 10 » central (A53) ; rien de neuf |
| 11 lieues (E1) | K, L, λ, XI | rien |

---

## 4. Taux de hasard global

**Nombre → lettres** (`A58_conversions.py`, 2 000 tirages par essai) :

| | Observé | Attendu par hasard |
|---|---|---|
| Essais d'au moins 4 lettres | 231 | — |
| Succès sur la liste ciblée de 234 noms | **1** (PATENA) | **0,41**, soit 34 % de chances d'en avoir au moins un |
| Succès sur un lexique quelconque (français, communes, anglais) | 32 | 34,3 |

Les conversions ne produisent pas plus de mots que des nombres tirés au hasard. Ce n'était pas le cas pour CLAIRVAUX (hasard 1,7·10⁻⁵ pour l'ordre de pose retenu, A53) ni pour CARNAC, où la cible était fixée d'avance.

**Lettres → nombre** (`A58_gematrie_textes.py`). On a calculé la somme A = 1 de chaque groupe de un à quatre mots consécutifs des douze textes et du préambule. On l'a comparée aux nombres de la même énigme, en ne gardant que ceux qui valent au moins 20 :
- E1 : 606, 607 ;
- E4 : 181 ;
- E5 : 24, 409 ;
- E6 : 24, 341, 342, 1066, 1095 ;
- E8 : 37, 666, 131 ;
- E9 : 30, 341 ;
- E10 : 193 ;
- E11 : 65, 193, 606, 607 ;
- E12 : 185, 1 850, 40.

| | Observé | Attendu (nombres déplacés de ± 25 %) | P |
|---|---|---|---|
| Toutes énigmes | 11 correspondances | 16,9 | 0,92 |
| E11 seule | 2 (« Il est » = 65, « ultime traversée » = 193) | 1,8 | 0,56 |

Les correspondances observées vont de l'anodin (« quérir l'anneau du » = 181, « bâtir la plus » = 131) au frappant (« ultime traversée » = 193), et leur nombre total est **inférieur** au hasard. La gématrie n'est donc pas un procédé de la chasse, ou du moins rien ne le montre.

**Paires fixées d'avance** (huit nombres sans rôle, chacun avec 2 à 15 mots « naturels ») : deux nombres sont touchés, 65 (AVALON) et 39 (GRAAL), pour 0,3 attendu (P = 1,3 %). Ce chiffre est **trop favorable** : j'avais calculé AVALON et GRAAL de tête avant d'écrire la liste. Le test sur le texte entier, sans choix préalable, est le bon : il ne montre rien.

---

## 5. Réponses aux questions posées

| Question | Réponse |
|---|---|
| Les chiffres 1, 3, 5, « ? » et les lettres R, D, C de l'enluminure 11 se convertissent-ils ? | Non. A C E + x forme un mot une fois sur deux ; R, D, C en nombres ne donnent rien ; DCVI = 606 n'est qu'une curiosité (32 valeurs formables). |
| Les livres ? | Non. PATENA (clé du Pater) est au niveau du hasard et ne dit rien du numéro 1. La lecture par chapitres de Luc (A24) reste préférable. |
| Le « II » souligné par l'auteur ? | Aucune conversion ne le rend plus important que les autres chiffres. Siège 2 de Winchester = Lancelot, l'ermite de l'enluminure 11 : curiosité. |
| Les « troisième et onzième », la clairière ? | Non. C/K, γ/λ, T/R, T/T, Gauvain/Lucan, est/est : aucun repère sur le terrain. |
| Le « compte-les » ? | Non : c'est un nombre pour un calcul (FAQ07-064), et ses conversions sont muettes. |
| L'angle de 65° ? | Non dérivé. AVALON = 65 (A = 1) est au niveau du hasard et circulaire. |
| Les pions bleus P T E R T I E + T ? | Non : aucune conversion, dans un sens ou dans l'autre, ne donne un nom. |
| « 1F » ? | **Oui** : ιϜʹ = 16 → 16e lettre grecque = π. Le glyphe et le multiplicateur ne font plus qu'un. |

---

## 6. Ce qu'il faudrait changer dans `00_SOLUTION_FINALE.md` (non modifié ici)

1. **Énigme 11, « La clé », point « 1F fois très parfaitement = × π »** : remplacer « Les autres lectures du symbole (16, 31, 1,6, φ) sortent de la carte ou ne mènent nulle part » par : « Le symbole se lit ιϜʹ, soit 10 + 6 = 16 en numération grecque, le nombre que Vitruve dit “très parfait”. Comme dans l'énigme 5, ce nombre est un rang dans l'alphabet : la 16e lettre de l'alphabet grec est π. “1F′ fois très parfaitement” veut donc dire “π fois” (rapport A58). »
2. **Énigme 11, « Pour le spécialiste », point « Le symbole “1F′” »** : supprimer « Mais 16 × 193,4 km sort de la carte ; restent une traversée de 12 km (193,4 ÷ 16) ou une rose de 16 secteurs… ». Écrire à la place : 16 n'est pas le multiplicateur mais le rang de π, avec la limite que la conversion a été trouvée après coup (hasard ≈ 4 %, 12 % si l'on accepte toute constante grecque).
3. **Confiance de l'énigme 11** : π de 70 % à **80 %**. Saint-Palais, l'angle et l'arrivée ne changent pas.
4. **§ V.3** : retirer « et la lecture du symbole “1F′” » de la liste des points non expliqués.
5. **§ V.4, point 5** : le clore ainsi : « Fait (A58). La conversion nombre → lettre ne donne rien sur les pierres de l'enluminure 11, les livres, les nombres d'E12, le “compte-les” ni les pions bleus : 231 essais, un seul nom ciblé (PATENA) pour 0,41 attendu par hasard. Elle explique en revanche “1F′” : 16 → π. »
6. **§ IV.4 (enluminure 11)** : ajouter une phrase : « Lus comme lettres (A = 1, chiffres romains, grec, Pater), les chiffres 1, 3, 5 et le “?” ne forment aucun mot au-dessus du hasard ; le “?” reste un nombre (FAQ05-163). »
7. **Partie VI, ligne « Les livres chiffrés »** : ajouter « Lus comme lettres, ils ne donnent rien au-dessus du hasard (A58) ».
8. **Énigme 11, « Ce qui manque : le calcul de l'angle »** : ajouter « La gématrie (A = 1) donne AVALON = 65, mais onze mots du parchemin valent 65 et le test sur tout le texte est au niveau du hasard (A58) : ce n'est pas la règle. » Cela évitera qu'un lecteur la redécouvre et la prenne pour une preuve.
9. **Ne pas ajouter** PATENA, ACE, DCVI = 606, GRAAL = 39 ni ULTIME TRAVERSÉE = 193 comme résultats : ce sont des coïncidences de niveau attendu.

---

## Annexe — reproduction

```bash
# lexiques (copiés ici depuis le dossier de travail de la session A53)
curl -s "https://geo.api.gouv.fr/communes?fields=nom,code,centre&format=json" -o communes.json
curl -sL "https://raw.githubusercontent.com/words/an-array-of-french-words/master/index.json" -o fr_words.json
cd solutions/travail/scripts
python3 -I A58_conversions.py fr_words.json communes.json 2000        # ≈ 4 s
python3 -I A58_gematrie_textes.py ../../../liste_12_indices_excalibur.md 2000
```

Vérification à la main du point principal : ι = 10, Ϝ (digamma) = 6, donc ιϜʹ = 16 ; α1 β2 γ3 δ4 ε5 ζ6 η7 θ8 ι9 κ10 λ11 μ12 ν13 ξ14 ο15 **π16**.
