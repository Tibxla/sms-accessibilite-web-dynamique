# Grille de la passe texte intégral : décision et extraction

Version du **2026-11-13**. Une fiche par étude, remplie en lisant le PDF en entier
(`references/corpus/<id>.pdf`). Le premier lecteur est Fable, le second Codex, à l'aveugle l'un
de l'autre ; Thibaud tranche les désaccords. La grille suit les questions du plan détaillé
(QR1 à QR3) et les facettes génériques de Petersen 2008 (§3.5 du plan).

## 1. Décision finale

| Champ | Valeurs |
|---|---|
| `decision` | `I` (incluse) ou `E` (exclue) |
| `critere` | si `E` : le premier critère de `criteres.md` qui s'applique (E1 à E12) |
| `justification` | une ou deux phrases, avec la page ou la section qui fonde la décision |
| `doublon_de` | id de l'étude dont celle-ci est une autre version (E9), sinon vide |

Rappels : I1 exige que l'approche **exécute** l'application ou la page (exploration d'états,
interaction simulée au clavier ou au lecteur d'écran, agent qui opère la page, rendu sous
plusieurs tailles d'écran). Une analyse du seul DOM chargé, du code source ou d'une capture
unique est E2. Un audit de sites avec des outils existants est E4. Une réparation sans
détection est E5. Pas d'exigence d'évaluation empirique (Petersen 2015).

## 2. Extraction (études incluses)

### Bibliographie et démographie

| Champ | Contenu |
|---|---|
| `annee`, `lieu`, `type_lieu` | conférence, atelier, revue, préprint |
| `pays`, `equipe` | pays des affiliations ; équipe ou laboratoire du dernier auteur |
| `type_recherche` | Wieringa et al. 2006 : *validation research*, *evaluation research*, *solution proposal*, *philosophical paper*, *opinion paper*, *experience paper* |
| `type_contribution` | technique, outil, modèle, méthode, métrique, jeu de données, étude empirique |

### QR1 : technique d'exploration et modèle construit

| Champ | Contenu |
|---|---|
| `technique` | ce qui pilote l'exploration : crawler d'états, navigation au clavier simulée, lecteur d'écran piloté, agent fondé sur un LLM, rendu multi-tailles, rejeu de parcours enregistrés, autre (à nommer) |
| `modele` | le modèle construit : graphe d'états, graphe de navigation au clavier, arbre d'accessibilité dynamique, traces d'actions, aucun |
| `oracle` | comment un défaut est reconnu : propriété sur le modèle, règles appliquées à chaque état, comparaison de vues, jugement d'un LLM, autre |
| `outil` | nom de l'outil, s'il est publié et où (dépôt, licence) |
| `cible` | web seulement, ou web et mobile |

### QR2 : défauts visés et critères WCAG

| Champ | Contenu |
|---|---|
| `defauts` | les défauts détectés, avec les mots de l'article (piège au clavier, élément inatteignable, ordre du focus, boîte de dialogue, perte de contenu au *reflow*, focus invisible, effort de navigation, contenu dynamique non annoncé…) |
| `criteres_wcag` | les critères de succès cités (2.1.1, 2.1.2, 2.4.3, 2.4.7, 1.4.10, 4.1.2, 4.1.3…), tels que l'article les cite |
| `handicap` | utilisateurs visés : clavier seul, lecteur d'écran, basse vision, moteur, cognitif |

### QR3 : évaluation

| Champ | Contenu |
|---|---|
| `sujets` | nombre et nature des applications ou pages évaluées (sites réels, applications de démonstration, jeux de test), avec le chiffre |
| `verite_terrain` | comment les vrais défauts sont établis : annotation manuelle, injection de défauts, experts, utilisateurs, aucune |
| `mesures` | précision, rappel, F1, temps d'exécution, couverture d'états, autre |
| `comparaison` | outils ou approches comparés (axe-core, WAVE, Lighthouse, travaux antérieurs), et résultat principal en une phrase |
| `utilisateurs` | évaluation avec des personnes handicapées : oui (combien) ou non |
| `reproductibilite` | outil et données publiés : oui, partiellement, non |

### Pour la discussion

| Champ | Contenu |
|---|---|
| `limites` | les limites que les auteurs déclarent |
| `citation_cle` | une phrase de l'article, avec la page, qui résume sa contribution |
| `incertitudes` | ce que le lecteur n'a pas pu établir |
| `fiabilite` | `ok` ou `douteuse`, avec la raison (références sans rapport avec le texte, dates incohérentes, chiffres contradictoires ou sans protocole) ; rempli aussi pour une étude exclue. Ce n'est pas un critère d'exclusion (décision de Thibaud, 2026-11-14) : le rapport en tient compte dans ses limites. Ajouté à partir du lot 6 ; pour les lots 1 à 5, tiré du champ `incertitudes` à la consolidation. |

## 3. Format de sortie

Un fichier TSV par lecteur et par lot (`tri/passe3-<lot>-<lecteur>.tsv`), une ligne par étude, une
colonne par champ, valeurs multiples séparées par ` ; `. Les champs d'extraction restent vides
pour une étude exclue.
