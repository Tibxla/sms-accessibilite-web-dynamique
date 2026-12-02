#!/usr/bin/env python3
"""Fusionne les résultats des cinq bases et retire les doublons.

Deux notices sont la même étude si elles ont le même DOI, ou le même titre normalisé
(minuscules, sans balises, sans ponctuation ni accents, espaces réduites). Le titre rattrape
les notices sans DOI (ScienceDirect, certaines d'OpenAlex) et les couples préprint / version
publiée, qui ont deux DOI sur OpenAlex. Les fusions par titre sont listées pour être relues.

    python3 recherche/dedoublonner.py   -> recherche/corpus-brut.tsv et un résumé chiffré
"""
import csv
import json
import pathlib
import re
import unicodedata
from collections import Counter

ICI = pathlib.Path(__file__).parent
BASES = ["acm", "ieee", "openalex", "sciencedirect", "springer"]


def norm_titre(t):
    t = re.sub(r"<[^>]+>", "", t or "")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", t)).strip()
    # IEEE préfixe parfois le titre d'un poster ou d'une démonstration.
    return re.sub(r"^(poster|demo|short paper|extended abstract) ", "", t)


def norm_doi(d):
    d = (d or "").lower().strip()
    return re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", d)


def charger():
    notices = []
    for base in ("acm", "ieee", "openalex"):
        d = json.loads((ICI / f"export-{base}.json").read_text())
        for n in d["notices"]:
            notices.append({**n, "base": base})
    sd = json.loads((ICI / "sciencedirect-resultats.json").read_text())
    for pii, titre in sd["articles"].items():
        notices.append({"base": "sciencedirect", "doi": "", "pii": pii, "titre": titre, "annee": "", "lieu": "", "type": ""})
    with (ICI / "springer-retenus.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            notices.append({"base": "springer", "doi": r["doi"], "titre": r["titre"], "annee": r["annee"],
                            "lieu": r["publication"], "type": r["type"]})
    return notices


def temoins():
    t = {}
    with (ICI.parent / "bibliographie.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if "émoin" in r["categorie"]:
                t[norm_doi(r["doi"])] = r["cle"]
                t[norm_titre(r["titre"])] = r["cle"]
    t[norm_titre("Assessing the User Interaction Cost of Keyboard Navigation in Web Applications")] = "chaniotaki2026icsme"
    return t


def main():
    notices = charger()
    parent = list(range(len(notices)))

    def racine(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    par_cle, fusions_titre = {}, []
    for i, n in enumerate(notices):
        n["_doi"], n["_titre"] = norm_doi(n.get("doi")), norm_titre(n.get("titre"))
        for cle in ([("doi", n["_doi"])] if n["_doi"] else []) + ([("titre", n["_titre"])] if len(n["_titre"]) > 25 else []):
            if cle in par_cle:
                j = par_cle[cle]
                if racine(i) != racine(j):
                    if cle[0] == "titre" and n["_doi"] and notices[j]["_doi"] and n["_doi"] != notices[j]["_doi"]:
                        fusions_titre.append((notices[j]["_doi"], n["_doi"], n["titre"]))
                    parent[racine(i)] = racine(j)
            else:
                par_cle[cle] = i

    groupes = {}
    for i in range(len(notices)):
        groupes.setdefault(racine(i), []).append(notices[i])

    tem = temoins()
    lignes = []
    for g in groupes.values():
        bases = sorted({n["base"] for n in g}, key=BASES.index)
        doi = next((n["_doi"] for n in g if n["_doi"] and n["base"] != "openalex"), "") or next((n["_doi"] for n in g if n["_doi"]), "")
        ref = next((n for n in g if n["base"] in ("acm", "ieee", "springer")), g[0])
        annee = next((n["annee"] for n in g if n.get("annee")), "")
        temoin = next((tem[k] for n in g for k in (n["_doi"], n["_titre"]) if k in tem), "")
        lignes.append({"doi": doi, "annee": annee, "titre": ref["titre"], "lieu": ref.get("lieu", ""),
                       "bases": "+".join(bases), "nb_notices": len(g), "temoin": temoin})
    lignes.sort(key=lambda r: (r["annee"], r["titre"].lower()))
    for k, r in enumerate(lignes, 1):
        r["id"] = f"E{k:04d}"

    sortie = ICI / "corpus-brut.tsv"
    champs = ["id", "annee", "titre", "lieu", "doi", "bases", "nb_notices", "temoin"]
    with sortie.open("w") as o:
        w = csv.DictWriter(o, fieldnames=champs, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)

    print(f"notices brutes : {len(notices)} ({', '.join(f'{b} {sum(n['base'] == b for n in notices)}' for b in BASES)})")
    print(f"études distinctes : {len(lignes)}")
    seules = Counter(r["bases"] for r in lignes if "+" not in r["bases"])
    print("apport propre de chaque base (études qu'elle seule a) : " + ", ".join(f"{b} {seules.get(b, 0)}" for b in BASES))
    print("combinaisons les plus fréquentes : " + ", ".join(f"{k} {v}" for k, v in Counter(r["bases"] for r in lignes).most_common(8)))
    print(f"témoins présents : {sorted(r['temoin'] for r in lignes if r['temoin'])}")
    print(f"fusions par titre entre deux DOI différents (préprint et version publiée ?) : {len(fusions_titre)}")
    for a, b, t in fusions_titre:
        print(f"   {a} = {b}  « {t[:70]} »")


if __name__ == "__main__":
    main()
