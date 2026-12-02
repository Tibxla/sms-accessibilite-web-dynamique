# Lot V3 : ScienceDirect, bilan de l'interrogation et du dédoublonnage

Interrogation du **2026-11-23**, de 20 h 50 min 16 s à 21 h 07 min 40 s UTC, branches **C1, C2, C3 et C5** de la chaîne V3 (C4 écartée, décision du 2026-11-24). Les 56 sous-requêtes de `sciencedirect-v3-requetes.json` ont toutes été lancées, sans défi anti-robot ni connexion à un compte. **13 articles distincts** (PII) dans l'union, **10 déjà connus**, **3 retenus** : V0201 à V0203, ajoutés à la fin de `tri/v3-candidats.tsv` sans toucher aux lignes V0001 à V0200.

Scripts, tous nouveaux (`sciencedirect.js` et `dedoublonner-v3.py` inchangés) :

- `sciencedirect-v3.js` : copie de `sciencedirect.js` qui lit ses sous-requêtes dans `sciencedirect-v3-requetes.json`. Recherche avancée publique, champ `tak` (titre, résumé, mots-clés), pages de 100, 18 s entre deux pages, Chrome de la UM880 par CDP, sous le verrou `memoire-sd`. Les métadonnées (DOI, titre, revue, date, type d'article) sont lues dans la réponse JSON `/search/api` que la page de résultats appelle elle-même ; les 56 sous-requêtes ont été lues ainsi, sans recours au repli sur la liste affichée. Pour chaque sous-requête, le nombre récupéré égale le compte affiché. Sortie : `sciencedirect-v3-resultats.json`.
- `sciencedirect-v3.js --resumes` : résumés des 3 retenues lus sur la page de l'article, de 21 h 08 min 07 s à 21 h 08 min 48 s UTC, dans `resumes-sciencedirect-v3.json` (hors git, comme les autres `resumes-*.json`).
- `dedoublonner-v3-sciencedirect.py` : fusion interne, écart des déjà connus, ajout au lot.

## 1. Comptes par branche

| Branche | Sous-requêtes | Sous-requêtes non vides | Somme des comptes affichés | Articles distincts | Retenus |
|---|---|---|---|---|---|
| C1 | 10 | 0 | 0 | 0 | 0 |
| C2 | 10 | 8 | 8 | 4 | 0 |
| C3 | 30 | 15 | 32 | 8 | 2 |
| C5 | 6 | 6 | 21 | 5 | 1 |
| **Union** | **56** | **29** | | **13** | **3** |

Un article ramené par deux branches compte dans chacune (4 + 8 + 5 = 17 pour 13 articles : 4 sont dans deux branches, C2+C3 ou C2+C5).

## 2. Comptes par sous-requête

Requêtes exactes dans `sciencedirect-v3-requetes.json` ; heure de chaque sous-requête dans `sciencedirect-v3-resultats.json`.

| Sous-requête | Compte | Articles (PII) |
|---|---|---|
| C1-1 à C1-5, C1u-1 à C1u-3, C1k-1, C1k-2 | 0 chacune | |
| C2-1, C2-2 | 1, 1 | S0747717110001380 |
| C2-3 | 0 | |
| C2-4, C2-5 | 1, 1 | S0920548925000844 |
| C2-6, C2-7 | 1, 1 | S0965997812001512 |
| C2-8 | 0 | |
| C2-9, C2-10 | 1, 1 | S0950584926002041 |
| C3-1 | 3 | S0965997812001512, S0360131525000624, S1744008417000106 |
| C3-2 | 3 | S0965997812001512, S1744008417000106, S0360131525000624 |
| C3-3 | 2 | S0965997812001512, S1744008417000106 |
| C3-4, C3-5 | 2, 2 | S0747717110001380, S1744008417000106 |
| C3-6 | 0 | |
| C3-7, C3-8 | 2, 2 | S0965997812001512, S0738399115301208 |
| C3-9 | 1 | S0965997812001512 |
| C3-10, C3-11 | 1, 1 | S0747717110001380 |
| C3-12 | 0 | |
| C3-13 | 3 | S0965997812001512, S0098300416300978, S0006497125071812 |
| C3-14 | 4 | S0965997812001512, S0098300416300978, S0098300413002525, S0006497125071812 |
| C3-15 | 2 | S0965997812001512, S0098300413002525 |
| C3-16, C3-17 | 2, 2 | S0747717110001380, S0006497125071812 |
| C3-18 | 0 | |
| C3k-1 à C3k-12 | 0 chacune | |
| C5-1 | 4 | S0950584926002041, S1877050926040032, S0950584925001600, S0920548925000844 |
| C5-2 | 3 | S0950584926002041, S1877050926040032, S0920548925000844 |
| C5-3 | 2 | S0950584926002041, S1877050926040032 |
| C5-4 | 5 | S1570826826000132, S0950584926002041, S0920548925000844, S1877050926040032, S0950584925001600 |
| C5-5 | 4 | S1570826826000132, S0950584926002041, S0920548925000844, S1877050926040032 |
| C5-6 | 3 | S1570826826000132, S0950584926002041, S1877050926040032 |

## 3. Dédoublonnage

Règles de `dedoublonner-v3.py` : même DOI, ou même titre normalisé de plus de 25 caractères (`norm_doi` et `norm_titre` de `dedoublonner.py`), fusion interne avant l'écart, motif = premier fichier où l'étude figure, dans l'ordre ci-dessous. Les résultats ScienceDirect de la V2 n'ayant que PII et titre, ils sont comparés sur le PII puis sur le titre. Aucune fusion interne (13 PII, 13 études).

Ordre et fichiers lus le 2026-11-23 vers 21 h 09 UTC :

1. corpus V2, `corpus-brut.tsv` (723 lignes) ;
2. snowballing, `tri/snowball-candidats.tsv` (344), `tri/snowball-iter2-candidats.tsv` (169), `tri/snowball-iter3-candidats.tsv` (5 candidats, état du commit `538913e`, troisième itération du snowballing) ;
3. études F (`tri/lot2-titres.tsv`, `tri/passe2-etudes.tsv`) et D (`tri/snowball-resumes-fusion.tsv`), ajoutées par cohérence avec `dedoublonner-v3.py` : elles n'écartent rien ;
4. lot V3, V0001 à V0200 (`tri/v3-candidats.tsv`, 200 lignes) ;
5. ScienceDirect V2 : `sciencedirect-resultats.json` (26 articles, qu'un motif `sciencedirect-*-resultats.json` aurait manqué), `sciencedirect-v2-resultats.json` (25), `sciencedirect-v2b-resultats.json` (23). Le fichier de ce passage, `sciencedirect-v3-resultats.json`, en est exclu.

| Motif | Écartées | Études |
|---|---|---|
| corpus V2 | 3 | E0123 (S0747717110001380, *Providing RIA user interfaces with accessibility properties*, 2011, C2+C3) ; E0511 (S0920548925000844, *Artificial intelligence in web accessibility: A systematic mapping study*, 2026, C2+C5) ; E0002 (S1570826826000132, *Beyond the DOM: Visual-first web accessibility auditing…*, 2026, C5) |
| snowballing, itération 1 | 3 | S0069 (S0965997812001512, 2013, C2+C3) ; S0318 (S0950584926002041, *An empirical investigation of Large Language Models for automated software compliance testing…*, 2026, C2+C5) ; S0307 (S0950584925001600, *Towards accessible website design through artificial intelligence: A systematic literature review*, 2025, C5) |
| snowballing, itération 2 | 1 | S0503 (S0360131525000624, *Design and evaluation of a repository of toolkits based on design thinking…*, 2025, C3) |
| snowballing, itération 3 | 0 | |
| études F et D | 0 | |
| lot V3 existant | 3 | V0060 (S0098300413002525, *Development of a web application for water resources based on open source software*, 2014, C3) ; V0074 (S0738399115301208, *The impact of a primary care e-communication intervention…*, 2016, C3) ; V0077 (S0098300416300978, *Investigating metrics of geospatial web services…*, 2016, C3) |
| ScienceDirect V2 | 0 | (les 3 articles de la V2 ramenés ici sont déjà écartés plus haut, par le corpus) |
| **Total** | **10** | |

Les trois études déjà dans le lot (V0060, V0074, V0077) y étaient venues d'OpenAlex : leur ligne est laissée telle quelle, colonne `bases` comprise.

## 4. Retenues : V0201 à V0203

| Id | Année | Titre | Lieu | Type | Branches | PII | Sous-requêtes |
|---|---|---|---|---|---|---|---|
| V0201 | 2017 | Guidelines and deployment of accessibility-aware framework approach | International Journal of Web Information Systems | Research article | C3 | S1744008417000106 | C3-1 à C3-5 |
| V0202 | 2025 | Animated Patient's guide to Acute Myeloid Leukemia: Assessing patient understanding, shared decision-making, and health outcomes. | Blood | Conference abstract | C3 | S0006497125071812 | C3-13, C3-14, C3-16, C3-17 |
| V0203 | 2026 | Explainable Multi-Criteria Accessibility Assessment of Airline Booking Platforms Through LLM-Augmented TOPSIS | Procedia Computer Science | Research article | C5 | S1877050926040032 | C5-1 à C5-6 |

Colonnes du lot : `bases` = `sciencedirect`, DOI en minuscules comme dans le reste du lot, trié par année puis titre comme V0001 à V0200. Les trois ont un résumé, lu sur la page de l'article. Deux rectifications de lecture : le résumé de V0201 était lu deux fois (blocs imbriqués de la page), il est gardé une fois ; celui de V0202 commençait par les déclarations de conflits d'intérêts du résumé de congrès, retirées jusqu'à « Background: ».

V0202 n'a rien à voir avec le web accessible : d'après son résumé, C3 l'a vraisemblablement ramenée par « Ajax » (« Ajax Therapeutics », dans les déclarations d'un auteur) et par « accessible » (le site du guide). Le tri l'écartera ; elle est versée au lot comme toute notice que les branches ramènent.

## 5. Témoin S0069

**Ramenée.** S0069, Abu Doush et al., *The design of RIA accessibility evaluation tool*, *Advances in Engineering Software* (PII S0965997812001512, DOI `10.1016/j.advengsoft.2012.11.004`, datée de 2013 par ScienceDirect, 2012 dans `tri/snowball-candidats.tsv`), sort dans **11 sous-requêtes** : C2-6, C2-7, C3-1, C3-2, C3-3, C3-7, C3-8, C3-9, C3-13, C3-14, C3-15. Elle est écartée comme déjà connue (snowballing, itération 1) et n'a pas reçu de numéro V, comme sur les autres bases (`tri/v3-bilan.md`).

## 6. Pour reproduire

```
cd memoire
~/projects/10k/outils/chrome-verrou.sh executer memoire-sd 20 -- node recherche/sciencedirect-v3.js
~/projects/10k/outils/chrome-verrou.sh executer memoire-sd 20 -- node recherche/sciencedirect-v3.js --resumes S1744008417000106 S0006497125071812 S1877050926040032
python3 recherche/dedoublonner-v3-sciencedirect.py ecarter    # sans rien écrire
python3 recherche/dedoublonner-v3-sciencedirect.py ajouter    # refuse si le lot a déjà des lignes au-delà de V0200
```

Relancer `dedoublonner-v3.py` réécrit `tri/v3-candidats.tsv` en entier et efface V0201 à V0203 : relancer `ajouter` après lui.

Une relance de `sciencedirect-v3.js` saute les sous-requêtes déjà présentes dans `sciencedirect-v3-resultats.json` : supprimer le fichier pour tout refaire.
