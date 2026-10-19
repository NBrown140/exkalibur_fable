# A48 — Dériver 65° depuis les textes, enluminures et FAQ (19 oct. 2026, demande utilisateur)

## 1. « Bayard était assis à quelle position sur la Table ? »
**Nulle part.** Bayard (1476-1524) n'est pas parmi les 24 noms peints de la Table de Winchester (mesures A21). L'auteur refuse de dire si le dernier chevalier en fait partie (FAQ04-021 : NRP) mais dit qu'un jeu de cartes aide à l'identifier (FAQ07-071) : valets Ogier, La Hire, Hector, Lancelot, pas Bayard. Seuls Lancelot (siège 2, cellule 27,4-41,0°) et Hector (siège 18, 249,9-263,7°) sont à la fois valets et sur la Table. Aucune cellule, limite ou convention symétrique n'atteint 65° à moins de 2,3° (A21, 856 valeurs, niveau du hasard). Cas Bedivere (« last of all his knights ») : siège 8 = 115,2° en table régulière, 180° − 115,2° = 64,8° ; mesuré sur la vraie table 117,35° → 62,65° : à ±2° seulement, donc non retenu.

## 2. Nouvelle piste : l'angle est le **lever du soleil** à Saint-Palais le jour du dernier chevalier
Indices : « lever l'ancre » / « à l'horizon » ; angle « par rapport à un cercle » (cercle d'horizon, FAQ04-059) ; angle « quasiment parfait » (07-267) ; « Connu le calendrier grégorien ? NRP » (FAQ 8) : la réponse est évitée alors qu'une conversion julien/grégorien changerait le résultat ; l'identité du narrateur et sa date (JJ/MM/AAAA) sont requises avant la fin (brief) ; le « jour dernier » d'E12 (lever du soleil sur place : 63,95° à Avalon, jour identique) suit la même mécanique.

Calcul (Meeus, `scripts/a48_lever_soleil.py`), Saint-Palais 43,3292 N, mort de Bayard = 30/04/1524 **julien** (déclinaison solaire +17,53°) :
| convention | azimut |
|---|---|
| centre à 0° (géométrique) | 65,54° |
| centre à −0,567° | **64,95°** |
| bord supérieur −0,833° (convention usuelle) | 64,67° |
Même date lue **grégorien proleptique** (outil naïf, sans conversion) : 68,8-69,6° : hors cible. Autres dates : Mézières 27/09/1521 = 96,7°, Marignan 14/09/1515 = 89,4°, Vendredi saint 14/04/1524 = 71,8°, Pâques 71°.
Cap géodésique Saint-Palais → tour d'Avalon = 64,97° ; Château Bayard 64,99-65,06° selon coordonnées.

## 3. Poids
- Fenêtre ±0,6° (précision du cap exigée) autour de 65° : la probabilité qu'une date donnée y tombe est ≈ 2 % ; avec ~8 dates candidates, ≈ 15 %. Le résultat est donc à peine au-dessus du hasard, malgré un accord à 0,02° pour une convention.
- Mécanisme séduisant (cohérent avec « lever », « horizon », NRP grégorien, date du narrateur) mais **contredit** par la FAQ 8 : l'angle ne se déduit pas d'un nombre de la bio (« Aucun des deux »), par FAQ06-088 (l'angle ne se trouve pas dans une énigme précédente) et il suppose que le dernier chevalier est Bayard.
- **Test décisif non fait :** demander à la FAQ si la date du dernier chevalier intervient dans l'angle, ou si l'auteur a utilisé un calculateur d'azimut solaire.
