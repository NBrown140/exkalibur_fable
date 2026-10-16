# A19 — FAQ 8 : « avant-dernier C » sur l'ultime traversée ?

Rapport du 15 octobre 2026. Question posée : dans la FAQ 8, l'auteur dit-il vraiment « avant-dernier C » à propos de l'ultime traversée d'E11 ? Si oui, est-ce un lapsus ou une affirmation ?

## 1. Sources

| Source | Nature | Accès |
|---|---|---|
| FAQ 8 en vidéo, live du 4 juin 2026, publiée sur YouTube le 5 oct. 2026 : https://www.youtube.com/watch?v=jHOenwb2H6I (environ 1 h 26 min) | enregistrement original | public |
| Sous-titres automatiques YouTube en français (`fr` = `fr-orig`, générés automatiquement ; pas de sous-titres manuels) | reconnaissance vocale n° 1 | public, récupérés avec `yt-dlp --write-auto-subs` |
| `outils_scratch/faq8.txt` du dépôt github.com/guuigs/exkalibur | texte aplati du PDF ci-dessous | public |
| `vault_EXKALIBUR/_Resolution/Communaute/FAQ8_2026-06-04_transcription_auto.pdf` (même dépôt), publié sur le Discord officiel (#audios-faq), créé le 4 juin 2026 à 22 h 59 | reconnaissance vocale n° 2, autre moteur (horodatage SRT, étiquettes « [Speaker 0] ») | public dans le dépôt |

Les horodatages du PDF et de la vidéo YouTube concordent à une seconde près : il s'agit du même enregistrement.

## 2. Le passage exact (vers 04:37 – 05:02)

La question, écrite par un joueur, est lue à voix haute par l'auteur :

> « Cher Étienne, dois-je m'inquiéter si la distance calculée pour mon ultime traversée ne me fait pas survoler un dernier C et me fait arriver à un peu plus d'un pour cent de marge après mon chemin de rempart ? » (PDF, 00:04:37)

Réponse (PDF, 00:04:48 – 00:05:01) :

> « Alors un pour cent, on reste dans les ordres de grandeur, donc je ne m'affolerai pas si j'étais vous. Et par contre, il me semblerait important que vous survoliez, pas exactement peut-être, mais que vous passiez tout proche d'un avant-dernier C, en effet. »

Version des sous-titres YouTube (04:48 – 05:01) : « … que vous survolier pas exactement peut-être, mais que vous passiez tout proche d'un avant-dernier C. En effet, ». Le mot « avant-dernier » est au repère 04:59.

Juste avant vient une question de « Felodie » sur « à travers les bois » ; juste après, une question sur le sens de la grande épée dans les enluminures. Ce sont deux sujets sans rapport : la réponse n'est donc pas influencée par une question voisine sur l'avant-dernier C.

## 3. Méthode de vérification

1. Clonage du dépôt guuigs, puis recherche de « dernier C », « avant-dernier » et « survol » dans `faq8.txt` et dans le PDF (extrait avec `pdftotext`).
2. Repérage de la vidéo publique de la FAQ 8, référencée dans `indices_interview_etienne_picand.md` et `sommaire_informations_annexes_excalibur.md`.
3. Téléchargement des sous-titres automatiques YouTube, puis dédoublonnage des sous-titres déroulants et recherche des mêmes mots.
4. Tentative de retranscription indépendante avec Whisper sur un extrait audio de 04:30 à 05:15. **Échec** : YouTube refuse le flux (HTTP 403, un jeton « PO » est exigé pour les flux audio) ; il ne reste que les vignettes. Nous ne sommes pas allés plus loin : aucune connexion, aucun contournement. L'audio du Discord exigerait une connexion, donc il n'a pas été utilisé.
5. Comparaison avec les FAQ 1 à 7 (`faq_1_a_7_transcription.txt`).

**Résultat : deux moteurs de reconnaissance distincts entendent tous deux « d'un avant-dernier C ».** Les deux textes diffèrent ailleurs (« je ne m'affolerai pas » / « je m'fouleraai », « Montsalavage » / « mon salvage »), ce qui montre qu'ils ne se recopient pas. Inventer deux fois de suite la syllabe « a-vant » paraît très improbable. **L'auteur a donc bien prononcé « avant-dernier C ».** Ce n'est pas une erreur de transcription. Seule réserve : personne ne l'a écouté directement.

## 4. Lapsus ou affirmation délibérée ?

**Verdict : lapsus très probable (≈ 85-90 %) pour « dernier C ». Ce n'est ni une correction ni une affirmation délibérée.**

Ce qui va dans ce sens :

1. **Il répond à la question du joueur sans la corriger.** Il reprend le verbe du joueur (« survoler ») et son article (« un … C »), et conclut par « en effet », ce qui confirme l'inquiétude du joueur. Rien n'indique qu'il redresse le joueur (on n'entend ni « non, pas le dernier », ni « plutôt »). Le « par contre » marque le passage du premier point (la marge de 1 %, sans gravité) au second (le C, important). Il ne s'oppose pas au mot « dernier ».
2. **Il contredit des réponses antérieures nettes.** FAQ06-252 : « le sixième et dernier C est un point de passage. Nous arrêtons-nous sur ce C ou bien passons-nous dessus ? — Vous passez dessus. » Et FAQ06-071 : « Le dernier C… c'est un point de passage. — Oui. » FAQ07-178 : le dernier C « va vous aider » pour Consummatum est. Le C survolé pendant l'ultime traversée est donc le **6e et dernier**. La FAQ 8 nuance seulement « dessus » en « pas exactement peut-être, mais tout proche ».
3. **Dans la même FAQ 8, « avant-dernier C » désigne le résultat d'E9**, qu'on atteint au sol depuis la croisée des chemins. Le bilan d'ouverture (01:18 – 01:36) range les éléments dans l'ordre des énigmes : « l'arme serviteur du Graal, le château de la gardienne de lumière et l'avant-dernier C » (E8 à E10), puis « Montsalvage, le dernier chevalier et la distance à parcourir… l'ultime traversée » (E11), puis « le narrateur et le chemin de rempart » (E12). L'avant-dernier C appartient donc au bloc d'avant l'ultime traversée. À 09:25 (« pour arriver à l'avant-dernier C » dans Noli me tangere), on retrouve la même valeur, dans une question de joueur.
4. **Ce genre de glissement improvisé est habituel chez l'auteur.** Il a déjà reformulé d'autres réponses, par exemple « c'est le dernier que le narrateur a pu connaître… euh… non, pas exactement » ou « le lieu qui a été découvert grâce au dernier chevalier », après une première réponse jugée ambiguë. Ici, il enchaîne « dernier C » (question) puis « avant-dernier C » (réponse) en une phrase.

Ce qui irait contre :

- le mot est prononcé clairement et l'auteur ne se reprend pas ;
- théoriquement, un tracé pourrait passer près du 5e C **et** du 6e C. Mais aucune FAQ n'évoque un repassage par l'avant-dernier C, et FAQ07-280 (« à l'exception du dernier et avant-dernier C… ») ne dit rien de tel.

## 5. Recensement des autres mentions dans la FAQ 8 (horodatage PDF ≈ vidéo)

| Repère | Passage | Valeur |
|---|---|---|
| 01:18 | « vous êtes très nombreux à avoir identifié… l'avant-dernier C » (YouTube : « l'avantdernier sein ») | 5e C = résultat d'E9, trouvé par beaucoup |
| 04:48 – 05:01 | « passiez tout proche d'un avant-dernier C, en effet » | **passage étudié** |
| 09:25 | Q : « la distance des quatre C… pour arriver à l'avant-dernier C ? » R : la distance « relie un à un les quatre C » (PDF : « avant-dernier seuil », coquille de l'ASR) | 5e C = Noli me tangere |
| 33:21 | « Le dernier C est-il présent sur la carte fournie… ? — Là-dessus, je ne répondrai pas. » | 6e C, sans réponse |
| 37:27 | « La combinaison des cinq C est-elle importante ? — … La réponse est oui. » | 4 + avant-dernier |
| 37:40 | « Est-ce que le dernier C correspond à la zone finale ? — Pareil. » (pas de réponse) | 6e C |
| 40:22 – 40:42 | « les six C, une fois reliés… ? — Vous aurez tout intérêt, en effet, à relier les six C. » | 6 C au total |
| 42:56 – 43:18 | « Le dernier C ainsi que le lieu de l'anneau du sacre (É4) jouent-ils le même rôle… ? — Non. » ; « le dernier C, il y a une certaine bataille ? — Je ne peux pas confirmer. » | 6e C |
| 01:01:53 | « La forme réalisée par six C… ? — C'est une très bonne question… » | 6 C |
| 01:14:57 | « Peut-on boire un coup au dernier C ? — … très bonne question. Je ne pourrais pas y répondre. » (PDF : « dernier ces ») | 6e C (cf. FAQ07-280) |

Bilan : dans toute la FAQ 8, « avant-dernier C » vaut partout le 5e C (E9) et « dernier C » le 6e C. La seule exception est le passage de 05:00, où « avant-dernier » apparaît dans un contexte (l'ultime traversée) qui, d'après FAQ06-252, est celui du dernier C. C'est l'anomalie isolée attendue d'un lapsus.

## 6. Conséquence pour E9 et E11

- **La chaîne E9/E11 n'est pas mise en cause.** Le fait que la droite Saint-Palais → tour d'Avalon passe à 439 km de Chartres ne réfute pas Chartres. Ce passage ne peut pas servir à départager Chartres et Chambord, ni à remettre en cause Montsalvage.
- **Ce qu'on peut garder (en lisant « dernier C »)** : l'ultime traversée doit passer **très près, pas forcément exactement**, du 6e C. Cela corrige la lecture stricte de FAQ06-252 (« vous passez dessus »). Une tolérance de quelques kilomètres est admise, ce qui est cohérent avec le classement d'E11 §4 / A16 §5 (une vingtaine de communes en C à ± 2 km de la droite). Ce passage confirme aussi qu'une marge d'environ 1 % sur la distance de l'ultime traversée reste « dans les ordres de grandeur ».
- **Risque résiduel (≈ 10-15 %)** : si l'auteur pensait vraiment à l'avant-dernier C, il faudrait une ultime traversée qui passe près du 5e C. Aucune chaîne connue ne le fait, et cette lecture contredit FAQ06-252. À suivre seulement si un « erratum » de l'auteur ou une discussion Discord l'affirme.
- **Action** : dans `09_noli_me_tangere.md` et `00_SOLUTION_FINALE.md`, le « point à vérifier en priorité » peut être déclassé. Le mot est bien prononcé, ce n'est pas une erreur de transcription, mais c'est très probablement un lapsus pour « dernier C » (ces fichiers ne sont pas modifiés par ce rapport). Si l'on veut une certitude complète, il reste à écouter soi-même la vidéo de 04:48 à 05:02.
