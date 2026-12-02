// Résumés lus sur la page de l'éditeur (Springer, ACM, ScienceDirect) pour les notices dont OpenAlex
// et Crossref n'ont pas le résumé. Chrome de la UM880 (CDP 127.0.0.1:9222), sans compte, verrou pris
// avant ; 6 s entre deux pages (18 s pour ScienceDirect).
//
//   node recherche/resumes-editeurs.js tri/snowball-resumes.json   -> complète le fichier sur place
const { chromium } = require('playwright-core');
const fs = require('fs');
const path = require('path');

const FICHIER = path.resolve(process.argv[2]);
const attendre = (ms) => new Promise((r) => setTimeout(r, ms));
const SELECTEURS = [
  '#Abs1-content', 'section[data-title="Abstract"] .c-article-section__content',   // Springer
  'section#abstract div[role="paragraph"]', 'section#abstract',                      // ACM
  'div.abstract.author', '#abstracts .abstract',                                      // ScienceDirect
];

(async () => {
  const notices = JSON.parse(fs.readFileSync(FICHIER, 'utf8'));
  const navigateur = await chromium.connectOverCDP('http://127.0.0.1:9222');
  const page = await navigateur.contexts()[0].newPage();
  try {
    for (const [id, n] of Object.entries(notices)) {
      if (n.resume || !n.doi) continue;
      let texte = '';
      try {
        await page.goto(`https://doi.org/${n.doi}`, { waitUntil: 'domcontentloaded', timeout: 60000 });
        for (let i = 0; i < 12 && !texte; i++) {
          await attendre(1500);
          texte = await page.evaluate((sels) => {
            for (const s of sels) {
              const t = [...new Set([...document.querySelectorAll(s)].map((e) => e.textContent.trim()))].filter(Boolean).join(' ');
              if (t.length > 80 && !/Unable to display preview/.test(t)) return t.replace(/\s+/g, ' ').replace(/^Abstract:?\s*/i, '');
            }
            return '';
          }, SELECTEURS);
        }
      } catch (e) {
        process.stderr.write(`${id} : ${e.message.split('\n')[0]}\n`);
      }
      if (texte) { n.resume = texte; n.source = 'page de l\'éditeur'; }
      fs.writeFileSync(FICHIER, JSON.stringify(notices, null, 1));
      process.stderr.write(`${id} ${n.doi} ${texte.length}\n`);
      await attendre(n.doi.startsWith('10.1016') ? 18000 : 6000);
    }
  } finally {
    await page.close();
    await navigateur.close();
  }
})();
