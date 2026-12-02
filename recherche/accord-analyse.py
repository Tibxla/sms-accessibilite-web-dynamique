#!/usr/bin/env python3
"""Accord entre les deux codages à l'aveugle de la passe d'analyse (grille-analyse.md).

Lit tri/analyse-fable-{a,b,c}.tsv et tri/analyse-codex-{a,b,c}.tsv tels que committés, avant
toute consolidation, et imprime les accords cités dans tri/analyse-ecarts.md.
Depuis memoire : python3 recherche/accord-analyse.py

- Portées : accord brut et kappa de Cohen sur les 30 études.
- Défauts : couples (technique, défaut), un libellé « autre (…) » ramené à « autre » ; accord
  = couples communs / union des couples, toutes études confondues.
- Statut : accord sur les couples communs, hors couples « autre » regroupés (plusieurs libellés
  « autre » sous une même technique ne font qu'un couple, dont le statut n'est pas comparable).
- Comparaison : ensemble identique par étude, puis présence de chaque classe (kappa).
"""
import collections
import csv
import pathlib
import re

TRI = pathlib.Path(__file__).resolve().parent / "tri"


def norm(texte):
    return re.sub(r"\s+", " ", texte.replace("’", "'")).strip()


def lire(relecteur):
    lignes = {}
    for lot in "abc":
        with (TRI / f"analyse-{relecteur}-{lot}.tsv").open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                lignes[r["id"]] = r
    return lignes


def couples(cellule):
    out = {}
    for entrée in cellule.split(";"):
        if entrée.strip():
            technique, défaut, statut = (norm(x) for x in entrée.split("|"))
            défaut = "autre" if défaut.startswith("autre (") else défaut
            out.setdefault((technique, défaut), set()).add(statut)
    return out


def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = collections.Counter(a), collections.Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n / n
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def main():
    F, C = lire("fable"), lire("codex")
    ids = sorted(F)
    assert set(F) == set(C) and len(ids) == 30, "30 études attendues des deux côtés"
    for champ in ("portee_approche", "portee_evaluee"):
        a, b = [norm(F[i][champ]) for i in ids], [norm(C[i][champ]) for i in ids]
        po, k = kappa(a, b)
        écarts = [i for i, x, y in zip(ids, a, b) if x != y]
        print(f"{champ} : {sum(x == y for x, y in zip(a, b))}/30 ({po:.1%}), kappa {k:.2f} ; écarts {', '.join(écarts)}")
        print("  Fable", dict(collections.Counter(a)), "\n  GPT  ", dict(collections.Counter(b)))
    communs = seulsF = seulsC = statut_ok = statut_n = 0
    écarts_statut = []
    techniques_diff = []
    for i in ids:
        cf, cc = couples(F[i]["defauts_statut"]), couples(C[i]["defauts_statut"])
        communs += len(cf.keys() & cc.keys())
        seulsF += len(cf.keys() - cc.keys())
        seulsC += len(cc.keys() - cf.keys())
        for k in cf.keys() & cc.keys():
            if k[1] != "autre":
                statut_n += 1
                statut_ok += cf[k] == cc[k]
                if cf[k] != cc[k]:
                    écarts_statut.append(f"{i} ({k[1]})")
        df = {d for _, d in cf} ; dc = {d for _, d in cc}
        for d in sorted(df & dc):
            tf = {t for t, x in cf if x == d}; tc = {t for t, x in cc if x == d}
            if tf != tc:
                techniques_diff.append(f"{i} ({d})")
    union = communs + seulsF + seulsC
    print(f"couples technique-défaut : {communs} communs sur {union} ({communs / union:.1%}) ; "
          f"{seulsF} chez Fable seul, {seulsC} chez GPT seul")
    print(f"statut sur les couples communs hors « autre » : {statut_ok}/{statut_n} ({statut_ok / statut_n:.1%}) ; "
          f"écarts : {'; '.join(écarts_statut)}")
    print("même défaut, technique différente :", "; ".join(techniques_diff))
    classes = ("outil statique", "même outil sans exploration", "autre approche dynamique", "humain", "aucune")
    ens = {r: {i: {norm(x) for x in D[i]["comparaison_classe"].split(";") if x.strip()} for i in ids}
           for r, D in (("F", F), ("C", C))}
    égaux = sum(ens["F"][i] == ens["C"][i] for i in ids)
    print(f"comparaison, ensemble identique : {égaux}/30")
    for c in classes:
        a = [c in ens["F"][i] for i in ids]; b = [c in ens["C"][i] for i in ids]
        po, k = kappa(a, b)
        print(f"  {c} : Fable {sum(a)}, GPT {sum(b)}, accord {po:.1%}, kappa {k:.2f}")


if __name__ == "__main__":
    main()
