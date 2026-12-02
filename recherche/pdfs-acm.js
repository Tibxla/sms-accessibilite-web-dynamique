// PDF d'ACM Digital Library (en accès libre depuis janvier 2026), par le Chrome de la UM880 :
// le site refuse le serveur (Cloudflare). On ouvre la page de l'article, puis on récupère le PDF
// par fetch depuis la page (même origine). Sans compte ; prendre le verrou du Chrome avant.
//
//   node recherche/pdfs-acm.js   -> references/corpus/<id>.pdf pour les lignes « ACM » de tri/passe3-pdfs.tsv
const { chromium } = require('playwright-core');
const fs = require('fs');
const path = require('path');

const ICI = __dirname;
const CORPUS = path.join(ICI, '..', 'references', 'corpus');
const attendre = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const lignes = fs.readFileSync(path.join(ICI, 'tri', 'passe3-pdfs.tsv'), 'utf8').trim().split('\n');
  const tete = lignes[0].split('\t');
  // Liste « ID:DOI » en arguments (snowballing, 2026-11-16), sinon les lignes « ACM » du bilan.
  const args = process.argv.slice(2).map((a) => ({ id: a.split(':')[0], doi: a.split(':').slice(1).join(':') }));
  const acm = (args.length ? args : lignes.slice(1).map((l) => Object.fromEntries(l.split('\t').map((v, i) => [tete[i], v])))
    .filter((r) => r.statut.startsWith('ACM'))).filter((r) => !fs.existsSync(path.join(CORPUS, `${r.id}.pdf`)));
  const navigateur = await chromium.connectOverCDP('http://127.0.0.1:9222');
  const page = await navigateur.contexts()[0].newPage();
  try {
    let corps = null;
    page.on('response', async (rep) => {
      // ACM sert parfois le PDF sans en-tête de type : on regarde l'adresse et les premiers octets.
      try {
        if ((rep.headers()['content-type'] || '').includes('pdf') || rep.url().includes('/doi/pdf/')) {
          const octets = await rep.body();
          if (octets.subarray(0, 5).toString() === '%PDF-') corps = octets;
        }
      } catch (e) { /* page fermée ou redirection */ }
    });
    for (const r of acm) {
      corps = null;
      try {
        // Ouvrir l'adresse du PDF : un fetch depuis la page de l'article est refusé (403) après le
        // premier, l'ouverture directe passe (constaté le 2026-11-13).
        await page.goto(`https://dl.acm.org/doi/pdf/${r.doi}`, { waitUntil: 'load', timeout: 60000 });
      } catch (e) { /* le visualiseur PDF interrompt parfois le chargement */ }
      for (let i = 0; i < 10 && !corps; i++) await attendre(1000);
      if (corps && corps.subarray(0, 5).toString() === '%PDF-') {
        fs.writeFileSync(path.join(CORPUS, `${r.id}.pdf`), corps);
        process.stderr.write(`${r.id} ok ${corps.length}\n`);
      } else {
        process.stderr.write(`${r.id} échec\n`);
      }
      await attendre(8000);
    }
  } finally {
    await page.close();
    await navigateur.close();
  }
})();
