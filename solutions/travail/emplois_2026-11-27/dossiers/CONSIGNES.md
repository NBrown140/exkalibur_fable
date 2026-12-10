# Consignes communes aux dossiers d'éléments (27 nov. 2026)

Contexte. Chasse au trésor « Exkalibur » (dépôt /Users/nbrown/code/personnal/exkalibur_fable). Tu prépares, pour un groupe d'éléments transversaux du jeu, un DOSSIER DE FAITS : tout ce que l'auteur du jeu a dit sur ces éléments, et ce qu'on voit réellement sur les images. Les hypothèses seront formulées ensuite par quelqu'un d'autre : on ne veut de toi NI interprétation, NI hypothèse, NI conclusion sur la solution.

## Règles strictes
- Ne lis pas : solutions/12_*, solutions/travail/, solutions/00_Intro.md, solutions/99_*, e12_lab/hypotheses/, e12_lab/dossier/00_etat_des_faits.md, contraintes_E12.md, discord_fin_du_jeu/.
- Ta mémoire de projet (MEMORY.md) contient des conclusions antérieures sur l'énigme 12 (noms de lieux, lectures) : ne t'en sers pas et ne les cite pas.
- N'édite aucun fichier du dépôt, ne lance aucune commande git qui modifie quoi que ce soit. Écris seulement dans le dossier scratchpad : /private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/cd07a7f5-3ee2-4dd0-8637-3af5ab51f784/scratchpad/dossiers/ (recadrages dans son sous-dossier crops/, préfixés par le nom de ton dossier).
- Ne lance pas de sous-agents. Pas de recherche sur le web sauf si la consigne de ton dossier le demande.

## Sources autorisées
- FAQ de l'auteur : e12_lab/dossier/faq/faq_complet.txt (3 280 lignes). FAQ 1 à 7 : une ligne = `FAQnn-nnn | Q: … | R: …`. FAQ 8 : lignes `FAQ08-Lnnn | texte`, où questions et réponses se suivent sur des lignes successives (lis toujours les lignes voisines ; cite le n° de ligne de la réponse).
- Les douze textes, le préambule et la description des images : liste_12_indices_excalibur.md.
- Les images : Photos/ (haute définition : enluminure_NN_*.jpg, enluminure_11_zoom_*.jpg, 00_carte_generale_excalibur.jpg, 00_parchemin_enluminures_vue_ensemble.jpg, 00_parchemin_textes_vue_ensemble.jpg, epee_*, indice_NN_texte_*.jpg) et solutions/images/ (recadrages ; sous-dossiers fils/, lettrines/, astres/, zodiaque/, enluminures/, textes/).
- Les rapports solutions/01_….md à solutions/11_….md et les fils solutions/F01_….md à F17_….md : ils disent ce qui est déjà affirmé. Traite-les comme des affirmations à vérifier, pas comme des faits.

## Correspondance enluminure ↔ texte (le n° d'enluminure n'est pas le n° du texte)
enl. 1 ↔ texte 1 ; enl. 2 ↔ 2 ; enl. 3 ↔ 3 ; enl. 4 ↔ 4 ; enl. 5 ↔ texte 10 ; enl. 6 ↔ texte 7 ; enl. 7 ↔ texte 6 ; enl. 8 ↔ texte 9 ; enl. 9 ↔ texte 12 ; enl. 10 ↔ texte 5 ; enl. 11 ↔ texte 11 ; enl. 12 ↔ texte 8.

## Livrable : un fichier Markdown en français, au chemin indiqué dans ta consigne
1. **Ce que l'auteur a dit.** TOUTES les questions-réponses pertinentes, par sous-thème, copiées mot pour mot avec leur identifiant (tu peux abréger la question, jamais la réponse). Cherche large : synonymes, singulier et pluriel, fautes de transcription (la FAQ 8 est une transcription orale). Donne pour chaque sous-thème les mots cherchés. Classe : affirmations / refus de répondre / choses exclues par l'auteur.
2. **Ce qu'on voit.** Relevé élément par élément : fichier image, position approximative en pixels, degré de certitude (net / probable / incertain / illisible). Pour voir les détails, recadre et agrandis avec Python (PIL), enregistre dans crops/, puis regarde le recadrage avec Read. Compte deux fois ce qui se compte, à partir de deux recadrages différents.
3. **Écarts.** Chaque point où ce que tu vois ou lis contredit ou nuance un fil ou un rapport, avec la référence des deux côtés.
4. **Contraintes.** La liste, sans interprétation, de ce que toute explication de l'élément doit respecter d'après les réponses de l'auteur.

Ta réponse finale : le chemin du fichier, puis un résumé de 300 mots au plus, les écarts en premier. Ne propose aucune solution.
