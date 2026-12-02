// Export des listes complètes des branches C1, C2, C3 et C5 de la chaîne V3 (complément de la V2,
// décision du 2026-11-24 : C4 écartée) sur ACM Digital Library et IEEE Xplore, dans le Chrome de la
// UM880 (CDP 127.0.0.1:9222), sans compte. Copie de exporter.js, qui reste celui de la V2.
// Prendre le verrou du Chrome avant :
//   ~/projects/10k/outils/chrome-verrou.sh executer memoire-v3 15 -- node recherche/exporter-v3.js [acm|ieee]
// ACM : pages de 50 résultats, lues dans le DOM (DOI dans la case à cocher de chaque résultat).
// IEEE : l'API interne /rest/search qu'appelle le site, depuis une page d'IEEE (même origine).
// Requêtes : entrées V3-C1, V3-C2, V3-C3, V3-C5 de chaine-v3.json.
// Sorties neuves : export-<base>-v3.json (métadonnées de repérage, branche de chaque notice) et
// resumes-<base>-v3.json (résumés, ignoré par git comme resumes-*.json).
// Un défi Cloudflare ou un captcha arrête le script : aucun contournement.
const { chromium } = require('playwright-core');
const fs = require('fs');
const path = require('path');

const ICI = __dirname;
const BRANCHES = ['V3-C1', 'V3-C2', 'V3-C3', 'V3-C5'];
const attendre = (ms) => new Promise((r) => setTimeout(r, ms));
const DEFI = /Just a moment|Verify you are human|Checking your browser|Un instant|captcha|Access Denied|Request unsuccessful/i;

class Bloque extends Error {}

async function verifierDefi(page, quoi) {
  for (let i = 0; i < 20; i++) {
    let texte = '';
    try { texte = await page.evaluate(() => (document.title || '') + ' ' + (document.body ? document.body.innerText.slice(0, 3000) : '')); } catch (e) { await attendre(1500); continue; }
    if (!DEFI.test(texte)) return;
    await attendre(1500);
  }
  throw new Bloque(`${quoi} : défi anti-robot ou captcha toujours affiché après 30 s, arrêt sans nouvel essai`);
}

async function acm(page, q) {
  const notices = [];
  let total = Infinity;
  for (let n = 0; n * 50 < total; n++) {
    const url = new URL(q.url);
    url.searchParams.set('startPage', String(n));
    url.searchParams.set('pageSize', '50');
    await page.goto(url.toString(), { waitUntil: 'domcontentloaded', timeout: 60000 });
    await verifierDefi(page, `acm ${q.id} page ${n}`);
    const ok = await page.waitForSelector('.hitsLength', { timeout: 90000 }).then(() => true).catch(() => false);
    if (!ok) {
      const texte = await page.evaluate(() => document.body ? document.body.innerText : '').catch(() => '');
      if (/did not return any results|returned no results/i.test(texte)) return { total: 0, notices };
      await verifierDefi(page, `acm ${q.id} page ${n}`);
      throw new Error(`acm ${q.id} page ${n} : nombre de résultats illisible`);
    }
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
    process.stderr.write(`acm ${q.id} page ${n} : ${lu.items.length} (total ${total})\n`);
    if (lu.items.length === 0) break;
    await attendre(4000);
  }
  return { total, notices };
}

let ieeeOuvert = false;
async function ieee(page, q) {
  if (!ieeeOuvert) {
    await page.goto('https://ieeexplore.ieee.org/Xplore/home.jsp', { waitUntil: 'domcontentloaded', timeout: 60000 });
    await attendre(4000);
    await verifierDefi(page, 'ieee accueil');
    ieeeOuvert = true;
  }
  const notices = [];
  let total = Infinity;
  for (let n = 1; (n - 1) * 100 < total; n++) {
    const d = await page.evaluate(async ({ requete, n }) => {
      const r = await fetch('/rest/search', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ newsearch: true, queryText: requete, rowsPerPage: 100, pageNumber: n }),
      });
      const texte = await r.text();
      try { return { ok: true, json: JSON.parse(texte) }; } catch (e) { return { ok: false, statut: r.status, debut: texte.slice(0, 300) }; }
    }, { requete: q.requete, n });
    if (!d.ok) throw new Bloque(`ieee ${q.id} page ${n} : réponse non JSON (HTTP ${d.statut}) : ${d.debut.replace(/\s+/g, ' ')}`);
    total = d.json.totalRecords || 0;
    const items = (d.json.records || []).map((r) => ({
      doi: r.doi || '',
      titre: (r.articleTitle || '').replace(/<[^>]+>/g, ''),
      annee: r.publicationYear || '',
      lieu: (r.displayPublicationTitle || r.publicationTitle || '').replace(/<[^>]+>/g, ''),
      type: r.contentType || '',
      ieee: r.articleNumber || '',
      resume: (r.abstract || '').replace(/<[^>]+>/g, ''),
    }));
    notices.push(...items);
    process.stderr.write(`ieee ${q.id} page ${n} : ${items.length} (total ${total})\n`);
    if (items.length === 0) break;
    await attendre(4000);
  }
  return { total, notices };
}

(async () => {
  const requetes = JSON.parse(fs.readFileSync(path.join(ICI, 'chaine-v3.json'), 'utf8'));
  const bases = process.argv[2] ? [process.argv[2]] : ['acm', 'ieee'];
  const navigateur = await chromium.connectOverCDP('http://127.0.0.1:9222');
  const page = await navigateur.contexts()[0].newPage();
  let code = 0;
  try {
    for (const base of bases) {
      const f = base === 'acm' ? acm : ieee;
      const sortie = { base, date: new Date().toISOString(), branches: {}, notices: [] };
      const resumes = {};
      for (const id of BRANCHES) {
        const q = requetes.find((r) => r.id === id && r.base === base);
        const r = await f(page, q);
        sortie.branches[id] = { requete: q.requete, url: q.url, total: r.total, exportees: r.notices.length, date: new Date().toISOString() };
        for (const n of r.notices) {
          resumes[n.doi || n.titre] = n.resume || '';
          const { resume, ...m } = n;
          sortie.notices.push({ ...m, branche: id.replace('V3-', '') });
        }
        // Écrit après chaque branche : un arrêt garde ce qui est acquis.
        fs.writeFileSync(path.join(ICI, `export-${base}-v3.json`), JSON.stringify(sortie, null, 1));
        fs.writeFileSync(path.join(ICI, `resumes-${base}-v3.json`), JSON.stringify(resumes, null, 1));
        await attendre(3000);
      }
      process.stderr.write(`${base} : ${Object.entries(sortie.branches).map(([k, v]) => `${k} ${v.total}/${v.exportees}`).join(', ')}\n`);
    }
  } catch (e) {
    process.stderr.write(`ARRÊT : ${e.message}\n`);
    code = e instanceof Bloque ? 3 : 1;
  } finally {
    await page.close().catch(() => {});
    await navigateur.close().catch(() => {});
  }
  process.exit(code);
})();
