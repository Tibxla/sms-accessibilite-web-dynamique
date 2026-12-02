# Grille de la passe d'analyse : portée, statut des défauts, comparaison

Version du **2026-12-01**, écrite avant tout codage, après le gel du corpus (30 études). Elle complète
`grille-extraction.md` sans la remplacer : les facettes déjà consolidées (`tri/extraction-consolidee.tsv`)
ne se recodent pas. Deux relecteurs à l'aveugle l'un de l'autre (Fable, puis GPT par Codex) ; chaque
fichier est committé avant la comparaison ; Thibaud tranche les désaccords en un seul lot.

Origine : visite de suivi du 2026-11-25. P. Poizat demande une grille de lecture et des cartes en bulles
pour repérer les vides, et donne en exemple « des outils qui travaillent page par page plutôt que sur un
parcours de plusieurs pages ». **Cet exemple est une hypothèse à vérifier, pas un résultat attendu** :
la facette doit pouvoir la confirmer comme l'infirmer. La critique d'Astra (défauts 3 et 5) demande en
outre la matrice technique par défaut avec un statut, et un décompte des comparaisons à un outil statique.

Chaque valeur codée s'appuie sur **une page et une courte citation** du PDF (`references/corpus/<id>.pdf`).

## 1. Portée de l'analyse (QR1)

Ce qui fait foi : **ce que l'approche explore en une exécution**, tel que l'article le décrit et le fait
dans son évaluation. On code deux champs, avec les mêmes valeurs.

| Valeur | Définition | Exemples typiques |
|---|---|---|
| `page isolée` | L'approche travaille sur une URL à la fois, et ses actions ne changent pas le contenu de la page : déplacement du focus, tabulation, redimensionnement, lecture au lecteur d'écran de la page chargée. | Graphe de navigation au clavier d'une page ; rendu de la même page à plusieurs tailles. |
| `états d'une page` | Ses actions modifient le contenu de la même page (ouverture d'un widget, d'un menu, d'un dialogue, saisie, contenu chargé en Ajax) et elle analyse les états obtenus, sans quitter la page. | Crawler d'états limité à une URL ; vérification d'un widget dans ses états. |
| `parcours sur plusieurs pages` | Elle enchaîne plusieurs pages ou écrans d'une même application dans une exécution (suivre un lien, soumettre un formulaire qui mène ailleurs, exécuter une tâche de bout en bout) et analyse l'enchaînement ou chacune de ses étapes. | Agent qui réalise une tâche (réserver, acheter) ; crawler d'une application ; test scripté de bout en bout. |
| `non déterminable` | Le texte ne permet pas de choisir. Dire pourquoi dans `incertitudes`. | |

- `portee_approche` : la valeur **la plus large** que l'approche est décrite comme capable de faire.
- `portee_evaluee` : la valeur la plus large **effectivement exercée** dans l'évaluation de l'article
  (ou `pas d'évaluation`). Si l'article ne dit pas comment l'évaluation a été menée : `non déterminable`.
- Une seule valeur par champ. Collecter des pages par un crawler, puis analyser chaque page chargée
  sans action, ce n'est pas un parcours (c'est la règle E2 du 13/11 : ces études ne sont pas au corpus).
  Analyser séparément plusieurs pages, chacune comme une `page isolée`, reste `page isolée` : le
  parcours suppose que l'exécution passe d'une page à la suivante.

## 2. Statut de chaque défaut, par technique (QR2)

Pour chaque défaut visé par l'étude, on donne **la technique qui le traite** et **son statut**.
Format du champ `defauts_statut` : une entrée par couple, séparées par ` ; `, sous la forme
`technique | défaut | statut`. La technique reprend une valeur de `technique` de
`extraction-consolidee.tsv` pour cette étude ; quand l'étude en combine plusieurs, attribuer le défaut à
celle qui le détecte d'après le texte (sinon `technique non attribuable`).

**Vocabulaire fermé des défauts** (les neuf premiers sont ceux de la grille d'extraction ; les suivants
regroupent les libellés « autre » de l'extraction consolidée) :

1. `élément inatteignable au clavier`
2. `piège au clavier`
3. `ordre du focus`
4. `focus invisible`
5. `rôle ou état ARIA incorrect`
6. `contenu dynamique non annoncé`
7. `effort de navigation`
8. `boîte de dialogue` (focus non déplacé, non retenu ou non rendu à la fermeture)
9. `perte de contenu au reflow`
10. `perte du focus`
11. `élément atteint mais non activable`
12. `changement de contexte inattendu`
13. `erreur de formulaire` (non signalée, non associée, sans suggestion)
14. `contenu au survol ou au focus`
15. `contenu en mouvement`
16. `nom accessible ou étiquette manquant`
17. `alternative textuelle`
18. `contraste ou couleur seule`
19. `structure et repères` (titres, régions, repères ARIA)
20. `taille de cible ou de texte`
21. `échecs aux règles dans les états atteints` (l'approche applique un jeu de règles générique, WCAG
    ou d'un outil, à chaque état, sans que l'article isole des défauts particuliers)
22. `autre (libellé)` : seulement si rien ne convient ; le libellé dit le défaut.

**Statut**, une valeur par couple :

| Statut | Quand |
|---|---|
| `démontré` | L'évaluation rapporte au moins une détection vraie de ce défaut par l'approche (instance trouvée et vérifiée, rappel ou précision mesurés pour ce défaut, ou cas montré en exemple sur une vraie page). |
| `échec rapporté` | L'article rapporte que l'approche manque ce défaut, ou le détecte mal (faux négatifs dominants, cas d'échec nommé), sans détection vraie rapportée pour lui. |
| `visé` | L'approche est conçue pour ce défaut, mais aucun résultat de détection propre à lui n'est rapporté (proposition sans évaluation, ou résultat global sans détail par défaut). |

Si l'article rapporte des détections vraies **et** des échecs notables pour le même défaut, coder
`démontré` et le dire dans `incertitudes`. Un défaut cité seulement dans l'état de l'art n'est pas visé.

## 3. Comparaison (QR3)

Champ `comparaison_classe`, une ou plusieurs valeurs séparées par ` ; ` :

- `outil statique` : comparaison directe, sur les mêmes sujets, à un outil qui analyse la page chargée
  (axe-core, WAVE, Lighthouse, AChecker, QualWeb sans interaction…) ;
- `même outil sans exploration` : l'approche comparée à elle-même limitée à l'état initial ;
- `autre approche dynamique` : comparaison à un travail antérieur ou concurrent qui exécute la page ;
- `humain` : comparaison à des experts, à un audit manuel ou à des utilisateurs (au-delà de la seule
  vérité de terrain) ;
- `aucune`.

Champ `comparaison_resultat` : si `outil statique` ou `même outil sans exploration`, une phrase avec
les chiffres et leur unité (gain, perte, temps), et la page.

## 4. Fichier de sortie

`tri/analyse-<relecteur>.tsv` (`fable` ou `codex`), une ligne par étude incluse, en-tête :

```
id	portee_approche	portee_evaluee	defauts_statut	comparaison_classe	comparaison_resultat	citations	incertitudes
```

`citations` : les passages qui fondent chaque champ, avec leur page (« p. 5 : "…" »). Ni tabulation ni
retour à la ligne dans une cellule.
