#!/usr/bin/env python3
"""Snowballing arrière et avant des études incluses (Wohlin 2014), par OpenAlex.

Explore les références (arrière) et les citations (avant) des études incluses. Sans option, reprend
les graines de la première itération dans `tri/snowball-sources.tsv`, ou les inclusions du bilan
du texte intégral lors du premier lancement. Le filtrage historique du corpus est conservé.

Pour une itération suivante, donner son numéro et les identifiants du tri séparés par des virgules.
Les graines sont lues dans les candidats précédents (S) ou dans le bilan de la passe résumé (E/F).
Chaque notice de type admissible est examinée dans cet ordre : graines, corpus (dont
`corpus-brut.tsv`), candidats des itérations précédentes. Le rapprochement se fait par DOI ou
titre normalisé et aussi par identifiant OpenAlex pour les graines et candidats précédents.
Une référence omise par la requête groupée est recherchée individuellement.
Les nouvelles notices sont dédoublonnées et numérotées à la suite des précédentes.

Limites connues : OpenAlex ne relie pas toutes les références (surtout pour les préprints récents et
les actes sans DOI) ; une étude absente d'OpenAlex n'a pas de snowballing ici.

    python3 recherche/snowball.py
    python3 recherche/snowball.py --iteration 2 --graines S0065,E0627

La seconde commande écrit `tri/snowball-iter2-candidats.tsv` et `tri/snowball-iter2-sources.tsv`.
Les compteurs portent sur les occurrences renvoyées, avant dédoublonnage des candidats retenus.
"""
import argparse
import csv
import json
import pathlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter

ICI = pathlib.Path(__file__).parent
TRI = ICI / "tri"
sys.path.insert(0, str(ICI))
from dedoublonner import norm_doi, norm_titre  # noqa: E402

UA = {"User-Agent": "miage-sms/0.1 (cartographie systematique, Universite Paris Nanterre)"}
TYPES = {"article", "conference-paper", "book-chapter", "preprint", "review", "proceedings-article"}


def get(url):
    for essai in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)
        except Exception as e:  # 429 ou coupure : on attend et on réessaie
            time.sleep(3 * (essai + 1))
            err = e
    raise err


def lire(p):
    with open(p) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def notice(w, sens, source):
    loc = (w.get("primary_location") or {}).get("source") or {}
    return {"doi": (w.get("doi") or "").replace("https://doi.org/", ""), "annee": str(w.get("publication_year") or ""),
            "titre": (w.get("title") or "").replace("\t", " ").replace("\n", " "), "lieu": loc.get("display_name") or "",
            "type": w.get("type") or "", "openalex": w.get("id", "").rsplit("/", 1)[-1], "sens": sens, "source": source}


def cles_notice(n, longueur_titre=0):
    doi = norm_doi(n.get("doi"))
    titre = norm_titre(n.get("titre"))
    openalex = (n.get("openalex") or "").strip().rsplit("/", 1)[-1].upper()
    cles = set()
    if doi:
        cles.add(("doi", doi))
    if len(titre) > longueur_titre:
        cles.add(("titre", titre))
    if openalex:
        cles.add(("openalex", openalex))
    return cles


def cles_corpus(bilan, historique):
    cles = set()
    longueur_titre = 25 if historique else 0
    for f in ("lot1-corpus.tsv", "lot1-titres.tsv", "lot2-titres.tsv"):
        p = TRI / f
        if p.exists():
            for r in lire(p):
                cles.update(cles_notice(r, longueur_titre))
    for r in bilan:
        cles.update(cles_notice({"doi": r.get("doi")} if historique else r))
    if not historique:
        for r in lire(ICI / "corpus-brut.tsv"):
            cles.update(cles_notice(r))
    return cles


def motif_exclusion(n, corpus, precedents, graines):
    cles = cles_notice(n)
    if cles & graines:
        return "graines"
    if cles & corpus:
        return "corpus"
    if cles & precedents:
        return "précédents"
    return None


def prefixe_sortie(iteration):
    return "snowball" if iteration == 1 else f"snowball-iter{iteration}"


def main():
    parser = argparse.ArgumentParser(description="Snowballing arrière et avant par OpenAlex.")
    parser.add_argument("--iteration", type=int, default=1, help="numéro de l’itération")
    parser.add_argument("--graines", help="identifiants du tri séparés par des virgules")
    args = parser.parse_args()
    if args.iteration < 1:
        parser.error("--iteration doit être supérieur ou égal à 1")
    historique = args.iteration == 1
    if historique and args.graines is not None:
        parser.error("--graines doit être accompagné d’une --iteration supérieure à 1")
    if not historique and not args.graines:
        parser.error("--graines est requis pour une itération suivante")

    bilan = {r["id"]: r for r in lire(TRI / "passe2-bilan.tsv")}
    precedents = []
    if historique:
        releve = TRI / "snowball-sources.tsv"
        if releve.exists():
            graines = lire(releve)
        else:
            graines = [bilan[r["id"]] for r in lire(TRI / "passe3-bilan.tsv")
                       if r["decision"] == "I" and r["id"] in bilan]
    else:
        for numero in range(1, args.iteration):
            precedents.extend(lire(TRI / f"{prefixe_sortie(numero)}-candidats.tsv"))
        # Lot de la chaîne V3 (2026-11-24) : ses études servent de graines (V…) et ses candidats
        # comptent comme déjà vus.
        if (TRI / "v3-candidats.tsv").exists():
            precedents.extend(lire(TRI / "v3-candidats.tsv"))
        # Les E du corpus brut ont été renumérotés ; le bilan conserve les identifiants du tri.
        par_id = {**bilan, **{r["id"]: r for r in precedents}}
        ids = list(dict.fromkeys(i.strip() for i in args.graines.split(",")))
        inconnus = [i or "« vide »" for i in ids if i not in par_id]
        if inconnus:
            parser.error("identifiants de graines inconnus : " + ", ".join(inconnus))
        graines = [par_id[i] for i in ids]
        sans_identifiant = [r["id"] for r in graines if not (r.get("openalex") or r.get("doi"))]
        if sans_identifiant:
            parser.error("graines sans DOI ni identifiant OpenAlex : " + ", ".join(sans_identifiant))

    corpus = cles_corpus(bilan.values(), historique)
    cles_precedents = {cle for r in precedents for cle in cles_notice(r)}
    cles_graines = set() if historique else {cle for r in graines for cle in cles_notice(r)}
    premier_id = 1 + max((int(r["id"][1:]) for r in precedents), default=0)
    sources, bruts = [], []
    champs = "id,doi,title,publication_year,primary_location,type,referenced_works"
    for graine in graines:
        i, doi = graine["id"], graine["doi"]
        identifiant = "" if historique else graine.get("openalex")
        identifiant = identifiant or "doi:" + urllib.parse.quote(doi)
        try:
            w = get("https://api.openalex.org/works/" + identifiant + "?select=" + champs)
        except Exception as e:
            sources.append({"id": i, "doi": doi, "openalex": "", "references": "", "citations": "", "note": f"absente d'OpenAlex ({e})"})
            continue
        wid = w["id"].rsplit("/", 1)[-1]
        if not historique:
            cles_graines.update(cles_notice(notice(w, "", i)))
        refs = [r.rsplit("/", 1)[-1] for r in w.get("referenced_works", [])]
        arriere = []
        for k in range(0, len(refs), 50):
            lot = "|".join(refs[k:k + 50])
            arriere += get(f"https://api.openalex.org/works?filter=openalex_id:{lot}&per-page=50&select={champs}")["results"]
        refs_introuvables = []
        if not historique:
            refs_recues = {r["id"].rsplit("/", 1)[-1] for r in arriere}
            for ref in dict.fromkeys(refs):
                if ref in refs_recues:
                    continue
                try:
                    arriere.append(get(f"https://api.openalex.org/works/{ref}?select={champs}"))
                except urllib.error.HTTPError as e:
                    if e.code != 404:
                        raise
                    refs_introuvables.append(ref)
        avant, page = [], 1
        while True:
            r = get(f"https://api.openalex.org/works?filter=cites:{wid}&per-page=200&page={page}&select={champs}")
            avant += r["results"]
            if len(avant) >= r["meta"]["count"] or not r["results"]:
                break
            page += 1
        note = "références introuvables : " + ", ".join(refs_introuvables) if refs_introuvables else ""
        sources.append({"id": i, "doi": doi, "openalex": wid, "references": str(len(refs)), "citations": str(len(avant)), "note": note})
        for sens, lst in (("arrière", arriere), ("avant", avant)):
            bruts.extend(notice(x, sens, i) for x in lst)
        time.sleep(0.3)
        print(i, wid, len(refs), "réf.", len(avant), "cit.", file=sys.stderr)
    cand, ecartes = {}, Counter()
    for n in bruts:
        if n["type"] not in TYPES:
            ecartes["type"] += 1
            continue
        motif = motif_exclusion(n, corpus, cles_precedents, cles_graines)
        if motif:
            ecartes[motif] += 1
            continue
        cle = norm_doi(n["doi"]) if n["doi"] else "t:" + norm_titre(n["titre"])
        if cle in cand:
            ecartes["doublons"] += 1
            if n["source"] not in cand[cle]["source"].split(" ; "):
                cand[cle]["source"] += " ; " + n["source"]
            if n["sens"] not in cand[cle]["sens"]:
                cand[cle]["sens"] += " ; " + n["sens"]
        else:
            cand[cle] = n

    prefixe = prefixe_sortie(args.iteration)
    with open(TRI / f"{prefixe}-sources.tsv", "w") as o:
        w = csv.DictWriter(o, fieldnames=["id", "doi", "openalex", "references", "citations", "note"], delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(sources)
    lignes = sorted(cand.values(), key=lambda n: (n["annee"], n["titre"]))
    with open(TRI / f"{prefixe}-candidats.tsv", "w") as o:
        f = ["id", "doi", "annee", "titre", "lieu", "type", "openalex", "sens", "source"]
        w = csv.DictWriter(o, fieldnames=f, delimiter="\t", lineterminator="\n")
        w.writeheader()
        for k, n in enumerate(lignes, premier_id):
            w.writerow({"id": f"S{k:04d}", **n})
    if not historique:
        print(f"{len(bruts)} occurrences brutes, dont {ecartes['type']} de type non admissible")
        print(f"Écartées : {ecartes['corpus']} au corpus, {ecartes['précédents']} déjà candidates, "
              f"{ecartes['graines']} graines, {ecartes['doublons']} doublons parmi les nouvelles")
    print(f"{len(graines)} études, {len(lignes)} candidats nouveaux -> tri/{prefixe}-candidats.tsv")


if __name__ == "__main__":
    main()
