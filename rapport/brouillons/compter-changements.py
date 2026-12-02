#!/usr/bin/env python3
"""Recalcule les nombres de brouillons/changements-criteres.tex à partir de recherche/tri/.

À relancer après le gel du corpus : python3 compter-changements.py
Les comptes mécaniques (codes, votes, pages) sont lus dans les fichiers. Le rattachement d'une
exclusion à une règle ajoutée ne l'est pas : il vient de la lecture des justifications des deux
relecteurs et de passe3-arbitrage.tsv (listes REGLES ci-dessous). Le script vérifie seulement que
ces études ont toujours la décision attendue.
"""
import collections
import csv
import re
from pathlib import Path

TRI = Path(__file__).resolve().parents[2] / "recherche" / "tri"
C = collections.Counter


def lire(nom):
    with open(TRI / nom, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def premier(r):
    return r.get("critere_claude", r.get("critere_fable", ""))


# Exclusions au texte intégral rattachées à une règle des 13 et 14 novembre (lecture des justifications).
# Critère : la règle fonde le code retenu. Non comptées, parce que E7 passe avant : E0406, E0418, E0430, S0092.
REGLES = {
    "agir sur l'interface (13/11)": ["E0069", "E0555", "E0683", "E0002", "S0018", "V0043", "V0159"],
    "réparation par sa détection (13/11)": ["E0626", "S0254", "S0311", "V0051"],  # V0051 : code ouvert (E5 ou E3)
    "qui produit l'interaction (14/11)": ["E0165", "E0518", "E0060", "E0193", "S0498"],
    "exécution décrite (14/11)": ["E0382", "E0709", "E0023", "E0440", "S0389"],
}

FUSIONS = [
    ("base, titre", "lot1-titres-fusion.tsv"), ("base, titre (lot 2)", "lot2-titres-fusion.tsv"),
    ("snowballing 1, titre", "snowball-titres-fusion.tsv"), ("snowballing 1, résumé", "snowball-resumes-fusion.tsv"),
    ("snowballing 2, titre", "snowball-iter2-titres-fusion.tsv"), ("snowballing 2, résumé", "snowball-iter2-resumes-fusion.tsv"),
    ("snowballing 3, titre", "snowball-iter3-titres-fusion.tsv"), ("snowballing 3, résumé", "snowball-iter3-resumes-fusion.tsv"),
    ("V3, titre", "v3-titres-fusion.tsv"), ("V3, résumé", "v3-resumes-fusion.tsv"),
    ("V3 ScienceDirect, titre", "v3sd-titres-fusion.tsv"), ("V3 ScienceDirect, résumé", "v3sd-resumes-fusion.tsv"),
]

print("== Titre et résumé (fichiers de fusion) : exclues, gardées sur un seul avis, E12 du premier relecteur")
e12 = 0
seul = 0
apres_1911 = C()
for nom, f in FUSIONS:
    R = lire(f)
    E = [r for r in R if r["decision"] == "E"]
    des = [r for r in R if r["decision"] == "G" and "désaccord" in r["regle"]]
    n12 = sum(1 for r in E if premier(r) == "E12")
    e12 += n12
    seul += len(des)
    if nom.startswith(("snowballing 2", "snowballing 3", "V3")):
        apres_1911["titre" if "titre" in nom else "résumé"] += len(R)
    print(f"  {nom:28} n={len(R):4} exclues={len(E):4} gardées sur un seul avis={len(des):3} E12={n12}")

# Passe résumé de la base : pas de colonne critère dans le bilan, on reprend le dernier fichier du premier relecteur.
bil = lire("passe2-bilan.tsv")
src = {}
for f in ["passe2a-extraits-fusion.tsv", "passe2b-complets-fusion.tsv", "passe2c-complets-fusion.tsv"]:
    for r in lire(f):
        src[r["id"]] = (r["critere_claude"], "avant le 13/11", "")
for f in ["passe2d-sciencedirect-claude.tsv", "passe2e-fable.tsv"]:
    for r in lire(f):
        src[r["id"]] = (r["critere"], "après le 13/11", r["justification"])
just = {}
for f in ["passe2a-extraits-claude.tsv", "passe2b-complets-claude.tsv", "passe2c-complets-claude.tsv"]:
    for r in lire(f):
        just[r["id"]] = r.get("justification", "")
E = [r["id"] for r in bil if r["decision"] == "E"]
des = [r for r in bil if r["decision"] == "G" and "désaccord" in r["regle"]]
avant = [i for i in E if i in src and src[i][1] == "avant le 13/11"]
n12 = sum(1 for i in E if i in src and src[i][0] == "E12")
e12 += n12
seul += len(des)
print(f"  base, résumé                 n={len(bil):4} exclues={len(E):4} gardées sur un seul avis={len(des):3} E12={n12}")
print(f"     exclusions décidées avant les règles du 13/11 : {len(avant)}, codes {sorted(C(src[i][0] for i in avant).items())}")
print(f"     sans code (volumes d'actes exclus sur métadonnées) : {[i for i in E if i not in src]}")
chap = [i for i in E if i in src and src[i][0] == "E7" and re.search("chapitre", src[i][2] + just.get(i, ""), re.I)]
print(f"     E7 dont la justification du premier relecteur nomme un chapitre : {len(chap)} {chap}")
print(f"  E12 au titre et au résumé, code du premier relecteur : {e12}")
print(f"  passages gardés sur un seul avis (titre et résumé) : {seul}")
print(f"  décisions du second relecteur depuis le 19/11 (itérations 2 et 3, V3) : {dict(apres_1911)}")

print("== E7 à la passe titre de la base (code du premier relecteur)")
cl = {r["id"]: r for r in lire("lot1-titres-claude.tsv")}
suite = {r["id"] for r in bil}
for r in lire("lot1-titres-fusion.tsv"):
    if r["decision"] == "E" and r["critere_claude"] == "E7":
        print(f"  {r['id']} codex={r['critere_codex']} relue ensuite={'oui' if r['id'] in suite else 'non'} | {cl[r['id']]['justification']} | {r['lieu'][:45]}")

print("== Texte intégral (passe3-bilan.tsv)")
b3 = {r["id"]: r for r in lire("passe3-bilan.tsv")}
I = [i for i, r in b3.items() if r["decision"] == "I"]
X = [i for i, r in b3.items() if r["decision"] == "E"]
print(f"  décidées={len(b3)} incluses={len(I)} exclues={len(X)} codes={sorted(C(b3[i]['critere'] for i in X).items())}")
deux = [i for i in X if b3[i]["decision_fable"] == "E" and b3[i]["decision_codex"] == "E"]
sans = [i for i in X if not b3[i]["decision_fable"] and not b3[i]["decision_codex"]]
vote = [i for i in X if "I" in (b3[i]["decision_fable"], b3[i]["decision_codex"])]
print(f"  exclues par les deux relecteurs={len(deux)} ; sans double lecture={len(sans)} {sans}")
print(f"  exclues avec au moins un vote d'inclusion={len(vote)} : {[(i, b3[i]['critere'], b3[i]['decision_fable'] or '-', b3[i]['decision_codex'] or '-') for i in vote]}")
print(f"  dont doublons E9 : {[i for i in vote if b3[i]['critere'] == 'E9']}")
print(f"  incluses avec un vote d'exclusion : {[i for i in I if 'E' in (b3[i]['decision_fable'], b3[i]['decision_codex'])]}")
print(f"  E12 final : {[i for i in X if b3[i]['critere'] == 'E12']}")
print(f"  moins de 4 pages : {[(i, b3[i]['pages']) for i in X if b3[i]['pages'].isdigit() and int(b3[i]['pages']) < 4]}")
print(f"  code fixé par l'ordre de priorité : {[i for i in X if 'priorité' in b3[i]['regle'] or 'passe avant' in b3[i]['regle']]}")
arb = lire("passe3-arbitrage.tsv")
print(f"  arbitrages : {len(arb)} ; par date {sorted(C(r['date'] for r in arb).items())}")
print("== Rattachement aux règles ajoutées (lecture des justifications)")
tous = []
for regle, ids in REGLES.items():
    faux = [i for i in ids if b3.get(i, {}).get("decision") != "E"]
    v = [i for i in ids if i in vote]
    tous += ids
    print(f"  {regle:38} {len(ids)} exclusions {ids} ; avec un vote d'inclusion : {len(v)} {v}" + (f" ; À REVOIR {faux}" if faux else ""))
print(f"  total={len(tous)} (sans double compte : {len(set(tous))}) ; avec un vote d'inclusion={len([i for i in set(tous) if i in vote])}")
print(f"  exclues avec un vote d'inclusion hors règle ajoutée et hors E9 : {[i for i in vote if i not in tous and b3[i]['critere'] != 'E9']}")

print("== Extraction consolidée")
ext = lire("extraction-consolidee.tsv")
ids = {r["id"] for r in ext}
print(f"  lignes={len(ext)} ; incluses sans extraction consolidée : {sorted(set(I) - ids)} ; extraites non incluses : {sorted(ids - set(I))}")
print(f"  préprints : {[r['id'] for r in ext if 'print' in r['type_lieu']]}")
print(f"  chapitres : {[r['id'] for r in ext if 'chap' in r['type_lieu']]}")
print(f"  parcours scripté : {[r['id'] for r in ext if 'script' in r['technique']]}")
print(f"  fiabilité douteuse : {[r['id'] for r in ext if 'dout' in r['fiabilite']]}")
print(f"  type de recherche : {dict(C(r['type_recherche'] for r in ext))}")
des_inc = collections.defaultdict(list)
for nom, f in FUSIONS + [("base, résumé", "passe2-bilan.tsv")]:
    for r in lire(f):
        if r["id"] in I and "désaccord" in r["regle"]:
            des_inc[r["id"]].append(nom)
print(f"  incluses gardées sur un seul avis à une passe : {dict(des_inc)}")
