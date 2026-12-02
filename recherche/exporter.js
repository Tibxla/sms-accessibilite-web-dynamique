// Export des listes complètes de la chaîne V2 sur ACM Digital Library et IEEE Xplore, dans le
// Chrome de la UM880 (CDP 127.0.0.1:9222), sans compte. Prendre le verrou du Chrome avant.
// ACM : pages de 50 résultats, lues dans le DOM (DOI dans la case à cocher de chaque résultat).
// IEEE : l'API interne /rest/search qu'appelle le site, depuis une page d'IEEE (même origine).
// Seules les métadonnées de repérage sont gardées : DOI, titre, année, lieu, type.
//
//   node recherche/exporter.js   -> recherche/export-acm.json, recherche/export-ieee.json
//   RESUMES_SEULS=1 node recherche/exporter.js   -> seulement recherche/resumes-*.json (hors git)
const { chromium } = require('playwright-core');
const fs = require('fs');
const path = require('path');

const ICI = __dirname;
const attendre = (ms) => new Promise((r) => setTimeout(r, ms));

async function acm(page, q) {
  const notices = [];
  let total = Infinity;
  for (let n = 0; n * 50 < total; n++) {
    const url = new URL(q.url);
    url.searchParams.set('startPage', String(n));
    url.searchParams.set('pageSize', '50');
    await page.goto(url.toString(), { waitUntil: 'domcontentloaded', timeout: 60000 });
    await page.waitForSelector('.hitsLength', { timeout: 90000 });
    await attendre(1500);
    const lu = await page.evaluate(() => ({
      total: parseInt(document.querySelector('.hitsLength').textContent.replace(/[^0-9]/g, ''), 10),
      items: [...document.querySelectorAll('li.search__item')].map((li) => {
        const t = (s) => { const e = li.querySelector(s); return e ? e.textContent.trim().replace(/\s+/g, ' ') : ''; };
        const date = li.querySelector('.bookPubDate');
        const cb = li.querySelector('input.issue-Item__checkbox');
        return {
          doi: cb ? cb.getAttribute('name') : '',
          titre: t('.issue-item__title'),
          annee: ((date && (date.getAttribute('data-title') || date.textContent)) || '').match(/\d{4}/)?.[0] || '',
          lieu: t('.epub-section__title'),
          type: t('.issue-heading'),
          resume: t('.issue-item__abstract'),
        };
      }),
    }));
    total = lu.total;
    notices.push(...lu.items);
    process.stderr.write(`acm page ${n} : ${lu.items.length} (total ${total})\n`);
    if (lu.items.length === 0) break;
    await attendre(4000);
  }
  return { total, notices };
}

async function ieee(page, q) {
  await page.goto('https://ieeexplore.ieee.org/Xplore/home.jsp', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await attendre(4000);
  const notices = [];
  let total = Infinity;
  for (let n = 1; (n - 1) * 100 < total; n++) {
    const d = await page.evaluate(async ({ requete, n }) => {
      const r = await fetch('/rest/search', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ newsearch: true, queryText: requete, rowsPerPage: 100, pageNumber: n }),
      });
      return r.json();
    }, { requete: q.requete, n });
    total = d.totalRecords;
    const items = (d.records || []).map((r) => ({
      doi: r.doi || '',
      titre: (r.articleTitle || '').replace(/<[^>]+>/g, ''),
      annee: r.publicationYear || '',
      lieu: (r.displayPublicationTitle || r.publicationTitle || '').replace(/<[^>]+>/g, ''),
      type: r.contentType || '',
      ieee: r.articleNumber || '',
      resume: (r.abstract || '').replace(/<[^>]+>/g, ''),
    }));
    notices.push(...items);
    process.stderr.write(`ieee page ${n} : ${items.length} (total ${total})\n`);
    if (items.length === 0) break;
    await attendre(4000);
  }
  return { total, notices };
}

(async () => {
  const requetes = JSON.parse(fs.readFileSync(path.join(ICI, 'chaine-v2.json'), 'utf8'));
  const navigateur = await chromium.connectOverCDP('http://127.0.0.1:9222');
  const page = await navigateur.contexts()[0].newPage();
  try {
    for (const [base, f] of [['acm', acm], ['ieee', ieee]]) {
      const q = requetes.find((r) => r.id === 'V2' && r.base === base);
      const r = await f(page, q);
      // Les résumés vont dans un fichier à part, ignoré par git ; l'export versionné n'en a pas.
      const resumes = Object.fromEntries(r.notices.map((n) => [n.doi || n.titre, n.resume || '']));
      fs.writeFileSync(path.join(ICI, `resumes-${base}.json`), JSON.stringify(resumes, null, 1));
      if (process.env.RESUMES_SEULS) continue;  // ne pas réécrire la liste déjà exportée
      r.notices.forEach((n) => delete n.resume);
      fs.writeFileSync(path.join(ICI, `export-${base}.json`),
        JSON.stringify({ base, date: new Date().toISOString(), requete: q.requete, ...r }, null, 1));
    }
  } finally {
    await page.close();
    await navigateur.close();
  }
})();
