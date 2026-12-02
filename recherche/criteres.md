# Critères de sélection des études

Matière du §3.4 du mémoire et de la première note du rapport à date de R&D 1 (2026-11-23).
Version du **2026-11-08**, décisions de Thibaud comprises (préprints gardés, Codex second relecteur).

Règles d'écriture, d'après Petersen 2015 (§5.1.2) et la page « Protocole d'un SMS » du hub :
une phrase par critère, chacun décidable sur le titre, le résumé ou les métadonnées (le texte
intégral seulement en dernière passe), chacun rattaché à une question de recherche. **Pas
d'exigence d'évaluation empirique** : dans une carte, elle effacerait les travaux récents, ceux
qui intéressent le plus ce sujet.

## Critères d'inclusion

Une étude est incluse si elle remplit **tous** ces critères.

| N° | Critère | Rattaché à |
|---|---|---|
| **I1** | Elle propose, met en œuvre ou évalue une **approche automatisée** (technique, outil, cadre) qui vérifie ou mesure l'accessibilité d'une application ou d'une page web **en l'exécutant** : exploration de ses états, interaction simulée (clavier, lecteur d'écran, agent), construction d'un modèle de sa navigation à l'exécution. | QR1 |
| **I2** | L'accessibilité visée est celle des **personnes handicapées** (WCAG, EN 301 549, RGAA, technologies d'assistance), et non la disponibilité ou la joignabilité d'un service. | QR2 |
| **I3** | C'est une **étude primaire complète** : article de revue, de conférence ou d'atelier, **chapitre d'ouvrage qui rapporte une étude primaire** (ajouté le 2026-11-23, validé par Thibaud : cas de E0166), ou **préprint** (arXiv, Zenodo…) qui n'a pas encore de version publiée ; de **4 pages ou plus**, assez pour décrire l'approche et son évaluation. | démographie, QR3 |
| **I4** | Elle est écrite en **anglais ou en français**. | faisabilité |

Aucune borne d'années : toutes les dates jusqu'au jour de la recherche (décision du 2026-11-08).

## Critères d'exclusion

Le premier critère qui s'applique est noté, avec l'étude, dans la liste des exclusions.

| N° | Critère | Symétrique de |
|---|---|---|
| **E1** | La cible n'est pas le web : application mobile native seule, logiciel de bureau, document (PDF, bureautique), jeu, objet connecté. Une approche web **et** mobile est gardée si sa partie web est décrite. Le mobile écarté sert à la discussion (§5.2 du plan). | I1 |
| **E2** | L'analyse est **uniquement statique** : règles appliquées au code source ou à la page telle qu'elle est chargée, sans aucune action sur l'application ensuite (ni navigation, ni interaction, ni changement d'état). | I1 |
| **E3** | L'évaluation est **uniquement manuelle ou humaine** : inspection par un expert, test avec des utilisateurs, enquête, sans approche automatisée proposée ou évaluée. | I1 |
| **E4** | C'est un **audit** : des outils existants appliqués à un échantillon de sites pour en mesurer la conformité (sites publics, universités, musées…), sans approche nouvelle ni évaluation d'une approche dynamique. | I1 |
| **E5** | L'objet est **d'aider l'utilisateur, pas de tester** : technologie d'assistance, extension qui adapte la page, aide à la navigation, conception accessible ; ou une réparation automatique sans détection. | I1 |
| **E6** | « Accessibilité » au sens de **disponibilité ou de joignabilité** (réseau, service, données), ou terme central employé seulement dans la phrase d'introduction du résumé (Petersen 2008, §2.3). | I2 |
| **E7** | Ce n'est pas une étude primaire complète : thèse, mémoire, rapport technique, documentation ou dépôt d'un outil, billet, éditorial, résumé de conférence ; poster, démonstration, résumé étendu ou tout texte de **moins de 4 pages**. | I3 |
| **E8** | C'est une **étude secondaire** (revue, cartographie, enquête). Écartée du corpus, elle nourrit le chapitre 2 et le *snowballing*. | I3 |
| **E9** | **Doublon** : même étude publiée deux fois. On garde la version la plus complète (la revue plutôt que la conférence) et toujours la version publiée plutôt que le préprint ; l'autre est notée comme doublon. | – |
| **E10** | Écrite dans une autre langue que l'anglais ou le français. | I4 |
| **E11** | Texte intégral introuvable après la BU, les dépôts ouverts et une demande aux auteurs (dernière passe seulement). | – |

## Comment on trie

Trois passes, comme le prévoit le plan (§3.4) :

1. **Titre.** On n'exclut que ce qui est hors sujet sans hésitation (E1 évident, E4, E5, E6, E8,
   E10). **En cas de doute, on garde** (Petersen 2015, §3.3) : le doute se règle à la passe
   suivante.
2. **Résumé**, plus l'introduction et la conclusion si le résumé ne suffit pas (lecture à
   profondeur adaptée, Petersen 2008). Tous les critères sauf E11.
3. **Texte intégral** : confirmation de I1 et de I3, puis E9 et E11.

Chaque décision est notée avec son critère, ce qui permet de **relire les exclusions à la fin**
(Petersen 2015 en a réintégré huit ainsi).

**Biais du relecteur unique**, la principale menace selon Petersen 2015 (§3.6.2) :
- **test-retest** (Kitchenham et Charters 2007) : retrier sans regarder un échantillon tiré au
  hasard (10 %) une semaine plus tard, et mesurer l'accord avec le premier tri ;
- **second relecteur indépendant**, possible depuis que l'IA est autorisée en R&D 1 : un modèle
  de langue applique les mêmes critères sans voir les décisions de Thibaud, l'accord se mesure
  (kappa de Cohen), et Thibaud tranche les désaccords. C'est la stratégie la plus employée dans
  les cartes (22 sur 52, d'après Petersen 2015), ici avec un juge automatique, ce qui se dit dans
  les menaces à la validité.

## Décisions (2026-11-08)

- **Préprints gardés** (I3), décision de Thibaud : le courant avance vite, et une partie des
  travaux récents n'existe encore que sur arXiv (le témoin *Flow-A11y*). Exclure les préprints
  ferait disparaître la tendance la plus récente, ce que Petersen 2015 (§5.1.2) déconseille pour
  la même raison qu'une exigence d'évaluation. Un préprint qui a une version publiée est un
  doublon (E9). Écart à la décision du 2026-10-21 sur la littérature grise, qui reste écartée
  pour la documentation d'outils, les thèses et les rapports. Menace à dire au §5.3 : un préprint
  n'a pas été relu.
- **Seuil de 4 pages** (I3, E7), proposé par Claude et retenu : une carte classe chaque étude
  par technique, défaut et mode d'évaluation (QR1 à QR3) ; un poster ou un résumé de deux pages
  ne décrit presque jamais l'évaluation, l'extraction resterait vide. Le seuil est décidable sur
  les métadonnées et vaut pour toutes les sources, préprints compris : garder les préprints et le
  seuil procède du même principe, il faut assez de matière pour classer. Il écarte le poster ICSE
  2018, témoin, ce qui se dit.
- **Les deux relecteurs : Claude et Codex** (décision de Thibaud du 2026-11-08 : « c'est à toi
  de le faire »). Claude tient le rôle du premier relecteur, Codex celui du second ; Thibaud
  tranche ce qui reste en désaccord à la passe résumé et contrôle un échantillon de 10 % tiré au
  hasard. Menace à dire au §5.3 : les deux juges sont des modèles de langue, et le jugement
  humain se limite au contrôle.
- **Règle de décision à la passe titre** (Petersen 2015, Table 6, case D, version inclusive) :
  une étude passe à la passe résumé dès qu'un des deux relecteurs la garde.
- **Second relecteur : Codex** (décision de Thibaud), un autre modèle que celui qui a écrit les
  critères. Il trie sans voir les décisions de Thibaud ; l'accord se mesure par le kappa de
  Cohen ; Thibaud tranche les désaccords. Les résumés Springer non libres ne lui sont pas
  donnés (contrat de l'API).

## Passe titre du lot 1 (2026-11-08)

718 études (`tri/lot1-titres.tsv`). Claude a trié le premier et a committé son fichier
(`62d4627`) avant de lire celui de Codex ; Codex n'a lu que les critères et les titres.
`accord.py` calcule l'accord et écrit la fusion, les désaccords et l'échantillon de contrôle.

| | Codex garde | Codex exclut |
|---|---|---|
| **Claude garde** | 194 | 8 |
| **Claude exclut** | 59 | 457 |

Accord **651 sur 718 (90,7 %)**, **kappa de Cohen 0,786**, un accord fort. Les désaccords sont
surtout des titres que Claude excluait et que Codex gardait par doute, dont huit volumes d'actes
entiers. Par la règle de décision, **261 études passent à la passe résumé**, **457 sont exclues**
(motifs des exclusions d'accord, codes de Claude : E5 198, E6 143, E1 36, E4 32, E8 29, E7 14,
E10 5). Douze témoins sur treize sont gardés ; le poster ICSE 2018 est exclu par les deux
relecteurs (E7, moins de 4 pages), comme le prévoit le seuil.

## Passe résumé (2026-11-10 et 2026-11-11)

265 études gardées au titre (261 du lot 1, 4 du lot 2). Bilan par étude : `tri/passe2-bilan.tsv`.

- **Résumés coupés, première passe annulée** : les pages de résultats d'ACM et d'IEEE ne donnent
  qu'un extrait d'environ 250 caractères. Les 162 décisions prises sur ces extraits (Claude 34 gardées, Codex 84 ; accord 69,1 %, kappa 0,396 ; sur l'ensemble des 226 décisions de cette première passe, kappa 0,453, chiffre corrigé le 2026-11-13 après l'audit)
  sont gardées pour la trace (`tri/passe2a-extraits-*.tsv`) et refaites sur les résumés complets,
  lus sur la page de chaque article (`resumes-complets.js`). Claude avait vu les justifications de
  Codex sur les extraits avant de refaire sa passe : sa seconde lecture n'est pas entièrement à
  l'aveugle.
- **Accord** : 162 résumés complets refaits, accord 147 sur 162 (90,7 %), kappa 0,566 ; 64 résumés
  complets dès la première passe (OpenAlex, Springer libre), accord 87,5 %, kappa 0,680 ;
  **ensemble des 226 décisions : accord 89,8 %, kappa 0,626**. Un kappa modéré malgré 90 %
  d'accord tient à la prévalence : presque tout est exclu, ce qui fait baisser le kappa.
- **Règle de décision** : la même qu'au titre, une étude passe si un relecteur la garde. Elle a
  sauvé *ReFLAIR* (témoin), que Codex excluait sur son résumé.
- **Résultat** : **48 études pour la lecture du texte intégral**, 180 exclues (dont deux volumes
  d'actes exclus sur leurs métadonnées), et **37 à lire par Thibaud** : 29 résumés Springer non
  libres et 8 études sans résumé disponible
  (`tri/passe2-a-lire-thibaud.tsv`). Les douze témoins encore présents passent tous.

## Règles ajoutées le 2026-11-13 après l'audit, validées par Thibaud

L'audit méthodologique du 2026-11-13 (`audit-2026-11-13.md`, volet B) a montré trois frontières
que les critères ne tranchaient pas : elles expliquaient l'essentiel des désaccords entre Claude et
Codex. Règles retenues, valables dès la passe texte intégral :

- **Exécuter, c'est agir sur l'interface** (frontière I1 / E2). L'exécution compte si l'outil
  déclenche au moins un événement d'interface (touche, clic, défilement, changement de taille de
  fenêtre) ou observe un état que le seul chargement ne produit pas. Suivre des liens pour
  rassembler des pages, puis évaluer chaque page chargée, est de l'échantillonnage : **E2**
  (OPTIMAL-EM, l'observatoire EIAO).
- **Les tests scriptés sont gardés.** Un parcours écrit à la main (Playwright, Cypress, Selenium)
  qui exécute l'application et vérifie l'accessibilité à chaque étape remplit I1 ; il devient une
  valeur de la facette « technique » de la QR1 (« parcours scripté »).
- **La réparation n'est gardée que par sa détection.** Une approche de réparation est incluse
  seulement si sa détection ou sa vérification remplit I1 ; l'extraction porte alors sur cette
  partie. Sinon : E5.
- **Nouveau critère E12, hors champ** : l'étude porte sur l'accessibilité au sens du handicap,
  mais ni sur une approche de test ni sur une évaluation (politiques publiques, pratiques et
  difficultés des développeurs, enseignement, études d'usage hors évaluation). E6 reste réservé à
  l'accessibilité au sens de disponibilité et aux études sans rapport.
- **Ordre de priorité des codes**, le premier qui s'applique : E10, E7, E8, E1, E6, E12, E5, E3,
  E4, E2, puis E9 et E11 au texte intégral. Les exclusions déjà faites gardent leur code ; dans
  l'entonnoir du rapport, les codes publiés sont ceux de Claude, en le disant, regroupés par famille.
- **Seuil de 4 pages** : mesuré sur le PDF à la passe texte intégral, et seulement là. Les
  exclusions E7 de la passe titre fondées sur le seul nom du lieu (« Extended Abstracts », « Posters »)
  sont réexaminées ; E7 distingue désormais « pas une étude primaire » et « moins de 4 pages ».
- **Désaccords** : à la passe résumé, une étude passe si un relecteur la garde (Petersen 2015,
  Table 6) ; **Thibaud tranche au texte intégral**. Les relecteurs sont deux modèles (Claude, puis
  Fable pour le texte intégral, et Codex) ; le plan prévoyait un relecteur humain unique avec
  test-retest : l'écart se déclare au §5.3, avec le contrôle humain qui le compense.
- **Contrôle humain** : Thibaud trie seul 37 études (29 résumés Springer non libres, 8 sans résumé)
  et reprend à l'aveugle un échantillon de 50 décisions (20 de la passe résumé, 30 de la passe
  titre, graine 20261113, `tri/controle-echantillon.tsv`) ; l'accord entre lui et les modèles sera
  calculé. Artefact « Tri des résumés du mémoire » ; résumés lisibles sur la page privée
  `/revisions/memoire-tri/` du hub, générée par `page-resumes.py` (ignorée par git).

## Règles ajoutées le 2026-11-14 après les lots 1 à 5, validées par Thibaud

- **Qui produit l'interaction** (frontière I1 / E3). L'interaction doit être produite par l'outil
  ou par un script, y compris un script, un agent ou un modèle qui **simule** un utilisateur
  (navigation au clavier simulée, lecteur d'écran simulé, modèle d'utilisateur) : gardé. Une
  approche dont l'interaction est faite à la main, par de vraies personnes observées pendant leur
  usage ou par les évaluateurs eux-mêmes, sans que l'outil la produise : **E3** (E0165, E0518).
- **Une exécution doit être décrite, pas seulement nommée.** Un article qui annonce une
  « simulation de navigation », un « script » ou un parcours « semi-automatique » sans montrer
  qu'une machine produit les actions (outil, événements, pages) ne remplit pas I1 sur ce point.
- **Fiabilité de la source** : pas un critère d'exclusion (Petersen 2015 ne fait pas de l'évaluation
  de la qualité un motif d'exclusion dans une cartographie). Une source douteuse (références sans
  rapport, dates incohérentes, chiffres contradictoires) est marquée dans le champ `fiabilite` de
  la grille et citée dans les limites du rapport.
- **Codes arbitrés** : E0715 en E2 (la tâche d'accessibilité n'utilise que le DOM et une capture de
  la page chargée) ; E0625 en E2 (E4 vise les audits faits avec des outils existants, ici un script
  maison qui ne déclenche aucun événement).

