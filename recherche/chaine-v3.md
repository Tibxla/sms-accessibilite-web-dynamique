# Chaîne de recherche V3 : termes ajoutés, traduction par base, effet mesuré

Conçue et mesurée le **2026-11-23**, après le rendu du rapport à date. Elle répond au manque
déclaré dans ce rapport (§5.2, « la chaîne n'a pas été élargie ») et à l'audit du 2026-11-13
(A2). **Aucun fichier de la V2 n'est modifié** : `requetes.py`, `chaines.sh`, `openalex.py`,
`sciencedirect.js`, `springer.py`, `chaine-v2.json` et les exports restent ce qu'ils étaient.

Fichiers de la V3 :

- `chaine-v3.md`, cette page ;
- `chaine-v3.json`, les requêtes prêtes à coller, au format de `chaine-v2.json` (`id`, `base`,
  `url`, `requete`), pour ACM, IEEE, OpenAlex, Springer et ScienceDirect ;
- `chaine-v3-mesure.py`, qui définit les blocs (ceux de la V2 sont importés de `requetes.py`),
  engendre `chaine-v3.json` et fait la mesure OpenAlex ;
- `chaine-v3-mesure.json`, la sortie brute de la mesure : requêtes, comptes, et la liste des
  208 notices OpenAlex à trier (identifiant, DOI, titre, année, lieu, type, branches).

**État** : la mesure n'est faite que sur OpenAlex. Les comptes ACM, IEEE, ScienceDirect et le
téléchargement Springer restent à faire (§6). Rien n'est encore versé au tri.

## 1. Ce que la V2 manquait, étude par étude

La chaîne V2 est `(ACC AND USR AND AUT AND WEB) OR (DEF AND DYN AND WEB)`. Les titres et les
résumés complets des études trouvées par le seul *snowballing* (`tri/snowball-resumes.json`) ont
été passés dans le filtre local de la V2 (`springer.motif`, flexions admises), bloc par bloc :

| Étude | WEB | ACC | USR | AUT | DEF | DYN | Ce qui manque |
|---|---|---|---|---|---|---|---|
| S0065, *Evaluating the accessibility of rich internet applications* (W4A 2012) | oui | oui | non | non | oui | non | `DYN` : « Rich Internet Applications (RIA) », « triggering possible events » ; pas d'utilisateur nommé, la branche S1 lui est fermée |
| S0069, *The design of RIA accessibility evaluation tool* (2012) | oui | oui | non | non | oui | non | `DYN` : le résumé dit « RIA », « RIA events controller », « WAI-ARIA », « web robot » |
| S0096, *Acceptance tests for validating ARIA requirements in widgets* (UAIS 2015) | oui | oui | oui | non | non | oui | `AUT` : « acceptance tests », « automatically evaluate », « verify » |
| S0099, *Conducting Acceptance Tests for Elderly People on the Web* (2015) | oui | oui | oui | non | oui | non | `AUT` ou `DYN` : « acceptance tests », « tests » |
| S0154, *Modular Verification of Web Page Layout* (2019) | oui | oui | oui | non | non | non | `AUT` : « automated verification », « verification tools » |
| S0070, *Using acceptance tests to validate accessibility requirements in RIA* (W4A 2012), version conférence de S0096, écartée en E9 | oui | oui | oui | non | non | non | `AUT` : « acceptance tests », « testing » |

Pour S0065, le diagnostic est fait sur le résumé complet d'OpenAlex (157 mots, relu le
2026-11-23) : `tri/snowball-resumes.json` n'en garde que les trois premières phrases, où
l'expression « accessibility evaluation » ne figure pas encore. **La passe résumé de S0065 a donc
porté sur un résumé tronqué** ; l'étude a été gardée, sans conséquence, mais le fichier est à
compléter.

Les cinq études échouent donc sur `AUT` ou sur `DYN` : élargir ces deux blocs suffit à les
rattraper. Deux d'entre elles, S0096 et S0070, n'ont par ailleurs aucune expression de `DEF` : elles
écrivent « evaluating ARIA requirements », « testing accessibility requirements ». Une étude de la
même veine sans clavier ni test d'acceptation échapperait encore, d'où la branche S3 (§3).

Deux constats s'ajoutent, tirés de l'audit A2 (`audit-2026-11-13.md`, sondages OpenAlex du
2026-11-13) : le vocabulaire du clavier et du focus hors du mot *detect* (« keyboard
accessibility », « focus order », 97 notices dont 83 absentes du corpus) et celui des LLM
(783 notices sondées, 600 lues, 574 absentes).

## 2. Termes ajoutés, et pourquoi

Chaque terme est rattaché à une étude ou à un constat. Les comptes entre parenthèses sont ceux
d'OpenAlex le 2026-11-23, sur les mêmes filtres que la V2.

| Terme | Bloc | Rattaché à |
|---|---|---|
| "acceptance test", "acceptance tests", "acceptance testing" | `AUT3` et `DYN3` | S0096 (« by using acceptance tests »), S0099 (titre), S0070 (titre). Dans `AUT`, il rattrape S0096 ; dans `DYN`, S0099, dont le résumé nomme le défaut (« accessibility evaluation ») mais aucune exécution. |
| "automated verification", "automatic verification" | `AUT3` | S0154 (« Automated verification can ensure that a web page satisfies accessibility… »). La seconde forme est la variante *automatic* de la première, comme la V2 double *automated testing* et *automatically detect*. |
| "rich internet application", "rich internet applications", RIA, RIAs, Ajax, "WAI-ARIA" | `DYN3`, et bloc `RIC` de la branche S3 | S0065 (« Rich Internet Applications (RIA) »), S0069 (« RIAs », « WAI-ARIA »), S0096 et S0070 (« Ajax applications and RIAs ») ; sondage « ria-ajax » de l'audit (114 notices, 99 absentes). |
| evaluate, evaluating, evaluation, test, tests, testing, validate, validating, validation, verify, verifying, verification | bloc `EVA`, neuf, dans S3, S4 et S5 | S0096 (« validating » au titre, « evaluating ARIA requirements », « verify », aucune expression de `DEF`), S0070 (« validate », « testing accessibility requirements »), S0065 (« evaluate the accessibility »), S0154 (« verification »). Constat de l'audit : `AUT` n'a ni *testing* ni *evaluation* seuls. Ce bloc ne se combine jamais avec `ACC` seul : il est toujours tenu par un bloc étroit (`RIC`, `FOC` ou `LLM`). |
| "keyboard accessibility" | bloc `FOC` de la branche S4 | S0096 et S0070 (« verify keyboard accessibility », « guarantee keyboard accessibility ») ; sondage « clavier-focus » de l'audit. |
| "focus indicator" | `FOC` | Témoin bhagat2026w4a (« Focus-Indicator Detection ») ; sondage « clavier-focus ». |
| "focus order", "focus management", "keyboard trap", "keyboard traps", "tab order", "keyboard operability" | `FOC` | Sondage « clavier-focus » de l'audit A2, dont ce sont les termes. Aucune étude du *snowballing* ne les porte : ils sont rattachés au constat, pas à une étude. |
| LLM, LLMs, "language model", "language models" | `DYN3`, et bloc `LLM` de la branche S5 | Sondage « llm » de l'audit A2 et ses titres de 2026 (*Expanding WCAG Success Criteria Testing Coverage with Browser-Native AI*, *Evaluating the Feasibility of LLM-Based Automation of Manual WCAG Compliance Testing*…). « language model » couvre « large language model ». |

### Termes et formulations écartés, chiffres à l'appui

« Jamais triées » : ni le DOI ni le titre normalisé ne figurent dans `corpus-brut.tsv`, les
exports de la V2, `springer-retenus.tsv`, `tri/snowball-candidats.tsv` ou
`tri/snowball-iter2-candidats.tsv` (seconde itération du *snowballing*, du 2026-11-23).

| Formulation | Notices | Jamais triées | Pourquoi écartée |
|---|---|---|---|
| V3 naïve, correction (a) de l'audit : *automated*, *automatic*, *automatically* dans `AUT` ; Ajax, "rich internet", RIA, JavaScript, ARIA, interactive, "keyboard accessibility", focus, LLM, "language model", browser dans `DYN` | **1 265** (V2 : 389) | non exportée | 876 notices de plus sur OpenAlex seul : hors de portée d'un tri en quelques jours. JavaScript, interactive, focus et browser n'ont été mesurés que dans ce total. |
| `DEF AND (automated OR automatic OR automatically) AND WEB` | 593 | 445 | Écartée sur le volume, titres non lus : par construction, c'est toute l'évaluation automatique d'accessibilité, statique comprise. |
| `ACC AND USR AND (automated OR automatic OR automatically) AND WEB` | 305 | 183 | Écartée sur le volume, titres non lus ; S0096, la seule étude qui la réclamait, est rattrapée par « acceptance tests ». |
| S3 avec « ARIA », « widget », « widgets » dans `RIC` | 268 | 215 | 127 notices de plus que S3 ; au titre, « ARIA » seul est cité par les audits de sites (erreurs ARIA relevées par WAVE ou axe), « widget » par les extensions d'aide (E5). Le titre de S0096 les porte, mais son résumé est rattrapé par RIAs, Ajax et « acceptance tests ». |
| `ACC AND USR AND (widget OR widgets OR ARIA) AND EVA AND WEB` | 59 | 37 | Lu au titre : aides à la navigation et audits, rien que S3 n'apporte déjà. |
| S3 sans le bloc `WEB` | 210 | 167 | « RIA » est aussi un dosage radio-immunologique et une étude d'impact réglementaire : 69 notices de plus, hors sujet. |
| `DEF AND RIC` sans le bloc `WEB` | 50 | 30 | 5 notices de plus que la V3, aucune dans le sujet au titre. |
| "acceptance tests" avec `ACC` seul, sans utilisateur ni défaut | 153 | non exportée | Écartée sur le volume, titres non lus ; avec `USR` ou `DEF`, il reste 3 et 5 notices, et les trois études sont retrouvées. |
| « verification » seul dans `AUT` | 61 | non exportée | Écartée sur le volume, titres non lus ; les deux expressions retenues en rendent 3, dont S0154. |
| « automatic evaluation », « automated evaluation », « automatically evaluate » dans `AUT` | 18 | 9 | Audits de sites par outil (E4) au titre. |
| LLM dans `AUT` (branche S1) | 53 | 37 | Presque tout est de l'assistance par LLM aux utilisateurs aveugles (E5). Le LLM comme moyen de test entre par `DYN3` et par S5. |
| S4 sans le bloc `EVA` | 102 | 81 | 33 notices de plus ; au titre, manuels HTML et textes de gestion sans rapport. |

## 3. La chaîne V3, en blocs

Grille PICOC inchangée : la population reste `WEB`, tous les autres blocs relèvent de
l'intervention.

| Facette | Bloc | Termes, reliés par OR |
|---|---|---|
| P, applications web | `WEB` (V2) | web, website, websites, "web page", "web pages", "web application", "web applications", "web apps", "web interface", "web interfaces", "web UI", "web-based" |
| I, accessibilité | `ACC` (V2) | accessibility, a11y, WCAG, "keyboard users", "keyboard navigation" |
| I, utilisateur visé | `USR` (V2) | keyboard, "screen reader", "screen readers", "assistive technology", "assistive technologies" |
| I, test automatisé et exploration | `AUT3` | les 11 termes de `AUT` (V2) : detect, detecting, detection, "automated testing", "automatically detect", crawler, crawling, exploration, "model-based", simulating, simulation ; **plus** "acceptance test", "acceptance tests", "acceptance testing", "automated verification", "automatic verification" |
| I, défaut nommé | `DEF` (V2) | "accessibility issues", "accessibility failures", "accessibility barriers", "accessibility testing", "accessibility evaluation", "accessibility problems", "accessibility violations" |
| I, exécution de l'application | `DYN3` | les 19 termes de `DYN` (V2) : crawler, crawling, crawl, exploration, "dynamic analysis", "dynamic content", "dynamic web", runtime, "single page", "single-page", "website states", "application states", "UI states", "user interaction", "user interactions", agent, agents, "model-based", "navigation model" ; **plus** "rich internet application", "rich internet applications", RIA, RIAs, Ajax, "WAI-ARIA", "acceptance test", "acceptance tests", "acceptance testing", LLM, LLMs, "language model", "language models" |
| I, application riche | `RIC` (neuf) | "rich internet application", "rich internet applications", RIA, RIAs, Ajax, "WAI-ARIA" |
| I, évaluer, tester, vérifier | `EVA` (neuf) | evaluate, evaluating, evaluation, test, tests, testing, validate, validating, validation, verify, verifying, verification |
| I, clavier et focus | `FOC` (neuf) | "keyboard accessibility", "focus order", "focus management", "focus indicator", "keyboard trap", "keyboard traps", "tab order", "keyboard operability" |
| I, modèle de langue | `LLM` (neuf) | LLM, LLMs, "language model", "language models" |

**Chaîne V3** :

```
   (ACC AND USR AND AUT3 AND WEB)        S1, élargie
OR (DEF AND DYN3 AND WEB)                S2, élargie
OR (ACC AND RIC AND EVA AND WEB)         S3, applications riches
OR (FOC AND EVA AND WEB)                 S4, clavier et focus
OR (WCAG AND LLM AND EVA AND WEB)        S5, test par modèle de langue
```

- **S3** vise les travaux sur les applications riches qui ne nomment ni l'utilisateur ni une des
  sept expressions de `DEF` (constat de l'audit A2 : « evaluate the accessibility », « WCAG
  conformance » n'entrent pas par S2). Aucune des cinq études n'en dépend : c'est une branche de
  précaution, la plus coûteuse (§5), à garder ou non en connaissance de cause (§6). L'idée de la V2
  est conservée : *accessibility* n'est jamais croisé avec un verbe large seul, il lui faut un bloc
  qui dise la technique ou l'époque.
- **S4** attrape les travaux sur le clavier qui écrivent *evaluate* ou *test* là où la V2 attend
  *detect*.
- **S5** est ancrée sur *WCAG* et non sur `ACC` : avec *accessibility*, le sondage de l'audit
  rendait 783 notices, dont l'accessibilité des modèles eux-mêmes.

**La V2 est un sous-ensemble de la V3, par construction.** `AUT3` et `DYN3` contiennent `AUT` et
`DYN` ; S3, S4 et S5 ne font qu'ajouter. Par distributivité, la V3 s'écrit aussi
**`V2 OR C1 OR C2 OR C3 OR C4 OR C5`**, où le complément est :

| | Complément | Blocs |
|---|---|---|
| C1 | ce que `AUT3` ajoute à S1 | `ACC AND USR AND AUT+ AND WEB`, avec `AUT+` = les 5 termes ajoutés à `AUT` |
| C2 | ce que `DYN3` ajoute à S2 | `DEF AND DYN+ AND WEB`, avec `DYN+` = les 13 termes ajoutés à `DYN` |
| C3 | S3 | `ACC AND RIC AND EVA AND WEB` |
| C4 | S4 | `FOC AND EVA AND WEB` |
| C5 | S5 | `WCAG AND LLM AND EVA AND WEB` |

C'est sous cette seconde forme que les requêtes sont écrites pour chaque base : la requête de la
V2 y figure mot pour mot (vérifié par inclusion de chaîne pour ACM et IEEE), suivie de
`OR (C1) OR … OR (C5)`. Le complément seul suffit à trouver ce qui est nouveau, puisque la V2 a
déjà été exécutée.

## 4. Traduction par base

Toutes les requêtes, avec leur URL, sont dans `chaine-v3.json` (engendré par
`python3 recherche/chaine-v3-mesure.py requetes`). Champs et fenêtre : ceux de la V2, titre,
résumé et mots-clés selon ce que la base permet, aucune borne basse d'années.

| Base | Entrées de `chaine-v3.json` | Contrainte | Ce qui est donné |
|---|---|---|---|
| ACM Digital Library | `V3`, `V3-complement`, `V3-C1` à `V3-C5` | `Title:`, `Abstract:`, `Keyword:` par bloc, comme la V2 (fonctions de `requetes.py`). L'URL de la V2 fait 4 687 caractères ; celle de la V3 entière 14 177, celle du complément 9 559 : **il n'est pas sûr que le site les accepte**. Les cinq branches séparées font moins de 2 400 caractères chacune. | Les sept requêtes ; en cas de refus, lancer C1 à C5 et réunir sur le DOI. |
| IEEE Xplore | `V3`, `V3-complement`, `V3-C1` à `V3-C5` | `"All Metadata":` terme à terme. La V2 compte 71 termes à ce décompte (un terme par mot ou expression entre guillemets ; la stratégie en annonce 102 selon un autre décompte) ; la V3 entière en compte 226, le complément 155, chaque branche 27 à 35. **Limite non vérifiée au-delà de la V2.** | Idem. |
| OpenAlex | `V2`, `V3`, `V3-complement` | `title_and_abstract.search`, racinisation, pas de mots-clés ; types article, conference-paper, book-chapter, review, preprint ; 1900-2026. Au-delà de 5 opérateurs booléens, une recherche par seconde sans clé ; budget de 0,10 $ par jour et par adresse IP, 0,001 $ la recherche. | Mesuré (§5). |
| Springer Nature | `V3-complement` | L'API gratuite cherche dans le texte intégral : on télécharge ce que rend la requête, puis on applique la chaîne en local au titre, au résumé et aux mots-clés (`springer.py`). Le cache de la V2 ne contient que ce que la V2 ramenait. | La requête du complément ; son total en texte intégral (§6). |
| ScienceDirect | 64 sous-requêtes `C1-…` à `C5-…` | Champ `tak`, **8 connecteurs booléens au plus**, racinisation partielle (constatée le 2026-11-16 : *detect* ne ramène pas *detection*). | Les 45 sous-requêtes de la V2 restent telles quelles ; 64 s'y ajoutent pour le complément, flexions écrites en clair, 4 à 8 connecteurs chacune. |

### OpenAlex

Filtre commun, `Q` étant la requête :

```
title_and_abstract.search:Q,publication_year:1900-2026,type:article|conference-paper|book-chapter|review|preprint
```

V2 (inchangée : reconstruite depuis les blocs de `requetes.py`, et identique caractère pour
caractère au champ `requete` de `export-openalex.json`, ce qui rend 389 comparable à 377) :

```
((accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") AND (keyboard OR "screen reader" OR "screen readers" OR "assistive technology" OR "assistive technologies") AND (detect OR detecting OR detection OR "automated testing" OR "automatically detect" OR crawler OR crawling OR exploration OR "model-based" OR simulating OR simulation) AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")) OR (("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations") AND (crawler OR crawling OR crawl OR exploration OR "dynamic analysis" OR "dynamic content" OR "dynamic web" OR runtime OR "single page" OR "single-page" OR "website states" OR "application states" OR "UI states" OR "user interaction" OR "user interactions" OR agent OR agents OR "model-based" OR "navigation model") AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based"))
```

Complément, branche par branche :

```
C1  (accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") AND (keyboard OR "screen reader" OR "screen readers" OR "assistive technology" OR "assistive technologies") AND ("acceptance test" OR "acceptance tests" OR "acceptance testing" OR "automated verification" OR "automatic verification") AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")

C2  ("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations") AND ("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA" OR "acceptance test" OR "acceptance tests" OR "acceptance testing" OR LLM OR LLMs OR "language model" OR "language models") AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")

C3  (accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") AND ("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA") AND (evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")

C4  ("keyboard accessibility" OR "focus order" OR "focus management" OR "focus indicator" OR "keyboard trap" OR "keyboard traps" OR "tab order" OR "keyboard operability") AND (evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")

C5  (WCAG) AND (LLM OR LLMs OR "language model" OR "language models") AND (evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")
```

V3 : `(branche S1 de la V2) OR (branche S2 de la V2) OR (C1) OR (C2) OR (C3) OR (C4) OR (C5)`, en
toutes lettres dans `chaine-v3.json` (entrée `V3`, base `openalex`).

### ACM Digital Library, complément seul

Paramètre `AllField` de la recherche, comme pour la V2 : ouvrir l'URL de l'entrée
`V3-complement` de `chaine-v3.json`. La requête :

```
((Title:(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") OR Abstract:(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") OR Keyword:(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation")) AND (Title:(keyboard OR "screen reader" OR "screen readers" OR "assistive technology" OR "assistive technologies") OR Abstract:(keyboard OR "screen reader" OR "screen readers" OR "assistive technology" OR "assistive technologies") OR Keyword:(keyboard OR "screen reader" OR "screen readers" OR "assistive technology" OR "assistive technologies")) AND (Title:("acceptance test" OR "acceptance tests" OR "acceptance testing" OR "automated verification" OR "automatic verification") OR Abstract:("acceptance test" OR "acceptance tests" OR "acceptance testing" OR "automated verification" OR "automatic verification") OR Keyword:("acceptance test" OR "acceptance tests" OR "acceptance testing" OR "automated verification" OR "automatic verification")) AND (Title:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Abstract:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Keyword:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based"))) OR ((Title:("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations") OR Abstract:("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations") OR Keyword:("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations")) AND (Title:("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA" OR "acceptance test" OR "acceptance tests" OR "acceptance testing" OR LLM OR LLMs OR "language model" OR "language models") OR Abstract:("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA" OR "acceptance test" OR "acceptance tests" OR "acceptance testing" OR LLM OR LLMs OR "language model" OR "language models") OR Keyword:("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA" OR "acceptance test" OR "acceptance tests" OR "acceptance testing" OR LLM OR LLMs OR "language model" OR "language models")) AND (Title:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Abstract:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Keyword:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based"))) OR ((Title:(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") OR Abstract:(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") OR Keyword:(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation")) AND (Title:("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA") OR Abstract:("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA") OR Keyword:("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA")) AND (Title:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) OR Abstract:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) OR Keyword:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification)) AND (Title:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Abstract:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Keyword:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based"))) OR ((Title:("keyboard accessibility" OR "focus order" OR "focus management" OR "focus indicator" OR "keyboard trap" OR "keyboard traps" OR "tab order" OR "keyboard operability") OR Abstract:("keyboard accessibility" OR "focus order" OR "focus management" OR "focus indicator" OR "keyboard trap" OR "keyboard traps" OR "tab order" OR "keyboard operability") OR Keyword:("keyboard accessibility" OR "focus order" OR "focus management" OR "focus indicator" OR "keyboard trap" OR "keyboard traps" OR "tab order" OR "keyboard operability")) AND (Title:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) OR Abstract:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) OR Keyword:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification)) AND (Title:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Abstract:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Keyword:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based"))) OR ((Title:(WCAG) OR Abstract:(WCAG) OR Keyword:(WCAG)) AND (Title:(LLM OR LLMs OR "language model" OR "language models") OR Abstract:(LLM OR LLMs OR "language model" OR "language models") OR Keyword:(LLM OR LLMs OR "language model" OR "language models")) AND (Title:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) OR Abstract:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) OR Keyword:(evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification)) AND (Title:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Abstract:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based") OR Keyword:(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")))
```

### IEEE Xplore, complément seul

Recherche par commande, ou URL de l'entrée `V3-complement` :

```
(("All Metadata":accessibility OR "All Metadata":a11y OR "All Metadata":WCAG OR "All Metadata":"keyboard users" OR "All Metadata":"keyboard navigation") AND ("All Metadata":keyboard OR "All Metadata":"screen reader" OR "All Metadata":"screen readers" OR "All Metadata":"assistive technology" OR "All Metadata":"assistive technologies") AND ("All Metadata":"acceptance test" OR "All Metadata":"acceptance tests" OR "All Metadata":"acceptance testing" OR "All Metadata":"automated verification" OR "All Metadata":"automatic verification") AND ("All Metadata":web OR "All Metadata":website OR "All Metadata":websites OR "All Metadata":"web page" OR "All Metadata":"web pages" OR "All Metadata":"web application" OR "All Metadata":"web applications" OR "All Metadata":"web apps" OR "All Metadata":"web interface" OR "All Metadata":"web interfaces" OR "All Metadata":"web UI" OR "All Metadata":"web-based")) OR (("All Metadata":"accessibility issues" OR "All Metadata":"accessibility failures" OR "All Metadata":"accessibility barriers" OR "All Metadata":"accessibility testing" OR "All Metadata":"accessibility evaluation" OR "All Metadata":"accessibility problems" OR "All Metadata":"accessibility violations") AND ("All Metadata":"rich internet application" OR "All Metadata":"rich internet applications" OR "All Metadata":RIA OR "All Metadata":RIAs OR "All Metadata":Ajax OR "All Metadata":"WAI-ARIA" OR "All Metadata":"acceptance test" OR "All Metadata":"acceptance tests" OR "All Metadata":"acceptance testing" OR "All Metadata":LLM OR "All Metadata":LLMs OR "All Metadata":"language model" OR "All Metadata":"language models") AND ("All Metadata":web OR "All Metadata":website OR "All Metadata":websites OR "All Metadata":"web page" OR "All Metadata":"web pages" OR "All Metadata":"web application" OR "All Metadata":"web applications" OR "All Metadata":"web apps" OR "All Metadata":"web interface" OR "All Metadata":"web interfaces" OR "All Metadata":"web UI" OR "All Metadata":"web-based")) OR (("All Metadata":accessibility OR "All Metadata":a11y OR "All Metadata":WCAG OR "All Metadata":"keyboard users" OR "All Metadata":"keyboard navigation") AND ("All Metadata":"rich internet application" OR "All Metadata":"rich internet applications" OR "All Metadata":RIA OR "All Metadata":RIAs OR "All Metadata":Ajax OR "All Metadata":"WAI-ARIA") AND ("All Metadata":evaluate OR "All Metadata":evaluating OR "All Metadata":evaluation OR "All Metadata":test OR "All Metadata":tests OR "All Metadata":testing OR "All Metadata":validate OR "All Metadata":validating OR "All Metadata":validation OR "All Metadata":verify OR "All Metadata":verifying OR "All Metadata":verification) AND ("All Metadata":web OR "All Metadata":website OR "All Metadata":websites OR "All Metadata":"web page" OR "All Metadata":"web pages" OR "All Metadata":"web application" OR "All Metadata":"web applications" OR "All Metadata":"web apps" OR "All Metadata":"web interface" OR "All Metadata":"web interfaces" OR "All Metadata":"web UI" OR "All Metadata":"web-based")) OR (("All Metadata":"keyboard accessibility" OR "All Metadata":"focus order" OR "All Metadata":"focus management" OR "All Metadata":"focus indicator" OR "All Metadata":"keyboard trap" OR "All Metadata":"keyboard traps" OR "All Metadata":"tab order" OR "All Metadata":"keyboard operability") AND ("All Metadata":evaluate OR "All Metadata":evaluating OR "All Metadata":evaluation OR "All Metadata":test OR "All Metadata":tests OR "All Metadata":testing OR "All Metadata":validate OR "All Metadata":validating OR "All Metadata":validation OR "All Metadata":verify OR "All Metadata":verifying OR "All Metadata":verification) AND ("All Metadata":web OR "All Metadata":website OR "All Metadata":websites OR "All Metadata":"web page" OR "All Metadata":"web pages" OR "All Metadata":"web application" OR "All Metadata":"web applications" OR "All Metadata":"web apps" OR "All Metadata":"web interface" OR "All Metadata":"web interfaces" OR "All Metadata":"web UI" OR "All Metadata":"web-based")) OR (("All Metadata":WCAG) AND ("All Metadata":LLM OR "All Metadata":LLMs OR "All Metadata":"language model" OR "All Metadata":"language models") AND ("All Metadata":evaluate OR "All Metadata":evaluating OR "All Metadata":evaluation OR "All Metadata":test OR "All Metadata":tests OR "All Metadata":testing OR "All Metadata":validate OR "All Metadata":validating OR "All Metadata":validation OR "All Metadata":verify OR "All Metadata":verifying OR "All Metadata":verification) AND ("All Metadata":web OR "All Metadata":website OR "All Metadata":websites OR "All Metadata":"web page" OR "All Metadata":"web pages" OR "All Metadata":"web application" OR "All Metadata":"web applications" OR "All Metadata":"web apps" OR "All Metadata":"web interface" OR "All Metadata":"web interfaces" OR "All Metadata":"web UI" OR "All Metadata":"web-based"))
```

### Springer Nature, complément seul

Paramètre `q` de l'API Meta (`https://api.springernature.com/meta/v2/json`, `p=25`), sur le
texte intégral, avant filtre local :

```
((accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") AND (keyboard OR "screen reader" OR "screen readers" OR "assistive technology" OR "assistive technologies") AND ("acceptance test" OR "acceptance tests" OR "acceptance testing" OR "automated verification" OR "automatic verification") AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")) OR (("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations") AND ("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA" OR "acceptance test" OR "acceptance tests" OR "acceptance testing" OR LLM OR LLMs OR "language model" OR "language models") AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")) OR ((accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation") AND ("rich internet application" OR "rich internet applications" OR RIA OR RIAs OR Ajax OR "WAI-ARIA") AND (evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")) OR (("keyboard accessibility" OR "focus order" OR "focus management" OR "focus indicator" OR "keyboard trap" OR "keyboard traps" OR "tab order" OR "keyboard operability") AND (evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")) OR ((WCAG) AND (LLM OR LLMs OR "language model" OR "language models") AND (evaluate OR evaluating OR evaluation OR test OR tests OR testing OR validate OR validating OR validation OR verify OR verifying OR verification) AND (web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based"))
```

### ScienceDirect, 64 sous-requêtes du complément

Champ `tak` (titre, résumé, mots-clés). Réduction reprise de la V2 : `web OR website` pour le
bloc `WEB`, `keyboard`, `"screen reader"`, `"assistive technology"` pour `USR`, leurs pluriels
dans les sous-requêtes `C1u`, et « keyboard users », « keyboard navigation » en sous-requêtes
propres (`C1k`, `C3k`). Tous les termes neufs sont écrits avec leurs flexions. Le nombre en
deuxième colonne est celui des connecteurs booléens.

```
C1-1   8  (accessibility OR a11y OR WCAG) AND (keyboard OR "screen reader" OR "assistive technology") AND "acceptance test" AND (web OR website)
C1-2   8  (accessibility OR a11y OR WCAG) AND (keyboard OR "screen reader" OR "assistive technology") AND "acceptance tests" AND (web OR website)
C1-3   8  (accessibility OR a11y OR WCAG) AND (keyboard OR "screen reader" OR "assistive technology") AND "acceptance testing" AND (web OR website)
C1-4   8  (accessibility OR a11y OR WCAG) AND (keyboard OR "screen reader" OR "assistive technology") AND "automated verification" AND (web OR website)
C1-5   8  (accessibility OR a11y OR WCAG) AND (keyboard OR "screen reader" OR "assistive technology") AND "automatic verification" AND (web OR website)
C1u-1  8  (accessibility OR a11y OR WCAG) AND ("screen readers" OR "assistive technologies") AND ("acceptance test" OR "acceptance tests") AND (web OR website)
C1u-2  8  (accessibility OR a11y OR WCAG) AND ("screen readers" OR "assistive technologies") AND ("acceptance testing" OR "automated verification") AND (web OR website)
C1u-3  7  (accessibility OR a11y OR WCAG) AND ("screen readers" OR "assistive technologies") AND "automatic verification" AND (web OR website)
C1k-1  7  ("keyboard users" OR "keyboard navigation") AND ("acceptance test" OR "acceptance tests" OR "acceptance testing" OR "automated verification") AND (web OR website)
C1k-2  4  ("keyboard users" OR "keyboard navigation") AND "automatic verification" AND (web OR website)
C2-1   8  ("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing") AND ("rich internet application" OR "rich internet applications" OR RIA) AND (web OR website)
C2-2   8  ("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing") AND (RIAs OR Ajax OR "WAI-ARIA") AND (web OR website)
C2-3   8  ("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing") AND ("acceptance test" OR "acceptance tests" OR "acceptance testing") AND (web OR website)
C2-4   8  ("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing") AND (LLM OR LLMs OR "language model") AND (web OR website)
C2-5   6  ("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing") AND "language models" AND (web OR website)
C2-6   7  ("accessibility evaluation" OR "accessibility problems" OR "accessibility violations") AND ("rich internet application" OR "rich internet applications" OR RIA) AND (web OR website)
C2-7   7  ("accessibility evaluation" OR "accessibility problems" OR "accessibility violations") AND (RIAs OR Ajax OR "WAI-ARIA") AND (web OR website)
C2-8   7  ("accessibility evaluation" OR "accessibility problems" OR "accessibility violations") AND ("acceptance test" OR "acceptance tests" OR "acceptance testing") AND (web OR website)
C2-9   7  ("accessibility evaluation" OR "accessibility problems" OR "accessibility violations") AND (LLM OR LLMs OR "language model") AND (web OR website)
C2-10  5  ("accessibility evaluation" OR "accessibility problems" OR "accessibility violations") AND "language models" AND (web OR website)
C3-1   8  (accessibility OR a11y OR WCAG) AND ("rich internet application" OR "rich internet applications") AND (evaluate OR evaluating) AND (web OR website)
C3-2   8  (accessibility OR a11y OR WCAG) AND ("rich internet application" OR "rich internet applications") AND (evaluation OR test) AND (web OR website)
C3-3   8  (accessibility OR a11y OR WCAG) AND ("rich internet application" OR "rich internet applications") AND (tests OR testing) AND (web OR website)
C3-4   8  (accessibility OR a11y OR WCAG) AND ("rich internet application" OR "rich internet applications") AND (validate OR validating) AND (web OR website)
C3-5   8  (accessibility OR a11y OR WCAG) AND ("rich internet application" OR "rich internet applications") AND (validation OR verify) AND (web OR website)
C3-6   8  (accessibility OR a11y OR WCAG) AND ("rich internet application" OR "rich internet applications") AND (verifying OR verification) AND (web OR website)
C3-7   8  (accessibility OR a11y OR WCAG) AND (RIA OR RIAs) AND (evaluate OR evaluating) AND (web OR website)
C3-8   8  (accessibility OR a11y OR WCAG) AND (RIA OR RIAs) AND (evaluation OR test) AND (web OR website)
C3-9   8  (accessibility OR a11y OR WCAG) AND (RIA OR RIAs) AND (tests OR testing) AND (web OR website)
C3-10  8  (accessibility OR a11y OR WCAG) AND (RIA OR RIAs) AND (validate OR validating) AND (web OR website)
C3-11  8  (accessibility OR a11y OR WCAG) AND (RIA OR RIAs) AND (validation OR verify) AND (web OR website)
C3-12  8  (accessibility OR a11y OR WCAG) AND (RIA OR RIAs) AND (verifying OR verification) AND (web OR website)
C3-13  8  (accessibility OR a11y OR WCAG) AND (Ajax OR "WAI-ARIA") AND (evaluate OR evaluating) AND (web OR website)
C3-14  8  (accessibility OR a11y OR WCAG) AND (Ajax OR "WAI-ARIA") AND (evaluation OR test) AND (web OR website)
C3-15  8  (accessibility OR a11y OR WCAG) AND (Ajax OR "WAI-ARIA") AND (tests OR testing) AND (web OR website)
C3-16  8  (accessibility OR a11y OR WCAG) AND (Ajax OR "WAI-ARIA") AND (validate OR validating) AND (web OR website)
C3-17  8  (accessibility OR a11y OR WCAG) AND (Ajax OR "WAI-ARIA") AND (validation OR verify) AND (web OR website)
C3-18  8  (accessibility OR a11y OR WCAG) AND (Ajax OR "WAI-ARIA") AND (verifying OR verification) AND (web OR website)
C3k-1  8  ("keyboard users" OR "keyboard navigation") AND ("rich internet application" OR "rich internet applications") AND (evaluate OR evaluating OR evaluation) AND (web OR website)
C3k-2  8  ("keyboard users" OR "keyboard navigation") AND ("rich internet application" OR "rich internet applications") AND (test OR tests OR testing) AND (web OR website)
C3k-3  8  ("keyboard users" OR "keyboard navigation") AND ("rich internet application" OR "rich internet applications") AND (validate OR validating OR validation) AND (web OR website)
C3k-4  8  ("keyboard users" OR "keyboard navigation") AND ("rich internet application" OR "rich internet applications") AND (verify OR verifying OR verification) AND (web OR website)
C3k-5  8  ("keyboard users" OR "keyboard navigation") AND (RIA OR RIAs) AND (evaluate OR evaluating OR evaluation) AND (web OR website)
C3k-6  8  ("keyboard users" OR "keyboard navigation") AND (RIA OR RIAs) AND (test OR tests OR testing) AND (web OR website)
C3k-7  8  ("keyboard users" OR "keyboard navigation") AND (RIA OR RIAs) AND (validate OR validating OR validation) AND (web OR website)
C3k-8  8  ("keyboard users" OR "keyboard navigation") AND (RIA OR RIAs) AND (verify OR verifying OR verification) AND (web OR website)
C3k-9  8  ("keyboard users" OR "keyboard navigation") AND (Ajax OR "WAI-ARIA") AND (evaluate OR evaluating OR evaluation) AND (web OR website)
C3k-10 8  ("keyboard users" OR "keyboard navigation") AND (Ajax OR "WAI-ARIA") AND (test OR tests OR testing) AND (web OR website)
C3k-11 8  ("keyboard users" OR "keyboard navigation") AND (Ajax OR "WAI-ARIA") AND (validate OR validating OR validation) AND (web OR website)
C3k-12 8  ("keyboard users" OR "keyboard navigation") AND (Ajax OR "WAI-ARIA") AND (verify OR verifying OR verification) AND (web OR website)
C4-1   8  ("keyboard accessibility" OR "focus order" OR "focus management" OR "focus indicator") AND (evaluate OR evaluating OR evaluation) AND (web OR website)
C4-2   8  ("keyboard accessibility" OR "focus order" OR "focus management" OR "focus indicator") AND (test OR tests OR testing) AND (web OR website)
C4-3   8  ("keyboard accessibility" OR "focus order" OR "focus management" OR "focus indicator") AND (validate OR validating OR validation) AND (web OR website)
C4-4   8  ("keyboard accessibility" OR "focus order" OR "focus management" OR "focus indicator") AND (verify OR verifying OR verification) AND (web OR website)
C4-5   8  ("keyboard trap" OR "keyboard traps" OR "tab order" OR "keyboard operability") AND (evaluate OR evaluating OR evaluation) AND (web OR website)
C4-6   8  ("keyboard trap" OR "keyboard traps" OR "tab order" OR "keyboard operability") AND (test OR tests OR testing) AND (web OR website)
C4-7   8  ("keyboard trap" OR "keyboard traps" OR "tab order" OR "keyboard operability") AND (validate OR validating OR validation) AND (web OR website)
C4-8   8  ("keyboard trap" OR "keyboard traps" OR "tab order" OR "keyboard operability") AND (verify OR verifying OR verification) AND (web OR website)
C5-1   8  WCAG AND (LLM OR LLMs) AND (evaluate OR evaluating OR evaluation OR test) AND (web OR website)
C5-2   8  WCAG AND (LLM OR LLMs) AND (tests OR testing OR validate OR validating) AND (web OR website)
C5-3   8  WCAG AND (LLM OR LLMs) AND (validation OR verify OR verifying OR verification) AND (web OR website)
C5-4   8  WCAG AND ("language model" OR "language models") AND (evaluate OR evaluating OR evaluation OR test) AND (web OR website)
C5-5   8  WCAG AND ("language model" OR "language models") AND (tests OR testing OR validate OR validating) AND (web OR website)
C5-6   8  WCAG AND ("language model" OR "language models") AND (validation OR verify OR verifying OR verification) AND (web OR website)
```

## 5. Mesure sur OpenAlex (2026-11-23)

API publique `https://api.openalex.org/works`, sans clé, User-Agent `sms-mesure/0.1`, aucune
donnée personnelle transmise. Appels du 2026-11-23, de 15 h 36 à 15 h 43 UTC. Chaque branche est
comptée puis exportée à part (200 notices par page), les unions et les différences sont faites en
local sur les identifiants OpenAlex ; la requête V3 entière a été soumise une fois pour contrôle.
Réponses gardées dans `~/.cache/chaine-v3-mesure/` (hors du dépôt), bilan dans
`chaine-v3-mesure.json`. Commande : `python3 recherche/chaine-v3-mesure.py bilan`.

### Comptes bruts

| | Notices |
|---|---|
| V2 le 2026-11-08 (`export-openalex.json`) | 377 |
| V2 le 2026-11-23, union des exports des deux branches (S1 243, S2 166) | **389** |
| V2 le 2026-11-23, compte de l'API pour la requête entière | 389 |
| V3, union des exports | **655** |
| V3, compte de l'API pour la requête entière | 655 |
| **Nouvelles notices (V3 moins V2, par identifiant)** | **266** |
| dont jamais passées au tri (ni DOI ni titre dans le corpus ou les deux itérations du *snowballing*) | **208** |
| V2 du 2026-11-23 jamais passées au tri : parues ou indexées depuis le 2026-11-08 | 23 |

Les 58 nouvelles notices déjà connues sont passées au tri par une autre base, par le
*snowballing* ou par les compléments. Les 23 notices de la V2 parues depuis le
2026-11-08 ne relèvent pas de la V3 : c'est une mise à jour de la recherche, à décider à part.

Par branche du complément :

| Branche | Notices | Hors V2 | Hors V2, jamais triées | Dont cette branche est seule à ramener (parmi les 208) |
|---|---|---|---|---|
| C1, `ACC AND USR AND AUT+ AND WEB` | 6 | 6 | 2 | 1 |
| C2, `DEF AND DYN+ AND WEB` | 122 | 90 | 62 | 30 |
| C3, `ACC AND RIC AND EVA AND WEB` | 141 | 127 | 99 | 78 |
| C4, `FOC AND EVA AND WEB` | 67 | 56 | 49 | 48 |
| C5, `WCAG AND LLM AND EVA AND WEB` | 53 | 42 | 30 | 17 |

**Les deux branches élargies suffisent aux cinq études.** Réduite à S1 et S2 élargies (V2, C1 et
C2), la V3 rend 484 notices, soit 95 de plus que la V2, dont **64 jamais triées**, et retrouve
déjà les 5 études du *snowballing*. S3, S4 et S5 ajoutent les 144 autres : en partant de ce
noyau, S3 seule porte le total à 143, S4 seule à 113, S5 seule à 81.

Les 208 à trier, par type : 121 articles de revue, 60 de conférence, 15 préprints, 8 chapitres,
4 revues de littérature. Par période : 28 avant 2010, **53 de 2010 à 2016**, 25 de 2017 à 2023,
102 de 2024 à 2026. La V2 ne rendait que 1 à 13 notices par an jusqu'en 2022 : le pan
2010-2016 est bien celui que la V3 ouvre.

### Les 5 études du snowballing

| Étude | V2 | V3 | Branches |
|---|---|---|---|
| S0065 (W2057227043) | non | **oui** | C2, C3 |
| S0069 (W2067673667) | non | **oui** | C2, C3 |
| S0096 (W2213421584) | non | **oui** | C1, C3, C4 |
| S0099 (W2202843401) | non | **oui** | C1, C2 |
| S0154 (W2979404187) | non | **oui** | C1 |
| S0070 (W2061322303), version conférence de S0096 | non | oui | C1, C3, C4 |

**5 sur 5.** Pour S0069, S0096 et S0099, l'API ne rend pas de résumé
(`abstract_inverted_index` vide, vérifié le 2026-11-23), mais la recherche les trouve sur des mots
que leur titre ne contient pas (*web* pour S0069, *accessibility* pour S0096 et S0099) : l'index
de recherche d'OpenAlex garde des résumés que l'API ne redistribue pas (constaté sur ces trois
notices). `strategie-de-recherche.md` (§7) écrit que, sans résumé, « seul le titre est cherché » :
c'est à nuancer. Le filtre local de la V3,
appliqué aux résumés lus chez l'éditeur, les retient aussi (§6, Springer).

### Les 13 témoins de réglage

**12 sur 13, comme la V2** : chiou2021fse, chiou2023chi, chiou2023icse, chiou2024icse, he2026fse,
jain2025ase, yepesparra2025ase, rosamartins2024w4a, bhagat2026w4a, fliti2026arxiv, winn2026icst et
chaniotaki2026icsme sont retrouvés par la V2 et donc par la V3. Le poster ICSE 2018
(ramachandra2018icse) reste manqué : son résumé ne nomme ni utilisateur, ni défaut, ni application
riche, ni clavier. Aucun terme n'a été ajouté pour lui (poster de deux pages, exclu par E7).

### Ce que ces chiffres ne mesurent pas

Les 5 études du *snowballing* ont servi à écrire la V3 : elles deviennent des **témoins de
réglage**, et les retrouver ne mesure pas plus la sensibilité que les 13 premiers. Le seul
contrôle un peu indépendant est celui des titres que l'audit A2 avait signalés sur le titre seul.
Sur les 13, la V2 en retrouvait 0 et la V3 en retrouve 11. Mais deux sont S0069 et S0070, et la
branche S5 a été ajoutée après avoir constaté que C2 ne ramenait qu'un des six titres LLM. Il
reste **cinq titres qui n'ont servi à rien régler, dont la V3 retrouve quatre** :

| Titre signalé par l'audit A2 | V3 |
|---|---|
| *Fona: Quantitative Metric to Measure Focus Navigation on Rich Internet Applications* (TWEB 2015) | oui, C3 |
| *Evaluating Web accessibility at different processing phases* (2012) | oui, C2 et C3 |
| *Keyboard navigation mechanisms in tab widgets: an investigation on ARIA's conformance* (SAC 2014) | oui, C3 et C4 |
| *Accessibility and Usability Evaluation of Rich Internet Applications* (WebMedia 2016) | oui, C2 et C3 |
| *Automated Accessibility Evaluation Software for Authenticated Environments* (2014) | **non** |
| Six titres LLM de 2026 (réglage de S5, pas un contrôle) | 5 sur 6 ; manque *LLM Based Web Accessibility Repair: An Empirical Study of Detection, Remediation, and Cost* |

Les deux titres manqués n'ont pas été cherchés un par un dans OpenAlex : on ne sait pas s'ils y
sont absents ou si la chaîne les manque. Le premier relève de l'évaluation automatique sans
utilisateur ni exécution nommés, que la V3 laisse dehors à dessein (593 notices).

## 6. Volume à trier en plus, par base

Seul OpenAlex est mesuré. Pour les autres bases, l'estimation applique le rapport observé sur
OpenAlex (266 nouvelles notices pour 389, soit **+68 %**) au volume de la V2 : c'est un ordre de
grandeur, pas un compte.

| Base | V2 | En plus avec la V3 | Nature du chiffre | Reste à faire |
|---|---|---|---|---|
| OpenAlex | 389 (377 le 2026-11-08) | **266, dont 208 jamais triées** | mesuré | verser les 208 au tri (`chaine-v3-mesure.json`, clé `a_trier`) |
| ACM Digital Library | 265 | environ 180 (150 à 250) | extrapolé ; ACM publie W4A, où vit le vocabulaire RIA, et cherche aussi les mots-clés : plutôt le haut de la fourchette | compter et exporter dans le navigateur |
| IEEE Xplore | 165 | environ 110 (80 à 150) | extrapolé ; « All Metadata » est plus large | idem |
| ScienceDirect | 30 | environ 20 | extrapolé ; S0069 doit s'y trouver (*Advances in Engineering Software*) | 64 sous-requêtes dans le navigateur |
| Springer Nature | 57 retenues sur 12 959 | **au moins 29, dont 20 jamais triées** (mesuré sur le cache de la V2) ; **4 967** notices à télécharger pour le complément | borne basse mesurée ; total en texte intégral lu sur l'API le 2026-11-23 (un appel) | 199 appels de 25 notices, sous le quota de 500 par jour, puis filtre local |

**Springer, borne basse** (`python3 recherche/chaine-v3-mesure.py springer`, rien n'est écrit) :
le filtre V3 appliqué aux 12 959 notices du cache en retient 86, contre 57 pour la V2, soit 29 de
plus, dont S0096 et S0099, et 20 jamais triées. Une notice que seul le complément ramène sur le
texte intégral n'est pas dans ce cache : d'où le téléchargement.

**Total attendu, V3 complète** : de l'ordre de **560 notices brutes** (208 + 180 + 110 + 20 + une
quarantaine pour Springer), soit **450 à 500 études distinctes** si le taux de doublons est celui de la V2
(882 notices pour 723 études). À la passe titre de la V2, 64 % des études étaient exclues
(457 sur 718) ; le même taux laisserait environ 170 résumés à lire. C'est triable par deux
relecteurs en quelques jours.

**Total attendu, noyau seul** (S1 et S2 élargies) : sur OpenAlex, 95 notices de plus pour 389, soit
+24 %, dont 64 jamais triées. Le même rapport donne environ 65 notices sur ACM, 40 sur IEEE, 7 sur
ScienceDirect, et pour Springer au moins les 11 que le filtre local retient par C1 ou C2 : de l'ordre
de **190 notices brutes**, 150 à 170 études distinctes.

**Trois périmètres possibles**, chaque branche neuve se retirant sans toucher aux autres
(comptes OpenAlex, notices jamais triées) :

| Périmètre | À trier sur OpenAlex | Études du *snowballing* | Titres de contrôle (sur 5) |
|---|---|---|---|
| Noyau : S1 et S2 élargies | 64 | 5 sur 5 | 2 |
| Noyau et S3 | 143 | 5 sur 5 | 4 |
| **V3 complète : noyau, S3, S4, S5** | **208** | 5 sur 5 | 4 |

Le noyau répond à ce que le *snowballing* a montré, pour un tiers du volume. S3 est ce qui ouvre
vraiment le pan 2010-2016 (*Fona* et l'étude sur les onglets ARIA n'entrent que par elle) ; S4 et
S5 répondent aux deux autres sondages de l'audit et ne changent rien aux 18 témoins. Recommandation :
la V3 complète si les comptes ACM et IEEE confirment l'ordre de grandeur, sinon le noyau et S3.

### Marche à suivre

1. **ACM et IEEE** : extraire de `chaine-v3.json` les entrées `acm` et `ieee` (les autres bases
   feraient échouer `compter.js`, qui ne connaît que ces deux-là), puis les compter comme la V2,
   verrou du Chrome pris :
   `jq '[.[] | select(.base=="acm" or .base=="ieee")]' recherche/chaine-v3.json > /tmp/v3-acm-ieee.json`
   puis `node recherche/compter.js /tmp/v3-acm-ieee.json > recherche/chaine-v3-resultats.json`.
   Si `V3` et `V3-complement` sont refusées (longueur de l'URL sur ACM, nombre de termes sur IEEE),
   les cinq branches `V3-C1` à `V3-C5` suffisent : leur union est le complément.
2. **Exports** : `exporter.js` est écrit pour la V2 ; il faut lui passer les requêtes du
   complément dans une copie, sans toucher à l'original, et écrire dans des fichiers neufs
   (`export-acm-v3.json`, `export-ieee-v3.json`).
3. **ScienceDirect** : `sciencedirect.js` porte ses sous-requêtes en dur. Les 64 de la V3 sont dans
   `chaine-v3.json` (base `sciencedirect`) ; une copie du script doit les lire de là. Pauses de 18 s,
   comme le 2026-11-16 : une vingtaine de minutes.
4. **Springer** : télécharger le complément dans un cache à part (ne pas relancer
   `springer.py telecharger`, qui reprendrait la requête de la V2, ni `springer.py filtrer`, qui
   réécrirait `springer-retenus.tsv`), puis appliquer le filtre V3 aux deux caches.
5. **OpenAlex** : les 208 notices sont prêtes. Le budget sans clé (une centaine de recherches par
   jour et par adresse IP) a suffi : 50 recherches environ pour toute la mesure.
6. **Dédoublonner** contre `corpus-brut.tsv` et `tri/snowball-candidats.tsv`, numéroter un lot 3,
   puis les trois passes à deux relecteurs, comme pour les lots 1 et 2.

## 7. Limites à dire dans le rapport final

- La V3 est réglée sur 18 témoins au lieu de 13 ; ce n'est toujours pas une mesure de
  sensibilité. Le seul chiffre non circulaire est mince : 4 titres retrouvés sur 5, et ces
  titres avaient été choisis par l'audit pour leur vocabulaire RIA.
- `FOC` porte six expressions tirées du sondage de l'audit et d'aucune étude lue, et S4 est la
  branche la plus bruitée sur OpenAlex : sa recherche d'expressions, racinisée, ramène des textes de
  gestion ou des manuels pour « focus management » et « tab order ». ACM et IEEE cherchent
  l'expression exacte.
- S5 est ancrée sur *WCAG* : un test par LLM qui parle d'accessibilité sans citer WCAG ni un
  défaut de `DEF` reste dehors.
- La communauté du test d'interface qui traite l'accessibilité comme un oracle parmi d'autres
  sans la nommer reste hors d'atteinte, comme le disait l'audit.
- OpenAlex cherche dans des résumés qu'il ne redistribue pas (constaté sur trois notices) : un filtre local sur ses exports ne
  reproduirait pas ses résultats.
- L'évaluation automatique d'accessibilité au sens large (593 notices pour `DEF` avec *automated*)
  est laissée de côté : elle est surtout statique, et les critères E2 et E4 l'écarteraient.
