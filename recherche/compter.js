// Lit le nombre de résultats qu'affichent ACM Digital Library et IEEE Xplore pour une liste de
// requêtes, dans le Chrome de la UM880 (CDP 127.0.0.1:9222), sans connexion à un compte.
// Les deux sites refusent les requêtes du serveur (Cloudflare) : on passe par le navigateur.
//
//   node recherche/compter.js requetes.json > resultats.json
//
// requetes.json : [{"id": "...", "base": "acm"|"ieee", "url": "https://..."}]
// Le verrou du Chrome (~/projects/10k/outils/chrome-verrou.sh) doit être pris avant.
const { chromium } = require('playwright-core');
const fs = require('fs');

const attendre = (ms) => new Promise((r) => setTimeout(r, ms));

async function lire(page, base) {
  for (let i = 0; i < 20; i++) {
    await attendre(1500);
    // La page peut encore naviguer (redirection, Cloudflare) : on réessaie au tour suivant.
    let texte = '';
    try { texte = await page.evaluate(() => document.body ? document.body.innerText : ''); } catch (e) { continue; }
    if (/Just a moment|Verify you are human|Checking your browser/i.test(texte)) continue;
    if (base === 'acm') {
      const n = await page.evaluate(() => {
        const e = document.querySelector('.hitsLength');
        return e ? e.textContent : null;
      }).catch(() => null);
      if (n !== null) return { brut: n.trim(), n: parseInt(n.replace(/[^0-9]/g, ''), 10) };
      if (/Your search did not return any results|returned no results|0 Results/i.test(texte)) return { brut: '0', n: 0 };
    } else {
      const m = texte.match(/Showing\s+[\d,]+\s*-\s*[\d,]+\s+of\s+([\d,]+)\s+results?/i)
        || texte.match(/([\d,]+)\s+results?\s+for/i);
      if (m) return { brut: m[0], n: parseInt(m[1].replace(/,/g, ''), 10) };
      if (/No results found|did not return any results/i.test(texte)) return { brut: '0', n: 0 };
    }
  }
  return { brut: 'illisible', n: null };
}

(async () => {
  const requetes = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const navigateur = await chromium.connectOverCDP('http://127.0.0.1:9222');
  const page = await navigateur.contexts()[0].newPage();
  const sortie = [];
  try {
    for (const q of requetes) {
      await page.goto(q.url, { waitUntil: 'domcontentloaded', timeout: 60000 }).catch((e) => process.stderr.write(`${q.id} goto ${e.message}\n`));
      const r = await lire(page, q.base);
      const titres = await page.evaluate((base) => {
        const sel = base === 'acm' ? '.issue-item__title' : 'xpl-results-item h3, .result-item-title';
        return [...new Set([...document.querySelectorAll(sel)].map((e) => e.textContent.trim().replace(/\s+/g, ' ')))].slice(0, 50);
      }, q.base).catch(() => []);
      sortie.push({ ...q, ...r, titres, date: new Date().toISOString() });
      process.stderr.write(`${q.id} ${q.base} ${r.n}\n`);
      await attendre(2500);
    }
  } finally {
    await page.close();
    await navigateur.close();
  }
  process.stdout.write(JSON.stringify(sortie, null, 1));
})();
