# A71 — Énigme 12 : fils transversaux et chemin de croix (sessions du 23 et 24 octobre 2026)

Synthèse d'une campagne demandée par l'utilisateur : chercher une solution d'E12 ancrée dans les FAQ et dans les liens transversaux de toutes les énigmes, surtout l'enluminure 9, avec MyMaps / Google Maps comme seuls outils géographiques du joueur. En cours de route, l'utilisateur a ajouté deux consignes :
- ne plus s'appuyer sur les anciens candidats (K1, K2, K4, N1, etc.) ;
- traiter l'ancienne solution d'E12 comme un ensemble de fragments possibles, pas comme une base.

Chaque piste a été menée avec une prédiction écrite avant tout calcul. Les dossiers sont dans `e12_lab/hypotheses/` ; les couches géographiques n'ont servi qu'à vérifier.

## 1. Résultat en bref

- **Aucune solution d'E12.** Aucune règle trouvée dans les textes, les FAQ ou les sources historiques ne place les « troisième et onzième » sur le terrain depuis le rempart.
- **Meilleure lecture de leur nature : les stations 3 et 11 du chemin de croix** (≈ 40 %). Elle est sortie indépendamment de trois recherches (A64, crypto des anneaux, apôtres). Tableau au § 3.
- **L'enluminure 9 se lit comme le Calvaire** :
  - le soldat romain = Longin ;
  - la grande roche fendue = « les rochers se fendirent » (Mt 27,51), et le Calvaire « fendu, comme on le voit encore » (Pascha) ;
  - l'eau qui jaillit = « du sang et de l'eau » (Jn 19,34) ;
  - la coupe = le Graal ; les deux poissons = ΙΧΘΥΣ ;
  - le pommier = le bois de la Croix ;
  - l'aurore imposée (FAQ8 L933-934) = le matin de Pâques.
  
  Le ciel se lit au mieux comme la **Croix entre le Soleil (l'aurore) et la Lune (le croissant)** (≈ 10 %). Ce n'est pas un instrument de placement (< 3 %).
- **Faits nouveaux vérifiés** :
  - la tour d'Avalon est **ronde** (rapport Pichat 2018 ; `00_etat_des_faits.md` corrigé) ;
  - en 1524, le Vendredi saint tombe le **25 mars, jour de l'Annonciation**, et le 25 mars était le premier jour de l'année dans le style de l'Annonciation (« qui dit dernier jour dit aussi premier jour ») ;
  - le **Calvaire de Romans** (1516, Romanet Boffin) existe, mais il compte 40 stations et sa numérotation contredit la FAQ de l'écharde ;
  - le manuscrit des distances de Sebastian Werro est à **Fribourg, BCU, MS L 181** (non numérisé).
- **Inventaire neutre des clairières à jonction** (sans aucun ancien candidat) : une seule vraie clairière à l'orthophoto, **B3, 45.40910 N 6.01929 E** (2 395 m, cap 202°, lieu-dit « le Marais », ruisseau du Papet). Les jonctions du versant est et sud-est sont presque toutes sous futaie fermée.

## 2. Pistes testées et fermées

| Dossier | Hypothèse | Résultat |
|---|---|---|
| `calque_machrie_moor/` | 3e et 11e = cercles **MM3** (pierre) et **MM11** (bois, enfoui) de Machrie Moor, reportés en calque à l'échelle « 3 → 11 = 10 stades » | L'identité colle à beaucoup de FAQ : écharde ; matériaux (refus de l'auteur) ; « leur nature » (FAQ8 L171) ; l'île au sud aide à décoder l'enl. 11 ; pierres « 3 » et « ? » de l'enl. 11. Mais quatre reports échouent : 3 sur la tour au nord, orienté solstice, 1 sur la tour, 5 sur la tour. De plus, FAQ05-172 (« à 1 % près ») et 07-120 (distance réelle) vont contre toute mise à l'échelle. **Rejeté comme mécanisme (≈ 5 %).** |
| `franchissements_tous_ruisseaux/` | 3e et 11e = franchissements d'un ruisseau (fil « traversée », obole, Styx) | 22 ruisseaux, 0 paire (k, k+8) à 1 850 m ± 1 %. **Réfuté.** |
| `anneaux_crypto/` | « Porteur + nombre de maillons » donne une lettre ou un élément de série | Tué par FAQ8 L592 (les maillons « auraient pu être placés ailleurs ») et L698 (une erreur de comptage « n'est pas grave »). La lecture Navarre (A27) reste. **< 3 %.** |
| `six_C/` | Le dernier C et la figure des six C donnent les 3e et 11e | Dernier C = Grande-Chartreuse (65 %), il confirme E11. « Orienter / compléter » est la même paire de mots que pour le « ? » de l'enl. 11. Aucune longueur ni aucun angle utile. **≈ 10 %.** |
| `ecurie_ruine_cloche/` | Écurie de l'enl. 4, ruine et cloche de l'enl. 12 | Confirment Hugues et la zone, rien de plus (85 %). Fait vérifié : la tour d'Avalon est ronde. |
| `apotres_livres/` | Apôtres des marges et livres chiffrés comme série | Aucune liste canonique ne colle ; l'auteur rattache les livres à E8. **≈ 2 %.** |
| `chemin_de_croix_reel/` | Un vrai chemin de croix en plein air près de la tour | Aucun (web, OSM, toponymes). Aucune règle de placement dans les textes. |
| `stations_depuis_rempart/` | Station 1 au rempart, stations équidistantes (pas de 231,25 m), côté soleil levant ; clairière à la station 11 (2 312 m) ou 14 (3 006 m) | Aucune jonction convenable (ruisseau, bâti, visibilité). **Réfuté.** |
| `crucifixion_troisieme_heure/` | Mc 15,25 : la 11e station sur le rayon du soleil de tierce (125,5°) | Station 3 au rempart : jonctions sur le Rebouchet, mais cachées → réfuté. Variante équidistante : touche un ancien candidat, au niveau du hasard (10 %). **≈ 10 %.** |
| `ciel_passion/` | Le ciel de l'enl. 9 lu par la Passion | Croix entre Soleil et Lune (≈ 10 %). Le croissant est décroissant, donc pas de date pascale. Constellations, Arma Christi, comput, douze tribus : échec. Placements est (90°, 99,5°) réfutés. |
| `inventaire_clairieres/` | Liste neutre des clairières à jonction (BD TOPO végétation et bâti, ortho IGN au mètre) | Une vraie clairière : B3 (sud-sud-ouest). Sert de liste de contrôle, pas de preuve. |
| `distances_pelerins/` | Distances mesurées par les pèlerins (Pascha 1563, Séville 1521, Werro 1581) | Romans écarté (40 stations ; 3 = Gethsémani, 11 = flagellation). Station 3 → Calvaire = 1 884 m en passus (+1,9 %, réfuté) ou 927 m en pas communs (5 stades à 0,2 %, coïncidence). Werro non accessible. |

## 3. Le chemin de croix face aux FAQ

| Réponse de l'auteur | Stations 3 et 11 |
|---|---|
| Même nature, un de chaque (06-009, 06-216) | deux stations |
| Pas d'écharde sur la 3e, possible sur le 11e (07-068) | 3 = première chute, sur le pavé ; 11 = clouage sur la croix en bois |
| Un 13e existe mais ne mène pas au bon endroit (06-133) | 13 = descente de croix |
| 8e et 16e « incorrects » (FAQ8 L566) | pas de 16e station |
| Directement de 3 à 11, mais par des étapes intermédiaires (04-115) | stations 4 à 10 |
| Matériaux différents ? refus (FAQ8 L630) | pierre / bois |
| « Tombée par trois fois » (texte d'E12) | les trois chutes (stations 3, 7, 9) |
| Titres : *Ecce homo* (3e), *Consummatum est* (11e) | moments de la Passion |
| Ce qui manque | **la règle de placement depuis le rempart**, et la question « marcher surtout sur l'une des deux » |

## 4. Observations à reprendre

1. **« L'endroit m'est apparu au matin, illuminé par l'astre glorieux. »** Au lever du soleil, le versant est (Belledonne) est à contre-jour derrière une crête à 12°, alors que la plaine et les pentes tournées vers l'ouest sont en pleine lumière. Le lieu « illuminé » vu du rempart pourrait donc être à l'ouest ou au sud-ouest, pas à l'est comme l'a toujours supposé l'équipe.
2. **25 mars 1524** : Vendredi saint et Annonciation le même jour, l'année de la mort de Bayard ; premier jour de l'année ancienne. C'est une lecture du « jour dernier » qui relève de « l'architecture » (FAQ07-107).
3. **B3** est la seule clairière à jonction de l'inventaire neutre. Elle n'a été testée contre aucune règle.
4. **Narrateur** : FAQ8 L451 (un joueur le dit « connu des écoliers dans une autre matière que l'histoire ») et FAQ06-175 (a-t-il traduit un ouvrage clé pour l'enl. 9 ? pas de réponse). Ce sont des questions de joueurs, sans valeur de preuve, mais à confronter à la lecture « Bayard » (65 %).
5. **Pascha** : « les plaies du Sauveur furent six mille six cent soixante-six » ; et le Calvaire « fendu » à quatre pieds du trou de la croix.

## 5. Prompt proposé pour une prochaine session (Fable)

```text
Tu reprends l'énigme 12 (Ad vitam aeternam) de la chasse Exkalibur, dans /Users/nbrown/code/personnal/exkalibur_fable (n'ouvre jamais exkalibur/ ni exkalibur_astra/). Lis d'abord e12_lab/AGENTS.md, e12_lab/dossier/00_etat_des_faits.md, e12_lab/dossier/contraintes_E12.md, e12_lab/dossier/enigmes/textes_parchemin.md, puis solutions/travail/A71_E12_transversaux_chemin_de_croix.md (ce qui a déjà été testé et fermé : ne le refais pas).

Règles de l'utilisateur :
- Les réponses de l'auteur (FAQ) sont les contraintes ; une hypothèse qui en contredit une est fausse.
- Le joueur n'a que le parchemin, des recherches en ligne et MyMaps / Google Maps. Les couches IGN servent à vérifier, jamais à produire.
- N'utilise aucun ancien candidat (K1, K2, K4, N1, M2, etc.) ; l'ancienne solution d'E12 n'est que des fragments possibles. Fais tes propres points.
- Écris une prédiction dans e12_lab/hypotheses/<nom>/prediction.md avant tout calcul ; compte les essais et estime le hasard.

Question : on admet provisoirement que les « troisième et onzième » sont les stations 3 et 11 du chemin de croix, que le ciel de l'enluminure 9 montre la Croix entre le Soleil (l'aurore) et la Lune, et que le « jour dernier » est le 25 mars (Vendredi saint et Annonciation en 1524). Cherche la règle qui pose ces deux stations depuis le chemin de rempart de la tour d'Avalon (45.4291 N, 6.0308 E ; rue du Rempart 45.42977 N, 6.03118 E), à 1 850 m ± 1 % l'une de l'autre, et qui mène à une jonction de chemins dans une clairière, au bord d'un ruisseau, loin de tout bâtiment, visible du rempart. Pistes non testées :
1. « l'endroit m'est apparu au matin, illuminé par l'astre glorieux » : un lieu éclairé par le soleil levant, vu du rempart, est plutôt à l'ouest ou au sud-ouest (versant est à contre-jour) ;
2. ce que veut dire « il faudra marcher surtout sur l'une des deux » (06-247) pour une station ;
3. le rôle de l'épée, « dernière clé » et « dernière intuition cruciale » pour la clairière (FAQ8 L479, L545), en lien avec la Croix ;
4. le mur d'enceinte et la terrasse sommitale en bois de la tour (rapport Pichat 2018) comme « chemin de rempart ».
Contrôle tes points avec l'inventaire neutre e12_lab/hypotheses/inventaire_clairieres/ et l'orthophoto IGN. Si aucune règle ne sort, dis-le, et propose plutôt une autre nature des 3e et 11e qui respecte toutes les FAQ du registre.
Écris le résultat dans e12_lab/hypotheses/<nom>/resultat.md et termine par un tableau des confiances.
```

## 6. Fichiers et sources

- Dossiers : `e12_lab/hypotheses/{calque_machrie_moor, franchissements_tous_ruisseaux, anneaux_crypto, six_C, ecurie_ruine_cloche, apotres_livres, chemin_de_croix_reel, stations_depuis_rempart, crucifixion_troisieme_heure, ciel_passion, inventaire_clairieres, distances_pelerins}`.
- Note sur `inventaire_clairieres/` : `clairieres.json` contient la liste élargie (lisières de la plaine) ; B3 est dans `jonctions_boisees_ouverture.json` (vignettes dans `vignettes_jonctions_boisees.jpg`).
- Sources principales :
  - C. Pichat, avant-projet de restauration de la tour d'Avalon, oct. 2018 (franceboisforet.fr) ;
  - Ville de Romans, « Focus » sur le Grand Voyage, 2016 ;
  - J. Pascha, *Spiritual Pilgrimage of Hierusalem* (karmelitani.org) ;
  - Via Crucis de Séville (Wikipédia) ;
  - e-codices (recherche « Werro ») ;
  - Canmore, HES et Wikipédia pour Machrie Moor (A47).
