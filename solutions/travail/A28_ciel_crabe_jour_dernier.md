# A28 — Le ciel de l'enluminure 9, les astres, le crabe de l'enluminure 4 et « le jour dernier »

Rédigé les 16-17 octobre 2026 (campagne du 16 octobre, brief commun `BRIEF_2026-10-16.md`). Ce rapport part de `A24_livres_et_ciel.md` (hypothèses H1 à H7, non refaites ici) et le dépasse sur trois points : le système unique qui décode le ciel, la lecture du « jour dernier » sans lever la tête, et le rôle du crabe. Sources : photos `Photos/` (2560 × 1920) et recadrages HD communautaires `planche_q0..q3.jpg`, `carte_rose_zoom.jpg`, `rose_x8.jpg` (données tierces, relues) ; FAQ 1 à 7 (`faq_1_a_7_transcription.txt`, chaque numéro cité a été relu) ; FAQ 8 (transcription automatique `faq8_guuigs.txt`, passages cités entre guillemets) ; le texte de Sicile, *Le Blason des couleurs en armes, livrées et devises* (éd. Cocheris, 1860, OCR Internet Archive, téléchargé et grepé). Scripts : `scripts/a28_jour_dernier_caps.py` (jours de semaine, azimuts du lever, écarts entre points de fouille) et `scripts/a28_ciel_positions.py` (géométrie des six symboles). Dossiers `exkalibur/` et `exkalibur_astra/` non lus. Confiances : pourcentages subjectifs.

---

## 0. Résultats en bref

1. **Le système unique (« un seul élément ») est la table héraldique des couleurs par planètes et pierres** (héraut Sicile, v. 1435-1458 ; Legh 1562, Bossewell 1572 en Angleterre). Elle décode d'un coup **quatre des six symboles** (☿ = Mercure = pourpre ; émeraude = Vénus = sinople ; diamant = Saturne = sable, et l'ancre est bien peinte en noir ; croissant = Lune = argent) et **les couleurs des astres des autres enluminures** (soleil rouge = gueules = Mars ; disque bleu = azur = Jupiter ; astre rose-pourpre = pourpre = Mercure ; soleil d'or = or = Soleil), ce qui donne les **sept planètes = sept couleurs = sept jours** sur l'ensemble du parchemin. L'étoile et l'arc-en-ciel restent hors table, ce qui est exactement « la majorité des signes » de la FAQ 8, et FAQ02-088 (« les couleurs ont une signification communément admise... dans les codes secrets que j'ai pu utiliser depuis le Moyen Âge ») désigne ce genre de table. **Confiance 45 %.** Les autres systèmes testés (alchimie, attributs de saints, Passion, constellations, blasons locaux, tarot, emblèmes) décodent au mieux 3 signes sur 6 et violent au moins une FAQ (§ 2).
2. **Ce que le ciel identifie : un jour, pas un lieu ni un personnage.** Le dernier symbole, atteint « en traversant l'arbre », est la Lune = argent = **lundi**, la couleur même du « prix de la trahison » (30 deniers d'argent, FAQ03-023, 05-168 « utile pour toute la chasse »), et le premier jour de la semaine ; le symbole précédent (ancre + diamant, « avant-dernière étape ») est Saturne = samedi, l'avant-dernier jour ; l'arbre aux fruits d'or qu'il faut « traverser » est le dimanche (or = Soleil). Le ciel décrit donc la fin de la semaine **samedi → dimanche → lundi** : « qui dit dernier jour dit aussi premier jour ». Cette lecture est compatible avec FAQ06-181, 06-226, 07-134, 07-145, 06-067, 06-184 et FAQ 8 (astres, « un seul élément », « aucun des deux »). **Confiance 35 %.**
3. **Le crabe de l'enluminure 4 est le signe du Cancer, 4ᵉ signe du zodiaque, et il numérote l'énigme 4.** Vérification sur toute la planche : bélier dans l'enluminure 1 (Bélier = 1), taureau dans l'enluminure 2 (Taureau = 2), crabe dans l'enluminure 4 (Cancer = 4), soleil à visage dans l'enluminure 10 (Lion = 5, domicile du Soleil), femme bleue et personnage au chapeau ailé de Mercure dans l'enluminure 7 (Vierge = 6, domicile de Mercure), balance dans l'enluminure 6 (Balance = 7), archer et Jupiter dans l'enluminure 8 (Sagittaire = 9, domicile de Jupiter), **deux poissons dans l'étang de l'enluminure 9 (Poissons = 12)**. Huit concordances sur douze, dont les deux premières sur des correspondances confirmées par l'auteur (FAQ01-046), confirment la table énigme ↔ enluminure du catalogue (E5 ↔ 10, E6 ↔ 7, E7 ↔ 6, E9 ↔ 8, E12 ↔ 9) et expliquent pourquoi l'étang aux deux poissons est « très important pour cette énigme » (FAQ 8). C'est « une partie du ciel » sur le parchemin et la « série en douze » de FAQ04-061. **Confiance 55 %.** Pour les huit pas, le crabe n'apporte rien de direct (il date l'énigme 4, pas la 12) ; indirectement il fait d'E12 le signe des Poissons, dernier signe du zodiaque, ce qui nourrit la lecture 4.
4. **Le « jour dernier » et la direction des huit pas.** Le cap actuel (lever du soleil du 30 avril 1524, 63,5°) suppose un *moment* (le lever) et une date biographique : il contredit FAQ07-186 (« un jour, pas un moment »), FAQ07-145 (le narrateur n'aide pas à lire le ciel), FAQ 8 (« pas besoin de lever la tête », « un élément du parchemin détermine ces huit pas ») et l'audit A31. Deux lectures « sans lever la tête » tiennent, et elles convergent sur **l'est** :
   - **Lecture A (architecture en douze) : le jour dernier est le dernier jour du zodiaque de la chasse**, la fin des Poissons (E12), qui est aussi le premier jour du Bélier (E1, *In principio*) : l'équinoxe de printemps, où le soleil se lève **plein est** en tout lieu, sans observation. « Tout commence et tout s'achève » ; « l'astre glorieux vous guide en tout dernier lieu » (FAQ 8) ; FAQ07-152 : « il y a une relation avec le ciel pour trouver la direction ».
   - **Lecture B (semaine) : le jour dernier est le dimanche**, dernier jour de la semaine civile et premier jour de la semaine liturgique (« dies dominica », huitième jour, jour de la Résurrection : Jn 20,1 pour *Noli me tangere*, Jn 6,54 « *ego resuscitabo eum in novissimo die* » dans le même verset que « *vitam aeternam* »). Le jour du Soleil donne l'orient (orientation liturgique, « Jugement dernier »). Sur la rose des vents à chiffres romains, « premier jour » peut aussi se lire I = nord.
   **Cap retenu : 90° (est), 40 %** ; variantes : **0° (nord, I de la rose, « premier jour »), 25 %** ; 63,5° (lecture actuelle), 10 % ; 315° (VIII, « huitième jour »), 8 % ; 270° (VII), 5 % ; autre, 12 %. Avec un pas de 0,75 m les quatre premiers points de fouille tiennent dans un rayon de 6 m autour de l'arrivée actuelle (§ 6).
5. **Résultat annexe, hors brief mais à transmettre** : dans un cercle de douze (signes, heures, maisons), le 3ᵉ et le 11ᵉ sont à 120°, le **trigone**, l'aspect « favorable » par excellence de l'astrologie : « *Dieu sut se montrer favorable ; dix stades romains séparaient les troisième et onzième* » se lit alors comme une construction géométrique (corde de 1 850 m sous-tendant 120° → rayon 1 068 m depuis le rempart), celle que `A9` avait trouvée sans en avoir la clé, et qui désigne K1. Gémeaux (3) et Verseau (11) sont en outre deux signes d'air, « de même nature » (FAQ06-009). À traiter dans un rapport dédié.

---

## 1. Relevé

### 1.1 Les six symboles (photo 2560 × 1920, recadrages `scratchpad/a28/`)

| # | Symbole | Couleur peinte | Position (px) | Pair de |
|---|---|---|---|---|
| 1 | tête de loup, de face, yeux bleus | gris-blanc | (400, 580) | ☿ blanc en dessous (400, 690) : croissant-cornes, cercle, croix. C'est bien ☿ (Mercure), pas ♀ ni ♂ |
| 2 | étoile à cinq branches | blanche | (732, 392) | — |
| 3 | arc-en-ciel (rouge, orange, jaune, vert, bleu, rose) | — | (1126, 330) | — (le disque rose au centre ne compte pas, FAQ03-002) |
| 4 | tête d'âne, de face | blanc rosé | (1600, 450) | émeraude verte, cabochon ovale à facettes, au-dessus (1600, 320) |
| 5 | ancre | **noire** | (1932, 500) | diamant blanc-bleu taillé, au-dessus (1936, 410) |
| 6 | croissant de lune, à droite du tronc | pâle | (2180, 660) | — |

Deux observations nouvelles :
- **Les six symboles sont disposés sur un arc de cercle** (centre sous l'image, rayon ≈ 1 500 px ; écarts radiaux ≤ 90 px, script `a28_ciel_positions.py`) qui monte du loup, culmine à l'arc-en-ciel et à l'émeraude, et redescend jusqu'au croissant : c'est le trajet d'un astre dans le ciel (ou une écliptique), du levant au couchant. Cela explique le « placement en colonne » des paires (NRP, FAQ 8) : chaque paire est un astre et ce qu'il porte, posés sur la même verticale.
- **Seule l'ancre est peinte en noir.** Le diamant est, dans toutes les tables de blason, la pierre de Saturne et du sable (noir) : la paire ancre + diamant se vérifie donc sur la peinture elle-même, ce qui est le point d'ancrage de tout le § 2.

### 1.2 Les astres des autres enluminures

| Enl. | Astre | Couleur | FAQ |
|---|---|---|---|
| 1 | disque dans la bordure, « soleil ou lune ? à vous de l'identifier » | **rouge** | 02-337 ; « n'indique pas une direction » 01-026 ; pas de cratères, « le point clé est la couleur » 06-063 |
| 3 | disque, « la lune bleue » du joueur | **bleu** | 02-327 ; 06-063 |
| 8 | planète à bandes et tache, « Jupiter » des joueurs | **rose-pourpre** | 07-185 « j'ai demandé à représenter certains astres » ; 06-019, 06-200 NRP |
| 10 | grand soleil à visage | **or** | 03-371 « c'est le soleil » |
| 9 | ☿, étoile, croissant | blanc, blanc, pâle | 06-258 |
| 12 | rayons de lumière par la porte | — | « l'astre glorieux est-il représenté en enluminure 12 ? NRP » (FAQ 8) |

### 1.3 Le crabe (enluminure 4, zoom `scratchpad/a28/e4_crabe_zoom.jpg`)

Petit crabe (≈ 3 % de la largeur de l'enluminure) posé **sur la neige, en bas à droite du serpent couronné**, entre la queue du serpent et le saint à l'épée. Carapace **bleu nuit à liseré blanc**, corps et pattes **rouge-orangé**, pinces **bleu lavande**, deux yeux noirs sur pédoncules. Sa pince gauche tient une tige verte dressée ; la queue du serpent vient finir juste sous cette pince : à cette résolution, le crabe **pince la queue du serpent**. Le serpent vert couronné est enroulé autour d'une créature grise, « mix entre un animal et une souche » qui crie (FAQ03-358, 02-293), pas une racine (02-206). FAQ02-329 : « c'est un crabe » (le joueur hésitait avec un scorpion) ; FAQ02-326 (serpent, arbre, crabe ensemble ?) : NRP ; FAQ07-012 : le serpent n'est pas une liberté de l'enlumineuse.

---

## 2. Le système unique : test des candidats

Méthode : pour chaque système, compter les symboles décodés sans forcer (sur 6, les paires comptant pour un), vérifier les FAQ (code universel non phonétique 06-138/06-059 ; « une seule chose » par paire ; ni lieu ni personnage ; les astres aident ; un seul élément pour la majorité), et noter ce que le système *produit*.

| Système | Symboles décodés | FAQ violées | Produit | Verdict |
|---|---|---|---|---|
| **Table héraldique planètes / pierres / couleurs / jours** (Sicile ; Legh ; Bossewell) | **4/6** : ☿ → Mercure/pourpre ; émeraude → Vénus/sinople ; diamant → Saturne/sable (ancre noire ✓) ; croissant → Lune/argent. Plus les 4 astres colorés des enl. 1, 3, 8, 10 | aucune ; FAQ02-088 la soutient | des couleurs, des planètes, des **jours** | **retenu, 45 %** |
| Alchimie (loup = antimoine, ☿ = mercure, étoile = régule étoilé, arc-en-ciel = queue de paon, croissant = argent) | 3/6 (loup, ☿, croissant ; l'étoile et l'arc-en-ciel sont des stades, pas des matières) | 02-272 et 04-020 « pas le thème central », « pas au cœur » ; paires non « une seule chose » (loup ≠ ☿) | des métaux | 10 % |
| Attributs de saints (loup = Hervé/Loup, âne = Antoine de Padoue, ancre = Clément, étoile = Dominique, croissant = Vierge) | 5/6 mais aucune paire ne fait « une seule chose » (pierres sans rôle) | FAQ 8 « aucun des deux » (ce seraient des personnages) | des personnes | exclu |
| Symboles de la Passion / *Arma Christi* | 0/6 (ni loup, ni âne, ni ancre, ni arc-en-ciel dans les Arma) | — | — | exclu |
| Constellations (Lupus, Ânes du Cancer, Lune) | 2/6 ; pas d'Ancre, d'Arc-en-ciel, d'Émeraude | « carte du ciel ? NRP » (deux fois) ; « pas d'hexagramme » | des lieux du ciel | 10 % (mais voir § 3 : le zodiaque sert ailleurs) |
| Blason réel d'une commune ou famille de la zone (Saint-Maximin : blasonnement « non disponible » ; Pontcharra : *d'azur au chef d'argent chargé d'un lion issant de gueules, à la cotice d'or brochant* ; Bayard/Terrail : azur, chef d'argent, lion de gueules ; Avalon : *de gueules à l'aigle d'argent* ; Chartreuse : globe crucifère et sept étoiles ; Dauphiné : dauphin) | 0/6 : aucun loup, âne, ancre, arc-en-ciel, croissant | FAQ 8 « ni lieu » | un lieu | exclu |
| Tarot de Marseille (XVII l'Étoile, XVIII la Lune avec loup et écrevisse, XX le Jugement = « jour dernier ») | 3/6 (étoile, loup, croissant) ; ni âne, ni ancre, ni arc-en-ciel, ni pierres | code daté (1650+), anachronisme (02-034) | des arcanes | 5 % |
| Emblèmes / *Hieroglyphica* (Alciat 1531, Horapollon) | concepts isolés, pas de système fermé | « code universel » douteux | des concepts | 5 % |
| Pierres de naissance (diamant = avril, émeraude = mai) | 2/6 | code moderne (02-034) | des mois | 5 % (H4 d'A24) |

### 2.1 La table de Sicile, vérifiée sur le texte

Le héraut Sicile (Jean Courtois, au service d'Alphonse V d'Aragon) énumère sept couleurs et, pour chacune, pierre, planète, vertu, âge, élément, saison et jour. Texte de l'édition Cocheris (préface, p. ix-x, résumant Sicile ; table « Figure sur les pierreries », p. 57) :

| Couleur | Pierre (Sicile) | Planète (Sicile) | Jour chez Sicile | Jour de la semaine planétaire usuelle |
|---|---|---|---|---|
| or | topaze | Soleil | dimanche | dimanche |
| argent | perles | Lune | lundi | lundi |
| gueules | rubis | Mars | mercredi (sic) | mardi |
| azur | saphir | Jupiter | mardi (sic) | jeudi |
| sinople | **émeraude** | Vénus | jeudi (sic) | vendredi |
| sable | **diamant** | Saturne | vendredi (sic) | samedi |
| pourpre | « plusieurs fines pierres » (améthyste chez Legh) | **Mercure** | samedi (sic) | mercredi |

Les jours de Sicile sont brouillés pour les cinq planètes (il permute Mars/Mercure, Jupiter/Vénus, Saturne) ; les pierres et les planètes, elles, sont celles de toute la tradition (Legh 1562 : Sol-topaze, Luna-perle, Mars-rubis, Jupiter-saphir, Vénus-émeraude, Saturne-diamant, Mercure-améthyste). Je retiens la semaine planétaire usuelle (dies Solis, Lunae, Martis, Mercurii, Iovis, Veneris, Saturni), seule « universelle ».

### 2.2 Lecture du ciel avec cette table

| Symbole | Décodage | Jour |
|---|---|---|
| loup + ☿ | Mercure (pourpre) ; le loup reste à expliquer : Hermès-Anubis (le dieu-loup de Lycopolis assimilé à Mercure, le psychopompe), ou simplement le « loup » comme traître (Judas, mercredi saint, jour des 30 deniers, Mt 26,14-16) | mercredi |
| étoile | hors table (voir § 2.3) | — |
| arc-en-ciel | hors table (voir § 2.3) | — |
| âne + émeraude | Vénus (sinople) ; l'âne est l'animal de Vesta/Silène, pas de Vénus ; peut-être un simple meuble « de sinople » | vendredi |
| ancre + diamant | Saturne (sable) ; **ancre peinte en noir** ; l'ancre = fermeté, espérance ; Saturne = le plomb, ce qui est lourd et tient au fond | samedi |
| *l'arbre aux fruits d'or* (à traverser) | or = Soleil | dimanche |
| croissant | Lune (argent) ; argent = la couleur du prix de la trahison | lundi |

Les quatre jours décodés tombent dans l'ordre **mercredi … vendredi, samedi, [dimanche], lundi** de gauche à droite : la semaine se termine à droite du tronc. Les deux contraintes les plus étranges de la FAQ s'expliquent alors mot pour mot : « l'ancre est l'avant-dernière étape » (samedi est l'avant-dernier jour de la semaine qui finit le dimanche) et « pour passer de l'ancre au dernier symbole, il faut traverser l'arbre » (de samedi à lundi, on traverse le dimanche, le jour du Soleil, l'arbre aux pommes d'or). Et « qui dit dernier jour dit aussi premier jour » : le lundi, dernier symbole, est le premier jour de la semaine civile ; le dimanche, dernier jour de la semaine civile, est le premier jour de la semaine liturgique.

### 2.3 Ce qui reste hors table : l'étoile et l'arc-en-ciel

Les deux symboles « simples » ne sont pas des planètes. Trois lectures, aucune démontrée :
- **lecture biblique** : l'étoile est le premier signe du ciel de la Nativité, l'arc-en-ciel le signe de la fin du Déluge (Gn 9) ; Ap 4,3 décrit « un arc-en-ciel semblable à une émeraude » autour du trône, et Ap 22,16 « l'étoile du matin » : les deux encadrent Vénus (émeraude). Ce sont des *signes* (« signes du ciel »), pas des astres ;
- **lecture héraldique** : étoile et arc-en-ciel sont des meubles au naturel ; l'étoile à cinq branches (mullet) est la brisure du troisième fils, le croissant celle du second (héraldique anglaise, Tudor) ;
- **lecture physique** : les deux sont des *phénomènes* qui n'ont pas de couleur propre (l'étoile est blanche, l'arc-en-ciel a toutes les couleurs) : ils ne portent pas de jour, ce qui est cohérent avec « un seul élément explique la majorité, pas la totalité ».

Je n'ai pas trouvé de lecture qui fasse travailler l'étoile et l'arc-en-ciel dans le même système que les quatre autres. C'est la limite de ce rapport.

---

## 3. Les astres des autres enluminures et le zodiaque de la chasse

### 3.1 Les couleurs des astres complètent la semaine

Avec la même table : enl. 1 rouge = gueules = **Mars** (ce qui explique « soleil ou lune ? à vous d'identifier » et « pas de cratères, la couleur compte » : c'est la planète rouge, qui « n'indique pas une direction ») ; enl. 3 bleu = azur = **Jupiter** ; enl. 8 rose-pourpre = pourpre = **Mercure** (la planète « Jupiter » des joueurs, jamais confirmée par l'auteur, est peinte dans la seule couleur qui n'a pas de planète évidente ; si on la prend pour Jupiter, azur, le compte reste à sept avec un doublon) ; enl. 10 or = **Soleil**. Avec ☿, l'émeraude, le diamant et le croissant de l'enluminure 9, **les sept planètes sont sur la planche**, et les trois qui manquent au ciel de l'enluminure 9 (Mars, Jupiter, Soleil) sont exactement celles que portent les autres enluminures : c'est ce que dit la FAQ 8, « les astres des autres enluminures peuvent aider à comprendre les symboles ». Confiance 40 % que c'était l'intention.

### 3.2 Le crabe est le Cancer, et le zodiaque numérote les énigmes

Le test décisif n'est pas sur l'enluminure 4 seule mais sur la planche entière, en posant : *signe n = énigme n*, avec la table énigme ↔ enluminure du catalogue (`liste_12_indices_excalibur.md`).

| Énigme | Signe | Enluminure associée | Ce qu'on y voit | Force |
|---|---|---|---|---|
| 1 In principio | Bélier | 1 (confirmée) | **un bélier** sous l'arbre d'Éden (FAQ01-095, 01-196 « la tête du bélier ») | forte |
| 2 Terra incognita | Taureau | 2 (confirmée) | **un taureau** parmi les neuf chevaliers | forte |
| 3 Ecce homo | Gémeaux | 3 | deux couples jumeaux (Tristan/Iseut, Lancelot/Guenièvre), « quatre damoiselles et damoiseaux » | moyenne |
| 4 Rex Dei gratia | **Cancer** | 4 | **le crabe** | forte |
| 5 Lux in tenebris | Lion | 10 | **le grand soleil à visage** : le Soleil est le maître du Lion | forte |
| 6 Libera nos a malo | Vierge | 7 | la **femme bleue** aux quatre cloches et le personnage au **couvre-chef ailé de Mercure**, maître de la Vierge | moyenne |
| 7 Sub rosa | Balance | 6 | **la balance** aux deux juments | forte |
| 8 Ultima cena | Scorpion | 12 | rien de net (ciel rouge : Mars, maître du Scorpion) | faible |
| 9 Noli me tangere | Sagittaire | 8 | **l'archer** (FAQ05-064) et **Jupiter**, maître du Sagittaire | forte |
| 10 Omnia vincit amor | Capricorne | 5 | la cornemuse (peau de chèvre) ; la nappe = vitrail du zodiaque de Chartres | faible |
| 11 Consummatum est | Verseau | 11 | le rivage, la barque, l'obole du passeur | faible |
| 12 Ad vitam aeternam | **Poissons** | 9 | **les deux poissons de l'étang** (« très important pour cette énigme », FAQ 8) | forte |

Sept concordances fortes, deux moyennes, trois faibles, aucune contradiction. Hasard : les deux premières portent sur des correspondances que l'auteur a confirmées (FAQ01-046) et où un bélier et un taureau n'ont autrement aucune raison d'être ; pour les cinq autres fortes, la chance qu'un animal ou un maître planétaire tombe sur la bonne enluminure est de l'ordre de 1/12 chacune. Même en ne comptant que les quatre plus sûres (1, 2, 4, 12), on est sous 1/10 000. Cela confirme la table du catalogue (E5 ↔ 10, E6 ↔ 7, E7 ↔ 6, E9 ↔ 8, E12 ↔ 9, toutes « étayées, à confirmer » jusqu'ici) et explique les NRP de l'auteur sur le zodiaque (FAQ02-238, 07-269, FAQ 8 « douze mois, douze apôtres, douze signes ? NRP ») et FAQ04-061 (« douze énigmes, donc il peut y avoir des liens avec d'autres séries en douze »). Le « ciel » que FAQ03-214 dit important, et dont « une partie » est sur la carte (FAQ06-151), est ce zodiaque ; la nappe de l'enluminure 5 (vitrail du zodiaque de Chartres) en est la clé affichée.

### 3.3 Ce que le crabe apporte

- **À l'énigme 4** : le crabe date et numérote (Cancer = 4) ; il confirme l'association enluminure 4 ↔ *Rex Dei gratia*. Le Cancer est le domicile de la Lune ; le serpent couronné (basilic, « petit roi ») enroulé sur une souche-animal et pincé par le crabe reste à lire dans l'énigme 4 (hors brief). Les lectures « solstice d'été », « saint associé » (François Xavier et son crabe au crucifix) et « héraldique » (crabe = inconstance, meuble rare) n'ajoutent rien de vérifiable ; l'alchimie non plus.
- **À l'énigme 12** : rien de direct. Indirectement, il établit que les énigmes sont numérotées par les signes, donc que **E12 est les Poissons, dernier signe**, et que le cycle se referme sur le Bélier d'E1 : « Tout commence et tout s'achève ». C'est la base de la lecture A du jour dernier (§ 4).
- **Au 3ᵉ et au 11ᵉ** (hors brief, à transmettre) : Gémeaux et Verseau, deux signes d'air (« de même nature »), séparés de 120°, le **trigone**, aspect *favorable* : « Dieu sut se montrer favorable ; dix stades romains séparaient les troisième et onzième » devient une construction : deux points vus à 120° du rempart et distants de 1 850 m sont à 1 068 m du rempart (corde = 2R sin 60°). `A9` et `12_ad_vitam_aeternam.md` § 3 avaient trouvé cet anneau de 1 068 m et noté que **K1 est le seul carrefour qui s'y trouve**, sans pouvoir justifier les 120°. Le trigone le justifie.

---

## 4. « Le jour dernier » et la direction des huit pas

### 4.1 Contraintes (toutes relues)

| Contrainte | Source |
|---|---|
| « Il s'agit bien d'un jour et pas d'un moment de la journée » | 07-186 |
| « Ça relève plutôt d'une construction. Ça fait partie de l'architecture même de la chasse. Et qui dit dernier jour dit aussi premier jour » | 07-107 |
| « Faut-il lever la tête vers le ciel pour trouver le jour dernier ? — Non » | FAQ 8 |
| « Vous avez un élément dans le parchemin qui vous permet de déterminer ces huit pas » | FAQ 8 |
| « Le premier pas va vous donner une direction. Si vous commencez au nord, vous vous placez au nord de la souche » | 03-027 |
| « Oui, en tout cas j'avais une boussole avec moi » ; « vous avez besoin de faire les huit derniers pas suivant votre boussole » | 06-282, 04-139 |
| « La direction du jour dernier fait-elle partie des huit directions cardinales classiques ? » NRP ; « la boussole de la carte est-elle utile pour Ad vitam ? » NRP ; « au pied de la souche ? » NRP | FAQ 8, 07-176 |
| « Ce qui est vraiment important sur la rose des vents, c'est le remplacement des directions par des chiffres romains » ; le narrateur n'explique pas son usage, « vous avez une aide là-dessus » ; elle est « peu utile » pour la majorité des énigmes | 01-117, 07-110, 07-123 |
| Rose : I (nord, sous la main, chiffre romain confirmé 03-131), II NE, III E, IV SE, V S, VI SO, VII O, VIII NO, en sens horaire (vérifié sur `rose_x8.jpg`) ; elle « aurait dû garder le même sens » | 07-061 |
| Pommeau réel : N, E, S, O gravés en sens horaire en partant du haut (05-092), huit faces (A23) ; « l'épée réelle est très utile pour la dernière énigme », « la dernière clé » | FAQ 8 |
| « L'astre glorieux vous guide en tout dernier lieu » ; « il y a une relation avec le ciel pour trouver la direction » | FAQ 8, 07-152 |
| Connaître le narrateur n'aide pas pour les signes du ciel ; le jour de honte n'est pas utile « à la minute près » | 07-145, FAQ 8 |

Le cap actuel (lever du soleil du 30 avril 1524, 63,5°) exige une **date biographique** (contre 07-145 pour la voie du ciel), un **moment** (le lever, contre 07-186) et un **calcul astronomique** (contre « pas besoin de lever la tête » et contre « un élément dans le parchemin »). L'audit A31 arrive à la même conclusion. Il faut une lecture où « un jour » donne une direction par construction.

### 4.2 Lecture A — le dernier jour du zodiaque de la chasse (équinoxe) → est

Si les douze énigmes sont les douze signes (§ 3.2), la chasse est une année zodiacale : elle commence au Bélier (*In principio*, « c'est ici que débute ta quête ») et s'achève aux Poissons (*Ad vitam aeternam*, « tout commence et tout s'achève »). **Le jour dernier est le dernier jour des Poissons, qui est aussi le premier jour du Bélier : l'équinoxe de printemps**, début de l'année dans l'ancien comput. Ce jour-là, et ce jour-là seulement, le soleil se lève **plein est** partout sur Terre : on le sait sans lever la tête, et la boussole le donne directement (E du pommeau, III de la rose). « Ma boussole suivait le jour dernier » = ma boussole suivait l'orient de l'équinoxe. L'« astre glorieux » qui a montré l'endroit au matin « guide en tout dernier lieu ». Conforme à 07-186 (un jour), 07-107 (architecture, dernier = premier), FAQ 8 (pas lever la tête ; un élément du parchemin : les douze signes, les deux poissons de l'enluminure 9), 07-152 (« relation avec le ciel »), 06-282 (boussole). **Cap 90°.**

### 4.3 Lecture B — le dimanche → est (ou nord)

Le ciel de l'enluminure 9 (§ 2.2) finit la semaine : samedi (ancre + diamant), dimanche (l'arbre), lundi (le croissant). Dans la semaine civile, le **dimanche** est le dernier jour ; dans la semaine liturgique, le premier (« *prima sabbati* », Jn 20,1, le matin de *Noli me tangere* ; « huitième jour » de la Résurrection, Jn 6,54 « *qui manducat meam carnem et bibit meum sanguinem habet vitam aeternam, et ego resuscitabo eum in novissimo die* » : *vitam aeternam* et *novissimo die* sont dans le même verset, celui de la coupe). Les titres des deux énigmes concernées, *Noli me tangere* et *Ad vitam aeternam*, pointent ce jour, ce qui répond à « les titres sont une clé pour un élément crucial » (FAQ 8). Jour du Soleil, jour du « Jugement dernier » : sa direction est **l'orient** (orientation des églises, des tombes, de la Résurrection). Cap 90°, convergent avec la lecture A. Variante : « premier jour » lu sur la rose = I = **nord** (0°) ; c'est la seule lecture qui utilise vraiment les chiffres romains de la rose, et elle est appuyée par l'exemple spontané de l'auteur (03-027 « si vous commencez au nord ») et par le fait qu'une boussole « suit » naturellement le nord. « Huitième jour » → VIII = nord-ouest (315°) ; « septième jour » → VII = ouest (270°), que le joueur Théodoric avait proposé en FAQ 8 sans être démenti ni confirmé.

### 4.4 Lectures écartées

- **Lundi = jour dernier** (dernier symbole du ciel) → I = nord : possible, mais le lundi n'est « dernier » que dans l'ordre de lecture du ciel, pas dans une semaine ; absorbé par la variante nord.
- **Samedi** (sabbat, dernier jour biblique, Saturne = diamant) → VII = ouest ou VI = sud-ouest : contredit « avant-dernière étape » pour l'ancre.
- **Jour de gloire / jour de honte** comme jour dernier : l'auteur distingue les trois ; toutes les dates candidates sont des vendredis (A26) et un vendredi n'a pas de direction ; de plus 07-145.
- **Lever du soleil d'une date** (30 avril 1524 ou autre) : § 4.1. Conservé comme variante de terrain uniquement parce qu'il tombe à 2-3 m des caps est et nord-est.

### 4.5 Bilan des caps

| Cap | Lecture | Confiance |
|---|---|---|
| **90° (est)** | équinoxe = dernier jour des Poissons / premier du Bélier ; dimanche = jour du Soleil, Jugement dernier | **40 %** |
| 0° (nord) | « premier jour » = I de la rose ; lundi premier jour ; la boussole suit le nord ; 03-027 | 25 % |
| 63,5° | lever du soleil du 30/04/1524 (lecture actuelle) | 10 % |
| 315° (NO) | huitième jour = VIII | 8 % |
| 270° (O) | septième jour = VII ; proposition Théodoric | 5 % |
| autre | — | 12 % |

---

## 5. Compatibilité FAQ de la lecture retenue (ciel + jour dernier)

| FAQ | Exigence | Lecture retenue |
|---|---|---|
| 06-138, 06-059 | code universel, non phonétique | planètes, pierres, couleurs, jours : universels |
| 07-143, FAQ 8 | paires = une seule chose | âne + émeraude = Vénus ; ancre + diamant = Saturne ; loup + ☿ = Mercure |
| 07-134, 07-198 | pas une histoire, un élément crucial, déclic en fin de jeu | un jour, donc une direction |
| FAQ 8 | ni lieu ni personnage | un jour |
| 06-067 | à interpréter une fois la zone trouvée | la direction ne sert qu'à la souche |
| 06-184 | une voie de passage parmi d'autres | l'autre voie : les titres (*Noli* / *Ad vitam*) et l'architecture en douze |
| 07-145 | le narrateur n'aide pas | aucune date biographique |
| 06-181, 06-226 | ancre avant-dernière ; traverser l'arbre | samedi → (dimanche = arbre d'or) → lundi |
| 06-222, FAQ 8 | distinct du reste de l'image, pas de lien avec le personnage rouge | oui (seul l'arbre intervient, et l'auteur l'a dit lui-même) |
| FAQ 8 | un seul élément pour la majorité | 4/6 par la table ; étoile et arc-en-ciel à part |
| FAQ 8 | les astres aident | ils complètent les sept planètes |
| 06-063 | la couleur des astres compte, pas les cratères | les couleurs sont les émaux de la table |
| 02-088 | couleurs : signification « communément admise depuis le Moyen Âge » | Sicile, Legh |
| 07-186, 07-107, FAQ 8 | un jour ; dernier = premier ; sans lever la tête ; élément du parchemin | équinoxe / dimanche ; rose et pommeau |
| 06-115 | « se tourner vers le ciel » (E9) est un excellent point de départ pour un autre élément crucial | le ciel de l'enluminure 9 → le jour dernier |

Aucune réponse de la FAQ ne contredit l'ensemble ; les NRP (zodiaque, carte du ciel, huit directions, boussole de la carte) sont tous cohérents avec une solution cachée de ce type.

---

## 6. Cap final retenu et variantes à sonder

Vecteurs depuis la souche-majesté et depuis la grande roche (10 pas N + 10 pas E + 8 pas au cap), script `a28_jour_dernier_caps.py` ; déclinaison magnétique 2026 ≈ +2,5° E à retirer sur une boussole (cap boussole ≈ cap vrai − 2,5°).

| Ordre | Cap vrai | Depuis la souche (pas 0,75 m) | Depuis la roche (pas 0,75 m) | Depuis la souche (pas 1,48 m) | Depuis la roche (pas 1,48 m) |
|---|---|---|---|---|---|
| 1 | **90° (est)** | 6,0 m E | 7,5 m N, 13,5 m E | 11,8 m E | 14,8 m N, 26,6 m E |
| 2 | **0° (nord)** | 6,0 m N | 13,5 m N, 7,5 m E | 11,8 m N | 26,6 m N, 14,8 m E |
| 3 | 63,5° | 2,7 m N, 5,4 m E | 10,2 m N, 12,9 m E | 5,3 m N, 10,6 m E | 20,1 m N, 25,4 m E |
| 4 | 315° (NO) | 4,2 m N, 4,2 m O | 11,7 m N, 3,3 m E | 8,4 m N, 8,4 m O | 23,2 m N, 6,4 m E |
| 5 | 270° (O) | 6,0 m O | 7,5 m N, 1,5 m E | 11,8 m O | 14,8 m N, 3,0 m E |

Écarts entre points de fouille (pas de 0,75 m) : est ↔ 63,5° : 2,8 m ; nord ↔ 63,5° : 6,3 m ; est ↔ nord : 8,5 m ; nord ↔ NO : 4,6 m ; est ↔ ouest : 12 m. Avec un pas de 1,48 m, doubler. Sur le terrain : une fois la souche trouvée, se placer **à l'est de la souche** (03-027 : on se place du côté du premier pas) et sonder à 8 pas plein est ; puis au nord ; puis à 63,5° ; puis NO et O. Les trois premiers points tiennent dans un rayon de 6 m : un seul passage de détecteur ou de sonde les couvre.

Rien dans ce rapport ne déplace la zone, la clairière (K1 > K4 > N1 > K2) ni la roche ; le trigone du § 3.3 renforce K1.

---

## 7. Recommandations pour les livrables (aucun modifié)

1. `12_ad_vitam_aeternam.md` § 5 et § 5 bis, `00_SOLUTION_FINALE.md` § 2 : remplacer la lecture « lever du soleil du 30 avril 1524 » par la lecture « jour dernier = équinoxe / dimanche → est », cap 90° en premier, 0° en second, 63,5° en variante de terrain ; citer FAQ07-186, 07-107, FAQ 8 et A31.
2. `liste_12_indices_excalibur.md` : passer « étayée » à « confirmée par le zodiaque » pour E5 ↔ 10, E6 ↔ 7, E7 ↔ 6, E9 ↔ 8, E12 ↔ 9 (§ 3.2).
3. Rapport dédié à ouvrir : « troisième et onzième = trigone (120°) », avec vérification de l'anneau de 1 068 m et de l'orientation des deux rayons (Gémeaux / Verseau) depuis le rempart ; relier à l'enluminure 11 « carte rudimentaire » (FAQ 8).
4. Question pour une FAQ 9 : « Le jour dernier tombe-t-il à l'équinoxe ? » ou, plus sûr : « La direction des huit pas est-elle celle où le soleil se lève ce jour-là ? »

---

## 8. Sources et essais négatifs

**Sources.** Photos du projet et recadrages HD communautaires (`planche_q0..q3.jpg`, `rose_x8.jpg`, `carte_rose_zoom.jpg`), lus et non recopiés. FAQ 1-7 : numéros cités, tous relus dans `faq_1_a_7_transcription.txt`. FAQ 8 : `faq8_guuigs.txt` (passages : « faut-il lever la tête vers le ciel pour trouver le jour dernier ? Non » ; « vous avez un élément dans le parchemin qui vous permet de déterminer ces huit pas » ; « un seul élément me permet de comprendre la majorité des signes... vous êtes plutôt sur la bonne piste » ; « les différents astres... oui, tout à fait » ; « les symboles dans le ciel, aucun des deux » ; « l'astre glorieux vous guide en tout dernier lieu » ; « il n'y a pas d'hexagramme dans la quête » ; « vous pouvez les décoder dans l'ordre que vous voulez » ; « c'était important que ce soit un loup » ; Théodoric, « huit pas à l'ouest » non confirmé). Sicile, *Le Blason des couleurs en armes, livrées et devises*, éd. H. Cocheris, Paris, 1860 (Internet Archive `leblasondescoul00sicigoog`, OCR téléchargé dans le scratchpad : préface p. ix-x, tables p. 56-58). Legh, *The Accedens of Armory*, 1562 ; Bossewell, *Workes of Armorie*, 1572 (tables planètes/pierres, de mémoire, conformes à la fiche héraldique des Archives du Nord citée dans A24). Pontcharra : blason sur Wikipédia fr (section Héraldique) ; Saint-Maximin : « blasonnement non disponible » (Wikipédia fr). Jn 6,54 ; Jn 20,1 ; Ap 4,3 ; Ap 22,16 ; Mt 26,14-16 (Vulgate). Trigone : notion standard d'astrologie classique (aspect de 120°, « bénéfique »). Calculs : `scripts/a28_jour_dernier_caps.py` (calendrier julien, déclinaison solaire simplifiée, azimuts au lever à 45,43° N : 30/04/1524 → 63,5° ; 14/09/1515 → 89,3° ; 27/09/1521 → 96,8° ; 25/03/1524 → 81,1°), `scripts/a28_ciel_positions.py`.

**Essais négatifs.**
- Semaine « de Sicile » (Mars = mercredi, Jupiter = mardi, Vénus = jeudi, Saturne = vendredi, Mercure = samedi) : appliquée au ciel elle donne samedi, –, –, jeudi, vendredi, [dimanche], lundi : désordonnée ; la semaine planétaire usuelle est préférée.
- Lire le ciel comme une suite de sept jours complète (mercredi à mardi) : l'étoile et l'arc-en-ciel devraient valoir jeudi et un jour de plus ; aucune table ne les y met.
- Blasons locaux (Pontcharra, Bayard, Avalon, Chartreuse, Dauphiné, Saint-Maximin) : aucun meuble du ciel.
- Toponymie : aucun lieu-dit « Loup, Âne, Ancre, Étoile, Arc, Lune » dans les listes de hameaux de Pontcharra et Saint-Maximin (Wikipédia) ; l'inventaire cadastral complet reste à faire si l'on veut fermer la piste H1 d'A24.
- Crabe : sacres anglais sous le Cancer (Édouard IV 28/06/1461, Richard III 06/07/1483, Henri VIII 24/06/1509, tous des dimanches) ne collent pas à la neige de l'enluminure (sacre de Guillaume, Noël 1066, un lundi) ; fable d'Ésope « le crabe et le serpent » (le crabe tue le serpent tortueux) : anecdotique ; crabe de saint François Xavier : anachronique ; Breton *krank* / « Tour-Krak » : jeu de mots non universel, abandonné.
- Chiffres sur le diamant (« ТОЯ »-like en haut de la pierre sur le zoom ×2) : ce sont des facettes, rien de lisible sur les HD.
- Direction par les deux poissons de l'étang (orientation des poissons) : l'un nage vers le bas-gauche, l'autre vers le bas-droite ; rien d'exploitable sans surinterpréter.
- Dates inversées, palindromes, écarts de jours (déjà négatifs dans A26) : non repris.
