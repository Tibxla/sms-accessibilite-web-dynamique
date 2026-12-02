# Passe d'analyse : écarts entre relecteurs et consolidation

Troisième lecteur, 2026-12-01. Codages comparés : `tri/analyse-fable-{a,b,c}.tsv` (premier relecteur, versions finales des commits 9925ae7, b95a6f6 et ec93f2a) et `tri/analyse-codex-{a,b,c}.tsv` (second relecteur, GPT). Sortie : `tri/analyse-consolidee.tsv`. Grille : `grille-analyse.md`. Accords recalculés par `python3 recherche/accord-analyse.py`.

## À valider par Thibaud

Portées (toutes les décisions de portée en désaccord) :

1. **E0324**, portée évaluée : « états d'une page », car une exécution réelle est déroulée au passé (fig. 2, p. 6 : 7 états, profil clavier, 3 états inatteignables), sans mesure ni vérification. Alternative : « pas d'évaluation » (Fable).
2. **E0600**, portée évaluée : « états d'une page » (GPT), car rien ne montre une exécution qui change de vue, comme pour E0649 et S0096. Alternative : « parcours » (Fable), plausible avec 30 min d'exploration par site React Router à plusieurs vues (p. 13).
3. **E0624**, portée de l'approche et évaluée : « états d'une page » (Fable), car Krawler explore une page ; les cas d'usage sur plusieurs pages (RQ2) sont rejoués et comptés à la main par les auteurs (p. 6, p. 10). Alternative : « parcours » (GPT).
4. **E0694**, portée de l'approche : « états d'une page » (Fable), car le clic sur un lien sert seulement à relever l'URL d'arrivée et la page d'arrivée n'est pas analysée (p. 7, p. 15). Alternative : « parcours » (GPT).
5. **E0700**, portée évaluée : « non déterminable » (Fable), car le retour d'expérience ne dit pas quels parcours ont tourné ; seul un scénario « typique » est décrit (p. 4). Alternative : « états d'une page » (GPT).

Autres arbitrages où j'hésite vraiment :

6. **E0665**, statuts : « démontré » pour le focus invisible, le contenu au survol, l'erreur de formulaire et le message non annoncé, d'après les verdicts corrects de la figure 8 (p. 12). Réserve : rien ne dit s'ils viennent de pages réelles ; strictement, « visé ».
7. **S0458**, statuts des rôles ARIA et des repères : « visé », car les détections sont confirmées à la main mais seulement en totaux par site, sans distinguer les deux défauts (p. 8). Alternative : « démontré » (GPT).
8. **S0154**, comparaison : « outil statique » (VizAssert, solveur SMT, sur les mêmes pages), mais la comparaison ne porte que sur le temps de preuve de la partie formelle (p. 17). Alternative : « aucune » (GPT).
9. **E0681**, comparaison : « aucune », car l'expert est la référence (« gold reference », p. 6) et les outils agentiques sont les conditions étudiées. Alternative : « autre approche dynamique ; humain » (GPT).
10. **E0694**, comparaison : « même outil sans exploration » gardé, l'ablation faisant perdre 40,08 points de précision (p. 16), bien qu'elle garde des clics. Alternative : retirer la classe (GPT).

## Précision de la grille appliquée à la consolidation

Décidée par l'orchestrateur le 2026-12-01 : quand un défaut n'est trouvé que par une partie non dynamique ou manuelle de l'étude (règles appliquées à la page chargée, preuve SMT, vérification à la main), sa technique est « partie non dynamique ». Ces couples restent dans le fichier et sont exclus de la matrice technique par défaut (`croisements.py` les saute). « Technique non attribuable » reste réservé au cas prévu par la grille, plusieurs techniques dynamiques sans pouvoir dire laquelle détecte : il ne reste que pour l'effort de navigation de E0511. La règle a été appliquée aussi aux couples où les deux relecteurs étaient d'accord (E0624, E0651, S0154), ce qui n'est pas un désaccord. Bilan : 22 couples en « partie non dynamique » (E0624, E0651, E0700, S0096, S0099, S0154, S0458, V0192).

Règles d'arbitrage tenues pour tout le corpus : une liste de critères qu'un outil peut couvrir sans résultat propre reste « visé » ; une catégorie qui fusionne un critère trouvé et un critère manqué est « démontré », avec une note ; une fausse alerte sans détection vraie vaut « échec rapporté » (E0649, E0665) ; « humain » seulement quand des personnes forment un terme de comparaison distinct de la référence (E0391 oui ; E0166, E0174, E0624, E0681, S0458 non) ; un même critère WCAG garde le même libellé d'une étude à l'autre quand les deux relecteurs l'ont codé (2.4.4 « autre (fonction du lien indéterminable en contexte) », 2.5.3 « autre (libellé visible absent du nom accessible) », 1.3.3 « autre (instruction reposant sur une seule caractéristique sensorielle) », 2.4.1 en « effort de navigation »).

## Accords chiffrés (avant consolidation)

| Champ | Accord brut | Kappa de Cohen | Études en désaccord |
|---|---:|---:|---|
| Portée de l'approche | 28/30 (93,3 %) | 0,89 | E0624, E0694 |
| Portée évaluée | 26/30 (86,7 %) | 0,78 | E0324, E0600, E0624, E0700 |

La portée de l'approche n'est plus en désaccord pour E0668 : la version finale de Fable (commit ec93f2a, révisée à l'aveugle) code « états d'une page » comme GPT ; le relevé initial (27/30) portait sur la version précédente.

- **Défauts** (couples technique et défaut, tout libellé « autre (…) » ramené à « autre », toutes études confondues ; mesure : couples communs sur l'union) : 123 couples communs sur 159, soit 77,4 % ; 13 couples chez Fable seule, 23 chez GPT seul.
- **Même défaut, technique différente** : E0511 (effort de navigation); E0511 (élément inatteignable au clavier); E0700 (nom accessible ou étiquette manquant); S0096 (nom accessible ou étiquette manquant); S0096 (rôle ou état ARIA incorrect); S0099 (autre).
- **Statut** sur les couples communs, hors couples « autre » : 99/111, soit 89,2 %. Plusieurs libellés « autre » sous une même technique ne forment qu'un couple, dont le statut n'est pas comparable d'un relecteur à l'autre (E0606, V0197) : ces couples sont exclus. Écarts : E0395 (ordre du focus); E0665 (piège au clavier); E0665 (contraste ou couleur seule); E0665 (contenu au survol ou au focus); E0665 (contenu dynamique non annoncé); E0665 (erreur de formulaire); E0665 (focus invisible); E0700 (erreur de formulaire); S0065 (échecs aux règles dans les états atteints); S0458 (structure et repères); S0458 (rôle ou état ARIA incorrect); V0192 (contenu dynamique non annoncé).
- **Comparaison** : ensemble de classes identique dans 21 études sur 30. Par classe (présence ou absence) :

| Classe | Fable | GPT | Accord | Kappa |
|---|---:|---:|---:|---:|
| outil statique | 14 | 13 | 96,7 % | 0,93 |
| même outil sans exploration | 6 | 6 | 93,3 % | 0,79 |
| autre approche dynamique | 9 | 11 | 93,3 % | 0,85 |
| humain | 2 | 8 | 80,0 % | 0,33 |
| aucune | 9 | 8 | 90,0 % | 0,75 |

Le seul accord faible porte sur « humain » (GPT 8, Fable 2) : GPT comptait comme comparaison humaine les experts qui servent de référence, ce que la grille exclut.

## Répartition consolidée

- Portée de l'approche : états d'une page 17, parcours sur plusieurs pages 8, page isolée 5.
- Portée évaluée : états d'une page 18, page isolée 6, parcours sur plusieurs pages 3, pas d'évaluation 2, non déterminable 1.
- Couples technique, défaut, statut : 185 (démontré 92, visé 82, échec rapporté 11), dont 22 en « partie non dynamique » et 1 en « technique non attribuable ». Ici chaque libellé « autre (…) » compte pour un couple.
- Comparaison (études) : outil statique 14, autre approche dynamique 10, aucune 9, même outil sans exploration 7, humain 3.

## Études en désaccord

Pour chaque étude : les écarts relevés par script (valeurs de chaque relecteur), puis la décision, avec page et citation. Les libellés « autre » sont listés même quand seule leur formulation diffère.

### E0174

- Comparaison : Fable = même outil sans exploration ; GPT = autre approche dynamique + humain + même outil sans exploration

**Décision.** Comparaison : « autre approche dynamique » retenu (GPT), car le simulateur d'interaction est confronté à l'outil de Mesbah et al. sur les événements cliquables déclenchés (même traitement que la couverture d'états de E0624) ; « humain » écarté, l'analyse d'experts validant les résultats de QualWeb (vérité de terrain, section 4.4).

**Appui.** p. 6 : "we verified that all the clickable events, triggered by Mesbah et all tool, were equally triggered by our Interation Simulator" ; p. 5 : "we performed an expert analysis and compared its results with the ones of QualWeb".

### E0324

- Portée évaluée : Fable = pas d'évaluation ; GPT = états d'une page
- Fable seule : autre (modèles d'utilisateurs simulés basse vision et lecteur d'écran) | contraste ou couleur seule | visé
- Fable seule : autre (modèles d'utilisateurs simulés basse vision et lecteur d'écran) | nom accessible ou étiquette manquant | visé
- Fable seule : autre (modèles d'utilisateurs simulés basse vision et lecteur d'écran) | taille de cible ou de texte | visé
- libellé autre, GPT : crawler d'états | autre (état inaccessible à un profil d'utilisateur simulé) | visé

**Décision.** Portée évaluée : « états d'une page » (GPT) plutôt que « pas d'évaluation » : la figure 2 rapporte au passé une exécution réelle (7 états générés par onFocus, onClick, onKeydown, puis le parcours du profil clavier, états 3, 5 et 6 inatteignables), sans mesure ni vérification ; à valider par Thibaud. Défauts : la ventilation de Fable par profil (contraste, taille, étiquette) est gardée, attribuée à la technique « autre (modèles d'utilisateurs simulés basse vision et lecteur d'écran) » de l'extraction ; le libellé générique de GPT (« état inaccessible à un profil d'utilisateur simulé ») la recouvre et n'est pas repris.

**Appui.** p. 6 : "we generated 7 different states, including the initial state, using various events such as onFocus, onClick, and onKeydown. We then crawled the web page by simulating a user with a disability that could only use the keyboard" et "states 3, 5, and 6 are unreachable and thus candidates for violations".

### E0391

- Comparaison : Fable = outil statique ; GPT = humain + outil statique

**Décision.** Comparaison : « humain » retenu (GPT) : en plus de la vérité de terrain annotée, deux utilisateurs du clavier en situation de handicap confrontent sur six pages les défauts trouvés par BAGEL à leur propre expérience (étude qualitative distincte, p. 14-15) ; c'est une confrontation à des utilisateurs au-delà de la référence.

**Appui.** p. 14 : "We included a small user study to gather feedback from two keyboard users with disabilities" ; p. 15 : "These responses verified that what BAGEL identifies as KNFs aligns with issues faced by real-life users".

### E0395

- Statut : navigation au clavier simulée | ordre du focus : Fable = visé ; GPT = démontré
- GPT seul : navigation au clavier simulée | piège au clavier | démontré

**Décision.** Le dialogue impossible à fermer est codé en « piège au clavier » (GPT) : la grille borne « boîte de dialogue » au focus non déplacé, non retenu ou non rendu, et l'article dit que ce dialogue « can trap the keyboard focus » (p. 3) ; précision 40 %, rappel 83 % (tabl. I, p. 9), donc démontré avec échec notable. « Ordre du focus » passe à démontré : l'article définit les défauts non-init comme des échecs du critère 2.4.3 (dialogue non adjacent à son déclencheur dans l'ordre de navigation, p. 3), mesurés à 71 % et 89 %, 71 % et 77 % (tabl. I) ; ce couple recouvre en partie « boîte de dialogue ».

**Appui.** p. 3 : "This modal dialog therefore, remains open and can trap the keyboard focus" ; p. 3 : "dialogs' position in keyboard navigation has to be adjacent to their trigger control in the sequential navigation order" ; p. 9 (tabl. I) : "LOTUS (auto) 71% 89% 71% 77% 70% 90% 40% 83%".

### E0435

- GPT seul : navigation au clavier simulée | élément atteint mais non activable | visé

**Décision.** « élément atteint mais non activable » ajouté en « visé » (GPT) : l'approche teste explicitement l'activabilité au clavier (condition deux, p. 7), sans résultat propre à ce défaut.

**Appui.** p. 7 : "Condition Two – Actionability. The second condition for an interactive element v to be accessible is for it to be actionable through the keyboard".

### E0511

- Fable seule : lecteur d'écran piloté | effort de navigation | visé
- GPT seul : navigation au clavier simulée | effort de navigation | démontré
- GPT seul : navigation au clavier simulée | élément inatteignable au clavier | démontré

**Décision.** « élément inatteignable au clavier » attribué aux deux techniques (GPT) : le tableau I sépare la stratégie Tab (85 vrais sur 90, navigation au clavier simulée) des touches rapides et de la flèche bas du lecteur d'écran ; « effort de navigation » reste « visé » (Fable : le nombre de frappes est mesuré par stratégie, aucun défaut d'effort n'est signalé ni vérifié) et passe en « technique non attribuable », la mesure portant à la fois sur Tab et sur les stratégies du lecteur d'écran.

**Appui.** p. 7 : "Unlocatable (Tab): Focusable elements skipped during Tab navigation" ; p. 9 (tabl. I) : Tab 85 vrais sur 90 ; p. 8 : "Quick Navigation was the most efficient, with a median of 28.5 keypresses, followed by Tab with 41.5".

### E0600

- Portée évaluée : Fable = parcours sur plusieurs pages ; GPT = états d'une page
- GPT seul : navigation au clavier simulée | alternative textuelle | visé
- GPT seul : navigation au clavier simulée | effort de navigation | visé
- libellé autre, Fable : navigation au clavier simulée | autre (liens locaux redondants vers la même destination) | visé
- libellé autre, Fable : navigation au clavier simulée | autre (élément masqué restant focalisable) | visé
- libellé autre, GPT : navigation au clavier simulée | autre (focus sur un élément masqué aux technologies d'assistance) | visé
- libellé autre, GPT : navigation au clavier simulée | autre (option ou cellule active qui ne se déplace pas avec les flèches) | visé

**Décision.** Portée évaluée : « états d'une page » (GPT), à valider par Thibaud : aucun passage ne montre une exécution qui change de vue et les trois cas montrés (fig. 5, p. 17) restent dans une vue ; « parcours sur plusieurs pages » (Fable) reste plausible, l'exploration aléatoire durant 30 min par site sur des applications React Router à plusieurs vues alors que seuls les outils statiques sont dits limités à la première page (p. 13). Même traitement que E0649 et S0096, codés « états d'une page » par les deux relecteurs faute de passage de page exercé. Défauts : « alternative textuelle » (L1-01 « No alt text, label, or accessible name ») et « effort de navigation » (lien d'évitement L1-04, lien local dédoublé L1-06) ajoutés en visé (GPT) ; l'« autre » de Fable sur les liens redondants entre donc dans l'effort ; « élément masqué restant focalisable » réunit les deux libellés de L2-04 ; l'« autre » de GPT sur l'option ou la cellule active n'est pas repris, Fable ayant rattaché L2-05, L2-08 et L2-09 à « rôle ou état ARIA incorrect » et à « élément atteint mais non activable », codés par les deux.

**Appui.** p. 13 : "For static checkers, we ran them on the first page of each website" et "For A11yLTLNav, we run three trials of 30-minutes each" ; p. 29 (tabl. 10) : "No alt text, label, or accessible name", "No skip link past the navigation" ; p. 31 : "L1-06 A local image/text pair for the same destination should be exposed as one navigation opportunity".

### E0606

- GPT seul : agent fondé sur un LLM | effort de navigation | visé
- GPT seul : agent fondé sur un LLM | élément atteint mais non activable | visé
- libellé autre, Fable : agent fondé sur un LLM | autre (ordre de lecture du contenu) | démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (ordre de lecture incohérent) | démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (fonction du lien indéterminable en contexte) | démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (libellé visible absent du nom accessible) | échec rapporté
- libellé autre, GPT : agent fondé sur un LLM | autre (média temporel sans solution de remplacement, sous-titres ou audiodescription) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (instruction fondée uniquement sur une caractéristique sensorielle) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (orientation d'affichage imposée) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (finalité d'un champ non identifiable par programme) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (son automatique sans commande) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (texte présenté sous forme d'image) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (perte de contenu ou de fonction après modification de l'espacement du texte) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (raccourci à caractère unique impossible à désactiver, remapper ou restreindre au focus) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (limite de temps non ajustable) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (clignotements au-delà du seuil autorisé) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (geste de pointage complexe ou de glissement sans alternative simple) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (langue de la page ou d'un passage non déterminable) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (opération engageante sans vérification, confirmation ni possibilité d'annulation) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (erreur de syntaxe du balisage) | visé

**Décision.** Les critères mis en œuvre sans cas positif (25, déduits de l'inventaire p. 9) sont « visé » par la règle des listes de critères : on garde l'union des deux codages (effort de navigation pour 2.4.1, élément atteint mais non activable pour 2.1.1, libellés « autre » de GPT pour les critères hors vocabulaire). 2.4.4 et 2.5.3 reçoivent leurs propres libellés « autre » (GPT : 4/4 démontré, 0/1 échec rapporté) ; « nom accessible » reste démontré par 3.3.2 et 2.4.6. Un seul libellé pour l'ordre de lecture (1.3.2).

**Appui.** p. 9 : "The eleven WCAG 2.1 A/AA criteria without workers are 2.4.5, 2.4.7, 2.5.2, 2.5.4, 3.2.1–3.2.4, 3.3.1, 3.3.3, and 4.1.3" et "The primary benchmark evaluates all 40 implemented criteria but contains positive reference cases for only 15".

### E0624

- Portée de l'approche : Fable = états d'une page ; GPT = parcours sur plusieurs pages
- Portée évaluée : Fable = états d'une page ; GPT = parcours sur plusieurs pages
- Fable seule : navigation au clavier simulée | changement de contexte inattendu | démontré
- Comparaison : Fable = autre approche dynamique ; GPT = autre approche dynamique + humain

**Décision.** Portée : « états d'une page » pour les deux champs (Fable), à valider par Thibaud : Krawler explore une page sous test (algorithme 1, p. 3-4) et les crawlers sont configurés « to remain on the initial page » (p. 8) ; les cas d'usage de plusieurs pages de RQ2 sont rejoués et comptés à la main par les auteurs en suivant les graphes KER (p. 6, p. 10). « Changement de contexte inattendu » gardé (Fable) : listes déroulantes qui naviguent au changement, constatées sur les sujets (p. 9). « Humain » écarté : les clics de souris sont comptés par les auteurs, ce n'est ni un audit ni une confrontation à des utilisateurs. Focus invisible : « partie non dynamique » remplace « technique non attribuable » quand le défaut n'est trouvé que par une partie non dynamique ou manuelle de l'étude (précision de la grille du 2026-12-01) ; ces couples sont exclus de la matrice technique par défaut.

**Appui.** p. 3 : "whenever a UI state changes [...] Krawler continues modeling keyboard navigation within the new state" ; p. 6 : "For PNC navigation, we manually completed each use case and recorded the number of mouse clicks" et "we replicated the use case [...] by following the sequence of Tab-labeled intra-state edges in the KER graph" ; p. 9 : "most drop-downs triggered unintended navigation (e.g., switching languages) due to default onChange handlers" ; p. 5 : "We manually examined these cases and found five web pages where the Tab key navigated inside the submenu, but the focus was invisible".

### E0649

- Fable seule : agent fondé sur un LLM | changement de contexte inattendu | échec rapporté
- Fable seule : agent fondé sur un LLM | contenu en mouvement | échec rapporté
- Fable seule : agent fondé sur un LLM | élément inatteignable au clavier | échec rapporté
- libellé autre, Fable : agent fondé sur un LLM | autre (navigation et identification incohérentes d'une page à l'autre) | échec rapporté
- libellé autre, Fable : agent fondé sur un LLM | autre (délais et interruptions) | échec rapporté
- libellé autre, Fable : agent fondé sur un LLM | autre (gestes de pointeur et glisser-déposer) | visé
- libellé autre, Fable : agent fondé sur un LLM | autre (médias temporels : sous-titres, audiodescription) | visé

**Décision.** Les couples présents chez Fable seule sont gardés, appuyés sur les tableaux VI et VII (p. 9) : 2.1.1 et 2.1.3 (0 vrai positif, 1 et 3 échecs attendus) et 3.2.1 (0 sur 1, 2 fausses alertes) en échec rapporté ; familles animation, délais et cohérence à 0 % d'exactitude (cohérence 0 sur 3) en échec rapporté ; gestes et médias sans échec attendu en visé.

**Appui.** p. 9 (tabl. VI) : "Animation/flashing 3 51 0 0.0% 0/0", "Timing/interruption 4 68 0 0.0% 0/0", "Consistency/navigation 3 51 0 0.0% 0/3" ; p. 9 : "It currently struggles with animation, timing, and consistency criteria".

### E0651

- libellé autre, Fable : technique non attribuable | autre (interligne trop serré) | démontré
- libellé autre, GPT : technique non attribuable | autre (interligne insuffisant) | démontré

**Décision.** « partie non dynamique » remplace « technique non attribuable » quand le défaut n'est trouvé que par une partie non dynamique ou manuelle de l'étude (précision de la grille du 2026-12-01) ; ces couples sont exclus de la matrice technique par défaut. Un seul libellé pour l'interligne.


### E0665

- Statut : agent fondé sur un LLM | contenu au survol ou au focus : Fable = visé ; GPT = démontré
- Statut : agent fondé sur un LLM | contraste ou couleur seule : Fable = visé ; GPT = démontré
- Statut : agent fondé sur un LLM | erreur de formulaire : Fable = visé ; GPT = démontré
- Statut : agent fondé sur un LLM | focus invisible : Fable = visé ; GPT = démontré
- Fable seule : agent fondé sur un LLM | nom accessible ou étiquette manquant | démontré
- Statut : agent fondé sur un LLM | piège au clavier : Fable = visé ; GPT = échec rapporté
- Statut : lecteur d'écran piloté | contenu dynamique non annoncé : Fable = visé ; GPT = démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (finalité du lien indéterminable en contexte) | démontré

**Décision.** Statuts à valider par Thibaud : les résultats sont donnés par catégorie (fig. 5, p. 7), mais la figure 8 (p. 12) montre des verdicts FAIL corrects pour 2.4.7, 1.4.13, 3.3.1 et 4.1.3, présentés comme exemples d'exécution ; je les code démontré (GPT) en tenant ces exemples pour des cas montrés, ce que la grille admet, sans certitude qu'ils viennent des pages réelles plutôt que des cas de test. 1.4.1 reste visé (seul exemple : un cas du jeu de test, fig. 3, p. 6). Piège au clavier en échec rapporté : la figure 8 montre un faux FAIL et aucune détection vraie (même traitement que E0649). 2.4.4 passe de « nom accessible » (Fable) au libellé « autre (fonction du lien indéterminable en contexte) », aucun autre critère de nom n'étant au tableau 1.

**Appui.** p. 12 (fig. 8) : "Illustrative examples of InterA11y's correct and incorrect judgments", verdicts corrects "The link receives keyboard focus with no visible indicator", "The overlapping submenu remains visible after Escape", "An icon marks the date error without a text description", "The message appears but is not announced" ; faux positif "The focus-retention rule flags a keyboard trap" ; p. 7 : "InterA11y detects 52.7% of errors at an FDR of only 8.8%".

### E0668

- libellé autre, Fable : agent fondé sur un LLM | autre (changement de langue d'un passage non indiqué) | démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (langue d'un passage non indiquée ou erronée) | démontré

**Décision.** Un seul libellé pour la langue d'un passage.


### E0681

- libellé autre, Fable : agent fondé sur un LLM | autre (information portée par une seule caractéristique sensorielle) | démontré
- libellé autre, Fable : agent fondé sur un LLM | autre (sous-titres, audiodescription ou langue des signes absents des vidéos) | démontré
- libellé autre, Fable : agent fondé sur un LLM | autre (contenu qui flashe plus de trois fois par seconde) | échec rapporté
- libellé autre, GPT : agent fondé sur un LLM | autre (sous-titrage des vidéos préenregistrées) | démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (audiodescription absente) | démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (interprétation en langue des signes absente) | démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (instruction reposant sur une seule caractéristique sensorielle) | démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (plus de trois flashs par seconde) | échec rapporté
- Comparaison : Fable = aucune ; GPT = autre approche dynamique + humain

**Décision.** Comparaison : « aucune » (Fable) : l'expert humain est la référence (« gold reference », p. 6) contre laquelle précision et rappel sont calculés ; chatbots, navigateurs agentiques et systèmes multi-agents sont les conditions étudiées, pas une approche comparée à une autre ; à valider par Thibaud. Libellés « autre » ramenés à un par défaut ; les trois critères vidéo restent sous un libellé, tous démontrés chez les deux relecteurs.

**Appui.** p. 5 : "Baseline - Control: involves a human expert performing tasks" ; p. 6 : "will be considered as the 'gold reference' for the following steps".

### E0694

- Portée de l'approche : Fable = états d'une page ; GPT = parcours sur plusieurs pages
- Comparaison : Fable = autre approche dynamique + même outil sans exploration + outil statique ; GPT = autre approche dynamique + outil statique

**Décision.** Portée de l'approche : « états d'une page » (Fable), à valider par Thibaud : le clic sur un lien sert seulement à relever l'URL d'arrivée pour apparier une fonctionnalité entre les deux rendus, la page étant rechargée avant chaque widget (p. 7, p. 15) ; la page d'arrivée n'est pas analysée. Comparaison : « même outil sans exploration » retenu (Fable) : l'ablation « No Exploration » retire défilement et expansion des menus et quantifie le gain (précision moins 40,08 points, p. 16), bien qu'elle garde les clics d'extraction des fonctionnalités.

**Appui.** p. 7 : "ReFLAIR compares the destination URLs after removing query parameters and retaining only the base URL" ; p. 15 : "the page is refreshed and allowed up to 20 seconds to fully load and display the widget" ; p. 16 : "When the exploration stage is completely removed, precision drops substantially by 40.08%".

### E0700

- Portée évaluée : Fable = non déterminable ; GPT = états d'une page
- Statut : rejeu ou parcours scripté | erreur de formulaire : Fable = visé ; GPT = démontré
- GPT seul : technique non attribuable | nom accessible ou étiquette manquant | démontré

**Décision.** Portée évaluée : « non déterminable » (Fable), à valider par Thibaud : la section Outcome rapporte des effets sans dire quels parcours ont été exécutés ; le seul parcours détaillé est un scénario « typique » (p. 4). Erreur de formulaire : visé (Fable), le cas du scénario typique n'étant pas une détection rapportée sur une page identifiée. Nom accessible manquant trouvé dans Storybook, hors du parcours : « partie non dynamique » remplace « technique non attribuable » quand le défaut n'est trouvé que par une partie non dynamique ou manuelle de l'étude (précision de la grille du 2026-12-01) ; ces couples sont exclus de la matrice technique par défaut. Statut visé : aucune instance n'est rapportée.

**Appui.** p. 3 : "Missing accessible names and labels [...] which were found during Storybook validation checks" ; p. 4 : "we describe a typical feature development scenario".

### E0166

- GPT seul : crawler d'états | contraste ou couleur seule | visé
- GPT seul : crawler d'états | taille de cible ou de texte | visé
- libellé autre, GPT : crawler d'états | autre (police de caractères inadaptée à la télévision) | visé
- Comparaison : Fable = même outil sans exploration ; GPT = humain + même outil sans exploration

**Décision.** Contraste, taille et police ajoutés en visé (GPT) : les recommandations de télévision mises en œuvre portent sur « colours and contrast » et « font family » (p. 11) et les profils prévoient l'agrandissement (p. 14), sans résultat isolé. « Humain » écarté : l'analyse d'experts valide le rapport automatique (« in general the reports are similar », p. 15), c'est la vérité de terrain.

**Appui.** p. 11 : "Those that do not overlap consider: colours and contrast, ensure that text and graphics appear within the area of the screen, that can be clearly seen, avoid scrolling, font family" ; p. 15 : "a comparison between the expert analysis and the results obtained via automated evaluation points out that in general the reports are similar".

### S0065

- Statut : crawler d'états | échecs aux règles dans les états atteints : Fable = visé ; GPT = démontré

**Décision.** Statut « visé » (Fable) : les échecs relevés dans les états (plus 4 % par page) ne sont ni vérifiés ni détaillés (p. 3), aucune détection vraie n'est rapportée.

**Appui.** p. 3 : "the number of fails increased an average of 4% per page, comparing with its initial values for the page".

### S0154

- libellé autre, Fable : rendu multi-tailles | autre (liens hors de la zone atteignable par défilement) | visé
- libellé autre, Fable : technique non attribuable | autre (lignes de plus de 80 caractères) | démontré
- libellé autre, Fable : technique non attribuable | autre (texte sur image) | visé
- libellé autre, Fable : technique non attribuable | autre (éléments destinés au lecteur d'écran placés hors écran) | visé
- libellé autre, GPT : rendu multi-tailles | autre (lien hors de la zone accessible par défilement) | visé
- libellé autre, GPT : technique non attribuable | autre (ligne de texte de plus de 80 caractères) | démontré
- libellé autre, GPT : technique non attribuable | autre (texte superposé à une image) | visé
- libellé autre, GPT : technique non attribuable | autre (élément destiné au lecteur d'écran mal positionné) | visé
- Comparaison : Fable = outil statique ; GPT = aucune

**Décision.** « partie non dynamique » remplace « technique non attribuable » quand le défaut n'est trouvé que par une partie non dynamique ou manuelle de l'étude (précision de la grille du 2026-12-01) ; ces couples sont exclus de la matrice technique par défaut. Comparaison : « outil statique » (Fable), à valider par Thibaud : VizAssert vérifie la page par solveur SMT sans l'exécuter et la comparaison porte sur les mêmes pages, mais seulement sur le temps de preuve de la partie formelle, les tests exécutés dans Firefox étant exclus (p. 17) ; repli : « aucune ».

**Appui.** p. 17 : "the Troika results do not include the time to run random tests" ; p. 21 : "VizAssert uses an SMT solver to produce a sound guarantee that a web page satisfies a page theorem".

### S0096

- GPT seul : rejeu ou parcours scripté | nom accessible ou étiquette manquant | démontré
- GPT seul : rejeu ou parcours scripté | rôle ou état ARIA incorrect | démontré
- Fable seule : technique non attribuable | nom accessible ou étiquette manquant | démontré
- Fable seule : technique non attribuable | rôle ou état ARIA incorrect | démontré
- libellé autre, Fable : navigation au clavier simulée | autre (cas d'usage clavier du modèle d'interaction ARIA du widget non implémentés) | démontré
- libellé autre, GPT : navigation au clavier simulée | autre (raccourci clavier prévu pour les onglets non implémenté) | démontré

**Décision.** « partie non dynamique » remplace « technique non attribuable » quand le défaut n'est trouvé que par une partie non dynamique ou manuelle de l'étude (précision de la grille du 2026-12-01) ; ces couples sont exclus de la matrice technique par défaut. Rôles ARIA et textes des onglets sont lus par la phase de vérification initiale d'aria-check, « conducted with no use of disabled user interaction model » (p. 19). Un seul libellé pour les cas d'usage clavier de l'onglet.

**Appui.** p. 19 : "The setup verification phase is conducted with no use of disabled user interaction model".

### S0099

- GPT seul : rejeu ou parcours scripté | contraste ou couleur seule | visé
- GPT seul : technique non attribuable | alternative textuelle | visé
- libellé autre, Fable : rejeu ou parcours scripté | autre (exigences sémantiques de compréhension, jugées par le testeur : libellé du bouton, champ de recherche visible) | visé
- libellé autre, GPT : technique non attribuable | autre (consigne ou action incompréhensible pour le persona) | visé

**Décision.** Contraste ajouté en visé (GPT), cité parmi les préférences vérifiées par conformité (p. 7). L'alternative textuelle et les exigences de compréhension sont jugées par le testeur humain (p. 5, p. 8) : « partie non dynamique » remplace « technique non attribuable » quand le défaut n'est trouvé que par une partie non dynamique ou manuelle de l'étude (précision de la grille du 2026-12-01) ; ces couples sont exclus de la matrice technique par défaut. Un seul libellé pour l'exigence de compréhension.

**Appui.** p. 5 : "For the cases where human judgment is required, e.g., verification for an image's alternative text, the system should hold the execution of the Blueprint" ; p. 7 : "a specific contrast ratio that can be mapped to WCAG criteria" ; p. 8 : "the tester confirms that the corresponding semantic requirement is met".

### S0458

- Statut : crawler d'états | rôle ou état ARIA incorrect : Fable = visé ; GPT = démontré
- Statut : technique non attribuable | structure et repères : Fable = visé ; GPT = démontré
- Comparaison : Fable = aucune ; GPT = humain

**Décision.** Statuts « visé » (Fable), à valider par Thibaud : le tableau 3 (p. 8) donne des totaux par site, tous confirmés à la main, sans distinguer rôles de repère et rôles tree ; l'exemple détaillé (fig. 4 et 6, p. 7) est une page de démonstration. Comparaison : « aucune » (Fable) : l'évaluation manuelle du code source est la référence qui sert à vérifier les signalements. Repères : « partie non dynamique » remplace « technique non attribuable » quand le défaut n'est trouvé que par une partie non dynamique ou manuelle de l'étude (précision de la grille du 2026-12-01) ; ces couples sont exclus de la matrice technique par défaut.

**Appui.** p. 8 : "all assertions in the modification requirements by the system evaluation are included in the assertions detected by the manual evaluation" ; p. 7 : "The manual evaluation determines whether the accessibility guidelines are applied to the target Websites".

### V0192

- Statut : lecteur d'écran piloté | contenu dynamique non annoncé : Fable = démontré ; GPT = visé
- GPT seul : technique non attribuable | changement de contexte inattendu | démontré
- GPT seul : technique non attribuable | effort de navigation | démontré
- GPT seul : technique non attribuable | taille de cible ou de texte | démontré
- libellé autre, Fable : agent fondé sur un LLM | autre (images de texte) | démontré
- libellé autre, Fable : agent fondé sur un LLM | autre (objectif des liens et titre de page) | démontré
- libellé autre, Fable : agent fondé sur un LLM | autre (information portée par une seule caractéristique sensorielle) | démontré
- libellé autre, Fable : technique non attribuable | autre (critères décidés par les seuls vérificateurs déterministes sur la page chargée : 1.3.5, 1.4.4, 1.4.12, 2.2.1, 2.4.1) | démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (image de texte) | démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (objectif de lien ambigu) | démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (instruction reposant sur une seule caractéristique sensorielle) | démontré
- libellé autre, GPT : technique non attribuable | autre (libellé visible absent du nom accessible) | démontré
- libellé autre, GPT : technique non attribuable | autre (espacement du texte imposé) | démontré
- libellé autre, GPT : technique non attribuable | autre (finalité du champ de saisie non identifiable) | démontré
- Comparaison : Fable = outil statique ; GPT = même outil sans exploration + outil statique

**Décision.** Le contenu dynamique non annoncé passe à visé (GPT) : la rubrique « Automatic update notification » est rangée sous 4.1.2 (tabl. 5, p. 7), dont le résultat agrège plusieurs rubriques (tabl. 6, p. 8), et 4.1.3 est exclu du corpus (p. 4). Les six critères tranchés par le seul composant déterministe (1.3.5, 1.4.4, 1.4.12, 2.1.1, 2.2.1, 2.4.1, p. 6) et les règles de rôle ARIA : « partie non dynamique » remplace « technique non attribuable » quand le défaut n'est trouvé que par une partie non dynamique ou manuelle de l'étude (précision de la grille du 2026-12-01) ; ces couples sont exclus de la matrice technique par défaut. Ils sont ventilés comme chez GPT (2.2.1 en « limite de temps non ajustable » plutôt qu'en changement de contexte). 2.5.3 a une rubrique de l'agent (S14, A2) : attribué à l'agent. Comparaison : « même outil sans exploration » retenu (GPT) : le composant déterministe du système, formé de QualWeb, axe-core et IBM Equal Access appliqués à la page chargée (p. 6), donne 53,0 % de rappel et 98,4 % de précision, contre 99,1 % et 91,2 % avec l'agent (p. 8) ; l'écart mêle jugement du LLM et interaction, comme les ablations retenues pour E0665 et E0694.

**Appui.** p. 6 : "We combine three deterministic checkers: QualWeb, axe-core, and IBM Equal Access" et "deciding 53.0% of expected failures at 98.4% precision" ; p. 8 : "the LLM agent increases recall from 53.0% to 99.1%, while precision decreases from 98.4% to 91.2%" ; p. 6 : "The remaining six criteria (1.3.5, 1.4.4, 1.4.12, 2.1.1, 2.2.1, and 2.4.1) are handled entirely by the deterministic component" ; p. 7 (tabl. 5) : "4.1.2 Accessible name adequacy", "Automatic update notification", "2.5.3 Label inside name S14 A2" ; p. 4 : "4.1.3 Status Messages" exclu ("no published ACT rules") ; p. 8 (tabl. 6) : couverture complète pour 18 critères.

### V0197

- GPT seul : agent fondé sur un LLM | effort de navigation | démontré
- libellé autre, Fable : agent fondé sur un LLM | autre (défauts d'accessibilité cognitive d'une grille de 46 lignes, dont commande à flèche inversée et formulaire d'inscription de 34 champs) | démontré
- libellé autre, Fable : rendu multi-tailles | autre (mise en page inutilisable sur mobile) | démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (flèches de pagination inversées) | démontré
- libellé autre, GPT : rendu multi-tailles | autre (mise en page inutilisable sur mobile) | démontré
- libellé autre, GPT : agent fondé sur un LLM | autre (encombrement visuel) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (appels à l'action contradictoires) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (compte à rebours au paiement) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (partage de données précoché) | visé
- libellé autre, GPT : agent fondé sur un LLM | autre (absence de mode sombre) | visé

**Décision.** Les libellés « autre » sont détaillés comme chez GPT : les exemples nommés du site A (flèche inversée, formulaire de 34 champs, mise en page mobile) sont démontrés par le rappel intégral de Kimi K3 (38 sur 38, p. 4), le formulaire de 34 champs allant en « effort de navigation » ; les défauts des sites B et C (compte à rebours, partage précoché, absence de mode sombre) et les exemples du résumé (encombrement, appels à l'action contradictoires) restent visés, les résultats y étant agrégés. Le libellé global de Fable est remplacé par ce détail.

**Appui.** p. 3 : "19 require some form of user interaction, navigation, or comparison of screen size (such as a reversed arrow control, a 34-field registration form, and a layout that does not work on mobile devices)" ; p. 4 : "a 28-field checkout with a countdown and pre-ticked data sharing" et "Kimi K3 was able to identify all 38 verifiable violations on Site A".

## Corrections après relecture critique (2026-12-01)

Source : `rapport-6-decembre/critique-astra-final.md` (défauts 1, 3, 4, 8 et contrôle chiffré). Chaque affirmation du critique a été vérifiée sur le PDF primaire avant correction. Ces changements sont **à valider par Thibaud**, avec les dix arbitrages listés en tête de ce fichier. Aucun des dix points n'est modifié : le défaut 2 de la critique ne cite les points 2 et 3 (E0600, E0624, portées) que pour une lecture de sensibilité, et le point 9 (E0681) porte sur la comparaison, pas sur le statut du piège. Un seul point est touché de biais, le point 10 (E0694) : la classe « même outil sans exploration » reste telle quelle, mais l'appui cité en tête de ce fichier, « 40,08 points de précision », devient « -40,08 % dans la notation des auteurs », le tableau 4 ne donnant pas de score absolu (contrôle chiffré de la critique).

### Statuts et techniques (`analyse-consolidee.tsv`, colonne `defauts_statut`)

| Étude | Couple | Ancienne valeur | Nouvelle valeur | Page et citation |
|---|---|---|---|---|
| E0681 | agent fondé sur un LLM, piège au clavier | démontré | échec rapporté (repli possible : visé) | p. 3 : "a pilot was performed running the tasks on ChatGPT 5.2, Claude Sonnet 4.5, and Gemini 3" ; p. 8 : "The browsers also failed to verify whether the selected pages contained keyboard traps (2.1.2)" ; p. 9 : "Gemini 3 was able to identify correctly keyboard traps on URL11" puis "there is a need for a human to verify whether the GenAI tool is reporting a keyboard trap based on the real inspection of the UI or on information regarding libraries used in the Web page". La bonne réponse vient d'un agent conversationnel du pilote, et rien n'établit qu'elle sort d'un parcours au clavier. |
| E0624 | piège au clavier, démontré | technique « navigation au clavier simulée » | technique « partie non dynamique » (hors matrice) | p. 6 : "For 11 subjects (5%) that we excluded from Figure 2 due to navigation failures, we manually analyzed their keyboard issues. We found five UIs where the keyboard cursor became stuck". Krawler révèle un blocage ; le diagnostic « piège » est manuel. |
| E0649 | agent fondé sur un LLM, contenu en mouvement | échec rapporté | visé | p. 9, tabl. VI : "Animation/flashing 3 51 0 0.0% 0/0" (aucun échec attendu) ; aucun critère de la famille au tabl. VII, qui réunit les critères avec échec attendu ou prédit. |
| E0649 | agent fondé sur un LLM, autre (délais et interruptions) | échec rapporté | visé | p. 9, tabl. VI : "Timing/interruption 4 68 0 0.0% 0/0" ; même absence au tabl. VII. |

Inchangés après vérification : E0649, cohérence entre pages, reste « échec rapporté » (tabl. VI : 0/3 ; tabl. VII : 3.2.3, 0 sur 1, et 3.2.4, 0 sur 2 ; aucun cas attendu pour 3.2.6) ; E0649, piège au clavier et erreur de formulaire, restent « échec rapporté » au titre de la fausse alerte (tabl. VII : 2.1.2, 1 échec prédit pour 0 attendu ; 3.3.1, 3 pour 0) ; E0606, piège au clavier, reste « démontré » (2 couples page et critère sur 2, p. 15), en notant que l'unité est le couple page et critère et non l'instance (p. 9 : "This score does not require identifying the same image as the report").

Non traité : les autres couples « démontré » de E0681 (alternative textuelle, caractéristique sensorielle, médias) reposent sur la figure 3, qui agrège les conditions. La critique ne les vise pas ; ils restent tels quels et mériteraient la même vérification.

### Autres cellules

| Étude | Champ | Ancienne valeur | Nouvelle valeur | Page et citation |
|---|---|---|---|---|
| E0694 | `comparaison_resultat` | « perd 40,08 points […] gagne 3,28 points » | « variation publiée de -40,08 % […] +3,28 %, sans score absolu de la configuration réduite » | p. 16, tabl. 4 : "No Exploration -40.08% +3.28%". L'unité en points n'est pas établie par ce tableau. |
| E0672 | `comparaison_resultat` | « la détection prenant 1 à 2 s pour tous » | détection 1 s (LYNX, WAVE) et 2 s (QualWeb) ; total par page de LYNX : 41 + 58 + 1 = 100 s | p. 9, tabl. II : "Modeling - KFG Avg. 00:41", "Modeling - C-Tree Avg. 00:58", "Detection Avg. 00:01 00:01 00:02 00:01" (LYNX, BAGEL, QualWeb, WAVE). |
| S0065 | unité des sujets (dictionnaire `UNITES` de `nombres-rapport-final.py`, pas le TSV) | pages | sites ou applications | p. 3 : "Our evaluation observed a total of 50 Web applications". |

### Critères WCAG : fichier complémentaire

`extraction-consolidee.tsv` n'est pas modifié. `tri/wcag-niveaux-complement.tsv` (62 lignes) ajoute, pour trois études, la distinction entre numéro relevé par l'extraction, critère mis en œuvre et critère avec au moins un cas positif dans le banc.

- **E0606** : l'extraction relève les 15 critères avec cas positif ; l'article en met 40 en œuvre (p. 9 : "The implementation contains 40 workers […] one addresses WCAG 2.2 criterion 2.5.7" et "The eleven WCAG 2.1 A/AA criteria without workers are 2.4.5, 2.4.7, 2.5.2, 2.5.4, 3.2.1 [à] 3.2.4, 3.3.1, 3.3.3, and 4.1.3"). Les 25 autres sont notés « mis en œuvre ». Onze sont dans la liste des 28 critères à l'exécution : 1.3.4, 1.4.2, 1.4.4, 1.4.10, 1.4.12, 1.4.13, 2.1.4, 2.2.1, 2.5.1, 2.5.7, 3.3.4.
- **E0649** : des 21 critères relevés, 10 ont un échec attendu au tableau VII (« cas positif ») ; les 11 autres restent « relevé », sans cas positif dans le banc (dont 3.2.6, 2.5.7, 3.3.7 et 3.3.8).
- **E0698** : « 2.4.11 » suit une numérotation provisoire et désigne l'apparence du focus (p. 5 : "WCAG 2.4.11 Focus Appearance (Minimum)"), pas le critère final « Focus non masqué ».

Effet sur la liste des 28 : 22 critères relevés (inchangé), 27 relevés ou mis en œuvre, 2.5.2 seul sans prise en charge documentée dans ce relevé. Le niveau n'a pas été recherché pour les onze autres études qui citent un critère.

### Effectifs après corrections

- Couples : 185 (démontré 91, visé 84, échec rapporté 10), dont 23 en « partie non dynamique » (démontré 16, visé 7) et 1 en « technique non attribuable ». Avant : 92, 82, 11 ; 22.
- Occurrences dynamiques : 162 (75, 77, 10) ; 161 dans les sept colonnes de technique (75, 76, 10) ; 137 contributions aux cases après regroupement des « autre » (70, 57, 10).
- Piège au clavier : clavier simulé 4/0/2 (avant 5/0/2), agent 1/3/0 (avant 2/2/0), ligne 5/3/2 (avant 7/2/2). Contenu en mouvement, agent : 2/0/1 (avant 2/1/0).
- Échecs rapportés : 10 couples dans 4 études (E0606, E0649, E0665, E0681), contre 11.
- Sujets : 13 études en pages (médiane 24), 11 en sites ou applications (médiane 10 ; 14,5 sans E0700). Avant : 14 et 30,5, 10 et 6,5.
- Temps par page aux deux outils : 5 études (E0327, E0391, E0435, E0668, E0672), rapport de 9,61 à 3 775. Avant : 4 études, mêmes bornes.

Les marges des études distinctes ne changent pas (12/0/4, 7/4/5, 21/4/19), ni les accords avant consolidation. Commandes : `python3 recherche/croisements.py`, puis `python3 rapport-6-decembre/brouillons/nombres-rapport-final.py analyse`.

## Validation par Thibaud (2026-12-02)

Thibaud valide les dix arbitrages selon les recommandations de l'orchestrateur, et les huit corrections après relecture critique. Un seul changement par rapport au fichier consolidé : **arbitrage 6, E0665**, focus invisible, contenu au survol ou au focus, erreur de formulaire (agent) et contenu dynamique non annoncé (lecteur d'écran piloté) passent de « démontré » à **« visé »** : la figure 8 (p. 12) montre des verdicts corrects sans dire s'ils viennent de pages réelles, et la grille exige une détection vraie sur une vraie page. Les neuf autres arbitrages gardent la valeur consolidée.
