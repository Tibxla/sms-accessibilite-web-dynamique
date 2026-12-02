# Test automatisé de l'accessibilité web par exploration dynamique : paquet de reproduction

Données et scripts de la cartographie systématique (*systematic mapping study*, selon Petersen et al.
2008 et 2015) réalisée en M1 MIAGE à l'Université Paris Nanterre, cours de recherche et développement 1,
rapport final de décembre 2026. Corpus gelé le 30 novembre 2026 à 20 h : **30 études incluses**.

*English summary.* Replication package of a systematic mapping study on automated web accessibility
testing by dynamic exploration (keyboard simulation, state crawling, LLM-based agents, multi-viewport
rendering, driven screen readers). It contains the protocol, the exact search strings and their raw
counts, every screening decision with its criterion and justification, the double data extraction and
its consolidation, the analysis grid, and the scripts that regenerate every figure and number of the
report. Paper PDFs are not included (copyright); identifiers and DOIs are.

## Ce qu'il contient

| Dossier ou fichier | Contenu |
|---|---|
| `recherche/criteres.md` | Critères d'inclusion (I1 à I4) et d'exclusion (E1 à E12), règles ajoutées en cours de tri, avec leur date |
| `recherche/strategie-de-recherche.md`, `recherche/chaine-v3.md` | Chaînes de recherche V2 et V3, branches, témoins de réglage |
| `recherche/chaine-v2.json`, `recherche/chaine-v3.json`, `recherche/sciencedirect-v3-requetes.json`, `recherche/etalonnage.json` | Requêtes exactes, par base |
| `recherche/*-resultats.json`, `recherche/chaine-v3-mesure.json`, `recherche/export-*.json`, `recherche/springer-*-retenus.tsv` | Résultats bruts des requêtes (comptes, identifiants, métadonnées sans résumé) |
| `recherche/corpus-brut.tsv` | Les notices après dédoublonnage (identifiant stable, année, titre, lieu, DOI, bases) |
| `recherche/tri/` | Tri en trois passes (titre, résumé, texte intégral) : décisions de chaque relecteur, fusions, désaccords, arbitrages ; `passe3-bilan.tsv` est la décision finale de chaque étude lue au texte intégral |
| `recherche/tri/extraction-consolidee.tsv`, `recherche/tri/extraction-ecarts.md` | Double extraction des 30 études et sa consolidation |
| `recherche/grille-extraction.md`, `recherche/grille-analyse.md` | Grilles d'extraction et d'analyse (portée de l'analyse, statut de chaque couple technique et défaut, classe de comparaison) |
| `recherche/tri/analyse-*.tsv`, `recherche/tri/analyse-ecarts.md` | Passe d'analyse : codages à l'aveugle, consolidation, accords et arbitrages |
| `recherche/tri/wcag-niveaux-complement.tsv` | Critères WCAG relevés, mis en œuvre ou démontrés, pour les études concernées |
| `cartographie/` | Démographie, croisements, tableau WCAG (`demographie.md`, `croisements.md`) et cartes en bulles (SVG et PDF) |
| `recherche/*.py`, `recherche/*.js` | Scripts de recherche, de dédoublonnage, de *snowballing*, d'accord (kappa de Cohen) et de cartographie |
| `rapport/brouillons/nombres-rapport-final.py` | Recalcule tous les nombres du rapport à partir des fichiers ci-dessus |

Les identifiants sont stables d'un fichier à l'autre : `E` pour la recherche en base, `S` pour le
*snowballing*, `V` pour la chaîne V3, `F` et `D` pour des notices ajoutées au réexamen. Les suffixes des
fichiers de tri désignent le relecteur : `-claude` puis `-fable` pour le premier, `-codex` pour le second,
`-fusion` pour la décision fusionnée, `-controle` et `controle*-thibaud` pour le contrôle humain.

## Régénérer les figures et les nombres

Python 3 seul, bibliothèque standard ; la conversion des SVG en PDF suit la commande indiquée en tête de
`recherche/demographie.py`.

```
python3 recherche/demographie.py          # démographie, une figure par facette
python3 recherche/croisements.py          # croisements, cartes en bulles, tableau WCAG
python3 recherche/accord-analyse.py       # accords de la passe d'analyse
python3 rapport/brouillons/nombres-rapport-final.py          # sélection, accords, démographie
python3 rapport/brouillons/nombres-rapport-final.py analyse  # matrice, portée, comparaisons
python3 rapport/brouillons/compter-changements.py            # effet des changements de critères
```

Les scripts qui interrogent les bases (`openalex.py`, `springer*.py`, `exporter*.js`, `sciencedirect*.js`)
ont tourné en novembre 2026 ; les bases évoluent, et les rejouer donne des comptes différents. Ceux qui
pilotent un navigateur attendent un Chrome ouvert en mode de débogage distant et le paquet
`playwright-core`. La clé de l'API Springer se lit dans la variable d'environnement `SPRINGER_API_KEY`.

## Ce qui n'y est pas

Les PDF des études et les résumés des éditeurs (droits d'auteur), et les notes de travail personnelles.
Le rapport décrit le protocole, ses écarts et les menaces à la validité.
