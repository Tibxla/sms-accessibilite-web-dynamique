#!/usr/bin/env python3
"""Springer Nature : la chaîne V2 appliquée au titre, au résumé et aux mots-clés.

La clé gratuite de la Meta API n'offre que la recherche générale, qui porte aussi sur le texte
intégral (vérifié le 2026-11-08 : sur trois résultats de « "keyboard accessibility" AND web »,
aucun n'avait la phrase dans son titre, son résumé ou ses mots-clés) ; `title:`, `subject:` et
les pages de plus de 25 notices sont réservés à l'offre payante. On récupère donc tout ce que
renvoie la chaîne sur le texte intégral, ce qui contient forcément tout ce qu'elle renverrait
sur le titre, le résumé et les mots-clés, puis on applique la chaîne à ces trois champs.

Limites du contrat : 500 appels par jour, 100 par minute. Les pages sont gardées dans
`cache-springer/` (ignoré par git) ; une relance reprend où elle s'était
arrêtée, par exemple le lendemain quand le quota est épuisé.

    python3 recherche/springer.py telecharger     # reprend, s'arrête au quota
    python3 recherche/springer.py filtrer         # écrit springer-retenus.tsv (titre, DOI…)
"""
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import requetes as R  # noqa: E402

ICI = pathlib.Path(__file__).parent
CACHE = ICI / "cache-springer"
PAGE = 25


def bloc(termes):
    return "(" + " OR ".join(termes) + ")"


CHAINE = (f"(({' AND '.join(bloc(b) for b in R.S1)}) OR "
          f"({' AND '.join(bloc(b) for b in R.S2)}))")


def cle():
    if "SPRINGER_API_KEY" not in os.environ:
        for ligne in (ICI.parent.parent / ".env").read_text().splitlines():
            if ligne.startswith("SPRINGER_API_KEY="):
                return ligne.split("=", 1)[1].strip()
    return os.environ["SPRINGER_API_KEY"]


def appel(debut):
    url = "https://api.springernature.com/meta/v2/json?" + urllib.parse.urlencode(
        {"q": CHAINE, "p": PAGE, "s": debut, "api_key": cle()})
    with urllib.request.urlopen(url, timeout=90) as r:
        return json.load(r)


def telecharger():
    CACHE.mkdir(exist_ok=True)
    total = None
    debut = 1
    appels = 0
    while total is None or debut <= total:
        f = CACHE / f"{debut:06d}.json"
        if f.exists():
            d = json.loads(f.read_text())
        else:
            try:
                d = appel(debut)
            except urllib.error.HTTPError as e:
                print(f"arrêt à s={debut} : HTTP {e.code} {e.read()[:200]!r} "
                      f"({appels} appels cette fois) ; relancer plus tard pour reprendre")
                return 1
            f.write_text(json.dumps(d))
            appels += 1
            time.sleep(0.8)  # moins de 100 appels par minute
        total = int(d["result"][0]["total"])
        debut += PAGE
    (CACHE / "fini.txt").write_text(f"{total} notices, chaîne : {CHAINE}\n")
    print(f"complet : {total} notices ({appels} appels cette fois)")
    return 0


# Flexions admises sur le dernier mot d'un terme (audit A4 du 2026-11-13 : le terme exact laissait
# passer *detects*, *detected*, *crawlers*, *simulations*, alors qu'OpenAlex racinise).
FLEXION = r"(?:s|es|ed|d|ing|er|ers|or|ors)?"


def motif(terme):
    t = terme.strip('"').lower()
    return re.compile(r"(?<![a-z0-9])" + re.escape(t).replace(r"\ ", r"[\s-]+") + FLEXION + r"(?![a-z0-9])")


BLOCS = {k: [motif(t) for t in v] for k, v in
         {"WEB": R.WEB, "ACC": R.ACC, "USR": R.USR, "AUT": R.AUT, "DEF": R.DEF, "DYN": R.DYN}.items()}


def correspond(texte):
    ok = {k: any(m.search(texte) for m in ms) for k, ms in BLOCS.items()}
    s1 = ok["ACC"] and ok["USR"] and ok["AUT"] and ok["WEB"]
    s2 = ok["DEF"] and ok["DYN"] and ok["WEB"]
    return ("S1" if s1 else "") + ("S2" if s2 else "")


def filtrer():
    vus, retenus = set(), []
    for f in sorted(CACHE.glob("0*.json")):
        for r in json.loads(f.read_text()).get("records", []):
            doi = r.get("doi") or r.get("identifier")
            if doi in vus:
                continue
            vus.add(doi)
            texte = " ".join([r.get("title", ""), str(r.get("abstract", "")),
                              " ".join(r.get("keyword", []))]).lower()
            branche = correspond(texte)
            if branche:
                retenus.append((doi, r.get("publicationDate", "")[:4], r.get("contentType", ""),
                                r.get("publicationName", ""), r.get("title", "").replace("\t", " "),
                                branche))
    sortie = ICI / "springer-retenus.tsv"
    with sortie.open("w") as o:
        o.write("doi\tannee\ttype\tpublication\ttitre\tbranche\n")
        for x in sorted(retenus, key=lambda x: x[1]):
            o.write("\t".join(x) + "\n")
    print(f"{len(vus)} notices lues, {len(retenus)} retenues sur titre, résumé et mots-clés -> {sortie.name}")


if __name__ == "__main__":
    sys.exit({"telecharger": telecharger, "filtrer": filtrer}[sys.argv[1]]() or 0)
