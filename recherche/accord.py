#!/usr/bin/env python3
"""Accord entre deux relecteurs d'une passe de tri, fusion et échantillon de contrôle.

Règle de décision à la passe titre (Petersen 2015, Table 6, case D, version inclusive) : une
étude passe à la passe résumé dès qu'**un** des deux relecteurs la garde. C'est la règle « en
cas de doute, on garde » appliquée à deux juges : un désaccord sur un titre se règle à la passe
suivante, sur le résumé, pas par un arbitrage sur le titre seul.

    python3 recherche/accord.py lot1-titres claude codex
      -> tri/<lot>-fusion.tsv, tri/<lot>-desaccords.tsv, tri/<lot>-controle.tsv, et l'accord
"""
import collections
import csv
import pathlib
import random
import sys

TRI = pathlib.Path(__file__).parent / "tri"


def lire(nom):
    with (TRI / f"{nom}.tsv").open() as f:
        return {r["id"]: r for r in csv.DictReader(f, delimiter="\t")}


def kappa(a, b, ids):
    n = len(ids)
    po = sum(a[i]["decision"] == b[i]["decision"] for i in ids) / n
    pa, pb = (sum(x[i]["decision"] == "G" for i in ids) / n for x in (a, b))
    pe = pa * pb + (1 - pa) * (1 - pb)
    return po, (po - pe) / (1 - pe)


def main(lot, r1, r2):
    titres = lire(lot)
    ids = list(titres)
    a, b = lire(f"{lot}-{r1}"), lire(f"{lot}-{r2}")
    assert list(a) == ids and list(b) == ids, "les fichiers des relecteurs ne suivent pas le lot"
    po, k = kappa(a, b, ids)
    croise = collections.Counter((a[i]["decision"], b[i]["decision"]) for i in ids)

    champs = ["id", "annee", "titre", "lieu", f"decision_{r1}", f"critere_{r1}", f"decision_{r2}",
              f"critere_{r2}", "decision", "regle"]
    lignes = []
    for i in ids:
        da, db = a[i]["decision"], b[i]["decision"]
        dec = "G" if "G" in (da, db) else "E"
        regle = "accord" if da == db else "désaccord, gardé (un relecteur garde)"
        lignes.append({"id": i, "annee": titres[i]["annee"], "titre": titres[i]["titre"], "lieu": titres[i]["lieu"],
                       f"decision_{r1}": da, f"critere_{r1}": a[i]["critere"],
                       f"decision_{r2}": db, f"critere_{r2}": b[i]["critere"], "decision": dec, "regle": regle})

    def ecrire(nom, rangs):
        with (TRI / f"{lot}-{nom}.tsv").open("w") as o:
            w = csv.DictWriter(o, fieldnames=champs, delimiter="\t", lineterminator="\n")
            w.writeheader()
            w.writerows(rangs)

    ecrire("fusion", lignes)
    ecrire("desaccords", [l for l in lignes if l["regle"] != "accord"])
    random.seed(20261108)  # graine fixée : l'échantillon se retire à l'identique
    ecrire("controle", sorted(random.sample(lignes, round(len(lignes) * 0.10)), key=lambda l: l["id"]))

    garde = sum(l["decision"] == "G" for l in lignes)
    print(f"{lot} : {len(ids)} études ; accord {po:.3f}, kappa de Cohen {k:.3f}")
    print(f"croisement ({r1}, {r2}) : {dict(croise)}")
    print(f"gardées pour la passe résumé : {garde} ; exclues : {len(ids) - garde}")
    exclus = collections.Counter(a[i]["critere"] for i in ids if a[i]["decision"] == b[i]["decision"] == "E")
    print(f"motifs des exclusions d'accord (codes de {r1}) : {dict(exclus.most_common())}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
