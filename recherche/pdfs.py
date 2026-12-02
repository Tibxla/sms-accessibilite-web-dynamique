#!/usr/bin/env python3
"""Rassemble le texte intégral des études gardées à la passe résumé (passe 3).

Pour chaque étude : copie déjà dans le dépôt (références, témoins), sinon une adresse en accès
libre trouvée par OpenAlex (best_oa_location, puis toutes les locations), arXiv par son DOI
DataCite. Les PDF d'ACM passent par le navigateur (`pdfs-acm.js`) : le site refuse le serveur.
Ce qui reste fermé (IEEE surtout) est listé pour Thibaud : BU, version d'auteur, demande.

    python3 recherche/pdfs.py            -> references/corpus/<id>.pdf, tri/passe3-pdfs.tsv
"""
import csv
import json
import pathlib
import re
import shutil
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request

ICI = pathlib.Path(__file__).parent
MEMOIRE = ICI.parent
CORPUS = MEMOIRE / "references" / "corpus"
UA_OA = {"User-Agent": "miage-sms/0.1 (cartographie systematique, Universite Paris Nanterre)"}
UA_WEB = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
          "Chrome/141.0.0.0 Safari/537.36")

# Copies locales qu'aucun DOI de bibliographie.tsv ne relie à l'étude.
LOCAL_PAR_ID = {
    "E0624": "references/temoins/chaniotaki-2026-icsme.pdf",
}


def openalex(doi=None, titre=None):
    if doi:
        url = "https://api.openalex.org/works/doi:" + urllib.parse.quote(doi)
    else:
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
            {"filter": "title.search:" + re.sub(r"[^\w\s]", " ", titre)[:200], "per-page": 1})
    for _ in range(8):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA_OA), timeout=60))
            return d if doi else (d["results"][0] if d["results"] else None)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code != 429:
                raise
            time.sleep(32)
    return None


def candidats(w, doi):
    urls = []
    if doi.startswith("10.48550/arxiv."):
        urls.append("https://arxiv.org/pdf/" + doi.split("arxiv.", 1)[1])
    if w:
        for loc in [w.get("best_oa_location")] + (w.get("locations") or []):
            if loc and loc.get("pdf_url"):
                urls.append(loc["pdf_url"])
    return [u for u in dict.fromkeys(urls) if "dl.acm.org" not in u]


def telecharger(url, cible):
    tmp = cible.with_suffix(".part")
    r = subprocess.run(["curl", "-sL", "--max-time", "120", "-A", UA_WEB, "-o", str(tmp), url])
    if r.returncode == 0 and tmp.exists() and tmp.read_bytes()[:5] == b"%PDF-":
        tmp.rename(cible)
        return True
    tmp.unlink(missing_ok=True)
    return False


def main():
    CORPUS.mkdir(parents=True, exist_ok=True)
    biblio = {}
    with open(MEMOIRE / "bibliographie.tsv") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["doi"] and r["copie_locale"]:
                biblio[r["doi"].lower()] = r["copie_locale"]
    with open(ICI / "tri" / "passe2-bilan.tsv") as f:
        etudes = [r for r in csv.DictReader(f, delimiter="\t") if r["decision"] == "G"]

    lignes = []
    for e in etudes:
        doi = e["doi"].lower()
        cible = CORPUS / f"{e['id']}.pdf"
        statut, source = "", ""
        if cible.exists():
            statut, source = "présent", "corpus"
        else:
            local = LOCAL_PAR_ID.get(e["id"]) or biblio.get(doi)
            if local:
                chemin = (MEMOIRE.parent / local) if local.startswith("memoire/") else (MEMOIRE / local)
                if chemin.exists():
                    shutil.copy(chemin, cible)
                    statut, source = "copie locale", local
        if not statut:
            w = openalex(doi=doi) if doi else openalex(titre=e["titre"])
            for url in candidats(w, doi):
                if telecharger(url, cible):
                    statut, source = "accès libre", url
                    break
            if not statut:
                if doi.startswith("10.1145/"):
                    statut, source = "ACM, par le navigateur", f"https://dl.acm.org/doi/pdf/{e['doi']}"
                else:
                    statut, source = "fermé", f"https://doi.org/{e['doi']}" if doi else ""
        lignes.append({"id": e["id"], "annee": e["annee"], "titre": e["titre"], "doi": e["doi"],
                       "statut": statut, "source": source})
        print(e["id"], statut)

    with open(ICI / "tri" / "passe3-pdfs.tsv", "w") as o:
        w = csv.DictWriter(o, fieldnames=list(lignes[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)
    from collections import Counter
    print(Counter(l["statut"] for l in lignes))


if __name__ == "__main__":
    main()
