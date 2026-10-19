# A50 — Intégrer l'énigme 4 : la neige comme date, les quillons comme mesure, l'enluminure 4 comme image de la fin

Rédigé le 19 octobre 2026, à la suite de A49 (E4 cul-de-sac). Objectif : trouver une lecture qui réutilise les résultats d'E4 (neige, quillons, cheval blanc, serpent couronné) dans la suite de la chasse, et la tester par le calcul. Scripts dans le scratchpad de session (`horizon.py`, `sunrise_horizon.py`, `bdtopo_rays.py`, `rays3.py`, `scan1850.py`, `carte_rayons.py`) ; données : EU-DEM 25 m (opentopodata), BD TOPO (WFS géoplateforme : tronçons de route, hydrographie, bâtiments), éphéméride PyEphem. Figures : `A50_rayons_lever_soleil.png` (plan IGN) et `A50_zoom_rebouchet.png` (orthophoto).

## 0. Résultat en bref

1. **E4 → E12 par la date.** E4 est la seule énigme, avec la 12, qui décrit une aube (« l'aurore… embrassait le royaume… en ce jour béni », sous la neige). E12 : « l'endroit m'est apparu au matin, illuminé par l'astre glorieux qui magnifiait le ruisseau ». Les FAQ disent que l'astre donne **la direction depuis le chemin de rempart** et que les 3e/11e « servent à résoudre cette étape » (FAQ06-166, 07-133, 07-152, 07-180). La direction d'un lever de soleil dépend de la date : **la neige d'E4 donne la saison, donc la date.** C'est la réutilisation qui manquait, et elle est de la nature attendue par l'auteur (un élément « en latence » qui sert à la fin, FAQ05-013, 07-102).
2. **Le relief change tout.** Depuis le rempart, l'horizon vers le sud-est est une crête à 2,7 km qui culmine à 13-15° de hauteur (vallon du Rebouchet, 1 100 m). Le soleil n'y « apparaît » pas à l'azimut théorique mais bien plus au sud : **101° à l'équinoxe, 127° à la mi-février ou fin octobre, 132,5° à la Chandeleur, 147° à Noël et au solstice** (table § 2). Tous les calculs antérieurs (A28, A35) supposaient un horizon plat.
3. **Conséquence pour les candidats.** Les carrefours retenus (K1 127-131°, K2 120-123°, K4 129-132°, N1 126-128°) correspondent à des levers de **début février ou début novembre**, pas au cœur de l'hiver. Les rayons de Noël et de l'Épiphanie (145-147°) tombent sur un versant sans ruisseau, dont les carrefours sont cachés du rempart : ils sont exclus par FAQ05-155 (« l'endroit est dans le champ de vision »).
4. **Un candidat nouveau, K7.** Si la 3e est le départ et la 11e l'arrivée (« une intermédiaire plus la destination finale, il n'y a que deux étapes », FAQ03-293), la clairière est à **dix stades = 1 850 m** du rempart sur le rayon du lever. Balayage des 365 jours et des deux origines possibles : **un seul carrefour** de la BD TOPO est à 1 850 m ± 1 % sur un rayon de lever de soleil : **K7, 45.41856 N, 6.04873 E**, 1 849 m de la Rue du Rempart (écart 0,05 %), **sur le ravin du Rebouchet (ruisseau à 3 m), à 395 m du bâtiment le plus proche**, atteint par le lever du **1er-2 février (Chandeleur)** ou des 8-10 novembre. Le rayon de la Chandeleur suit l'axe du ravin sur toute sa longueur : c'est le soleil « qui magnifie le ruisseau ». Réserve : au MNT 25 m, K7 est caché du rempart de 0,5 à 0,7°, marge inférieure à la précision du modèle ; à trancher au LiDAR.
5. **Les quillons.** Leur taille, question trois fois esquivée (FAQ02-200, 03-026, 02-212), est **606,5 km** (León → Montségur, WGS84). L'ultime traversée vaut 193,1 × π = **606,6 km** : écart **0,02 %**. Ce n'est pas une dérivation (la distance d'E11 vient d'E10 et de π), c'est la confirmation que l'auteur promet partout (FAQ01-143) : la traversée finale a la longueur de la garde, et « l'épée… était revenue là où elle n'avait jamais cessé d'être » (E12 ; Saint-Palais est sur la lame à 0,2 km). La garde déplacée en E4 conserve sa taille : c'est ce que l'auteur ne voulait pas dire « trop tôt ».
6. **L'enluminure 4 montre la fin.** Le serpent couronné est enroulé sur « un mix entre un animal et une souche » (FAQ03-358) : une **souche à couronne, la souche-majesté** d'E12 (« appellation très concrète », FAQ05-008). Le crabe à son pied et la neige datent la scène ; la porte verte à double anneau d'où sort le cheval blanc (« les seuls éléments dont vous avez besoin », FAQ02-306 ; « utile », FAQ07-139) est la sortie au matin de la dernière veille. Lecture d'image, non vérifiable depuis chez soi, mais elle explique pourquoi l'auteur apparie le bâtiment du cheval et la ruine de l'enluminure 12 (FAQ07-139) : deux éléments de l'énigme finale.

## 1. Ce que disent les FAQ (relecture ciblée)

| FAQ | Texte | Ce qu'on en tire |
|---|---|---|
| 02-330 | « La neige a-t-elle son importance dans l'énigme quatre ? — Oui. » | la neige est un indice, pas un décor |
| 02-213 | « embrassait » est voulu | l'aube « embrasse » le royaume : lumière rasante du matin |
| 06-166 | « le chemin de rempart sert de point de départ… puis l'astre glorieux montre où aller. Les 3e et 11e servent à résoudre cette étape » | direction = astre ; distance = 3e/11e |
| 07-152 | « l'astre est lié au ciel pour trouver la direction et le point d'arrivée » | la direction vient d'un phénomène céleste daté |
| 07-133 | la direction trouvée, les 3e/11e identifient la clairière | les deux se combinent |
| 07-180 | « identifier les 3e/11e, puis combiner distance et point de départ » | distance depuis le rempart |
| 05-155 | « étant moi-même monté sur ce chemin de rempart… l'endroit est dans le champ de vision » | la clairière est visible du rempart |
| 03-293 | « une intermédiaire plus la destination finale. Il n'y a que deux étapes » | 3e = départ ou étape, 11e = arrivée |
| 04-115 | « directement de la 3e à la 11e… passer par des étapes intermédiaires » | la droite 3e → 11e porte les étapes |
| FAQ 8 | « faut-il lever la tête vers le ciel pour trouver le jour dernier ? Non » | concerne les 8 pas, pas la clairière |
| 02-200 ; 03-026 ; 02-212 | taille des quillons : « trop tôt », « trop précis », NRP | la taille compte plus tard |
| 03-358 ; 05-008 | serpent sur « un mix animal-souche » ; souche-majesté « très concrète » | l'enluminure 4 dessine la souche-majesté |
| 07-139 ; 02-306 | bâtiment du cheval « utile », avec la ruine de l'enl. 12 ; porte verte, ouverte, cheval qui sort | éléments de fin d'énigme |

## 2. Le lever du soleil vu du rempart, avec le vrai relief

Horizon mesuré sur l'EU-DEM (rayons tous les 2° de 90° à 164°, 30 distances jusqu'à 43 km, correction de courbure) depuis la Rue du Rempart (389 m) : 9,8° à 90°, 12-13° à 110°, **15,4° à 122-124°**, 15,0° à 126°, 14,5° à 130°, 13,5° à 138°, 14,7° à 146°, 13,2° à 156°. La crête responsable est à 1,8-3,3 km (haut du vallon du Rebouchet, 1 100-1 150 m).

Azimut d'apparition du bord supérieur du soleil (éphéméride, 2026, heure UTC) :

| Date | Azimut | Heure | Date | Azimut | Heure |
|---|---|---|---|---|---|
| 21 mars (équinoxe) | 101,4° | 06:46 | 25 oct. | 125,4° | 07:45 |
| 25 mars (Vendredi saint 1524) | 98,2° | 06:35 | **28 oct. (Simon et Jude)** | **126,7°** | 07:50 |
| 30 avril 1524 | 88,2° | 06:23 | 1er nov. (Toussaint) | 128,9° | 07:55 |
| 21 juin | 88,1° | 07:08 | 11 nov. | 133,6° | 08:10 |
| 14 sept. (Marignan) | 95,9° | 06:18 | 17 nov. (Hugues de Lincoln) | 135,9° | 08:18 |
| 27 sept. (Mézières) | 104,0° | 06:38 | 30 nov. (André) | 141,5° | 08:42 |
| 13 oct. | 116,0° | 07:14 | 6 déc. | 145,3° | 09:00 |
| **2 févr. (Chandeleur)** | **132,5°** | 08:36 | 21 déc. (solstice) | 147,4° | 09:15 |
| 14 févr. | 126,7° | 08:19 | **25 déc. (Noël)** | **147,4°** | 09:17 |
| 25 févr. | 120,0° | 07:58 | 6 janv. (Épiphanie) | 145,1° | 09:14 |

Le soleil ne dépasse jamais 147,5°. Entre le solstice et l'équinoxe, l'azimut balaie 46°, soit 800 m de déplacement latéral à 1 km : **la date est le paramètre dominant de toute la fin d'énigme**, bien plus que le choix du point de départ (tour ou rue : 4° d'écart, § 4).

Dates qui mettent le lever sur les candidats existants (± 1°, depuis la tour) : K1 (126,8°) : 12-15 févr. ou 26-29 oct. ; K2 (120,4°) : 24-25 févr. ou 16-17 oct. ; K4 (129,4°) : 8-11 févr. ou 31 oct.-3 nov. ; N1 (125,9°) : 14-17 févr. ou 25-28 oct. Depuis la rue, ajouter environ 4° (K1 à 130,8° : 5 févr. ou 4 nov.).

## 3. Les rayons d'hiver : ce qu'il y a dessus

Carrefours BD TOPO (nœuds à ≥ 3 tronçons) à moins de 60 m du rayon, entre 700 et 2 600 m ; visibilité au MNT 25 m avec observateur à 2, 10 et 25 m ; distance au bâtiment et au ruisseau les plus proches.

| Rayon (depuis la rue) | Carrefours | Bâtiment | Ruisseau | Visible ? | Verdict |
|---|---|---|---|---|---|
| Noël / solstice 147,4° | 979 m (le Mouret) ; 1 433 m ; 1 902 m ; 2 423 m (4 branches) | 52 m ; 199 m ; 296 m ; 516 m | 122 m ; 370 m ; 383 m ; **4 m** | oui ; oui ; non ; non | aucun ne cumule ruisseau + visibilité + éloignement |
| Épiphanie 145,1° | 979 m (+8 m) ; 1 433 m ; 2 273 m (−3 m) ; 2 347 m (−5 m) ; 2 449 m | 52 ; 199 ; 651 ; 601 ; 499 m | 122 ; 370 ; 139 ; 82 ; 47 m | les trois derniers cachés (−0,6 à −0,9°) | idem |
| **Chandeleur 132,5°** | **K1 (−31 m) ; K7 1 849 m (−29 m) ; 2 092 m ; K4 (−37 m)** | 161 ; **395** ; 579 ; 618 m | 65 ; **3** ; 24 ; 32 m | K1, K4 oui ; K7 caché de 0,5-0,7° | **le seul rayon qui enfile le ravin du Rebouchet** |
| Toussaint 128,9° | K1 (+36 m) ; 1 465 m ; 1 746 m ; N1 (−43 m) | — | — | — | équivalent de février par symétrie |

Le rayon de la Chandeleur (et, par symétrie solaire, celui des 8-10 novembre) est le seul qui **suive l'axe du ravin** : sur l'orthophoto (`A50_zoom_rebouchet.png`) il passe par K1, par la fourche du ruisseau à K7 et par K4. C'est la seule configuration où « l'astre glorieux magnifiait le ruisseau » se lit littéralement : le soleil se lève dans l'axe du torrent et l'éclaire sur toute sa longueur.

## 4. K7 : le carrefour à dix stades

Balayage : pour chaque jour de l'année et pour chaque origine (Rue du Rempart 45.42977, 6.03118 ; tour 45.4291, 6.0308), on cherche un carrefour à 1 850 m ± 1 % et à moins de 40 m du rayon du lever.

| Origine | Carrefour | Distance | Cap | Bâtiment | Ruisseau | Dates |
|---|---|---|---|---|---|---|
| **Rue du Rempart** | **K7, 45.41856 N, 6.04873 E** (3 branches) | **1 849 m** | 132,1° | 395 m | **3 m (Rebouchet)** | **1-2 févr. ; 8-10 nov.** |
| Tour | 45.41543, 6.04462 | 1 857 m | 144,5° | 296 m | 383 m | 5 janv. ; 7 déc. |

Un seul cas par origine ; celui de la tour n'a pas de ruisseau et est caché. K7 est un vrai carrefour de chemins à la fourche du Rebouchet (deux branches du torrent s'y rejoignent), à 360 m au sud de K2 et 270 m au nord-ouest de K4, altitude 682 m. Le rapport A11 (LiDAR) signalait pour K4 « une cascade de 9 m à 90 m en aval », c'est-à-dire juste en amont de K7 : une « grande roche » qui barre le passage, à remonter « à senestre » depuis la fourche.

Ce qui plaide pour K7 : distance exacte (0,05 %) ; ruisseau au carrefour ; aucun bâtiment à moins de 395 m (FAQ05-107) ; rayon dans l'axe du ravin ; date d'hiver cohérente avec la neige ; Chandeleur = fête de la lumière, et jour où, chez Robert de Boron et Malory, l'épée du perron est à nouveau tentée après Noël.

Ce qui reste à vérifier : (a) **la visibilité** : caché de 0,5 à 0,7° au MNT 25 m, ce qui est dans l'erreur du modèle en forêt ; refaire le calcul sur le LiDAR HD (MNT 50 cm) depuis le chemin de ronde ; (b) **la roche et la souche** : extraire le LiDAR brut autour de K7 (dalle déjà identifiée en A11) et chercher le ressaut de 9 m et un objet de taille de souche à 10 pas N + 10 pas E ; (c) **le statut foncier** de la parcelle (données A10) ; (d) la convention « 3e = départ » n'est pas démontrée : la lecture alternative (3e = clairière, 11e = coffre à 1 850 m) ferait de K7 la clairière et placerait le coffre 1,85 km plus loin le long du ruisseau, ce qui est incompatible avec « dix pas, huit pas » ; elle est donc moins probable que la lecture retenue.

### 4 bis. Mise à jour après le LiDAR (rapport A51, 19 octobre, branche `claude/brave-cori-fd1e90`)

- **K7 est caché du rempart, nettement** : marge de −1,47° au mieux (extrémité est de la Rue du Rempart, observateur à 10 m), −1,81° depuis le sommet de la motte, −1,63° depuis le sommet de la tour (MNT sol LiDAR 50 cm, contrôle sans interpolation identique). L'obstacle est la croupe boisée à 1,29-1,33 km (45.4217 N, 6.0438 E, 623-632 m), qui dépasse la visée de 36 à 44 m. Le sol visible le plus proche est à 71-90 m de K7. L'écart avec l'EU-DEM (23 m de relief sur une crête étroite) est l'erreur attendue du modèle 25 m. **K7 échoue donc au critère FAQ05-155 ; il tombe à ≈ 5 %**, sauf à lire « champ de vision » comme la direction générale du haut du vallon.
- **La grande roche existe** : la cascade de K4 (haut à 45.41678 N, 6.05047 E) mesure 10,5 m de paroi puis 3,5 m, soit 14,7 m de chute sur 9 m, à 241 m en amont de la fourche sur la branche principale ; les autres ressauts (3,4 à 6,9 m) sont sur le bras est, moins bien échantillonné.
- **Aucune souche détectée** dans les 17 cibles à 7,5 m N / 7,5 m E des ressauts, mais avec 0 à 1,6 point sol/m² sous résineux sur des berges à 31-49°, le LiDAR ne peut rien y voir : non concluant.
- **Ce qui reste de la lecture** : la date (neige → début février ou début novembre) et le rayon de la Chandeleur, qui passe par **K1 (−31 m) et K4 (−37 m)**, tous deux visibles du rempart. La distance « dix stades depuis le rempart » ne tient plus que si l'on accepte un carrefour caché ; la lecture par l'anneau ou par K1 revient au premier rang. Confiances révisées : K1 25 %, K4 25 %, K7 5 %, conditionnelles au vallon.

## 5. Les quillons

| Grandeur | Valeur (WGS84) | Source |
|---|---|---|
| Garde d'E1, León → Montségur | **606,52 km** | coordonnées du dossier 01 |
| Ultime traversée, 193,1 × π | **606,64 km** | dossier 11 |
| Écart | **0,02 %** | — |
| Chemin royal Tintagel → Westminster | 337,4 km, az. 72,3° | — |

La taille des quillons est la question que l'auteur refuse trois fois de trancher « trop tôt » : si les quillons gardent leur taille quand la Dame du Lac les déploie (E4) et les retrace (E7), la garde reste une longueur fixe de 606,5 km, et c'est exactement la longueur de l'ultime traversée. Dans la logique de l'auteur (« des confirmations très présentes », FAQ01-143 ; « l'épée est capitale, à vous d'en déterminer le sens exact », FAQ02-203), c'est la confirmation finale d'E11, et le sens de « L'épée, évidemment. L'épée, depuis toujours ! ». Intégration proposée dans `00` : une ligne à l'énigme 11 (« la traversée a la longueur de la garde : 606,5 contre 606,6 km »). Le cap du chemin royal (72°) ne donne rien pour l'angle d'E11 (A20, A44) ; on ne retient pas de rôle géométrique pour le tracé lui-même, et la lecture (b) du dossier 04 (garde de 606,5 km recentrée) place ses extrémités en mer.

## 6. L'enluminure 4 comme image de la fin

- **Souche-majesté** : la créature grise « mix animal-souche » coiffée d'un serpent couronné. « Majesté » = couronne ; « appellation très concrète » (FAQ05-008) ; « on peut s'asseoir dessus » (FAQ07-167) ; la souche « n'a pas vu passer de roi » (FAQ05-188) : la couronne est celle du serpent, pas d'un roi. Elle est dans la neige : l'auteur a fait sa « dernière veille » en hiver.
- **Le crabe** au pied de la souche : il numérote l'énigme (A28) et, Cancer étant le signe du solstice d'été, il peut aussi marquer, au pied de la souche, la direction du « jour dernier » ; les trois caps déjà retenus pour les huit pas (90°, 63,5°, 0°) tiennent dans 6 m, le crabe ne change pas le point de fouille.
- **La porte verte, ouverte, à double anneau, et le cheval blanc** : le départ au matin ; FAQ07-139 apparie ce bâtiment et la ruine de l'enluminure 12. On ne propose pas d'identification géographique (la façade reconnue est celle des Royal Mews de Windsor, A-dossier 04).
- **Westminster sous la neige** : le lieu d'E4 (un seul lieu, FAQ02-314) et la saison ; Noël 1066 (sacre de Guillaume) et le miracle de Noël de l'épée du perron donnent le « jour béni ». La date à retenir pour E12 n'est pas Noël lui-même (son rayon est stérile, § 3) mais la fin de l'hiver liturgique, la Chandeleur, qui clôt le temps de Noël.

## 7. Ce que cela change

| Élément | Avant | Proposé |
|---|---|---|
| Réutilisation d'E4 | aucune | la neige date l'aube d'E12 ; les quillons confirment E11 ; l'enluminure 4 dessine la souche-majesté |
| Direction de la clairière | tierce à l'équinoxe (125,5°, horizon plat) | lever réel de la Chandeleur (132,5° depuis la rue) ou du 1er-10 nov. |
| Distance | anneau de 1 068 m (trigone) | dix stades = 1 850 m depuis le rempart |
| Clairière | K1 (30 % conditionnel) | **K7** à tester ; K1 et K4 restent sur le même rayon |
| Confiance K7 | — | 25 % conditionnel au vallon, avant LiDAR ; K1 20 %, K4 20 % |

À faire, dans l'ordre : LiDAR autour de K7 (roche, souche, visibilité) ; statut foncier ; puis réécrire `12` § 4 et `00` III.2 avec la table § 2, et ajouter au dossier 04 le paragraphe « Réutilisations ».
