#!/usr/bin/env python3
"""Lot à trier de la chaîne V3 : branches C1, C2, C3 et C5 (C4 écartée, décision du 2026-11-24).

Réunit les notices des quatre branches sur OpenAlex, ACM, IEEE et Springer, fusionne les doublons
entre bases (même DOI, ou même titre normalisé de plus de 25 caractères : `norm_doi` et
`norm_titre` de `dedoublonner.py`, importées et non modifiées), puis écarte tout groupe dont un DOI
ou un titre est déjà connu. La fusion passe **avant** l'écart : un préprint inconnu dont la version
publiée est au corpus part avec elle.

Déjà connus, dans cet ordre de motif : le corpus de la V2 (`corpus-brut.tsv`, E…), la première
itération du snowballing (`tri/snowball-candidats.tsv`, S…), la seconde
(`tri/snowball-iter2-candidats.tsv`, S…), les études F… (`tri/lot2-titres.tsv`,
`tri/passe2-etudes.tsv`) et D… (`tri/snowball-resumes-fusion.tsv`).

Entrées :
- OpenAlex : exports des morceaux de C1, C2, C3, C5 dans le cache de `chaine-v3-mesure.py`
  (`~/.cache/chaine-v3-mesure/`), lus sans appel ; résumés des seuls candidats retenus,
  demandés par identifiant (deux appels, User-Agent générique) et gardés dans le même cache ;
- ACM, IEEE : `export-<base>-v3.json` et `resumes-<base>-v3.json` (`exporter-v3.js`) ;
- Springer : `springer-v3-retenus.tsv` et `resumes-springer-v3.json` (`springer-v3.py filtrer`).

    python3 recherche/dedoublonner-v3.py [chiffres.json]   -> tri/v3-candidats.tsv (et les chiffres du bilan)
"""
import collections
import csv
import datetime
import hashlib
import importlib.util
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

sys.dont_write_bytecode = True
ICI = pathlib.Path(__file__).parent
sys.path.insert(0, str(ICI))
from dedoublonner import norm_doi, norm_titre  # noqa: E402

BRANCHES = ["C1", "C2", "C3", "C5"]
BASES = ["acm", "ieee", "openalex", "springer"]
UA = {"User-Agent": "sms-mesure/0.1"}


def mesure():
    spec = importlib.util.spec_from_file_location("chaine_v3_mesure", ICI / "chaine-v3-mesure.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


M = mesure()


def propre(t):
    return re.sub(r"\s+", " ", str(t or "")).strip()


# ---------------------------------------------------------------- notices brutes
def openalex():
    """Exports par morceau, depuis le cache seulement : un appel réseau ici serait une erreur."""
    def interdit(*a, **k):
        raise RuntimeError("appel OpenAlex non prévu : l'export doit être en cache")
    vrai = M.urllib.request.urlopen
    M.urllib.request.urlopen = interdit
    notices = []
    try:
        for c in BRANCHES:
            vus = set()
            for morceau in M.MORCEAUX[c]:
                for n in M.exporter(M.texte(morceau)):
                    if n["openalex"] in vus:
                        continue  # même notice dans deux morceaux d'une branche : une seule notice brute
                    vus.add(n["openalex"])
                    notices.append({**n, "base": "openalex", "branche": c, "resume": ""})
        v2 = {n["openalex"] for b in M.V2 for n in M.exporter(M.texte(b))}
    finally:
        M.urllib.request.urlopen = vrai
    return notices, v2


def navigateur(base):
    d = json.loads((ICI / f"export-{base}-v3.json").read_text())
    resumes = json.loads((ICI / f"resumes-{base}-v3.json").read_text())
    notices = [{**n, "base": base, "resume": resumes.get(n["doi"] or n["titre"], "")} for n in d["notices"]]
    return notices, d


def springer():
    resumes = json.loads((ICI / "resumes-springer-v3.json").read_text())
    notices = []
    with (ICI / "springer-v3-retenus.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            for c in r["branches"].split("+"):
                notices.append({"base": "springer", "branche": c, "doi": r["doi"], "titre": r["titre"],
                                "annee": r["annee"], "lieu": r["publication"], "type": r["type"],
                                "resume": resumes.get(r["doi"], ""), "cache": r["cache"]})
    return notices


# ---------------------------------------------------------------- déjà connus
def lire_tsv(f):
    with (ICI / f).open() as h:
        return list(csv.DictReader(h, delimiter="\t"))


def connus():
    """clé (doi ou titre normalisé) -> (motif, identifiant)."""
    k = {}
    sources = [("corpus V2 (corpus-brut.tsv)", "corpus-brut.tsv"),
               ("snowballing, itération 1 (tri/snowball-candidats.tsv)", "tri/snowball-candidats.tsv"),
               ("snowballing, itération 2 (tri/snowball-iter2-candidats.tsv)", "tri/snowball-iter2-candidats.tsv"),
               ("études F (tri/lot2-titres.tsv, tri/passe2-etudes.tsv)", "tri/lot2-titres.tsv"),
               ("études F (tri/lot2-titres.tsv, tri/passe2-etudes.tsv)", "tri/passe2-etudes.tsv"),
               ("études D (tri/snowball-resumes-fusion.tsv)", "tri/snowball-resumes-fusion.tsv")]
    for motif, f in sources:
        for r in lire_tsv(f):
            if f == "tri/passe2-etudes.tsv" and not r["id"].startswith("F"):
                continue
            if f == "tri/snowball-resumes-fusion.tsv" and not r["id"].startswith("D"):
                continue
            d, t = norm_doi(r.get("doi")), norm_titre(r.get("titre"))
            if d:
                k.setdefault(("doi", d), (motif, r["id"]))
            if len(t) > 25:
                k.setdefault(("titre", t), (motif, r["id"]))
    return k


# ---------------------------------------------------------------- résumés OpenAlex
def resumes_openalex(ids):
    """Résumé reconstruit de l'index inversé, par identifiant, 50 par appel (cache, User-Agent générique)."""
    ids = sorted(ids)
    sortie = {}
    for i in range(0, len(ids), 50):
        lot = ids[i:i + 50]
        params = {"filter": "openalex:" + "|".join(lot), "per-page": 50, "select": "id,abstract_inverted_index"}
        f = M.CACHE / ("resumes-" + hashlib.sha1(json.dumps(params, sort_keys=True).encode()).hexdigest()[:20] + ".json")
        if f.exists():
            d = json.loads(f.read_text())
        else:
            time.sleep(1.5)
            url = M.API + "?" + urllib.parse.urlencode(params, safe=":|")
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                d = json.load(r)
            d["_appel"] = {"date": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
            f.write_text(json.dumps(d))
        for w in d["results"]:
            inv = w.get("abstract_inverted_index") or {}
            pos = sorted((p, mot) for mot, ps in inv.items() for p in ps)
            sortie[w["id"].rsplit("/", 1)[-1]] = " ".join(m for _, m in pos)
    return sortie


# ---------------------------------------------------------------- principal
def main():
    oa, v2_oa = openalex()
    acm, d_acm = navigateur("acm")
    ieee, d_ieee = navigateur("ieee")
    spr = springer()
    brutes = acm + ieee + oa + spr
    for n in brutes:
        n["_doi"], n["_titre"] = norm_doi(n.get("doi")), norm_titre(n.get("titre"))

    # Une « notice » est une notice d'une base, quelle que soit le nombre de branches qui la ramènent.
    def ident(n):
        return n["base"], n.get("openalex") or n["_doi"] or n["_titre"]
    notices = {}
    for n in brutes:
        notices.setdefault(ident(n), {**n, "branches": set()})["branches"].add(n["branche"])
    notices = list(notices.values())

    parent = list(range(len(notices)))

    def racine(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    par_cle, fusions_titre = {}, []
    for i, n in enumerate(notices):
        cles = ([("doi", n["_doi"])] if n["_doi"] else []) + ([("titre", n["_titre"])] if len(n["_titre"]) > 25 else [])
        for cle in cles:
            if cle in par_cle:
                j = par_cle[cle]
                if racine(i) != racine(j):
                    if cle[0] == "titre" and n["_doi"] and notices[j]["_doi"] and n["_doi"] != notices[j]["_doi"]:
                        fusions_titre.append((notices[j]["_doi"], n["_doi"], propre(n["titre"])))
                    parent[racine(i)] = racine(j)
            else:
                par_cle[cle] = i
    groupes = collections.defaultdict(list)
    for i in range(len(notices)):
        groupes[racine(i)].append(notices[i])
    groupes = list(groupes.values())

    k = connus()
    ORDRE = list(dict.fromkeys(m for m, _ in k.values()))
    retenus, ecartes = [], collections.defaultdict(list)
    for g in groupes:
        motif = None
        for n in g:
            for cle in ([("doi", n["_doi"])] if n["_doi"] else []) + ([("titre", n["_titre"])] if len(n["_titre"]) > 25 else []):
                if cle in k and (motif is None or ORDRE.index(k[cle][0]) < ORDRE.index(motif[0])):
                    motif = k[cle]
        if motif:
            ecartes[motif[0]].append((motif[1], g))
        else:
            retenus.append(g)

    # Résumés OpenAlex des seuls retenus.
    ids_oa = {n["openalex"] for g in retenus for n in g if n["base"] == "openalex"}
    res_oa = resumes_openalex(ids_oa) if ids_oa else {}
    for g in retenus:
        for n in g:
            if n["base"] == "openalex":
                n["resume"] = res_oa.get(n["openalex"], "")

    lignes = []
    for g in retenus:
        bases = sorted({n["base"] for n in g}, key=BASES.index)
        branches = sorted(set().union(*(n["branches"] for n in g)))
        doi = next((n["_doi"] for n in g if n["_doi"] and n["base"] != "openalex"), "") or next((n["_doi"] for n in g if n["_doi"]), "")
        ref = next((n for n in g if n["base"] in ("acm", "ieee", "springer")), g[0])
        annee = next((str(n["annee"]) for n in g if n.get("annee")), "")
        resume = max((propre(n.get("resume")) for n in g), key=len, default="")
        lignes.append({"doi": doi, "annee": annee, "titre": propre(ref["titre"]), "lieu": propre(ref.get("lieu")),
                       "type": propre(ref.get("type")), "bases": "+".join(bases), "branches": "+".join(branches),
                       "resume": resume, "_oa": sorted(n["openalex"] for n in g if n["base"] == "openalex"),
                       "_n": len(g)})
    lignes.sort(key=lambda r: (r["annee"], r["titre"].lower(), r["doi"]))
    for i, r in enumerate(lignes, 1):
        r["id"] = f"V{i:04d}"
    champs = ["id", "doi", "annee", "titre", "lieu", "type", "bases", "branches", "resume"]
    with (ICI / "tri" / "v3-candidats.tsv").open("w") as o:
        w = csv.DictWriter(o, fieldnames=champs, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(lignes)

    # ------------------------------------------------------------ bilan
    S = {}
    S["brutes_par_base_branche"] = {b: {c: sum(1 for n in brutes if n["base"] == b and n["branche"] == c) for c in BRANCHES} for b in BASES}
    S["notices_par_base"] = {b: sum(1 for n in notices if n["base"] == b) for b in BASES}
    S["notices"] = len(notices)
    S["groupes"] = len(groupes)
    S["ecartes"] = {m: {"groupes": len(v), "notices": sum(len(g) for _, g in v)} for m, v in ecartes.items()}
    S["retenus"] = len(lignes)
    S["retenus_par_bases"] = dict(collections.Counter(r["bases"] for r in lignes).most_common())
    S["retenus_par_branche"] = {c: sum(c in r["branches"].split("+") for r in lignes) for c in BRANCHES}
    S["retenus_par_combinaison"] = dict(collections.Counter(r["branches"] for r in lignes).most_common())
    S["retenus_avec_resume"] = sum(bool(r["resume"]) for r in lignes)
    S["retenus_openalex_aussi_v2_du_jour"] = sum(any(i in v2_oa for i in r["_oa"]) for r in lignes)
    S["fusions_titre_doi_differents"] = fusions_titre
    temoins = {**M.SNOWBALL, **M.AUTRES}
    etat = {}
    for wid, nom in temoins.items():
        e = next((f"écarté : {m} ({i})" for m, v in ecartes.items() for i, g in v if any(n.get("openalex") == wid for n in g)), None)
        e = e or next((f"RETENU {r['id']}" for r in lignes if wid in r["_oa"]), "absent des notices")
        etat[nom] = e
    S["controle_snowball"] = etat
    S["oa_a_trier_mesure_hors_c4"] = sum(1 for n in json.loads((ICI / "chaine-v3-mesure.json").read_text())["a_trier"]
                                         if set(n["branches"].split("+")) & set(BRANCHES))
    S["oa_retenus"] = sum("openalex" in r["bases"].split("+") for r in lignes)
    S["springer_par_cache"] = dict(collections.Counter(n["cache"] for n in spr))
    print(json.dumps({k: v for k, v in S.items() if k != "fusions_titre_doi_differents"}, ensure_ascii=False, indent=1))
    print(f"fusions par titre entre deux DOI différents : {len(fusions_titre)}")
    for a, b, t in fusions_titre:
        print(f"   {a} = {b}  « {t[:80]} »")
    sortie = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None  # chiffres bruts pour écrire tri/v3-bilan.md
    if sortie:
        sortie.write_text(json.dumps({"stats": S, "acm": d_acm["branches"], "ieee": d_ieee["branches"],
                                       "acm_date": d_acm["date"], "ieee_date": d_ieee["date"]},
                                      ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
