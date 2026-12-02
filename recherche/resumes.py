#!/usr/bin/env python3
"""Rassemble le résumé de chaque étude gardée à la passe titre, pour la passe résumé.

Sources, dans l'ordre : ACM et IEEE (`resumes-acm.json`, `resumes-ieee.json`, écrits par
`RESUMES_SEULS=1 node recherche/exporter.js`), Springer (cache de l'API : seuls les résumés en
accès libre sont repris, le contrat interdisant de donner les autres à une IA), OpenAlex (par
identifiant, ou par DOI). Une étude sans résumé utilisable est marquée : Thibaud la lira.

Sortie hors git (`tri/resumes-passe2.json`, résumés compris) et une liste versionnée sans
résumés (`tri/passe2-etudes.tsv`) qui dit, pour chaque étude, d'où vient son résumé.

    python3 recherche/resumes.py
"""
import csv
import glob
import json
import pathlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ICI = pathlib.Path(__file__).parent
sys.path.insert(0, str(ICI))
from dedoublonner import norm_doi, norm_titre  # noqa: E402

UA = {"User-Agent": "miage-sms/0.1 (cartographie systematique, Universite Paris Nanterre)"}


def lire_tsv(p):
    with open(p) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def etudes_gardees():
    """(id, titre, annee, lieu, doi, bases) des études gardées, lots 1 et 2."""
    corpus = {r["id"]: r for r in lire_tsv(ICI / "tri" / "lot1-corpus.tsv")}
    nouveau = {norm_titre(r["titre"]): r for r in lire_tsv(ICI / "corpus-brut.tsv")}
    sortie = []
    for r in lire_tsv(ICI / "tri" / "lot1-titres-fusion.tsv"):
        if r["decision"] == "G":
            c = corpus[r["id"]]
            sortie.append({"id": r["id"], "titre": c["titre"], "annee": c["annee"], "lieu": c["lieu"],
                           "doi": c["doi"], "bases": c["bases"]})
    for r in lire_tsv(ICI / "tri" / "lot2-titres-fusion.tsv"):
        if r["decision"] == "G":
            c = nouveau[norm_titre(r["titre"])]
            sortie.append({"id": r["id"], "titre": c["titre"], "annee": c["annee"], "lieu": c["lieu"],
                           "doi": c["doi"], "bases": c["bases"]})
    return sortie


def index_par_cle(d):
    out = {}
    for k, v in d.items():
        out[norm_doi(k)] = v
        out[norm_titre(k)] = v
    return out


def springer():
    """DOI -> (résumé, en accès libre ?)"""
    out = {}
    for f in glob.glob(str(ICI / "cache-springer" / "0*.json")):
        for r in json.load(open(f)).get("records", []):
            out[norm_doi(r.get("doi", ""))] = (str(r.get("abstract", "") or ""), r.get("openaccess") == "true")
    return out


def openalex(ids):
    """Résumés OpenAlex reconstitués depuis l'index inversé, par identifiant W…"""
    out = {}
    ids = list(ids)
    for i in range(0, len(ids), 50):
        lot = ids[i:i + 50]
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
            {"filter": "openalex:" + "|".join(lot), "per-page": 50, "select": "id,abstract_inverted_index"}, safe=":|")
        for essai in range(8):
            try:
                d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
                break
            except urllib.error.HTTPError as e:
                if e.code != 429:
                    raise
                time.sleep(32)
        for w in d["results"]:
            ii = w.get("abstract_inverted_index") or {}
            mots = sorted((p, m) for m, ps in ii.items() for p in ps)
            out[w["id"].rsplit("/", 1)[-1]] = " ".join(m for _, m in mots)
    return out


def main():
    etudes = etudes_gardees()
    acm = index_par_cle(json.load(open(ICI / "resumes-acm.json")))
    ieee = index_par_cle(json.load(open(ICI / "resumes-ieee.json")))
    spr = springer()
    oa_notices = json.load(open(ICI / "export-openalex.json"))["notices"]
    oa_id = {}
    for n in oa_notices:
        oa_id[norm_doi(n["doi"])] = n["openalex"]
        oa_id[norm_titre(n["titre"])] = n["openalex"]
    besoin_oa = {oa_id[k] for e in etudes for k in (norm_doi(e["doi"]), norm_titre(e["titre"])) if k and k in oa_id}
    oa = openalex(besoin_oa)

    resumes, lignes = {}, []
    for e in etudes:
        cles = [k for k in (norm_doi(e["doi"]), norm_titre(e["titre"])) if k]
        texte, source = "", ""
        for nom, d in (("acm", acm), ("ieee", ieee)):
            for k in cles:
                if not texte and len(d.get(k, "")) > 100:
                    texte, source = d[k], nom
        if not texte and norm_doi(e["doi"]) in spr:
            t, libre = spr[norm_doi(e["doi"])]
            if len(t) > 100:
                texte, source = (t, "springer-libre") if libre else ("", "springer-non-libre")
        if not texte and source != "springer-non-libre":
            for k in cles:
                if not texte and k in oa_id and len(oa.get(oa_id[k], "")) > 100:
                    texte, source = oa[oa_id[k]], "openalex"
        if not texte and not source:
            source = "aucun"
        resumes[e["id"]] = {**e, "resume": texte, "source": source}
        lignes.append({**e, "source_resume": source})

    (ICI / "tri" / "resumes-passe2.json").write_text(json.dumps(resumes, ensure_ascii=False, indent=1))
    with (ICI / "tri" / "passe2-etudes.tsv").open("w") as o:
        w = csv.DictWriter(o, fieldnames=["id", "annee", "titre", "lieu", "doi", "bases", "source_resume"],
                           delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)
    from collections import Counter
    print(f"{len(etudes)} études ; sources : {dict(Counter(l['source_resume'] for l in lignes))}")


if __name__ == "__main__":
    main()
