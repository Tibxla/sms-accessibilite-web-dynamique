# Cartographie des 30 études incluses

Engendré par `recherche/demographie.py` à partir de `recherche/tri/extraction-consolidee.tsv`. Une étude compte une fois par valeur : dans une facette à valeurs multiples, les totaux dépassent 30.

## Années

![Études par année](annees.svg)

| Année | Études |
|---|---|
| 2012 | 2 |
| 2013 | 2 |
| 2015 | 2 |
| 2016 | 1 |
| 2019 | 1 |
| 2021 | 2 |
| 2023 | 2 |
| 2024 | 2 |
| 2025 | 1 |
| 2026 | 15 |

## Type de lieu de publication

![Type de lieu de publication](type_lieu.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| conférence | 18 | E0174, E0327, E0391, E0395, E0435, E0469, E0511, E0624, E0651, E0668, E0672, E0681, E0698, E0700, S0065, S0099, E0627, V0192 |
| préprint | 6 | E0324, E0600, E0606, E0649, E0665, V0197 |
| revue | 5 | E0694, S0154, S0069, S0096, S0458 |
| chapitre | 1 | E0166 |

## Pays des affiliations

![Pays des affiliations](pays.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| États-Unis | 14 | E0324, E0327, E0391, E0395, E0435, E0511, E0600, E0624, E0665, E0672, E0694, E0700, S0154, V0192 |
| Portugal | 4 | E0174, E0469, E0166, S0065 |
| Australie | 2 | E0627, V0197 |
| Brésil | 2 | E0681, S0096 |
| Allemagne | 1 | S0099 |
| Canada | 1 | E0606 |
| Corée du Sud | 1 | E0606 |
| Danemark | 1 | E0651 |
| Inde | 1 | E0698 |
| Italie | 1 | E0668 |
| Japon | 1 | S0458 |
| Jordanie | 1 | S0069 |
| Luxembourg | 1 | E0649 |
| Malaisie | 1 | S0069 |

## Type de recherche (Wieringa et al. 2006)

![Type de recherche (Wieringa et al. 2006)](type_recherche.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| validation | 26 | E0174, E0327, E0391, E0395, E0435, E0469, E0511, E0600, E0606, E0624, E0649, E0651, E0665, E0668, E0672, E0681, E0694, E0698, E0166, S0065, S0154, S0096, E0627, S0458, V0192, V0197 |
| proposition de solution | 3 | E0324, S0069, S0099 |
| expérience | 1 | E0700 |

## Type de contribution

![Type de contribution](type_contribution.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| outil | 28 | E0174, E0324, E0327, E0391, E0395, E0435, E0469, E0511, E0600, E0606, E0624, E0649, E0651, E0665, E0668, E0672, E0681, E0694, E0698, E0166, S0065, S0154, S0096, S0099, E0627, S0458, V0192, V0197 |
| technique | 20 | E0324, E0327, E0391, E0395, E0435, E0469, E0511, E0600, E0606, E0649, E0665, E0668, E0672, E0694, E0698, S0065, E0627, S0458, V0192, V0197 |
| modèle | 8 | E0324, E0327, E0391, E0395, E0435, E0600, E0624, E0672 |
| méthode | 7 | E0651, E0700, E0166, S0154, S0069, S0096, S0099 |
| étude empirique | 7 | E0174, E0511, E0624, E0672, E0681, V0192, V0197 |
| jeu de données | 5 | E0606, E0649, E0651, E0665, E0694 |
| métrique | 1 | E0624 |

## Technique d'exploration (QR1)

![Technique d'exploration (QR1)](technique.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| navigation au clavier simulée | 13 | E0324, E0327, E0391, E0395, E0435, E0511, E0600, E0624, E0668, E0672, E0698, S0096, V0192 |
| agent fondé sur un LLM | 9 | E0606, E0649, E0665, E0668, E0681, E0694, E0627, V0192, V0197 |
| crawler d'états | 9 | E0174, E0324, E0327, E0469, E0694, E0166, S0065, S0069, S0458 |
| rendu multi-tailles | 6 | E0435, E0511, E0651, E0694, S0154, V0197 |
| lecteur d'écran piloté | 3 | E0511, E0665, V0192 |
| rejeu ou parcours scripté | 3 | E0700, S0096, S0099 |
| autre (modèles d'utilisateurs simulés basse vision et lecteur d'écran) | 1 | E0324 |
| autre (sonde de balayage qui soumet un formulaire avec une saisie fautive) | 1 | V0192 |

## Modèle construit (QR1)

![Modèle construit (QR1)](modele.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| aucun | 12 | E0606, E0651, E0665, E0668, E0681, E0694, E0700, S0154, S0069, S0096, S0099, V0197 |
| graphe de navigation au clavier | 7 | E0327, E0391, E0395, E0435, E0624, E0672, V0192 |
| traces d'actions | 5 | E0511, E0600, E0649, E0698, E0627 |
| graphe d'états | 3 | E0174, E0324, E0166 |
| autre (ensemble d'états sans transitions) | 2 | E0469, S0065 |
| autre (arbre de contexte, C-Tree) | 1 | E0672 |
| autre (graphe de navigation à la souris, PCNFG) | 1 | E0327 |
| autre (table des balises extraites, avec un indicateur de changement dynamique, sans états ni transitions) | 1 | S0458 |

## Oracle (QR1)

![Oracle (QR1)](oracle.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| jugement d'un LLM | 9 | E0606, E0649, E0665, E0668, E0681, E0694, E0627, V0192, V0197 |
| règles appliquées à chaque état | 8 | E0174, E0469, E0651, E0700, E0166, S0065, S0069, S0099 |
| propriété sur le modèle | 7 | E0324, E0327, E0391, E0395, E0600, E0624, E0672 |
| comparaison de vues | 5 | E0391, E0435, E0668, E0694, E0698 |
| autre (algorithmes déterministes sur le comportement observé) | 1 | E0668 |
| autre (assertions de logique visuelle évaluées sur chaque rendu) | 1 | S0154 |
| autre (assertions de tests d'acceptation, par conformité à une implémentation de référence) | 1 | S0096 |
| autre (jugement du testeur humain pour ce qui ne se contrôle pas par programme) | 1 | S0099 |
| autre (règles WAI-ARIA appliquées une fois à la table des balises extraites : modifications requises et confirmations requises) | 1 | S0458 |
| autre (verdict de trois vérificateurs déterministes, QualWeb, axe-core et IBM Equal Access, repris règle par règle là où ils sont exacts) | 1 | V0192 |
| autre (vérifications déterministes pour les cas mesurables) | 1 | E0665 |
| autre (écart entre la séquence de focus observée et la séquence attendue) | 1 | E0698 |
| autre (écart entre les éléments cliquables du DOM et les éléments atteints par la navigation, absence de changement d'état après activation) | 1 | E0511 |

## Défauts visés (QR2)

![Défauts visés (QR2)](defauts.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| élément inatteignable au clavier | 13 | E0324, E0327, E0435, E0511, E0600, E0606, E0624, E0665, E0668, E0698, S0069, S0096, S0099 |
| piège au clavier | 10 | E0327, E0600, E0606, E0624, E0649, E0665, E0668, E0681, E0698, V0192 |
| focus invisible | 8 | E0391, E0624, E0649, E0651, E0665, E0668, E0698, V0192 |
| ordre du focus | 8 | E0391, E0395, E0606, E0649, E0665, E0668, E0672, E0698 |
| rôle ou état ARIA incorrect | 7 | E0600, E0606, E0700, S0069, S0096, S0458, V0192 |
| contenu dynamique non annoncé | 5 | E0600, E0649, E0665, S0069, V0192 |
| boîte de dialogue | 3 | E0395, E0600, E0649 |
| effort de navigation | 3 | E0324, E0511, E0624 |
| perte de contenu au reflow | 3 | E0435, E0651, E0694 |
| autre (alternative textuelle, couleur seule, contenu au survol ou au focus, intitulé de lien, erreur de saisie) | 1 | E0665 |
| autre (changement de contexte inattendu) | 1 | E0391 |
| autre (changement de contexte inattendu, alternative textuelle, couleur seule, langue d'un passage) | 1 | E0668 |
| autre (contenu non textuel, information et relations, contraste) | 1 | E0606 |
| autre (contraste insuffisant) | 1 | E0627 |
| autre (contraste insuffisant, noms accessibles et étiquettes manquants, message d'erreur non relié à son champ) | 1 | E0700 |
| autre (contraste, liens distingués par la couleur seule, taille du texte, interligne, taille des cibles) | 1 | E0651 |
| autre (défauts des règles QualWeb dans les états atteints par interaction, non ciblés) | 1 | E0469 |
| autre (encombrement, appels à l'action contradictoires, parcours compliqués, flèches de pagination inversées, formulaire d'inscription de 34 champs, paiement de 28 champs avec compte à rebours et partage de données précoché, mise en page inutilisable sur mobile, absence de mode sombre) | 1 | V0197 |
| autre (erreur de formulaire non affichée, contenu en mouvement sans pause, contraste sur image ou fond complexe, images de texte, alternatives textuelles, nom accessible, objectif des liens, titres et étiquettes, libellé visible absent du nom, caractéristiques sensorielles, relations d'information) | 1 | V0192 |
| autre (liens hors de la zone atteignable par défilement, lignes de plus de 80 caractères, bouton trop petit, texte sur image, éléments destinés au lecteur d'écran mal placés) | 1 | S0154 |
| autre (non-conformités WCAG 2.0 retenues selon le persona, exigences de compréhension jugées par le testeur) | 1 | S0099 |
| autre (perte du focus) | 1 | E0698 |
| autre (perte du focus, contenu au survol ou au focus, erreurs de formulaire) | 1 | E0649 |
| autre (perte du focus, focus sur un contenu caché, erreur de formulaire sans aide) | 1 | E0600 |
| autre (qualité des alternatives d'images, sous-titres, audiodescription, langue des signes, caractéristiques sensorielles, flashs) | 1 | E0681 |
| autre (repères ARIA manquants) | 1 | E0627 |
| autre (repères de structure absents) | 1 | S0069 |
| autre (rôles de repère absents sur header, nav, aside et footer, rôles tree et treeitem absents sur les listes qui se déplient, rôle à confirmer sur les balises a et button modifiées dynamiquement) | 1 | S0458 |
| autre (texte alternatif manquant) | 1 | E0627 |
| autre (échecs aux techniques WCAG 2.0 dans les états atteints par interaction, non détaillés par type) | 1 | E0174 |
| autre (échecs aux techniques WCAG 2.0 et aux recommandations de taille et de police pour la télévision, non détaillés par type) | 1 | E0166 |
| autre (échecs et avertissements des techniques WCAG 2.0 sur le contenu injecté dynamiquement, non détaillés par type) | 1 | S0065 |
| autre (élément atteint mais non activable au lecteur d'écran) | 1 | E0511 |
| autre (élément non activable par Entrée, cas d'usage clavier du widget non implémentés, alternatives textuelles) | 1 | S0096 |
| autre (état inatteignable pour un modèle d'utilisateur) | 1 | E0324 |
| autre (étiquette de formulaire manquante) | 1 | E0627 |

## Critères de succès WCAG cités (QR2)

![Critères de succès WCAG cités (QR2)](criteres_wcag.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| aucun cité | 16 | E0174, E0324, E0469, E0600, E0624, E0651, E0700, E0166, S0065, S0154, S0069, S0096, S0099, E0627, S0458, V0197 |
| 2.1.1 | 7 | E0327, E0511, E0606, E0649, E0665, E0668, V0192 |
| 2.1.2 | 7 | E0327, E0606, E0649, E0665, E0668, E0681, V0192 |
| 2.4.3 | 7 | E0391, E0395, E0606, E0649, E0665, E0668, E0672 |
| 1.1.1 | 5 | E0606, E0665, E0668, E0681, V0192 |
| 2.4.7 | 5 | E0391, E0649, E0665, E0668, V0192 |
| 1.4.1 | 3 | E0606, E0665, E0668 |
| 2.4.4 | 3 | E0606, E0665, V0192 |
| 3.2.1 | 3 | E0391, E0649, E0668 |
| 3.3.1 | 3 | E0649, E0665, V0192 |
| 1.3.1 | 2 | E0606, V0192 |
| 1.3.3 | 2 | E0681, V0192 |
| 1.4.10 | 2 | E0435, E0694 |
| 1.4.13 | 2 | E0649, E0665 |
| 1.4.3 | 2 | E0606, V0192 |
| 2.2.1 | 2 | E0649, V0192 |
| 2.2.2 | 2 | E0606, V0192 |
| 2.4.11 | 2 | E0649, E0698 |
| 2.4.6 | 2 | E0606, V0192 |
| 2.5.3 | 2 | E0606, V0192 |
| 3.2.2 | 2 | E0391, E0668 |
| 4.1.2 | 2 | E0606, V0192 |
| 4.1.3 | 2 | E0649, E0665 |
| 1.2.2 | 1 | E0681 |
| 1.2.5 | 1 | E0681 |
| 1.2.6 | 1 | E0681 |
| 1.3.2 | 1 | E0606 |
| 1.3.5 | 1 | V0192 |
| 1.4.11 | 1 | E0606 |
| 1.4.12 | 1 | V0192 |
| 1.4.4 | 1 | V0192 |
| 1.4.5 | 1 | V0192 |
| 2.1.3 | 1 | E0649 |
| 2.3.2 | 1 | E0681 |
| 2.4.1 | 1 | V0192 |
| 2.4.12 | 1 | E0649 |
| 2.4.13 | 1 | E0649 |
| 2.4.2 | 1 | V0192 |
| 2.5.7 | 1 | E0649 |
| 3.1.2 | 1 | E0668 |
| 3.2.3 | 1 | E0649 |
| 3.2.4 | 1 | E0649 |
| 3.2.6 | 1 | E0649 |
| 3.3.2 | 1 | E0606 |
| 3.3.3 | 1 | E0649 |
| 3.3.7 | 1 | E0649 |
| 3.3.8 | 1 | E0649 |
| 3.3.9 | 1 | E0649 |

## Utilisateurs visés (QR2)

![Utilisateurs visés (QR2)](handicap.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| clavier seul | 17 | E0324, E0327, E0391, E0395, E0435, E0600, E0624, E0649, E0651, E0665, E0668, E0672, E0698, S0069, S0096, S0099, V0192 |
| lecteur d'écran | 14 | E0324, E0391, E0395, E0435, E0511, E0600, E0665, E0698, S0154, S0069, S0096, S0099, S0458, V0192 |
| basse vision | 11 | E0324, E0391, E0395, E0435, E0624, E0651, E0694, E0698, E0166, S0154, S0099 |
| cognitif | 7 | E0391, E0395, E0435, E0651, E0698, S0099, V0197 |
| non précisé | 7 | E0174, E0469, E0606, E0681, E0700, S0065, E0627 |
| moteur | 6 | E0391, E0395, E0435, E0624, E0698, S0099 |

## Sujets d'évaluation (QR3)

![Sujets d'évaluation (QR3)](sujets_nature.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| sites réels | 20 | E0174, E0327, E0391, E0395, E0435, E0469, E0511, E0606, E0624, E0649, E0665, E0668, E0672, E0681, E0694, E0698, E0700, S0065, S0154, S0458 |
| jeu de test | 7 | E0600, E0651, E0665, E0668, S0096, V0192, V0197 |
| applications de démonstration | 3 | E0166, S0096, E0627 |
| aucun | 3 | E0324, S0069, S0099 |

## Vérité de terrain (QR3)

![Vérité de terrain (QR3)](verite_terrain.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| annotation manuelle | 12 | E0327, E0391, E0395, E0435, E0511, E0600, E0649, E0665, E0668, E0672, E0694, S0458 |
| aucune | 10 | E0174, E0324, E0469, E0624, E0700, S0065, S0154, S0069, S0099, E0627 |
| experts | 6 | E0606, E0665, E0681, E0698, E0166, S0096 |
| injection de défauts | 3 | E0651, S0096, V0197 |
| autre (résultat attendu de chaque cas de test ACT, publié par le W3C) | 1 | V0192 |

## Mesures rapportées (QR3)

![Mesures rapportées (QR3)](mesures.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| temps d'exécution | 17 | E0174, E0327, E0391, E0395, E0435, E0511, E0600, E0606, E0649, E0665, E0668, E0672, E0681, E0694, E0698, S0154, V0197 |
| précision | 16 | E0327, E0391, E0395, E0435, E0511, E0600, E0606, E0649, E0665, E0668, E0672, E0681, E0694, E0627, V0192, V0197 |
| rappel | 14 | E0327, E0391, E0395, E0435, E0511, E0606, E0649, E0665, E0668, E0672, E0681, E0694, V0192, V0197 |
| F1 | 7 | E0391, E0395, E0606, E0649, E0668, E0681, V0192 |
| aucune | 4 | E0324, E0700, S0069, S0099 |
| autre (abstentions, coût, accord entre deux passes) | 1 | E0606 |
| autre (assertions correctes et incorrectes, faux positifs et faux négatifs, cas d'usage clavier non implémentés) | 1 | S0096 |
| autre (couverture des règles ACT par critère de succès) | 1 | V0192 |
| autre (coût d'API) | 1 | E0668 |
| autre (coût en tokens, stabilité sur trois exécutions) | 1 | E0600 |
| autre (coût, tokens, écart entre modèles) | 1 | E0665 |
| autre (défauts semés détectés, pages propres avec faux positif, candidats nuisibles rejetés, pages réparées) | 1 | E0651 |
| autre (exactitude de la sévérité) | 1 | E0627 |
| autre (exactitude à cinq statuts, taux d'incomplets, coût) | 1 | E0649 |
| autre (nombre d'assertions par site, modifications requises et confirmations requises, part des assertions de l'évaluation manuelle retrouvées) | 1 | S0458 |
| autre (nombre de composants et de lignes de preuve) | 1 | S0154 |
| autre (nombre de frappes par stratégie) | 1 | E0511 |
| autre (nombre de signalements et d'étapes sur le site A) | 1 | V0197 |
| autre (nombre de tests QualWeb par résultat selon le nombre d'états, nombre d'états trouvés par durée et par nombre de processus) | 1 | E0469 |
| autre (nombre de touches et de clics, temps estimé, pages en échec) | 1 | E0624 |
| autre (nombre moyen d'états par page, parts de réussites, d'échecs et d'avertissements) | 1 | S0065 |
| autre (nombres de réussites, d'échecs et d'avertissements, nombre d'éléments évalués) | 1 | E0166 |
| autre (nombres de réussites, d'échecs et d'avertissements, strict rate, nombre d'états par page) | 1 | E0174 |
| autre (rappel et rang de localisation) | 1 | E0327 |
| autre (taux de détection de l'indicateur de focus, nombre de problèmes de navigabilité) | 1 | E0698 |
| autre (taux de réponses Cannot Tell, score de confiance, tokens) | 1 | E0681 |
| autre (tokens et coût par page, ablation de l'exploration) | 1 | E0694 |
| couverture | 1 | E0624 |

## Outil et données publiés (QR3)

![Outil et données publiés (QR3)](reproductibilite.svg)

| Valeur | Études | Identifiants |
|---|---|---|
| partiellement | 13 | E0324, E0391, E0395, E0435, E0600, E0649, E0681, E0700, S0154, S0096, E0627, V0192, V0197 |
| oui | 9 | E0327, E0511, E0606, E0624, E0651, E0665, E0668, E0672, E0694 |
| non | 8 | E0174, E0469, E0698, E0166, S0065, S0069, S0099, S0458 |
