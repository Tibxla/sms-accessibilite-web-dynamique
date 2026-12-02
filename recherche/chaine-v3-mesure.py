#!/usr/bin/env python3
"""Chaîne V3 : traduction par base et mesure de son effet sur OpenAlex, sans toucher à la V2.

La V3 s'écrit « V2 OR branches ajoutées » : tout ce que la V2 retrouvait reste retrouvé, par
construction. Les blocs de la V2 sont importés de `requetes.py`, jamais recopiés.

    python3 recherche/chaine-v3-mesure.py compter "ACC&RIA&EVA&WEB" ["DEF&t:LLM&WEB" …]
    python3 recherche/chaine-v3-mesure.py exporter "ACC&RIA&EVA&WEB" …   # toutes les pages, en cache
    python3 recherche/chaine-v3-mesure.py voir "ACC&RIC&EVA&WEB" …       # export, puis titres jamais triés
    python3 recherche/chaine-v3-mesure.py bilan        # écrit chaine-v3-mesure.json
    python3 recherche/chaine-v3-mesure.py requetes     # écrit chaine-v3.json (ACM, IEEE, OpenAlex, Springer, ScienceDirect)
    python3 recherche/chaine-v3-mesure.py springer     # filtre V3 appliqué au cache Springer de la V2 (borne basse)

Une branche est une suite de blocs reliés par « & » ; « t:mot » ou « t:"deux mots" » est un
terme isolé, pour sonder un terme avant de l'adopter.

Budget : sans clé, OpenAlex donne 0,10 $ par jour et par adresse IP, et une recherche coûte
0,001 $ : une centaine d'appels. Chaque réponse est donc gardée en cache
(`~/.cache/chaine-v3-mesure/`, hors du dépôt) et un refus (429) arrête le script au lieu d'attendre.
Le User-Agent est générique : ni nom, ni adresse.
"""
import datetime
import hashlib
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.dont_write_bytecode = True
ICI = pathlib.Path(__file__).parent
sys.path.insert(0, str(ICI))
import requetes as R  # noqa: E402  (blocs de la V2, lus et non modifiés)

API = "https://api.openalex.org/works"
UA = {"User-Agent": "sms-mesure/0.1"}
TYPES = "article|conference-paper|book-chapter|review|preprint"
DEPUIS, JUSQUA = 1900, 2026
CACHE = pathlib.Path(os.environ.get("CACHE_V3", pathlib.Path.home() / ".cache" / "chaine-v3-mesure"))

# ---------------------------------------------------------------- blocs
# Blocs nouveaux de la V3. Chaque terme est rattaché à une étude ou à un constat dans chaine-v3.md.
RIA = ['"rich internet application"', '"rich internet applications"', "RIA", "RIAs", "Ajax",
       "ARIA", '"WAI-ARIA"', "widget", "widgets"]
EVA = ["evaluate", "evaluating", "evaluation", "test", "tests", "testing", "validate",
       "validating", "validation", "verify", "verifying", "verification"]
ACT = ['"acceptance test"', '"acceptance tests"', '"acceptance testing"']
VER = ['"automated verification"', '"automatic verification"', '"automatically evaluate"',
       '"automatic evaluation"', '"automated evaluation"']
LLM = ["LLM", "LLMs", '"language model"', '"language models"']
FOC = ['"keyboard accessibility"', '"focus order"', '"focus management"', '"focus indicator"',
       '"keyboard trap"', '"keyboard traps"', '"tab order"', '"keyboard operability"']
AUTO = ["automated", "automatic", "automatically"]
# RIW : les termes de RIA qui désignent par eux-mêmes une application web (sans « widget »).
RIW = [t for t in RIA if not t.startswith("widget")]
# RIC : formulation étroite, sans « ARIA » seul (cité par les audits de sites) ni « widget ».
RIC = ['"rich internet application"', '"rich internet applications"', "RIA", "RIAs", "Ajax", '"WAI-ARIA"']
WID = ["widget", "widgets", "ARIA"]
# Formulation naïve, celle de la correction (a) de l'audit A2 : chiffrée, non retenue.
AUTN = R.AUT + AUTO
DYNN = R.DYN + ["Ajax", '"rich internet"', "RIA", "JavaScript", "ARIA", "interactive",
                '"keyboard accessibility"', "focus", "LLM", '"language model"', "browser"]
VE2 = ['"automated verification"', '"automatic verification"']

BLOCS = {"WEB": R.WEB, "ACC": R.ACC, "USR": R.USR, "AUT": R.AUT, "DEF": R.DEF, "DYN": R.DYN,
         "RIA": RIA, "EVA": EVA, "ACT": ACT, "VER": VER, "LLM": LLM, "FOC": FOC, "AUTO": AUTO, "RIW": RIW, "RIC": RIC, "VE2": VE2, "WID": WID, "AUTN": AUTN, "DYNN": DYNN}
# Blocs de la V3 retenue : AUT3 et DYN3 élargissent AUT et DYN ; S3 et S4 sont deux branches neuves.
AUT_PLUS = ACT + VE2
DYN_PLUS = RIC + ACT + LLM
BLOCS.update({"WCAG": ["WCAG"], "AUT+": AUT_PLUS, "DYN+": DYN_PLUS, "AUT3": R.AUT + AUT_PLUS, "DYN3": R.DYN + DYN_PLUS})
V2 = ["ACC&USR&AUT&WEB", "DEF&DYN&WEB"]
# Le complément : ce que la V3 ajoute à la V2. V3 = V2 OR C1 OR C2 OR C3 OR C4 OR C5, ce qui revient à
# (ACC AND USR AND AUT3 AND WEB) OR (DEF AND DYN3 AND WEB) OR S3 OR S4 OR S5.
COMPLEMENT = {"C1": "ACC&USR&AUT+&WEB", "C2": "DEF&DYN+&WEB", "C3": "ACC&RIC&EVA&WEB", "C4": "FOC&EVA&WEB",
              "C5": "WCAG&LLM&EVA&WEB"}
# Les mêmes, en morceaux : c'est sous cette forme qu'ils ont été exportés (un appel par morceau).
MORCEAUX = {"C1": ["ACC&USR&ACT&WEB", "ACC&USR&VE2&WEB"],
            "C2": ["DEF&RIC&WEB", "DEF&ACT&WEB", "DEF&LLM&WEB"],
            "C3": ["ACC&RIC&EVA&WEB"], "C4": ["FOC&EVA&WEB"], "C5": ["WCAG&LLM&EVA&WEB"]}
# Formulations chiffrées et écartées (exportées ou seulement comptées).
ECARTEES = {"ACC&RIA&EVA&WEB": "S3 avec « ARIA », « widget » et « widgets »",
            "ACC&RIC&EVA": "S3 sans le bloc WEB",
            "DEF&RIC": "DEF et RIC sans le bloc WEB",
            "DEF&RIW": "DEF et RIC plus « ARIA », sans le bloc WEB",
            "ACC&USR&WID&EVA&WEB": "branche « widget, widgets, ARIA » avec l'utilisateur nommé",
            "ACC&ACT&WEB": "« acceptance tests » sans utilisateur ni défaut nommé",
            "ACC&USR&VER&WEB": "AUT avec « automatic evaluation », « automated evaluation », « automatically evaluate »",
            "ACC&USR&t:verification&WEB": "AUT avec « verification » seul",
            "ACC&USR&LLM&WEB": "LLM dans AUT (branche S1)",
            "FOC&WEB": "S4 sans le bloc EVA",
            "ACC&USR&AUTO&WEB": "AUT avec automated, automatic, automatically",
            "DEF&AUTO&WEB": "DYN avec automated, automatic, automatically",
            "ACC&USR&AUTN&WEB|DEF&DYNN&WEB": "V3 naïve : correction (a) de l'audit A2, tous les termes versés dans AUT et DYN"}
# Titres signalés par l'audit A2 (jugés sur le titre seul) : contrôle, pas réglage.
SIGNALES = ["Fona: Quantitative Metric to Measure Focus Navigation on Rich Internet Applications",
            "Using acceptance tests to validate accessibility requirements in RIA",
            "The design of RIA accessibility evaluation tool",
            "Evaluating Web accessibility at different processing phases",
            "Keyboard navigation mechanisms in tab widgets: an investigation on ARIA's conformance",
            "Accessibility and Usability Evaluation of Rich Internet Applications",
            "Automated Accessibility Evaluation Software for Authenticated Environments",
            "Expanding WCAG Success Criteria Testing Coverage with Browser-Native AI",
            "Towards Scalable Web Accessibility Audit with MLLMs as Copilots",
            "Evaluating the Feasibility of LLM-Based Automation of Manual WCAG Compliance Testing",
            "An empirical investigation of Large Language Models for automated software compliance testing",
            "A11YRepair",
            "LLM Based Web Accessibility Repair: An Empirical Study of Detection, Remediation, and Cost"]

# Les 13 témoins de réglage de la V2 (identifiants d'openalex.py) et les 5 études du snowballing.
TEMOINS = {"W3195129309": "chiou2021fse", "W4366547366": "chiou2023chi", "W4384345736": "chiou2023icse",
           "W4394769476": "chiou2024icse", "W7166706571": "he2026fse", "W7125972596": "jain2025ase",
           "W7125972401": "yepesparra2025ase", "W4403625038": "rosamartins2024w4a",
           "W7163334083": "bhagat2026w4a", "W2809254431": "ramachandra2018icse",
           "W7167626189": "fliti2026arxiv", "W7168931298": "winn2026icst",
           "W7225193833": "chaniotaki2026icsme"}
SNOWBALL = {"W2057227043": "S0065", "W2067673667": "S0069", "W2213421584": "S0096",
            "W2202843401": "S0099", "W2979404187": "S0154"}
AUTRES = {"W2061322303": "S0070 (version conférence de S0096, écartée en E9)"}


def termes(nom):
    return [nom[2:]] if nom.startswith("t:") else BLOCS[nom]


def blocs(branche):
    return [termes(n) for n in branche.split("&")]


def texte(branche):
    """Une branche en syntaxe booléenne OpenAlex, Springer ou ScienceDirect."""
    return " AND ".join("(" + " OR ".join(b) + ")" for b in blocs(branche))


def union(branches):
    return " OR ".join(f"({texte(b)})" for b in branches)


# ---------------------------------------------------------------- OpenAlex
def get(params):
    cle = hashlib.sha1(json.dumps(params, sort_keys=True).encode()).hexdigest()[:20]
    f = CACHE / f"{cle}.json"
    if f.exists():
        return json.loads(f.read_text())
    url = API + "?" + urllib.parse.urlencode(params, safe=":|(),\"")
    # Au-delà de 5 opérateurs booléens, OpenAlex n'accepte qu'une recherche par seconde sans clé :
    # pause avant chaque appel, trois essais sur ce refus-là, arrêt net sur tout autre refus
    # (budget du jour épuisé).
    for essai in range(3):
        time.sleep(2.5)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                d = json.load(r)
                reste = r.headers.get("x-ratelimit-remaining")
            break
        except urllib.error.HTTPError as e:
            corps = e.read().decode()
            if e.code == 429 and "a second" in corps and essai < 2:
                time.sleep(4)
                continue
            sys.exit(f"OpenAlex {e.code} : {corps[:300]}\n(arrêt : le cache garde ce qui est acquis)")
    CACHE.mkdir(parents=True, exist_ok=True)
    d["_appel"] = {"date": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                   "credits_restants": reste}
    f.write_text(json.dumps(d))
    print(f"    [appel OpenAlex, crédits restants {reste}]", file=sys.stderr)
    return d


def filtre(q):
    return f"title_and_abstract.search:{q},publication_year:{DEPUIS}-{JUSQUA},type:{TYPES}"


def compter(q):
    return get({"filter": filtre(q), "per-page": 1, "select": "id"})["meta"]["count"]


def exporter(q):
    notices, page, total = [], 1, None
    while total is None or (page - 1) * 200 < total:
        d = get({"filter": filtre(q), "per-page": 200, "page": page,
                 "select": "id,doi,title,publication_year,type,primary_location"})
        total = d["meta"]["count"]
        page += 1
        for w in d["results"]:
            src = ((w.get("primary_location") or {}).get("source") or {})
            notices.append({"openalex": w["id"].rsplit("/", 1)[-1],
                            "doi": (w.get("doi") or "").replace("https://doi.org/", "").lower(),
                            "titre": w.get("title") or "", "annee": str(w.get("publication_year") or ""),
                            "lieu": src.get("display_name") or "", "type": w.get("type") or ""})
    return notices


def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()


def connus():
    """DOI et titres normalisés déjà passés au tri : corpus de la V2 et candidats des deux itérations du snowballing."""
    dois, titres = set(), set()
    exports = [json.loads((ICI / f"export-{b}.json").read_text())["notices"] for b in ("acm", "ieee", "openalex")]
    for n in (x for e in exports for x in e):
        dois.add((n.get("doi") or "").lower())
        titres.add(norm(n.get("titre")))
    for f, sep in (("corpus-brut.tsv", "\t"), ("tri/snowball-candidats.tsv", "\t"),
                   ("tri/snowball-iter2-candidats.tsv", "\t"), ("springer-retenus.tsv", "\t")):
        if not (ICI / f).exists():
            continue
        lignes = (ICI / f).read_text().splitlines()
        tete = lignes[0].split(sep)
        for ligne in lignes[1:]:
            c = dict(zip(tete, ligne.split(sep)))
            dois.add((c.get("doi") or "").lower())
            titres.add(norm(c.get("titre")))
    dois.discard("")
    return dois, {t for t in titres if len(t) > 25}


def principal():
    mode, args = sys.argv[1], sys.argv[2:]
    if mode == "compter":
        for b in args:
            print(f"{compter(texte(b)) if '|' not in b else compter(union(b.split('|'))):>6}  {b}")
    elif mode == "exporter":
        for b in args:
            print(f"{len(exporter(texte(b))):>6}  {b}")
    elif mode == "voir":
        dois, titres = connus()
        for b in args:
            ns = exporter(texte(b))
            neufs = [n for n in ns if n["doi"] not in dois and norm(n["titre"]) not in titres]
            print(f"== {b} : {len(ns)} notices, {len(neufs)} jamais triées")
            for n in sorted(neufs, key=lambda n: n["annee"]):
                print(f"   {n['annee']} {n['type'][:4]} {n['titre'][:105]}")
    elif mode == "bilan":
        bilan()
    elif mode == "requetes":
        ecrire_requetes()
    elif mode == "springer":
        springer_local()


def en_cache(q, page=1):
    """Vrai si l'export de cette requête est déjà acquis (ne dépense rien)."""
    params = {"filter": filtre(q), "per-page": 200, "page": page,
              "select": "id,doi,title,publication_year,type,primary_location"}
    return (CACHE / (hashlib.sha1(json.dumps(params, sort_keys=True).encode()).hexdigest()[:20] + ".json")).exists()


def date_appels():
    dates = sorted(json.loads(f.read_text())["_appel"]["date"] for f in CACHE.glob("*.json"))
    return dates[0], dates[-1]


def bilan():
    dois, titres = connus()
    jamais = lambda n: n["doi"] not in dois and norm(n["titre"]) not in titres  # noqa: E731
    par_id, branches_de = {}, {}

    def verser(nom, q):
        ns = exporter(q)
        for n in ns:
            par_id[n["openalex"]] = n
            branches_de.setdefault(n["openalex"], []).append(nom)
        return {n["openalex"] for n in ns}

    v2 = set()
    for b in V2:
        v2 |= verser("V2", texte(b))
    comp = {c: set().union(*(verser(c, texte(m)) for m in ms)) for c, ms in MORCEAUX.items()}
    v3 = v2.union(*comp.values())
    neuves = v3 - v2
    a_trier = {i for i in neuves if jamais(par_id[i])}
    v2_depuis = {i for i in v2 if jamais(par_id[i])}
    compte = lambda ids, cle: dict(sorted(__import__("collections").Counter(par_id[i][cle] for i in ids).items()))  # noqa: E731
    r = {"base": "openalex", "champ": "title_and_abstract.search",
         "filtres": f"publication_year:{DEPUIS}-{JUSQUA},type:{TYPES}",
         "appels": dict(zip(("premier", "dernier"), date_appels())),
         "requetes": {"V2": union(V2), **{c: texte(b) for c, b in COMPLEMENT.items()},
                      "V3": union(V2 + list(COMPLEMENT.values()))},
         "comptes": {"V2 le 2026-11-08 (export-openalex.json)": 377,
                     "V2 aujourd'hui": len(v2),
                     "V2 aujourd'hui, compte rendu par l'API pour la requête entière": compter(union(V2)),
                     "V3 (union des exports)": len(v3),
                     "V3, compte rendu par l'API pour la requête entière": compter(union(V2 + list(COMPLEMENT.values()))),
                     "nouvelles (V3 moins V2)": len(neuves),
                     "nouvelles jamais passées au tri": len(a_trier),
                     "V2 aujourd'hui, jamais passées au tri (parues ou indexées depuis le 2026-11-08)": len(v2_depuis)},
         "par_branche": {c: {"requete": texte(COMPLEMENT[c]), "notices": len(ids),
                             "hors V2": len(ids - v2), "hors V2 et jamais triées": len((ids - v2) & a_trier),
                             "propres à cette branche": len({i for i in ids - v2 if set(branches_de[i]) == {c}})}
                         for c, ids in comp.items()},
         "nouvelles_par_type": compte(neuves, "type"), "a_trier_par_type": compte(a_trier, "type"),
         "a_trier_par_annee": compte(a_trier, "annee")}
    etat = lambda i: ("V2 et V3" if i in v2 else "V3 seule (" + "+".join(sorted(set(branches_de[i]))) + ")"  # noqa: E731
                      if i in v3 else "non retrouvée")
    r["temoins"] = {nom: etat(i) for i, nom in TEMOINS.items()}
    r["snowball"] = {nom: etat(i) for i, nom in {**SNOWBALL, **AUTRES}.items()}
    par_titre = {norm(n["titre"]): i for i, n in par_id.items()}
    r["titres_signales_audit_A2"] = {}
    for t in SIGNALES:
        i = next((i for k, i in par_titre.items() if k.startswith(norm(t))), None)
        r["titres_signales_audit_A2"][t] = etat(i) if i else "non retrouvé"
    r["ecartees"] = {}
    for b, pourquoi in ECARTEES.items():
        q = union(b.split("|")) if "|" in b else texte(b)
        e = {"pourquoi": pourquoi, "requete": q, "notices": compter(q)}
        if en_cache(q):
            ns = exporter(q)
            e["hors V3"] = len({n["openalex"] for n in ns} - v3)
            e["jamais triées"] = sum(jamais(n) for n in ns)
        r["ecartees"][b] = e
    r["a_trier"] = [dict(par_id[i], branches="+".join(sorted(set(branches_de[i]))))
                    for i in sorted(a_trier, key=lambda i: (par_id[i]["annee"], par_id[i]["titre"]))]
    (ICI / "chaine-v3-mesure.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({k: v for k, v in r.items() if k not in ("a_trier", "requetes")}, ensure_ascii=False, indent=1))


# ---------------------------------------------------------------- requêtes prêtes à coller
def sciencedirect():
    """Sous-requêtes du complément, 8 connecteurs booléens au plus, flexions écrites en clair.

    Les 45 sous-requêtes de la V2 (sciencedirect.js) restent telles quelles : celles-ci s'y
    ajoutent. Même réduction que pour la V2 : `web OR website` pour le bloc WEB.
    """
    web = ["web", "website"]
    acc, acc_clavier = ["accessibility", "a11y", "WCAG"], ['"keyboard users"', '"keyboard navigation"']
    usr, usr_var = ["keyboard", '"screen reader"', '"assistive technology"'], ['"screen readers"', '"assistive technologies"']
    par = lambda t, n: [t[i:i + n] for i in range(0, len(t), n)]  # noqa: E731
    ou = lambda t: "(" + " OR ".join(t) + ")" if len(t) > 1 else t[0]  # noqa: E731
    sortie = []

    def ajouter(prefixe, bl):
        n = len(bl) - 1 + sum(len(b) - 1 for b in bl)
        assert n <= 8, (prefixe, n)
        sortie.append((f"{prefixe}-{sum(1 for s, _, _ in sortie if s.startswith(prefixe + '-')) + 1}",
                       " AND ".join(ou(b) for b in bl), n))

    for a in AUT_PLUS:
        ajouter("C1", [acc, usr, [a], web])
    for a in par(AUT_PLUS, 2):
        ajouter("C1u", [acc, usr_var, a, web])
    for a in par(AUT_PLUS, 4):
        ajouter("C1k", [acc_clavier, a, web])
    for d in par(R.DEF, 4):
        for y in par(DYN_PLUS, 3):
            ajouter("C2", [d, y, web])
    for r in par(RIC, 2):
        for e in par(EVA, 2):
            ajouter("C3", [acc, r, e, web])
    for r in par(RIC, 2):
        for e in par(EVA, 3):
            ajouter("C3k", [acc_clavier, r, e, web])
    for f in par(FOC, 4):
        for e in par(EVA, 3):
            ajouter("C4", [f, e, web])
    for m in par(LLM, 2):
        for e in par(EVA, 4):
            ajouter("C5", [["WCAG"], m, e, web])
    return sortie


def ecrire_requetes():
    v3 = V2 + list(COMPLEMENT.values())
    comp = list(COMPLEMENT.values())
    r = []
    for nom, bs in (("V3", v3), ("V3-complement", comp), *((f"V3-{c}", [b]) for c, b in COMPLEMENT.items())):
        q = " OR ".join(f"({R.acm_chaine(blocs(b))})" for b in bs)
        r.append({"id": nom, "base": "acm", "url": R.acm_url(q), "requete": q})
    for nom, bs in (("V3", v3), ("V3-complement", comp), *((f"V3-{c}", [b]) for c, b in COMPLEMENT.items())):
        q = " OR ".join(f"({R.ieee_chaine(blocs(b))})" for b in bs)
        r.append({"id": nom, "base": "ieee", "url": R.ieee_url(q), "requete": q,
                  "termes": sum(len(x) for b in bs for x in blocs(b))})
    for nom, bs in (("V2", V2), ("V3", v3), ("V3-complement", comp)):
        f = filtre(union(bs))
        r.append({"id": nom, "base": "openalex", "requete": f,
                  "url": API + "?" + urllib.parse.urlencode({"filter": f, "per-page": 200}, safe=":|(),\"")})
    q = union(comp)
    r.append({"id": "V3-complement", "base": "springer", "requete": q,
              "url": "https://api.springernature.com/meta/v2/json?" + urllib.parse.urlencode({"q": q, "p": 25, "s": 1})
                     + "&api_key=<SPRINGER_API_KEY>"})
    for nom, q, n in sciencedirect():
        r.append({"id": nom, "base": "sciencedirect", "requete": q, "connecteurs": n,
                  "url": "https://www.sciencedirect.com/search?" + urllib.parse.urlencode({"tak": q, "show": 100})})
    (ICI / "chaine-v3.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n")
    for e in r:
        print(f"{e['base']:<14}{e['id']:<16}{len(e['requete']):>6} caractères, URL de {len(e['url'])}"
              + (f", {e['termes']} termes" if "termes" in e else ""))


def springer_local():
    """Le filtre V3 appliqué au cache Springer de la V2 : une borne basse, sans appel à l'API.

    Le cache ne contient que ce que la V2 ramène sur le texte intégral ; une notice que seul le
    complément ramènerait n'y est pas. Rien n'est écrit : springer-retenus.tsv n'est pas touché.
    """
    import springer as S
    m = {k: [S.motif(t) for t in v] for k, v in BLOCS.items()}
    ok = lambda t, b: all(any(x.search(t) for x in m[n]) for n in b.split("&"))  # noqa: E731
    dois, titres = connus()
    vus, lues, v2, v3, neuves = set(), 0, 0, 0, []
    for f in sorted(S.CACHE.glob("0*.json")):
        for r in json.loads(f.read_text()).get("records", []):
            doi = r.get("doi") or r.get("identifier")
            if doi in vus:
                continue
            vus.add(doi)
            lues += 1
            t = " ".join([r.get("title", ""), str(r.get("abstract", "")), " ".join(r.get("keyword", []))]).lower()
            dans_v2 = any(ok(t, b) for b in V2)
            par = [c for c, b in COMPLEMENT.items() if ok(t, b)]
            v2 += dans_v2
            v3 += bool(dans_v2 or par)
            if par and not dans_v2:
                neuves.append((r.get("publicationDate", "")[:4], "+".join(par),
                               "déjà triée" if (doi or "").lower() in dois or norm(r.get("title")) in titres else "jamais triée",
                               doi, r.get("title", "")[:100]))
    print(f"{lues} notices du cache, V2 {v2}, V3 {v3}, hors V2 {len(neuves)}")
    for x in sorted(neuves):
        print("  " + "  ".join(x))


if __name__ == "__main__":
    principal()
