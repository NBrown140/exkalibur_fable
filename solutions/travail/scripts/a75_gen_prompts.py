import sys, pathlib
out = pathlib.Path(sys.argv[1])
CAND = {
 "B": ("Pierre Terrail, seigneur de Bayard", "v. 1476 – 30 avril 1524",
       "La très joyeuse, plaisante et récréative histoire… du bon chevalier sans paour et sans reprouche, par le Loyal Serviteur (1527) ; Les gestes ensemble la vie du preulx chevalier Bayard, de Symphorien Champier (1525)"),
 "V": ("Jean Parisot de La Valette, grand maître de l'Ordre de Saint-Jean de Jérusalem", "1494 – 21 août 1568",
       "le journal du siège de Malte de Francisco Balbi di Correggio (1567) ; l'histoire de l'Ordre de Giacomo Bosio (1594-1602) ; l'Histoire des chevaliers hospitaliers de l'abbé de Vertot (1726)"),
 "M": ("Thomas More", "7 février 1478 – 6 juillet 1535",
       "la Vie de Sir Thomas More par William Roper (vers 1557) ; la Vie par Nicholas Harpsfield (vers 1557) ; la Vie par Thomas Stapleton (1588) ; les œuvres et lettres de More lui-même"),
}
TACHES = {
 "1": ("le lien avec le mythe d'Arthur",
       """Les réponses de l'auteur à relire : FAQ06-031 (« le narrateur est très attaché au mythe d'Arthur et au mythe de la chevalerie en général »), FAQ07-140 (« lien très fort avec le mythe arthurien » ; la question parlait aussi de pouvoir politique et d'usage idéologique), FAQ04-116 (« un texte majeur, légende arthurienne du Moyen Âge, a-t-il fortement inspiré notre narrateur ? — Oui »), FAQ06-042, FAQ05-125, FAQ07-037, FAQ08-L538-539, FAQ08-L640-642, FAQ08-L967-968 (le narrateur sera-t-il d'accord avec la version arthurienne de Monmouth). Cherche s'il y en a d'autres (Arthur, arthurien, Table ronde, chevalerie, Graal, texte, roman, inspiré).

Ce qu'il faut faire :
1. Trouver en ligne le texte intégral des sources anciennes de la vie du candidat ({sources}) et, si possible, ses propres écrits. Y chercher en texte intégral : Arthur / Artus, Lancelot, Tristan, Table ronde, Galaad, Perceval, Gauvain, Merlin, Graal, Bretagne au sens des romans, neuf preux, romans de chevalerie, livres lus, toute comparaison du candidat à un héros arthurien. Donne chaque occurrence avec sa référence (chapitre, page, édition, URL).
2. Chercher dans les biographies modernes sérieuses une trace documentée d'un « texte majeur » arthurien du Moyen Âge qui l'aurait inspiré (lectures, bibliothèque, milieu, romans imprimés de son temps).
3. Dire ce que pourrait signifier pour lui « pas d'accord avec la version de Monmouth ».

Notes demandées : une seule, pour le lien arthurien (Résolu / Partiel / Non résolu), avec les contradictions directes éventuelles."""),
 "2": ("la « gardienne de lumière » et le combat d'une vie",
       """Les réponses de l'auteur à relire : sur la gardienne, FAQ05-104 (« le combat d'une vie de mon éventuel narrateur lui aura-t-il coûté sa gardienne de lumière ? — Très bonne question, et la réponse est oui » ; l'expression « gardienne de lumière » est d'abord celle du joueur), FAQ06-111, FAQ06-170, FAQ06-164, FAQ06-220, FAQ06-228 (la gardienne de l'énigme 10 « est faite de lumière »), FAQ07-194, FAQ08-L175-176, FAQ04-199, FAQ04-025. Sur le combat et la mort : FAQ06-038 (« trouvé son combat et s'y est donné corps et âme »), FAQ06-087 (« s'épuiser dans une dernière longue bataille, entre guillemets, pour racheter ses fautes — Oui »), FAQ04-103 (« quelque chose à se reprocher ? Non, pas grand-chose »), FAQ06-128 (« mort tragiquement ? » : il refuse de répondre, puis dit « il a en effet donné sa vie pour sa cause »), FAQ07-119 (« a subi des actes lâches »), FAQ06-116, FAQ07-235, FAQ04-094 (pureté, parti pris consensuel, bonne publicité). Cherche s'il y en a d'autres.

Ce qu'il faut faire :
1. À partir des sources anciennes ({sources}) et des biographies sérieuses, dresser la liste de toutes les lectures possibles de « sa gardienne de lumière » perdue à cause du combat d'une vie (personnes, êtres chers, protecteurs, la vue, la foi, un lieu, etc.). Pour chacune : la source exacte, si la perte est bien causée par « le combat d'une vie », et si elle s'accorde avec « faite de lumière ». Vérifie toute étymologie invoquée dans une source sérieuse.
2. Confronter sa mort, ses fautes éventuelles et sa réputation aux autres réponses ci-dessus.

Notes demandées : (a) la gardienne de lumière ; (b) « racheter ses fautes » face à « pas grand-chose à se reprocher » ; (c) « donné sa vie pour sa cause » et « actes lâches » ; (d) pureté consensuelle et bonne publicité. Pour chacune : Résolu / Partiel / Non résolu, et les contradictions directes éventuelles."""),
 "3": ("le jour de honte, le jour de gloire et la date de rédaction",
       """Les réponses de l'auteur à relire : date de rédaction, FAQ03-331 (« une date très particulière »), FAQ04-101 (reliée à un événement à cette date exacte), FAQ03-370 (point commun avec le narrateur), FAQ04-033 (très corrélée au narrateur), FAQ07-090, FAQ03-158 ; jours de honte et de gloire, FAQ06-040 (au moment de la rédaction, il n'avait pas encore transformé le jour de honte en jour de gloire), FAQ06-129 (temps compté, en partie), FAQ07-277, FAQ06-048 (jour de gloire dans sa biographie), FAQ07-163, FAQ07-206, FAQ08-L311, FAQ08-L391-392, FAQ05-009 (il ne répond qu'à « l'a-t-il fait »), FAQ05-129 (même couleur), FAQ07-022 (prix numérique, couleur métallique), FAQ06-095 (il n'a pas vécu le jour de honte), FAQ08-L131, FAQ06-037, FAQ08-L586-587 (plusieurs sens de lecture), FAQ07-107, FAQ07-033, FAQ07-103, FAQ07-155, FAQ08-L665-667 (« l'a-t-il fait à sa mort ? » : refus). Cherche s'il y en a d'autres.

Ce qu'il faut faire :
1. D'après les sources ({sources}) et les biographies sérieuses, dresser la liste des jours de gloire possibles du candidat, datés au jour près. Avec la fenêtre 1522-1548 et FAQ06-040 (il écrit avant son jour de gloire), lesquels restent possibles ? Si son meilleur jour de gloire est hors de la fenêtre, dis de combien.
2. Proposer le jour de honte le plus probable (réel, non vécu par lui, prix chiffré de couleur métallique, même couleur que le jour de gloire) et la date de rédaction la plus probable (date très particulière, reliée à un événement à cette date exacte, point commun avec lui), avec les faits de calendrier vérifiés (calendrier julien, jours de la semaine, fêtes) dans des sources fiables.
3. Vérifier que l'ensemble s'accorde avec « temps compté », « plusieurs sens de lecture » et « même couleur ».

Notes demandées : (a) le jour de gloire ; (b) le jour de honte ; (c) la date de rédaction. Pour chacune : Résolu / Partiel / Non résolu, et les contradictions directes éventuelles. Dis aussi si le candidat respecte la fenêtre 1522-1548."""),
 "4": ("l'audit complet",
       """Ce qu'il faut faire :
1. Relever TOUTES les réponses de l'auteur qui portent sur le narrateur dans les FAQ 1 à 8 : cherche au minimum « narrat », puis les thèmes (vie, mort, métier, profession, rue, statue, école, enfant, descendance, époque, millénaire, honte, gloire, trahison, couleur, croix, siège, dernier, préambule, réel, historique, romancé, pur, cause, combat, ciel, Grèce, palindrome, anagramme, langue, nationalité, portrait, imprim). En FAQ 8, reconstitue chaque question avec sa réponse.
2. Pour chaque réponse qui dit quelque chose, noter le candidat ✓ / ~ / ✗, lecture « vie réelle » ou « auteur du parchemin », avec la source du fait invoqué ({sources}, ou biographie sérieuse ; vérifie sur le web ce dont tu n'es pas sûr). Liste à part les refus purs, sans les compter.
3. Donner le décompte : nombre de ✓, de ~, de ✗, de contradictions directes ; et la liste des points faibles, du plus gênant au moins gênant.

Pas de note Résolu / Partiel / Non résolu ici : le décompte suffit. La table complète peut dépasser 220 lignes si nécessaire."""),
}
for c, (nom, dates, sources) in CAND.items():
    for t, (titre, corps) in TACHES.items():
        ident = f"A75{c}{t}"
        txt = f"""Lis dossier/BRIEF.md et suis-le à la lettre. Ton identifiant est {ident} ; écris ton rapport dans rapports/{ident}.md.

Ton candidat : **{nom}** ({dates}).
Ton groupe de réponses : **{titre}**.

{corps.format(sources=sources)}

Rappel : tu enquêtes à charge et à décharge ; tu n'es pas l'avocat de ce candidat.
"""
        (out / f"{ident}.txt").write_text(txt, encoding="utf-8")
print(sorted(p.name for p in out.iterdir()))
