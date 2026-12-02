# Croisements des 30 études incluses

Source : `recherche/tri/extraction-consolidee.tsv`. Une étude à plusieurs techniques compte une fois dans chaque case concernée. Les libellés « autre (…) » sont regroupés avant le décompte. Les marges donnent le nombre d’études distinctes sur chaque axe.

Une case vide indique qu’aucune étude du corpus ne réunit les deux valeurs. Les figures suivent le principe des cartes en bulles de [Petersen et al. (2008, figure 3)](https://doi.org/10.14236/EWIC/EASE2008.8).

## Techniques par période de publication

![Techniques par période de publication](bulles-technique-annee.svg)

| Technique | jusqu'à 2015 | 2016 à 2020 | 2021 à 2024 | 2025 | 2026 | Études distinctes |
| --- | --- | --- | --- | --- | --- | --- |
| navigation au clavier simulée | 1 (S0096) | 0 | 5 (E0324, E0327, E0391, E0395, E0435) | 1 (E0511) | 6 (E0600, E0624, E0668, E0672, E0698, V0192) | 13 |
| agent fondé sur un LLM | 0 | 0 | 0 | 0 | 9 (E0606, E0627, E0649, E0665, E0668, E0681, E0694, V0192, V0197) | 9 |
| crawler d'états | 4 (E0166, E0174, S0065, S0069) | 1 (S0458) | 3 (E0324, E0327, E0469) | 0 | 1 (E0694) | 9 |
| rendu multi-tailles | 0 | 1 (S0154) | 1 (E0435) | 1 (E0511) | 3 (E0651, E0694, V0197) | 6 |
| lecteur d'écran piloté | 0 | 0 | 0 | 1 (E0511) | 2 (E0665, V0192) | 3 |
| rejeu ou parcours scripté | 2 (S0096, S0099) | 0 | 0 | 0 | 1 (E0700) | 3 |
| autre | 0 | 0 | 1 (E0324) | 0 | 1 (V0192) | 2 |
| Études distinctes | 6 | 2 | 6 | 1 | 15 | 30 |

Cases vides

- navigation au clavier simulée : 2016 à 2020.
- agent fondé sur un LLM : jusqu'à 2015, 2016 à 2020, 2021 à 2024, 2025.
- crawler d'états : 2025.
- rendu multi-tailles : jusqu'à 2015.
- lecteur d'écran piloté : jusqu'à 2015, 2016 à 2020, 2021 à 2024.
- rejeu ou parcours scripté : 2016 à 2020, 2021 à 2024, 2025.
- autre : jusqu'à 2015, 2016 à 2020, 2025.

## Techniques par modèle construit

![Techniques par modèle construit](bulles-technique-modele.svg)

| Technique | aucun | graphe de navigation au clavier | traces d'actions | graphe d'états | autre | arbre d'accessibilité dynamique | Études distinctes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| navigation au clavier simulée | 2 (E0668, S0096) | 7 (E0327, E0391, E0395, E0435, E0624, E0672, V0192) | 3 (E0511, E0600, E0698) | 1 (E0324) | 2 (E0327, E0672) | 0 | 13 |
| agent fondé sur un LLM | 6 (E0606, E0665, E0668, E0681, E0694, V0197) | 1 (V0192) | 2 (E0627, E0649) | 0 | 0 | 0 | 9 |
| crawler d'états | 2 (E0694, S0069) | 1 (E0327) | 0 | 3 (E0166, E0174, E0324) | 4 (E0327, E0469, S0065, S0458) | 0 | 9 |
| rendu multi-tailles | 4 (E0651, E0694, S0154, V0197) | 1 (E0435) | 1 (E0511) | 0 | 0 | 0 | 6 |
| lecteur d'écran piloté | 1 (E0665) | 1 (V0192) | 1 (E0511) | 0 | 0 | 0 | 3 |
| rejeu ou parcours scripté | 3 (E0700, S0096, S0099) | 0 | 0 | 0 | 0 | 0 | 3 |
| autre | 0 | 1 (V0192) | 0 | 1 (E0324) | 0 | 0 | 2 |
| Études distinctes | 12 | 7 | 5 | 3 | 5 | 0 | 30 |

Cases vides

- navigation au clavier simulée : arbre d'accessibilité dynamique.
- agent fondé sur un LLM : graphe d'états, autre, arbre d'accessibilité dynamique.
- crawler d'états : traces d'actions, arbre d'accessibilité dynamique.
- rendu multi-tailles : graphe d'états, autre, arbre d'accessibilité dynamique.
- lecteur d'écran piloté : graphe d'états, autre, arbre d'accessibilité dynamique.
- rejeu ou parcours scripté : graphe de navigation au clavier, traces d'actions, graphe d'états, autre, arbre d'accessibilité dynamique.
- autre : aucun, traces d'actions, autre, arbre d'accessibilité dynamique.

## Techniques par oracle

![Techniques par oracle](bulles-technique-oracle.svg)

| Technique | jugement d'un LLM | règles appliquées à chaque état | propriété sur le modèle | comparaison de vues | autre | Études distinctes |
| --- | --- | --- | --- | --- | --- | --- |
| navigation au clavier simulée | 2 (E0668, V0192) | 0 | 7 (E0324, E0327, E0391, E0395, E0600, E0624, E0672) | 4 (E0391, E0435, E0668, E0698) | 5 (E0511, E0668, E0698, S0096, V0192) | 13 |
| agent fondé sur un LLM | 9 (E0606, E0627, E0649, E0665, E0668, E0681, E0694, V0192, V0197) | 0 | 0 | 2 (E0668, E0694) | 3 (E0665, E0668, V0192) | 9 |
| crawler d'états | 1 (E0694) | 5 (E0166, E0174, E0469, S0065, S0069) | 2 (E0324, E0327) | 1 (E0694) | 1 (S0458) | 9 |
| rendu multi-tailles | 2 (E0694, V0197) | 1 (E0651) | 0 | 2 (E0435, E0694) | 2 (E0511, S0154) | 6 |
| lecteur d'écran piloté | 2 (E0665, V0192) | 0 | 0 | 0 | 3 (E0511, E0665, V0192) | 3 |
| rejeu ou parcours scripté | 0 | 2 (E0700, S0099) | 0 | 0 | 2 (S0096, S0099) | 3 |
| autre | 1 (V0192) | 0 | 1 (E0324) | 0 | 1 (V0192) | 2 |
| Études distinctes | 9 | 8 | 7 | 5 | 9 | 30 |

Cases vides

- navigation au clavier simulée : règles appliquées à chaque état.
- agent fondé sur un LLM : règles appliquées à chaque état, propriété sur le modèle.
- rendu multi-tailles : propriété sur le modèle.
- lecteur d'écran piloté : règles appliquées à chaque état, propriété sur le modèle, comparaison de vues.
- rejeu ou parcours scripté : jugement d'un LLM, propriété sur le modèle, comparaison de vues.
- autre : règles appliquées à chaque état, comparaison de vues.

## Techniques par vérité de terrain

![Techniques par vérité de terrain](bulles-technique-verite.svg)

| Technique | annotation manuelle | aucune | experts | injection de défauts | autre | utilisateurs | Études distinctes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| navigation au clavier simulée | 8 (E0327, E0391, E0395, E0435, E0511, E0600, E0668, E0672) | 2 (E0324, E0624) | 2 (E0698, S0096) | 1 (S0096) | 1 (V0192) | 0 | 13 |
| agent fondé sur un LLM | 4 (E0649, E0665, E0668, E0694) | 1 (E0627) | 3 (E0606, E0665, E0681) | 1 (V0197) | 1 (V0192) | 0 | 9 |
| crawler d'états | 3 (E0327, E0694, S0458) | 5 (E0174, E0324, E0469, S0065, S0069) | 1 (E0166) | 0 | 0 | 0 | 9 |
| rendu multi-tailles | 3 (E0435, E0511, E0694) | 1 (S0154) | 0 | 2 (E0651, V0197) | 0 | 0 | 6 |
| lecteur d'écran piloté | 2 (E0511, E0665) | 0 | 1 (E0665) | 0 | 1 (V0192) | 0 | 3 |
| rejeu ou parcours scripté | 0 | 2 (E0700, S0099) | 1 (S0096) | 1 (S0096) | 0 | 0 | 3 |
| autre | 0 | 1 (E0324) | 0 | 0 | 1 (V0192) | 0 | 2 |
| Études distinctes | 12 | 10 | 6 | 3 | 1 | 0 | 30 |

Cases vides

- navigation au clavier simulée : utilisateurs.
- agent fondé sur un LLM : utilisateurs.
- crawler d'états : injection de défauts, autre, utilisateurs.
- rendu multi-tailles : experts, autre, utilisateurs.
- lecteur d'écran piloté : aucune, injection de défauts, utilisateurs.
- rejeu ou parcours scripté : annotation manuelle, autre, utilisateurs.
- autre : annotation manuelle, experts, injection de défauts, utilisateurs.

## Types de recherche par technique

![Types de recherche par technique](bulles-recherche-technique.svg)

| Type de recherche | navigation au clavier simulée | agent fondé sur un LLM | crawler d'états | rendu multi-tailles | lecteur d'écran piloté | rejeu ou parcours scripté | autre | Études distinctes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| validation | 12 (E0327, E0391, E0395, E0435, E0511, E0600, E0624, E0668, E0672, E0698, S0096, V0192) | 9 (E0606, E0627, E0649, E0665, E0668, E0681, E0694, V0192, V0197) | 7 (E0166, E0174, E0327, E0469, E0694, S0065, S0458) | 6 (E0435, E0511, E0651, E0694, S0154, V0197) | 3 (E0511, E0665, V0192) | 1 (S0096) | 1 (V0192) | 26 |
| proposition de solution | 1 (E0324) | 0 | 2 (E0324, S0069) | 0 | 0 | 1 (S0099) | 1 (E0324) | 3 |
| expérience | 0 | 0 | 0 | 0 | 0 | 1 (E0700) | 0 | 1 |
| évaluation | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| philosophique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| opinion | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Études distinctes | 13 | 9 | 9 | 6 | 3 | 3 | 2 | 30 |

Cases vides

- proposition de solution : agent fondé sur un LLM, rendu multi-tailles, lecteur d'écran piloté.
- expérience : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, autre.
- évaluation : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre.
- philosophique : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre.
- opinion : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre.

## Techniques par défaut visé

![Techniques par défaut visé](bulles-technique-defaut.svg)

Chaque case compte les études qui citent à la fois la technique et le défaut. L’attribution d’un défaut à une technique précise relève de la passe d’analyse.

| Technique | élément inatteignable au clavier | piège au clavier | focus invisible | ordre du focus | rôle ou état ARIA incorrect | contenu dynamique non annoncé | boîte de dialogue | effort de navigation | perte de contenu au reflow | autre | Études distinctes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| navigation au clavier simulée | 9 (E0324, E0327, E0435, E0511, E0600, E0624, E0668, E0698, S0096) | 6 (E0327, E0600, E0624, E0668, E0698, V0192) | 5 (E0391, E0624, E0668, E0698, V0192) | 5 (E0391, E0395, E0668, E0672, E0698) | 3 (E0600, S0096, V0192) | 2 (E0600, V0192) | 2 (E0395, E0600) | 3 (E0324, E0511, E0624) | 1 (E0435) | 8 (E0324, E0391, E0511, E0600, E0668, E0698, S0096, V0192) | 13 |
| agent fondé sur un LLM | 3 (E0606, E0665, E0668) | 6 (E0606, E0649, E0665, E0668, E0681, V0192) | 4 (E0649, E0665, E0668, V0192) | 4 (E0606, E0649, E0665, E0668) | 2 (E0606, V0192) | 3 (E0649, E0665, V0192) | 1 (E0649) | 0 | 1 (E0694) | 8 (E0606, E0627, E0649, E0665, E0668, E0681, V0192, V0197) | 9 |
| crawler d'états | 3 (E0324, E0327, S0069) | 1 (E0327) | 0 | 0 | 2 (S0069, S0458) | 1 (S0069) | 0 | 1 (E0324) | 1 (E0694) | 7 (E0166, E0174, E0324, E0469, S0065, S0069, S0458) | 9 |
| rendu multi-tailles | 2 (E0435, E0511) | 0 | 1 (E0651) | 0 | 0 | 0 | 0 | 1 (E0511) | 3 (E0435, E0651, E0694) | 4 (E0511, E0651, S0154, V0197) | 6 |
| lecteur d'écran piloté | 2 (E0511, E0665) | 2 (E0665, V0192) | 2 (E0665, V0192) | 1 (E0665) | 1 (V0192) | 2 (E0665, V0192) | 0 | 1 (E0511) | 0 | 3 (E0511, E0665, V0192) | 3 |
| rejeu ou parcours scripté | 2 (S0096, S0099) | 0 | 0 | 0 | 2 (E0700, S0096) | 0 | 0 | 0 | 0 | 3 (E0700, S0096, S0099) | 3 |
| autre | 1 (E0324) | 1 (V0192) | 1 (V0192) | 0 | 1 (V0192) | 1 (V0192) | 0 | 1 (E0324) | 0 | 2 (E0324, V0192) | 2 |
| Études distinctes | 13 | 10 | 8 | 8 | 7 | 5 | 3 | 3 | 3 | 24 | 30 |

Cases vides

- agent fondé sur un LLM : effort de navigation.
- crawler d'états : focus invisible, ordre du focus, boîte de dialogue.
- rendu multi-tailles : piège au clavier, ordre du focus, rôle ou état ARIA incorrect, contenu dynamique non annoncé, boîte de dialogue.
- lecteur d'écran piloté : boîte de dialogue, perte de contenu au reflow.
- rejeu ou parcours scripté : piège au clavier, focus invisible, ordre du focus, contenu dynamique non annoncé, boîte de dialogue, effort de navigation, perte de contenu au reflow.
- autre : ordre du focus, boîte de dialogue, perte de contenu au reflow.

Source des statuts, portées et comparaisons : `recherche/tri/analyse-consolidee.tsv`.

## Défauts par technique et statut

![Défauts par technique et statut](bulles-technique-defaut-statut.svg)

### Démontré

| Défaut | navigation au clavier simulée | agent fondé sur un LLM | crawler d'états | rendu multi-tailles | lecteur d'écran piloté | rejeu ou parcours scripté | autre | technique non attribuable | Études distinctes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| élément inatteignable au clavier | 6 (E0327, E0435, E0511, E0624, E0668, S0096) | 1 (E0606) | 0 | 0 | 1 (E0511) | 0 | 0 | 0 | 7 |
| piège au clavier | 4 (E0327, E0395, E0668, V0192) | 1 (E0606) | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| ordre du focus | 4 (E0391, E0395, E0668, E0672) | 2 (E0606, E0649) | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| focus invisible | 4 (E0391, E0668, E0698, V0192) | 1 (E0649) | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| rôle ou état ARIA incorrect | 0 | 1 (E0606) | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| contenu dynamique non annoncé | 1 (E0600) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| effort de navigation | 1 (E0624) | 1 (V0197) | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| boîte de dialogue | 2 (E0395, E0600) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| perte de contenu au reflow | 0 | 0 | 0 | 3 (E0435, E0651, E0694) | 0 | 0 | 0 | 0 | 3 |
| perte du focus | 1 (E0600) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| élément atteint mais non activable | 2 (E0327, S0096) | 0 | 0 | 0 | 1 (E0511) | 0 | 0 | 0 | 3 |
| changement de contexte inattendu | 3 (E0391, E0624, E0668) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| erreur de formulaire | 0 | 0 | 0 | 0 | 0 | 0 | 1 (V0192) | 0 | 1 |
| contenu au survol ou au focus | 0 | 1 (E0649) | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| contenu en mouvement | 0 | 2 (E0606, V0192) | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| nom accessible ou étiquette manquant | 0 | 2 (E0606, V0192) | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| alternative textuelle | 0 | 5 (E0606, E0665, E0668, E0681, V0192) | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| contraste ou couleur seule | 0 | 3 (E0606, E0668, V0192) | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| structure et repères | 0 | 2 (E0606, V0192) | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| taille de cible ou de texte | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| échecs aux règles dans les états atteints | 0 | 0 | 2 (E0166, E0174) | 0 | 0 | 0 | 0 | 0 | 2 |
| autre | 1 (S0096) | 6 (E0606, E0665, E0668, E0681, V0192, V0197) | 0 | 1 (V0197) | 0 | 0 | 0 | 0 | 7 |
| Études distinctes | 12 | 7 | 2 | 4 | 1 | 0 | 1 | 0 | 21 |

Cases vides

- élément inatteignable au clavier : crawler d'états, rendu multi-tailles, rejeu ou parcours scripté, autre, technique non attribuable.
- piège au clavier : crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- ordre du focus : crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- focus invisible : crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- rôle ou état ARIA incorrect : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- contenu dynamique non annoncé : agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- effort de navigation : crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- boîte de dialogue : agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- perte de contenu au reflow : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- perte du focus : agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- élément atteint mais non activable : agent fondé sur un LLM, crawler d'états, rendu multi-tailles, rejeu ou parcours scripté, autre, technique non attribuable.
- changement de contexte inattendu : agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- erreur de formulaire : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, technique non attribuable.
- contenu au survol ou au focus : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- contenu en mouvement : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- nom accessible ou étiquette manquant : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- alternative textuelle : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- contraste ou couleur seule : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- structure et repères : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- taille de cible ou de texte : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- échecs aux règles dans les états atteints : navigation au clavier simulée, agent fondé sur un LLM, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- autre : crawler d'états, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.

### Échec rapporté

| Défaut | navigation au clavier simulée | agent fondé sur un LLM | crawler d'états | rendu multi-tailles | lecteur d'écran piloté | rejeu ou parcours scripté | autre | technique non attribuable | Études distinctes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| élément inatteignable au clavier | 0 | 1 (E0649) | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| piège au clavier | 0 | 3 (E0649, E0665, E0681) | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| ordre du focus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| focus invisible | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| rôle ou état ARIA incorrect | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| contenu dynamique non annoncé | 0 | 1 (E0649) | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| effort de navigation | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| boîte de dialogue | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| perte de contenu au reflow | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| perte du focus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| élément atteint mais non activable | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| changement de contexte inattendu | 0 | 1 (E0649) | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| erreur de formulaire | 0 | 1 (E0649) | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| contenu au survol ou au focus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| contenu en mouvement | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| nom accessible ou étiquette manquant | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| alternative textuelle | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| contraste ou couleur seule | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| structure et repères | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| taille de cible ou de texte | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| échecs aux règles dans les états atteints | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| autre | 0 | 3 (E0606, E0649, E0681) | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| Études distinctes | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |

Cases vides

- élément inatteignable au clavier : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- piège au clavier : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- ordre du focus : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- focus invisible : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- rôle ou état ARIA incorrect : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- contenu dynamique non annoncé : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- effort de navigation : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- boîte de dialogue : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- perte de contenu au reflow : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- perte du focus : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- élément atteint mais non activable : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- changement de contexte inattendu : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- erreur de formulaire : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- contenu au survol ou au focus : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- contenu en mouvement : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- nom accessible ou étiquette manquant : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- alternative textuelle : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- contraste ou couleur seule : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- structure et repères : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- taille de cible ou de texte : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- échecs aux règles dans les états atteints : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- autre : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.

### Visé

| Défaut | navigation au clavier simulée | agent fondé sur un LLM | crawler d'états | rendu multi-tailles | lecteur d'écran piloté | rejeu ou parcours scripté | autre | technique non attribuable | Études distinctes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| élément inatteignable au clavier | 3 (E0324, E0600, E0698) | 1 (E0665) | 1 (S0069) | 0 | 0 | 1 (S0099) | 0 | 0 | 6 |
| piège au clavier | 2 (E0600, E0698) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| ordre du focus | 1 (E0698) | 1 (E0665) | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| focus invisible | 0 | 1 (E0665) | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| rôle ou état ARIA incorrect | 1 (E0600) | 0 | 2 (S0069, S0458) | 0 | 0 | 1 (E0700) | 0 | 0 | 4 |
| contenu dynamique non annoncé | 0 | 0 | 1 (S0069) | 0 | 2 (E0665, V0192) | 0 | 0 | 0 | 3 |
| effort de navigation | 2 (E0324, E0600) | 1 (E0606) | 0 | 0 | 0 | 0 | 0 | 1 (E0511) | 4 |
| boîte de dialogue | 0 | 1 (E0649) | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| perte de contenu au reflow | 0 | 1 (E0606) | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| perte du focus | 1 (E0698) | 1 (E0649) | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| élément atteint mais non activable | 2 (E0435, E0600) | 1 (E0606) | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| changement de contexte inattendu | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| erreur de formulaire | 1 (E0600) | 1 (E0665) | 0 | 0 | 0 | 1 (E0700) | 0 | 0 | 3 |
| contenu au survol ou au focus | 0 | 2 (E0606, E0665) | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| contenu en mouvement | 0 | 1 (E0649) | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| nom accessible ou étiquette manquant | 1 (E0600) | 1 (E0627) | 0 | 0 | 0 | 1 (E0700) | 1 (E0324) | 0 | 4 |
| alternative textuelle | 1 (E0600) | 1 (E0627) | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| contraste ou couleur seule | 0 | 2 (E0627, E0665) | 1 (E0166) | 0 | 0 | 2 (E0700, S0099) | 1 (E0324) | 0 | 6 |
| structure et repères | 1 (E0600) | 1 (E0627) | 1 (S0069) | 0 | 0 | 0 | 0 | 0 | 3 |
| taille de cible ou de texte | 0 | 1 (E0606) | 1 (E0166) | 0 | 0 | 0 | 1 (E0324) | 0 | 3 |
| échecs aux règles dans les états atteints | 0 | 0 | 2 (E0469, S0065) | 0 | 0 | 1 (S0099) | 0 | 0 | 3 |
| autre | 1 (E0600) | 3 (E0606, E0649, V0197) | 1 (E0166) | 1 (S0154) | 0 | 0 | 0 | 0 | 6 |
| Études distinctes | 4 | 5 | 5 | 1 | 2 | 2 | 1 | 1 | 19 |

Cases vides

- élément inatteignable au clavier : rendu multi-tailles, lecteur d'écran piloté, autre, technique non attribuable.
- piège au clavier : agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- ordre du focus : crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- focus invisible : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- rôle ou état ARIA incorrect : agent fondé sur un LLM, rendu multi-tailles, lecteur d'écran piloté, autre, technique non attribuable.
- contenu dynamique non annoncé : navigation au clavier simulée, agent fondé sur un LLM, rendu multi-tailles, rejeu ou parcours scripté, autre, technique non attribuable.
- effort de navigation : crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre.
- boîte de dialogue : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- perte de contenu au reflow : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- perte du focus : crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- élément atteint mais non activable : crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- changement de contexte inattendu : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- erreur de formulaire : crawler d'états, rendu multi-tailles, lecteur d'écran piloté, autre, technique non attribuable.
- contenu au survol ou au focus : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- contenu en mouvement : navigation au clavier simulée, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- nom accessible ou étiquette manquant : crawler d'états, rendu multi-tailles, lecteur d'écran piloté, technique non attribuable.
- alternative textuelle : crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- contraste ou couleur seule : navigation au clavier simulée, rendu multi-tailles, lecteur d'écran piloté, technique non attribuable.
- structure et repères : rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.
- taille de cible ou de texte : navigation au clavier simulée, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, technique non attribuable.
- échecs aux règles dans les états atteints : navigation au clavier simulée, agent fondé sur un LLM, rendu multi-tailles, lecteur d'écran piloté, autre, technique non attribuable.
- autre : lecteur d'écran piloté, rejeu ou parcours scripté, autre, technique non attribuable.

## Portée de l’approche et portée évaluée par technique

![Portée de l’approche et portée évaluée par technique](bulles-portee-technique.svg)

### Portée de l’approche

| Portée | navigation au clavier simulée | agent fondé sur un LLM | crawler d'états | rendu multi-tailles | lecteur d'écran piloté | rejeu ou parcours scripté | autre | Études distinctes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| page isolée | 3 (E0391, E0672, E0698) | 0 | 0 | 2 (E0651, S0154) | 0 | 0 | 0 | 5 |
| états d'une page | 8 (E0324, E0327, E0395, E0435, E0511, E0624, E0668, V0192) | 6 (E0606, E0665, E0668, E0681, E0694, V0192) | 8 (E0166, E0174, E0324, E0327, E0469, E0694, S0069, S0458) | 3 (E0435, E0511, E0694) | 3 (E0511, E0665, V0192) | 0 | 2 (E0324, V0192) | 17 |
| parcours sur plusieurs pages | 2 (E0600, S0096) | 3 (E0627, E0649, V0197) | 1 (S0065) | 1 (V0197) | 0 | 3 (E0700, S0096, S0099) | 0 | 8 |
| non déterminable | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Études distinctes | 13 | 9 | 9 | 6 | 3 | 3 | 2 | 30 |

Cases vides

- page isolée : agent fondé sur un LLM, crawler d'états, lecteur d'écran piloté, rejeu ou parcours scripté, autre.
- états d'une page : rejeu ou parcours scripté.
- parcours sur plusieurs pages : lecteur d'écran piloté, autre.
- non déterminable : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, rejeu ou parcours scripté, autre.

### Portée évaluée

| Portée | navigation au clavier simulée | agent fondé sur un LLM | crawler d'états | rendu multi-tailles | lecteur d'écran piloté | rejeu ou parcours scripté | autre | Études distinctes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| page isolée | 3 (E0391, E0672, E0698) | 1 (E0681) | 0 | 2 (E0651, S0154) | 0 | 0 | 0 | 6 |
| états d'une page | 10 (E0324, E0327, E0395, E0435, E0511, E0600, E0624, E0668, S0096, V0192) | 6 (E0606, E0649, E0665, E0668, E0694, V0192) | 7 (E0166, E0174, E0324, E0327, E0469, E0694, S0458) | 3 (E0435, E0511, E0694) | 3 (E0511, E0665, V0192) | 1 (S0096) | 2 (E0324, V0192) | 18 |
| parcours sur plusieurs pages | 0 | 2 (E0627, V0197) | 1 (S0065) | 1 (V0197) | 0 | 0 | 0 | 3 |
| non déterminable | 0 | 0 | 0 | 0 | 0 | 1 (E0700) | 0 | 1 |
| pas d'évaluation | 0 | 0 | 1 (S0069) | 0 | 0 | 1 (S0099) | 0 | 2 |
| Études distinctes | 13 | 9 | 9 | 6 | 3 | 3 | 2 | 30 |

Cases vides

- page isolée : crawler d'états, lecteur d'écran piloté, rejeu ou parcours scripté, autre.
- parcours sur plusieurs pages : navigation au clavier simulée, lecteur d'écran piloté, rejeu ou parcours scripté, autre.
- non déterminable : navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, autre.
- pas d'évaluation : navigation au clavier simulée, agent fondé sur un LLM, rendu multi-tailles, lecteur d'écran piloté, autre.

## Classes de comparaison

| Classe | Études | Identifiants |
|---|---:|---|
| outil statique | 14 | E0327, E0391, E0395, E0435, E0511, E0600, E0606, E0665, E0668, E0672, E0694, S0096, S0154, V0192 |
| même outil sans exploration | 7 | E0166, E0174, E0469, E0665, E0694, S0065, V0192 |
| autre approche dynamique | 10 | E0174, E0327, E0395, E0435, E0600, E0624, E0649, E0665, E0672, E0694 |
| humain | 3 | E0391, E0698, S0096 |
| aucune | 9 | E0324, E0627, E0651, E0681, E0700, S0069, S0099, S0458, V0197 |

## Critères de succès WCAG cités

14 études citent au moins un critère. 16 portent la mention « aucun cité ».

Les techniques sont celles des études qui citent le critère.

| Critère | Études | Techniques | Identifiants |
|---|---:|---|---|
| 1.1.1 | 5 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | E0606, E0665, E0668, E0681, V0192 |
| 1.2.2 | 1 | agent fondé sur un LLM | E0681 |
| 1.2.5 | 1 | agent fondé sur un LLM | E0681 |
| 1.2.6 | 1 | agent fondé sur un LLM | E0681 |
| 1.3.1 | 2 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | E0606, V0192 |
| 1.3.2 | 1 | agent fondé sur un LLM | E0606 |
| 1.3.3 | 2 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | E0681, V0192 |
| 1.3.5 | 1 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | V0192 |
| 1.4.1 | 3 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté | E0606, E0665, E0668 |
| 1.4.3 | 2 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | E0606, V0192 |
| 1.4.4 | 1 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | V0192 |
| 1.4.5 | 1 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | V0192 |
| 1.4.10 | 2 | navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles | E0435, E0694 |
| 1.4.11 | 1 | agent fondé sur un LLM | E0606 |
| 1.4.12 | 1 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | V0192 |
| 1.4.13 | 2 | agent fondé sur un LLM, lecteur d'écran piloté | E0649, E0665 |
| 2.1.1 | 7 | navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, rendu multi-tailles, lecteur d'écran piloté, autre | E0327, E0511, E0606, E0649, E0665, E0668, V0192 |
| 2.1.2 | 7 | navigation au clavier simulée, agent fondé sur un LLM, crawler d'états, lecteur d'écran piloté, autre | E0327, E0606, E0649, E0665, E0668, E0681, V0192 |
| 2.1.3 | 1 | agent fondé sur un LLM | E0649 |
| 2.2.1 | 2 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | E0649, V0192 |
| 2.2.2 | 2 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | E0606, V0192 |
| 2.3.2 | 1 | agent fondé sur un LLM | E0681 |
| 2.4.1 | 1 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | V0192 |
| 2.4.2 | 1 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | V0192 |
| 2.4.3 | 7 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté | E0391, E0395, E0606, E0649, E0665, E0668, E0672 |
| 2.4.4 | 3 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | E0606, E0665, V0192 |
| 2.4.6 | 2 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | E0606, V0192 |
| 2.4.7 | 5 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | E0391, E0649, E0665, E0668, V0192 |
| 2.4.11 | 2 | navigation au clavier simulée, agent fondé sur un LLM | E0649, E0698 |
| 2.4.12 | 1 | agent fondé sur un LLM | E0649 |
| 2.4.13 | 1 | agent fondé sur un LLM | E0649 |
| 2.5.3 | 2 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | E0606, V0192 |
| 2.5.7 | 1 | agent fondé sur un LLM | E0649 |
| 3.1.2 | 1 | navigation au clavier simulée, agent fondé sur un LLM | E0668 |
| 3.2.1 | 3 | navigation au clavier simulée, agent fondé sur un LLM | E0391, E0649, E0668 |
| 3.2.2 | 2 | navigation au clavier simulée, agent fondé sur un LLM | E0391, E0668 |
| 3.2.3 | 1 | agent fondé sur un LLM | E0649 |
| 3.2.4 | 1 | agent fondé sur un LLM | E0649 |
| 3.2.6 | 1 | agent fondé sur un LLM | E0649 |
| 3.3.1 | 3 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | E0649, E0665, V0192 |
| 3.3.2 | 1 | agent fondé sur un LLM | E0606 |
| 3.3.3 | 1 | agent fondé sur un LLM | E0649 |
| 3.3.7 | 1 | agent fondé sur un LLM | E0649 |
| 3.3.8 | 1 | agent fondé sur un LLM | E0649 |
| 3.3.9 | 1 | agent fondé sur un LLM | E0649 |
| 4.1.2 | 2 | navigation au clavier simulée, agent fondé sur un LLM, lecteur d'écran piloté, autre | E0606, V0192 |
| 4.1.3 | 2 | agent fondé sur un LLM, lecteur d'écran piloté | E0649, E0665 |
