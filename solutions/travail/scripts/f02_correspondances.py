# Fil 2 : les tables de correspondance (signes -> planètes, planètes -> jours, émaux -> planètes),
# avec leurs sources, placées avant le tableau d'ensemble.
p = 'solutions/F02_zodiaque_planetes_couleurs.md'
s = open(p).read()
i_big = s.index("### Le tableau d'ensemble")
i_deux = s.index("### Les deux tables")
i_ou = s.index("## Où on le voit")
big = s[i_big:i_deux]
deux = s[i_deux:i_ou]
code = deux[deux.index("La seconde est propre au parchemin"):].strip()
code = code.replace("La seconde est propre au parchemin : chaque lettrine",
                    "**Le code des lettrines** est propre au parchemin : chaque lettrine", 1)
code = code.replace("Les deux tables ne diffèrent que sur Mercure, pourpre chez Sicile,",
                    "Le parchemin ne s'écarte de Sicile que sur Mercure, pourpre chez Sicile,", 1)
assert "**Le code des lettrines**" in code and "Le parchemin ne s'écarte" in code

corr = """### Les correspondances et leurs sources

Le tableau d'ensemble enchaîne trois correspondances, qui viennent de trois sources différentes.

**Les signes et leurs planètes maîtresses.** C'est le système des domiciles, fixé par Ptolémée (*Tétrabible*, I, 17, IIe siècle) et repris par toute l'astrologie médiévale. Il ne compte que les sept astres visibles à l'œil nu : le Soleil et la Lune gouvernent un signe chacun, les cinq planètes deux signes chacune. Les planètes découvertes plus tard (Uranus, Neptune, Pluton) n'y ont pas de place.

| Planète | Signes gouvernés | Textes |
|---|---|---|
| Soleil | ♌ Lion | 5 |
| Lune | ♋ Cancer | 4 |
| Mercure | ♊ Gémeaux, ♍ Vierge | 3, 6 |
| Vénus | ♉ Taureau, ♎ Balance | 2, 7 |
| Mars | ♈ Bélier, ♏ Scorpion | 1, 8 |
| Jupiter | ♐ Sagittaire, ♓ Poissons | 9, 12 |
| Saturne | ♑ Capricorne, ♒ Verseau | 10, 11 |

**Les planètes et les jours.** C'est la semaine planétaire, en usage dans l'Empire romain dès le Ier siècle. Chaque jour porte le nom de l'astre qui gouverne sa première heure, les heures étant attribuées tour à tour dans l'ordre dit chaldéen, du plus lent au plus rapide : Saturne, Jupiter, Mars, Soleil, Vénus, Mercure, Lune. Dion Cassius l'explique au IIIe siècle (*Histoire romaine*, XXXVII, 18-19).

| Planète | Jour latin | Jour français | Remarque |
|---|---|---|---|
| Soleil | *dies Solis* | dimanche | le nom français vient de *dies dominicus*, le jour du Seigneur |
| Lune | *dies Lunae* | lundi | — |
| Mars | *dies Martis* | mardi | — |
| Mercure | *dies Mercurii* | mercredi | — |
| Jupiter | *dies Iovis* | jeudi | — |
| Vénus | *dies Veneris* | vendredi | — |
| Saturne | *dies Saturni* | samedi | le nom français vient de *sambati dies*, le jour du sabbat |

**Les émaux et les planètes.** C'est l'héraldique ancienne : le héraut Sicile (Jean Courtois, *Le Blason des couleurs en armes, livrées et devises*, vers 1435-1458 ; Legh 1562 et Bossewell 1572 en Angleterre) associe aux sept émaux une pierre et une planète. L'auteur dit des couleurs qu'elles « ont une signification communément admise, qui n'a pas varié dans les codes secrets que j'ai pu utiliser depuis le Moyen Âge » (FAQ02-088). La dernière colonne donne ce qu'on observe sur les lettrines.

| Émail | Couleur | Pierre | Planète (Sicile) | Sur les lettrines |
|---|---|---|---|---|
| or | jaune | topaze | Soleil | texte 5, et le A du préambule |
| argent | blanc | perle | Lune | texte 4 |
| gueules | rouge | rubis | Mars | textes 1 et 8 |
| pourpre | violet | améthyste | Mercure | aucune : Mercure est en argent bleuté (textes 3 et 6) |
| azur | bleu | saphir | Jupiter | texte 9, « bleu royal tirant vers le violet » ; le texte 12 est en arc-en-ciel |
| sinople | vert | émeraude | Vénus | textes 2 et 7 |
| sable | noir | diamant | Saturne | textes 10 et 11 |

""" + code + "\n\n"
s = s[:i_big] + corr + big.rstrip() + "\n\n" + s[i_ou:]
open(p, 'w').write(s)
print('ok')
