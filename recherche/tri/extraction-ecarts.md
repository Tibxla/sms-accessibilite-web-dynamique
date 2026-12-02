# Extraction consolidée : écarts entre les deux relecteurs et constats

Consolidation du **2026-11-16** des 27 études incluses (`passe3-bilan.tsv`, décision `I`), à partir des
extractions de Fable et de Codex (`passe3-lot<N>-fable.tsv`, `passe3-lot<N>-codex.tsv`). Le résultat codé
est dans `extraction-consolidee.tsv`. Ce fichier dit, étude par étude, où les deux relecteurs divergeaient,
ce que dit le PDF et la valeur retenue.

**Bilan : 46 écarts tranchés dans 23 études sur 26** (E0681 n'a qu'une extraction, vérifiée à part).
Trois études n'ont aucun écart : E0395, E0600, E0672.

## Conventions

- **Pages** : toujours le rang de la page dans le PDF (`../references/corpus/<id>.pdf`), jamais la pagination
  imprimée. Pour S0096 (pages imprimées 3 à 27), S0099 (325 à 336) et E0141 (343 à 350), la page 1 du PDF est
  la première page de l'article.
- **Ce qui compte comme écart** : un couple (étude, champ) où les deux extractions donnaient une valeur codée
  différente, ou un nombre, un lieu, une adresse différents. Une différence de formulation ou de niveau de
  détail n'en est pas un.
- **Chaque décision s'appuie sur une page relue dans le PDF**, pas sur la vraisemblance d'une des deux
  extractions. Fable, qui consolide, est aussi l'un des deux relecteurs : c'est une limite à dire au §5.3.
- Les citations clés ont été recherchées mot pour mot dans le texte du PDF, avec leur page.

## Règles de codage appliquées aux 27 études

Plusieurs écarts ne venaient pas des articles mais de l'absence de règle. Celles-ci ont été fixées avant de
trancher, puis appliquées colonne par colonne.

1. **`technique` : par le type d'événement produit.** « navigation au clavier simulée » dès que l'outil envoie
   des touches ; « crawler d'états » quand il déclenche des clics ou d'autres événements pour découvrir des
   états ; « agent fondé sur un LLM » quand un modèle décide des actions ou écrit le code d'interaction.
   Un outil appelé par un agent n'est codé à part que s'il figure au vocabulaire et explore par lui-même
   (lecteur d'écran virtuel de E0665, navigation Tab de E0668).
2. **`type_recherche`** (Wieringa 2006), **recodé le 2026-11-23 avec la table de décision de Petersen 2015
   (table 7)** : *évaluation* seulement pour une technique utilisée en pratique (praticiens, projet réel) ;
   *validation* pour une technique, nouvelle ou existante, éprouvée hors de la pratique, y compris par des
   mesures des auteurs sur le web réel ; *proposition de solution* quand il n'y a qu'un exemple illustratif
   (E0324, S0069, S0099) ; *expérience* pour un retour de pratique (E0700). Avant le 23 novembre, la règle
   (tirée de Petersen 2008) codait *évaluation* tout constat empirique sur le web réel ou sur des outils
   existants : E0174, E0624 et E0681 sont passées d'*évaluation* à *validation*, aucune autre étude ne change.
3. **`type_contribution`** : « étude empirique » seulement si des constats empiriques sont une contribution
   en soi (étude préalable, mesure du web), pas quand l'expérimentation ne fait qu'évaluer l'outil proposé.
4. **`criteres_wcag`** : les seuls critères de succès que l'article rattache à sa propre approche. Une
   directive (2.1, 1.3) n'est pas un critère ; un identifiant de listing ne se convertit pas ; ce qui n'est cité
   que pour les outils comparés, pour un réglage ou en bibliographie va en `note`.
5. **`modele`** : les graphes de l'équipe USC (KNFG, KFFG, KDFG, UIIM, KER, KFG) sont tous codés « graphe de
   navigation au clavier », même quand ils portent des arêtes entre états d'interface (E0327, E0395, E0435,
   E0624) ; « graphe d'états » est gardé pour les graphes construits par clics (E0174, E0141, E0324).
   « traces d'actions » seulement quand la trace est l'objet que lit l'oracle (E0511, E0600, E0649, E0698) ;
   un simple journal d'appels d'outils donne « aucun » (E0606, E0665).
6. **`reproductibilite`** : *oui* si le code de l'outil et les données d'évaluation sont annoncés avec une
   adresse ; *partiellement* si l'un des deux seulement, ou des matériaux en annexe ; *non* sinon. L'annonce
   suffit : aucune adresse n'a été ouverte. Une concordance des deux relecteurs n'est pas recodée : S0096
   reste « partiellement » (code des prototypes et pages de l'étude 1 annoncés, rien pour l'étude 2), alors
   que la règle seule aurait pu donner « oui ».
7. **`fiabilite`** : *douteuse* quand des chiffres sans protocole, des références sans rapport ou des
   contradictions touchent les résultats principaux (E0440, E0698) ; une incohérence locale qui laisse lisibles le
   protocole et les comptages reste *ok* et se dit en `note` (E0141, S0096, E0435, E0672, E0681).
8. **`sujets_nombre`** : pages, sites ou applications de l'évaluation principale, jamais des cas de test, des
   couples ou des séquences, qui vont en `note`. Quand un banc de cas unitaires et des pages réelles
   coexistent (E0665, E0668), le nombre est celui des pages réelles et la nature porte les deux valeurs.
9. **`verite_terrain`** : la façon dont les vrais défauts des sujets évalués sont établis. La validation
   préalable de l'outil sur d'autres pages, ou l'oracle interne de l'approche, n'en est pas une.
   « experts » quand la référence vient de personnes présentées comme expertes, « annotation manuelle » quand
   ce sont les auteurs ou des étudiants.
10. **`handicap`** : les publics que l'article nomme ; ce qui n'était qu'inféré d'un critère (contraste,
    taille des cibles) est retiré.

## Écarts par étude

### E0174, Three Web Accessibility Evaluation Perspectives for RIA (2013)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `type_recherche` | validation | évaluation | L'article étend QualWeb mais sa contribution est la comparaison de trois perspectives sur 8 282 applications réelles (p. 6-7), sans mesure de justesse de l'outil. | évaluation (règle 2 : le constat empirique sur le web réel est la contribution) |
| `verite_terrain` | aucune | documents de test et inspection d'experts | Le banc de test et l'inspection d'experts valident l'outil sur d'autres pages (« some of the pages » du Top 100 Alexa, p. 5) ; rien n'établit les vrais défauts des sujets de l'étude (p. 6). | aucune, la validation de l'outil étant dite en note |

### E0324, Automated Evaluation of Web Site Accessibility Using A Dynamic Accessibility Measurement Crawler (2021)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `defauts` | état inatteignable ; effort de navigation | ajoute cibles trop petites ou peu contrastées et libellés absents | La taille, le contraste et le libellé des cibles définissent ce que chaque modèle d'utilisateur peut atteindre (tableau des modèles, p. 6) ; le défaut signalé reste l'état inatteignable (p. 5-6). | élément inatteignable au clavier ; effort de navigation ; autre (état inatteignable pour un modèle d'utilisateur) |
| `verite_terrain` | aucune | graphe du modèle omnipotent comme référence interne | Le graphe « omni » est l'oracle de l'approche, pas une vérité terrain ; aucune évaluation n'est rapportée (p. 5-9). | aucune |
| `mesures` | aucune | atteignabilité et scores de 0 à 1 | Les scores sont définis (p. 7) mais aucun résultat chiffré n'est donné. | aucune |

### E0327, Detecting and Localizing Keyboard Accessibility Failures in Web Applications (2021)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `type_contribution` | technique ; outil ; modèle | ajoute étude empirique | L'expérimentation (p. 8-9) évalue l'outil ; elle n'est pas une contribution empirique sur le web en soi. | technique ; outil ; modèle (règle 3) |
| `reproductibilite` | oui | partiellement | « The implementation of KAFE and subjects will be made available to the community via the project website [31] » (p. 8). | oui (règle 6 : outil et sujets annoncés avec une adresse), l'annonce au futur étant dite en note |

### E0391, BAGEL: An Approach to Automatically Detect Navigation-Based Web Accessibility Barriers for Keyboard Users (2023)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `handicap` | clavier seul ; moteur ; lecteur d'écran ; basse vision ; cognitif | clavier ; déficiences visuelles et motrices ; limitations cognitives | « limited vision or motor movement » (p. 1), « From a blind user’s perspective » et « a screen reader » (p. 2), « visual disabilities or cognitive limitations » (p. 3). | clavier seul ; basse vision ; moteur ; lecteur d'écran ; cognitif |
| `criteres_wcag` | 2.4.3 ; 2.4.7 ; 3.2.1 ; 3.2.2 (seuils de 2.4.11 et 2.4.12) | ajoute 1.4.11 et 2.4.13 | Les quatre critères définissent les défauts visés (p. 2, p. 11) ; 2.4.11 et 2.4.12 fournissent des seuils (p. 10) ; 1.4.11 et 2.4.13 n'apparaissent qu'en bibliographie (p. 16). | 2.4.3 ; 2.4.7 ; 3.2.1 ; 3.2.2, les deux critères du projet WCAG 2.2 en note (règle 4) |

### E0395, Detecting Dialog-Related Keyboard Navigation Failures in Web Applications (2023)

Aucun écart codé : les deux extractions concordent, seul le niveau de détail différait.

### E0435, Automatically Detecting Reflow Accessibility Issues in Responsive Web Pages (2024)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `handicap` | clavier seul ; basse vision ; moteur ; lecteur d'écran ; cognitif | clavier ; déficiences visuelles, physiques ou cognitives ; grossissement | « physical, visual, or cognitive disabilities » et, parmi les aides qui passent par le clavier, « switches, screen-readers, or special hardware keyboards » (p. 2). | clavier seul ; basse vision ; moteur ; lecteur d'écran ; cognitif |

### E0440, Deep learning-enhanced accessibility compliance automation for web-based insurance platforms (2024)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `technique` | simulateur de technologies d'assistance ; rendu multi-tailles | simulation de technologies d'assistance, navigation clavier automatisée | Les « responsive design variations across desktop, tablet, and mobile interfaces » sont des environnements de test (p. 4), pas un mode d'exploration décrit ; la simulation n'est décrite nulle part (p. 3). | autre (simulateur de technologies d'assistance et Selenium WebDriver, exécution annoncée mais non décrite) |
| `verite_terrain` | experts | annotation manuelle, injection synthétique et experts | L'annotation de 23 000 violations et l'injection servent à l'entraînement (p. 3) ; la vérité terrain de l'évaluation est la vérification de 2 847 détections par des experts (p. 4). | experts |
| `handicap` | lecteur d'écran ; clavier seul ; moteur ; basse vision | lecteur d'écran ; commande vocale ; clavier | Le texte nomme lecteurs d'écran, reconnaissance vocale et navigation au clavier (p. 3) ; la basse vision n'est qu'inférée du critère de contraste. | lecteur d'écran ; clavier seul ; moteur |

### E0469, QualState: Finding Website States for Accessibility Evaluation (2024)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `reproductibilite` | non | partiellement | Les trois sites sont publics et les paramètres donnés (p. 7), mais ni le code de QualState ni les états collectés ne sont annoncés ; seule l'adresse de l'évaluateur QualWeb en ligne est citée (p. 10). | non (règle 6) |

### E0511, Automated Detection of Web Application Navigation Barriers for Screen Reader Users (2025)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `annee, lieu, type_lieu` | 2025, ASE 2025, conférence | non établis sur cette version du PDF | La page 1 ne porte ni bandeau d'actes ni année ; la référence [27] date l'artefact de 2025 (p. 12). Le lieu vient des métadonnées du DOI dans lot1-corpus.tsv. | 2025, ASE 2025, conférence, avec la source dite en note |
| `criteres_wcag` | 2.1.1 (1.4.10 pour la configuration) | 2.1.1 ; 1.4.10 | 2.1.1 fonde la vérité terrain et l'analyse (p. 6, p. 8) ; 1.4.10 justifie seulement le zoom à 400 % du mode compact (p. 6). | 2.1.1 (règle 4) |
| `reproductibilite` | partiellement | oui | « The artifacts for this research are publicly available [27] » (p. 11), avec l'adresse d'un dépôt anonyme (p. 12) ; l'implémentation publique est une contribution annoncée (p. 2). | oui (règle 6), le caractère anonyme du dépôt étant dit en note |

### E0600, A11yLTLNav: Automatic Detection of Accessibility Navigation Failures (2026)

Aucun écart codé : les deux extractions concordent, seul le niveau de détail différait.

### E0606, Agentic Web Accessibility Auditing: A Criterion-Specific Framework for Translating WCAG Requirements into Assessments (2026)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `type_contribution` | technique ; outil ; jeu de données | cadre ; implémentation ; jeu de données ; étude comparative | La comparaison (p. 14-15) évalue le cadre proposé ; elle n'est pas une contribution empirique en soi. | technique ; outil ; jeu de données (règle 3) |
| `reproductibilite` | partiellement | oui | « the complete server and browser-tool source is supplied in tool_library/ » (p. 7) ; « The supplementary document and supporting records are provided as ancillary files accompanying this preprint » (p. 11). | oui (règle 6), les fichiers annexes n'ayant pas été ouverts |

### E0624, Assessing the User Interaction Cost of Keyboard Navigation in Web Applications (2026)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `lieu, type_lieu` | ICSME 2026, conférence (d'après la liste du lot) | non imprimé sur cette version du PDF | La page 1 ne porte aucun bandeau d'actes ; le lieu vient des métadonnées du DOI dans lot1-corpus.tsv. | ICSME 2026, conférence, avec la source dite en note |
| `criteres_wcag` | aucun critère numéroté dans le corps du texte | 2.4.3 cité comme contexte | 2.4.3 et « Guideline 2.1 » n'apparaissent que dans les références [11] et [7] (p. 11). | aucun cité (règle 4) |
| `verite_terrain` | aucune | parcours manuels à la souris et union des états des crawlers | Les parcours à la souris sont la base de comparaison de RQ2 (p. 6) et l'union des états sert de dénominateur de couverture (p. 8) ; aucun défaut n'est établi par une référence. | aucune |

### E0649, Flow-A11y: Flow-Aware Accessibility Testing (2026)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `type_contribution` | technique ; outil ; jeu de données | ajoute un modèle de traces | La trace d'exécution est la structure de données de l'outil (p. 4), déjà codée dans la facette `modele` ; elle n'est pas présentée comme une contribution à part. | technique ; outil ; jeu de données |
| `handicap` | clavier seul ; lecteur d'écran (par le balisage) | accessibilité générale, clavier et technologies d'assistance | Les défauts visés sont ceux des parcours au clavier (p. 1) ; le lecteur d'écran n'est cité qu'en exemple (p. 1) et l'étude n'en exécute aucun (p. 10). | clavier seul |

### E0651, From Blind Edits to Verified Repair: Building Trustworthy User-Side LLM Agents for Web Accessibility (2026)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `handicap` | basse vision ; cognitif ; clavier seul ; moteur | dyslexie ; basse vision ; cognitif ; clavier | La grille vise la dyslexie, la basse vision et le cognitif (p. 4) ; « moteur » n'était qu'inféré de la taille des cibles. | basse vision ; cognitif ; clavier seul |

### E0665, InterA11y: Interactive Web Accessibility Error Detection with LLM Agents (2026)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `outil` | adresse non lisible dans le PDF | https://github.com/jszh/InterA11y | L'adresse est l'annotation de lien du « this link » de la page 1 (lue avec pdfinfo -url). | InterA11y ; https://github.com/jszh/InterA11y |
| `type_contribution` | outil ; technique ; jeu de données ; étude empirique | outil ; technique ; jeux de données | L'évaluation (p. 3, p. 7) porte sur l'outil ; pas de constat empirique sur le web présenté comme contribution. | outil ; technique ; jeu de données (règle 3) |
| `handicap` | clavier seul ; lecteur d'écran ; basse vision | clavier seul ; lecteur d'écran ; perception des couleurs | L'article nomme le clavier et le lecteur d'écran (p. 1-3) ; la basse vision n'est pas nommée. | clavier seul ; lecteur d'écran |

### E0668, LADar: an LLM-based Tool to Detect Web Accessibility Violations (2026)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `reproductibilite` | oui | partiellement | « The source code is available at https://github.com/forough998/ai-accessibility-agent » (p. 4) et les pages de test des auteurs sont dans le même dépôt (p. 6). | oui (règle 6) |
| `handicap` | clavier seul ; lecteur d'écran | utilisateurs handicapés, en particulier du clavier | Le lecteur d'écran n'apparaît que dans l'état de l'art, à propos de TalkBack (p. 2). | clavier seul |

### E0672, Lost in Navigation: Detecting Keyboard Navigation Accessibility Issues in Web Pages (2026)

Aucun écart codé : les deux extractions concordent, seul le niveau de détail différait.

### E0694, ReFLAIR: Detecting Responsive Layout Reflow Issues using Multimodal Generative AI (2026)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `criteres_wcag` | 1.4.10 | 1.4.10 ; 1.1.1 | 1.4.10 est le critère détecté (p. 3, p. 10-11) ; 1.1.1 n'apparaît que par la référence [19], pour le traitement des alternatives textuelles (p. 5, p. 21). | 1.4.10 (règle 4) |

### E0698, SATYA: An Automated Framework for Keyboard Navigation and Focus-Indicator Detection for Accessibility Testing Using Computer Vision (2026)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `equipe` | C-DAC, Mumbai | MTG, C-DAC, Pune (Shubhanshu Gupta) | Trois auteurs sont au groupe Digital Governance de C-DAC, à Mumbai ; le dernier porte « MTG, Centre for Development of Advanced Computing, Pune », suivi de l'adresse « Mumbai, Maharashtra, India » (p. 1). | C-DAC Mumbai, avec le rattachement du dernier auteur à C-DAC Pune |
| `verite_terrain` | aucune (comparaison à deux spécialistes, non arbitrée) | inspection manuelle par deux spécialistes, sans adjudication | « Two accessibility specialists » inspectent les mêmes sites (p. 3) ; leurs résultats sont la seule référence, sans arbitrage des écarts (p. 4). | experts (même codage que E0141), la réserve étant dite en note |
| `handicap` | clavier seul ; basse vision ; moteur ; lecteur d'écran | ajoute les troubles de l'attention | « low vision or attention-related challenges » et « individuals with motor impairments and screen reader users » (p. 2). | clavier seul ; basse vision ; cognitif ; moteur ; lecteur d'écran |

### E0700, Shifting Accessibility Left: Embedding Inclusive Design into Frontend Developer Workflows (2026)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `type_contribution` | méthode | méthode ; implémentation de référence | Le dépôt est une démonstration du processus (p. 4), pas un outil proposé. | méthode |

### E0141, Accessibility of Dynamic Adaptive Web TV Applications (2012)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `fiabilite` | ok (incohérence mineure entre texte et figures) | douteuse (baisse de 44 % des échecs incohérente avec les figures 3 et 4) | « a 100% decrease on Warnings and 44% on Fails » (p. 6), alors que les figures donnent 5, 34 et 58 échecs avant et 2, 1 et 1 après (p. 6-7). | ok (règle 7 : incohérence locale qui ne touche ni le protocole ni les comptages), signalée en note |

### S0065, Evaluating the accessibility of Rich Internet Applications (2012)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `reproductibilite` | non | partiellement | Seule la provenance de l'échantillon est donnée (p. 3) ; ni l'outil ni les résultats ne sont publiés (p. 2-4). | non (règle 6) |

### S0154, Modular Verification of Web Page Layout (2019)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `verite_terrain` | aucune | spécifications des auteurs et contrôle par tests aléatoires | Les spécifications sont l'oracle ; aucun corpus de défauts annotés n'est construit (p. 16-19). | aucune |

### S0069, The design of RIA accessibility evaluation tool (2012)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `type_contribution` | méthode ; outil (conçu, non implémenté) | méthode | « Currently, we are working on the implementation of this design » (p. 6) : aucun outil n'existe. | méthode |
| `technique` | crawler d'états par déclenchement d'événements | exploration événementielle, avec un exemple de navigation clavier simulée | Le robot génère les événements natifs listés par le contrôleur (p. 4-5) ; l'exemple « generate a key press on the Fruits menu » (p. 6) en est une instance, pas une navigation au clavier systématique. | crawler d'états |

### S0096, Acceptance tests for validating ARIA requirements in widgets (2015)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `type_contribution` | technique ; outil | méthode ; outils ; étude empirique | L'article propose « using acceptance tests » comme démarche de développement (p. 2), outillée par deux prototypes ; les deux études de cas évaluent ces prototypes. | méthode ; outil (même codage que S0099, de la même lignée) |
| `criteres_wcag` | directives 1.3, 2.1, 2.4, 3.2 ; critères cités pour les outils comparés seulement | 2.4.3 ; 1.3.1 ; 2.4.1 ; 3.2.3 ; directives ; points WCAG 1.0 | Les défauts injectés sont rattachés à des directives (p. 9) ; les quatre critères de succès sont ceux que signalent les outils statiques comparés (p. 10). | aucun cité (règle 4), le détail en note |
| `fiabilite` | ok | douteuse (faux positifs et faux négatifs inversés) | La définition (p. 10) et l'usage dans la figure 4 (p. 11) se contredisent ; les comptages globaux (fig. 3) et le protocole restent lisibles. | ok (règle 7), l'inversion étant dite en note |

### S0099, Conducting Acceptance Tests for Elderly People on the Web: Using the GPII Preference Set for a Personalized Evaluation (2015)

| Champ | Fable | Codex | Ce que dit le PDF | Valeur retenue |
|---|---|---|---|---|
| `type_contribution` | méthode ; outil (prototype) | méthode ; modèle de Blueprint ; prototype | Le Blueprint est le format de script de la méthode (p. 4-6), pas un modèle de l'application ; un prototype existe (p. 10). | méthode ; outil |
| `criteres_wcag` | directive 2.1 et identifiants du listing 2, sans conversion | directive 2.1 ; identifiants lus comme 3.1.1, 4.1.2 et 1.2.3 | Le texte vise « Guideline 2.1 » (p. 7) ; le listing 2 donne « Guideline3_1.3_1_1 », « Guideline4_1.4_1_2 » et « Guideline1_2.1_2_3 » (p. 8), format illustratif. | aucun cité (règle 4 : une directive n'est pas un critère, un identifiant ne se convertit pas) |
| `reproductibilite` | non | partiellement | Seuls des extraits du langage et du format JSON sont donnés (p. 6, p. 8) ; ni prototype ni résultats publiés (p. 10). | non (règle 6) |

## E0681, seconde extraction du 2026-11-23

Au rendu à date, E0681 n'avait qu'une extraction. Le 2026-11-23, GPT (gpt-6.2-sol par Codex, version par défaut depuis le 19 novembre ; « 6.1 » écrit d'abord par erreur, corrigé le 24/11) l'a extraite à
l'aveugle (`extraction-E0681-gpt.tsv`), avec la grille et les règles de codage, sans voir ni ce fichier, ni
l'extraction consolidée, ni le rapport ; la règle du type de recherche lui a été donnée dans sa version
Petersen 2015. Comparaison champ par champ avec la valeur retenue ci-dessous :

| Champ | GPT | Valeur retenue | Décision |
|---|---|---|---|
| `handicap` | clavier seul ; autre (personnes ayant une déficience visuelle) | non précisé | **Seul écart.** « Keyboard users » n'apparaît que dans la description du critère 2.1.2, en annexe (p. 11) : public inféré d'un critère, retiré (règle 10). Les six personnes déficientes visuelles ont aidé à choisir une page (p. 4) : ce sont des collaborateurs, pas le public visé. **non précisé** est gardé, décision confirmée par Thibaud le 2026-11-23 sur la page 4 du PDF. |

Tous les autres champs concordent : type de recherche (validation), contribution, technique, modèle, oracle,
cible, critères WCAG (les 7), 10 adresses, sites réels, experts, mesures, utilisateurs (non), reproductibilité
(partiellement). GPT écrit les défauts en toutes lettres au lieu de « piège au clavier ; autre (…) » : mêmes
défauts, pas un écart. Il nomme aussi Comet et Atlas comme outils éprouvés : précision de formulation, pas un
écart. Aucune valeur de l'extraction consolidée ne change.

## E0681, une seule extraction, vérifiée sur le PDF

Codex excluait l'étude (E2) ; Thibaud l'a incluse le 2026-11-14. Les valeurs de Fable ont toutes été relues
sur le PDF (11 pages).

| Champ | Valeur de Fable | Vérification | Valeur retenue |
|---|---|---|---|
| `annee`, `lieu`, `pays` | 2026, W4A '26, Brésil | Bloc de référence ACM et affiliations NIC.br, São Paulo (p. 1). | confirmées |
| `type_recherche`, `type_contribution` | évaluation ; étude empirique, outil | Deux questions de recherche sur ce que savent faire des agents existants (p. 1) ; cadre de test MASTIF développé pour l'étude (p. 5). | confirmées |
| `technique`, `oracle` | agent fondé sur un LLM ; jugement d'un LLM au format ACT | Navigateurs agentiques Comet et Atlas, 4 modèles et 3 cadres (p. 5) ; sortie Passed, Failed, Cannot Tell, Not Present avec score de confiance (p. 4). | confirmées |
| `outil` | MASTIF, https://github.com/cewebbr/mastif | « It is open source and available on GitHub », note 11 (p. 5). | confirmée |
| `criteres_wcag` | 1.1.1 ; 1.2.2 ; 1.2.5 ; 1.2.6 ; 1.3.3 ; 2.1.2 ; 2.3.2 | Liste du §3.2.1 (p. 4). | confirmée |
| `sujets` | 14 couples critère-URL | Tableau 1 (p. 5) : 14 lignes, mais trois critères partagent les deux mêmes vidéos, soit 10 adresses distinctes. | `sujets_nombre` = 10, les 14 couples en note (règle 8) |
| `verite_terrain` | évaluation manuelle par un expert co-auteur | « a human evaluator (a first co-author) », rapport pris comme « gold reference » (p. 5-6). | experts |
| `mesures`, `comparaison` | précision, rappel, F1, Cannot Tell, latence, tokens | Tableau 2 et §4 (p. 6) : 0,73 de précision au mieux, 0,78 de rappel, 0,70 de F1 ; 57,4 % et 42,6 % de Cannot Tell ; tableau 3 pour la latence et les tokens (p. 9). | confirmées |
| `utilisateurs` | non (six personnes ont aidé à choisir une page) | « six people with visual disabilities from our network » ont aidé à choisir la page au piège clavier (p. 4). | non |
| `reproductibilite` | partiellement | Cadre publié et adresses listées ; réponses des modèles non publiées. | partiellement |
| `citation_cle` | conclusion sur les limites des agents | Phrase retrouvée mot pour mot (p. 10). | confirmée |
| `fiabilite` | (hors grille au lot 4) | Taux de non-réponse d'Atlas donné à 85,7 % puis « 87% » (p. 6) : écart local. | ok |

Réserve gardée en note : un seul des sept critères (2.1.2) demande une interaction, et l'article constate
lui-même que les outils « failed to perform real navigation » (p. 9). L'étude compte comme résultat négatif.

## S0458, itération 2 du snowballing (2026-11-24)

« Support to Apply Accessibility Guidelines to Web Applications » (Ohara, Iwata, Shirogane, Fukazawa, 2016),
incluse par les deux relecteurs au texte intégral de l'itération 2. Extractions à l'aveugle :
`snowball-iter2-texte-fable.tsv` et `snowball-iter2-texte-codex.tsv`. Le PDF (11 pages) a été relu en entier ;
les pages sont les rangs dans le PDF (p. 1 = page imprimée 99).

| Champ | Fable | GPT | Vérification (page) | Valeur retenue |
|---|---|---|---|---|
| `modele` | aucun (la table 2 n'est pas un graphe) | autre (operation histories : tableau des balises et attributs avec indication de changement dynamique) | L'exploration construit une table : chaque balise extraite du HTML, ses attributs et une colonne « Dynamic change » remplie quand un clic de Crawljax la modifie (table 2, p. 6 ; le système lit les deux `<ul>` comme « a list of the dynamically changed states », p. 6). C'est cette table que lit l'oracle : le système détecte les balises fautives « by comparing the guidelines and the extracted data in Table 2 » (p. 7). Ni état ni transition n'y sont conservés. | **autre (table des balises extraites, avec un indicateur de changement dynamique, sans états ni transitions)** : une structure construite par l'exploration et lue par l'oracle n'est pas « aucun » (règle 5, précédent S0065) |
| `handicap` | texte libre, aucune valeur du vocabulaire : utilisateurs de technologies d'assistance (lecteur d'écran, loupe d'écran, clavier alternatif, reconnaissance vocale) ; personnes âgées | lecteur d'écran ; basse vision ; autre (claviers adaptés, reconnaissance vocale, personnes âgées) | Le résumé nomme « users with disabilities employing ATs » et énumère « screen readers, alternative keyboards, screen magnification software, and voice recognition software » ; l'introduction ajoute « users with disabilities and elderly users » puis reprend les lecteurs d'écran et la loupe d'écran (p. 1). L'article nomme donc des technologies d'assistance, jamais une déficience. | **lecteur d'écran ; basse vision** (la loupe d'écran étant rendue par « basse vision ») ; claviers alternatifs, reconnaissance vocale et personnes âgées en note : « moteur » ne serait qu'inféré (règle 10) et la colonne ne porte aucun « autre ». **À arbitrer par Thibaud** : « basse vision » est elle-même déduite de la loupe |

Tous les autres champs concordent : année (2016), revue, pays (Japon), type de recherche (validation), contribution
(technique ; outil), technique (crawler d'états, par clics seulement), oracle (« autre » chez les deux : règles
WAI-ARIA appliquées une fois à la table, en modifications requises et confirmations requises, p. 6-7), outil sans
nom et non publié, cible, aucun critère WCAG cité, 10 sites réels (les dix premiers d'Alexa, p. 7), vérité terrain
(annotation manuelle), mesures (« autre » : comptages d'assertions), comparaison (évaluation manuelle seule, 12,7
contre 23,7 en moyenne, table 3 p. 8), utilisateurs (non), reproductibilité (non), fiabilité (ok). Différences qui
ne sont pas des écarts : `equipe`, où GPT ne donne que Waseda et Fable les trois affiliations (p. 1), gardées
toutes les trois ; `defauts`, écrits en toutes lettres par les deux et recodés à la consolidation en « rôle ou
état ARIA incorrect ; autre (…) », comme S0069 ; `citation_cle`, où chacun cite une phrase différente, toutes deux
retrouvées mot pour mot (Fable p. 9, GPT p. 6) : celle de Fable est gardée, parce qu'elle couvre l'analyse statique
et l'exploration. Les sommes et les moyennes de la table 3 ont été recalculées (237, 127 et 3 698 pour dix sites) :
elles sont justes. Deux incohérences locales vont en note sans toucher la fiabilité (règle 7) : une phrase dit que
toutes les assertions manuelles sont retrouvées alors que le système en retrouve la moitié (p. 8), et le texte
annonce plus de 100 confirmations pour presque tous les sites (p. 9) alors que la table 3 en compte 6 sur 10.

**Vérifié par Thibaud le 2026-11-24** : `modele` confirmé ; `handicap` = **lecteur d'écran** seul (lecture stricte de la règle 10, la basse vision n'étant que déduite de la loupe d'écran, comme pour E0681).

## V0192, chaîne V3 (2026-11-24)

« Targeted Interaction Agents for Web Accessibility Evaluation » (Zhong, Mallavarapu, Shi, Kyi, Fogarty,
Wobbrock, UIST Adjunct 2026), incluse par les deux relecteurs au texte intégral de la chaîne V3. Extractions à
l'aveugle : `v3-texte-fable.tsv` et `v3-texte-codex.tsv`. Le PDF (8 pages : corps p. 1-2, discussion et
références p. 3, annexes A à D p. 4-8) a été relu en entier ; les pages sont les rangs dans le PDF.

| Champ | Fable | GPT | Vérification (page) | Valeur retenue |
|---|---|---|---|---|
| `handicap` | clavier seul ; lecteur d'écran | lecteur d'écran | Une seule phrase nomme des usages : les outils relèvent comment la page « responds to keyboard, focus, and screen reader use » (p. 1). Le clavier et le lecteur d'écran y ont le même statut, et les outils les reprennent tous deux : « Moves through the page with the keyboard » (S4), « the exact words a screen reader would speak » (A4) (table 4, p. 7). Rien ne permet de garder l'un sans l'autre. Le PDF ne nomme en revanche aucun public : ni « users », ni déficience, hors des titres des références [10] et [12] (p. 3). | **clavier seul ; lecteur d'écran**, comme E0665 (même équipe, même phrase). **À arbitrer par Thibaud** : ce sont deux modes d'usage et non deux publics ; la lecture la plus stricte de la règle 10 donnerait « non précisé ». La valeur de GPT, le lecteur d'écran sans le clavier, ne se défend dans aucune des deux lectures. |
| `reproductibilite` | non | partiellement | Aucune adresse pour le système, ses rubriques ou ses résultats (aucun lien de dépôt dans les annotations du PDF). Les données d'évaluation sont les cas de test ACT du W3C, publics et cités avec leur adresse (réf. [17], p. 3) ; l'annexe A donne la sélection des 20 critères et le nombre de règles et de cas par critère (table 2, p. 4), l'annexe B les identifiants de 28 des 49 règles (table 3, p. 5), l'annexe C l'inventaire des 29 outils et des 21 rubriques, sans leur contenu (tables 4 et 5, p. 7). | **partiellement** (règle 6 : données à une adresse et matériaux en annexe, outil non publié ; précédent E0600) |
| `oracle` | jugement d'un LLM ; règles appliquées à la page chargée par trois vérificateurs déterministes (hors vocabulaire) | jugement d'un LLM ; comparaison de vues ; autre (verdicts déterministes de QualWeb, axe-core et IBM Equal Access) | Le verdict vient de l'agent : il suit la rubrique pour « call necessary tools, reason about all available evidence, and make a decision » (p. 2), et ce qu'un balayage repère est « referred to an LLM agent » (p. 2). Les captures avant et après de A6 (« returns before and after pictures together with the style change ») et la sonde S11 sont des preuves remises à la rubrique « Focus visible and clear » (tables 4 et 5, p. 7) ; aucun verdict n'est décrit comme né d'une comparaison de rendus. Les trois vérificateurs s'appliquent à la page chargée, pas à des états atteints par interaction, et leur verdict est repris règle par règle (annexe C.1, p. 6). | **jugement d'un LLM ; autre (verdict de trois vérificateurs déterministes, QualWeb, axe-core et IBM Equal Access, repris règle par règle là où ils sont exacts)** : « comparaison de vues » écartée, « règles appliquées à chaque état » aussi (précédent E0665) |
| `defauts` | texte libre, qui cite « nom accessible, rôle et états » | piège au clavier ; focus invisible ; contenu dynamique non annoncé ; autre (…), sans rôle ni état | Les règles ACT role-valid, required-states-props, aria-prop-permitted et required-context-role sont dans le corpus et décidées par la composante déterministe (table 3, p. 5 ; annexe C.1, p. 6) ; la sonde S9 contrôle « an element's spoken name and its required on or off states » et A2 lit le rôle calculé et les états requis (table 4, p. 7). Le système couvre toutes les règles de 4.1.2 (table 6, p. 8). | **piège au clavier ; focus invisible ; contenu dynamique non annoncé ; rôle ou état ARIA incorrect ; autre (…)** ; en note, le fait que ces défauts de rôle et d'état sont reconnus sur la page chargée, sans interaction |

Tous les autres champs concordent : année (2026), lieu, pays (États-Unis), type de recherche (validation), contribution
(technique ; outil ; étude empirique, le banc des sept vérificateurs et l'analyse de leurs erreurs étant annoncés
comme un constat en soi, p. 1-2, règle 3), technique (agent fondé sur un LLM ; navigation au clavier simulée ;
lecteur d'écran piloté ; autre), modèle (graphe de navigation au clavier, « They construct keyboard-navigation
graphs », p. 2), outil sans nom et non publié, cible, les 20 critères WCAG (table 6, p. 8), sujets (770 cas de test
ACT, aucune page réelle, p. 2), vérité terrain (« autre » chez les deux : résultat attendu de chaque cas ACT),
comparaison (sept vérificateurs, table 1, p. 2), utilisateurs (non), fiabilité (ok). Différences qui ne sont pas des
écarts : `equipe`, où GPT ne donne que l'Information School et Fable les deux composantes de l'université (p. 1) ;
`technique`, où le contenu du « autre » diffère : les outils que l'agent appelle (A3, A5) se fondent dans
« agent fondé sur un LLM » (règle 1), et le « autre » retenu est la sonde de balayage S8, qui soumet un formulaire
avec une saisie fautive avant toute intervention du modèle (table 4, p. 7) ; `mesures`, où la couverture des règles
ACT par critère est une valeur à part chez Fable et un « autre » chez GPT : recodée en « autre (…) », la
« couverture » du vocabulaire étant celle des états ; `defauts`, écrits en toutes lettres par Fable et recodés à la
consolidation ; `citation_cle`, où la citation de GPT est la seconde phrase de celle de Fable, retrouvée mot pour mot
(p. 1) : celle de Fable est gardée. Les comptages ont été recalculés : 448 + 324 cas avec 2 pages communes = 770,
132 + 98 = 230 échecs attendus, 96 sur 98 = 98,0 %, 98 sur 230 = 42,6 % (p. 2, p. 5) ; ils sont justes.

Trois décisions de codage hors écart, à vérifier aussi :

- **`sujets_nombre` vide, `sujets_nature` = « jeu de test »** : les 770 sujets sont des cas de test unitaires, que la
  règle 8 envoie en note (comme les 223 cas ACT de E0665 et les 116 cas de E0668) ; il n'y a aucune page réelle.
  L'autre lecture compterait 770 pages de test, chaque cas ACT étant une page (« Two test pages appear in both
  partitions », p. 5), au risque de fausser les comptages de sujets.
- **`verite_terrain` = « autre (…) »** : valeur concordante, non recodée, mais c'est le premier « autre » de la
  colonne. Le résultat attendu d'un cas ACT est fixé par le groupe du W3C qui écrit les règles (p. 2).
- **« rendu multi-tailles » et « lecteur d'écran piloté »** : le texte dit que les outils peuvent « resize pages »
  (p. 2), mais aucun des 29 outils de la table 4 ne change la taille de la fenêtre (A7 agrandit un élément) : non
  codé, comme chez les deux relecteurs. Le lecteur d'écran est codé sur « perform screen-reader traversals » (p. 2),
  sans que l'article dise s'il est réel ou simulé (« would speak », A4, p. 7).

Note : poster des actes annexes d'UIST (type « poster » dans les métadonnées ACM, 2 pages de corps), **inclus par
Thibaud le 24/11** : la règle du 13/11 mesure le seuil de 4 pages sur le PDF, qui en compte 8 avec les annexes, et
ce sont les annexes qui portent la matière à classer (tables 4 et 5). **Parenté avec E0665 à signaler** : InterA11y
(arXiv, 29/10/2026) vient de la même équipe (Zhong, Shi, Kyi, Mallavarapu, Fogarty, Wobbrock) et décrit aussi un
agent à rubriques et outils interactifs. V0192 ne le cite pas (19 références, p. 3) et s'en distingue par le
périmètre (20 critères contre 10, 770 cas ACT contre 682 cas dont 223 ACT et 54 pages réelles, 29 outils et 21
rubriques contre 46 et 35) et par l'appui sur trois vérificateurs déterministes : les deux sont gardées comme deux
études, la question d'un doublon (E9) restant à trancher par Thibaud.

**Vérifié par Thibaud le 2026-11-24** : les quatre valeurs retenues sont confirmées ; V0192 et E0665 restent deux études distinctes (même équipe, évaluations différentes), pas un doublon (E9).

## V0197, chaîne V3 (2026-11-24)

« Vision-Language Models as Autonomous Cognitive-Accessibility Auditors » (Lobo, Abdelrazek, préprint Preprints.org
du 2026-11-12), incluse par les deux relecteurs au texte intégral de la chaîne V3. Extractions à l'aveugle :
`v3b-texte-fable.tsv` et `v3b-texte-codex.tsv`. Le PDF (6 pages : couverture de Preprints.org p. 1, article p. 2-6,
numéroté 1 à 5 en pied de page) a été relu en entier ; les pages sont les rangs dans le PDF, y compris pour ce que
GPT citait avec la pagination imprimée (son « p. 2 » est la p. 3).

| Champ | Fable | GPT | Vérification (page) | Valeur retenue |
|---|---|---|---|---|
| `type_contribution` | outil ; technique ; étude empirique | technique ; outil ; jeu de données | *Étude empirique* : l'article pose la comparaison des modèles comme sa question, « At this time, it is unknown if general-purpose VLMs can independently and accurately perform the latter against a known ground truth » (p. 2), et l'évaluation sert « to determine the feasibility and limitations of VLM-based auditing » (p. 3) ; le titre, le résumé et la conclusion portent sur ce que valent les dix modèles (« most models were also limited by navigation rather than perception », p. 5), pas sur l'extension. *Jeu de données* : une seule phrase, « All violations and screenshots of the three sites are available at https://doi.org/10.5281/zenodo.24122429 » (p. 4) ; l'article n'a pas de liste de contributions et ne présente nulle part ce dépôt, ni les trois sites, comme un apport réutilisable. | **technique ; outil ; étude empirique** (règle 3, précédents E0681 et V0192) ; le dépôt Zenodo est rendu par `reproductibilite`. **À arbitrer par Thibaud** : E0606, E0649, E0651 et E0665 portent « jeu de données » (les conditions de ce codage n'ont pas été relues dans leurs PDF pour cette consolidation) ; ici le dépôt est donné comme un matériau de réplication, mais les trois sites à violations plantées sont bien un banc construit pour l'étude. |
| `verite_terrain` | injection de défauts | injection de défauts ; annotation manuelle | Les violations sont plantées par les auteurs : site A « intentionally violates the rubric » (p. 3), mesure sur les « planted violations » (p. 4). GPT fonde « annotation manuelle » sur deux faits. L'appariement des signalements aux violations par un seul évaluateur (« only one rater matched issues to violations », p. 5) est la notation des sorties, pas l'établissement des défauts (règle 9). La révision, elle, touche la référence : sur B et C, « we verified each false positive against the page source code and determined that seven guidelines were incorrectly classified as met by the sites. We reclassified this classification as violations » (p. 4), ce que les auteurs donnent comme une limite (« the ground truth of Sites B and C was revised after reviewing false positives », p. 5). L'article ne dit pas si ces sept lignes entrent dans les 21 et 24 violations qui servent de dénominateur au rappel. | **injection de défauts**, la révision des sept lignes directrices étant dite en note : c'est une correction après coup de la liste plantée, pas une annotation des sujets (les modes secondaires ne sont pas codés non plus pour E0606, dont les 172 négatifs sont inférés). **À arbitrer par Thibaud** : la lecture littérale de la règle 9 (« annotation manuelle quand ce sont les auteurs ») donnerait « injection de défauts ; annotation manuelle », sept violations de la référence venant d'une lecture du code par les auteurs. |

Tous les autres champs concordent : année (2026), lieu (Preprints.org, doi 10.20944/preprints202611.1280.v1, p. 2),
pays (Australie), type de recherche (validation : dix modèles éprouvés sur trois sites construits, hors de la
pratique, règle 2), technique (agent fondé sur un LLM ; rendu multi-tailles), modèle (aucun : l'historique des
étapes renvoyé au modèle est un simple journal, p. 3, règle 5), oracle (jugement d'un LLM : statut pass, partial
ou fail par ligne directrice, avec élément, preuve et recommandation, p. 3), outil (extension Chrome sans nom,
non publiée), cible, aucun critère WCAG cité (WCAG n'apparaît que pour ce que les outils à règles savent vérifier,
p. 2, règle 4), handicap (cognitif), 3 sites, utilisateurs (non : les dix personnes et les neuf aidants du projet
ENACT co-conçoivent la rubrique, p. 3, aucun n'évalue l'outil), reproductibilité (partiellement : violations et
captures à une adresse Zenodo, p. 4, rien pour l'extension, la rubrique ni les consignes, règle 6 ; l'adresse n'a
pas été ouverte), fiabilité (ok). Différences qui ne sont pas des écarts : `equipe`, où GPT ne donne que Deakin
(dernier auteur) et Fable les deux affiliations (p. 2), gardées toutes les deux ; `mesures`, où la durée de l'audit
est écrite en toutes lettres par Fable et codée « temps d'exécution » par GPT (colonne « Time » de la table 1,
p. 4) : recodée ; les « pages explorées » que GPT ajoute ne sont pas mesurées (aucun chiffre, p. 4-5) et ne sont pas
gardées ; `defauts`, écrits en toutes lettres par Fable et codés « autre (…) » par GPT, avec la même liste ;
`sujets`, où GPT additionne les 19 pages que Fable donne site par site ; `citation_cle`, où chacun cite une phrase
différente, toutes deux retrouvées mot pour mot (Fable p. 2, GPT p. 3) : celle de Fable est gardée, parce qu'elle
dit l'apport et celle de GPT seulement la boucle. Les comptages ont été recalculés : les trente rappels de la
table 1 sont des fractions exactes de 38, 21 et 24 (34 sur 38 = 89 %, 18 sur 21 = 86 %, 17 sur 24 = 71 %), la
précision du site A se retrouve par le nombre de signalements (38 sur 39 = 97 %, 6 sur 8 = 75 %), Haiku manque bien
10 violations (38 moins 28) et met 18,6 % du temps de Kimi K3 (3:33 contre 19:08) ; ils sont justes (p. 4-5).

Quatre décisions de codage hors écart, à vérifier aussi :

- **`sujets_nombre` = 3, `sujets_nature` = « jeu de test »** : trois sites construits par les auteurs avec des
  violations plantées, comme les 42 pages semées de E0651. L'unité est le site, que chaque modèle audite une fois
  depuis la page d'accueil (p. 4) ; l'autre lecture compterait 19 pages, qu'aucun modèle ne visite toutes (p. 4).
  « applications de démonstration » (E0166, E0627) se défendrait aussi. Jamais « sites réels » : B et C sont dits
  « real-world » (p. 3), mais ils sont construits par les auteurs et dits « synthetic » dans les limites (p. 5).
- **« rendu multi-tailles »** : concordant, mais Fable l'avait noté comme une hésitation. Deux fenêtres seulement
  (1366 x 820 puis 390 x 844, p. 4) et aucune comparaison de vues outillée : c'est le modèle qui juge chaque
  capture. Codé parce que la note d'une ligne directrice est la plus basse « across all screen sizes » (p. 3) et
  que des violations plantées en dépendent (« comparison of screen size », « a layout that does not work on mobile
  devices », p. 3) ; précédent E0651, codé pour une seule fenêtre réduite. L'oracle reste « jugement d'un LLM »,
  sans « comparaison de vues ».
- **`defauts` = « autre (…) » seul** : aucune valeur du vocabulaire ne convient à l'accessibilité cognitive. « perte
  de contenu au reflow » n'est pas codée pour la mise en page qui ne fonctionne pas sur mobile : l'article ne dit
  pas qu'un contenu se perd (p. 3). Les 46 lignes directrices ne sont pas listées ; la colonne porte les exemples
  que l'article donne (p. 2-4).
- **`handicap` = « cognitif »** (règle 10 stricte) : le public est nommé, « individuals with cognitive and learning
  disabilities » (p. 2), « people with cognitive impairments » (p. 3, p. 5). Rien n'est ajouté par inférence : ni
  basse vision pour le mode sombre, ni moteur pour le mobile.

Incohérences locales, en note sans toucher la fiabilité (règle 7, le protocole et les comptages restant lisibles) :
le §2.3 définit le faux positif à l'envers (« if either site flags a guideline as met when it is not », p. 4), le
§2.4 donnant la définition employée (p. 4) ; « This same ranking was maintained on all three sites » (p. 4) est
démenti par la table 1 (sur B, Opus devant Kimi K3 ; sur C, Nemotron devant Qwen3-VL et Mistral) ; « one-third of
the time or less » (p. 2) pour 6:28 et 6:40 contre 19:08, soit 33,8 % et 34,8 % ; « none of the models visited all
six pages » (p. 4) alors que Kimi K3 retrouve les 38 violations de A, non expliqué ; le premier paragraphe des
résultats est répété presque mot pour mot (p. 4) ; la référence [10] porte un identifiant arXiv 2602 et l'année
2025 (p. 6). Une seule exécution par modèle et par site, sans mesure de variance (p. 4).

Note : préprint non relu, sans version publiée connue. Aucun doublon (E9) dans le corpus : E0606 n'est citée qu'en
référence [4] (p. 5), et ni les auteurs ni le dispositif ne recoupent E0606 ou V0192. La référence [8] (p. 5) est
le candidat S0519 de l'itération 4 du snowballing.

**Vérifié par Thibaud le 2026-11-24** : les deux valeurs retenues sont confirmées (`type_contribution` avec « étude empirique » ; `verite_terrain` = injection de défauts, la correction manuelle de sept lignes en note).

## Recodages d'harmonisation, hors écarts

Valeurs où les deux relecteurs disaient la même chose en substance, recodées pour que les comptages par
colonne tiennent.

- **Lignée USC** (E0327, E0391, E0395, E0435, E0624, E0672) : `technique` ramenée à « navigation au clavier
  simulée » (plus « crawler d'états » pour E0327, qui explore aussi à la souris, et « rendu multi-tailles »
  pour E0435), là où Fable écrivait tantôt « crawler d'états piloté au clavier », tantôt « navigation au
  clavier simulée » ; `modele` ramené à « graphe de navigation au clavier » (règle 5).
- **Lignée QualWeb** (S0065, E0141, E0174, E0469) : `technique` « crawler d'états » partout ; `modele`
  « graphe d'états » pour E0174 (p. 5) et E0141 (annoncé p. 2), « autre (ensemble d'états sans
  transitions) » pour S0065 (p. 3) et E0469 (p. 5, p. 7), dont les articles décrivent une liste d'états.
- **E0606** : `modele` « aucun » au lieu de « traces d'actions » (règle 5) ; `criteres_wcag` limités aux 15
  critères qui ont des cas positifs (p. 15), les 40 mis en œuvre n'étant pas énumérés dans le texte.
- **E0649** : les 21 critères nommés dans le PDF, sur 45 annoncés.
- **E0511**, **E0440**, **S0154**, **S0096** : `oracle` codé « autre », avec la description, faute de valeur
  du vocabulaire qui convienne.
- **S0154** : `sujets_nombre` = 3, les pages de l'étude de cas où se trouve la partie exécutée (p. 16-17).
- **Années** : S0069 gardée à 2012 (mise en ligne) malgré un volume daté 2013, S0096 à 2015 malgré un
  volume daté 2017 ; les deux relecteurs concordaient.
- **`fiabilite` des lots 1 à 4**, absente de la grille à l'époque : tirée du champ `incertitudes`, par la
  règle 7. E0440 est « douteuse », comme les deux relecteurs le laissaient entendre. **E0698 l'est aussi,
  par décision de consolidation** : ses taux de détection n'ont pas de dénominateur et les écarts de son
  tableau 3 ne sont pas expliqués (p. 3-4, ce que l'article reconnaît), et les références [5] et [6]
  (p. 5), appelées p. 2, n'ont pu être identifiées par aucun relecteur. Elles restent à vérifier dans une
  base bibliographique ; si elles existent, la réserve se limite aux chiffres.
- **E0395** : 2.1.2, que les deux relecteurs relevaient, n'apparaît que dans le titre d'une référence
  (p. 12) : sorti de `criteres_wcag` par la règle 4 et gardé en note.
- **E0672** : la déficience visuelle, que les deux relecteurs relevaient, n'est citée qu'en motivation
  (p. 1) et ne correspond à aucune valeur exacte du vocabulaire : `handicap` = « clavier seul », le reste
  en note.

## Constats transversaux

Comptages faits sur `extraction-consolidee.tsv` (27 études ; une étude peut porter plusieurs valeurs d'une
même facette).

1. **Deux vagues, et la seconde est de cette année.** 7 études datent de 2012 à 2019 (E0141, S0065, S0069,
   E0174, S0096, S0099, S0154), 8 de 2021 à 2025 (E0324, E0327, E0391, E0395, E0435, E0440, E0469, E0511) et
   12 de 2026 (E0600, E0606, E0624, E0649, E0651, E0665, E0668, E0672, E0681, E0694, E0698, E0700). Cinq des 27
   sont des préprints (E0324, E0600, E0606, E0649, E0665), dont quatre de 2026 : sans eux la tendance récente
   s'efface en partie.
2. **Trois équipes signent 12 études sur 27.** USC, autour de W. Halfond, en a 6 (E0327, E0391, E0395, E0435,
   E0624, E0672), le LaSIGE de Lisbonne 4 (S0065, E0141, E0174, E0469), l'Université de Californie à Irvine 2
   (E0511, E0694). 14 études ont une affiliation aux États-Unis. La carte décrit donc en partie des lignées
   d'outils (KAFE et ses suites, QualWeb) plus qu'un champ dispersé.
3. **La navigation au clavier simulée est la technique dominante** : 12 études (E0324, E0327, E0391, E0395,
   E0435, E0511, E0600, E0624, E0668, E0672, E0698, S0096), devant le crawler d'états par clics ou événements
   (8 : E0174, E0324, E0327, E0469, E0694, E0141, S0065, S0069), le rendu multi-tailles (5 : E0435, E0511,
   E0651, E0694, S0154) et le parcours scripté (3 : E0700, S0096, S0099).
4. **Les agents fondés sur un LLM arrivent tous en 2026** (6 : E0606, E0649, E0665, E0668, E0681, E0694), et
   leurs résultats sont inégaux : rappel de 79,0 % et précision de 93,1 % pour E0665, mais précision de 0,56
   pour E0606, exactitude de 45,6 % pour E0649, et E0681 conclut qu'on ne peut pas s'en remettre aux agents
   pour les critères difficiles. Dans les six, le LLM rend aussi le verdict (oracle « jugement d'un LLM ») ;
   comme pilote, son rôle est parfois mince : il ordonne des modules déterministes dans E0668 et écrit le
   code d'expansion des menus dans E0694.
5. **Un modèle de navigation n'est construit que dans une étude sur trois.** 12 études n'en ont aucun (E0440,
   E0606, E0651, E0665, E0668, E0681, E0694, E0700, S0154, S0069, S0096, S0099) ; le graphe de navigation au
   clavier est propre à l'équipe USC (6 : E0327, E0391, E0395, E0435, E0624, E0672) ; le graphe d'états ne se
   trouve que dans 3 études (E0174, E0141, E0324), des traces d'actions dans 4 (E0511, E0600, E0649, E0698).
   Aucune étude ne prend l'arbre d'accessibilité dynamique pour modèle.
6. **L'oracle suit le modèle.** Sans modèle, on applique des règles à chaque état atteint (8 : E0174, E0469,
   E0651, E0700, E0141, S0065, S0069, S0099), le plus souvent celles d'un outil statique rejoué (QualWeb,
   axe-core) ; avec un modèle, le défaut devient une propriété du graphe ou de la trace (7 : E0324, E0327,
   E0391, E0395, E0600, E0624, E0672). La comparaison de vues (5 : E0391, E0435, E0668, E0694, E0698) sert au
   focus visible et au reflow.
7. **Les défauts visés sont d'abord ceux du clavier.** Élément inatteignable au clavier : 13 études (E0324,
   E0327, E0435, E0511, E0600, E0606, E0624, E0665, E0668, E0698, S0069, S0096, S0099) ; piège au clavier : 9
   (E0327, E0600, E0606, E0624, E0649, E0665, E0668, E0681, E0698) ; ordre du focus : 9 (E0391, E0395, E0440,
   E0606, E0649, E0665, E0668, E0672, E0698) ; focus invisible : 8 (E0391, E0440, E0624, E0649, E0651, E0665,
   E0668, E0698). Le contenu dynamique non annoncé (4 : E0600, E0649, E0665, S0069), la boîte de dialogue (3 :
   E0395, E0600, E0649), la perte de contenu au reflow (3 : E0435, E0651, E0694) et l'effort de navigation
   (3 : E0324, E0511, E0624) restent peu couverts.
8. **Près d'une étude sur deux ne cite aucun critère de succès** (13 : E0174, E0324, E0469, E0600, E0624,
   E0651, E0700, E0141, S0065, S0154, S0069, S0096, S0099). Parmi les 14 autres, les plus cités sont 2.4.3
   (8 études), 2.1.1 (7) et 2.1.2 (6) ; 4.1.3 n'est cité que par E0649 et E0665. 1.4.10 n'est codé que pour
   E0435 et E0694, mais le reflow est aussi testé par E0651 (à 320 px, sans numéro), par l'outillage de E0606
   et sert à régler le mode compact de E0511.
9. **Le lecteur d'écran est nommé, rarement exécuté.** 13 études disent viser ses utilisateurs, 2 seulement
   en pilotent un (NVDA instrumenté pour E0511, lecteur virtuel Guidepup pour E0665). Des personnes
   handicapées ne participent à une évaluation que dans 3 études (E0391, E0511, E0440), et jamais pour
   mesurer la détection :
   elles valident une notion de défaut (E0391), fixent des stratégies de navigation (E0511) ou sont
   annoncées sans protocole (E0440, source douteuse). Ailleurs elles n'apparaissent qu'en marge : six
   personnes aident à choisir une page dans E0681, des traces d'usage sont réanalysées dans E0600.
10. **Les évaluations sont petites et la vérité terrain vient des auteurs.** Sur les 24 études qui évaluent
    des sujets, la médiane est de 24 pages ou sites, et seules E0624 (216) et E0174 (8 282) dépassent 62 ;
    E0324, S0069 et S0099 n'évaluent rien. 9 études n'ont aucune vérité terrain (E0174, E0324, E0469, E0624,
    E0700, S0065, S0154, S0069, S0099), 11 s'appuient sur une annotation manuelle faite par les auteurs ou
    leurs étudiants (E0327, E0391, E0395, E0435, E0511, E0600, E0649, E0665, E0668, E0672, E0694), 2 seulement
    sur une injection de défauts (E0651, S0096). La précision est rapportée par 13 études, le rappel par 12 ;
    E0600 ne vérifie que ses signalements.
11. **Les outils statiques servent de base de comparaison et manquent les défauts dynamiques.** WAVE, QualWeb,
    axe-core ou Lighthouse obtiennent un rappel nul ou presque sur les pièges au clavier (E0327), les défauts
    de dialogue (E0395), le reflow (E0435, E0694) et cinq critères d'interaction (E0668) ; sur l'ordre du
    focus (E0672), QualWeb est à 0 % et WAVE à 26 % de rappel contre 80 % pour l'outil proposé. Le prix est le temps : 7 min 32 s par page pour E0391, 19,22 min pour E0327, 62 min 55 s pour
    E0435, environ 234 min par site pour E0511, là où un outil statique répond en secondes.
12. **La reproductibilité progresse avec les années sans être acquise.** Code et données sont annoncés avec
    une adresse dans 9 études (E0327, E0511, E0606, E0624, E0651, E0665, E0668, E0672, E0694), toutes de 2021
    ou après et 7 de 2026 (S0096, de 2015, publie ses prototypes et une partie de ses pages mais reste codée
    « partiellement ») ; 10 ne publient qu'une partie (E0324, E0391, E0395, E0435, E0600, E0649, E0681,
    E0700, S0154, S0096) et 8 rien (E0174, E0440, E0469, E0698, E0141, S0065, S0069, S0099). Aucune adresse
    n'a été ouverte pour cette consolidation.
