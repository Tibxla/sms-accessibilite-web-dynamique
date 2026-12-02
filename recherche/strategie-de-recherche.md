# Stratégie de recherche : chaîne, bases et comptages

Matière du §3.3 du mémoire et de son annexe A (requêtes exactes, par base, avec date et volume
brut), et de la première note du rapport à date de R&D 1 (2026-11-23). Mesures du **2026-11-08**,
nuit du 7 au 8. Scripts et sorties brutes dans ce dossier : `requetes.py` (traduction de la
chaîne pour ACM et IEEE), `compter.js` (lecture des comptages dans le navigateur),
`openalex.py` et `chaines.sh` (OpenAlex), `sciencedirect.js` (ScienceDirect).

## 1. De la grille PICOC aux blocs de mots-clés

Petersen 2015 (§5.1.2) ne retient que P et I pour une cartographie : comparaison, résultats et
contexte restreindraient la recherche. La chaîne combine donc :

| Facette | Bloc | Termes |
|---|---|---|
| P, applications web | `WEB` | web, website, websites, "web page(s)", "web application(s)", "web apps", "web interface(s)", "web UI", "web-based" |
| I, accessibilité | `ACC` | accessibility, a11y, WCAG, "keyboard users", "keyboard navigation" |
| I, utilisateur visé | `USR` | keyboard, "screen reader(s)", "assistive technology", "assistive technologies" |
| I, test automatisé et exploration | `AUT` | detect, detecting, detection, "automated testing", "automatically detect", crawler, crawling, exploration, "model-based", simulating, simulation |
| I, défaut d'accessibilité nommé | `DEF` | "accessibility issues", "accessibility failures", "accessibility barriers", "accessibility testing", "accessibility evaluation", "accessibility problems", "accessibility violations" |
| I, exécution de l'application | `DYN` | crawler, crawling, crawl, exploration, "dynamic analysis", "dynamic content", "dynamic web", runtime, "single page", "single-page", "website states", "application states", "UI states", "user interaction(s)", agent, agents, "model-based", "navigation model" |

**Chaîne retenue (V2)** : `(ACC AND USR AND AUT AND WEB) OR (DEF AND DYN AND WEB)`.

- La première branche attrape les travaux qui nomment **l'utilisateur** (clavier, lecteur
  d'écran) ; la seconde, ceux qui nomment **le défaut** et une **exécution** de l'application
  (exploration, états, interaction). C'est la leçon du 2026-09-16 : « accessibility » croisé
  avec un mécanisme seul (*model*, *graph*, *exploration*) ramène tout ce qui est accessible au
  sens d'atteignable.
- `ACC` contient « keyboard users » et « keyboard navigation » parce que le résumé de Chaniotaki
  *et al.* 2026 (ICSME) ne contient pas le mot *accessibility*.
- **Pas de `NOT mobile`** : un article web et mobile doit pouvoir entrer, le mobile seul
  s'exclut au tri par un critère numéroté.
- **Retiré en cours de route** : *visual impairments* et *visually impaired* (bloc `USR`,
  variante V1). Ils ramenaient des études d'interaction avec des utilisateurs aveugles, sans
  test ; leur retrait ôte 20 % des résultats sur ACM et IEEE sans perdre un seul témoin
  (§4).

## 2. Champs et fenêtre

- **Titre, résumé et mots-clés**, jamais le résumé seul : *Lost in Navigation* (ICST 2026)
  n'a *accessibility* que dans son titre et échappait aux requêtes du 2026-09-16.
- **Aucune borne basse d'années**, borne haute à la date de la recherche. Le courant est jeune
  et la carte doit montrer d'où il vient (Mesbah *et al.* 2012 est un antécédent du plan) ;
  le coût est faible : avant 2010, OpenAlex ne rend que **50** notices, aucune parmi les témoins.

## 3. Les bases, et comment chacune est interrogée

| Base | Accès | Champ | Syntaxe |
|---|---|---|---|
| ACM Digital Library | public, par le navigateur (le serveur est refusé par Cloudflare, 403) | `Title:`, `Abstract:`, `Keyword:` par bloc (champ `Keyword:` vérifié : `Keyword:(accessibility)` rend 5 271, contre 7 837 en titre et 76 164 en résumé, et 0 pour un mot inventé) | `requetes.py`, chaîne complète en une requête |
| IEEE Xplore | public, par le navigateur | « All Metadata » : titre, résumé, mots-clés, mais aussi auteurs, affiliations et titre de la publication | idem ; IEEE accepte la chaîne entière (102 termes) |
| OpenAlex, à la place de Scopus | API ouverte, sans clé (limite de débit : pauses de 30 s) | `title_and_abstract.search` : titre et résumé, avec racinisation ; pas de champ mots-clés | `openalex.py` ; types gardés : article, conference-paper, book-chapter, review, preprint |
| ScienceDirect | public, par le navigateur | `tak` : titre, résumé, mots-clés de l'auteur | **8 connecteurs booléens au plus par champ** : chaîne découpée en sous-requêtes engendrées à partir des blocs de V2 (`sciencedirect.js --lister`), union sur l'identifiant PII ; trois passes (9 sous-requêtes écrites à la main le 2026-11-08, 19 engendrées et 17 pour les flexions le 2026-11-16) |
| Springer Nature | API Meta, clé gratuite (`SPRINGER_API_KEY` dans `.env`) | la recherche gratuite porte aussi sur le **texte intégral** ; `title:`, `subject:` et les pages de plus de 25 notices sont payants | `springer.py` : tout ce que la chaîne renvoie sur le texte intégral est téléchargé (12 959 notices), puis la chaîne est appliquée localement au titre, au résumé et aux mots-clés |

Requêtes exactes, telles que soumises : `chaine-v2.json` (ACM et IEEE), `chaines.sh` (OpenAlex),
`sciencedirect.js` (ScienceDirect).

## 4. Témoins et rappel

Treize témoins web (`bibliographie.tsv`, catégorie « témoin », plus Chaniotaki *et al.* 2026
sans DOI). La présence de chacun dans une base se vérifie par son titre (`Title:` sur ACM,
`"Document Title":` sur IEEE, identifiant OpenAlex) : c'est le dénominateur du rappel.

| Témoin | ACM | IEEE | OpenAlex |
|---|---|---|---|
| chiou2021fse (FSE 2021) | oui | – | oui |
| chiou2023chi (BAGEL, CHI 2023) | oui | – | oui |
| chiou2023icse (ICSE 2023) | oui | oui | oui |
| chiou2024icse (reflow, ICSE 2024) | oui | oui | oui |
| he2026fse (ReFLAIR, FSE 2026) | oui | – | oui |
| jain2025ase (ASE 2025) | – | oui | oui |
| yepesparra2025ase (ASE 2025) | – | oui | oui |
| rosamartins2024w4a (QualState, W4A 2024) | oui | – | oui, mais avec le résumé en portugais d'une thèse |
| bhagat2026w4a (SATYA, W4A 2026) | oui | – | oui |
| ramachandra2018icse (poster ICSE 2018) | oui (trouvé par son DOI : le titre ACM contient des balises `<u>`, qui empêchent la recherche par titre) | oui | oui |
| fliti2026arxiv (Flow-A11y, arXiv) | – | – | oui |
| winn2026icst (ICST 2026) | – | oui | oui |
| chaniotaki2026icsme (ICSME 2026) | – | oui | oui |
| **Indexés** | **8** | **7** | **13** |
| **Retrouvés par la chaîne V2** | **7/8** (manque le poster ICSE 2018) | **7/7** | **12/13** (manque le poster ICSE 2018) |

Le poster ICSE 2018 est retrouvé par IEEE (« All Metadata » est plus large) ; sur ACM et OpenAlex, son résumé ne nomme ni le clavier ni
le lecteur d'écran (outil à commande vocale) ni un défaut. Un poster de deux pages tombera
probablement sous un critère d'exclusion ; il reste témoin, et son absence est signalée, pas
corrigée à la main.

## 5. Comptages bruts (2026-11-08)

**Étalonnage** : la requête « C OR H web » du 2026-09-16, relancée telle quelle (résumé seul,
2015-2026), rend **86** sur ACM (84 le 16 septembre) et **52** sur IEEE (50). Écart de deux, les
parutions de deux mois : les mesures sont comparables.

| Chaîne | ACM | IEEE | OpenAlex |
|---|---|---|---|
| V1 : branche S1 seule | 274 | 169 | – |
| V1 : branche S2 seule | 78 | 45 | – |
| V1 : S1 OR S2 | 335 | 200 | 429 (2010-2026) |
| **V2 retenue : S1 OR S2, toutes années** | **265** | **165** | **377** (dont 28 préprints) |

OpenAlex V2 par type : 187 articles de revue, 134 de conférence, 28 préprints, 19 chapitres,
9 revues de littérature. Par année : de 1 à 13 par an jusqu'en 2022, puis 27 (2023), 26
(2024), 61 (2025), 101 (2026, année incomplète).

**ScienceDirect** (2026-11-08, 09 h 08 à 09 h 12 UTC, pauses de 18 s, aucun blocage) :
S1a 3, S1b 1, S1c 11, S1d 0, S2a 3, S2b 0, S2c 6, S2d 4, S2e 2, soit **26 articles distincts**
(union sur le PII, `sciencedirect-resultats.json`).

**ScienceDirect, chaîne V2 complète** (2026-11-16, audit A3 : les 9 sous-requêtes du 2026-11-08 ne
couvraient pas toute la chaîne). 19 sous-requêtes engendrées à partir des blocs (un représentant par
racine, puisque ScienceDirect déclare raciniser), 25 articles ; le repli des flexions s'est révélé
partiel (`detect` ne ramène pas un article que `detection` ramène), d'où 17 sous-requêtes pour les
formes de V2 non repliées, 23 articles. **Union des trois passes : 30 articles**, dont 2 seulement
absents du corpus (`sciencedirect-v2-resultats.json`, `sciencedirect-v2b-resultats.json`).

**Springer Nature** (2026-11-08) : la chaîne rend **12 959** notices sur le texte intégral. Les
12 050 premières sont téléchargées (482 appels, puis quota du jour épuisé, HTTP 429) ; l'API
fournit le résumé de 98 % d'entre elles et des mots-clés pour 83 %. Appliquée localement au titre,
au résumé et aux mots-clés, la chaîne en retient **42** (22 par la branche S1, 17 par S2, 3 par
les deux), dont 8 dans *Universal Access in the Information Society* et 8 dans *Computers Helping
People with Special Needs*. Téléchargement achevé le 2026-11-13 (37 appels) : **12 959
notices lues, 49 retenues**. Le total de l'API était passé à 12 969 : les dix notices parues
entre le 8 et le 13 novembre ne sont pas couvertes, la recherche reste datée du 2026-11-08.

**Total brut : 807 notices sur ACM, IEEE et OpenAlex, plus 26 sur ScienceDirect et 49 sur
Springer, soit 882**, avant dédoublonnage (§6).

**Précision, estimée sur les 50 premiers titres d'ACM et d'IEEE (V1)** : de l'ordre de 10 à
15 titres sur 50 dans le sujet, le reste étant surtout des audits de sites et des études
d'interaction avec des utilisateurs aveugles. C'est la densité du 2026-09-16. Estimation, pas
tri.

## 6. Listes complètes et doublons (2026-11-08)

Exports : `exporter.js` (ACM par pages de 50, IEEE par son API interne `/rest/search`),
`openalex.py --exporter` (pagination par numéro de page, le curseur exigeant une clé). Les
fichiers `export-*.json` ne gardent que DOI, titre, année, lieu et type. `dedoublonner.py`
fusionne deux notices de même DOI ou de même titre normalisé (plus de 25 caractères, préfixe
« Poster: » d'IEEE retiré) et écrit `corpus-brut.tsv`, une ligne par étude, avec ses bases.

| | ACM | IEEE | OpenAlex | ScienceDirect | Springer | Total |
|---|---|---|---|---|---|---|
| Notices | 265 | 165 | 377 | 26 | 49 | 882 |
| Études que cette base est seule à avoir | 212 | 117 | 228 | 7 | 19 | |

**723 études distinctes**, les **13 témoins** compris : 718 au premier dédoublonnage (lot 1, avec 42
notices Springer provisoires), plus 5 au second (lot 2). **Identifiants** : `corpus-brut.tsv` est
renuméroté à chaque passage du script ; les identifiants qui font foi pour le tri sont ceux de
`tri/lot1-titres.tsv` (E0001 à E0718, figés le 2026-11-08) et de `tri/lot2-titres.tsv` (F0001 à
F0005). Chiffres du premier dédoublonnage : Recouvrements : ACM et OpenAlex 47, IEEE et
OpenAlex 44, OpenAlex et Springer 25, OpenAlex et ScienceDirect 19, les trois ACM, IEEE et
OpenAlex 2 (ICSE 2023 et 2024), ACM et IEEE seuls 1. Treize fusions ont réuni deux DOI différents
sous un même titre (réédition d'un chapitre, préprint Zenodo et article, deux notices d'un même
résumé) ; elles sont listées par le script et seront vérifiées au tri.

## 7. Ce qui reste ouvert

- **ScienceDirect** : un premier passage a été bloqué par le site à la huitième sous-requête
  (vers 01 h UTC). Relancé à 09 h UTC avec des pauses de 18 s, il est passé en entier (§5).
- **SpringerLink** : sa recherche porte sur le texte intégral, impossible à restreindre au titre
  et au résumé. **OpenAlex ne suffit pas à la remplacer** : mesuré le 2026-11-08 (filtre
  `primary_location.source.id`, `has_abstract:true`, 2015-2026), il n'a le résumé que de **28 %**
  des articles d'*Universal Access in the Information Society* (282 sur 1 000), **35 %** d'*Empirical
  Software Engineering* (562 sur 1 621) et **25 %** du *Software Quality Journal* (129 sur 522).
  Pour les autres, seul le titre est cherché. **Décision du 2026-11-08 : passer par l'API Springer
  Nature** (clé gratuite à créer par Thibaud). L'option écartée était de couvrir Springer par OpenAlex, qui indexe ses résumés
  (42 notices Springer Nature dans la chaîne V2 ; les 30 de Springer Science+Business Media en
  font partie, OpenAlex rangeant une notice sous l'éditeur et sous sa maison mère), et le dire
  dans les menaces à la validité. Alternative : l'API Springer Nature, qui demande une clé.
- **Snowballing** arrière et avant après le tri, arrêté après une itération complète sans
  nouvelle étude (protocole §3.3).
