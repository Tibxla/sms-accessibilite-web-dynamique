// PDF ScienceDirect en accès libre (revue en libre accès ou archive ouverte d'Elsevier), par le
// Chrome de la UM880, sans compte ; verrou du Chrome pris avant. On ouvre /pdfft, qui redirige vers
// pdf.sciencedirectassets.com, et on garde la réponse dont les premiers octets sont %PDF.
//
//   node recherche/pdfs-sciencedirect.js E0002:S1570826826000132 ...  -> references/corpus/<id>.pdf
const { chromium } = require('playwright-core');
const fs = require('fs');
const path = require('path');

const CORPUS = path.join(__dirname, '..', 'references', 'corpus');
const attendre = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const navigateur = await chromium.connectOverCDP('http://127.0.0.1:9222');
  const page = await navigateur.contexts()[0].newPage();
  let corps = null;
  page.on('response', async (rep) => {
    try {
      if ((rep.headers()['content-type'] || '').includes('pdf') || /pdf/.test(rep.url())) {
        const octets = await rep.body();
        if (octets.subarray(0, 5).toString() === '%PDF-') corps = octets;
      }
    } catch (e) { /* redirection ou page fermée */ }
  });
  try {
    for (const arg of process.argv.slice(2)) {
      const [id, pii] = arg.split(':');
      corps = null;
      try {
        await page.goto(`https://www.sciencedirect.com/science/article/pii/${pii}/pdfft`, { waitUntil: 'load', timeout: 60000 });
      } catch (e) { /* le visualiseur PDF interrompt parfois le chargement */ }
      for (let i = 0; i < 45 && !corps; i++) await attendre(1000);
      if (corps) { fs.writeFileSync(path.join(CORPUS, `${id}.pdf`), corps); process.stderr.write(`${id} ok ${corps.length}\n`); }
      else process.stderr.write(`${id} échec (${page.url().slice(0, 80)})\n`);
      await attendre(18000);
    }
  } finally { await page.close(); await navigateur.close(); }
})();
