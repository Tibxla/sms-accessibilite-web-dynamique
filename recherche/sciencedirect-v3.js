// ScienceDirect, chaîne V3 : branches C1, C2, C3 et C5 (C4 écartée, décision du 2026-11-24).
// Copie de `sciencedirect.js` (V2, laissé tel quel) qui lit ses 56 sous-requêtes dans
// `sciencedirect-v3-requetes.json` au lieu de les engendrer. Même recherche avancée publique, champ
// `tak` (titre, résumé, mots-clés), 8 connecteurs booléens au plus par champ, union sur le PII.
// Sans compte, dans le Chrome de la UM880 (CDP 127.0.0.1:9222), verrou du Chrome pris avant :
//
//   cd memoire
//   ~/projects/10k/outils/chrome-verrou.sh executer memoire-sd 20 -- node recherche/sciencedirect-v3.js
//   ~/projects/10k/outils/chrome-verrou.sh executer memoire-sd 20 -- node recherche/sciencedirect-v3.js --resumes PII...
//
// Différences avec la V2 :
// - les métadonnées viennent de la réponse JSON `/search/api` que la page de résultats appelle
//   (DOI, titre, revue, date, type d'article), avec repli sur la liste affichée ;
// - les PII de chaque sous-requête sont gardés, pour compter par branche ;
// - `sciencedirect-v3-resultats.json` est réécrit après chaque sous-requête, et une relance saute
//   les sous-requêtes déjà faites ;
// - au premier défi anti-robot (Cloudflare, captcha), arrêt immédiat, consigné dans le fichier :
//   une page bloquée ne compte jamais pour zéro.
// `--resumes PII...` lit le résumé sur la page de chaque article (sélecteurs de
// `resumes-sciencedirect.js`) et l'écrit dans `resumes-sciencedirect-v3.json` (hors git).
const { chromium } = require('playwright-core');
const fs = require('fs');
const path = require('path');

// SEULEMENT=C1k-2,C5-1 : ne lancer que ces sous-requêtes (essai).
const REQUETES = JSON.parse(fs.readFileSync(path.join(__dirname, 'sciencedirect-v3-requetes.json'), 'utf8')).requetes
  .filter((r) => !process.env.SEULEMENT || process.env.SEULEMENT.split(',').includes(r.id));
const SORTIE = path.join(__dirname, 'sciencedirect-v3-resultats.json');
const RESUMES = path.join(__dirname, 'resumes-sciencedirect-v3.json');
const PAUSE = 18000;
const DEFI = /just a moment|un instant|are you a robot|captcha|attention required|verify you are human|vérifiez que vous êtes humain/i;

const attendre = (ms) => new Promise((r) => setTimeout(r, ms));
const propre = (t) => String(t || '').replace(/\s+/g, ' ').trim();

class Defi extends Error {}

async function verifierDefi(page, ou) {
  const titre = await page.title().catch(() => '');
  if (DEFI.test(titre)) throw new Defi(`défi anti-robot (${ou}) : « ${titre} »`);
}

async function resultats(page) {
  const etat = fs.existsSync(SORTIE)
    ? JSON.parse(fs.readFileSync(SORTIE, 'utf8'))
    : { base: 'sciencedirect', champ: 'tak', requetes: 'sciencedirect-v3-requetes.json', debut: new Date().toISOString(), parRequete: {}, articles: {} };
  delete etat.arret;
  const ecrire = () => {
    etat.union = Object.keys(etat.articles).length;
    fs.writeFileSync(SORTIE, JSON.stringify(etat, null, 1));
  };
  try {
    for (const r of REQUETES) {
      if (etat.parRequete[r.id] && !etat.parRequete[r.id].incomplet) continue;
      let total = null;
      let source = null;
      const pii = [];
      for (let offset = 0; total === null || offset < total; offset += 100) {
        const url = 'https://www.sciencedirect.com/search?' + new URLSearchParams({ tak: r.requete, show: '100', offset: String(offset) });
        const reponse = page.waitForResponse((x) => /\/search\/api\?/.test(x.url()), { timeout: 45000 }).catch(() => null);
        await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
        const rep = await reponse;
        await verifierDefi(page, `${r.id}, offset ${offset}`);
        let lu = null;
        if (rep) {
          try {
            const j = await rep.json();
            lu = {
              source: 'api',
              total: j.resultsFound || 0,
              items: (j.searchResults || []).map((x) => ({
                pii: x.pii, titre: propre(x.title), doi: x.doi || '', annee: (x.sortDate || x.availableOnlineDate || '').slice(0, 4),
                date: x.publicationDateDisplay || '', lieu: propre(x.sourceTitle), type: x.articleTypeDisplayName || x.articleType || '',
                auteurs: (x.authors || []).map((a) => a.name),
              })),
            };
          } catch (e) { lu = null; }
        }
        // Repli : la liste affichée (DOI dans l'attribut data-doi, sans année sûre).
        for (let i = 0; i < 20 && !lu; i++) {
          await attendre(1500);
          await verifierDefi(page, `${r.id}, offset ${offset}`);
          lu = await page.evaluate(() => {
            const t = document.body ? document.body.innerText : '';
            const m = t.match(/([\d,]+)\s+results?\b/i);
            if (!m && !/no results/i.test(t)) return null;
            const items = [...document.querySelectorAll('li.ResultItem')].map((li) => {
              const a = li.querySelector('a.result-list-title-link');
              const champs = [...li.querySelectorAll('.srctitle-date-fields > span')].map((s) => s.textContent.trim());
              return {
                pii: ((a && a.getAttribute('href')) || '').split('/pii/')[1] || '', titre: a ? a.textContent.trim().replace(/\s+/g, ' ') : '',
                doi: li.getAttribute('data-doi') || '', date: champs[1] || '', annee: ((champs[1] || '').match(/\b(19|20)\d\d\b/) || [''])[0],
                lieu: champs[0] || '', type: (li.querySelector('.article-type') || {}).textContent || '', auteurs: [],
              };
            });
            return { source: 'dom', total: m ? parseInt(m[1].replace(/,/g, ''), 10) : 0, items };
          });
        }
        if (!lu) throw new Error(`${r.id} : page illisible (offset ${offset})`);
        total = lu.total;
        source = lu.source;
        for (const it of lu.items) {
          pii.push(it.pii);
          const a = etat.articles[it.pii] || { ...it, requetes: [], branches: [] };
          if (!a.requetes.includes(r.id)) a.requetes.push(r.id);
          if (!a.branches.includes(r.branche)) a.branches.push(r.branche);
          etat.articles[it.pii] = a;
        }
        if (lu.items.length === 0) break;
        if (offset + 100 < total) await attendre(PAUSE);
      }
      etat.parRequete[r.id] = {
        branche: r.branche, requete: r.requete, total, recuperes: pii.length, source, pii,
        incomplet: pii.length !== total ? true : undefined, date: new Date().toISOString(),
      };
      ecrire();
      process.stderr.write(`${r.id} ${total} (${pii.length} récupérés)\n`);
      await attendre(PAUSE);
    }
    etat.fin = new Date().toISOString();
  } catch (e) {
    etat.arret = { date: new Date().toISOString(), motif: e.message };
    process.stderr.write(`arrêt : ${e.message}\n`);
  } finally {
    ecrire();
  }
}

async function resumes(page, liste) {
  const deja = fs.existsSync(RESUMES) ? JSON.parse(fs.readFileSync(RESUMES, 'utf8')) : {};
  try {
    for (const pii of liste) {
      if (deja[pii] && deja[pii].resume) continue;
      const url = `https://www.sciencedirect.com/science/article/pii/${pii}`;
      let r = { resume: '', doi: '', annee: '', lieu: '' };
      await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
      for (let i = 0; i < 12 && !r.resume; i++) {
        await attendre(2000);
        await verifierDefi(page, pii);
        r = await page.evaluate(() => {
          const meta = (n) => (document.querySelector(`meta[name="${n}"]`) || {}).content || '';
          const blocs = [...new Set(document.querySelectorAll('div.abstract.author, #abstracts .abstract, div.Abstracts .abstract'))]
            .filter((b) => !/highlights|graphical/i.test(b.querySelector('h2,h3')?.textContent || ''));
          const t = [...new Set(blocs.map((b) => [...b.querySelectorAll('p, div.u-margin-s-bottom')].map((p) => p.textContent.trim()).filter(Boolean).join(' ') || b.textContent.trim()))].join(' ');
          return { resume: t.replace(/\s+/g, ' ').replace(/^Abstract:?\s*/i, ''), doi: meta('citation_doi'),
                   annee: (meta('citation_publication_date') || meta('citation_date')).slice(0, 4),
                   lieu: meta('citation_journal_title') || meta('citation_book_title') || meta('citation_inbook_title') };
        });
      }
      deja[pii] = { url, date: new Date().toISOString(), ...r };
      fs.writeFileSync(RESUMES, JSON.stringify(deja, null, 1));
      process.stderr.write(`${pii} résumé ${r.resume.length} car.\n`);
      await attendre(PAUSE);
    }
  } catch (e) {
    process.stderr.write(`arrêt : ${e.message}\n`);
  }
}

(async () => {
  const navigateur = await chromium.connectOverCDP('http://127.0.0.1:9222');
  const page = await navigateur.contexts()[0].newPage();
  try {
    if (process.argv[2] === '--resumes') await resumes(page, process.argv.slice(3));
    else await resultats(page);
  } finally {
    await page.close();
    await navigateur.close();
  }
})();
