# Vérification des adresses des outils et des données

Le 2026-12-02, 20 adresses explicites ont été relevées dans les colonnes `outil` et `reproductibilite` de 16 études. Chaque adresse a fait l’objet d’un GET anonyme avec un agent utilisateur de navigateur. Les heures indiquent le début du GET de l’adresse citée, en heure de Paris (UTC+01:00). [Extraction consolidée](tri/extraction-consolidee.tsv)

Pour les onze dépôts GitHub, les GET publics de `/repos/{propriétaire}/{dépôt}` et de `/contents` sur `api.github.com` ont confirmé une visibilité publique, un indicateur d’archivage à faux et la présence d’au moins un fichier de taille positive sur la branche par défaut. Pour les sites de projet, l’état décrit la page citée et la remarque précise ce qui est visible des données. Le code reproduit la réponse à l’adresse d’origine, suivie du code final en cas de redirection.

| Étude | Adresse | Date et heure (Paris) | Code HTTP | État | Remarque |
|---|---|---|---|---|---|
| E0324 | <https://github.com/mitre/demodocus> | 2026-12-02 17:40:33 | 200 | accessible et non vide | Dépôt public. [README.md](https://api.github.com/repos/mitre/demodocus/contents) (11 997 octets). |
| E0327 | <https://sites.google.com/usc.edu/kafe/home> | 2026-12-02 17:40:33 | 200 | accessible et non vide | Site KAFE. [Le dossier intégré à la page d’évaluation](https://drive.google.com/embeddedfolderview?id=1sDUBp12YmFuz-KU4ExJvhFAlkt5LRZmW#list) répond 200 et liste les sujets, les sorties et le matériel supplémentaire. |
| E0391 | <https://sites.google.com/usc.edu/bagel/home> | 2026-12-02 17:40:33 | 200 | accessible et non vide | Site BAGEL. [Le dossier « Supplementary Material »](https://drive.google.com/embeddedfolderview?id=1wogk0wcNb4eNJXxdSSGhOGPVM6bgMpDm#list) intégré à la page d’évaluation répond 404. |
| E0395 | <https://sites.google.com/usc.edu/lotus/home> | 2026-12-02 17:40:33 | 200 | accessible et non vide | La page LOTUS affiche le titre de l’étude. Aucun fichier de données visible sur cet accueil. |
| E0435 | <https://zenodo.org/records/10140605> | 2026-12-02 17:40:34 | 200 | accessible et non vide | Zenodo liste 10 fichiers, dont SALAD_Data.zip et Subject_Caches.zip (161,2 Mo au total). |
| E0435 | <https://sites.google.com/usc.edu/salad/home> | 2026-12-02 17:40:34 | 200 | accessible et non vide | La page d’évaluation SALAD renvoie au jeu Zenodo vérifié ci-dessus. |
| E0511 | <https://anonymous.4open.science/r/A11yNavigator-942F/> | 2026-12-02 17:40:34 | 200 | accessible et non vide | [L’API publique d’Anonymous GitHub](https://anonymous.4open.science/api/repo/A11yNavigator-942F/files/) répond 200 et liste README.md (3 861 octets) et des fichiers Python. |
| E0624 | <https://github.com/USC-SQL/krawler> | 2026-12-02 17:40:34 | 200 | accessible et non vide | Dépôt public. [README.md](https://api.github.com/repos/USC-SQL/krawler/contents) (7 762 octets). |
| E0624 | <https://zenodo.org/records/20647979> | 2026-12-02 17:40:34 | 200 | accessible et non vide | Zenodo liste replication_package.zip (17,9 Mo). |
| E0651 | <https://figshare.com/s/baec720691de58f99f92> | 2026-12-02 17:40:34 | 202 | indéterminé | Réponse de 0 octet. Le serveur demande un contrôle du navigateur (x-amzn-waf-action: challenge). |
| E0665 | <https://github.com/jszh/InterA11y> | 2026-12-02 17:40:34 | 200 | accessible et non vide | Dépôt public. [README.md](https://api.github.com/repos/jszh/InterA11y/contents) (5 582 octets). |
| E0668 | <https://github.com/forough998/ai-accessibility-agent> | 2026-12-02 17:40:34 | 200 | accessible et non vide | Dépôt public. [README.md](https://api.github.com/repos/forough998/ai-accessibility-agent/contents) (4 055 octets). |
| E0672 | <https://github.com/USC-SQL/NavigationDetection> | 2026-12-02 17:40:35 | 200 | accessible et non vide | Dépôt public. [README.md](https://api.github.com/repos/USC-SQL/NavigationDetection/contents) (3 866 octets). |
| E0681 | <https://github.com/cewebbr/mastif> | 2026-12-02 17:40:35 | 200 | accessible et non vide | Dépôt public. [README.md](https://api.github.com/repos/cewebbr/mastif/contents) (12 515 octets). |
| E0694 | <https://github.com/seal-hub/ReFLAIR> | 2026-12-02 17:40:36 | 200 | accessible et non vide | Dépôt public. [README.md](https://api.github.com/repos/seal-hub/ReFLAIR/contents) (5 355 octets). |
| E0700 | <https://github.com/niharika13pjr/shift-left-accessibility-demo> | 2026-12-02 17:40:36 | 200 | accessible et non vide | Dépôt public. [README.md](https://api.github.com/repos/niharika13pjr/shift-left-accessibility-demo/contents) (1 443 octets). |
| S0154 | <https://cassius.uwplse.org> | 2026-12-02 17:40:37 | aucun | introuvable | Échec de résolution DNS à deux reprises. Aucun serveur HTTP joint. |
| S0154 | <https://github.com/uwplse/Cassius> | 2026-12-02 17:40:37 | 200 | accessible et non vide | Dépôt public. [README.md](https://api.github.com/repos/uwplse/Cassius/contents) (5 328 octets). |
| S0096 | <http://github.com/watinha/Pyccuracy-Accessibility-Actions> | 2026-12-02 17:40:37 | 301 → 200 | accessible et non vide | Dépôt public. [README.md](https://api.github.com/repos/watinha/Pyccuracy-Accessibility-Actions/contents) (3 899 octets). |
| S0096 | <http://github.com/watinha/aria-check> | 2026-12-02 17:40:37 | 301 → 200 | accessible et non vide | Dépôt public. [README.md](https://api.github.com/repos/watinha/aria-check/contents) (478 octets). |

L’extraction mentionne aussi des fichiers annexes pour E0606, un artefact anonymisé pour E0649, une URL raccourcie pour E0627 et Google Drive pour E0672, sans donner ces adresses dans les deux colonnes. Le lien GitHub fourni pour E0672 figure dans le tableau.
