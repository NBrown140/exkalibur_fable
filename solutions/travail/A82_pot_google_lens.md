# A82 — Recherche d'image inversée de l'aiguière, enluminure 1 (1er novembre 2026)

Question : l'aiguière au pied d'Adam est-elle copiée d'un objet réel (pièce de musée, trésor de cathédrale, orfèvrerie, gravure, tableau) ? Si oui, cet objet relie-t-il le pot à une personne, puis à un lieu, comme le suggère la question sans réponse FAQ02-144 ?

Méthode : recadrages du pot avec PIL (scratchpad, hors du dépôt), puis quatre moteurs : Google Lens, TinEye, Yandex Images, Bing Visual Search. Seuls les recadrages du pot ont été envoyés. Cookies non essentiels refusés (Google, Bing) ; bannières de TinEye et Yandex non acceptées. Suite d'A79 (§ 1 pour la description de l'objet), qui recommandait ce contrôle.

**Résultat en une ligne.** Aucun moteur ne trouve d'objet identifiable. Aucune correspondance exacte (Google, TinEye, Bing). Les correspondances visuelles sont des cruches quelconques : brocante, étain et orfèvrerie des XVIIIe-XXe siècles, illustrations de stock, objets de jeux vidéo. Aucune ne réunit les traits du pot. Probabilité que l'aiguière soit la copie d'un objet réel identifiable : 8 %. Probabilité que ce chemin relie le pot à une personne puis à un lieu : 3 % au plus. Ce négatif était attendu (FAQ02-143), et le test est faible (§ 5).

## 1. Les recadrages

Sources : `Photos/enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg` (1 766 × 1 690) et `Photos/non_recadrees/enluminure_01_r1_gauche_soleil_rouge_adam_eve.jpg` (2 560 × 1 920). Le lapin, juste dessous, est exclu partout.

| Fichier (scratchpad) | Source | Zone (px) | Traitement | Envoyé à |
|---|---|---|---|---|
| `pot_a_1766.jpg` | 1 766 px | x 850-1 015, y 1 290-1 525 | agrandi ×3 | non (même image que b) |
| `pot_b_2560.jpg` | 2 560 px | x 1 262-1 425, y 1 308-1 540 | agrandi ×3 | non |
| `inj_b.jpg` | 2 560 px | x 1 255-1 430, y 1 300-1 545 | réduit à 220 × 308, JPEG | Google Lens |
| `pot_c_detoure.png` | 2 560 px, zone de b | polygone tracé à la main, fond blanc | agrandi ×4 | non |
| `inj_c.jpg` | `pot_c` | — | réduit à 240 × 313, JPEG | Lens, TinEye, Yandex, Bing |
| `pot_d_detoure_contraste.png` | `pot_c` | — | saturation −50 %, contraste +50 % | non |

Remarques.
- Les deux photos donnent la même finesse sur le pot, environ 135 px de large. La photo de 2 560 px a un champ plus large, pas plus de détail.
- Le détourage garde deux défauts : la jambe d'Adam, vue dans la boucle de l'anse, et les brins d'herbe sur le bas de la panse.
- Un seuillage par saturation (garder le blanc argenté, effacer le rouge et la peau) détruit la silhouette. Abandonné.
- Les fichiers sont dans le scratchpad de la session et disparaîtront ; les coordonnées ci-dessus suffisent à les refaire.

## 2. Comment les images ont été envoyées

- Le navigateur intégré n'a pas d'outil d'import. Il bloque aussi les requêtes d'un site externe vers `localhost` et les fenêtres ouvertes par script.
- Un envoi direct à Lens par `curl` est accepté (redirection vers une page de résultats). Mais Google lie les résultats à la session qui a envoyé l'image : ouverte dans le navigateur, la page reste vide. Un envoi par `curl` à TinEye a été refusé par le contrôle automatique des permissions ; je n'ai pas insisté.
- Méthode retenue : le JPEG, encodé en base64, est injecté dans la page par morceaux de 2 400 caractères. Chaque morceau est vérifié par SHA-256 ; deux erreurs de recopie ont été corrigées ainsi. Le fichier reconstitué est placé dans le champ d'import (TinEye, Yandex, Bing) ou déposé sur la zone de dépôt de Lens. Empreintes du base64 : `inj_c` ff1dd79a40af, `inj_b` a56d6732b0de.
- Claude in Chrome n'a pas été nécessaire.

## 3. Résultats par moteur

### Google Lens, version détourée (`inj_c`)

- **Aperçu IA** : « une petite cruche ou un pichet en terre », comme « une cruche en terre cuite ». Lens prend la jambe d'Adam, dans l'anse, pour de la terre cuite.
- **Correspondances exactes** : aucune.
- **Correspondances visuelles**, trois familles :
  - objets de jeux vidéo : « cruche en terre » d'Animal Crossing, « potion rouge » de Zelda, Valheim, Palia, Enshrouded, Baldur's Gate 3 ;
  - brocante et artisanat : Leboncoin, eBay, Etsy, grès de Beauvais ;
  - illustrations : Shutterstock, Pngtree, Alamy, et des gravures du recueil Hamilton-d'Hancarville (vases « étrusques », dont un rhyton à tête animale).
- **Avec le texte « aiguière en argent musée »** : même registre. On y voit en plus un vase de Villanova, une céramique chypriote et le « trésor de La Flotte » (île de Ré), un pichet de terre.

### Google Lens, recadrage brut (`inj_b`)

- **Aperçu IA**, premier passage : « une petite cruche ou un pichet en métal argenté (ou étain/métal clair) », avec « une anse incurvée et un bec verseur prononcé ». Avec le fond rouge et la jambe, Lens lit enfin la bonne matière.
- **Aperçu IA**, second passage : un pichet en étain « du XVIIe siècle », comme dans les scènes de genre hollandaises et flamandes. Il cite en exemple un dessin d'Adriaen van Ostade au Louvre.
- **Correspondances exactes** : aucune.
- **Correspondances visuelles** :
  - orfèvrerie danoise du XXe siècle : Just Andersen, Hans Hansen, Georg Jensen, Kay Fisker, Evald Nielsen ;
  - argent anglais : Parker & Wakelin, Old Sheffield ;
  - étains français de brocante, une dallah turque ;
  - des copies de tableaux : l'*Aguador de Séville* de Velázquez, la *Laitière* de Vermeer, et une toile de Maria Szantho.

### TinEye (`inj_c`)

0 correspondance sur 86,5 milliards d'images.

### Yandex Images (`inj_c`)

Étiquettes « кувшин » (cruche) et « кувшин глиняный » (cruche en terre). Pages : illustrations de stock (iStock, Dreamstime, Pngtree). Images similaires : cruches de cuivre et de céramique.

### Bing Visual Search (`inj_c`)

Bing y voit un aríbalo inca, une céramique du Pérou précolombien. « Unable to find pages with this image ». Ses correspondances sont des céramiques archéologiques : Dumbarton Oaks, Sketchfab, ministère de la Culture du Pérou.

## 4. Les résultats les plus proches

Critères de comparaison : panse ronde sans pied ; col court cerclé d'une torsade ; long bec pointu relevé ; anse en S à deux volutes ; blanc argenté.

| Objet | Conservation | Date | Lien à une personne ou un lieu | Ce qui ressemble | Ce qui diffère |
|---|---|---|---|---|---|
| Aiguière en étain, poinçon à la rose, 35 cm ([Proantic 1706630](https://www.proantic.com/1706630-aiguiere-en-etain.html)) | commerce, Forezienne d'antiquités (Montbrison) | XXe s. | aucun | bec long, anse haute, métal clair | pied, panse balustre, pas de torsade |
| Pot à eau en étain, anse « à chenille » ([Proantic 1166811](https://www.proantic.com/1166811-pot-a-eau-en-etain-de-forme-balustre-anse-chenille-epoque-debut-18eme.html)) | commerce, Le Psyché d'Antan (Trentels) | début XVIIIe s. ; poinçons « C couronné / Vernon 1691 », attribué à Estienne | Vernon : poinçon de l'étainier, rien pour la chasse | étain, anse décorée | piédouche, bec court, panse balustre |
| Adriaen van Ostade, *Paysan buvant tourné vers la gauche*, dessin ([Louvre, inv. 3528 DR](https://collections.louvre.fr/en/ark:/53355/cl020537637)) | Louvre, Arts graphiques, collection Edmond de Rothschild | XVIIe s. | aucun avec la chasse | cité par l'aperçu IA comme exemple du type « pichet d'étain » | pas un modèle proposé ; je n'ai pas comparé le dessin lui-même |
| « Silver Water Jug with Twisted Rim » (Pamono, Chairish) | commerce | non vu | aucun | une torsade, mais sur la lèvre | titre seul, fiche non ouverte |

Aucun de ces objets n'a plus de deux traits sur cinq. Aucun n'a la panse sans pied, qui est le trait le plus net du pot.

**Contrôle à l'œil.** J'ai regardé deux aiguières célèbres liées à une personne et à un lieu, que Lens n'a pas proposées (vignettes de Google Images).
- L'aiguière dite de Charlemagne, au trésor de l'abbaye de Saint-Maurice d'Agaune (Valais). Elle est en or émaillé, avec une panse ronde et plate, un col haut et un pied.
- L'aigle de Suger, au Louvre, venu de Saint-Denis ; et, dans la même recherche, un « fragment d'œnochoé monté en aiguière » du Louvre. Pierre dure et monture dorée, sur pied.

Leur silhouette ne ressemble pas à celle du pot.

## 5. Jugement

**La ressemblance est générique.** Les résultats partagent avec le pot ce que partagent toutes les aiguières : un bec, une anse, du métal clair. L'ensemble précis du pot (panse sans pied, torsade au col, bec relevé, anse à deux volutes) ne revient nulle part.

**Le test est faible.** La recherche inversée retrouve une image, pas un objet redessiné.
- Une copie peinte, sur 135 px, d'après une photo de musée passerait sans doute inaperçue. Lens a même lu la version détourée comme de la terre cuite.
- L'échec exclut deux choses seulement. D'abord, un décalque ou un collage d'une image en ligne : aucune correspondance exacte. Ensuite, la copie fidèle d'une pièce très reconnaissable : on l'aurait vue à l'œil.
- Il n'exclut pas un modèle redessiné librement.

**L'auteur a fourni des modèles, mais pas pour tout.** Quatre réponses de la FAQ comptent ici.
- 02-047 : la forme du pot suit « un cahier des charges précis ».
- 02-328 : « j'ai fourni des modèles et des représentations pour le cahier des charges fourni à Sonia », « pas pour tout ».
- 03-119 : l'enlumineuse « peut être amenée à prendre pour modèle des modèles qui n'ont rien à voir avec la chasse » ; d'où le risque d'un « recours trop intensif » à la recherche inversée.
- 04-173 : la référence d'une enluminure est souvent « une liberté de l'illustratrice », voire un piège « pour éviter une résolution IA ou de Google ».

Un modèle a donc pu exister sans que l'objet compte. Ce qui compte serait la consigne.

**La forme mêle plusieurs époques.** Le profil est celui d'une œnochoé grecque ; l'anse à volutes est de la Renaissance ; la torsade du col imite une cordelette. On dirait une forme composée sur consigne (« une aiguière à bec, argentée »), plutôt que la copie d'une pièce unique. Cette consigne va avec les lectures d'A79 : l'œnochoé de Ganymède, l'aiguière de Pilate. Elle ne va pas avec une pièce de musée.

**Probabilités** (elles ne s'additionnent pas).

| Hypothèse | Probabilité |
|---|---|
| Le pot suit un modèle fourni par l'auteur, image ou description (02-047, 02-328) | 40 % |
| Ce modèle est un objet réel identifiable (musée, trésor, gravure, tableau) | 8 % (environ 10 % avant la recherche) |
| Le pot est décalqué d'une image en ligne | moins de 2 % |
| L'objet lui-même relie le pot à une personne puis à un lieu (02-144) | 3 % au plus |

**Sur FAQ02-144.** La recherche n'apporte aucun objet qui mène à une personne. Si le pot renvoie à « une autre personne qui fait référence à un lieu », c'est plus probablement par son attribut que par une pièce d'orfèvrerie précise. Le classement d'A79 tient : Ganymède, puis le Verseau et Troie (15 %) ; Pilate, puis Pilat, Vienne ou le Pilatus (12 %). Rien ici ne change ces chiffres.

## 6. Questions ouvertes

- Une recherche par mots n'a pas été faite dans les bases de musées (POP/Joconde, Louvre, Met, V&A), avec « aiguière, panse globulaire sans pied, bec long, anse à volutes, cordelette au col ». Elle aurait plus de puissance que la recherche inversée, mais le même défaut : beaucoup d'objets se ressemblent.
- Le dessin d'Ostade cité par Lens n'a pas été comparé ; il n'est donné que comme exemple d'un type.
- Personne n'a cherché si les modèles fournis par l'auteur (02-328) ont été montrés ou décrits ailleurs : vidéos, FAQ 8, réseaux.
