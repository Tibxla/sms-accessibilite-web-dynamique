# Recherche des études secondaires, fin du classement de la requête R1

**Requête OpenAlex R1** sur `https://api.openalex.org/works`, avec `sort=relevance_score:desc` et le filtre exact suivant.

```text
title_and_abstract.search:(("web accessibility" OR "website accessibility" OR "accessibility of websites" OR "web accessibility evaluation") AND ("systematic review" OR "systematic literature review" OR "systematic mapping" OR "mapping study" OR "literature review" OR survey OR taxonomy OR "state of the art" OR overview)),publication_year:2015-2026
```

**Date du rejeu et du tri** : 2026-12-02. **2 titres gardés sur 109 filtrés**, soit 107 exclus. Les rangs sont ceux du rejeu.

## Les deux synthèses retenues

- **401. Automated Accessibility Testing as a Part of Continuous Delivery Process in Modern IT Projects** (2025). **Non, d’après le résumé de l’éditeur** : cette synthèse de pratiques industrielles classe les outils selon leur niveau d’intégration et la phase du projet où ils interviennent. [Résumé Springer](https://link.springer.com/chapter/10.1007/978-3-031-81372-6_9)
- **406. Accessibility Review for Web-Based Learning Tools and Materials** (2018). **Non, d’après le résumé** : la revue distingue l’évaluation manuelle de l’évaluation automatique et classe les démarches de conception selon que l’accessibilité intervient dès la conception ou après réalisation. [Notice OpenAlex](https://openalex.org/W2902857454)

## Provenance et portée du tri

Le relevé du 2026-09-20 à 19:05:20 (UTC+02:00) consigne 591 résultats et l’examen des 400 premiers titres. Aucun export ordonné de cette recherche n’a été retrouvé dans le dépôt. Le fichier `export-openalex.json` de la recherche principale porte sur une autre requête. (relevé initial du 2026-09-20, notes de travail non publiées)

Le rejeu reprend le filtre et le tri du relevé initial. Les six pages de 100 obtenues par GET contiennent respectivement 100, 100, 100, 100, 100 et 9 notices, soit 509 identifiants distincts. La page 5 donne les rangs 401 à 500 et la page 6 les rangs 501 à 509. Chaque rang a été conservé dans l’ordre renvoyé par l’API. [Page 5 du rejeu](https://api.openalex.org/works?filter=title_and_abstract.search%3A%28%28%22web+accessibility%22+OR+%22website+accessibility%22+OR+%22accessibility+of+websites%22+OR+%22web+accessibility+evaluation%22%29+AND+%28%22systematic+review%22+OR+%22systematic+literature+review%22+OR+%22systematic+mapping%22+OR+%22mapping+study%22+OR+%22literature+review%22+OR+survey+OR+taxonomy+OR+%22state+of+the+art%22+OR+overview%29%29%2Cpublication_year%3A2015-2026&per-page=100&sort=relevance_score%3Adesc&page=5&select=id%2Ctitle%2Cpublication_year%2Cabstract_inverted_index%2Cdoi) · [Page 6 du rejeu](https://api.openalex.org/works?filter=title_and_abstract.search%3A%28%28%22web+accessibility%22+OR+%22website+accessibility%22+OR+%22accessibility+of+websites%22+OR+%22web+accessibility+evaluation%22%29+AND+%28%22systematic+review%22+OR+%22systematic+literature+review%22+OR+%22systematic+mapping%22+OR+%22mapping+study%22+OR+%22literature+review%22+OR+survey+OR+taxonomy+OR+%22state+of+the+art%22+OR+overview%29%29%2Cpublication_year%3A2015-2026&per-page=100&sort=relevance_score%3Adesc&page=6&select=id%2Ctitle%2Cpublication_year%2Cabstract_inverted_index%2Cdoi)

Les rangs 510 à 591, soit 82 positions, sont absents du rejeu. En l’absence de la liste de septembre, la correspondance entre les 109 notices examinées et les 191 notices historiques reste inconnue. Ce tri ne permet donc pas de déclarer les 591 notices de septembre toutes examinées.

## Règle de lecture

Une revue narrative, un état de l’art ou une cartographie a été gardé si la synthèse porte, au moins en partie, sur les méthodes ou outils d’évaluation automatisée de l’accessibilité web ou mobile. Le classement par technique d’exploration est une question posée après inclusion. Au rang 401, le résumé présente une synthèse de pratiques industrielles et une classification des outils, sans annoncer de protocole de revue systématique. Au rang 473, la comparaison de trois outils précède la construction et l’évaluation d’un prototype. Cette contribution primaire a été exclue.

OpenAlex a livré du texte dans le champ résumé pour 100 des 109 notices. Pour les deux titres proches du sujet dont le résumé OpenAlex manquait, le résumé de l’éditeur au rang 401 et celui d’Europe PMC au rang 475 ont permis de trancher. Les sept autres exclusions sans résumé OpenAlex reposent sur le titre. Dans le TSV, un trait d’union court remplace les tirets longs de quatre titres. [Résumé du rang 475](https://europepmc.org/article/MED/37852419) · [Décisions par rang](revues-191-titres.tsv)
