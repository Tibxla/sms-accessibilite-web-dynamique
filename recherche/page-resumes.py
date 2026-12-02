#!/usr/bin/env python3
"""Page de lecture des résumés pour Thibaud, servie sur le hub privé (tailnet seulement).

Deux listes : les 37 études qu'il trie seul (résumés Springer non libres et études sans résumé),
et l'échantillon de contrôle à l'aveugle (20 décisions de la passe résumé, 30 de la passe titre),
tiré avec la graine 20261113. La page ne montre aucune décision de Claude ni de Codex.

La page est ignorée par git et n'est servie que sur le tailnet.

    python3 recherche/page-resumes.py   -> revisions/memoire-tri/index.html, tri/controle-echantillon.tsv
"""
import csv
import glob
import html
import json
import pathlib
import random

ICI = pathlib.Path(__file__).parent
TRI = ICI / "tri"
SORTIE = ICI.parent.parent / "revisions" / "memoire-tri" / "index.html"


def lire(p):
    with open(p) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def resumes_springer():
    out = {}
    for f in glob.glob(str(ICI / "cache-springer" / "0*.json")):
        for r in json.load(open(f)).get("records", []):
            out[(r.get("doi") or "").lower()] = str(r.get("abstract") or "")
    return out


def main():
    bilan = {r["id"]: r for r in lire(TRI / "passe2-bilan.tsv")}
    p2 = json.load(open(TRI / "resumes-passe2.json"))
    complets = json.load(open(TRI / "resumes-complets.json"))
    spr = resumes_springer()
    sd_f = TRI / "resumes-sciencedirect.json"   # resumes-sciencedirect.js, 2026-11-13
    sd = json.load(open(sd_f)) if sd_f.exists() else {}
    fr_f = TRI / "resumes-traduction-fr.json"   # traduction par Codex, 2026-11-14 et 2026-11-16
    fr = json.load(open(fr_f)) if fr_f.exists() else {}

    oa_f = TRI / "resumes-crossref.json"   # Crossref puis OpenAlex pour les 29 Springer, 2026-11-16 : E0017 seul
    oa = {k: v for k, v in (json.load(open(oa_f)) if oa_f.exists() else {}).items() if v.get("resume")}

    e2_f = TRI / "passe2e-a-trier.json"
    e2r = {k: v for k, v in (json.load(open(e2_f)) if e2_f.exists() else {}).items() if v.get("resume")}

    def resume(i):
        if i in e2r:
            return e2r[i]["resume"], "Springer (API)"
        if i in oa:
            return oa[i]["resume"], "OpenAlex"
        if i in complets and complets[i]["resume"]:
            return complets[i]["resume"], "page de l'article"
        if sd.get(i, {}).get("resume"):
            return sd[i]["resume"], "page ScienceDirect de l'article"
        e = p2.get(i, {})
        if e.get("resume"):
            return e["resume"], e["source"]
        doi = (e.get("doi") or bilan.get(i, {}).get("doi") or "").lower()
        if doi in spr and spr[doi]:
            return spr[doi], "Springer (API)"
        return "", "aucun résumé disponible"

    a_trier = [r for r in lire(TRI / "passe2-a-lire-thibaud.tsv")]
    ids_37 = {r["id"] for r in a_trier}

    random.seed(20261113)
    pool_resume = sorted(i for i, r in bilan.items()
                         if r["decision"] in ("G", "E") and i not in ids_37 and p2.get(i, {}).get("resume")
                         and "springer" not in p2[i]["source"])
    pool_titre = sorted(r["id"] for r in lire(TRI / "lot1-titres-fusion.tsv"))
    ech_resume = sorted(random.sample(pool_resume, 20))
    ech_titre = sorted(random.sample([i for i in pool_titre if i not in ech_resume and i not in ids_37], 30))

    titres = {r["id"]: r for r in lire(TRI / "lot1-titres.tsv")}
    titres.update({r["id"]: r for r in lire(TRI / "lot2-titres.tsv")})

    with open(TRI / "controle-echantillon.tsv", "w") as o:
        o.write("id\tpasse\n")
        for i in ech_resume:
            o.write(f"{i}\tresume\n")
        for i in ech_titre:
            o.write(f"{i}\ttitre\n")

    def carte(i, avec_resume=True):
        t = dict(titres.get(i) or bilan.get(i) or {})
        for k in ("annee", "lieu"):
            t[k] = t.get(k) or sd.get(i, {}).get(k, "")
        doi = (bilan.get(i, {}).get("doi") or p2.get(i, {}).get("doi") or sd.get(i, {}).get("doi") or "")
        lien = f'<a href="https://doi.org/{html.escape(doi)}" target="_blank" rel="noopener">article</a>' if doi else ""
        bloc = ""
        tr = fr.get(i, {})
        if avec_resume:
            texte, src = resume(i)
            if texte and tr.get("resume"):
                bloc = (f'<p class="resume">{html.escape(tr["resume"])}</p>'
                        f'<details><summary>Texte original (anglais)</summary><p class="resume">{html.escape(texte)}</p></details>'
                        f'<p class="src">Source du résumé : {html.escape(src)} ; traduction automatique.</p>')
            elif texte:
                if "Springer" in src:
                    genre = "article" if doi.lower().startswith("10.1007/s") else "chapter"
                    url = f"https://link.springer.com/{genre}/{doi}"
                    bloc = (f'<p class="fr"><a href="{html.escape(url)}" target="_blank" rel="noopener">Lire ce résumé en français '
                            f'chez Springer →</a> (Chrome propose « Traduire » ; coche « Toujours traduire l\'anglais » '
                            f'une fois, les suivants s\'ouvriront en français)</p>'
                            f'<details><summary>Résumé en anglais</summary>'
                            f'<p class="resume">{html.escape(texte)}</p></details>')
                else:
                    bloc = f'<p class="resume">{html.escape(texte)}</p><p class="src">Source du résumé : {html.escape(src)}.</p>'
            else:
                bloc = '<p class="src">Aucun résumé disponible nulle part : décide sur le titre, ou ouvre l\'article.</p>'
        else:
            bloc = '<p class="src">Contrôle de la passe titre : décide sur le titre et le lieu seulement.</p>'
        titre_fr = f'<p class="trad">{html.escape(tr["titre"])}</p>' if tr.get("titre") else ""
        return (f'<article id="{i}"><p class="meta"><b>{i}</b> · {html.escape(t.get("annee", ""))} · '
                f'{html.escape(t.get("lieu", ""))} {lien}</p><h3>{html.escape(t.get("titre", ""))}</h3>{titre_fr}{bloc}</article>')

    # Les 6 études ScienceDirect dont le résumé a été retrouvé le 2026-11-13 sont triées par Claude
    # et Codex (tri/passe2d-sciencedirect-*.tsv), à la demande de Thibaud le 2026-11-14 ; elles
    # restent dans ids_37 pour que l'échantillon de contrôle ne change pas.
    aux_modeles = {"E0001", "E0002", "E0003", "E0004", "E0007", "E0118"}
    # Le 2026-11-16, Thibaud confie aussi les 31 autres à Fable et Codex (tri/passe2e-*.tsv) :
    # il ne garde que l'échantillon de contrôle.
    aux_modeles |= {r["id"] for r in a_trier}
    a_trier = [r for r in a_trier if r["id"] not in aux_modeles]
    corps = ([f'<h2>Les {len(a_trier)} études à trier</h2>'] + [carte(r["id"]) for r in a_trier]) if a_trier else []
    # Second tour du contrôle (2026-11-16, graine 20261116) : le premier tour a servi d'étalonnage.
    c2 = TRI / "controle2-echantillon.tsv"
    if c2.exists():
        fr3_f = TRI / "resumes-traduction-fr-3.json"
        if fr3_f.exists():
            fr.update(json.load(open(fr3_f)))
        e2 = lire(c2)
        ech_resume = [r["id"] for r in e2 if r["passe"] == "resume"]
        ech_titre = [r["id"] for r in e2 if r["passe"] == "titre"]
    corps += [f'<h2>1. Les {len(ech_resume)} premières : lis le résumé</h2>'] + [carte(i) for i in ech_resume]
    corps += [f'<h2>2. Les {len(ech_titre)} suivantes : le titre suffit</h2>'] + [carte(i, False) for i in ech_titre]
    page = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Résumés à lire, mémoire</title>
<style>body{{font:16px/1.55 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px;background:#f6f7f9;color:#18202b}}
article{{background:#fff;border:1px solid #d8dee6;border-radius:8px;padding:12px 16px;margin:10px 0}}
article:target{{outline:3px solid #1f5fa8}} h3{{margin:.2em 0 .4em;font-size:1.05rem}} .meta,.src{{color:#5b6878;font-size:.88rem;margin:0}}
.resume{{margin:.4em 0}} .trad{{margin:0 0 .4em;font-style:italic}} .fr a{{font-weight:600}} details summary{{cursor:pointer;color:#5b6878;font-size:.88rem}} @media (prefers-color-scheme: dark){{body{{background:#11161d;color:#e6ebf1}}article{{background:#19212b;border-color:#2b3542}}.meta,.src{{color:#9aa6b4}}a{{color:#7fb0ea}}}}</style></head>
<body><h1>Résumés à lire pour le tri du mémoire</h1><p class="src">Page privée, servie sur le tailnet seulement. Les décisions se prennent dans l'artefact « Tri des résumés du mémoire ». Aucune décision de Claude ni de Codex n'apparaît ici.</p>
{''.join(corps)}</body></html>"""
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    SORTIE.write_text(page)
    print(f"{len(a_trier)} à trier, {len(ech_resume)} contrôle résumé, {len(ech_titre)} contrôle titre -> {SORTIE}")


if __name__ == "__main__":
    main()
