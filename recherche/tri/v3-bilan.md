# Lot V3 à trier : bilan de l'export et du dédoublonnage

Export et dédoublonnage du **2026-11-23**, branches **C1, C2, C3 et C5** de la chaîne V3 (`chaine-v3.md`), C4 écartée (décision du 2026-11-24 : bruitée). Sortie : `tri/v3-candidats.tsv`, **200 études** numérotées V0001 à V0200, aucune déjà passée au tri.

**Lot partiel** : ScienceDirect n'est pas encore interrogé (défi Cloudflare ; les 56 sous-requêtes sont prêtes dans `sciencedirect-v3-requetes.json`, à lancer dans le Chrome de Thibaud). Ses notices s'ajouteront à la suite, à partir de V0201, sans renuméroter.

Scripts, tous nouveaux (aucun fichier de la V2 modifié) : `exporter-v3.js` (ACM, IEEE), `springer-v3.py` (Springer), `dedoublonner-v3.py` (OpenAlex, fusion, écart, numérotation). Sorties intermédiaires : `export-acm-v3.json`, `export-ieee-v3.json`, `springer-v3-retenus.tsv` ; résumés hors git dans `resumes-acm-v3.json`, `resumes-ieee-v3.json`, `resumes-springer-v3.json`, cache Springer dans `cache-springer-v3/` (ignoré par son propre `.gitignore`).

## 1. Comptes bruts par base et par branche

Une notice ramenée par deux branches compte dans chacune ; la dernière colonne compte les notices distinctes de la base.

| Base | C1 | C2 | C3 | C5 | Lignes | Notices distinctes | Date |
|---|---|---|---|---|---|---|---|
| acm | 2 | 41 | 54 | 21 | 118 | 90 | 2026-11-23, 17 h 09 à 17 h 12 UTC |
| ieee | 2 | 15 | 10 | 12 | 39 | 32 | 2026-11-23, 17 h 12 UTC |
| openalex | 6 | 122 | 141 | 53 | 322 | 256 | 2026-11-23, 15 h 36 à 15 h 43 UTC (cache de la mesure) |
| springer | 2 | 20 | 21 | 6 | 49 | 35 | 2026-11-23, 17 h 09 à 17 h 15 UTC (téléchargement) |
| **Total** | 12 | 198 | 226 | 92 | **528** | **413** | |

Contrôles :

- **ACM et IEEE** : les totaux affichés par les sites et le nombre de notices exportées concordent, et ils sont égaux aux comptes lus le 2026-11-23 (`journal.md`) : ACM 2, 41, 54, 21 ; IEEE 2, 15, 10, 12. Aucun défi anti-robot, aucune connexion à un compte. Les résumés ACM sont ceux de la liste de résultats : des extraits (médiane 254 caractères), pas le résumé complet.
- **OpenAlex** : aucun appel pour les notices, tout vient du cache de la mesure (`~/.cache/chaine-v3-mesure/`), lu par morceau comme dans `chaine-v3-mesure.py` (C1 = 2 morceaux, C2 = 3) ; les comptes sont ceux de `chaine-v3-mesure.json` (6, 122, 141, 53). Résumés des seuls retenus demandés par identifiant (4 appels de 50, 2026-11-23 vers 17 h 15 UTC, User-Agent générique `sms-mesure/0.1`), reconstruits de l'index inversé.
- **Springer** : la requête du complément entier (C4 comprise) annonce **4 967** notices en texte intégral, comme le 2026-11-23 ; **199 appels** de 25, sous le quota de 500 par jour. Le filtre local (titre, résumé, mots-clés ; motifs de `springer.motif`, flexions admises) est appliqué aux deux caches : 4 967 notices du complément et 11 537 notices du cache de la V2 qui n'y étaient pas déjà, soit 16 504 lues. **35 retenues** par C1, C2, C3 ou C5 (34 du cache du complément, 1 de celui de la V2), dont 3 que le filtre local range aussi dans la V2.

## 2. Fusion et écarts

- 528 lignes, 413 notices distinctes par base, **309 études** après fusion entre bases (même DOI, ou même titre normalisé de plus de 25 caractères, `norm_doi` et `norm_titre` de `dedoublonner.py`). La fusion passe avant l'écart : un préprint dont la version publiée est déjà connue part avec elle.
- Écartées parce que déjà passées au tri, 109 études (169 notices) :

| Motif (premier fichier où l'étude figure) | Études | Notices |
|---|---|---|
| corpus V2 (corpus-brut.tsv) | 60 | 88 |
| snowballing, itération 1 (tri/snowball-candidats.tsv) | 37 | 63 |
| snowballing, itération 2 (tri/snowball-iter2-candidats.tsv) | 12 | 18 |
| études F (`tri/lot2-titres.tsv`, `tri/passe2-etudes.tsv`) et D (`tri/snowball-resumes-fusion.tsv`) | 0 | 0 |

- **Retenues : 200 études.**

Contrôle par les études du snowballing : S0065, S0069, S0096, S0099, S0154 et S0070 sont toutes retrouvées par les branches et toutes écartées comme déjà connues (itération 1). Aucune n'a reçu de numéro V.

Fusions par titre entre deux DOI différents, à relire (5) :

- `10.1109/ide66625.2025.00015` = `10.48550/arxiv.2503.09673`, « A Prototype VS Code Extension to Improve Web Accessible Development »
- `10.18293/seke2015-059` = `10.1142/s0218194015710163`, « Finding and Emulating Keyboard, Mouse, and Touch Interactions and Gestures while Crawling RIAs »
- `10.5281/zenodo.20360787` = `10.22541/au.177282002.24340653/v2`, « Accessibility Concept Emergence in the Pythia Suite: Thresholds, Binding, and the Declarative-Evaluative Gap »
- `10.22541/au.177272262.29393798/v1` = `10.22541/au.177282002.24340653/v1`, « Sustained Deep-Network Binding Is a Correlate of Accessibility Concept Emergence: Evidence from the Pythia and GPT-2 Model Suites »
- `10.1609/aaai.v40i45.41193` = `10.48550/arxiv.2511.03471`, « Towards Scalable Web Accessibility Audit with MLLMs as Copilots »

## 3. Les 200 retenues

| Par branche | C1 | C2 | C3 | C5 |
|---|---|---|---|---|
| études | 3 | 72 | 126 | 41 |

Combinaisons : C3 102, C2 31, C2+C3 24, C5 23, C2+C5 17, C1 2, C1+C5 1.

Bases : openalex 119, acm 20, openalex+springer 19, ieee 15, acm+openalex 15, ieee+openalex 8, springer 4.

Par période : 27 avant 2010, 54 de 2010 à 2016, 25 de 2017 à 2023, 94 de 2024 à 2026. 26 sans DOI ; 194 avec un résumé (les 6 sans résumé sont des notices OpenAlex que l'API ne redistribue pas).

OpenAlex en apporte 161 : les **160** notices de `chaine-v3-mesure.json` (`a_trier`) qui répondent à C1, C2, C3 ou C5 (208 moins les 48 que seule C4 ramène), toutes retenues, et **3** notices que la mesure rangeait dans la V2 du jour, parues ou indexées depuis le 2026-11-08 et jamais triées (W7225460992, W7226027401, W7225563529) : une branche du complément les ramène aussi, elles sont gardées, comme le sont celles d'ACM et d'IEEE, pour lesquelles l'appartenance à la V2 du jour n'est pas mesurée. Deux couples OpenAlex se fusionnent entre eux (préprint et version publiée), d'où 161 lignes pour 163 notices.

Le champ `type` reprend le vocabulaire de chaque base (OpenAlex `article`, ACM `research-article`, IEEE `IEEE Conferences`, Springer `Chapter ConferencePaper`…). Les métadonnées viennent d'ACM, d'IEEE ou de Springer quand l'étude y figure, sinon d'OpenAlex ; le résumé est le plus long des résumés disponibles.

## 4. Requêtes exactes

### OpenAlex

Champ et filtres : `title_and_abstract.search:Q,publication_year:1900-2026,type:article|conference-paper|book-chapter|review|preprint`, `Q` étant chacun des morceaux ci-dessous (exportés un par un le 2026-11-23, réunis en local sur l'identifiant OpenAlex).

C1, morceau `ACC&USR&ACT&WEB` :

```
(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") AND (keyboard OR "screen reader" OR "screen readers" OR "assistive technology" OR "assistive technologies") AND ("acceptance test" OR "acceptance tests" OR "acceptance testing") AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")
```

C1, morceau `ACC&USR&VE2&WEB` :

```
(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") AND (keyboard OR "screen reader" OR "screen readers" OR "assistive technology" OR "assistive technologies") AND ("automated verification" OR "automatic verification") AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")
```

C2, morceau `DEF&RIC&WEB` :

```
("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations") AND ("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA") AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")
```

C2, morceau `DEF&ACT&WEB` :

```
("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations") AND ("acceptance test" OR "acceptance tests" OR "acceptance testing") AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")
```

C2, morceau `DEF&LLM&WEB` :

```
("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations") AND (LLM OR LLMs OR "language model" OR "language models") AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")
```

C3, morceau `ACC&RIC&EVA&WEB` :

```
(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") AND ("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA") AND (evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")
```

C5, morceau `WCAG&LLM&EVA&WEB` :

```
(WCAG) AND (LLM OR LLMs OR "language model" OR "language models") AND (evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")
```

### ACM Digital Library (paramètre `AllField`, pages de 50)

V3-C1, 2 résultats, 2 exportés, 2026-11-23T17:10:19.630Z :

```
((Title:(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") OR Abstract:(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") OR Keyword:(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation")) AND (Title:(keyboard OR "screen reader" OR "screen readers" OR "assistive technology" OR "assistive technologies") OR Abstract:(keyboard OR "screen reader" OR "screen readers" OR "assistive technology" OR "assistive technologies") OR Keyword:(keyboard OR "screen reader" OR "screen readers" OR "assistive technology" OR "assistive technologies")) AND (Title:("acceptance test" OR "acceptance tests" OR "acceptance testing" OR "automated verification" OR "automatic verification") OR Abstract:("acceptance test" OR "acceptance tests" OR "acceptance testing" OR "automated verification" OR "automatic verification") OR Keyword:("acceptance test" OR "acceptance tests" OR "acceptance testing" OR "automated verification" OR "automatic verification")) AND (Title:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Abstract:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Keyword:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")))
```

V3-C2, 41 résultats, 41 exportés, 2026-11-23T17:11:04.900Z :

```
((Title:("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations") OR Abstract:("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations") OR Keyword:("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations")) AND (Title:("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA" OR "acceptance test" OR "acceptance tests" OR "acceptance testing" OR LLM OR LLMs OR "language model" OR "language models") OR Abstract:("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA" OR "acceptance test" OR "acceptance tests" OR "acceptance testing" OR LLM OR LLMs OR "language model" OR "language models") OR Keyword:("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA" OR "acceptance test" OR "acceptance tests" OR "acceptance testing" OR LLM OR LLMs OR "language model" OR "language models")) AND (Title:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Abstract:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Keyword:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")))
```

V3-C3, 54 résultats, 54 exportés, 2026-11-23T17:11:58.058Z :

```
((Title:(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") OR Abstract:(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") OR Keyword:(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation")) AND (Title:("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA") OR Abstract:("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA") OR Keyword:("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA")) AND (Title:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) OR Abstract:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) OR Keyword:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification)) AND (Title:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Abstract:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Keyword:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")))
```

V3-C5, 21 résultats, 21 exportés, 2026-11-23T17:12:19.022Z :

```
((Title:(WCAG) OR Abstract:(WCAG) OR Keyword:(WCAG)) AND (Title:(LLM OR LLMs OR "language model" OR "language models") OR Abstract:(LLM OR LLMs OR "language model" OR "language models") OR Keyword:(LLM OR LLMs OR "language model" OR "language models")) AND (Title:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) OR Abstract:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) OR Keyword:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification)) AND (Title:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Abstract:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Keyword:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")))
```

### IEEE Xplore (`/rest/search`, `queryText`, pages de 100)

V3-C1, 2 résultats, 2 exportés, 2026-11-23T17:12:31.637Z :

```
(("All Metadata":accessibility OR "All Metadata":a11y OR "All Metadata":WCAG OR "All Metadata":"keyboard users" OR "All Metadata":"keyboard navigation") AND ("All Metadata":keyboard OR "All Metadata":"screen reader" OR "All Metadata":"screen readers" OR "All Metadata":"assistive technology" OR "All Metadata":"assistive technologies") AND ("All Metadata":"acceptance test" OR "All Metadata":"acceptance tests" OR "All Metadata":"acceptance testing" OR "All Metadata":"automated verification" OR "All Metadata":"automatic verification") AND ("All Metadata":web OR "All Metadata":website OR "All Metadata":websites OR "All Metadata":"web page" OR "All Metadata":"web pages" OR "All Metadata":"web application" OR "All Metadata":"web applications" OR "All Metadata":"web apps" OR "All Metadata":"web interface" OR "All Metadata":"web interfaces" OR "All Metadata":"web UI" OR "All Metadata":"web-based"))
```

V3-C2, 15 résultats, 15 exportés, 2026-11-23T17:12:39.137Z :

```
(("All Metadata":"accessibility issues" OR "All Metadata":"accessibility failures" OR "All Metadata":"accessibility barriers" OR "All Metadata":"accessibility testing" OR "All Metadata":"accessibility evaluation" OR "All Metadata":"accessibility problems" OR "All Metadata":"accessibility violations") AND ("All Metadata":"rich internet application" OR "All Metadata":"rich internet applications" OR "All Metadata":RIA OR "All Metadata":RIAs OR "All Metadata":Ajax OR "All Metadata":"WAI-ARIA" OR "All Metadata":"acceptance test" OR "All Metadata":"acceptance tests" OR "All Metadata":"acceptance testing" OR "All Metadata":LLM OR "All Metadata":LLMs OR "All Metadata":"language model" OR "All Metadata":"language models") AND ("All Metadata":web OR "All Metadata":website OR "All Metadata":websites OR "All Metadata":"web page" OR "All Metadata":"web pages" OR "All Metadata":"web application" OR "All Metadata":"web applications" OR "All Metadata":"web apps" OR "All Metadata":"web interface" OR "All Metadata":"web interfaces" OR "All Metadata":"web UI" OR "All Metadata":"web-based"))
```

V3-C3, 10 résultats, 10 exportés, 2026-11-23T17:12:46.481Z :

```
(("All Metadata":accessibility OR "All Metadata":a11y OR "All Metadata":WCAG OR "All Metadata":"keyboard users" OR "All Metadata":"keyboard navigation") AND ("All Metadata":"rich internet application" OR "All Metadata":"rich internet applications" OR "All Metadata":RIA OR "All Metadata":RIAs OR "All Metadata":Ajax OR "All Metadata":"WAI-ARIA") AND ("All Metadata":evaluate OR "All Metadata":evaluating OR "All Metadata":evaluation OR "All Metadata":test OR "All Metadata":tests OR "All Metadata":testing OR "All Metadata":validate OR "All Metadata":validating OR "All Metadata":validation OR "All Metadata":verify OR "All Metadata":verifying OR "All Metadata":verification) AND ("All Metadata":web OR "All Metadata":website OR "All Metadata":websites OR "All Metadata":"web page" OR "All Metadata":"web pages" OR "All Metadata":"web application" OR "All Metadata":"web applications" OR "All Metadata":"web apps" OR "All Metadata":"web interface" OR "All Metadata":"web interfaces" OR "All Metadata":"web UI" OR "All Metadata":"web-based"))
```

V3-C5, 12 résultats, 12 exportés, 2026-11-23T17:12:53.918Z :

```
(("All Metadata":WCAG) AND ("All Metadata":LLM OR "All Metadata":LLMs OR "All Metadata":"language model" OR "All Metadata":"language models") AND ("All Metadata":evaluate OR "All Metadata":evaluating OR "All Metadata":evaluation OR "All Metadata":test OR "All Metadata":tests OR "All Metadata":testing OR "All Metadata":validate OR "All Metadata":validating OR "All Metadata":validation OR "All Metadata":verify OR "All Metadata":verifying OR "All Metadata":verification) AND ("All Metadata":web OR "All Metadata":website OR "All Metadata":websites OR "All Metadata":"web page" OR "All Metadata":"web pages" OR "All Metadata":"web application" OR "All Metadata":"web applications" OR "All Metadata":"web apps" OR "All Metadata":"web interface" OR "All Metadata":"web interfaces" OR "All Metadata":"web UI" OR "All Metadata":"web-based"))
```

### Springer Nature

API Meta (`https://api.springernature.com/meta/v2/json`, `p=25`, `s=1` à `4951`), texte intégral, 4 967 notices :

```
((accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") AND (keyboard OR "screen reader" OR "screen readers" OR "assistive technology" OR "assistive technologies") AND ("acceptance test" OR "acceptance tests" OR "acceptance testing" OR "automated verification" OR "automatic verification") AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")) OR (("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations") AND ("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA" OR "acceptance test" OR "acceptance tests" OR "acceptance testing" OR LLM OR LLMs OR "language model" OR "language models") AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")) OR ((accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") AND ("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA") AND (evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")) OR (("keyboard accessibility" OR "focus order" OR "focus management" OR "focus indicator" OR "keyboard trap" OR "keyboard traps" OR "tab order" OR "keyboard operability") AND (evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")) OR ((WCAG) AND (LLM OR LLMs OR "language model" OR "language models") AND (evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based"))
```

Filtre local ensuite : une notice est gardée si son titre, son résumé et ses mots-clés satisfont l'une des branches C1 `ACC&USR&AUT+&WEB`, C2 `DEF&DYN+&WEB`, C3 `ACC&RIC&EVA&WEB`, C5 `WCAG&LLM&EVA&WEB` (blocs de `chaine-v3-mesure.py`).

### ScienceDirect

Non interrogé. Les 56 sous-requêtes C1 (10), C2 (10), C3 (30, dont 12 `C3k`) et C5 (6) sont dans `sciencedirect-v3-requetes.json`.

## 5. Pour reproduire

```
cd memoire
~/projects/10k/outils/chrome-verrou.sh executer memoire-v3 15 -- node recherche/exporter-v3.js
python3 recherche/springer-v3.py telecharger   # reprend où il s'était arrêté
python3 recherche/springer-v3.py filtrer
python3 recherche/dedoublonner-v3.py
```
