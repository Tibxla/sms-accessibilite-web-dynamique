#!/usr/bin/env python3
"""ScienceDirect dans le lot V3 : branches C1, C2, C3 et C5 (C4 écartée, décision du 2026-11-24).

Lit l'union des 56 sous-requêtes (`sciencedirect-v3-resultats.json`, `sciencedirect-v3.js`),
fusionne en interne les PII qui partagent un DOI ou un titre normalisé de plus de 25 caractères
(`norm_doi`, `norm_titre` de `dedoublonner.py`, importées et non modifiées), puis écarte tout
groupe déjà connu. Motif = premier fichier, dans cet ordre :

1. le corpus de la V2 (`corpus-brut.tsv`, E…) ;
2. le snowballing, itérations 1, 2 et 3 (`tri/snowball-candidats.tsv`,
   `tri/snowball-iter2-candidats.tsv`, `tri/snowball-iter3-candidats.tsv`, S…) ;
3. les études F (`tri/lot2-titres.tsv`, `tri/passe2-etudes.tsv`) et D
   (`tri/snowball-resumes-fusion.tsv`), comme dans `dedoublonner-v3.py` ;
4. le lot V3 existant, V0001 à V0200 seulement (`tri/v3-candidats.tsv`) ;
5. les résultats ScienceDirect de la V2 (`sciencedirect-resultats.json`,
   `sciencedirect-v2-resultats.json`, `sciencedirect-v2b-resultats.json`), qui n'ont que PII et
   titre : comparaison sur le PII, puis sur le titre.

Ce script n'appelle aucun réseau et ne réécrit jamais `tri/v3-candidats.tsv` : `ajouter` y
ajoute les retenues à la fin, numérotées à partir de V0201, et refuse si une ligne au-delà de
V0200 existe déjà. Le résumé vient de `resumes-sciencedirect-v3.json` (pages d'article lues par
`sciencedirect-v3.js --resumes`), vide sinon.

    python3 recherche/dedoublonner-v3-sciencedirect.py ecarter [chiffres.json]   # retenues (PII), sans rien écrire au lot
    python3 recherche/dedoublonner-v3-sciencedirect.py ajouter [chiffres.json]   # ajoute V0201… à tri/v3-candidats.tsv
"""
import collections
import csv
import datetime
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True
ICI = pathlib.Path(__file__).parent
sys.path.insert(0, str(ICI))
from dedoublonner import norm_doi, norm_titre  # noqa: E402

BRANCHES = ["C1", "C2", "C3", "C5"]
LOT = ICI / "tri" / "v3-candidats.tsv"
CHAMPS = ["id", "doi", "annee", "titre", "lieu", "type", "bases", "branches", "resume"]
S0069 = "10.1016/j.advengsoft.2012.11.004"


def propre(t):
    return re.sub(r"\s+", " ", str(t or "")).strip()


def lire_tsv(f):
    with (ICI / f).open() as h:
        return list(csv.DictReader(h, delimiter="\t"))


def cles(doi, titre, pii=None):
    d, t = norm_doi(doi), norm_titre(titre)
    return ([("pii", pii)] if pii else []) + ([("doi", d)] if d else []) + ([("titre", t)] if len(t) > 25 else [])


def connus():
    """clé -> (motif, identifiant), dans l'ordre des motifs ; plus l'état des fichiers lus."""
    k, lus = {}, {}
    sources = [("corpus V2 (corpus-brut.tsv)", "corpus-brut.tsv", None),
               ("snowballing, itération 1 (tri/snowball-candidats.tsv)", "tri/snowball-candidats.tsv", None),
               ("snowballing, itération 2 (tri/snowball-iter2-candidats.tsv)", "tri/snowball-iter2-candidats.tsv", None),
               ("snowballing, itération 3 (tri/snowball-iter3-candidats.tsv)", "tri/snowball-iter3-candidats.tsv", None),
               ("études F (tri/lot2-titres.tsv, tri/passe2-etudes.tsv)", "tri/lot2-titres.tsv", None),
               ("études F (tri/lot2-titres.tsv, tri/passe2-etudes.tsv)", "tri/passe2-etudes.tsv", "F"),
               ("études D (tri/snowball-resumes-fusion.tsv)", "tri/snowball-resumes-fusion.tsv", "D"),
               ("lot V3, V0001 à V0200 (tri/v3-candidats.tsv)", "tri/v3-candidats.tsv", "V")]
    for motif, f, prefixe in sources:
        lignes = lire_tsv(f)
        p = ICI / f
        lus[f] = {"lignes": len(lignes), "modifie": datetime.datetime.fromtimestamp(p.stat().st_mtime).isoformat(timespec="seconds")}
        for r in lignes:
            if prefixe and not r["id"].startswith(prefixe):
                continue
            if prefixe == "V" and int(r["id"][1:]) > 200:
                continue
            for c in cles(r.get("doi"), r.get("titre")):
                k.setdefault(c, (motif, r["id"]))
    motif = "ScienceDirect V2 (sciencedirect-resultats.json, -v2-, -v2b-)"
    for f in ["sciencedirect-resultats.json", "sciencedirect-v2-resultats.json", "sciencedirect-v2b-resultats.json"]:
        d = json.loads((ICI / f).read_text())
        lus[f] = {"articles": len(d["articles"])}
        for pii, titre in d["articles"].items():
            for c in cles(None, titre, pii):
                k.setdefault(c, (motif, pii))
    ordre = list(dict.fromkeys([m for m, _, _ in sources] + [motif]))
    return k, lus, ordre


def calculer():
    d = json.loads((ICI / "sciencedirect-v3-resultats.json").read_text())
    if d.get("arret"):
        print(f"ATTENTION : passage interrompu ({d['arret']['motif']})", file=sys.stderr)
    articles = list(d["articles"].values())

    # Fusion interne (deux PII, même DOI ou même titre) avant l'écart.
    parent = list(range(len(articles)))

    def racine(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    par_cle = {}
    for i, a in enumerate(articles):
        for c in cles(a["doi"], a["titre"]):
            if c in par_cle:
                parent[racine(i)] = racine(par_cle[c])
            else:
                par_cle[c] = i
    groupes = collections.defaultdict(list)
    for i in range(len(articles)):
        groupes[racine(i)].append(articles[i])
    groupes = list(groupes.values())

    k, lus, ORDRE = connus()
    retenus, ecartes = [], []
    for g in groupes:
        motif = None
        for a in g:
            for c in cles(a["doi"], a["titre"], a["pii"]):
                if c in k and (motif is None or ORDRE.index(k[c][0]) < ORDRE.index(motif[0])):
                    motif = k[c]
        (ecartes.append((motif, g)) if motif else retenus.append(g))
    return d, articles, groupes, retenus, ecartes, lus, ORDRE


def nettoyer(resume):
    """Défauts de la lecture des pages d'article, rectifiés sans rien changer au texte :
    un résumé lu deux fois (blocs imbriqués) est gardé une fois ; les déclarations de conflits
    d'intérêts qui précèdent « Background: » dans les résumés de congrès (Blood) sont retirées."""
    r = propre(resume)
    for k in range(len(r) // 2 - 2, len(r) // 2 + 3):
        if 0 < k < len(r) and r[:k].strip() == r[k:].strip():
            r = r[:k].strip()
            break
    m = re.search(r"\bBackground:", r)
    if m and m.start() < 800 and re.search(r"Consultancy|Employment|Honoraria|Research Funding", r[:m.start()]):
        r = r[m.start():]
    return r


def lignes_retenues(retenus, resumes):
    lignes = []
    for g in retenus:
        ref = g[0]
        branches = sorted({b for a in g for b in a["branches"]}, key=BRANCHES.index)
        resume = max((nettoyer((resumes.get(a["pii"]) or {}).get("resume")) for a in g), key=len, default="")
        lignes.append({"doi": norm_doi(next((a["doi"] for a in g if a["doi"]), "")), "annee": ref["annee"],
                       "titre": propre(ref["titre"]), "lieu": propre(ref["lieu"]), "type": propre(ref["type"]),
                       "bases": "sciencedirect", "branches": "+".join(branches), "resume": resume,
                       "_pii": [a["pii"] for a in g], "_requetes": sorted({q for a in g for q in a["requetes"]})})
    lignes.sort(key=lambda r: (r["annee"], r["titre"].lower(), r["doi"]))
    for i, r in enumerate(lignes, 201):
        r["id"] = f"V{i:04d}"
    return lignes


def main():
    action = sys.argv[1] if len(sys.argv) > 1 else "ecarter"
    d, articles, groupes, retenus, ecartes, lus, ORDRE = calculer()
    f_res = ICI / "resumes-sciencedirect-v3.json"
    resumes = json.loads(f_res.read_text()) if f_res.exists() else {}
    lignes = lignes_retenues(retenus, resumes)

    S = {"date_resultats": {"debut": d.get("debut"), "fin": d.get("fin"), "arret": d.get("arret")}, "fichiers_lus": lus}
    S["par_requete"] = {q: {kk: v[kk] for kk in ("branche", "total", "recuperes", "source", "date")} for q, v in d["parRequete"].items()}
    S["par_branche"] = {c: {"sous_requetes": sum(v["branche"] == c for v in d["parRequete"].values()),
                            "somme_des_totaux": sum(v["total"] for v in d["parRequete"].values() if v["branche"] == c),
                            "pii_distincts": len({p for v in d["parRequete"].values() if v["branche"] == c for p in v["pii"]})}
                        for c in BRANCHES}
    S["union_pii"] = len(articles)
    S["groupes"] = len(groupes)
    S["fusions_internes"] = [[a["pii"] for a in g] for g in groupes if len(g) > 1]
    S["ecartes_par_motif"] = {m: sum(1 for mo, _ in ecartes if mo[0] == m) for m in ORDRE}
    S["ecartes"] = [{"motif": mo[0], "id": mo[1], "pii": [a["pii"] for a in g], "titre": g[0]["titre"], "annee": g[0]["annee"],
                     "branches": sorted({b for a in g for b in a["branches"]})} for mo, g in ecartes]
    S["retenus"] = len(lignes)
    S["retenus_par_branche"] = {c: sum(c in r["branches"].split("+") for r in lignes) for c in BRANCHES}
    S["retenus_par_combinaison"] = dict(collections.Counter(r["branches"] for r in lignes).most_common())
    S["retenus_avec_resume"] = sum(bool(r["resume"]) for r in lignes)
    S["retenus_liste"] = [{kk: r[kk] for kk in ("id", "doi", "annee", "titre", "lieu", "type", "branches", "_pii", "_requetes")} for r in lignes]
    s69 = [a for a in articles if norm_doi(a["doi"]) == S0069 or norm_titre(a["titre"]) == norm_titre("The design of RIA accessibility evaluation tool")]
    S["S0069"] = [{"pii": a["pii"], "titre": a["titre"], "requetes": a["requetes"],
                   "ecarte": next((mo for mo, g in ecartes if a in g), None)} for a in s69]

    if action == "ajouter":
        existantes = lire_tsv("tri/v3-candidats.tsv")
        if any(int(r["id"][1:]) > 200 for r in existantes):
            sys.exit("tri/v3-candidats.tsv a déjà des lignes au-delà de V0200 : rien ajouté")
        if not LOT.read_text().endswith("\n"):
            sys.exit("tri/v3-candidats.tsv ne finit pas par un saut de ligne : rien ajouté")
        with LOT.open("a") as o:
            w = csv.DictWriter(o, fieldnames=CHAMPS, delimiter="\t", lineterminator="\n", extrasaction="ignore")
            w.writerows(lignes)
        print(f"{len(lignes)} lignes ajoutées à {LOT.relative_to(ICI)}", file=sys.stderr)

    print(json.dumps({kk: v for kk, v in S.items() if kk not in ("ecartes", "retenus_liste", "fichiers_lus", "par_requete")}, ensure_ascii=False, indent=1))
    for r in lignes:
        print(f"{r['id']}  {r['annee']}  {r['branches']:6}  {' '.join(r['_pii'])}  {r['titre'][:90]}")
    if len(sys.argv) > 2:
        pathlib.Path(sys.argv[2]).write_text(json.dumps(S, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
