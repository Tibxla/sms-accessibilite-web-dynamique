// Résumés complets ACM et IEEE, lus sur la page de chaque article. Copie pour le lot V3 (2026-11-24) :
// lit tri/v3-candidats.tsv, écrit tri/resumes-complets-v3.json.
//
// Version d'origine :
// Les pages de résultats des deux sites ne donnent qu'un extrait d'environ 250 caractères
// (constaté le 2026-11-10 : les 162 résumés ACM et IEEE de la passe 2 s'arrêtaient sur « ... »).
// Chrome de la UM880 (CDP 127.0.0.1:9222), sans compte ; prendre le verrou du Chrome avant.
//
//   node recherche/resumes-complets.js   -> recherche/tri/resumes-complets.json (hors git)
const { chromium } = require('playwright-core');
const fs = require('fs');
const path = require('path');

const ICI = __dirname;
const SORTIE = path.join(ICI, 'tri', 'resumes-complets-v3.json');
const attendre = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const lignes = fs.readFileSync(path.join(ICI, 'tri', 'v3-candidats.tsv'), 'utf8').trim().split('\n');
  const tete = lignes[0].split('\t');
  const cand = lignes.slice(1).map((l) => Object.fromEntries(l.split('\t').map((v, i) => [tete[i], v])));
  const ieee = JSON.parse(fs.readFileSync(path.join(ICI, 'export-ieee-v3.json'), 'utf8')).notices;
  const numero = Object.fromEntries(ieee.map((n) => [n.doi.toLowerCase(), n.ieee]));
  const deja = fs.existsSync(SORTIE) ? JSON.parse(fs.readFileSync(SORTIE, 'utf8')) : {};
  const a_faire = cand.filter((e) => e.doi && (e.bases.includes('acm') || e.bases.includes('ieee'))
    && (/(\.\.\.|…)\s*$/.test(e.resume) || e.resume.length < 300) && !deja[e.id])
    .map((e) => ({ ...e, source: e.bases.includes('acm') ? 'acm' : 'ieee', doi: e.doi.replace(/^https?:\/\/doi.org\//, '') }));
  process.stderr.write(`${a_faire.length} résumés à lire\n`);

  const navigateur = await chromium.connectOverCDP('http://127.0.0.1:9222');
  const page = await navigateur.contexts()[0].newPage();
  try {
    for (const e of a_faire) {
      let url;
      if (e.source === 'acm') url = `https://dl.acm.org/doi/${e.doi}`;
      else if (numero[e.doi.toLowerCase()]) url = `https://ieeexplore.ieee.org/document/${numero[e.doi.toLowerCase()]}/`;
      else { process.stderr.write(`${e.id} : pas de numéro IEEE\n`); continue; }
      let texte = '';
      try {
        await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
        for (let i = 0; i < 15 && !texte; i++) {
          await attendre(1500);
          texte = await page.evaluate((src) => {
            const sel = src === 'acm'
              ? ['section#abstract div[role="paragraph"]', 'section#abstract', '.abstractSection', '#abstracts']
              : ['.abstract-text div[xplmathjax]', '.abstract-text', 'div.abstract-desktop-div'];
            // Tous les paragraphes du résumé : querySelector seul ne rendait que le premier
            // (constaté par l'audit du 2026-11-13 : ReFLAIR lu à 725 caractères sur 2 126).
            for (const s of sel) {
              const t = [...document.querySelectorAll(s)].map((n) => n.textContent.trim()).filter(Boolean).join(' ');
              if (t.length > 80) return t.replace(/\s+/g, ' ').replace(/^Abstract:?\s*/i, '');
            }
            return '';
          }, e.source);
        }
      } catch (err) {
        process.stderr.write(`${e.id} : ${err.message.split('\n')[0]}\n`);
      }
      deja[e.id] = { url, resume: texte };
      fs.writeFileSync(SORTIE, JSON.stringify(deja, null, 1));
      process.stderr.write(`${e.id} ${e.source} ${texte.length}\n`);
      await attendre(4000);
    }
  } finally {
    await page.close();
    await navigateur.close();
  }
})();
