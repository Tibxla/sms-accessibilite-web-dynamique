#!/usr/bin/env python3
"""Cartes en bulles et tableaux par étude. Depuis memoire : python3 recherche/croisements.py."""
import csv
import html
import math
import pathlib
import subprocess
import textwrap
from collections import defaultdict

ICI = pathlib.Path(__file__).resolve().parent
PÉRIODES = (
    (None, 2015, "jusqu'à 2015"), (2016, 2020, "2016 à 2020"),
    (2021, 2024, "2021 à 2024"), (2025, 2025, "2025"), (2026, 2026, "2026"),
)
SÉRIE, ENCRE, ENCRE2, GRILLE, FOND = "#2a78d6", "#0b0b0b", "#52514e", "#e4e3df", "#ffffff"
POLICE = "font-family:'Source Sans 3','Helvetica Neue',Arial,sans-serif"
STATUTS = {"démontré": "#257de0", "échec rapporté": "#f47230", "visé": "#00b894"}
PORTÉES = ("page isolée", "états d'une page", "parcours sur plusieurs pages", "non déterminable")
# Vocabulaire de la passe d’analyse (§2). Une ligne vide signale un défaut jamais codé.
DÉFAUTS = (
    "élément inatteignable au clavier", "piège au clavier", "ordre du focus", "focus invisible",
    "rôle ou état ARIA incorrect", "contenu dynamique non annoncé", "effort de navigation",
    "boîte de dialogue", "perte de contenu au reflow", "perte du focus",
    "élément atteint mais non activable", "changement de contexte inattendu", "erreur de formulaire",
    "contenu au survol ou au focus", "contenu en mouvement", "nom accessible ou étiquette manquant",
    "alternative textuelle", "contraste ou couleur seule", "structure et repères",
    "taille de cible ou de texte", "échecs aux règles dans les états atteints", "autre",
)
COMPARAISONS = ("outil statique", "même outil sans exploration", "autre approche dynamique", "humain", "aucune")
FIGURE_STATUTS = "technique-defaut-statut"
FIGURE_PORTÉES = "portee-technique"
CROISEMENTS = (
    ("technique-annee", "Techniques par période de publication", "technique", "période"),
    ("technique-modele", "Techniques par modèle construit", "technique", "modele"),
    ("technique-oracle", "Techniques par oracle", "technique", "oracle"),
    ("technique-verite", "Techniques par vérité de terrain", "technique", "verite_terrain"),
    ("recherche-technique", "Types de recherche par technique", "type_recherche", "technique"),
    ("technique-defaut", "Techniques par défaut visé", "technique", "defauts"),
)


def lire(chemin):
    with chemin.open(encoding="utf-8", newline="") as fichier:
        études = {}
        for étude in csv.DictReader(fichier, delimiter="\t"):
            ident = étude["id"]
            if not ident or ident in études:
                raise ValueError(f"{chemin} : identifiant vide ou répété ({ident!r})")
            études[ident] = étude
        return études


def valeurs(cellule):
    return [v.strip() for v in cellule.split(";") if v.strip()]


def regrouper(valeur):
    return "autre" if valeur.startswith("autre (") else valeur


def période(année):
    for début, fin, libellé in PÉRIODES:
        if (début is None or début <= année) and année <= fin:
            return libellé
    raise ValueError(f"Aucune période définie pour {année}")


def indexer(études, champ):
    """Associe chaque valeur de la facette à l'ensemble des études qui la citent."""
    index = defaultdict(set)
    for ident, étude in études.items():
        for valeur in valeurs(étude[champ]):
            index[regrouper(valeur)].add(ident)
    return index


def ordre(index):
    return sorted(index, key=lambda v: (v == "autre", -len(index[v]), v))


def croiser(lignes, colonnes):
    return {(l, c): ids & autres for l, ids in lignes.items() for c, autres in colonnes.items()}


def cellule(ids):
    return f"{len(ids)} ({', '.join(sorted(ids))})" if ids else "0"


def rangée(valeurs):
    return "| " + " | ".join(str(v).replace("|", r"\|") for v in valeurs) + " |"


def tableau(lignes, colonnes, cases, axe):
    """Les marges comptent l'union des identifiants, même pour deux facettes multiples."""
    md = [rangée([axe, *colonnes, "Études distinctes"]), rangée(["---"] * (len(colonnes) + 2))]
    vides = []
    totaux = [set() for _ in colonnes]
    for ligne in lignes:
        groupes = [cases.get((ligne, c), set()) for c in colonnes]
        md.append(rangée([ligne, *map(cellule, groupes), len(set().union(*groupes))]))
        absentes = [c for c, ids in zip(colonnes, groupes) if not ids]
        if absentes:
            vides.append(f"- {ligne} : {', '.join(absentes)}.")
        for total, ids in zip(totaux, groupes):
            total.update(ids)
    md += [rangée(["Études distinctes", *map(len, totaux), len(set().union(*totaux))]), "",
           "Cases vides", "", *(vides or ["Aucune."]), ""]
    return md


def texte(x, y, contenu, taille=9.5, ancre="start", couleur=ENCRE, gras=False):
    style = f"{POLICE};font-size:{taille}px;font-weight:{600 if gras else 400}"
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{ancre}" style="{style}" '
            f'fill="{couleur}">{html.escape(str(contenu))}</text>')


def cercle(x, y, rayon, couleur):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{rayon:.4f}" fill="{couleur}"/>'


def trait(x1, y1, x2, y2):
    return f'<path d="M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}" stroke="{GRILLE}" fill="none"/>'


# Libellés affichés dans les figures quand ils diffèrent du vocabulaire de codage (rapport du 2026-12-04).
AFFICHAGE = {"échecs aux règles dans les états atteints": "règles non respectées dans les états atteints"}


def replier(libellé, caractères):
    libellé = AFFICHAGE.get(libellé, libellé)
    return textwrap.wrap(libellé, caractères, break_long_words=False, break_on_hyphens=False)


def figure(titre, n, lignes, volets, couleurs):
    """Les volets empilés partagent leurs colonnes et leur échelle de surface.
    Une unité du dessin correspond à un point dans le PDF à sa taille native."""
    largeur, marge = 460, 7
    statuts = len(couleurs) > 1
    gauche = 134 if statuts else 108
    nb_colonnes = max(len(colonnes) for _, colonnes, _ in volets)
    pas = (largeur - marge - gauche) / nb_colonnes
    obliques = pas < 55
    interligne = 11
    étiquettes = [replier(ligne, 26 if statuts else 20) for ligne in lignes]
    hauteur_case = max(25 if statuts else 28, interligne * max(map(len, étiquettes)) + 3)
    maximum = max((len(ids) for _, _, séries in volets for cases in séries.values()
                   for ids in cases.values()), default=1) or 1
    rayon_max = min(9, pas / (2 * len(couleurs) + 1))

    svg = [f'<rect width="100%" height="100%" fill="{FOND}"/>',
           texte(marge, 17, titre, 14, gras=True),
           texte(marge, 33, f"{n} études incluses. L’aire de chaque bulle est proportionnelle à l’effectif.",
                 couleur=ENCRE2)]
    sommet = 44
    if statuts:
        for i, (statut, couleur) in enumerate(couleurs.items()):
            x = marge + 4 + i * 86
            svg.extend([cercle(x, sommet + 3, 4, couleur), texte(x + 8, sommet + 6, statut)])
        sommet += 17

    for nom, colonnes, séries in volets:
        if nom:
            svg.append(texte(marge, sommet + 10, nom, 11.5, gras=True))
            sommet += 19
        entêtes = [replier(c, 18 if obliques else int((pas - 5) / 4.8)) for c in colonnes]
        haut = sommet + (84 if obliques else interligne * max(map(len, entêtes))) + 4
        bas = haut + len(lignes) * hauteur_case
        droite = gauche + pas * len(colonnes)
        for i in range(len(lignes) + 1):
            y = haut + i * hauteur_case
            svg.append(trait(gauche, y, droite, y))
        for i, fragments in enumerate(étiquettes):
            y = haut + (i + 0.5) * hauteur_case + 3 - (len(fragments) - 1) * interligne / 2
            for k, fragment in enumerate(fragments):
                svg.append(texte(gauche - 6, y + k * interligne, fragment, ancre="end"))
        for j in range(len(colonnes) + 1):
            svg.append(trait(gauche + j * pas, haut, gauche + j * pas, bas))
        for j, (colonne, fragments) in enumerate(zip(colonnes, entêtes)):
            x = gauche + (j + 0.5) * pas
            if obliques:
                svg.append(f'<g transform="rotate(55 {x:.2f} {haut - 5})">')
            for k, fragment in enumerate(fragments):
                y = haut - 5 - (len(fragments) - 1 - k) * interligne
                svg.append(texte(x, y, fragment, ancre="end" if obliques else "middle"))
            if obliques:
                svg.append("</g>")
            for i, ligne in enumerate(lignes):
                y = haut + (i + 0.5) * hauteur_case
                for s, (statut, couleur) in enumerate(couleurs.items()):
                    effectif = len(séries[statut].get((ligne, colonne), ()))
                    if effectif:
                        rayon = rayon_max * math.sqrt(effectif / maximum)
                        if statuts:
                            cx = gauche + (j + (s + 0.5) / len(couleurs)) * pas
                            svg.append(cercle(cx, y - 5, rayon, couleur))
                            svg.append(texte(cx, y + 9, effectif, ancre="middle"))
                        else:
                            cx = x - (3 + 5.3 * len(str(effectif))) / 2
                            svg.append(cercle(cx, y, rayon, couleur))
                            svg.append(texte(cx + rayon + 3, y + 3, effectif))
        sommet = bas + 13

    hauteur = bas + marge
    cadre = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{largeur}pt" height="{hauteur}pt" '
             f'viewBox="0 0 {largeur} {hauteur}" role="img" aria-label="{html.escape(titre)}">')
    return "\n".join([cadre, *svg, "</svg>", ""])


def enregistrer(sortie, nom, dessin):
    svg = sortie / f"bulles-{nom}.svg"
    svg.write_text(dessin, encoding="utf-8")
    subprocess.run(["rsvg-convert", "-f", "pdf", "-o", str(svg.with_suffix(".pdf")), str(svg)], check=True)


def section(titre, nom):
    return [f"## {titre}", "", f"![{titre}](bulles-{nom}.svg)", ""]


def analyse(études, techniques, fichier, sortie):
    codages = lire(fichier)
    if codages.keys() != études.keys():
        raise ValueError(f"Identifiants différents entre analyse et extraction : {sorted(codages.keys() ^ études.keys())}")
    séries = {statut: defaultdict(set) for statut in STATUTS}
    attribuées = list(ordre(techniques))
    for ident, codage in codages.items():
        for entrée in valeurs(codage["defauts_statut"]):
            champs = [v.strip() for v in entrée.split("|")]
            if len(champs) != 3 or not all(champs):
                raise ValueError(f"{ident} : triplet incomplet ({entrée})")
            technique, défaut, statut = champs
            if statut not in STATUTS:
                raise ValueError(f"{ident} : statut inconnu ({statut})")
            if regrouper(défaut) not in DÉFAUTS:
                raise ValueError(f"{ident} : défaut inconnu ({défaut})")
            # Défaut trouvé par une partie non dynamique ou manuelle de l’étude : gardé dans le
            # fichier, exclu de la matrice technique par défaut (précision de la grille, 2026-12-01).
            if technique == "partie non dynamique":
                continue
            if technique != "technique non attribuable" and technique not in valeurs(études[ident]["technique"]):
                raise ValueError(f"{ident} : technique absente de l’extraction ({technique})")
            technique, défaut = regrouper(technique), regrouper(défaut)
            if technique not in attribuées:
                attribuées.append(technique)
            if défaut not in DÉFAUTS:
                raise ValueError(f"{ident} : défaut inconnu ({défaut})")
            séries[statut][défaut, technique].add(ident)

    # Les défauts détaillés se lisent en lignes, même quand les 22 catégories sont présentes.
    titre, nom = "Défauts par technique et statut", FIGURE_STATUTS
    enregistrer(sortie, nom, figure(titre, len(études), DÉFAUTS, [("", attribuées, séries)], STATUTS))
    md = section(titre, nom)
    for statut, cases in séries.items():
        md += [f"### {statut.capitalize()}", "", *tableau(DÉFAUTS, attribuées, cases, "Défaut")]
    nom, titre = FIGURE_PORTÉES, "Portée de l’approche et portée évaluée par technique"
    md += section(titre, nom)
    volets = []
    for champ, volet, catégories in (("portee_approche", "Portée de l’approche", PORTÉES),
                                     ("portee_evaluee", "Portée évaluée", (*PORTÉES, "pas d'évaluation"))):
        for ident, codage in codages.items():
            if codage[champ].strip() not in catégories:
                raise ValueError(f"{ident} : portée inconnue ({codage[champ]})")
        portées = indexer(codages, champ)
        volets.append((volet, catégories, {"": croiser(techniques, portées)}))
        md += [f"### {volet}", "", *tableau(catégories, ordre(techniques), croiser(portées, techniques), "Portée")]
    enregistrer(sortie, nom, figure(titre, len(études), ordre(techniques), volets, {"": SÉRIE}))
    md += ["## Classes de comparaison", "", "| Classe | Études | Identifiants |", "|---|---:|---|"]
    comparaisons = indexer(codages, "comparaison_classe")
    for classe in dict.fromkeys([*COMPARAISONS, *sorted(comparaisons)]):
        ids = comparaisons[classe]
        md.append(rangée([classe, len(ids), ", ".join(sorted(ids))]))
    return [*md, ""]


def produire(tri, sortie):
    études = lire(tri / "extraction-consolidee.tsv")
    sortie.mkdir(exist_ok=True)
    for étude in études.values():
        étude["période"] = période(int(étude["annee"]))
    champs = {champ for _, _, a, b in CROISEMENTS for champ in (a, b)}
    facettes = {champ: indexer(études, champ) for champ in champs}
    axes = {champ: ordre(index) for champ, index in facettes.items()}
    axes["période"] = [libellé for _, _, libellé in PÉRIODES]
    # Ces modalités de la grille d'extraction rendent visibles des lignes ou colonnes entières à zéro.
    for champ, prévues in (("type_recherche", ("évaluation", "philosophique", "opinion")),
                           ("modele", ("arbre d'accessibilité dynamique",)),
                           ("verite_terrain", ("utilisateurs",))):
        axes[champ].extend(v for v in prévues if v not in axes[champ])
    md = [f"# Croisements des {len(études)} études incluses", "",
          "Source : `recherche/tri/extraction-consolidee.tsv`. Une étude à plusieurs techniques "
          "compte une fois dans chaque case concernée. Les libellés « autre (…) » sont regroupés "
          "avant le décompte. Les marges donnent le nombre d’études distinctes sur chaque axe.", "",
          "Une case vide indique qu’aucune étude du corpus ne réunit les deux valeurs. "
          "Les figures suivent le principe des cartes en bulles de [Petersen et al. (2008, figure 3)](https://doi.org/10.14236/EWIC/EASE2008.8).", ""]
    for nom, titre, a, b in CROISEMENTS:
        cases = croiser(facettes[a], facettes[b])
        # Comme sur la carte des statuts, les longs libellés de défauts se lisent en lignes.
        if b == "defauts":
            lignes, colonnes = axes[b], axes[a]
            matrice = {(défaut, technique): ids for (technique, défaut), ids in cases.items()}
        else:
            lignes, colonnes, matrice = axes[a], axes[b], cases
        volets = [("", colonnes, {"": matrice})]
        enregistrer(sortie, nom, figure(titre, len(études), lignes, volets, {"": SÉRIE}))
        md += section(titre, nom)
        if b == "defauts":
            md += ["Chaque case compte les études qui citent à la fois la technique et le défaut. "
                   "L’attribution d’un défaut à une technique précise relève de la passe d’analyse.", ""]
        md += tableau(axes[a], axes[b], cases, "Technique" if a == "technique" else "Type de recherche")

    fichier = tri / "analyse-consolidee.tsv"
    if fichier.exists():
        md += ["Source des statuts, portées et comparaisons : `recherche/tri/analyse-consolidee.tsv`.", ""]
        md += analyse(études, facettes["technique"], fichier, sortie)
    else:
        # Si la consolidation est retirée, ses anciennes figures ne décrivent plus le corpus.
        for nom in (FIGURE_STATUTS, FIGURE_PORTÉES):
            for extension in ("svg", "pdf"):
                (sortie / f"bulles-{nom}.{extension}").unlink(missing_ok=True)
    critères = indexer(études, "criteres_wcag")
    sans = critères.pop("aucun cité", set())
    md += ["## Critères de succès WCAG cités", "",
           f"{len(set().union(*critères.values()))} études citent au moins un critère. "
           f"{len(sans)} portent la mention « aucun cité ».", "",
           "Les techniques sont celles des études qui citent le critère.", "",
           "| Critère | Études | Techniques | Identifiants |", "|---|---:|---|---|"]
    for critère in sorted(critères, key=lambda c: tuple(map(int, c.split(".")))):
        ids = critères[critère]
        techniques = [t for t in axes["technique"] if ids & facettes["technique"][t]]
        md.append(rangée([critère, len(ids), ", ".join(techniques), ", ".join(sorted(ids))]))
    (sortie / "croisements.md").write_text("\n".join([*md, ""]), encoding="utf-8")


if __name__ == "__main__":
    produire(ICI / "tri", ICI.parent / "cartographie")
