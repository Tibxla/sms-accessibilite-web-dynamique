#!/usr/bin/env python3
"""Comptage d'une chaîne de recherche sur OpenAlex, et rappel sur les articles témoins.

OpenAlex remplace Scopus dans le protocole (accès ouvert, API sans clé). Le champ interrogé
est `title_and_abstract.search` : titre et résumé, avec racinisation, sans troncature `*`.
OpenAlex n'a pas de champ « mots-clés d'auteur » interrogeable. Les préprints sont comptés à
part, parce qu'un article et son préprint arXiv y sont souvent deux notices distinctes.

    python3 recherche/openalex.py "chaîne" [--depuis 2010] [--jusqua 2026] [--titres 20]
"""
import argparse
import json
import sys
import time
import urllib.parse
import urllib.error
import urllib.request

API = "https://api.openalex.org/works"
UA = {"User-Agent": "miage-sms/0.1 (cartographie systematique, Universite Paris Nanterre)"}

# Les 13 témoins web (bibliographie.tsv, catégorie « témoin », plus Chaniotaki 2026 sans DOI).
TEMOINS = {
    "W3195129309": "chiou2021fse",
    "W4366547366": "chiou2023chi",
    "W4384345736": "chiou2023icse",
    "W4394769476": "chiou2024icse",
    "W7166706571": "he2026fse",
    "W7125972596": "jain2025ase",
    "W7125972401": "yepesparra2025ase",
    "W4403625038": "rosamartins2024w4a",
    "W7163334083": "bhagat2026w4a",
    "W2809254431": "ramachandra2018icse",
    "W7167626189": "fliti2026arxiv",
    "W7168931298": "winn2026icst",
    "W7225193833": "chaniotaki2026icsme",
}

# Types gardés : publications scientifiques. Les préprints sont gardés mais comptés à part ;
# thèses, rapports, jeux de données, logiciels, éditoriaux, errata… sont écartés d'office.
TYPES = "article|conference-paper|book-chapter|review|preprint"


def get(params):
    url = API + "?" + urllib.parse.urlencode(params, safe=":|(),\"")
    for essai in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            corps = e.read().decode()
            if e.code != 429:
                sys.exit(f"OpenAlex {e.code} : {corps[:300]}")
            time.sleep(json.loads(corps).get("retryAfter", 30) + 2)
    sys.exit("OpenAlex : limite de débit, six essais sans réponse")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("chaine")
    p.add_argument("--depuis", type=int, default=2010)
    p.add_argument("--jusqua", type=int, default=2026)
    p.add_argument("--titres", type=int, default=0, help="afficher les N premiers titres par pertinence")
    p.add_argument("--exporter", help="écrire toutes les notices dans ce fichier JSON")
    a = p.parse_args()

    filtre = (f"title_and_abstract.search:{a.chaine},"
              f"publication_year:{a.depuis}-{a.jusqua},type:{TYPES}")
    total = get({"filter": filtre, "per-page": 1})["meta"]["count"]
    types = get({"filter": filtre, "group_by": "type"})["group_by"]
    annees = get({"filter": filtre, "group_by": "publication_year"})["group_by"]
    trouves = get({"filter": filtre + ",openalex:" + "|".join(TEMOINS), "per-page": 50})["results"]
    ids = {w["id"].rsplit("/", 1)[-1] for w in trouves}

    print(f"total {total}")
    print("types  " + ", ".join(f"{g['key_display_name']} {g['count']}" for g in types))
    print("années " + ", ".join(f"{g['key']}:{g['count']}" for g in sorted(annees, key=lambda g: g["key"])))
    print(f"témoins {len(ids)}/{len(TEMOINS)} ; manqués : "
          + (", ".join(c for w, c in TEMOINS.items() if w not in ids) or "aucun"))
    if a.exporter:
        # Pagination par numéro de page : la pagination par curseur exige une clé OpenAlex.
        notices, page = [], 1
        while (page - 1) * 200 < total:
            d = get({"filter": filtre, "per-page": 200, "page": page,
                     "select": "id,doi,title,publication_year,type,primary_location,ids"})
            page += 1
            for w in d["results"]:
                src = ((w.get("primary_location") or {}).get("source") or {})
                notices.append({"openalex": w["id"].rsplit("/", 1)[-1],
                                "doi": (w.get("doi") or "").replace("https://doi.org/", ""),
                                "titre": w.get("title") or "", "annee": str(w.get("publication_year") or ""),
                                "lieu": src.get("display_name") or "", "type": w.get("type") or ""})
        import datetime
        with open(a.exporter, "w") as o:
            json.dump({"base": "openalex", "date": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                       "requete": a.chaine, "depuis": a.depuis, "jusqua": a.jusqua,
                       "total": total, "notices": notices}, o, ensure_ascii=False, indent=1)
        print(f"exporté : {len(notices)} notices")
    if a.titres:
        for w in get({"filter": filtre, "per-page": a.titres, "sort": "relevance_score:desc"})["results"]:
            print(f"  {w['publication_year']}  {(w.get('title') or '')[:110]}")


if __name__ == "__main__":
    sys.exit(main())
