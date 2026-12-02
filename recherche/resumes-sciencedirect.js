// Résumés des études ScienceDirect restées sans résumé (export de la passe titre sans résumé).
// Écrits dans tri/resumes-sciencedirect.json (hors git) pour la page de lecture de Thibaud ;
// le script n'affiche que leur longueur. Chrome de la UM880 (CDP 127.0.0.1:9222), sans compte,
// verrou pris avant ; 18 s entre deux pages (ScienceDirect bloque après une rafale, 2026-11-10).
//
//   node recherche/resumes-sciencedirect.js
const { chromium } = require('playwright-core');
const fs = require('fs');
const path = require('path');

const SORTIE = path.join(__dirname, 'tri', 'resumes-sciencedirect.json');
const PII = {
  E0001: 'S1066224317000545', E0002: 'S1570826826000132', E0003: 'B9780443336775000088',
  E0004: 'S1071581913001006', E0007: 'S0920548917302775', E0118: 'S0747717110001380',
};
const attendre = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const deja = fs.existsSync(SORTIE) ? JSON.parse(fs.readFileSync(SORTIE, 'utf8')) : {};
  const navigateur = await chromium.connectOverCDP('http://127.0.0.1:9222');
  const page = await navigateur.contexts()[0].newPage();
  try {
    for (const [id, pii] of Object.entries(PII)) {
      if (deja[id] && deja[id].resume) continue;
      const url = `https://www.sciencedirect.com/science/article/pii/${pii}`;
      let r = { resume: '', doi: '', annee: '', lieu: '' };
      try {
        await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
        for (let i = 0; i < 12 && !r.resume; i++) {
          await attendre(2000);
          r = await page.evaluate(() => {
            const meta = (n) => (document.querySelector(`meta[name="${n}"]`) || {}).content || '';
            const blocs = [...new Set(document.querySelectorAll('div.abstract.author, #abstracts .abstract, div.Abstracts .abstract'))]
              .filter((b) => !/highlights|graphical/i.test(b.querySelector('h2,h3')?.textContent || ''));
            const t = [...new Set(blocs.map((b) => [...b.querySelectorAll('p, div.u-margin-s-bottom')].map((p) => p.textContent.trim()).filter(Boolean).join(' ') || b.textContent.trim()))].join(' ');
            return { resume: t.replace(/\s+/g, ' ').replace(/^Abstract:?\s*/i, ''), doi: meta('citation_doi'),
                     annee: (meta('citation_publication_date') || meta('citation_date')).slice(0, 4),
                     lieu: meta('citation_journal_title') || meta('citation_book_title') || meta('citation_inbook_title') };
          });
          if (/Are you a robot|captcha/i.test(await page.title())) { process.stderr.write(`${id} : anti-robot\n`); break; }
        }
      } catch (err) { process.stderr.write(`${id} : ${err.message.split('\n')[0]}\n`); }
      deja[id] = { url, ...r };
      fs.writeFileSync(SORTIE, JSON.stringify(deja, null, 1));
      process.stderr.write(`${id} résumé ${r.resume.length} car., doi ${r.doi ? 'oui' : 'non'}\n`);
      await attendre(18000);
    }
  } finally { await page.close(); await navigateur.close(); }
})();
