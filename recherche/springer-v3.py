#!/usr/bin/env python3
"""Springer Nature : le complément de la chaîne V3, copie de `springer.py` (qui reste celui de la V2).

Même méthode que la V2 : la clé gratuite de la Meta API ne cherche que dans le texte intégral ;
on télécharge tout ce que rend la requête du complément (`chaine-v3.json`, entrée
`V3-complement`, base springer), puis on applique en local, au titre, au résumé et aux
mots-clés, les branches retenues de la V3. Décision du 2026-11-24 : **C1, C2, C3 et C5**, pas C4.

La requête téléchargée est celle du complément entier (C4 compris, 4 967 notices le 2026-11-23) :
c'est celle que décrit `chaine-v3.md` §6 ; C4 n'est retiré qu'au filtre local.

Le filtre est appliqué aux deux caches : `cache-springer-v3/` (complément) et `cache-springer/`
(V2), qui contient déjà des notices du complément. Rien de la V2 n'est réécrit.

Limites du contrat : 500 appels par jour, 100 par minute. Une relance reprend où elle s'était
arrêtée (le lendemain si le quota est épuisé).

    python3 recherche/springer-v3.py telecharger   # reprend, s'arrête net au premier refus
    python3 recherche/springer-v3.py filtrer       # écrit springer-v3-retenus.tsv et resumes-springer-v3.json
"""
import importlib.util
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
CACHE = ICI / "cache-springer-v3"          # cache neuf : celui de la V2 n'est pas touché
CACHE_V2 = ICI / "cache-springer"
PAGE = 25
BRANCHES = ["C1", "C2", "C3", "C5"]       # C4 écartée (bruitée), décision du 2026-11-24


def _mesure():
    spec = importlib.util.spec_from_file_location("chaine_v3_mesure", ICI / "chaine-v3-mesure.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


CHAINE = next(e["requete"] for e in json.loads((ICI / "chaine-v3.json").read_text())
              if e["base"] == "springer" and e["id"] == "V3-complement")


def cle():
    if "SPRINGER_API_KEY" not in os.environ:
        for ligne in (ICI.parent.parent / ".env").read_text().splitlines():
            if ligne.startswith("SPRINGER_API_KEY="):
                return ligne.split("=", 1)[1].strip()
    return os.environ["SPRINGER_API_KEY"]


def appel(debut):
    url = "https://api.springernature.com/meta/v2/json?" + urllib.parse.urlencode(
        {"q": CHAINE, "p": PAGE, "s": debut, "api_key": cle()})
    with urllib.request.urlopen(url, timeout=90) as r:
        return json.load(r)


def telecharger():
    CACHE.mkdir(exist_ok=True)
    (CACHE / ".gitignore").write_text("*\n")
    total, debut, appels = None, 1, 0
    while total is None or debut <= total:
        f = CACHE / f"{debut:06d}.json"
        if f.exists():
            d = json.loads(f.read_text())
        else:
            try:
                d = appel(debut)
            except urllib.error.HTTPError as e:
                print(f"arrêt à s={debut} : HTTP {e.code} {e.read()[:200]!r} "
                      f"({appels} appels cette fois) ; relancer plus tard pour reprendre")
                return 1
            except urllib.error.URLError as e:
                print(f"arrêt à s={debut} : {e} ({appels} appels cette fois)")
                return 1
            f.write_text(json.dumps(d))
            appels += 1
            time.sleep(0.8)  # moins de 100 appels par minute
        total = int(d["result"][0]["total"])
        if debut == 1 and appels == 1:
            print(f"total annoncé par l'API : {total}", flush=True)
        debut += PAGE
        if appels and appels % 20 == 0:
            print(f"  s={debut}, {appels} appels", flush=True)
    (CACHE / "fini.txt").write_text(f"{total} notices, chaîne : {CHAINE}\n")
    print(f"complet : {total} notices ({appels} appels cette fois)")
    return 0


def filtrer():
    M = _mesure()
    import springer as S  # noqa: E402  (motif() de la V2, flexions admises, lu et non modifié)
    m = {k: [S.motif(t) for t in v] for k, v in M.BLOCS.items()}
    ok = lambda t, b: all(any(x.search(t) for x in m[n]) for n in b.split("&"))  # noqa: E731
    lus = {"cache-springer-v3": 0, "cache-springer": 0}
    vus, retenus, resumes = set(), [], {}
    for nom, dossier in (("cache-springer-v3", CACHE), ("cache-springer", CACHE_V2)):
        for f in sorted(dossier.glob("0*.json")):
            for r in json.loads(f.read_text()).get("records", []):
                doi = r.get("doi") or r.get("identifier")
                if doi in vus:
                    continue
                vus.add(doi)
                lus[nom] += 1
                ab = r.get("abstract", "")
                if isinstance(ab, dict):
                    ab = " ".join(str(v) for v in ab.values())
                texte = " ".join([r.get("title", ""), str(ab), " ".join(r.get("keyword", []))]).lower()
                par = [c for c in BRANCHES if ok(texte, M.COMPLEMENT[c])]
                if not par:
                    continue
                v2 = "+".join(b for b, q in zip(("S1", "S2"), M.V2) if ok(texte, q))
                retenus.append((doi, r.get("publicationDate", "")[:4], r.get("contentType", ""),
                                r.get("publicationName", "").replace("\t", " "),
                                re.sub(r"\s+", " ", r.get("title", "")), "+".join(par), v2, nom))
                resumes[doi] = re.sub(r"\s+", " ", str(ab)).strip()
    sortie = ICI / "springer-v3-retenus.tsv"
    with sortie.open("w") as o:
        o.write("doi\tannee\ttype\tpublication\ttitre\tbranches\tv2_locale\tcache\n")
        for x in sorted(retenus, key=lambda x: (x[1], x[4].lower())):
            o.write("\t".join(x) + "\n")
    (ICI / "resumes-springer-v3.json").write_text(json.dumps(resumes, ensure_ascii=False, indent=1))
    par_b = {c: sum(c in x[5].split("+") for x in retenus) for c in BRANCHES}
    print(f"notices lues : {lus} ; retenues par C1, C2, C3 ou C5 : {len(retenus)} {par_b} ; "
          f"dont aussi V2 au filtre local : {sum(bool(x[6]) for x in retenus)} -> {sortie.name}")


if __name__ == "__main__":
    sys.exit({"telecharger": telecharger, "filtrer": filtrer}[sys.argv[1]]() or 0)
