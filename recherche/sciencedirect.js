// ScienceDirect : la recherche avancée limite à 8 les connecteurs booléens d'un champ. La
// chaîne est donc découpée en sous-requêtes (titre, résumé, mots-clés : champ « tak »), et
// l'union se fait sur l'identifiant PII des articles. Recherche publique, sans compte, dans le
// Chrome de la UM880 (CDP 127.0.0.1:9222) ; prendre le verrou du Chrome avant.
//
//   node recherche/sciencedirect.js --lister                          # les sous-requêtes et leurs connecteurs
//   node recherche/sciencedirect.js > recherche/sciencedirect-v2-resultats.json
const { chromium } = require('playwright-core');

// Version du 2026-11-16 (audit A3) : les sous-requêtes sont engendrées à partir des blocs de la
// chaîne V2 (requetes.py), et non plus écrites à la main. ScienceDirect racinise et replie pluriels
// et flexions (« stemming », « plural forms, grammatical inflections such as -ing », page d'aide
// Elsevier « How does ScienceDirect transform my search inputs? », mise à jour du 2026-03-02) : on
// garde un représentant par racine (detect pour detecting et detection, simulation pour
// simulating, "screen reader" pour son pluriel, web pour toutes les expressions qui contiennent le
// mot web). crawler et crawl restent deux termes (racines distinctes). Une expression du bloc ACC
// qui contient déjà le bloc USR (« keyboard users », « keyboard navigation ») forme sa propre
// sous-requête, sans le bloc USR. Au plus 8 connecteurs booléens par champ.
const WEB = ['web', 'website'];
const ACC = ['accessibility', 'a11y', 'WCAG'];
const ACC_CLAVIER = ['"keyboard users"', '"keyboard navigation"'];
const USR = ['keyboard', '"screen reader"', '"assistive technology"'];
const AUT = ['detect', '"automated testing"', 'crawler', 'crawl', 'exploration', '"model-based"', 'simulation'];
const DEF = ['"accessibility issues"', '"accessibility failures"', '"accessibility barriers"', '"accessibility testing"',
  '"accessibility evaluation"', '"accessibility problems"', '"accessibility violations"'];
const DYN = ['crawler', 'crawl', 'exploration', '"dynamic analysis"', '"dynamic content"', '"dynamic web"', 'runtime',
  '"single page"', '"website states"', '"application states"', '"UI states"', '"user interaction"', 'agent',
  '"model-based"', '"navigation model"'];
const morceaux = (t, n) => Array.from({ length: Math.ceil(t.length / n) }, (_, i) => t.slice(i * n, i * n + n));
const ou = (t) => (t.length > 1 ? `(${t.join(' OR ')})` : t[0]);
const connecteurs = (blocs) => blocs.length - 1 + blocs.reduce((s, b) => s + b.length - 1, 0);
const SOUS_REQUETES = {};
let n = 0;
const ajouter = (prefixe, blocs) => {
  if (connecteurs(blocs) > 8) throw new Error(`${prefixe} : plus de 8 connecteurs`);
  SOUS_REQUETES[`${prefixe}${++n}`] = blocs.map(ou).join(' AND ');
};
for (const a of AUT) ajouter('S1-', [ACC, USR, [a], WEB]);
for (const a of morceaux(AUT, 4)) ajouter('S1k-', [ACC_CLAVIER, a, WEB]);
for (const d of morceaux(DEF, 4)) for (const y of morceaux(DYN, 3)) ajouter('S2-', [d, y, WEB]);
// Complément du 2026-11-16 : le repli des flexions n'est que partiel en recherche avancée (constaté :
// `detect` ne ramène pas l'article que `detection` ramenait, E0002). On interroge aussi les formes de
// V2 que la version réduite comptait sur le moteur pour retrouver.
const AUT_VAR = ['detecting', 'detection', '"automatically detect"', 'crawling', 'simulating'];
const USR_VAR = ['"screen readers"', '"assistive technologies"'];
const DYN_VAR = ['crawling', 'agents', '"user interactions"', '"single-page"'];
for (const a of AUT_VAR) ajouter('S1v-', [ACC, USR, [a], WEB]);
for (const a of morceaux([...AUT, ...AUT_VAR], 2)) ajouter('S1u-', [ACC, USR_VAR, a, WEB]);
for (const a of morceaux(AUT_VAR, 4)) ajouter('S1kv-', [ACC_CLAVIER, a, WEB]);
for (const d of morceaux(DEF, 4)) ajouter('S2v-', [d, DYN_VAR.slice(0, 3), WEB]);
for (const d of morceaux(DEF, 4)) ajouter('S2w-', [d, DYN_VAR.slice(3), WEB]);
if (process.env.SEULEMENT) for (const k of Object.keys(SOUS_REQUETES)) if (!process.env.SEULEMENT.split(',').some((p) => k.startsWith(p))) delete SOUS_REQUETES[k];
if (require.main === module && process.argv[2] === '--lister') {
  for (const [k, q] of Object.entries(SOUS_REQUETES)) console.log(k, connecteurs(q.split(' AND ').map((b) => b.replace(/[()]/g, '').split(' OR '))), q);
  process.exit(0);
}

const attendre = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const navigateur = await chromium.connectOverCDP('http://127.0.0.1:9222');
  const page = await navigateur.contexts()[0].newPage();
  const parRequete = {};
  const articles = {};
  try {
    for (const [id, q] of Object.entries(SOUS_REQUETES)) {
      let total = null;
      const vus = [];
      for (let offset = 0; total === null || offset < total; offset += 100) {
        const url = 'https://www.sciencedirect.com/search?' + new URLSearchParams({ tak: q, show: '100', offset: String(offset) });
        await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
        let lu = null;
        for (let i = 0; i < 20 && !lu; i++) {
          await attendre(1500);
          lu = await page.evaluate(() => {
            const t = document.body ? document.body.innerText : '';
            const m = t.match(/([\d,]+)\s+results?\b/i);
            if (!m && !/no results/i.test(t)) return null;
            const items = [...document.querySelectorAll('a.result-list-title-link')].map((a) => ({
              pii: (a.getAttribute('href') || '').split('/pii/')[1] || a.getAttribute('href'),
              titre: a.textContent.trim().replace(/\s+/g, ' '),
            }));
            return { total: m ? parseInt(m[1].replace(/,/g, ''), 10) : 0, items };
          });
        }
        if (!lu) throw new Error(`${id} : page illisible (offset ${offset})`);
        total = lu.total;
        for (const it of lu.items) { vus.push(it.pii); articles[it.pii] = it.titre; }
        if (lu.items.length === 0) break;
        await attendre(18000);
      }
      parRequete[id] = { requete: q, total, recuperes: vus.length, date: new Date().toISOString() };
      process.stderr.write(`${id} ${total} (${vus.length} récupérés)\n`);
      await attendre(18000);
    }
  } catch (e) {
    process.stderr.write(`arrêt : ${e.message}\n`);
  } finally {
    // Résultats partiels écrits même après un blocage du site.
    process.stdout.write(JSON.stringify({ parRequete, union: Object.keys(articles).length, articles }, null, 1));
    await page.close();
    await navigateur.close();
  }
})();
