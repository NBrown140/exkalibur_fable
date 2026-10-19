# A60 — L'épée, « dernière clé » pour trouver la clairière ?

Rédigé le 19 octobre 2026. Question posée : la FAQ 8 dit que « là était la dernière clé » annonce une dernière intuition, cruciale pour trouver la clairière, et que l'astre glorieux ne guide « qu'en tout dernier lieu », après le retour de l'épée (rapport A55). Or notre méthode trouve la clairière sans l'épée. Ce rapport cherche comment l'épée (peinte ou réelle) pourrait désigner la clairière depuis le chemin de rempart de la tour d'Avalon, et mesure le hasard de chaque essai.

Sources lues : A55 (en entier), A52 (branche `claude/peaceful-pasteur-99cfef`, lecture seule), A33, A22, A23, A10, § IV et V de `00_SOLUTION_FINALE.md` (main) ; FAQ 1-7 (`faq_1_a_7_transcription.txt`, recherche sur « épée », « pommeau », « boussole », « lame », « clairière », « jonction », « rempart », « astre ») ; FAQ 8 (`faq8_wrapped.txt`, **lue en entier**) ; photos `00_parchemin_enluminures_vue_ensemble.jpg` (version d'origine 1920 × 2560, celle des mesures d'A33) et `epee_reelle_puydufou_grand_plan.jpg`. Données terrain déjà sur disque : BD TOPO (routes, ruisseaux, bâtiments, téléchargés le 19 octobre pour A50) et MNT LiDAR HD 0,5 m d'A51. Une recherche web sur les portes de l'enceinte de 1266 (« Rachestia », « Dreytaz ») n'a rien donné. Dossiers `exkalibur` et `exkalibur_astra` non ouverts.

Scripts (`travail/scripts/`) : `A60_commun.py` (carrefours, ruisseaux, bâtiments, visibilité LiDAR), `A60_essais.py` (rayons et points, taux de hasard ; résultats dans `A60_resultats.json`), `A60_complements.py` (autres origines, épée posée sur le rayon du soleil, croisées en croix), `A60_figure.py` (figure `A60_rayons_epee.png`).

## 0. Résultat en bref

1. **L'auteur a fermé d'avance la piste géométrique.** À la question « ai-je raison de vouloir tracer une épée en sortant de *Consummatum est* ? », il répond (FAQ 8) : « Non. Non, vous n'aurez pas besoin de tracer une épée. » S'y ajoutent quatre réponses antérieures : pas besoin de faire un calque de l'épée (04-169), ses dimensions ne comptent pas (03-151), elle aurait pu être orientée autrement (04-180), sa place sur les enluminures ne compte pas (06-289). Poser l'épée peinte à l'échelle du terrain, piste (a), va donc contre la lettre des FAQ.
2. **Aucune direction ni aucune pose de l'épée ne désigne une clairière candidate au-dessus du hasard.** J'ai testé 29 directions tirées de l'épée depuis la tour : pommeau-boussole, rose de la carte, lame, garde d'E1, garde d'E7, ultime traversée prolongée, axe peint, ombres de l'épée-gnomon. Sept passent à 40 m ou moins d'un carrefour éligible, contre 7,8 attendus par hasard. **Aucune ne passe par K1, K2, K4 ou N1** (0,7 attendu). J'ai aussi posé l'épée peinte sur le terrain, à quatre échelles, trois orientations et deux ancrages, soit 138 points : 1 tombe à 75 m ou moins d'un carrefour éligible (1,7 attendu), aucun sur K1, K2, K4 ou N1. Déplacer l'origine sur la Rue du Rempart ou sur quatre « portes » fictives à 100 m de la tour ne change rien : 5 à 8 directions touchent un carrefour, pour environ 8 attendues, et aucun candidat nommé.
3. **Quatre coïncidences, toutes au niveau du hasard ou contraires au reste de l'énigme** (§ 4) :
   - La lame d'E1 (352,9°) passe à 35 et 62 m de la seule vraie croisée en croix du jeu de carrefours éligibles. Elle est dans la plaine de l'Isère, au nord, sur le ruisseau du Coisetan, 135 m sous la tour. Probabilité d'un hasard : 15 à 20 %.
   - Le pommeau, lu « S côté lame », et l'épée peinte (174°) visent le sud, vers K6 et le ruisseau du Papet.
   - Depuis la Rue du Rempart, l'ultime traversée prolongée passe à 32 m de K3 (93 m si l'on part de la tour).
   - Une épée longue de dix stades, couchée sur le rayon du soleil de 9 h, met le début de sa fissure à 67 m de K1 et sa pointe à 36 m de N1. Mais 24 % des directions qui traversent déjà plusieurs carrefours en font autant.
4. **Le pommeau-boussole et la rose ne désignent pas la clairière.** Le sud-est (135°) passe à 150 m de K1 et à 70 m de K4, hors tolérance. Lire les « troisième et onzième » comme des stries du pommeau donne 21-23° et 76-83° : rien vers le ravin. La FAQ07-156 dément d'ailleurs cette lecture (les 3e et 11e ne font pas partie d'un ensemble de 52), comme la FAQ 8 pour la rose de la carte.
5. **Lectures non géométriques.** Elles restent les seules compatibles avec les FAQ (§ 5) :
   - **Le rempart** (35 %) : l'épée est la ligne des gardes, et sa troisième pose (l'ultime traversée) mène au rempart. C'est la lecture d'A55 § 4.3. L'« intuition » servirait à trouver le point de départ d'où l'on voit la clairière. L'auteur a d'ailleurs hésité en répondant (« pour pouvoir trouver la… euh, le, le, la clairière »).
   - **L'épée-gnomon** (15 %) : l'épée revenue dans son rocher, au rempart, devient le style d'un cadran solaire. Elle donne l'idée que les « troisième et onzième » sont des heures du soleil. C'est exactement ce qu'utilise notre méthode. Les ombres elles-mêmes ne mènent à rien.
   - **L'épée-boussole** (10 %) : on lit des caps depuis le rempart, et l'outil de lecture est le pommeau gravé N, E, S, O.
   - **Autre chose, non vue** : 40 %.
   
   Aucune de ces lectures ne départage K1, K2, K4 et N1.
6. **Verdict.** Le manque relevé par A55 n'est pas comblé par une construction. Probabilité qu'une construction géométrique de l'épée, depuis le rempart, désigne la clairière : **≤ 5 %**. Probabilité que la « dernière intuition » soit conceptuelle et déjà contenue dans notre méthode (rempart, ou heures solaires) : environ 50 %. Aucun pourcentage de 00 ne doit monter ; le classement K1, K4, N1, K2 n'a pas à changer.

![Rayons de l'épée](A60_rayons_epee.png)

*Directions tirées de l'épée depuis la tour (traits pleins), et rayon du soleil de la 3e heure de 00 (tirets bleus). Points noirs : carrefours éligibles (ruisseau à 80 m au plus, bâtiment à 150 m au moins, 300 à 2 600 m de la tour). Les quatre candidats du vallon (K1, K2, K4, N1) sont tous sur le rayon du soleil, aucun sur un rayon de l'épée.*

## 1. Ce que dit l'auteur

FAQ 8 citée d'après la transcription automatique (`faq8_wrapped.txt`, numéro de ligne) ; FAQ 1-7 d'après la transcription numérotée.

| Réf. | Réponse | Portée pour la clairière |
|---|---|---|
| **FAQ 8, l. 41** | « Ai-je raison de vouloir tracer une épée en sortant de *Consummatum est* ? » → « Non. Non, vous n'aurez pas besoin de tracer une épée. » | **Exclut de reposer l'épée** (peinte, réelle ou celle d'E1) après l'arrivée au rempart |
| **FAQ 8, l. 91** | « Là était la dernière clé » : un code crypto, deux clés ? → « une dernière idée, une dernière intuition qui sera cruciale, en effet, pour pouvoir trouver la… euh, le, le, la clairière » | Une **idée**, pas un code. L'hésitation laisse un doute sur l'objet visé (le lieu, le rempart, le chemin ?) |
| FAQ 8, l. 103-104 | après le retour de l'épée, le pommeau a-t-il un rôle ? → « l'épée est la dernière clé » ; pommeau, garde, ricasso ou lame, il ne précise pas ; « rôle crucial à jouer à toute fin du jeu » | À toute fin : plutôt les huit pas (boussole) que la clairière |
| FAQ 8, l. 176 | l'astre guide-t-il avant ou après le retour de l'épée ? → « en tout dernier lieu » | Ordre : épée, puis astre |
| FAQ 8, l. 62 ; l. 125-126 | l'épée réelle est « très utile » pour la dernière énigme ; les deux épées sont utiles, « l'épée réelle est publique » | — |
| FAQ 8, l. 178 | la fissure « vous donne un élément » ; « quand vous l'utilisez ? Je ne suis pas sûr de comprendre » | L'auteur ne pense pas à un usage instrumental de l'épée (A52) |
| FAQ 8, l. 103 | logiciel de superposition ? → « vous pourriez en effet utiliser un calque » | Objet du calque non dit ; 04-169 exclut l'épée |
| FAQ 8, l. 126, 129 | rose de la carte utile pour E12 ? pas de réponse ; utile pour localiser les 3e et 11e ? « Non plus » | — |
| FAQ 8, l. 71 | pour l'enluminure 11, l'épée d'E1 ou celle de la planche ? → « ce n'est pas vraiment une question d'épée » | L'épée ne lit pas le plan de l'enl. 11 |
| FAQ 8, l. 113 | la clairière a-t-elle déjà été rencontrée dans les énigmes ? « c'est sûr que non » | La clairière n'est pas un lieu des tracés européens |
| 04-169 ; 03-151 ; 04-180 ; 06-289 | pas besoin de calque de l'épée ; dimensions sans importance ; orientation libre ; placement sur la planche sans importance | **L'épée peinte n'est pas un gabarit** |
| 07-212 | « pas de liberté par rapport aux tracés qui sont indiqués dans la chasse » | Seul appui, ambigu, d'une inclinaison voulue |
| 01-155 | l'épée est-elle une boussole ? « capitale… à vous d'en déterminer le sens exact » | — |
| 05-092 ; A23 | le pommeau réel porte N, E, S, O dans le sens horaire, N au bout du pommeau, S du côté de la lame | Épée couchée nord en haut : la lame pointe au sud |
| 07-156 | les 3e et 11e font-ils partie d'un ensemble de 52 (les traits du pommeau) ? « Non » | Exclut les stries du pommeau |
| 06-166 ; 07-133 ; 07-152 ; 06-206 | le rempart est le départ, « c'est l'astre glorieux qui vous indique où aller », puis les 3e et 11e ; « relation avec le ciel » ; « en concaténant » plusieurs choses | La direction vient du ciel, pas de l'épée |
| 03-148 ; 07-136 | « remet à son rocher aux portes d'Avalon » ? hors sujet ; revenue à sa position d'E1 ? pas de réponse | — |

**Bilan.** L'auteur dit trois choses : l'épée donne une *intuition* pour la clairière ; l'astre guide après ; on n'a *pas besoin de tracer une épée* après E11. La seule lecture qui concilie les trois est conceptuelle : l'épée fait comprendre quelque chose, elle ne se pose pas sur la carte. Les essais qui suivent vérifient néanmoins les pistes géométriques, pour que ce point repose sur des chiffres et pas seulement sur une FAQ.

## 2. Méthode et taux de hasard

- **Origine.** La tour (45.4291 N, 6.0308 E), qui est la convention de 00 § IV.3 : K1 y est à 126,8° et à 1 061 m. Variantes : la Rue du Rempart (45.42977 N, 6.03118 E) et quatre « portes » fictives à 100 m de la tour au N, S, E et O. La position des portes de 1266 est inconnue ; une porte est forcément à moins de 150 m de la tour, et ces quatre points couvrent ce décalage.
- **Carrefours.** 1 142 jonctions d'au moins trois tronçons de la BD TOPO dans l'emprise 6,005-6,075 E, 45,405-45,450 N. Sont **éligibles** 85 carrefours : entre 300 et 2 600 m de la tour, à 80 m au plus d'un ruisseau (K1 est à 65 m du sien), à 150 m au moins d'un bâtiment (FAQ05-107 ; K1 est à 161 m). K1, K2, K4 et N1 en font partie ; K3 en est exclu (bâtiment à 142 m).
- **Visibilité.** Le MNT LiDAR ne couvre que le quart sud-est (6,029-6,055 E, 45,415-45,430 N). Je n'ai donc pas filtré sur la visibilité ; je la signale quand elle est connue.
- **Tolérances.** Un rayon « touche » un carrefour s'il passe à 40 m ou moins de lui, comme dans A50, où le rayon de la Chandeleur passe à 31 m de K1. Un point posé touche un carrefour à 75 m ou moins.
- **Hasard.** Une direction tirée au hasard touche au moins un carrefour éligible dans **27 %** des cas, et l'un de K1, K2, K4, N1 dans **2,5 %** des cas. Le hasard d'un point posé est calculé à la même distance de la tour, dans une direction au hasard.

## 3. Les essais

### 3.1 Directions tirées de l'épée, depuis la tour (`A60_essais.py`)

| Piste | Direction | Carrefour éligible à ≤ 40 m | Commentaire |
|---|---|---|---|
| (b) pommeau N, NE, SE, SO, O, NO | 0, 45, 135, 225, 270, 315° | aucun | SE (135°) : à 150 m de K1 et 70 m de K4 |
| (b) pommeau E | 90° | 45.42907 N 6.05576 E (1 952 m, ruisseau de Tapon, bâtiment à 169 m) | hors du vallon ; visibilité inconnue |
| (b) pommeau S (la lame, quand le pommeau est au nord) | 180° | 45.40631 N 6.03071 E (2 531 m, ruisseau du Papet) ; K6 à 51 m | versant sud, à l'opposé du soleil du matin |
| (b) rose ENE, ESE, SSE | 67,5 / 112,5 / 157,5° | ESE : 45.42077 N 6.06041 E (2 494 m) | ESE : caché derrière la crête (11,9° contre un horizon de 12,9° à 1,8 km) |
| (d) lame d'E1, Valence → Urquhart | 352,9° | 45.44825 N 6.02694 E (2 148 m, à 35 m) | plaine de l'Isère, ruisseau du Coisetan (§ 4.1) |
| (d) lame inversée (pointe en bas), sur la sphère ou en Mercator | 172,9 / 171,5° | aucun | — |
| (d) garde d'E1 | 84,6° | 45.43147 N 6.06118 E (2 389 m, ruisseau de la Burge) | bâtiment à 176 m |
| (d) garde d'E1 inversée | 264,6° | aucun | — |
| (d) garde d'E7 (chemin royal) | 74,05° | aucun | — |
| (d) garde d'E7 inversée | 254,05° | trois carrefours à 1,46-1,71 km | plaine de Pontcharra, routes goudronnées |
| (d) ultime traversée prolongée (cap d'arrivée) ; cap de départ | 69,98 / 65,04° | aucun (K3 à 93 m, non éligible) | depuis la Rue : K3 à 32 m (§ 4.3) |
| (d) ultime traversée inversée | 250,0° | aucun | — |
| (d) lame posée sur la troisième garde à 95,2°, côté sud | 165,2° | aucun | — |
| (d) idem, côté nord | 334,8° | 45.44650 N 6.01860 E (2 155 m) | plaine |
| (a) axe de l'épée peinte, page au nord, et son inverse | 174 / 354° | aucun | — |
| (a) garde peinte | 86 / 266° | aucun | — |
| (f) ombres de l'épée-gnomon aux 3e et 11e heures | 305,5 / 79° | aucun | ni sur le rayon, ni aux deux points à 1 007 m |
| *Référence 00 : soleil de la 3e heure* | *125,5°* | *K1 (+25 m), 45.42155 N 6.04589 E (+3 m), N1 (+19 m), 2 autres* | *le seul rayon qui traverse le vallon* |

**Bilan** : sur les 29 directions de l'épée, 7 touchent un carrefour éligible (7,8 attendus) et **aucune ne touche K1, K2, K4 ou N1** (0,7 attendu). Avec la Rue du Rempart ou les portes fictives comme origine, on obtient 5 à 8 directions qui touchent, pour 7,7 à 8,1 attendues, et toujours aucun candidat nommé (`A60_complements.py`). Les directions de l'épée ne pointent pas vers le vallon du Rebouchet : le seul rayon qui l'enfile est celui du soleil.

### 3.2 L'épée peinte posée sur le terrain : piste (a)

**Proportions mesurées sur la vue d'ensemble d'origine (1920 × 2560).** Haut du pommeau à environ y = 350, centre du pommeau (873, 395), centre de la garde (915, 790), pointe (1058, 2127). Les quillons vont de x ≈ 740 à 1100 : l'envergure vaut 0,20 de la longueur totale. Rapporté à la longueur totale, la garde est à 0,245 ; la lame fait 0,755 ; la fissure va de 48 à 74 % de la lame, avec la fourche à 87 % de sa propre longueur (A52). L'axe est incliné de 6,1° (azimut 174°, page nord en haut) ; la garde est presque perpendiculaire à la lame (environ 92°).

**L'épée réelle**, mesurée sur la photo « grand plan » : le pommeau et la fusée font 0,245 de la longueur, la lame 0,755, l'envergure des quillons 0,18. Ses proportions sont les mêmes que celles de l'épée peinte ; elle n'apporte aucune autre échelle. La photo ne donne pas de cote en centimètres.

**Poses testées** :
- longueur de l'épée ou de la lame égale à 10 stades (1 850 m) ou à 1 000 m ;
- axe à 174° (peint), à 172,9° (lame d'E1 inversée) ou à 180° (pommeau au nord) ;
- pommeau ou garde sur la tour ;
- pour chaque pose, les quillons, le centre de la garde, les trois points de la fissure et la pointe.

Cela fait 138 points entre 250 et 2 700 m de la tour. Un seul tombe à 75 m ou moins d'un carrefour éligible : la pointe d'une lame de 10 stades, plein sud, à 70 m d'une jonction du ruisseau du Papet. On en attendait 1,7 par hasard ; aucun point ne tombe sur K1, K2, K4 ou N1 (0,39 attendu). Toutes ces poses envoient d'ailleurs l'épée vers le sud, alors que le ravin est au sud-est. **Négatif**, et de toute façon exclu par la FAQ 8 (l. 41) et par 04-169.

Les échelles « 10 pas » (7,5 à 15 m) et « pas romain » placent l'épée entière dans l'enceinte de la tour : elles ne peuvent pas désigner une clairière à un kilomètre.

### 3.3 Le pommeau-boussole et la rose : piste (b)

- **Huit faces, seize aires.** Seules les directions multiples de 22,5° sont possibles. Celles qui encadrent le ravin, 112,5° et 135°, passent l'une à 2 494 m sur un carrefour caché, l'autre entre K1 (150 m) et K4 (70 m) sans toucher ni l'un ni l'autre.
- **Les stries comme rapporteur.** Il y en a 48 à 52 (A23). La 3e et la 11e strie, comptées depuis N, donnent 22,5° et 82,5° avec 48 stries, 20,8° et 76,2° avec 52 : rien vers le sud-est. Pour atteindre K1 (126,8°), il faudrait la 17e strie sur 48. FAQ07-156 dément l'idée.
- **La rose de la carte** (I = nord, III = est, « pas banale », FAQ02-202) : elle ne sert pas aux 3e et 11e (FAQ 8). Rien.

Le pommeau sert ailleurs : c'est la boussole des huit pas (00 § IV.5), « à toute fin du jeu ».

### 3.4 L'épée réelle : piste (c)

- **Proportions** : les mêmes que l'épée peinte (§ 3.2), même résultat.
- **Inscriptions** : « Arthurus Pendragon » ; croix celtique dans des lauriers, sur le ricasso ; triquetra sur la garde ; N, E, S, O sur le pommeau. Elles ne contiennent ni nombre ni direction autre que la rose N, E, S, O (A23, A33).
- **Revers** : la face réelle qui correspond à la face peinte (calice tenu par les dragons) n'a toujours pas été vue en haute définition (A33 § 3.3). C'est la seule part de l'épée réelle encore inexplorée. La FAQ 8 assure que ces photos existent « en ultra HD » sur Google et le Discord.

### 3.5 Les portes d'Avalon : piste (e)

Le rapport Jagodzinski (2016) nomme deux portes de l'enceinte de 1266, Rachestia et Dreytaz, sans que nous ayons leurs coordonnées ; la recherche web n'a rien donné. Une porte de l'enceinte de la motte est à moins de 150 m de la tour. Décaler l'origine de 100 m dans les quatre directions ne fait apparaître aucun candidat sur aucune direction de l'épée (§ 3.1). Les portes pourraient au mieux préciser le point exact du « chemin de rempart ». Elles déplaceraient les rayons de moins de 100 m à un kilomètre : c'est l'ordre de grandeur de l'écart entre K1 et ses voisins, pas de quoi créer une désignation.

### 3.6 L'épée-gnomon : piste (f)

L'épée « revenue là où elle n'avait jamais cessé d'être », fichée dans son rocher « aux portes d'Avalon », se lit naturellement comme le style d'un cadran solaire. Aux 3e et 11e heures de l'équinoxe, ses ombres tombent à 305,5° et à 79°. Deux points à égale distance sur ces ombres, distants de 10 stades, sont à 1 007 m de la tour : aucun carrefour éligible à 100 m de l'un ni de l'autre. Le premier tombe dans les maisons d'Avalon et de Pontcharra, le second sur le versant du Tapon. **Négatif comme géométrie.** Comme idée, voir § 5.

## 4. Les coïncidences, une par une

### 4.1 La lame d'E1 et la croisée du Coisetan (15 à 20 % de hasard)

Le carrefour 45.44758 N 6.02674 E, à 2 077 m au cap 351,2°, est la **seule croisée à quatre branches formée de deux droites** (90°) parmi les 85 carrefours éligibles. Le ruisseau du Coisetan, permanent, passe à 8 m et le premier bâtiment est à 829 m. La direction de la lame d'E1 (352,9°) passe à 62 m de ce carrefour et à 35 m de son voisin, 45.44825 N 6.02694 E. Une croisée en croix, sur la direction de la lame : c'est l'image d'une épée posée au sol.

Contre :
- le critère de la « croisée en croix » a été choisi après coup ;
- 29 directions couvrent chacune environ 2,2° à cette distance, ce qui donne 15 à 20 % de chances qu'une d'elles tombe là ;
- le lieu est dans la plaine de l'Isère, à 255 m d'altitude, 135 m sous la tour, entre des champs, une route goudronnée et des chemins empierrés : ce n'est pas une clairière ;
- il est au nord, à l'opposé du soleil du matin, et ni « l'astre glorieux qui magnifiait le ruisseau » ni les heures de la parabole n'y mènent ;
- la FAQ 8 (l. 41) exclut de retracer l'épée.

Je le note sans le retenir (≤ 3 %).

### 4.2 Le sud : le pommeau, la lame peinte, K6 et le ruisseau du Papet

Une épée couchée « nord en haut », c'est-à-dire avec la lettre N du pommeau vers le nord, a la lame plein sud. L'épée peinte (174°) et la lame d'E1 retournée (172,9°) disent presque la même chose. Plein sud passent K6 (1 647 m, à 51 m de la direction ; indivision privée) et une jonction du ruisseau du Papet (2 531 m, à 7 m). C'est l'effet d'une seule direction : on en attend environ un quart qui touchent. De plus, le sud est à l'opposé de la logique du matin (le soleil n'y est jamais en hiver avant midi), et K6 a déjà été écarté par A10 (privé, bâtiment à 165 m). Hasard.

### 4.3 L'ultime traversée prolongée et K3

Prolongée au-delà de la tour (cap d'arrivée 69,98°), la troisième garde passe à 93 m de K3 si l'on part de la tour, et à 32 m si l'on part de la Rue du Rempart. Lecture séduisante : « l'épée » (la garde) continue au-delà des portes. Mais K3 est en ZNIEFF 1 « Marais d'Avallon », sur des parcelles privées, à 142 m d'une maison (A10). Le cap de 70° ne correspond ni au soleil de la 3e heure ni au lever d'hiver, et la FAQ 8 (l. 41) écarte de « tracer » après E11. Hasard probable (une direction sur quatre touche quelque chose).

### 4.4 L'épée posée le long du rayon du soleil de 9 h : un piège

Pommeau sur la tour, axe au cap 125,5°.
- **Épée de 10 stades** : le début de la fissure est à 67 m de K1, et la fourche à 30 m de la jonction 45.42155 N 6.04589 E.
- **Lame de 10 stades** : le début de la fissure est à 41 m de cette même jonction, et la pointe à 36 m de N1.

C'est spectaculaire, mais la direction vient du soleil, pas de l'épée. Ce rayon traverse déjà cinq carrefours éligibles. Parmi les 101 directions qui traversent au moins trois carrefours, **24 %** placent au moins deux points de l'épée sur l'un d'eux ; sur une direction quelconque, c'est 4 %. Le résultat est donc ordinaire. La jonction de 1 448 m, à 3 m du rayon, n'est pas un nouveau candidat : elle est cachée du rempart au LiDAR (3,7 m sous la ligne de visée, sol nu) et à 184 m d'un bâtiment.

## 5. Ce que peut être la « dernière intuition »

| Lecture | Ce que l'épée fait comprendre | Pour | Contre | Confiance |
|---|---|---|---|---|
| **L1. L'épée mène au rempart** (A55 § 4.3) | la lame n'a jamais bougé (04-063) ; la garde tombe trois fois (E1, E4/E7, E11) ; la troisième garde, de même longueur (0,3 %), part de Saint-Palais sur la lame et finit « aux portes d'Avalon » | « l'épée, depuis toujours » : elle sert depuis E1 ; ordre épée → astre (FAQ 8, l. 176) ; FAQ07-088 : la première phrase d'E12 confirme la zone ; hésitation « la… le, le, la clairière » | l'auteur dit « la clairière », pas « le rempart » | 35 % |
| **L2. L'épée-gnomon** | fichée « là où elle n'avait jamais cessé d'être », dans son rocher, au rempart, elle est le style d'un cadran : les « troisième et onzième » sont des **heures du soleil**, et c'est le ciel qui guide (07-152) | relie dans une même idée l'épée, le rocher, l'astre et les 3e et 11e (« de même nature ») ; ne demande aucun tracé (FAQ 8, l. 41) ; conduit à notre méthode des heures | les ombres ne donnent rien (§ 3.6) ; aucune FAQ ne parle de cadran ou d'ombre ; trouvée après coup | 15 % |
| **L3. L'épée-boussole** | le pommeau N, E, S, O rappelle qu'on lit des **caps** depuis le rempart (« pointer depuis le point de départ ») | 01-155 (« boussole ? capitale ») ; « ma boussole suivait le jour dernier » | le pommeau sert surtout aux huit pas (« à toute fin du jeu ») ; ne choisit pas la clairière | 10 % |
| L4. Une forme de croisée « en épée » | la jonction des chemins ressemble à une épée | « si vous avez la bonne croisée vous aurez votre réponse » (05-121) | la seule croisée en croix est dans la plaine (§ 4.1) ; aucun des quatre candidats n'est une croix (K2 : trois branches d'un même côté) | ≤ 3 % |
| L5. L'épée brisée du Graal (A52) | la fissure renvoie au Roi Pêcheur et à la roche fendue | source principale de l'auteur | concerne la grande roche, pas la clairière | (A52 : 25 % pour la roche) |
| L6. Autre chose, non vue (revers HD de l'épée réelle, calice entre les dragons) | — | 07-048 : calice « crucial en fin de chasse » ; revers jamais vu | — | 35 à 40 % |

Seules L1 et L2 s'accordent à la fois avec « une intuition », « pas besoin de tracer une épée » et « l'astre en tout dernier lieu ». Si l'une des deux est la bonne, **notre méthode utilise déjà l'épée sans le dire** : L1 donne le départ, L2 donne la nature des 3e et 11e. Aucune ne déplace la clairière. Ni l'une ni l'autre ne se démontre : ce sont des lectures, pas des preuves.

## 6. Conclusion

- **La piste géométrique est négative**, au niveau du hasard ou en dessous, et elle est contraire à la FAQ 8 (« vous n'aurez pas besoin de tracer une épée ») ainsi qu'à 04-169, 03-151, 04-180 et 06-289. J'ai testé l'épée peinte posée à l'échelle, le pommeau, la rose, les directions de l'épée sur l'Europe, les portes d'Avalon, l'épée réelle et le gnomon. Aucune construction tirée de l'épée ne désigne K1, K2, K4 ou N1, ni un nouveau carrefour éligible avec ruisseau qui serait visible du rempart. Les quatre coïncidences du § 4 sont ordinaires, ou mènent hors du vallon, à l'opposé du soleil du matin.
- **La « dernière clé » est probablement une idée, pas un tracé** : l'épée qui mène au rempart (35 %) ou l'épée-gnomon qui fait lire les 3e et 11e comme des heures (15 %). Dans les deux cas, la méthode de 00 contient déjà l'apport de l'épée ; elle ne contient pas de quoi départager les carrefours.
- **Le manque relevé par A55 se réduit, sans disparaître.** Ce n'est plus « une étape oubliée » : l'apport de l'épée est probablement déjà dans la méthode, mais on ne peut pas l'établir.
- **Ce qui reste à faire.**
  - Obtenir les photos HD du revers de l'épée réelle (face calice et dragons), seul élément de l'épée encore non vu.
  - Obtenir le plan de l'enceinte de 1266 (rapport Jagodzinski), pour placer exactement le « chemin de rempart » et les portes.

## 7. Ce qu'il faudrait changer dans 00

1. **§ IV.3, paragraphe « Ce que l'auteur impose »**, phrase « Notre méthode trouve la clairière sans l'épée : c'est un manque… ». La remplacer par : « Aucune construction tirée de l'épée (pommeau-boussole, rose, lame et gardes d'E1 et d'E7, ultime traversée prolongée, épée peinte posée à l'échelle, ombres) ne désigne un carrefour au-dessus du hasard depuis le rempart (rapport A60 : 7 directions sur 29 touchent un carrefour éligible, pour 7,8 attendues, et aucune ne touche K1, K2, K4 ou N1). L'auteur dit d'ailleurs qu'on n'a "pas besoin de tracer une épée" après *Consummatum est* (FAQ 8). La "dernière intuition" est donc probablement une idée : l'épée qui mène au rempart (la troisième garde, A55), ou l'épée fichée au rempart comme le style d'un cadran, qui fait lire les troisième et onzième comme des heures (A60). Dans les deux cas, notre méthode l'utilise sans le dire, mais rien ne le prouve. Ne pas monter K1 au-dessus de 30 %. »
2. **§ I.3 ou IV.1, encadré « Pour situer »** : ajouter la FAQ 8 « Ai-je raison de vouloir tracer une épée en sortant de *Consummatum est* ? — Non, vous n'aurez pas besoin de tracer une épée », qui manque à 00 et ferme toute lecture « épée posée sur le terrain » à l'énigme 12.
3. **§ V.3, puce « L'épée comme dernière clé de la clairière (FAQ 8) »** : la remplacer par « L'épée comme dernière clé de la clairière : aucune construction géométrique ne marche, ce que l'auteur annonçait (pas de tracé de l'épée après E11). Lecture probable : une intuition (rempart, ou heures solaires), déjà intégrée à la méthode sans preuve (rapports A55 et A60). Reste à voir le revers HD de l'épée réelle. »
4. **§ V.4, point 2** : ajouter à la fin « Rapport A60 : l'épée ne désigne pas la clairière par une construction ; c'est probablement une idée, pas un tracé. »
5. **§ IV.5, ligne du pommeau** : rien à changer. Préciser seulement que le N du pommeau est au bout de la poignée et le S du côté de la lame (A23) : couchée nord en haut, l'épée pointe au sud, ce qui ne mène à aucun candidat (A60 § 4.2).
6. **§ IV.6, Protocole de terrain** : rien à changer. Il n'y a pas de nouveau carrefour à visiter : la jonction 45.42155 N 6.04589 E, sur le rayon de 9 h, est cachée du rempart.
7. **Pourcentages** : aucun changement (zone 60 %, vallon 45 %, K1 30 % si le vallon est juste).
