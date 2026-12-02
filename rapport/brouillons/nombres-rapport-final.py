#!/usr/bin/env python3
"""Nombres du rapport final (protocole, entonnoir, accords, démographie, limites) et annexes générées.

Rien n'est écrit dans recherche/ : les fichiers de tri sont seulement lus. Le kappa est celui de
recherche/accord.py (fonction kappa importée) ; accord.py lui-même n'est pas lancé, parce qu'il
réécrirait les fichiers de fusion.

    python3 rapport-6-decembre/brouillons/nombres-rapport-final.py            # nombres, par section
    python3 rapport-6-decembre/brouillons/nombres-rapport-final.py annexe-a   # LaTeX de l'annexe A
    python3 rapport-6-decembre/brouillons/nombres-rapport-final.py annexe-b   # LaTeX de l'annexe B
    python3 rapport-6-decembre/brouillons/nombres-rapport-final.py sd         # sous-requêtes ScienceDirect
    python3 rapport-6-decembre/brouillons/nombres-rapport-final.py v3-s0458   # branches V3 qui ramènent S0458
                                                                              # (cache OpenAlex de la mesure V3)
    python3 rapport-6-decembre/brouillons/nombres-rapport-final.py analyse    # QR1 à QR3 et discussion (extraction
                                                                              # et analyse consolidées, croisements.md)
    python3 rapport-6-decembre/brouillons/nombres-rapport-final.py matrice    # LaTeX : matrice technique par défaut
    python3 rapport-6-decembre/brouillons/nombres-rapport-final.py wcag       # LaTeX : critères à l'exécution
    python3 rapport-6-decembre/brouillons/nombres-rapport-final.py annexe-h   # LaTeX : analyse, une ligne par étude
"""
import collections
import csv
import importlib.util
import json
import re
import statistics
import sys
from pathlib import Path

MEMOIRE = Path(__file__).resolve().parents[2]
RECH = MEMOIRE / "recherche"
TRI = RECH / "tri"
sys.path.insert(0, str(RECH))
import accord  # noqa: E402

C = collections.Counter


def lire(nom):
    with open(TRI / nom, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def par_id(nom):
    return {r["id"]: r for r in lire(nom)}


def kappa_txt(a, b, ids):
    acc = sum(a[i] == b[i] for i in ids)
    try:
        _, k = accord.kappa({i: {"decision": a[i]} for i in ids}, {i: {"decision": b[i]} for i in ids}, ids)
        ks = f"{k:.4f}"
    except ZeroDivisionError:
        ks = "indéfini (une seule réponse)"
    return f"n={len(ids)} accord={acc}/{len(ids)} ({100 * acc / len(ids):.1f} %) kappa={ks}"


def gi(d):
    return "G" if d in ("G", "I") else "E"


BILAN = par_id("passe3-bilan.tsv")

FUSIONS = [
    ("base, titre, lot principal", "lot1-titres-fusion.tsv", "claude"),
    ("base, titre, lot Springer complémentaire", "lot2-titres-fusion.tsv", "claude"),
    ("snowballing 1, titre", "snowball-titres-fusion.tsv", "fable"),
    ("snowballing 1, résumé (avec D0001, D0002)", "snowball-resumes-fusion.tsv", "fable"),
    ("snowballing 2, titre", "snowball-iter2-titres-fusion.tsv", "fable"),
    ("snowballing 2, résumé", "snowball-iter2-resumes-fusion.tsv", "fable"),
    ("snowballing 3, titre", "snowball-iter3-titres-fusion.tsv", "fable"),
    ("snowballing 3, résumé", "snowball-iter3-resumes-fusion.tsv", "fable"),
    ("snowballing 4, titre", "snowball-iter4-titres-fusion.tsv", "fable"),
    ("snowballing 4, résumé", "snowball-iter4-resumes-fusion.tsv", "fable"),
    ("V3, titre (ACM, IEEE, OpenAlex, Springer)", "v3-titres-fusion.tsv", "fable"),
    ("V3, résumé", "v3-resumes-fusion.tsv", "fable"),
    ("V3 ScienceDirect, titre", "v3sd-titres-fusion.tsv", "fable"),
    ("V3 ScienceDirect, résumé", "v3sd-resumes-fusion.tsv", "fable"),
    ("réexamen des E7, résumé", "reexamen-e7-resumes-fusion.tsv", "fable"),
]


def accords():
    print("== Accords titre et résumé (fichiers de fusion) ; gardées = règle inclusive")
    for nom, f, r1 in FUSIONS:
        R = par_id(f)
        a = {i: R[i][f"decision_{r1}"] for i in R}
        b = {i: R[i]["decision_codex"] for i in R}
        g = sum(R[i]["decision"] == "G" for i in R)
        gg = sum(a[i] == b[i] == "G" for i in R)
        print(f"  {nom:44} {kappa_txt(a, b, list(R))} gardées={g} (par les deux {gg}) exclues={len(R) - g}")
    R = par_id("reexamen-e7-resumes-fusion.tsv")
    ids = [i for i in R if i not in ("V0057", "V0174", "V0156")]
    print(f"  {'réexamen des E7, résumé, hors V0057, V0174, V0156':44} "
          f"{kappa_txt({i: R[i]['decision_fable'] for i in ids}, {i: R[i]['decision_codex'] for i in ids}, ids)}")
    B = par_id("passe2-bilan.tsv")
    ids = [i for i in B if B[i]["decision_claude"] and B[i]["decision_codex"]]
    a2 = par_id("passe2a-extraits-fusion.tsv")
    b2 = par_id("passe2b-complets-fusion.tsv")
    ids64 = [i for i in a2 if i not in b2]
    print(f"  {'base, résumé, 64 résumés complets d emblée':44} "
          f"{kappa_txt({i: a2[i]['decision_claude'] for i in ids64}, {i: a2[i]['decision_codex'] for i in ids64}, ids64)}")
    print(f"  {'base, résumé (passe2-bilan.tsv)':44} "
          f"{kappa_txt({i: B[i]['decision_claude'] for i in ids}, {i: B[i]['decision_codex'] for i in ids}, ids)}"
          f" gardées={sum(B[i]['decision'] == 'G' for i in B)} sur {len(B)} ; sans double décision {[i for i in B if i not in ids]}")
    gg = sum(B[i]["decision_claude"] == B[i]["decision_codex"] == "G" for i in ids)
    ee = sum(B[i]["decision_claude"] == B[i]["decision_codex"] == "E" for i in ids)
    d = len(ids) - gg - ee
    print(f"  {'':44} accord positif {2 * gg / (2 * gg + d):.3f} ; accord négatif {2 * ee / (2 * ee + d):.3f}")
    print("== Texte intégral (passe3-bilan.tsv), études lues en entier par les deux relecteurs")
    dbl = [i for i, r in BILAN.items() if r["decision_fable"] and r["decision_codex"]]
    a = {i: gi(BILAN[i]["decision_fable"]) for i in dbl}
    b = {i: gi(BILAN[i]["decision_codex"]) for i in dbl}
    ordre = list(BILAN)
    premieres = [i for i in ordre[:73] if i in dbl]
    suivantes = [i for i in ordre[73:] if i in dbl]
    print(f"  toutes : {kappa_txt(a, b, dbl)}")
    print(f"  73 premières lignes (rapport du 23/11) : {kappa_txt(a, b, premieres)}")
    print(f"  lignes suivantes (depuis S0363) : {kappa_txt(a, b, suivantes)}")
    for lab, pref in (("base E, F, D", ("E", "F", "D")), ("snowballing S", ("S",)), ("V3 V", ("V",))):
        ids = [i for i in dbl if i.startswith(pref)]
        print(f"  {lab} : {kappa_txt(a, b, ids)}")
    print(f"  sans double lecture : {[i for i in BILAN if i not in dbl]}")
    print(f"  désaccords sur la décision : {[i for i in dbl if a[i] != b[i]]}")
    print(f"  même exclusion, codes différents : "
          f"{[(i, BILAN[i]['critere_fable'], BILAN[i]['critere_codex'], BILAN[i]['critere']) for i in dbl if a[i] == b[i] == 'E' and BILAN[i]['critere_fable'] != BILAN[i]['critere_codex']]}")
    arb = lire("passe3-arbitrage.tsv")
    print(f"  arbitrages (passe3-arbitrage.tsv) : {len(arb)} {[r['id'] for r in arb]}")
    print(f"  premier relecteur Opus : {[i for i, r in BILAN.items() if 'Opus' in r['regle']]}")


def voies():
    """Les 112 décisions au texte intégral, par voie d'entrée (gardées au résumé de chaque voie)."""
    G = lambda f: [r["id"] for r in lire(f) if r["decision"] == "G"]  # noqa: E731
    groupes = [("recherche en base V2 (passe résumé)", [r["id"] for r in lire("passe2-bilan.tsv") if r["decision"] == "G"]),
               ("snowballing 1", G("snowball-resumes-fusion.tsv")), ("snowballing 2", G("snowball-iter2-resumes-fusion.tsv")),
               ("snowballing 3", G("snowball-iter3-resumes-fusion.tsv")), ("snowballing 4", G("snowball-iter4-resumes-fusion.tsv")),
               ("V3 (quatre bases)", G("v3-resumes-fusion.tsv")), ("V3 ScienceDirect", G("v3sd-resumes-fusion.tsv")),
               ("réexamen des E7", G("reexamen-e7-resumes-fusion.tsv"))]
    print("== Texte intégral par voie")
    vus = set()
    for nom, ids in groupes:
        ids = [i for i in ids if i not in vus]
        vus |= set(ids)
        inc = [i for i in ids if BILAN[i]["decision"] == "I"]
        exc = C(BILAN[i]["critere"] for i in ids if BILAN[i]["decision"] == "E")
        print(f"  {nom:36} au texte={len(ids)} incluses={len(inc)} {inc}")
        print(f"  {'':36} exclues={sum(exc.values())} {dict(sorted(exc.items(), key=lambda x: int(x[0][1:])))}")
    print(f"  hors voies : {[i for i in BILAN if i not in vus]}")
    tout = C(r["critere"] for r in BILAN.values() if r["decision"] == "E")
    print(f"  total : {len(BILAN)} décisions, {sum(r['decision'] == 'I' for r in BILAN.values())} incluses, "
          f"{sum(tout.values())} exclues {dict(sorted(tout.items(), key=lambda x: int(x[0][1:])))}")
    print(f"  E11 : {[i for i, r in BILAN.items() if r['critere'] == 'E11']}")
    print("== Snowballing : candidats par sens et ensembles de départ")
    for it, f, s in (("1", "snowball-candidats.tsv", "snowball-sources.tsv"), ("2", "snowball-iter2-candidats.tsv", "snowball-iter2-sources.tsv"),
                     ("3", "snowball-iter3-candidats.tsv", "snowball-iter3-sources.tsv"), ("4", "snowball-iter4-candidats.tsv", "snowball-iter4-sources.tsv")):
        R = lire(f)
        print(f"  itération {it} : {len(R)} candidats {dict(C(r['sens'] for r in R))} ; départ {[r['id'] for r in lire(s)]}")
    print("== Réexamen des E7 (reexamen-e7.tsv)")
    R = lire("reexamen-e7.tsv")
    print(f"  inventoriées {len(R)} ; à repasser {sum(r['a_repasser'].startswith('oui') for r in R)} ; groupes {dict(C(r['groupe'] for r in R))}")
    print("== Gardées au résumé sur un seul avis : statut final")
    for f in ("passe2-bilan.tsv", "snowball-resumes-fusion.tsv", "snowball-iter2-resumes-fusion.tsv", "v3-resumes-fusion.tsv",
              "reexamen-e7-resumes-fusion.tsv"):
        seul = [r["id"] for r in lire(f) if r["decision"] == "G" and "désaccord" in r["regle"]]
        st = C("incluse" if BILAN[i]["decision"] == "I" else "E11" if BILAN[i]["critere"] == "E11" else "exclue" for i in seul)
        print(f"  {f:36} {len(seul)} {dict(st)} incluses {[i for i in seul if BILAN[i]['decision'] == 'I']}")


def controle():
    """Contrôle humain : second tour (graine 20261116), troisième tour (graine 20261202), puis les deux réunis.

    Le premier tour (étalonnage, controle1) n'est pas publié. Mêmes conventions pour chaque tour : accord
    avec la décision fusionnée à la passe tirée, avec chaque relecteur, puis avec le statut final, connu
    pour les études qui ne sont pas restées sans texte (E11)."""
    p2, t1 = par_id("passe2-bilan.tsv"), par_id("lot1-titres-fusion.tsv")
    tours = {}
    for n, suf in ((2, "2"), (3, "3")):
        tours[n] = ({r["id"]: r["passe"] for r in lire(f"controle{suf}-echantillon.tsv")},
                    {r["id"]: gi(r["decision"]) for r in lire(f"controle{suf}-thibaud.tsv")})
    # Tour 1 : étalonnage non publié ; ses fichiers ne sont pas dans le paquet public.
    premier = {r["id"] for r in lire("controle-echantillon.tsv")} if (TRI / "controle-echantillon.tsv").exists() else set()
    assert not (set(tours[2][0]) & set(tours[3][0]) or premier & (set(tours[2][0]) | set(tours[3][0]))), \
        "un même identifiant dans deux tours"
    reunis = ({**tours[2][0], **tours[3][0]}, {**tours[2][1], **tours[3][1]})

    def final(i):
        if i in BILAN:
            return ("G" if BILAN[i]["decision"] == "I" else "E"), BILAN[i]["critere"]
        if i in p2:  # gardée au titre puis décidée au résumé
            return p2[i]["decision"], "résumé"
        return t1[i]["decision"], "titre"

    for nom, (ech, th) in (("second tour (controle2-*.tsv)", tours[2]), ("troisième tour (controle3-*.tsv)", tours[3]),
                           ("tours 2 et 3 réunis", reunis)):
        print(f"== Contrôle humain, {nom}")
        ids = list(ech)
        assert set(ids) == set(th), "échantillon et décisions ne portent pas sur les mêmes études"

        def passe(i, col="decision"):
            return (p2[i] if ech[i] == "resume" else t1[i])[col]

        for lab, col in (("décision fusionnée", "decision"), ("premier relecteur", "decision_claude"), ("GPT", "decision_codex")):
            for sous in ("tout", "resume", "titre"):
                ii = [i for i in ids if sous == "tout" or ech[i] == sous]
                print(f"  {lab:20} {sous:7} {kappa_txt(th, {i: passe(i, col) for i in ii}, ii)}")
        print(f"  écarts à la décision fusionnée : {[(i, ech[i], th[i], passe(i)) for i in ids if th[i] != passe(i)]}")
        fin = {i: final(i)[0] for i in ids}
        e11 = [i for i in ids if final(i)[1] == "E11"]
        connus = [i for i in ids if i not in e11]
        print(f"  Thibaud garde {sum(th[i] == 'G' for i in ids)} sur {len(ids)} "
              f"(résumé {sum(th[i] == 'G' for i in ids if ech[i] == 'resume')}, titre {sum(th[i] == 'G' for i in ids if ech[i] == 'titre')})")
        print(f"  contre le statut final, E11 comptées exclues : {kappa_txt(th, fin, ids)}")
        print(f"  contre le statut final, hors E11 {e11} : {kappa_txt(th, fin, connus)}")
        print(f"  écarts au statut final : {[(i, ech[i], th[i], final(i)) for i in ids if th[i] != fin[i]]}")


def controle1():
    if not (TRI / "controle-thibaud.tsv").exists():
        return  # tour 1 non publié : absent du paquet public
    print("== Contrôle humain, premier tour, écarté comme étalonnage (controle-*.tsv)")
    ech = {r["id"]: r["passe"] for r in lire("controle-echantillon.tsv")}
    th = {r["id"]: gi(r["decision"]) for r in lire("controle-thibaud.tsv") if r["decision"].strip()}
    p2, t1 = par_id("passe2-bilan.tsv"), par_id("lot1-titres-fusion.tsv")
    for sous in ("tout", "resume", "titre"):
        ii = [i for i in th if sous == "tout" or ech[i] == sous]
        fus = {i: (p2[i] if ech[i] == "resume" else t1[i])["decision"] for i in ii}
        print(f"  décision fusionnée {sous:7} {kappa_txt(th, fus, ii)}")
    print(f"  {len(ech)} décisions tirées, {len(th)} remplies")


def demographie():
    X = lire("extraction-consolidee.tsv")
    print(f"== Démographie ({len(X)} études, extraction-consolidee.tsv)")
    an = C(int(r["annee"]) for r in X)
    print(f"  années {dict(sorted(an.items()))}")
    print(f"  2012-2019 : {sum(v for k, v in an.items() if k <= 2019)} ; 2021-2025 : {sum(v for k, v in an.items() if 2021 <= k <= 2025)} ; 2026 : {an[2026]}")
    print(f"  type de lieu {dict(C(r['type_lieu'] for r in X))}")
    pre = [r for r in X if r["type_lieu"] == "préprint"]
    print(f"  préprints {[(r['id'], r['annee']) for r in pre]}")
    lieux = C()
    for r in X:
        l = r["lieu"]
        for cle in ("W4A", "ICSE", "ESEC/FSE", "ASE", "ICST", "ICSME", "CHI", "ITAP", "ICMI", "GoodIT", "ECML", "UIST",
                    "arXiv", "Preprints.org", "Software Engineering", "Programming Languages", "Advances in Engineering",
                    "Universal Access", "Computer and Communication", "Multimodal End-2-End"):
            if cle in l:
                lieux[cle] += 1
                break
        else:
            lieux["?" + l] += 1
    print(f"  lieux {dict(lieux.most_common())}")
    pays = C(p.strip() for r in X for p in r["pays"].split(";"))
    print(f"  pays {dict(pays.most_common())} ; affiliations {sum(pays.values())} ; binationales {[r['id'] for r in X if ';' in r['pays']]}")
    eq = C()
    for r in X:
        e = r["equipe"]
        cle = ("USC Halfond" if "Halfond" in e else "LaSIGE" if re.search("lasige", e, re.I) else
               "UCI Malek" if "Malek" in e else "UW Wobbrock" if "Wobbrock" in e else "autre")
        eq[cle] += 1
    print(f"  équipes {dict(eq)}")
    autres = [r for r in X if not re.search("Halfond|lasige|Malek|Wobbrock", r["equipe"], re.I)]
    print(f"  autres équipes : {len(autres)}, dont 2026 : {sum(r['annee'] == '2026' for r in autres)}")
    print(f"  type de recherche {dict(C(r['type_recherche'] for r in X))}")
    contrib = C(v.strip() for r in X for v in r["type_contribution"].split(";"))
    print(f"  contributions {dict(contrib.most_common())}")
    print(f"  fiabilité douteuse {[r['id'] for r in X if r['fiabilite'].startswith('douteuse')]}")


def base_v2():
    """Recherche en base V2 : études rendues par une seule base, motifs au titre et au résumé (code du premier relecteur)."""
    with open(RECH / "corpus-brut.tsv", encoding="utf-8") as f:
        R = list(csv.DictReader(f, delimiter="\t"))
    print(f"== Recherche en base V2 : {len(R)} groupes (corpus-brut.tsv)")
    print(f"  rendues par une seule base {dict(C(r['bases'] for r in R if '+' not in r['bases']))}")
    titre = C()
    for f in ("lot1-titres-fusion.tsv", "lot2-titres-fusion.tsv"):
        for r in lire(f):
            if r["decision"] == "E":
                titre[r["critere_claude"]] += 1
    print(f"  motifs au titre {dict(sorted(titre.items(), key=lambda x: int(x[0][1:])))} total {sum(titre.values())}")
    src = {}
    for f in ("passe2a-extraits-fusion.tsv", "passe2b-complets-fusion.tsv", "passe2c-complets-fusion.tsv"):
        for r in lire(f):
            src[r["id"]] = r["critere_claude"]
    for f in ("passe2d-sciencedirect-claude.tsv", "passe2e-fable.tsv"):
        for r in lire(f):
            src[r["id"]] = r["critere"]
    resume = C(src.get(r["id"], "") or "sans code" for r in lire("passe2-bilan.tsv") if r["decision"] == "E")
    print(f"  motifs au résumé {dict(resume)} total {sum(resume.values())}")


def sensibilite():
    X = [r["id"] for r in lire("extraction-consolidee.tsv")]
    v2 = [i for i in X if i.startswith("E")]
    print("== Part du corpus trouvée par la chaîne V2 (recherche du 8 novembre)")
    print(f"  {len(v2)} sur {len(X)} ({100 * len(v2) / len(X):.0f} %) ; autres voies {[i for i in X if i not in v2]}")


# ------------------------------------------------------------------ LaTeX
def tex(s):
    s = s.replace("\\", "\\textbackslash{}")
    for a, b in (("&", "\\&"), ("%", "\\%"), ("$", "\\$"), ("#", "\\#"), ("_", "\\_"), ("{", "\\{"), ("}", "\\}"),
                 ("~", "\\textasciitilde{}"), ("^", "\\textasciicircum{}")):
        s = s.replace(a, b)
    s = s.replace("’", "'").replace("–", "-").replace("—", "-")
    return s


def titres():
    T = {}
    for f in ("lot1-titres.tsv", "lot2-titres.tsv", "snowball-candidats.tsv", "snowball-iter2-candidats.tsv",
              "snowball-iter3-candidats.tsv", "snowball-iter4-candidats.tsv", "v3-candidats.tsv", "snowball-resumes-fusion.tsv"):
        for r in lire(f):
            T.setdefault(r["id"], (r.get("annee", ""), r["titre"]))
    return T


CLES = {"S0065": "fernandes2012w4a", "S0069": "abudoush2013", "E0174": "fernandes2013w4a", "E0166": "fernandes2013chapitre",
        "S0096": "watanabe2017uais", "S0099": "henka2015itap", "S0458": "ohara2016ijcce", "S0154": "panchekha2019oopsla",
        "E0324": "bostic2021arxiv", "E0327": "chiou2021fse", "E0391": "chiou2023chi", "E0395": "chiou2023icse",
        "E0435": "chiou2024icse", "E0469": "rosamartins2024", "E0511": "jain2025ase", "E0600": "ge2026arxiv",
        "E0606": "mishra2026arxiv", "E0624": "chaniotaki2026", "E0627": "mihaita2026lncs", "E0649": "fliti2026arxiv",
        "E0651": "wanscher2026icmi", "E0665": "zhong2026arxiv", "E0668": "majidi2026goodit", "E0672": "winn2026icst",
        "E0681": "santana2026w4a", "E0694": "he2026fse", "E0698": "bhagat2026w4a", "E0700": "pujari2026w4a",
        "V0192": "zhong2026uist", "V0197": "lobo2026preprints"}
AUTEURS = {"S0065": "Fernandes \\emph{et al.}", "S0069": "Abu Doush \\emph{et al.}", "E0174": "Fernandes \\emph{et al.}",
           "E0166": "Fernandes \\emph{et al.}", "S0096": "Watanabe \\emph{et al.}", "S0099": "Henka \\emph{et al.}",
           "S0458": "Ohara \\emph{et al.}", "S0154": "Panchekha \\emph{et al.}", "E0324": "Bostic \\emph{et al.}",
           "E0327": "Chiou \\emph{et al.}", "E0391": "Chiou \\emph{et al.}", "E0395": "Chiou \\emph{et al.}",
           "E0435": "Chiou \\emph{et al.}", "E0469": "Rosa Martins \\emph{et al.}", "E0511": "Jain \\emph{et al.}",
           "E0600": "Ge \\emph{et al.}", "E0606": "Mishra \\emph{et al.}", "E0624": "Chaniotaki \\emph{et al.}",
           "E0627": "Mihăiţă et Sor", "E0649": "Fliti \\emph{et al.}", "E0651": "Wanscher \\emph{et al.}",
           "E0665": "Zhong \\emph{et al.}", "E0668": "Majidi \\emph{et al.}", "E0672": "Winn \\emph{et al.}",
           "E0681": "Santana \\emph{et al.}", "E0694": "He \\emph{et al.}", "E0698": "Bhagat \\emph{et al.}",
           "E0700": "Pujari", "V0192": "Zhong \\emph{et al.}", "V0197": "Lobo et Abdelrazek"}
LIEUX = {"S0065": "W4A", "S0069": "Adv. Eng. Software", "E0174": "W4A", "E0166": "chapitre d'ouvrage, Springer",
         "S0096": "UAIS", "S0099": "ITAP", "S0458": "IJCCE", "S0154": "PACMPL (OOPSLA)", "E0324": "arXiv",
         "E0327": "ESEC/FSE", "E0391": "CHI", "E0395": "ICSE", "E0435": "ICSE", "E0469": "W4A", "E0511": "ASE",
         "E0600": "arXiv", "E0606": "arXiv", "E0624": "ICSME", "E0627": "ECML PKDD", "E0649": "arXiv",
         "E0651": "ICMI Companion", "E0665": "arXiv", "E0668": "GoodIT", "E0672": "ICST", "E0681": "W4A",
         "E0694": "PACMSE (FSE)", "E0698": "W4A", "E0700": "W4A", "V0192": "UIST Adjunct", "V0197": "Preprints.org"}
COURT = {"navigation au clavier simulée": "clavier simulé", "agent fondé sur un LLM": "agent fondé sur un LLM",
         "crawler d'états": "crawler d'états", "rendu multi-tailles": "rendu multi-tailles",
         "lecteur d'écran piloté": "lecteur d'écran piloté", "rejeu ou parcours scripté": "parcours scripté"}
ANNEE_AFFICHEE = {"S0069": "2012", "S0096": "2015"}  # première mise en ligne (convention du rapport)


def annexe_a():
    X = lire("extraction-consolidee.tsv")
    X.sort(key=lambda r: (int(ANNEE_AFFICHEE.get(r["id"], r["annee"])), r["id"][0] != "S" and r["id"][0] != "E", r["id"]))
    for r in X:
        tech = []
        for v in r["technique"].split(";"):
            v = v.strip()
            if v.startswith("autre (modèles d'utilisateurs"):
                tech.append("modèles d'utilisateurs simulés")
            elif v.startswith("autre (sonde de balayage"):
                tech.append("sonde qui soumet une saisie fautive")
            else:
                tech.append(COURT.get(v, v))
        print(f"{r['id']} & {AUTEURS[r['id']]} \\cite{{{CLES[r['id']]}}} & {ANNEE_AFFICHEE.get(r['id'], r['annee'])} & "
              f"{LIEUX[r['id']]} & {' ; '.join(tech)}\\\\")


def decision_txt(r):
    g = r["regle"]
    if g.startswith("doublon"):
        return "doublon (E9) de " + ("E0166" if "E0166" in g else "S0096")
    if "doublon de S0065" in g:
        return "accord, doublon de S0065"
    if g.startswith("sans PDF : version publiée"):
        return "décision du préprint E0294"
    if g.startswith("sans PDF, tranché"):
        return "tranchée par moi, sur le résumé public"
    if "après le gel" in g:
        return "accord, PDF reçu après le gel"
    if "Opus" in g and g.startswith("accord"):
        return "accord (premier relecteur : Opus)"
    if "réexamen des E7" in g:
        return "accord, réexamen des E7"
    if g.startswith("accord"):
        if "ordre de priorité" in g:
            return "accord, code par l'ordre de priorité"
        if "à confirmer" in g:
            return "accord, code à confirmer"
        return "accord"
    if "(code)" in g or g.startswith("code tranché"):
        return "code tranché par moi" + (" (premier relecteur : Opus)" if "Opus" in g else "")
    if r["decision_fable"] == "E" and r["decision_codex"] == "E":
        return "code tranché par moi"  # accord sur l'exclusion, seul le code différait
    if "règle du 14/11" in g:
        return "tranchée par moi, contre deux avis d'inclusion"
    return "tranchée par moi"


def annexe_b():
    T = titres()
    R = [r for r in BILAN.values() if r["decision"] == "E"]
    print("% Exclues sur le fond")
    for r in sorted((r for r in R if r["critere"] != "E11"), key=lambda r: (r["id"][0] != "E", r["id"][0], r["id"])):
        an, ti = T[r["id"]]
        print(f"{r['id']} & {an} & {tex(ti)} & {r['critere']} & {decision_txt(r)}\\\\")
    print("% E11")
    for r in sorted((r for r in R if r["critere"] == "E11"), key=lambda r: (r["id"][0], r["id"])):
        an, ti = T[r["id"]]
        motif = r["regle"].split(":", 1)[1].strip() if ":" in r["regle"] else r["regle"]
        print(f"{r['id']} & {an} & {tex(ti)} & {tex(motif)}\\\\")


def sd():
    for f, lab in (("sciencedirect-resultats.json", "8 novembre"), ("sciencedirect-v2-resultats.json", "16 novembre, première passe"),
                   ("sciencedirect-v2b-resultats.json", "16 novembre, seconde passe")):
        d = json.load(open(RECH / f, encoding="utf-8"))["parRequete"]
        print(f"% {f} : {len(d)} sous-requêtes ({lab})")
        for k, v in d.items():
            print(f"\\requete{{{tex(k)} ({v['total']}) {tex(v['requete'])}}}")
    d = json.load(open(RECH / "sciencedirect-v3-requetes.json", encoding="utf-8"))
    res = json.load(open(RECH / "sciencedirect-v3-resultats.json", encoding="utf-8"))
    pr = res.get("parRequete", {})
    print(f"% sciencedirect-v3-requetes.json : {len(d['requetes'])} sous-requêtes")
    for q in d["requetes"]:
        n = pr.get(q["id"], {}).get("total", "?")
        print(f"\\requete{{{tex(q['id'])} ({n}) {tex(q['requete'])}}}")


def v3_s0458():
    spec = importlib.util.spec_from_file_location("mesure", RECH / "chaine-v3-mesure.py")
    M = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(M)
    orig = M.get

    def get(params):  # cache seulement : aucun appel réseau
        import hashlib
        cle = hashlib.sha1(json.dumps(params, sort_keys=True).encode()).hexdigest()[:20]
        if not (M.CACHE / f"{cle}.json").exists():
            raise SystemExit("absent du cache, arrêt")
        return orig(params)

    M.get = get
    for b in M.V2:
        print("V2", b, "W4254575862" in {n["openalex"] for n in M.exporter(M.texte(b))})
    for c, ms in M.MORCEAUX.items():
        for m in ms:
            ids = {n["openalex"] for n in M.exporter(M.texte(m))}
            print(c, m, f"{len(ids)} notices", "S0458 ramenée" if "W4254575862" in ids else "")


# ------------------------------------------------------------------ Analyse (QR1 à QR3, discussion)
# Lecture seule de extraction-consolidee.tsv, analyse-consolidee.tsv et cartographie/croisements.md.
# Ni croisements.py ni accord-analyse.py ne sont lancés (ils écrivent).
TECHS = ["navigation au clavier simulée", "agent fondé sur un LLM", "crawler d'états", "rendu multi-tailles",
         "lecteur d'écran piloté", "rejeu ou parcours scripté", "autre"]
DEFAUTS = ["élément inatteignable au clavier", "piège au clavier", "ordre du focus", "focus invisible",
           "rôle ou état ARIA incorrect", "contenu dynamique non annoncé", "effort de navigation", "boîte de dialogue",
           "perte de contenu au reflow", "perte du focus", "élément atteint mais non activable",
           "changement de contexte inattendu", "erreur de formulaire", "contenu au survol ou au focus",
           "contenu en mouvement", "nom accessible ou étiquette manquant", "alternative textuelle",
           "contraste ou couleur seule", "structure et repères", "taille de cible ou de texte",
           "échecs aux règles dans les états atteints", "autre"]
DEFAUT_COURT = {"élément inatteignable au clavier": "élément inatteignable au clavier", "piège au clavier": "piège au clavier",
                "ordre du focus": "ordre du focus", "focus invisible": "focus invisible",
                "rôle ou état ARIA incorrect": "rôle ou état ARIA incorrect",
                "contenu dynamique non annoncé": "contenu dynamique non annoncé", "effort de navigation": "effort de navigation",
                "boîte de dialogue": "boîte de dialogue", "perte de contenu au reflow": "perte de contenu à la réorganisation",
                "perte du focus": "perte du focus", "élément atteint mais non activable": "élément atteint, non activable",
                "changement de contexte inattendu": "changement de contexte inattendu",
                "erreur de formulaire": "erreur de formulaire", "contenu au survol ou au focus": "contenu au survol ou au focus",
                "contenu en mouvement": "contenu en mouvement", "nom accessible ou étiquette manquant": "nom accessible ou étiquette",
                "alternative textuelle": "alternative textuelle", "contraste ou couleur seule": "contraste ou couleur seule",
                "structure et repères": "structure et repères", "taille de cible ou de texte": "taille de cible ou de texte",
                "échecs aux règles dans les états atteints": "échecs aux règles, par état", "autre": "autre"}
DEFAUT_ABR = {"élément inatteignable au clavier": "inatteignable", "piège au clavier": "piège", "ordre du focus": "ordre du focus",
              "focus invisible": "focus invisible", "rôle ou état ARIA incorrect": "ARIA",
              "contenu dynamique non annoncé": "non annoncé", "effort de navigation": "effort", "boîte de dialogue": "dialogue",
              "perte de contenu au reflow": "réorganisation", "perte du focus": "perte du focus",
              "élément atteint mais non activable": "non activable", "changement de contexte inattendu": "changement de contexte",
              "erreur de formulaire": "erreur de formulaire", "contenu au survol ou au focus": "survol",
              "contenu en mouvement": "mouvement", "nom accessible ou étiquette manquant": "nom accessible",
              "alternative textuelle": "alternative textuelle", "contraste ou couleur seule": "contraste",
              "structure et repères": "structure", "taille de cible ou de texte": "taille",
              "échecs aux règles dans les états atteints": "règles par état"}
STATUTS = ["démontré", "échec rapporté", "visé"]
HORS_MATRICE = ("partie non dynamique",)
LIGNEE_HALFOND = "University of Southern California"
PERIODES = ((0, 2015, "jusqu'à 2015"), (2016, 2020, "2016 à 2020"), (2021, 2024, "2021 à 2024"), (2025, 2025, "2025"),
            (2026, 2026, "2026"))

# Unité des sujets, relevée dans la colonne « note » de l'extraction (pages, sites, URI). La colonne
# sujets_nombre ne porte que le nombre.
UNITES = {"E0327": "pages", "E0391": "pages", "E0395": "pages", "E0435": "pages", "E0672": "pages", "E0694": "pages",
          "E0606": "pages", "E0665": "pages", "E0651": "pages", "E0668": "pages", "E0681": "pages",
          "S0154": "pages", "E0698": "pages",
          "E0624": "sites ou applications", "E0511": "sites ou applications", "E0600": "sites ou applications",
          "E0649": "sites ou applications", "S0458": "sites ou applications", "E0469": "sites ou applications",
          "E0166": "sites ou applications", "V0197": "sites ou applications", "E0627": "sites ou applications",
          "E0700": "sites ou applications",
          # S0065 : « a total of 50 Web applications » (p. 3) ; rangée à tort dans les pages jusqu'au 2026-12-01.
          "S0065": "sites ou applications",
          "E0174": "URI", "S0096": "pages et bibliothèques (13 + 9)"}

# Les cinq arbitrages de portée encore à valider (tête de analyse-ecarts.md) : valeur de rechange.
PORTEE_RECHANGE = {("E0324", "portee_evaluee"): "pas d'évaluation",
                   ("E0600", "portee_evaluee"): "parcours sur plusieurs pages",
                   ("E0624", "portee_approche"): "parcours sur plusieurs pages",
                   ("E0624", "portee_evaluee"): "parcours sur plusieurs pages",
                   ("E0694", "portee_approche"): "parcours sur plusieurs pages",
                   ("E0700", "portee_evaluee"): "états d'une page"}

# Critères des WCAG 2.2, niveaux A et AA, dont la vérification demande d'agir sur la page : liste dressée
# pour ce rapport, après le codage (ma lecture des énoncés). Intitulés et appartenance aux niveaux A et AA
# contrôlés sur la table A.1 de l'EN 301 549 (references/normes). Colonnes : intitulé, ce qu'il faut exécuter.
WCAG_EXEC = [
    ("1.3.4", "Orientation", "faire pivoter l'affichage"),
    ("1.4.2", "Contrôle du son", "laisser jouer le son, chercher la commande"),
    ("1.4.4", "Redimensionnement du texte", "agrandir le texte à 200 \\%"),
    ("1.4.10", "Réorganisation du contenu", "réduire la fenêtre à 320 px"),
    ("1.4.12", "Espacement du texte", "modifier les espacements"),
    ("1.4.13", "Contenu au survol ou au focus", "survoler, donner le focus, fermer"),
    ("2.1.1", "Clavier", "atteindre et activer chaque fonction au clavier"),
    ("2.1.2", "Pas de piège au clavier", "entrer dans chaque composant et en sortir"),
    ("2.1.4", "Raccourcis à caractère unique", "presser des touches de caractère"),
    ("2.2.1", "Réglage du délai", "attendre l'expiration d'un délai"),
    ("2.2.2", "Mettre en pause, arrêter, masquer", "laisser le contenu défiler, chercher la commande"),
    ("2.4.3", "Ordre du focus", "parcourir la page à la tabulation"),
    ("2.4.7", "Focus visible", "donner le focus à chaque élément et l'observer"),
    ("2.4.11", "Focus non masqué (minimum)", "donner le focus, vérifier qu'il n'est pas recouvert"),
    ("2.5.1", "Gestes du pointeur", "exécuter un geste à plusieurs points ou un tracé"),
    ("2.5.2", "Annulation de l'action du pointeur", "appuyer puis relâcher hors de la cible"),
    ("2.5.7", "Mouvements de glissement", "faire glisser un élément"),
    ("3.2.1", "Au focus", "donner le focus, guetter un changement de contexte"),
    ("3.2.2", "À la saisie", "changer la valeur d'un champ"),
    ("3.2.3", "Navigation cohérente", "comparer plusieurs pages"),
    ("3.2.4", "Identification cohérente", "comparer plusieurs pages"),
    ("3.2.6", "Aide cohérente", "comparer plusieurs pages"),
    ("3.3.1", "Identification des erreurs", "soumettre une saisie fautive"),
    ("3.3.3", "Suggestion après une erreur", "soumettre une saisie fautive"),
    ("3.3.4", "Prévention des erreurs", "aller au bout d'une transaction"),
    ("3.3.7", "Saisie redondante", "dérouler un processus en plusieurs étapes"),
    ("3.3.8", "Authentification accessible (minimum)", "s'authentifier"),
    ("4.1.3", "Messages d'état", "provoquer un message, écouter son annonce"),
]
WCAG_PLUSIEURS_PAGES = ("3.2.3", "3.2.4", "3.2.6", "3.3.4", "3.3.7")
# Citations qui ne passent pas par une exécution, d'après la colonne « note » de l'extraction : V0192 tranche
# ces critères par ses seuls vérificateurs déterministes, sur la page chargée ; E0698 suit une numérotation de
# travail (son 2.4.11 est l'apparence du focus). Elles restent comptées, en italique dans le tableau.
WCAG_SANS_EXEC = {("V0192", "1.4.4"), ("V0192", "1.4.12"), ("V0192", "2.1.1"), ("V0192", "2.2.1"), ("E0698", "2.4.11")}
# Critères jamais cités que Mishra et al. (E0606) mettent en œuvre sans cas positif : libellés « autre » visés.
WCAG_VISES_E0606 = {"1.3.4": "orientation d'affichage imposée", "1.4.2": "son automatique sans commande",
                    "2.1.4": "raccourci à caractère unique", "2.5.1": "geste de pointage complexe",
                    "3.3.4": "opération engageante sans vérification"}

# Nie et al. 2024, tableau II : les 22 types de défauts dont la plateforme comprend le web (12 « web »,
# 4 « app,web », 6 « app,web,vr »). Correspondance avec le vocabulaire de la passe d'analyse : ma lecture.
# Valeur : libellés de défaut du corpus, ou fragments de libellés « autre (…) » ; liste vide = aucun.
NIE_WEB = {
    11: ("Dialog focus not initialized", ["boîte de dialogue"]),
    12: ("Dialog focus is not limited", ["boîte de dialogue"]),
    13: ("Dialog box cannot be closed", ["piège au clavier"]),
    14: ("Unable to access certain elements or functions from the keyboard", ["élément inatteignable au clavier"]),
    15: ("Keyboard Traps", ["piège au clavier"]),
    34: ("blank title", ["structure et repères"]),
    18: ("Top checkbox", []),
    53: ("label order", ["autre (ordre de lecture"]),
    28: ("Web content is truncated or hidden at small viewport sizes", ["perte de contenu au reflow"]),
    33: ("Incorrect label content for UI elements", ["nom accessible ou étiquette manquant"]),
    36: ("Web page cannot translate content into sign language", ["langue des signes"]),
    47: ("Using AJAX and JavaScript", ["contenu dynamique non annoncé", "rôle ou état ARIA incorrect"]),
    8: ("Facial recognition doesn't work", []),
    24: ("Lack of labelling", ["alternative textuelle", "nom accessible ou étiquette manquant"]),
    46: ("ui elements are not supported by screen readers", ["rôle ou état ARIA incorrect"]),
    50: ("Screen readers do not navigate elements according to their hierarchical order", ["ordre du focus", "autre (ordre de lecture"]),
    20: ("Visual details in the video not described in the audio", ["audiodescription"]),
    21: ("Lack of subtitles in the video", ["sous-titres"]),
    39: ("Rapid dialogue or slurred pronunciation", []),
    40: ("The fast pace of audiovisual media", []),
    41: ("Insufficient reading time for on-screen text", []),
    42: ("Complex narrative structure", []),
}
# Rapprochements larges (ma lecture) : le type de Nie et le défaut du corpus ne disent pas la même exigence.
# Les autres types rapprochés le sont au libellé près. Type 36 : Nie vise la traduction du contenu d'une page
# en langue des signes, E0681 la présence d'une interprétation pour une vidéo préenregistrée (critère 1.2.6).
NIE_LARGES = {13, 34, 53, 33, 36, 47, 46, 50}
NIE_OUTILLES = {11, 12, 13, 14, 15, 28, 33, 24, 46, 50, 20, 21}  # colonne « Detected Or Repaired By Tool » cochée

# Tableau des comparaisons directes à un outil statique : chaque nombre écrit dans le rapport doit se lire
# dans la cellule comparaison_resultat de l'étude (analyse-consolidee.tsv).
COMPARAISONS_RAPPORT = {
    "E0327": ["60 pages", "68 %", "70 %", "83 %", "27 %", "92 %", "100 %", "90 %", "0,1 min", "2 min", "19,22 min"],
    "E0391": ["20 pages", "85 %", "100 %", "57 %", "80 %", "60 %", "47 %", "97 %", "92 %", "7 min 32 s", "3 s à 23 s"],
    "E0395": ["60 pages", "88 dialogues", "72 %", "26 min 41 s"],
    "E0435": ["62 pages", "559 défauts", "0,2 %", "85 %", "94 %", "1 s", "2 s", "62 min 55 s", "60 min 04 s"],
    "E0672": ["37 pages", "93 défauts", "53 %", "80 %", "20 %", "26 %", "41 s", "58 s", "100 s"],
    "E0606": ["250 couples", "0,36", "0,90", "0,86", "0,56", "78 s"],
    "E0665": ["197 éléments", "54 pages", "79,0 %", "6,9 %", "37,4 %", "2,4 %", "109 s", "69,6 %", "76,4 %", "26,7 %", "9,4 %"],
    "E0668": ["116 pages", "0,98", "0,35", "0,20", "6 minutes", "10 secondes", "21 secondes"],
    "E0694": ["24 pages", "80,49 %", "95,31 %", "11 610 s", "-40,08 %", "+3,28 %"],
    "V0192": ["770 cas", "99,1 %", "91,2 %", "63,5 %", "99,3 %", "57,8 %", "95,7 %", "53,0 %", "98,4 %"],
    "E0600": ["31 sites", "94,4 %", "50,0 %", "88,7 %", "30,12 min"],
    "E0511": ["26 sites", "93,24 %", "1 767", "234 minutes"],
    "S0096": ["13 pages", "12 assertions correctes", "5 et 8", "7 et 6", "6 et 7"],
    "E0174": ["8 282 URI", "11,40"],
    "E0469": ["de 3 à 35", "de 2 à 20", "de 1 à 60"],
    "S0065": ["50 pages", "10 % d'avertissements", "4 % d'échecs"],
}
# Temps par page, approche contre outil statique, en secondes, relevés dans les mêmes cellules.
TEMPS_PAGE = {"E0327 (WAVE)": (19.22 * 60, 0.1 * 60), "E0327 (QualWeb)": (19.22 * 60, 2 * 60),
              "E0391 (3 s)": (7 * 60 + 32, 3), "E0391 (23 s)": (7 * 60 + 32, 23),
              "E0435 (WAVE)": (62 * 60 + 55, 1), "E0435 (QualWeb)": (62 * 60 + 55, 2),
              "E0668 (axe-core)": (6 * 60, 10), "E0668 (Lighthouse)": (6 * 60, 21),
              # Winn : somme des phases (41 + 58 + 1 s), même convention que pour E0435 (tableau II, p. 9).
              "E0672 (QualWeb)": (41 + 58 + 1, 2), "E0672 (WAVE)": (41 + 58 + 1, 1)}


def _vals(c):
    return [v.strip() for v in c.split(";") if v.strip()]


def _grp(v):
    return "autre" if v.startswith("autre (") else v


def _periode(a):
    a = int(a)
    return next(n for lo, hi, n in PERIODES if lo <= a <= hi)


def _ids(I):
    return ", ".join(sorted(I))


def _couples(A):
    """(id, technique regroupée, défaut regroupé, libellé complet du défaut, statut) pour chaque couple."""
    out = []
    for i, r in A.items():
        for c in r["defauts_statut"].split(" ; "):
            t, d, st = [x.strip() for x in c.split(" | ")]
            out.append((i, _grp(t), _grp(d), d, st))
    return out


def _marges_croisements():
    """Dernière colonne (« Études distinctes » ou « Études ») de chaque tableau de croisements.md, par titre."""
    M, titre, sous = {}, None, None
    for l in (MEMOIRE / "cartographie" / "croisements.md").read_text(encoding="utf-8").splitlines():
        if l.startswith("## "):
            titre, sous = l[3:].strip(), None
        elif l.startswith("### "):
            sous = l[4:].strip()
        elif l.startswith("| ") and not l.startswith("| ---") and not l.startswith("|---"):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            cle = (titre, sous)
            if cle == ("Classes de comparaison", None) or (titre or "").startswith("Critères de succès"):
                if c[1].isdigit():
                    M.setdefault(cle, {})[c[0]] = int(c[1])
            elif c[-1].isdigit():
                M.setdefault(cle, {})[c[0]] = int(c[-1])
    return M


def _matrice(A):
    """{(défaut, technique, statut): ensemble d'études}, hors « partie non dynamique »."""
    M = collections.defaultdict(set)
    for i, t, d, _, st in _couples(A):
        if t not in HORS_MATRICE:
            M[(d, t, st)].add(i)
    return M


def analyse():
    E = par_id("extraction-consolidee.tsv")
    A = par_id("analyse-consolidee.tsv")
    assert set(E) == set(A) and len(E) == 30
    MC = _marges_croisements()
    usc = {i for i, r in E.items() if LIGNEE_HALFOND in r["equipe"]}

    print("== QR1 : techniques")
    T = collections.defaultdict(set)
    for i, r in E.items():
        for v in _vals(r["technique"]):
            T[_grp(v)].add(i)
    for t in TECHS:
        per = C(_periode(E[i]["annee"]) for i in T[t])
        print(f"  {t} : {len(T[t])} | " + ", ".join(f"{n} {per[n]}" for _, _, n in PERIODES)
              + f" | hors lignée Halfond {len(T[t] - usc)}")
        assert MC[("Techniques par période de publication", None)][t] == len(T[t]), t
    print(f"  lignée Halfond : {len(usc)} études ({_ids(usc)}) ; techniques : {dict(C(t for t in TECHS for i in T[t] if i in usc))}")
    per = C(_periode(r["annee"]) for r in E.values())
    print("  études par période :", ", ".join(f"{n} {per[n]}" for _, _, n in PERIODES))
    print(f"  études à plusieurs techniques : {sum(len(_vals(r['technique'])) > 1 for r in E.values())} ; "
          f"couples étude-technique : {sum(len(_vals(r['technique'])) for r in E.values())}")
    llm = T["agent fondé sur un LLM"]
    print(f"  agents : {len(llm)} études, années {sorted(C(E[i]['annee'] for i in llm).items())}, "
          f"préprints {_ids(i for i in llm if E[i]['type_lieu'] == 'préprint')}, "
          f"douteuse {_ids(i for i in llm if E[i]['fiabilite'].startswith('douteuse'))}")
    cl = T["navigation au clavier simulée"]
    c2124 = {i for i in cl if _periode(E[i]["annee"]) == "2021 à 2024"}
    print(f"  clavier simulé de 2021 à 2024 : {len(c2124)}, dont lignée Halfond {len(c2124 & usc)}")
    print(f"  agents combinés à une autre technique : {_ids(i for i in llm if len(_vals(E[i]['technique'])) > 1)}")
    le = T["lecteur d'écran piloté"]
    print(f"  lecteur d'écran piloté : {_ids(le)}")

    print("== QR1 : modèles et oracles")
    Mo = collections.defaultdict(set)
    for i, r in E.items():
        for v in _vals(r["modele"]):
            Mo[v].add(i)
    for v, I in sorted(Mo.items(), key=lambda x: -len(x[1])):
        print(f"  modèle {v} : {len(I)} ({_ids(I)})")
    assert MC[("Techniques par modèle construit", None)]["Études distinctes"] == 30
    sans = Mo["aucun"]
    graphe = Mo["graphe de navigation au clavier"] | Mo["graphe d'états"] | {i for v, I in Mo.items() if "graphe" in v for i in I}
    print(f"  aucun modèle : {len(sans)} ; un modèle : {30 - len(sans)} ; un graphe (clavier, états, souris) : {len(graphe)} ({_ids(graphe)})")
    gk = Mo["graphe de navigation au clavier"]
    print(f"  graphe de navigation au clavier : {len(gk)}, dont lignée Halfond {len(gk & usc)}, hors lignée {_ids(gk - usc)}")
    print(f"  agents sans modèle : {len(llm & sans)} sur {len(llm)} ({_ids(llm & sans)}) ; agents avec modèle : {_ids(llm - sans)}")
    Or = collections.defaultdict(set)
    for i, r in E.items():
        for v in _vals(r["oracle"]):
            Or[_grp(v)].add(i)
    for v, I in sorted(Or.items(), key=lambda x: -len(x[1])):
        print(f"  oracle {v} : {len(I)} ({_ids(I)})")
        assert MC[("Techniques par oracle", None)].get(v, len(I)) == len(I) or v == "autre"
    regles = Or["règles appliquées à chaque état"]
    print(f"  règles par état : sans modèle {_ids(regles & sans)} ; autres {_ids(regles - sans)}")
    print(f"  jugement d'un LLM combiné à un autre oracle : {_ids(i for i in Or['jugement d' + chr(39) + 'un LLM'] if len(_vals(E[i]['oracle'])) > 1)}")
    print(f"  propriété sur le modèle : lignée Halfond {len(Or['propriété sur le modèle'] & usc)}, hors lignée {_ids(Or['propriété sur le modèle'] - usc)}")

    print("== QR1 : portée")
    for ch in ("portee_approche", "portee_evaluee"):
        c = C(r[ch] for r in A.values())
        print(f"  {ch} : {dict(c)}")
        nom = "Portée de l’approche" if ch == "portee_approche" else "Portée évaluée"
        for v, n in c.items():
            assert MC[("Portée de l’approche et portée évaluée par technique", nom)][v] == n, (ch, v)
    X = collections.defaultdict(set)
    for i, r in A.items():
        X[(r["portee_approche"], r["portee_evaluee"])].add(i)
    for k, I in sorted(X.items()):
        print(f"  approche « {k[0]} », évaluée « {k[1]} » : {len(I)} ({_ids(I)})")
    pc = {i for i, r in A.items() if r["portee_approche"] == "parcours sur plusieurs pages"}
    for i in sorted(pc):
        print(f"    parcours (approche) {i} : {E[i]['annee']}, {E[i]['type_lieu']}, {E[i]['technique']}, évaluée « {A[i]['portee_evaluee']} », "
              f"sujets {E[i]['sujets_nombre'] or 'aucun'} ({E[i]['sujets_nature']}), fiabilité {E[i]['fiabilite'][:8]}")
    print("  portée par technique (approche) :", {t: dict(C(A[i]["portee_approche"] for i in T[t])) for t in TECHS})
    print("  portée par technique (évaluée) :", {t: dict(C(A[i]["portee_evaluee"] for i in T[t])) for t in TECHS})
    print("  bornes si les arbitrages de portée encore à valider basculent (chacun seul, puis tous) :")
    for ch in ("portee_approche", "portee_evaluee"):
        base = C(r[ch] for r in A.values())
        tous = C(PORTEE_RECHANGE.get((i, ch), r[ch]) for i, r in A.items())
        lo, hi = dict(base), dict(base)
        for (i, c2), alt in PORTEE_RECHANGE.items():
            if c2 != ch:
                continue
            un = C(alt if j == i else r[ch] for j, r in A.items())
            for v in set(base) | set(un):
                lo[v] = min(lo.get(v, 0), un.get(v, 0))
                hi[v] = max(hi.get(v, 0), un.get(v, 0))
        print(f"    {ch} : actuel {dict(base)} ; tous basculés {dict(tous)}")
    alt = {i: PORTEE_RECHANGE.get((i, "portee_evaluee"), r["portee_evaluee"]) for i, r in A.items()}
    for t in ("navigation au clavier simulée", "lecteur d'écran piloté"):
        print(f"  {t}, évaluations sur un parcours : {_ids(i for i in T[t] if A[i]['portee_evaluee'] == 'parcours sur plusieurs pages') or 'aucune'} ; "
              f"si les portées de rechange basculent : {_ids(i for i in T[t] if alt[i] == 'parcours sur plusieurs pages') or 'aucune'}")
    surs = {i for i, r in E.items() if r["type_lieu"] != "préprint" and not r["fiabilite"].startswith("douteuse")}
    det = {i for i in surs if A[i]["portee_evaluee"] not in ("pas d'évaluation", "non déterminable")}
    print(f"  hors préprints et sources douteuses : {len(surs)} études, {len(det)} à portée évaluée déterminable, "
          f"dont sur un parcours : {_ids(i for i in det if A[i]['portee_evaluee'] == 'parcours sur plusieurs pages')}")
    print("  accords de la passe d'analyse : voir recherche/tri/analyse-ecarts.md (accord-analyse.py n'est pas relancé ici)")

    print("== QR2 : défauts, techniques, statuts")
    cp = _couples(A)
    print(f"  couples : {len(cp)} ; statuts {dict(C(c[4] for c in cp))} ; partie non dynamique {sum(c[1] == 'partie non dynamique' for c in cp)} "
          f"({_ids({c[0] for c in cp if c[1] == 'partie non dynamique'})}) ; technique non attribuable {sum(c[1] == 'technique non attribuable' for c in cp)}")
    dyn = [c for c in cp if c[1] not in HORS_MATRICE]
    print(f"  occurrences dynamiques (hors partie non dynamique) : {len(dyn)} ; statuts {dict(C(c[4] for c in dyn))}")
    col = [c for c in dyn if c[1] != "technique non attribuable"]
    print(f"  dont attribuées à l'une des sept colonnes de technique : {len(col)} ; statuts {dict(C(c[4] for c in col))}")
    ded = {(c[0], c[1], c[2], c[4]) for c in col}
    print(f"  contributions aux cases (étude, technique, défaut regroupé, statut distincts) : {len(ded)} ; statuts {dict(C(c[3] for c in ded))}")
    hors = [c for c in cp if c[1] in HORS_MATRICE]
    print(f"  partie non dynamique : {len(hors)} occurrences ; statuts {dict(C(c[4] for c in hors))}")
    mixtes = collections.defaultdict(set)
    for c in col:
        mixtes[(c[0], c[1], c[2])].add(c[4])
    print(f"  couples (étude, technique, défaut) où un succès et un échec coexistent dans le fichier : "
          f"{sorted(k for k, v in mixtes.items() if {'démontré', 'échec rapporté'} <= v)}")
    M = _matrice(A)
    for st, nom in (("démontré", "Démontré"), ("échec rapporté", "Échec rapporté"), ("visé", "Visé")):
        marge = MC[("Défauts par technique et statut", nom)]
        for d in DEFAUTS:
            n = len({i for (d2, t, s2), I in M.items() if d2 == d and s2 == st for i in I})
            assert marge[d] == n, (st, d, marge[d], n)
        tot = {i for (d2, t, s2), I in M.items() if s2 == st for i in I}
        assert marge["Études distinctes"] == len(tot)
        print(f"  {st} : {len(tot)} études distinctes")
        for t in TECHS + ["technique non attribuable"]:
            I = {i for (d2, t2, s2), J in M.items() if t2 == t and s2 == st for i in J}
            print(f"    {t} : {len(I)} études ({_ids(I)})")
    for d in DEFAUTS:
        l = []
        for st in STATUTS:
            I = {i for (d2, t, s2), J in M.items() if d2 == d and s2 == st for i in J}
            l.append(f"{st} {len(I)}")
        tout = {i for (d2, t, s2), J in M.items() if d2 == d for i in J}
        dem = {i for (d2, t, s2), J in M.items() if d2 == d and s2 == "démontré" for i in J}
        print(f"  {d} : {' ; '.join(l)} ; études {len(tout)} ; jamais démontré : {'oui' if not dem else 'non'} ; "
              f"techniques qui le démontrent : {sorted({t for (d2, t, s2) in M if d2 == d and s2 == 'démontré'})}")
    seul = [d for d in DEFAUTS if len({t for (d2, t, s2) in M if d2 == d and s2 == 'démontré'}) == 1]
    print(f"  défauts démontrés par une seule technique : {[(d, [t for (d2, t, s2) in M if d2 == d and s2 == 'démontré'][0]) for d in seul]}")
    print(f"  défauts jamais démontrés : {[d for d in DEFAUTS if not any(d2 == d and s2 == 'démontré' for (d2, t, s2) in M)]}")
    ech = {i for (d2, t, s2), J in M.items() if s2 == "échec rapporté" for i in J}
    print(f"  échecs rapportés : {sum(c[4] == 'échec rapporté' for c in cp)} couples, {len(ech)} études ({_ids(ech)}), techniques {sorted({t for (d2, t, s2) in M if s2 == 'échec rapporté'})}")
    cr = T["crawler d'états"]
    print(f"  crawler : défauts démontrés {sorted({d for (d, t, s2) in M if t == 'crawler d' + chr(39) + 'états' and s2 == 'démontré'})} ; "
          f"sans vérité de terrain {_ids(i for i in cr if E[i]['verite_terrain'] == 'aucune')}")
    sans_dem = set(E) - {i for (d, t, s2), J in M.items() if s2 == 'démontré' for i in J}
    print(f"  études sans aucun couple démontré dans la matrice : {_ids(sans_dem)}")
    nc = {i for i, r in E.items() if r["criteres_wcag"].strip() == "aucun cité"}
    print(f"  études sans critère WCAG cité : {len(nc)}, dont {len(nc - sans_dem)} démontrent au moins un défaut ({_ids(nc - sans_dem)})")
    assert "Consistency/navigation 3 51 0 0.0% 0/3" in A["E0649"]["citations"]
    print("  Fliti (E0649), famille « cohérence et navigation » : 3 critères, 0 % d'exactitude, 0 échec retrouvé sur 3 (citation du tableau VI)")

    print("== QR2 : critères WCAG et publics")
    W = collections.defaultdict(set)
    for i, r in E.items():
        for v in _vals(r["criteres_wcag"]):
            W[v].add(i)
    aucun = W.pop("aucun cité")
    print(f"  aucun critère cité : {len(aucun)} ; au moins un : {30 - len(aucun)} ; critères distincts : {len(W)} ; "
          f"cités une fois {sum(len(I) == 1 for I in W.values())}, deux fois {sum(len(I) == 2 for I in W.values())}, trois fois ou plus {sum(len(I) >= 3 for I in W.values())}")
    mw = MC[("Critères de succès WCAG cités", None)]
    assert all(mw[k] == len(I) for k, I in W.items()) and len(mw) == len(W)
    print("  les plus cités :", ", ".join(f"{k} ({len(I)})" for k, I in sorted(W.items(), key=lambda x: (-len(x[1]), x[0]))[:10]))
    cite = {i for I in W.values() for i in I}
    print(f"  études qui citent : agents {len(cite & llm)} sur {len(llm)} ; lignée Halfond {len(cite & usc)} sur {len(usc)} ; "
          f"par nombre de critères : {sorted(((len(_vals(E[i]['criteres_wcag'])), i) for i in cite), reverse=True)}")
    ex = [k for k, _, _ in WCAG_EXEC]
    print(f"  critères à l'exécution (ma liste) : {len(ex)} ; cités {sum(k in W for k in ex)} ; jamais cités {[k for k in ex if k not in W]} ; "
          f"cités par une seule étude {[k for k in ex if len(W.get(k, ())) == 1]}")
    ex_seul = [k for k in ex if k in W and all((i, k) in WCAG_SANS_EXEC for i in W[k])]
    print(f"  critères de ma liste cités seulement sans exécution : {ex_seul} ; cités par au moins une approche qui les exécute : "
          f"{sum(k in W for k in ex) - len(ex_seul)}")
    assert "(1.3.5, 1.4.4, 1.4.12, 2.1.1, 2.2.1, 2.4.1) sont décidés par les seuls vérificateurs déterministes" in E["V0192"]["note"]
    for k, lib in WCAG_VISES_E0606.items():
        assert k not in W and f"autre ({lib}" in A["E0606"]["defauts_statut"], k
    assert "2.5.2" in A["E0606"]["citations"] and "without workers" in A["E0606"]["citations"]
    print(f"  jamais cités mais visés sans cas positif par E0606 : {sorted(WCAG_VISES_E0606)} ; ni cité ni visé : "
          f"{[k for k in ex if k not in W and k not in WCAG_VISES_E0606]}")
    NV = collections.defaultdict(lambda: collections.defaultdict(set))
    for r in lire("wcag-niveaux-complement.tsv"):
        NV[r["niveau"]][r["critere"]].add(r["id"])
    assert {k for k, I in NV["cas positif"].items() if "E0606" in I} == set(_vals(E["E0606"]["criteres_wcag"]))
    assert {k for n in ("cas positif", "relevé") for k, I in NV[n].items() if "E0649" in I} == set(_vals(E["E0649"]["criteres_wcag"]))
    mo = sorted((k for k in ex if "E0606" in NV["mis en œuvre"].get(k, ())), key=lambda c: tuple(map(int, c.split("."))))
    print(f"  E0606 : {sum('E0606' in I for I in NV['mis en œuvre'].values()) + len(_vals(E['E0606']['criteres_wcag']))} critères mis en œuvre, "
          f"{len(_vals(E['E0606']['criteres_wcag']))} avec cas positif ; de ma liste, mis en œuvre sans cas positif : {len(mo)} {mo}")
    rens = [k for k in ex if k in W or k in mo]
    print(f"  critères de ma liste relevés ou mis en œuvre : {len(rens)} sur {len(ex)} ; ni l'un ni l'autre : {[k for k in ex if k not in rens]}")
    sp = sorted(k for k in ex if "E0649" in NV["relevé"].get(k, ()))
    print(f"  E0649 : critères de ma liste relevés sans cas positif dans son banc : {len(sp)} {sp} ; avec cas positif : "
          f"{sorted(k for k in ex if 'E0649' in NV['cas positif'].get(k, ()))}")
    print(f"  numérotation provisoire : {[(k, _ids(I)) for k, I in NV['numérotation provisoire'].items()]}")
    print(f"  critères qui demandent plusieurs pages : {[(k, _ids(W.get(k, ()))) for k in WCAG_PLUSIEURS_PAGES]}")
    print(f"  critères cités hors de ma liste : {sorted(k for k in W if k not in ex)}")
    H = collections.defaultdict(set)
    for i, r in E.items():
        for v in _vals(r["handicap"]):
            H[v].add(i)
    print("  publics visés :", {k: len(v) for k, v in sorted(H.items(), key=lambda x: -len(x[1]))})
    print(f"  lecteur d'écran visé {len(H['lecteur d' + chr(39) + 'écran'])}, piloté {len(le)} ; visé sans être piloté {len(H['lecteur d' + chr(39) + 'écran'] - le)}")

    print("== QR3 : sujets, vérité de terrain, mesures")
    print("  nature des sujets :", dict(C(v for r in E.values() for v in _vals(r["sujets_nature"]))))
    print(f"  sans sujets : {_ids(i for i, r in E.items() if r['sujets_nature'] == 'aucun')} ; sans nombre : {_ids(i for i, r in E.items() if not r['sujets_nombre'])}")
    N = {i: int(r["sujets_nombre"]) for i, r in E.items() if r["sujets_nombre"]}
    assert set(N) == set(UNITES), set(N) ^ set(UNITES)
    print(f"  {len(N)} études avec un nombre de sujets ; médiane toutes unités {statistics.median(N.values())}")
    for u in sorted(set(UNITES.values())):
        L = sorted((N[i], i) for i in N if UNITES[i] == u)
        v = [n for n, _ in L]
        print(f"    {u} : {len(L)} études, médiane {statistics.median(v)}, de {v[0]} à {v[-1]} ; {L}")
        if u == "sites ou applications":
            v2 = [n for n, i in L if E[i]["type_recherche"] != "expérience"]
            print(f"      sans le retour d'expérience sans mesure ({_ids(i for n, i in L if E[i]['type_recherche'] == 'expérience')}) : "
                  f"{len(v2)} études, médiane {statistics.median(v2)} (termes centraux {v2[len(v2) // 2 - 1]} et {v2[len(v2) // 2]})")
    V = collections.defaultdict(set)
    for i, r in E.items():
        for v in _vals(r["verite_terrain"]):
            V[_grp(v)].add(i)
    for v, I in sorted(V.items(), key=lambda x: -len(x[1])):
        print(f"  vérité de terrain {v} : {len(I)} ({_ids(I)})")
        assert MC[("Techniques par vérité de terrain", None)].get(v, len(I)) == len(I) or v == "autre"
    print(f"  vérité de terrain « utilisateurs » : {len(V.get('utilisateurs', ()))}")
    print(f"  sans vérité de terrain, par technique : {dict((t, len(T[t] & V['aucune'])) for t in TECHS)}")
    Me = C(_grp(v) for r in E.values() for v in _vals(r["mesures"]))
    print("  mesures :", dict(Me))
    pr = {i for i, r in E.items() if "précision" in _vals(r["mesures"]) and "rappel" in _vals(r["mesures"])}
    print(f"  précision et rappel ensemble : {len(pr)} ; précision sans rappel : {_ids(i for i, r in E.items() if 'précision' in _vals(r['mesures']) and i not in pr)}")
    print(f"  personnes handicapées (utilisateurs = oui) : {[(i, r['utilisateurs']) for i, r in E.items() if r['utilisateurs'].startswith('oui')]}")
    Rp = collections.defaultdict(set)
    for i, r in E.items():
        Rp[r["reproductibilite"]].add(i)
    print("  reproductibilité :", {k: len(v) for k, v in Rp.items()}, "; oui par année :", sorted(C(E[i]["annee"] for i in Rp["oui"]).items()))
    print("  type de recherche :", dict(C(r["type_recherche"] for r in E.values())))
    print(f"  fiabilité douteuse : {_ids(i for i, r in E.items() if r['fiabilite'].startswith('douteuse'))}")

    print("== QR3 : comparaisons")
    Cl = collections.defaultdict(set)
    for i, r in A.items():
        for v in _vals(r["comparaison_classe"]):
            Cl[v].add(i)
    for v, I in sorted(Cl.items(), key=lambda x: -len(x[1])):
        print(f"  {v} : {len(I)} ({_ids(I)})")
        assert MC[("Classes de comparaison", None)][v] == len(I)
    print("  combinaisons :", dict(C(r["comparaison_classe"] for r in A.values())))
    ext = Cl["outil statique"] | Cl["même outil sans exploration"]
    print(f"  outil statique ou même outil sans exploration : {len(ext)} ; ni l'un ni l'autre : {30 - len(ext)} ; "
          f"comparaison quelconque : {30 - len(Cl['aucune'])}")
    print(f"  outil statique, par technique : {dict((t, len(T[t] & Cl['outil statique'])) for t in TECHS)} ; lignée Halfond {len(Cl['outil statique'] & usc)}")
    print(f"  sans comparaison : par type de recherche {dict(C(E[i]['type_recherche'] for i in Cl['aucune']))}")
    for i, attendus in COMPARAISONS_RAPPORT.items():
        cel = A[i]["comparaison_resultat"]
        manque = [x for x in attendus if x not in cel]
        assert not manque, (i, manque)
    print(f"  nombres du tableau des comparaisons retrouvés dans comparaison_resultat : {len(COMPARAISONS_RAPPORT)} études contrôlées")
    for k, (a, b) in TEMPS_PAGE.items():
        print(f"    temps par page {k} : {a:.0f} s contre {b:.0f} s, rapport {a / b:.2f}")
    rap = [a / b for a, b in TEMPS_PAGE.values()]
    print(f"    rapport par page, cinq études ({', '.join(sorted({k.split()[0] for k in TEMPS_PAGE}))}) : de {min(rap):.2f} à {max(rap):.0f}")
    print("    échantillon du temps distinct de celui du score : E0668 (F1 sur 116 cas de test, temps sur 18 pages réelles), "
          "E0606 (scores de l'exécution de référence, 78 s par couple d'une exécution instrumentée ultérieure)")
    print(f"    ReFLAIR (E0694) : 11 610 s = {11610 // 3600} h {11610 % 3600 // 60} min ; LYNX (E0672) : 41 + 58 = {41 + 58} s")

    print("== Discussion : confrontation à Nie et al. 2024 (22 types dont la plateforme comprend le web)")
    assert len(NIE_WEB) == 22
    tous = _couples(A)
    vus, absents = [], []
    for k, (nom, lib) in NIE_WEB.items():
        I = {st: set() for st in STATUTS}
        for i, t, d, plein, st in tous:
            if t not in HORS_MATRICE and any(d == x or x in plein for x in lib):
                I[st].add(i)
        n = set().union(*I.values())
        (vus if n else absents).append(k)
        print(f"  {k:>2} {nom} -> {lib or 'aucun'} : {len(n)} études (démontré {len(I['démontré'])}, échec {len(I['échec rapporté'])}, visé {len(I['visé'] - I['démontré'])} sans démonstration)"
              + ("" if k in NIE_OUTILLES else " ; sans outil chez Nie"))
    print(f"  types web de Nie visés par le corpus : {len(vus)} sur 22 ; absents : {absents}")
    print(f"  dont rapprochés au libellé près : {len([k for k in vus if k not in NIE_LARGES])} ; par un rapprochement large : "
          f"{len([k for k in vus if k in NIE_LARGES])} {[k for k in vus if k in NIE_LARGES]} ; sans le type 36 : {len(vus) - 1} sur 22")
    print(f"  types sans outil chez Nie et visés par le corpus : {[k for k in vus if k not in NIE_OUTILLES]}")
    couverts = {x for _, lib in NIE_WEB.values() for x in lib}
    print(f"  défauts du vocabulaire sans équivalent dans les 22 types : {[d for d in DEFAUTS[:-1] if d not in couverts]}")


def matrice_tex():
    """Corps du tableau technique par défaut : démontré / échec rapporté / visé, en études distinctes."""
    A = par_id("analyse-consolidee.tsv")
    M = _matrice(A)
    for d in DEFAUTS:
        cel = []
        for t in TECHS:
            n = [len(M.get((d, t, st), ())) for st in STATUTS]
            cel.append("" if not any(n) else "/".join(str(x) for x in n))
        tot = [len({i for (d2, t, s2), J in M.items() if d2 == d and s2 == st for i in J}) for st in STATUTS]
        print(f"{DEFAUT_COURT[d][0].upper() + DEFAUT_COURT[d][1:]} & " + " & ".join(cel) + " & " + "/".join(str(x) for x in tot) + "\\\\")
    cel = []
    for t in TECHS:
        cel.append("/".join(str(len({i for (d2, t2, s2), J in M.items() if t2 == t and s2 == st for i in J})) for st in STATUTS))
    tot = "/".join(str(len({i for (d2, t2, s2), J in M.items() if s2 == st for i in J})) for st in STATUTS)
    print("\\midrule\nÉtudes distinctes & " + " & ".join(cel) + " & " + tot + "\\\\")


def wcag_tex():
    E = par_id("extraction-consolidee.tsv")
    abr = {"navigation au clavier simulée": "clavier", "agent fondé sur un LLM": "agent", "crawler d'états": "crawler",
           "rendu multi-tailles": "tailles", "lecteur d'écran piloté": "lecteur", "rejeu ou parcours scripté": "scripté"}
    NV = collections.defaultdict(set)
    for r in lire("wcag-niveaux-complement.tsv"):
        NV[r["niveau"]].add((r["id"], r["critere"]))
    for k, nom, action in WCAG_EXEC:
        I = sorted(i for i, r in E.items() if k in _vals(r["criteres_wcag"]))
        l = [(f"\\emph{{{i}}}" if (i, k) in WCAG_SANS_EXEC else i) + ("\\textsuperscript{o}" if (i, k) in NV["relevé"] else "") for i in I]
        l += [f"({i})" for i, k2 in sorted(NV["mis en œuvre"]) if k2 == k]
        print(f"{k} & {nom} & {action} & {len(I) or '0'} & {', '.join(l)}\\\\")


TECH_ABR = {"navigation au clavier simulée": "clavier", "agent fondé sur un LLM": "agent", "crawler d'états": "crawler",
            "rendu multi-tailles": "tailles", "lecteur d'écran piloté": "lecteur", "rejeu ou parcours scripté": "scripté",
            "autre": "autre technique", "technique non attribuable": "non attribuable"}


def couples_tsv():
    """Table dérivée pour le rendu privé : une ligne par occurrence, libellé complet. Les pages sont celles que
    la cellule « citations » de l'étude cite, toutes facettes confondues (le fichier ne les range pas par couple)."""
    A = par_id("analyse-consolidee.tsv")
    print("id\ttechnique\tdefaut\tstatut\tdans_la_matrice\tpages_citees_pour_l_etude")
    for i in sorted(A):
        pages = sorted({int(x) for x in re.findall(r"p\. (\d+)", A[i]["citations"])})
        for c in A[i]["defauts_statut"].split(" ; "):
            t, d, st = [x.strip() for x in c.split(" | ")]
            print("\t".join([i, t, d, st, "non" if t in HORS_MATRICE else "oui", ", ".join(map(str, pages))]))


def annexe_h():
    """Une ligne par étude : portées, classes de comparaison, défauts démontrés et échecs rapportés (hors
    parties non dynamiques, comme la matrice)."""
    E = par_id("extraction-consolidee.tsv")
    A = par_id("analyse-consolidee.tsv")
    po = {"page isolée": "page", "états d'une page": "états", "parcours sur plusieurs pages": "parcours",
          "non déterminable": "indét.", "pas d'évaluation": "aucune"}
    cl = {"outil statique": "S", "même outil sans exploration": "M", "autre approche dynamique": "D", "humain": "H", "aucune": "aucune"}
    ordre = sorted(E, key=lambda i: (int(ANNEE_AFFICHEE.get(i, E[i]["annee"])), i[0] != "S" and i[0] != "E", i))
    for i in ordre:
        # Par technique : une étude mixte garde l'attribution de chaque défaut (critique du 2026-12-01).
        D = {st: collections.OrderedDict() for st in STATUTS}
        for j, t, d, plein, st in _couples(A):
            if j != i or t in HORS_MATRICE:
                continue
            l = D[st].setdefault(t, [[], 0])
            if d == "autre":
                l[1] += 1
            elif DEFAUT_ABR[d] not in l[0]:
                l[0].append(DEFAUT_ABR[d])
        nt = len({t for st in STATUTS for t in D[st]})

        def liste(st):
            out = []
            for t, (l, n) in D[st].items():
                l = list(l) + ([f"{n} autre" + ("s" if n > 1 else "")] if n else [])
                out.append((f"{TECH_ABR[t]} : " if nt > 1 else "") + ", ".join(l))
            return " ; ".join(out)
        dem, ech = liste("démontré") or "aucun", liste("échec rapporté")
        print(f"{i} & {po[A[i]['portee_approche']]} & {po[A[i]['portee_evaluee']]} & "
              f"{', '.join(cl[v] for v in _vals(A[i]['comparaison_classe']))} & {dem}"
              + (f". \\emph{{Échecs rapportés}} : {ech}" if ech else "") + "\\\\")


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "annexe-a":
        annexe_a()
    elif arg == "annexe-b":
        annexe_b()
    elif arg == "sd":
        sd()
    elif arg == "v3-s0458":
        v3_s0458()
    elif arg == "controle1":
        controle1()
    elif arg == "couples":
        couples_tsv()
    elif arg == "analyse":
        analyse()
    elif arg == "matrice":
        matrice_tex()
    elif arg == "wcag":
        wcag_tex()
    elif arg == "annexe-h":
        annexe_h()
    else:
        accords()
        voies()
        controle()
        controle1()
        demographie()
        sensibilite()
        base_v2()
        analyse()
