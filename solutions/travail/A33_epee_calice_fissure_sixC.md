# A33 — L'épée peinte (calice, face, fissure), l'épée réelle et la figure des six C

Établi le 17 octobre 2026. Sources : FAQ 1-7 (`faq_1_a_7_transcription.txt`, grep des numéros cités), FAQ 8 (`scratchpad/faq/faq8_guuigs.txt`, extraits autour de « épée », « calice », « coupe », « fissure », « face », « lame », « dragon », « C », « calque »), photos `Photos/` (vue d'ensemble, enluminures 1, 3, 4, 7, 8, 12, `epee_reelle_*`), photos HD communautaires (`planche_q0..q3`, `rayure_photo_guilhem.jpg`, `rayure_svg_render.png`), BD TOPO du vallon (`scratchpad/terrain/`), rapports A3, A16 (via `11_consummatum_est.md` § 4), A22, A23, A30, A31. Les dossiers `exkalibur/` et `exkalibur_astra/` n'ont pas été ouverts. Aucune image n'a été téléchargée (voir § 7).

Scripts : `scripts/a33_six_c.py` (géodésie des C), `a33_figure_c.py` (carte), `a33_fissure_svg.py` (polyligne de la fissure), `a33_fissure_extract.py` (essai direct sur la photo, abandonné), `a33_fissure_match.py` (fissure contre ruisseaux et chemins, hasard chiffré), `a33_calque.py` (figure des C posée sur l'épée), `a33_annot.py` (planche). Images : `A33_epee.png` (planche annotée), `A33_six_C_figure.png` (carte des C).

---

## 0. Résultats en bref

1. **La face peinte est la face « dragon / calice », c'est-à-dire l'envers de la face photographiée par le Puy du Fou** (confiance 85 %). La photo officielle « grand plan » montre : une **triquetra** au centre de la garde, une **croix celtique entourée de lauriers** sur le ricasso et l'inscription gothique **« Arthurus Pendragon »** sur la lame. L'épée peinte montre, aux mêmes places, un **calice enserré par deux pattes de dragon** (centre de la garde), un **dragon doré dans des rinceaux** (ricasso) et **une fissure** (lame). FAQ03-194 (« la croix celtique du ricasso n'est pas représentée, donc sans importance ») et FAQ02-226 (« des différences » avec l'inscription) sont exactement ce qu'on attend si l'enlumineuse a peint l'autre face. Ce qui figure réellement sur cette seconde face de l'épée forgée (calice ? dragon ? une autre inscription ? un pommeau à rose inversée ?) **n'est vérifiable que sur des photos que je n'ai pas** : c'est le point à lever en priorité (§ 3.3).
2. **Le pommeau peint porte trois losanges, pas quatre** (confiance 95 %, deux photos indépendantes) : un disque rouge à **trois losanges blancs disposés en triangle pointe en bas**, entouré de 8 faces rayonnantes de 6-7 traits. Trois « carreaux » : à rapprocher du carreau des pierres de l'enluminure 11 et du « jeu de cartes » (FAQ05-101 : « n'oubliez pas l'épée dans tout cela »). Sur la vraie épée, la spinelle est sertie en losange.
3. **Le « calice » de la garde** : trapèze doré pointe en bas, trois bandes horizontales en haut, deux ocelles ronds, stries en dessous ; deux pattes à trois griffes l'enserrent ; les deux dragons dont ce sont les pattes ont la tête aux extrémités des quillons. C'est la « coupe du charpentier » (FAQ 8 : même chose que la coupe de l'enluminure 9) tenue par les dragons. **Aucune géométrie de terrain n'en sort** (hypothèse c, § 4.3) ; sa valeur est symbolique : la coupe est « entre les dragons », et le dragon blanc est le repère de l'enluminure 11.
4. **La fissure n'est ni un ruisseau ni un chemin du vallon** (confiance 85 %) : Procrustes de sa polyligne contre 51 894 fenêtres (150 m à 2,7 km) prises sur 159 km de réseau hydrographique et 348 km de chemins/sentiers de la BD TOPO. Meilleure disparité 0,033 ; des fissures synthétiques de même rugosité font aussi bien dans **10 %** des cas ; les meilleurs accords sont dispersés (La Rochette, Chapareillan, Pontcharra) et aucun ne tombe dans le vallon du Rebouchet ; avec la page nord en haut (rotation 0/180° seulement), le meilleur accord est médiocre (0,055). Elle n'est pas non plus une lettre ou un chiffre lisible (quatre orientations et le miroir testés à l'œil, § 4.2). Ce qui reste : un **zigzag à 3 branches**, 18 virages francs, direction générale 20° à droite de l'axe de la lame, invariant au sens (FAQ06-161) et à la position (FAQ03-059) — donc un **symbole ou un compte**, pas un tracé. Hypothèse la plus économique (30 %) : la fissure « donne un élément » au sens propre, **l'eau** (le zigzag est le signe de l'eau depuis l'Égypte jusqu'au Verseau ♒ ; « les eaux enchantées » d'E12 ; le triangle pointe en bas du pommeau est aussi le symbole alchimique de l'eau). Hypothèse concurrente (20 %) : un éclair (« l'astre glorieux » ?). Non tranché.
5. **Six C.** Trois lieux en C sont à moins de 0,5 km de la géodésique Saint-Palais → tour d'Avalon : **Caussade (+0,16 km), Caylus (−0,31 km) et le monastère de la Grande-Chartreuse (+0,42 km ; 45,3633 N 5,7936 E, Wikipédia)**. Le hasard en prévoit ≈ 5 (communes en C ≈ 13 % × 0,065 commune/km² × bande de 609 km²) : la géométrie seule ne choisit pas. Le sens choisit : **la Grande-Chartreuse** (60 %) complète la série des réformes monastiques Cluny → Cîteaux → Clairvaux → Chartreuse, est « toujours un C aujourd'hui » (moines revenus en 1940, FAQ07-058), « on y boit » (FAQ07-280), et Hugues d'Avalon y fut moine avant Lincoln : elle « aide pour Consummatum est » (FAQ07-178) en reliant E8 à la zone. Azimut Saint-Palais → Grande-Chartreuse 65,09°, → tour d'Avalon 65,04° : c'est le point de passage qui « indique que vous êtes sur le bon chemin ». Le rapport A16 lui donnait 6,9 km de la droite : **c'est faux, le monastère est à 0,4 km** (A16 a probablement pris un autre point du massif).
6. **La figure des six C** (carte `A33_six_C_figure.png`) : les 4 C de Libera sont concycliques (centre 47,3385 N 2,7977 E, rayon 174,6 km, écart-type 0,6 km ; même résultat qu'A30 à 2 km près), Chartres est 17 km à l'intérieur du cercle, et les cinq points reliés dessinent un **arc ouvert vers l'ouest-sud-ouest**, c'est-à-dire **un C à l'envers (Ɔ)** — un C à l'endroit si l'on retourne le calque (« la face »). La Grande-Chartreuse est hors du cercle (144 km) ; le segment Chartres → Grande-Chartreuse (az. 128°, 471 km) traverse l'arc près de Cluny : la figure évoque **un arc et sa flèche** (l'archer de l'enluminure 8, l'« arc »-en-ciel de l'enluminure 9) plus qu'un calice ou une épée. **Aucune de ces lectures n'est démontrable** (6 points se prêtent à toute forme) ; « ce que le dernier C permet de compléter » n'est pas le cercle (la droite Saint-Palais → Avalon passe à ≈ 100 km au sud du cercle, aucun 6e C ne peut y être). Calque posé sur l'épée peinte (3 calages) et sur l'enluminure 11 : rien (§ 5.4).
7. **Le centre du cercle des 4 C tombe dans le vignoble de Sancerre** : Chavignol à 0,8 km, Sancerre à 3,1 km (incertitude du centre ± 2 km d'après les cercles par 3 points). Curiosité à verser au dossier « on peut boire à chaque C » ; pas exploitable.
8. **Pour la solution** : (a) retirer « 4 losanges » et mettre 3 ; (b) écrire que la face peinte est l'envers de la face « croix celtique » et demander sur le Discord les photos HD de cette face (FAQ 8 : « vous avez des images en ultra HD… les joueurs pourront vous les fournir ») ; (c) remplacer « Chartreuse 30 %, 6,9 km » par « monastère de la Grande-Chartreuse à 0,4 km de la géodésique » ; (d) ne pas chercher la fissure sur le terrain.

---

## 1. FAQ vérifiées (toutes recopiées depuis la transcription, numéros contrôlés par grep)

| n° | Réponse de l'auteur | Conséquence |
|---|---|---|
| 07-048 | « ces doigts ne sont pas des doigts, il s'agit des pattes des dragons qui enserrent le calice et c'est un élément crucial en fin de chasse » | Le calice de la garde = élément d'E12 |
| FAQ 8 (≈ 20 300) | la coupe tenue au milieu de l'épée « représentait la même chose que celle représentée sur l'enluminure neuf… la réponse est oui » | Calice = coupe du charpentier = le trésor |
| 03-032 ; FAQ 8 (≈ 4 600) | « très important de voir que c'est un côté précis de l'épée qui a été représenté » ; « je parle de la face de l'épée, en effet » (pas du sens garde en haut) | La face compte, pas l'orientation pommeau/pointe |
| FAQ 8 (≈ 72 300) | « la fissure vous donne un élément, en effet » | Un élément, singulier |
| FAQ 8 (≈ 4 700) | « le tracé… sert-il à identifier une grande catégorie d'éléments (les oiseaux) ou un élément précis (un pigeon) ? » — NRP | Un joueur y voit une silhouette ; non confirmé |
| 03-059 | la rayure « aurait-elle pu être placée ailleurs… au début ou au bout de la lame ? Oui » | Position sur la lame indifférente |
| 06-161 | « aurait-elle pu être tournée de 180° ? Oui, tout à fait » | Sens indifférent |
| 04-169 | « pas besoin de faire un calque de l'épée » | L'épée n'est pas un tracé |
| 04-093 | la ligne de la lame pour un tracé MyMaps ? « je ne peux pas répondre » | NRP |
| FAQ 8 (≈ 16 200) | « tracer une épée en sortant de Consummatum est ? Non » | idem |
| FAQ 8 (≈ 24 700) | « l'épée réelle avec le triquetra et le dragon… utile dans Ad vitam ? Oui, l'épée est très utile. L'épée réelle, l'épée qui vous est représentée… pour la dernière énigme » | Les deux épées, E12 |
| FAQ 8 (≈ 50 600) | épée illustrée (≈ 52 traits) ou forgée (rose des vents) ? « les deux » | idem |
| FAQ 8 (≈ 41 800) | « L'épée est la dernière clé… pommeau, garde, ricasso, lame… rôle crucial à toute fin du jeu » | idem |
| FAQ 8 (≈ 67 100) | images des deux faces : « disponibles sur Google… en ultra HD… demandez sur le Discord » | Les deux faces existent en HD |
| FAQ 8 (≈ 54 800) | croix celtique de la carte = celle de la lame ? utile pour 11, 12 ? NRP | — |
| FAQ 8 (≈ 28 700) | pour décoder l'enluminure 11, l'épée d'E1 ou l'épée de la planche ? « ce n'est pas vraiment une question d'épée pour cette enluminure » | L'épée ne sert pas au crypto des pierres |
| 05-101 | jouer aux cartes pour le crypto de l'enluminure 11 ? « Excellente remarque. N'oubliez pas l'épée dans tout cela » | Épée ↔ cartes (l'« épée » est l'ancêtre du pique ; les 3 carreaux du pommeau) |
| 02-123 | 8 segments, ≥ 50 traits, « relever pourquoi cette épée, sous cette forme-là, est présente sur l'ensemble des enluminures » | — |
| 02-226 | inscription « Arthurus Pendragon » : « vous le saurez bien assez tôt… il y a des différences » | La lame peinte n'a pas l'inscription |
| 03-194 | croix celtique du ricasso « pas représentée… pas d'importance » | Face peinte ≠ face « croix » |
| 06-289 | pommeau sur l'enl. 1, quillons sur 3-4, pointe sur 12 : « Non » (pas important) | La fissure le long des enl. 7-8 n'est pas localisante non plus (cohérent avec 03-059) |
| 05-092 | vrai pommeau : N, E, S, O horaire depuis le haut | A23 |
| 01-155 | l'épée, une boussole ? « capitale… à vous d'en déterminer le sens exact » | — |
| 06-071 | le dernier C « vous indique que vous êtes sur le bon chemin, sans compter ce qu'il vous permet de compléter » | Point de passage + complément |
| 06-252 ; 07-058 ; 07-178 ; 07-181 ; 07-271 | on passe dessus ; toujours un C ; aide pour E11 ; pas encore trouvé au nom de Dieu ; ≠ Montsalvage | — |
| 07-038 ; 07-166 ; FAQ 8 (≈ 32 800, 35 000, 53 300) | « à la fin, peut-être visuellement… une indication supplémentaire » ; relier les C ne croise pas la lame ; « la combinaison des cinq C est importante » ; « tout intérêt à relier les six C » ; objet façonné par l'homme ? NRP « mais vous avez raison de vous interroger sur les tracés » | Figure à tracer |
| FAQ 8 (≈ 41 700) | logiciel de superposition ? « sans aller jusqu'au logiciel, vous pourriez utiliser un calque » | Calque possible, objet non dit |
| 07-280 | boire « sûrement… à chaque fois » qu'on passe sur un C | Sancerre au centre, Chartreuse au bout |

---

## 2. L'épée peinte, de haut en bas (planche `A33_epee.png`)

Mesures sur `00_parchemin_enluminures_vue_ensemble.jpg` (1920 × 2560) : centre du pommeau (874, 395), centre de la garde (880, 620), pointe (1063, 2128) ; axe incliné de 6,2° vers la droite (A22). L'épée est posée **par-dessus** les cadres : pommeau sur l'enluminure 1, fusée entre 1-2 et 3-4, garde à cheval sur 3 et 4, ricasso sur 3-4 et 5-6, lame sur 5-6, 7-8, 9-10, pointe sur 12 (tour rouge), couronne d'or sous la pointe dans la bordure.

**Pommeau** (enl. 1, détail A). Octogone doré vu de face ; 8 faces trapézoïdales séparées par des arêtes blanches, chacune remplie de 6 à 7 traits rayonnants (53-55 au total, A22) ; un anneau sombre, puis un **disque rouge** portant **trois losanges blancs** : deux en haut, un en bas, formant un triangle pointe en bas. Le brief parlait de quatre losanges : les photos `enluminure_01` (2560 px) et `planche_q0` en montrent trois sans ambiguïté. Sous l'octogone, une virole annelée puis une longue pièce dorée gravée d'entrelacs (le haut de la fusée) avec un collier à croisillons.

**Fusée.** Rouge, 13-14 anneaux (filigrane rouge), collier doré en bas.

**Garde** (détails B, C). Quillons dorés horizontaux, légèrement infléchis vers la lame, terminés par **deux têtes de dragon** gueule ouverte (à gauche tournée vers la gauche, à droite vers la droite). Sur le quillon droit pend un **anneau à trois chaînons** (le crypto des chaînons, A31 § 1.3). Au centre, sous le collier de la fusée, une pièce trapézoïdale pointe en bas, à **trois bandes horizontales** en haut, **deux ocelles** ronds, puis quatre à cinq stries horizontales qui se resserrent vers la pointe : c'est le « calice » de FAQ07-048. De part et d'autre, **deux pattes écailleuses à trois griffes** (ce que le joueur prenait pour des doigts) le tiennent. Les dragons dont ce sont les pattes sont ceux des quillons : la garde est donc **deux dragons affrontés tenant la coupe**. Le « calice à trois points » du brief correspond, au mieux, aux trois bandes du haut ou aux deux ocelles plus l'arête centrale ; je ne vois pas trois points nets.

**Ricasso** (détail D). Sur la lame, juste sous la garde, un grand motif doré : **un dragon** (tête à droite, œil, gueule ouverte, cou arqué) pris dans des rinceaux et feuilles, sur toute la largeur de la lame, d'une hauteur d'environ un cadre et demi. Pas de croix celtique, pas de lauriers, pas d'inscription.

**Lame.** Section à arête médiane : moitié gauche claire, moitié droite sombre, un filet sombre le long de l'arête ; largeur à peu près constante jusqu'au tiers inférieur.

**Fissure** (détails E, F ; `rayure_photo_guilhem.jpg`, 960 × 1280, et le tracé communautaire `rayure_svg_render.png`, vérifié contre la photo). Un trait noir fin sur la **moitié droite** (sombre) de la lame, qui part près de l'arête au niveau du haut de la rangée 4 (haut des enluminures 7-8, à la hauteur du « HAROLD REX INTERFECTVS EST »), descend en zigzag en s'écartant vers le bord droit, et s'arrête au niveau du bord inférieur de la rangée 4 / haut de la rangée 5. Tronc de 1 870 px (dans le rendu 420 × 900) pour une corde de 890 px (rapport 2,1) ; extension 327 × 835 px ; direction générale **20,5° à droite de l'axe de la lame** vers la pointe ; après simplification (Douglas-Peucker 10 px) **35 sommets, 18 virages de plus de 60°**. **Trois branches** : une courte en haut (bleue dans le rendu) attachée à 42-46 % de la longueur, qui part vers la droite ; une à l'extrémité (verte) qui part vers la droite à 89 % ; et le prolongement final (rouge) de 90 à 100 %. La fissure est tracée par-dessus le gris de la lame, à l'encre, comme un ajout.

**Pointe** (détail G). La lame se termine en pointe sur la tour rouge aux yeux de l'enluminure 12 ; en dessous, dans la bordure, une couronne d'or fermée. FAQ06-289 : le placement précis pommeau/quillons/pointe n'importe pas.

---

## 3. L'épée réelle et la question de la face

### 3.1 Ce que montrent les deux photos locales

`epee_reelle_puydufou_grand_plan.jpg` (2700 × 1800, épée à plat, pommeau à gauche) : pommeau octogonal à collerette striée (A23), spinelle sertie **en losange**, fusée rouge filigranée, garde dorée à quillons infléchis terminés par des têtes animales ; **au centre de la garde, côté lame, une triquetra** ; sur le ricasso, **une croix celtique dorée entourée d'un rameau de laurier (ou d'épis)** ; dans la gouttière, deux mots en gothique, **« Arthurus Pendragon »** (lisible lettre à lettre sur le recadrage ×4, détail H). `epee_reelle_puydufou_pommeau_joaillier.jpg` : pommeau seul, lettres N-E-S-O et entrelacs (A23).

### 3.2 Correspondance face à face

| Emplacement | Épée réelle, face photographiée | Épée peinte |
|---|---|---|
| Pommeau | 8 faces N / entrelacs / E / entrelacs / S / entrelacs / O / entrelacs ; collerette ≈ 50 stries ; spinelle en losange | 8 faces striées (53-55 traits), disque rouge à 3 losanges |
| Centre de la garde | triquetra | calice tenu par deux pattes de dragon |
| Quillons | têtes animales (dragons, cf. FAQ 8 « le triquetra et le dragon ») | têtes de dragon |
| Ricasso | croix celtique + lauriers | dragon dans des rinceaux |
| Lame | « Arthurus Pendragon » | fissure, pas d'inscription |

Trois réponses FAQ prennent leur sens si la planche montre **l'autre face** : la croix du ricasso « n'est pas représentée » (03-194), l'inscription a « des différences » (02-226), et « c'est un côté précis… ça vous sera très utile » (03-032). Le dragon du ricasso peint est probablement ce qui, sur la vraie épée, occupe le revers du ricasso (le joueur de la FAQ 8 nomme « le triquetra et le dragon » comme les deux marques de l'épée réelle).

### 3.3 Ce qui reste à vérifier et pourquoi c'est décisif

Je n'ai pas de photo du revers. Les trois choses à regarder sur les images HD (Discord, FAQ 8) :
1. **Le revers du pommeau** : porte-t-il aussi N-E-S-O ? Dans quel sens ? Si les deux faces du pommeau portent une rose « horaire vue de face », alors vue de la face peinte (pommeau en haut), l'est est à droite de la page — comme pour une carte. Si le revers n'a pas de lettres, ou les a dans l'autre sens, la face peinte renverse l'est et l'ouest : c'est exactement le genre d'information « très utile » pour « ma boussole suivait le jour dernier » (8 pas) et pour « orientez-vous » (FAQ05-091). A23 a observé le même sens N→E→S→O sur trois photos sans pouvoir dire si c'était la même face.
2. **Le revers du ricasso et de la garde** : dragon ? calice ? Si le calice tenu par les dragons est bien gravé sur la vraie épée, le motif est de l'atelier (Sonia Chiapuso, graphiste des gravures d'après le site du Puy du Fou) et non de l'enlumineuse, ce qui le rend moins « codé ».
3. **Le revers de la lame** : une autre inscription ? un motif là où la planche met la fissure ? FAQ02-226 (« vous le saurez bien assez tôt ») suggère que la différence se révèle à la fin.

---

## 4. Hypothèses testées pour l'« élément crucial de fin de chasse »

### 4.1 (a) La fissure = ruisseau ou chemin du vallon — NÉGATIF

`a33_fissure_match.py`. Polyligne du tronc (1 624 points, rééchantillonnée à 60), repère « nord en haut de page ». Candidats : 340 tronçons hydrographiques fusionnés en 249 lignes (159,4 km) et 1 748 tronçons « Chemin », « Sentier », « Route empierrée » fusionnés en 1 456 lignes (348,1 km), dans l'emprise BD TOPO autour de la tour (≈ 5 km). Fenêtres glissantes de 150 m à 2,7 km (11 tailles, pas 8 %) : **24 935 fenêtres hydro + 26 959 fenêtres chemins**. Procrustes analytique 2 × 2 (centrage, échelle, rotation libre ; variante avec miroir ; variante rotation 0/180° ± 15° ; variante 0/180° strict).

| Contrainte | Meilleure disparité | Où | Rotation |
|---|---|---|---|
| rotation libre | 0,033 | ruisseau, 45,456 N 5,969 E (ouest de La Rochette), 480 m | +88° |
| libre + miroir | 0,033 | idem | — |
| ± 15° de 0/180° | 0,050 | chemin, 45,427 N 6,054 E, 360 m | −8° |
| 0/180° strict | 0,055 | chemin, 45,410 N 6,024 E, 150 m | 0° |

Hasard : 300 fissures synthétiques (pas et virages rééchantillonnés dans ceux de la vraie, ordre aléatoire, signes aléatoires) obtiennent une meilleure disparité médiane de 0,128, et **10 % d'entre elles font ≤ 0,033** ; témoin « sinusoïde » : 0,052. La fissure réelle est donc au niveau d'une ligne brisée quelconque, et ses meilleurs accords ne sont pas dans le vallon du Rebouchet (K1-K4, N1 : aucune fenêtre dans les dix premières). Les branches n'ont pas été testées faute de tronc convaincant. **Conclusion : la fissure n'est pas un tracé terrain.** C'est cohérent avec 04-169 (« pas besoin de calque de l'épée »), 03-059 et 06-161 (position et sens indifférents, ce qu'un tracé n'autoriserait pas).

### 4.2 (b) La fissure = lettre, chiffre, signature — NÉGATIF

`fissure_variants.png` (scratchpad) : tronc + branches à 0°, 180°, miroir, miroir + 180°, ± 90°, simplifiés à 10 px. Aucune lettre (ni S, N, Z, M, W), aucun chiffre, aucune silhouette d'animal reconnaissable ; à l'horizontale, une ligne de crête ou un électrocardiogramme. Les invariances données par l'auteur (position, sens) conviennent à un **symbole** (zigzag = eau, éclair) ou à un **compte** (3 branches, 18 virages, 35 sommets : aucun de ces nombres n'est stable au seuil de simplification, sauf 3). Un joueur de la FAQ 8 y voit l'identification d'« un élément très précis » (son exemple : un pigeon) : NRP de l'auteur. La lecture la plus simple de « la fissure vous donne un élément » est littérale : **l'élément eau** (zigzag ♒ ; « les eaux enchantées » ; le triangle pointe en bas des 3 losanges est le symbole alchimique de l'eau ; FAQ 8 : la grande roche « est mouillée » et « on se mouille les pieds »). Confiance 30 % ; valeur pratique faible (on sait déjà qu'il faut suivre un ruisseau).

### 4.3 (c) Le calice entre les pattes = schéma roche / souche / coffre — NON DÉRIVABLE

Le calice est tenu par deux pattes symétriques : si l'on voulait y lire « le trésor entre deux repères », les deux repères seraient de même nature (deux dragons), ce qui ne correspond ni à roche + souche, ni aux troisième et onzième (« de même nature », mais « 10 stades » les séparent et la coupe n'est pas entre eux dans le texte). Le texte d'E12 place la coupe **8 pas après la souche**, pas entre deux choses. Je ne propose aucune géométrie. Le sens le plus probable du « crucial » de l'auteur : **la coupe de la garde est celle de l'enluminure 9 (confirmé FAQ 8) et elle est tenue par des dragons** ; or le seul dragon de la fin du jeu est le dragon blanc à trois têtes de l'enluminure 11, placé en haut à gauche de la croix de pierres, près du chiffre 3 et des trois croix. Piste à creuser dans le rapport sur l'enluminure 11, pas ici.

### 4.4 (d) Le pommeau = boussole des 8 pas, nord en haut — DÉJÀ ÉTABLI (A22, A23), un complément

Le pommeau peint est orienté sur la page (segment N centré au haut de la page à 1° près, A22), pas sur l'axe de l'épée (6° d'écart). Complément : les trois losanges du centre forment un triangle **pointe en bas**, donc **symétrique par rapport à l'axe vertical** : ils confirment l'axe N-S de la page sans donner de direction nouvelle. Lus en cartes, « trois de carreau » : le carreau est le symbole gravé sur le rocher en bas à droite de l'enluminure 11 (FAQ 8) et sur la pierre « carreau » de la croix ; A30 note « ? = 7 » par 1, 3, 5 impairs, et la rose de la carte fait I = N, III = E, V = S, VII = O (« orientez-vous pour compléter », FAQ05-091). Le 3 du pommeau pourrait être le 3 de la croix de pierres (bras du dragon). Non testé plus loin.

### 4.5 (e) « La face » = orientation de lecture de la planche — OUVERT, dépend du § 3.3

Si l'on retourne une épée pommeau en haut pour voir l'autre face, l'est et l'ouest s'échangent. L'auteur dit que la face compte et que ce n'est pas la question du pommeau en haut. La seule lecture opératoire est donc : **la face détermine de quel côté est l'est quand on lit le pommeau-boussole** ; et elle ne peut être résolue qu'en sachant ce que porte le revers du vrai pommeau. Si le revers porte aussi N-E-S-O horaire, la face peinte se lit comme une carte (E à droite) et « la face » renvoie plutôt au **contenu** (calice + dragon = la coupe entre les dragons, l'épée « aux portes d'Avalon »). À faire avec les photos HD.

---

## 5. Les six C

### 5.1 Géodésie (`a33_six_c.py`, WGS84)

Chaîne Clermont → Cluny → Cîteaux → Clairvaux : 141,7 + 84,0 + 115,7 = **341,4 km** (A3). Clairvaux → Chartres 247,1 km (az. 279°). Saint-Palais → tour d'Avalon : **az. 65,04°, 609,1 km** (193,1 × π = 606,6).

Écart latéral à cette géodésique (positif = sud-est de la droite) :

| Lieu en C | Écart | Abscisse depuis Saint-Palais |
|---|---|---|
| Caussade | +0,16 km | 227 km |
| Caylus | −0,31 km | 247 km |
| **Grande-Chartreuse (monastère)** | **+0,42 km** | **589 km** |
| Castelsarrasin | −1,25 km | 190 km |
| Saint-Pierre-de-Chartreuse | +3,3 km | 590 km |
| Crozes-Hermitage | +3,6 km | 509 km |
| Col du Coq | +5,1 km | 591 km |
| Chapareillan | −5,2 km | 607 km |
| Chambéry, Chalais (Charente), Cahors, Condom… | > 10 km | — |

Azimuts depuis Saint-Palais : Grande-Chartreuse 65,09°, tour d'Avalon 65,04°, château Bayard 64,97°. Avec le point Wikipédia (45,3633 N 5,7936 E) ou celui de l'IGN (45,3636 N 5,7924 E), l'écart reste de 0,4-0,5 km. **Le dossier 11 § 4 indique « monastère de la Grande-Chartreuse à 6,9 km » : à corriger.**

**Hasard.** Une bande de ± 0,5 km sur 609 km couvre 609 km² ; à 0,065 commune/km² et ≈ 13 % de communes commençant par C, on attend ≈ 5 communes en C dans la bande (A16 en comptait une vingtaine à ± 2 km). Trois trouvées (dont un monastère, pas une commune) : rien d'anormal. **Le 6e C ne se choisit pas par la géométrie.**

**Sens.** Les 4 C de Libera sont un concile et trois abbayes-mères des réformes monastiques (Cluny 910, Cîteaux 1098, Clairvaux 1115) ; Chartres est une cathédrale. La **Grande-Chartreuse** (fondée en 1084 par Bruno, entre Cluny et Cîteaux dans le temps) est la 3e grande réforme ; elle est « toujours un C aujourd'hui » au sens fort (moines présents depuis 1940) alors que Cluny est détruite et Clairvaux fut prison ; on y « boit » (liqueur) ; et **Hugues d'Avalon**, né à la tour d'Avalon (solution E8), y fut moine avant d'être évêque de Lincoln : passer sur la Chartreuse « aide pour Consummatum est » (07-178) parce qu'elle ramène à Avalon. Caussade et Caylus n'ont ni ce sens ni de boisson emblématique. **Grande-Chartreuse : 60 %, Caussade 15 %, Caylus 10 %, autre 15 %.**

### 5.2 Le cercle des 4 C

Centre **47,3385 N, 2,7977 E**, rayon **174,6 km**, distances 174,8 / 173,9 / 175,4 / 174,3 km (écart-type 0,58 km). A30 donnait 47,3546 N 2,7811 E, r = 176,5 km : même cercle à 2 km près (sensibilité du centre : les cercles par 3 des 4 points s'en écartent de 1,7 à 8,3 km). Chartres est à 157,5 km du centre (**17 km à l'intérieur**) ; le cercle par les 5 C a un écart-type de 2 km : Chartres n'est pas sur le cercle. Aucun candidat du 6e C n'en approche (Grande-Chartreuse 318 km du centre, Caussade 366 km), et la droite Saint-Palais → Avalon passe à une centaine de kilomètres au sud du cercle : **« compléter le cercle » est exclu.** Le centre est dans le Sancerrois : Chavignol 0,8 km, Verdigny 2,0 km, Sury-en-Vaux 2,6 km, Sancerre 3,1 km (centre incertain à ± 2 km). Curiosité.

### 5.3 La forme (`A33_six_C_figure.png`)

Azimuts depuis le centre : Clermont 173° (S), Cluny 125° (SE), Cîteaux 97° (E), Clairvaux 58° (NE), Chartres 322° (NW). Reliés dans l'ordre, les cinq C forment un **arc de 211° tournant par l'est**, ouvert vers l'ouest-sud-ouest : sur une carte nord en haut, c'est un **C à l'envers (Ɔ)** ; vu par transparence (calque retourné), un C. Angles aux sommets : Cluny 143°, Cîteaux 145°, Clairvaux 110°, Chartres 38° (vers la Grande-Chartreuse) ou 83° (vers Caussade). Le 6e segment Chartres → Grande-Chartreuse (az. 128°, 471 km) coupe l'arc entre Cluny et Clermont, à 15 km de Cluny, et finit 143 km hors du cercle ; Chartres → Caussade (az. 180°) passe à l'ouest du cercle sans le couper.

Objets « façonnés par l'homme » qu'on peut y voir : un **arc** (les 4-5 C) **et sa flèche** (Chartres → Chartreuse, pointée vers Avalon) — à rapprocher de l'archer bleu de l'enluminure 8 et de l'arc-en-ciel de l'enluminure 9 ; un **G** (C barré) ; une **faucille**. Rien n'y ressemble à une épée (A30 : aucun angle à 65° hors la traversée elle-même) ni à un calice. Avec six points libres, chacune de ces lectures est au niveau du hasard ; je n'en retiens aucune. Ce que la figure établit sûrement : **la chaîne des C tourne autour d'un centre (Sancerre) et l'ultime traversée est tangente à rien** — la « combinaison des cinq C » importante (FAQ 8) est peut-être simplement leur **concyclicité**, qui fait de la chaîne un arc de cercle, c'est-à-dire un « rayon » constant (le mot « rayon » est « proche de angle » selon la FAQ 8). Je n'ai pas trouvé comment en tirer l'angle d'E11 ; A30 non plus.

### 5.4 Calque sur l'épée peinte et sur l'enluminure 11 (`a33_calque.py`)

Trois calages sur `00_parchemin_enluminures_vue_ensemble.jpg` :
1. cercle des 4 C = disque du pommeau (r = 85 px) : Cluny, Clairvaux, Chartres tombent dans le pommeau, Clermont sur la fusée, Saint-Palais sur la garde (à gauche), Avalon et la Chartreuse hors de l'épée à droite — rien ;
2. Saint-Palais = centre du pommeau, Avalon = pointe : la Chartreuse tombe sur la lame à 57 px de la pointe (trivial, elle est sur la droite), Caussade sur la lame à y = 1041 (hors fissure, y 1330-1700), tous les autres C hors de l'épée à droite ;
3. Saint-Palais = calice, Avalon = pointe : idem.
Enluminure 11 : la croix de pierres a quatre bras orthogonaux ; les cinq C forment un arc : aucune superposition possible sans choix libre. **Négatif.**

---

## 6. Ce que ce rapport change pour la solution

- `00_SOLUTION_FINALE.md` / `12` : l'épée peinte montre la face « calice + dragon », envers de la face « triquetra + croix celtique + Arthurus Pendragon » ; le pommeau peint porte 3 losanges ; la fissure n'est pas un tracé (ne pas la chercher sur le terrain) ; la demande à faire sur le Discord : photos HD du revers (pommeau, garde, ricasso, lame).
- `11` § 4 : le monastère de la Grande-Chartreuse est à **0,4 km** de la géodésique Saint-Palais → Avalon (az. 65,09° contre 65,04°), pas 6,9 km ; sa part passe de 30 % à 60 %.
- Les six C : figure tracée, pas d'objet démontrable, cercle de Sancerre confirmé ; ne rien en tirer pour l'angle.

---

## 7. Sources, limites et essais négatifs

- **FAQ** : grep des numéros du brief dans `faq_1_a_7_transcription.txt` (tous retrouvés, texte conforme) ; FAQ 8 lue par fenêtres fusionnées autour de 17 mots-clés (positions ≈ 963, 3 367, 10 297, 16 113, 20 256, 24 652, 28 583, 32 746, 34 924, 37 084, 41 691, 45 750, 48 039, 50 456, 53 248, 54 704, 67 023, 72 214 dans `faq8_guuigs.txt`).
- **Images** : seules les photos locales ont servi. Les photos HD du Puy du Fou (« roche », joaillier) et les « ultra HD » dont parle la FAQ 8 n'ont pas été téléchargées : la consigne de sécurité de cette session exige une autorisation explicite de l'utilisateur pour tout téléchargement, que le brief d'agent ne peut pas donner. La page `puydufou.com/france/fr/le-tresor-exkalibur` a été lue (texte : spinelle 6,23 ct, 3,4 kg, 124 cm, gravures celtiques « sur la lame, les éléments de la poignée et du fourreau » d'après Sonia Chiapuso) ; elle ne décrit ni calice, ni dragon, ni les deux faces. Deux recherches web n'ont rien donné de plus.
- **Essais négatifs** : (1) fissure contre 51 894 fenêtres de ruisseaux et chemins, 4 contraintes d'orientation, hasard à 10 % ; (2) extraction automatique de la fissure sur la photo (seuillage + squelette) : contaminée par les bords de la gouttière, remplacée par le tracé communautaire vérifié à l'œil ; (3) fissure comme lettre/chiffre/silhouette, 6 orientations ; (4) calque des C sur l'épée, 3 calages ; (5) calque sur l'enluminure 11 ; (6) 6e C sur le cercle des 4 C ; (7) Chartres sur le cercle ; (8) figure des C comme épée ou calice.
- **Non testé** : la fissure contre les grands cours d'eau hors emprise (Isère, Bréda, Gelon) — l'auteur exclut un tracé (04-169), et les invariances 03-059/06-161 rendent un tracé improbable ; le revers de l'épée réelle (photos manquantes) ; les 3 losanges comme « 3 » de l'enluminure 11.
- **Fragilités** : la polyligne de la fissure vient d'un tracé communautaire (données tierces) ; je l'ai confrontée à la photo `rayure_photo_guilhem.jpg` (même tronc, mêmes trois branches, mêmes excursions) mais pas re-numérisée pixel à pixel. Les coordonnées de Caussade, Caylus, Castelsarrasin sont des centres de commune (± 1 km) : leurs écarts latéraux sont donnés à cette précision.
