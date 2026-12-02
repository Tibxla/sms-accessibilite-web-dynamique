#!/usr/bin/env python3
"""Traduit la chaîne de recherche en URL de recherche ACM Digital Library et IEEE Xplore.

Une chaîne est une liste de blocs reliés par AND ; un bloc est une liste de termes reliés par
OR. Chaque bloc est cherché dans le titre, le résumé et les mots-clés :
- ACM : (Title:(…) OR Abstract:(…) OR Keyword:(…)) par bloc, dans AllField ;
- IEEE : ("All Metadata":…) terme à terme, faute de place : IEEE limite le nombre de termes
  d'une requête, et « All Metadata » couvre titre, résumé et mots-clés (mais aussi auteurs,
  affiliations et titre de la publication, d'où un peu plus de bruit).

    python3 recherche/requetes.py etalonnage > recherche/etalonnage.json
    python3 recherche/requetes.py chaine > recherche/chaine.json
"""
import json
import sys
import urllib.parse

# ---------------------------------------------------------------- blocs de la chaîne
WEB = ["web", "website", "websites", '"web page"', '"web pages"', '"web application"',
       '"web applications"', '"web apps"', '"web interface"', '"web interfaces"', '"web UI"',
       '"web-based"']
ACC = ["accessibility", "a11y", "WCAG", '"keyboard users"', '"keyboard navigation"']
# « visual impairments » et « visually impaired » retirés le 2026-11-08 (variante V2) : ils
# ramenaient des études d'interaction avec des utilisateurs aveugles, sans test, et aucun témoin.
USR = ["keyboard", '"screen reader"', '"screen readers"', '"assistive technology"',
       '"assistive technologies"']
AUT = ["detect", "detecting", "detection", '"automated testing"', '"automatically detect"',
       "crawler", "crawling", "exploration", '"model-based"', "simulating", "simulation"]
DEF = ['"accessibility issues"', '"accessibility failures"', '"accessibility barriers"',
       '"accessibility testing"', '"accessibility evaluation"', '"accessibility problems"',
       '"accessibility violations"']
DYN = ["crawler", "crawling", "crawl", "exploration", '"dynamic analysis"', '"dynamic content"',
       '"dynamic web"', "runtime", '"single page"', '"single-page"', '"website states"',
       '"application states"', '"UI states"', '"user interaction"', '"user interactions"',
       "agent", "agents", '"model-based"', '"navigation model"']
S1 = [ACC, USR, AUT, WEB]
S2 = [DEF, DYN, WEB]

# Témoins présents dans chaque base, cherchés par un fragment exact de leur titre.
TEMOINS = {
    "chiou2021fse": '"keyboard accessibility failures in web applications"',
    "chiou2023chi": '"Navigation-Based Web Accessibility Barriers"',
    "chiou2023icse": '"Dialog-Related Keyboard Navigation Failures"',
    "chiou2024icse": '"Reflow Accessibility Issues"',
    "he2026fse": '"Responsive Layout Reflow Issues"',
    "jain2025ase": '"Navigation Barriers for Screen Reader Users"',
    "yepesparra2025ase": '"Simulating Visual Impairments in Web Interfaces"',
    "rosamartins2024w4a": '"Finding Website States for Accessibility Evaluation"',
    "bhagat2026w4a": '"Focus-Indicator Detection"',
    "ramachandra2018icse": '"accessibility and testing tool"',
    "fliti2026arxiv": '"Flow-Aware Accessibility Testing"',
    "winn2026icst": '"Detecting Keyboard Navigation Accessibility Issues"',
    "chaniotaki2026icsme": '"User Interaction Cost of Keyboard Navigation"',
}


# ---------------------------------------------------------------- traduction
def acm_bloc(termes, champs=("Title", "Abstract", "Keyword")):
    x = " OR ".join(termes)
    return "(" + " OR ".join(f"{c}:({x})" for c in champs) + ")"


def acm_chaine(blocs, champs=("Title", "Abstract", "Keyword")):
    return " AND ".join(acm_bloc(b, champs) for b in blocs)


def ieee_bloc(termes, champ="All Metadata"):
    return "(" + " OR ".join(f'"{champ}":{t}' for t in termes) + ")"


def ieee_chaine(blocs, champ="All Metadata"):
    return " AND ".join(ieee_bloc(b, champ) for b in blocs)


def acm_url(q, debut=None, fin=None):
    p = {"AllField": q, "pageSize": 50, "sortBy": "relevancy"}
    if debut:
        p.update(AfterYear=debut, BeforeYear=fin)
    return "https://dl.acm.org/action/doSearch?" + urllib.parse.urlencode(p)


def ieee_url(q, debut=None, fin=None):
    p = {"newsearch": "true", "queryText": q, "rowsPerPage": 50}
    if debut:
        p["ranges"] = f"{debut}_{fin}_Year"
    return "https://ieeexplore.ieee.org/search/searchresult.jsp?" + urllib.parse.urlencode(p)


def principal(mode):
    r = []
    if mode == "etalonnage":
        # « C OR H web » du 2026-09-16, résumé seul, 2015-2026 : ACM 84, IEEE 50.
        C = [["accessibility"],
             ["keyboard", '"screen reader"', '"assistive technology"'],
             ["automated", "automatic", "automatically", "detect", "detection", "testing"],
             ["web", '"web application"', '"web applications"', "website", '"web page"']]
        H = [['"accessibility issues"', '"accessibility failures"', '"accessibility barriers"',
              '"accessibility testing"', '"accessibility evaluation"', '"accessibility problems"'],
             ["automated", "automatic", "automatically"],
             ["dynamic", "runtime", "crawling", "crawler", "exploration", "explore", "interaction",
              "interactive", "navigation", "keyboard", '"screen reader"'],
             ["web", '"web application"', '"web applications"', "website", '"web page"']]
        q = f"({acm_chaine(C, ('Abstract',))}) OR ({acm_chaine(H, ('Abstract',))})"
        r.append({"id": "etalonnage-C-OR-Hweb", "base": "acm", "url": acm_url(q, 2015, 2026), "requete": q})
        q = f"({ieee_chaine(C, 'Abstract')}) OR ({ieee_chaine(H, 'Abstract')})"
        r.append({"id": "etalonnage-C-OR-Hweb", "base": "ieee", "url": ieee_url(q, 2015, 2026), "requete": q})
        tous = " OR ".join(TEMOINS.values())
        r.append({"id": "presence-temoins", "base": "acm", "url": acm_url(f"Title:({tous})"), "requete": f"Title:({tous})"})
        q = " OR ".join(f'"Document Title":{t}' for t in TEMOINS.values())
        r.append({"id": "presence-temoins", "base": "ieee", "url": ieee_url(q), "requete": q})
    elif mode == "chaine":
        for nom, blocs in (("S1", S1), ("S2", S2)):
            q = acm_chaine(blocs)
            r.append({"id": nom, "base": "acm", "url": acm_url(q), "requete": q})
            q = ieee_chaine(blocs)
            r.append({"id": nom, "base": "ieee", "url": ieee_url(q), "requete": q})
        q = f"({acm_chaine(S1)}) OR ({acm_chaine(S2)})"
        r.append({"id": "S1-OR-S2", "base": "acm", "url": acm_url(q), "requete": q})
        q = f"({ieee_chaine(S1)}) OR ({ieee_chaine(S2)})"
        r.append({"id": "S1-OR-S2", "base": "ieee", "url": ieee_url(q), "requete": q})
        # Rappel : la chaîne croisée avec les titres des témoins.
        tous = " OR ".join(TEMOINS.values())
        q = f"(({acm_chaine(S1)}) OR ({acm_chaine(S2)})) AND Title:({tous})"
        r.append({"id": "S1-OR-S2-temoins", "base": "acm", "url": acm_url(q), "requete": q})
        tit = " OR ".join(f'"Document Title":{t}' for t in TEMOINS.values())
        q = f"(({ieee_chaine(S1)}) OR ({ieee_chaine(S2)})) AND ({tit})"
        r.append({"id": "S1-OR-S2-temoins", "base": "ieee", "url": ieee_url(q), "requete": q})
    json.dump(r, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    principal(sys.argv[1])
