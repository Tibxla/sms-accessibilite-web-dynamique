#!/usr/bin/env python3
"""Démographie et cartographie des études incluses, à partir de l'extraction consolidée.

Lit `tri/extraction-consolidee.tsv` (une ligne par étude incluse, facettes en vocabulaire contrôlé,
valeurs multiples séparées par « ; ») et écrit :
- `cartographie/demographie.md` : un tableau par facette (effectif et études), à reprendre dans le
  rapport ; une étude compte une fois par valeur, les totaux d'une facette multiple dépassent donc
  le nombre d'études ;
- `cartographie/<facette>.svg` : une figure par facette, barres horizontales (années : colonnes),
  pour l'impression (fond blanc, une seule teinte, effectif écrit au bout de chaque barre, puisqu'un
  document imprimé n'a pas d'infobulle).

Les figures se refont en une commande quand l'extraction change (PDF reçus après le 2026-11-23).

    python3 recherche/demographie.py
"""
import csv
import html
import pathlib
import shutil
import subprocess
from collections import Counter, defaultdict

ICI = pathlib.Path(__file__).parent
SORTIE = ICI.parent / "cartographie"

# Palette de référence (série 1, encres texte), mode clair, pour l'impression.
SERIE, ENCRE, ENCRE2, GRILLE, FOND = "#2a78d6", "#0b0b0b", "#52514e", "#e4e3df", "#ffffff"
POLICE = "font-family:'Source Sans 3','Helvetica Neue',Arial,sans-serif"

FACETTES = [
    ("type_lieu", "Type de lieu de publication"),
    ("pays", "Pays des affiliations"),
    ("type_recherche", "Type de recherche (Wieringa et al. 2006)"),
    ("type_contribution", "Type de contribution"),
    ("technique", "Technique d'exploration (QR1)"),
    ("modele", "Modèle construit (QR1)"),
    ("oracle", "Oracle (QR1)"),
    ("defauts", "Défauts visés (QR2)"),
    ("criteres_wcag", "Critères de succès WCAG cités (QR2)"),
    ("handicap", "Utilisateurs visés (QR2)"),
    ("sujets_nature", "Sujets d'évaluation (QR3)"),
    ("verite_terrain", "Vérité de terrain (QR3)"),
    ("mesures", "Mesures rapportées (QR3)"),
    ("reproductibilite", "Outil et données publiés (QR3)"),
]


def valeurs(cellule):
    return [v.strip() for v in (cellule or "").split(";") if v.strip()]


def pour_figure(etudes, cle):
    """Compte par étude après avoir regroupé les « autre (…) » sous « autre » (une étude compte une
    fois) ; au-delà de 16 valeurs, ne garde que celles citées au moins deux fois (le détail reste dans
    le tableau). Rend le compte et une note pour le second sous-titre."""
    c = Counter()
    for e in etudes:
        for v in {("autre" if v.startswith("autre (") else v) for v in valeurs(e.get(cle))}:
            c[v] += 1
    note = ""
    if len(c) > 16:
        seuls = [v for v, n in c.items() if n < 2]
        c = Counter({v: n for v, n in c.items() if n >= 2})
        note = f"{len(seuls)} autres valeurs, citées par une seule étude, figurent dans le tableau."
    return c, note


def court(t, n=40):
    return t if len(t) <= n else t[:n - 1] + "…"


def barres(compte, titre, n_etudes, note=""):
    """Barres horizontales, triées par effectif décroissant puis par libellé."""
    lignes = sorted(compte.items(), key=lambda kv: (kv[0] == "autre", -kv[1], kv[0]))
    h_barre, ecart, marge_g, larg = 16, 8, 290, 300
    haut0 = 62 if note else 46
    haut = haut0 + len(lignes) * (h_barre + ecart) + 24
    maxi = max(compte.values()) if compte else 1
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{marge_g + larg + 60}" height="{haut}" '
           f'viewBox="0 0 {marge_g + larg + 60} {haut}" role="img" aria-label="{html.escape(titre)}">',
           f'<rect width="100%" height="100%" fill="{FOND}"/>',
           f'<text x="8" y="18" style="{POLICE};font-size:14px;font-weight:600" fill="{ENCRE}">{html.escape(titre)}</text>',
           f'<text x="8" y="36" style="{POLICE};font-size:11px" fill="{ENCRE2}">{n_etudes} études incluses ; une étude peut compter dans plusieurs catégories</text>']
    if note:
        out.append(f'<text x="8" y="52" style="{POLICE};font-size:11px" fill="{ENCRE2}">{html.escape(note)}</text>')
    for k, (lib, n) in enumerate(lignes):
        y = haut0 + k * (h_barre + ecart)
        w = max(2, round(larg * n / maxi))
        out.append(f'<text x="{marge_g - 8}" y="{y + 12}" text-anchor="end" style="{POLICE};font-size:12px" fill="{ENCRE}">{html.escape(court(lib))}</text>')
        out.append(f'<path d="M{marge_g},{y} h{w - 4} a4,4 0 0 1 4,4 v{h_barre - 8} a4,4 0 0 1 -4,4 h-{w - 4} z" fill="{SERIE}"/>')
        out.append(f'<text x="{marge_g + w + 6}" y="{y + 12}" style="{POLICE};font-size:12px" fill="{ENCRE2}">{n}</text>')
    out.append(f'<line x1="{marge_g}" y1="{haut0 - 6}" x2="{marge_g}" y2="{haut - 20}" stroke="{GRILLE}" stroke-width="1"/>')
    out.append("</svg>")
    return "\n".join(out)


def colonnes(compte, titre, n_etudes):
    """Colonnes par année, toutes les années de la première à la dernière (zéros visibles)."""
    annees = sorted(int(a) for a in compte)
    tout = list(range(annees[0], annees[-1] + 1))
    l_col, ecart, bas, haut_util = 14, 4, 230, 160
    larg = 40 + len(tout) * (l_col + ecart) + 20
    maxi = max(compte.values())
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{larg}" height="{bas + 40}" viewBox="0 0 {larg} {bas + 40}" role="img" aria-label="{html.escape(titre)}">',
           f'<rect width="100%" height="100%" fill="{FOND}"/>',
           f'<text x="8" y="18" style="{POLICE};font-size:14px;font-weight:600" fill="{ENCRE}">{html.escape(titre)}</text>',
           f'<text x="8" y="36" style="{POLICE};font-size:11px" fill="{ENCRE2}">{n_etudes} études incluses, par année de publication</text>',
           f'<line x1="36" y1="{bas}" x2="{larg - 10}" y2="{bas}" stroke="{GRILLE}" stroke-width="1"/>']
    for k, a in enumerate(tout):
        x = 40 + k * (l_col + ecart)
        n = compte.get(str(a), 0)
        if n:
            h = max(2, round(haut_util * n / maxi))
            out.append(f'<path d="M{x},{bas} v-{h - 4} a4,4 0 0 1 4,-4 h{l_col - 8} a4,4 0 0 1 4,4 v{h - 4} z" fill="{SERIE}"/>')
            out.append(f'<text x="{x + l_col / 2}" y="{bas - h - 4}" text-anchor="middle" style="{POLICE};font-size:11px" fill="{ENCRE2}">{n}</text>')
        if a % 2 == 0 or len(tout) < 12:
            out.append(f'<text x="{x + l_col / 2}" y="{bas + 14}" text-anchor="end" transform="rotate(-45 {x + l_col / 2} {bas + 14})" style="{POLICE};font-size:10px" fill="{ENCRE2}">{a}</text>')
    out.append("</svg>")
    return "\n".join(out)


def main():
    with open(ICI / "tri" / "extraction-consolidee.tsv") as f:
        etudes = list(csv.DictReader(f, delimiter="\t"))
    n = len(etudes)
    SORTIE.mkdir(exist_ok=True)
    md = [f"# Cartographie des {n} études incluses", "",
          "Engendré par `recherche/demographie.py` à partir de `recherche/tri/extraction-consolidee.tsv`. "
          "Une étude compte une fois par valeur : dans une facette à valeurs multiples, les totaux dépassent "
          f"{n}.", ""]
    ann = Counter(e["annee"] for e in etudes if e["annee"])
    (SORTIE / "annees.svg").write_text(colonnes(ann, "Études incluses par année", n))
    md += ["## Années", "", "![Études par année](annees.svg)", "", "| Année | Études |", "|---|---|"]
    md += [f"| {a} | {ann[a]} |" for a in sorted(ann)]
    md.append("")
    for cle, titre in FACETTES:
        compte, qui = Counter(), defaultdict(list)
        for e in etudes:
            for v in dict.fromkeys(valeurs(e.get(cle))):
                compte[v] += 1
                qui[v].append(e["id"])
        if not compte:
            continue
        fig, note = pour_figure(etudes, cle)
        (SORTIE / f"{cle}.svg").write_text(barres(fig, titre, n, note))
        md += [f"## {titre}", "", f"![{titre}]({cle}.svg)", "", "| Valeur | Études | Identifiants |", "|---|---|---|"]
        md += [f"| {v} | {c} | {', '.join(qui[v])} |" for v, c in sorted(compte.items(), key=lambda kv: (-kv[1], kv[0]))]
        md.append("")
    (SORTIE / "demographie.md").write_text("\n".join(md))
    # Version PDF de chaque figure, pour le rapport en LaTeX.
    if shutil.which("rsvg-convert"):
        for svg in SORTIE.glob("*.svg"):
            subprocess.run(["rsvg-convert", "-f", "pdf", "-o", str(svg.with_suffix(".pdf")), str(svg)], check=True)
    print(f"{n} études, {len(FACETTES) + 1} figures -> {SORTIE}")


if __name__ == "__main__":
    main()
