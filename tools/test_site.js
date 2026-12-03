// Tests automatiques du site ADA (Playwright).
// 1. Servir le site :   python3 -m http.server 8765
// 2. Lancer :           node tools/test_site.js [url-de-base]
const fs = require('fs');
const path = require('path');
let playwright;
try { playwright = require('playwright'); } catch (e) { playwright = require('/opt/node22/lib/node_modules/playwright'); }

const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
const ROOT = path.resolve(__dirname, '..');
const results = [];
function check(name, ok, detail) { results.push({ name, ok: !!ok, detail: detail || '' }); console.log(`${ok ? '✔' : '✘'} ${name}${detail ? ' — ' + detail : ''}`); }
// Ressources externes chargées à la demande (CDN) : leur échec réseau n'est pas une erreur du site.
const IGNORED = /ERR_TUNNEL_CONNECTION_FAILED|ERR_NAME_NOT_RESOLVED|ERR_INTERNET_DISCONNECTED|cdnjs|jsdelivr/;

function pages() {
  const out = [];
  (function walk(d) {
    for (const f of fs.readdirSync(d)) {
      if (['tools', 'wp-content', '.git', 'node_modules'].includes(f)) continue;
      const p = path.join(d, f);
      if (fs.statSync(p).isDirectory()) walk(p);
      else if (f === 'index.html') out.push(path.relative(ROOT, path.dirname(p)));
    }
  })(ROOT);
  return out.map(p => (p ? p + '/' : ''));
}

function linkCheck(list) {
  let broken = [];
  for (const p of list) {
    const file = path.join(ROOT, p, 'index.html');
    const html = fs.readFileSync(file, 'utf8');
    for (const m of html.matchAll(/(?:href|src)="([^"#?]+)[^"]*"/g)) {
      const u = m[1];
      if (/^(https?:|mailto:|data:|tel:|javascript:)/.test(u)) continue;
      let t = path.normalize(path.join(path.dirname(file), u));
      if (u.endsWith('/') || (fs.existsSync(t) && fs.statSync(t).isDirectory())) t = path.join(t, 'index.html');
      if (!fs.existsSync(t)) broken.push(p + ' → ' + u);
    }
  }
  return [...new Set(broken)];
}

(async () => {
  const list = pages();
  const broken = linkCheck(list);
  check(`Liens internes (${list.length} pages)`, !broken.length, broken.slice(0, 5).join(' | '));

  const browser = await playwright.chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, acceptDownloads: true });
  const page = await ctx.newPage();
  let errs = [];
  page.on('pageerror', e => errs.push(e.message));
  page.on('console', m => { if (m.type() === 'error' && !IGNORED.test(m.text())) errs.push(m.text()); });

  // Erreurs JavaScript et débordement mobile sur toutes les pages
  const mobile = await browser.newPage({ viewport: { width: 390, height: 844 } });
  const jsErr = [], overflow = [];
  const REDIRECTS = ['archiva360/connexion/', 'archiva360/espace/'];  // renvoient aussitôt vers le produit
  for (const p of list) {
    if (REDIRECTS.includes(p)) continue;
    errs = [];
    await page.goto(BASE + p, { waitUntil: 'load' });
    if (errs.length) jsErr.push(p + ': ' + errs[0]);
    await mobile.goto(BASE + p, { waitUntil: 'load' });
    const w = await mobile.evaluate(() => document.documentElement.scrollWidth);
    if (w > 392) overflow.push(p + ' (' + w + 'px)');
  }
  check('Aucune erreur JavaScript', !jsErr.length, jsErr.slice(0, 3).join(' | '));
  check('Aucun débordement horizontal à 390 px', !overflow.length, overflow.slice(0, 3).join(' | '));
  await mobile.close();

  // Formulaire de contact
  await page.goto(BASE + 'contact/?sujet=demo&diagnostic=64');
  check('Contact : objet prérempli depuis l’URL', (await page.inputValue('#cf7-subject')) === 'demo');
  check('Contact : message prérempli depuis le Health Check', (await page.inputValue('#cf7-message')).includes('64/100'));
  await page.click('.wpcf7-submit');
  check('Contact : validation des champs obligatoires', (await page.locator('.wpcf7-not-valid-tip').count()) >= 3);

  // Document Health Check
  await page.goto(BASE + 'ressources/document-health-check/');
  for (let i = 1; i <= 20; i++) await page.check(`input[name=q${i}][value="${i % 2 ? '1' : '0.5'}"]`);
  check('Health Check : score calculé', (await page.textContent('#hc-score')) === '75', 'score ' + (await page.textContent('#hc-score')));

  // Recherche, glossaire, empreinte
  await page.goto(BASE + 'recherche/?s=numérisation');
  check('Recherche interne', /\d+ résultat/.test(await page.textContent('#search-title')));
  await page.goto(BASE + 'ressources/glossaire/');
  await page.fill('#glossary-filter', 'ocr');
  check('Glossaire : filtre', (await page.locator('.glossary-term:not(.is-hidden)').count()) >= 1);
  await page.goto(BASE + 'archiva360/modules/');
  await page.fill('#hash-input', 'modifié');
  check('Démonstration d’empreinte : altération détectée', (await page.textContent('.hash-status span')).startsWith('Altéré'));

  // Livres blancs
  const wpPdf = await ctx.request.get(BASE + 'wp-content/uploads/2026/10/archiver-en-cote-divoire.pdf');
  check('Livres blancs : PDF téléchargeable', wpPdf.ok() && (await wpPdf.body()).slice(0, 4).toString() === '%PDF');

  // ARCHIVA Academy : parcours complets (niveau 1 et Parcours dirigeant)
  await page.goto(BASE + 'academy/');
  await page.fill('#learner-name', 'Test Apprenant');
  await page.click('#learner-form button');
  async function runCourse(slug, label) {
    await page.goto(BASE + `academy/${slug}/#m1`);
    const data = JSON.parse(await page.textContent('#course-data'));
    for (let m = 0; m < data.modules.length; m++) {
      await page.goto(BASE + `academy/${slug}/#m${m + 1}-quiz`);
      const f = `[data-quiz-form="${m}"]`;
      if (await page.locator(`${f}.is-graded`).count()) await page.click(`${f} button[type=submit]`);
      const qs = data.modules[m].quiz;
      for (let i = 0; i < qs.length; i++) for (const a of qs[i].a) await page.check(`${f} input[name="${slug}-q${m}-${i}"][value="${a}"]`);
      await page.click(`${f} button[type=submit]`);
    }
    await page.goto(BASE + `academy/${slug}/#examen`);
    check(`${label} : examen déverrouillé après les quiz`, await page.isHidden('#exam-locked'));
    await page.click('#exam-start');
    const pool = [].concat(...data.modules.map(m => m.quiz), data.examExtra);
    const legends = await page.$$eval('#exam-form .quiz-q legend', ls => ls.map(l => l.childNodes[1].textContent));
    check(`${label} : ${data.examSize} questions d’examen`, legends.length === data.examSize, String(legends.length));
    for (let i = 0; i < legends.length; i++) for (const a of pool.find(q => q.q === legends[i]).a) await page.check(`#exam-form input[name="${slug}-exam-${i}"][value="${a}"]`);
    await page.click('#exam-form button[type=submit]');
    await page.waitForSelector('#exam-result:not([hidden])');
    check(`${label} : examen réussi`, (await page.textContent('#exam-result')).includes('Félicitations'));
    await page.click('#exam-result a');
    await page.waitForSelector('.certificate__code');
    const code = await page.textContent('.certificate__code');
    const exam = await page.evaluate(s => JSON.parse(localStorage.getItem('ada_academy_v1')).levels[s].exam, slug);
    check(`${label} : certificat généré`, /^[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}$/.test(code) && (await page.textContent('.certificate__level')).includes(data.label), code);
    await page.goto(BASE + 'academy/verifier/');
    await page.fill('#v-name', 'test apprenant'); await page.selectOption('#v-level', slug); await page.fill('#v-date', exam.date); await page.fill('#v-score', String(exam.score)); await page.fill('#v-code', code);
    await page.click('#verify-form button');
    await page.waitForSelector('#verify-result .notice');
    check(`${label} : certificat vérifié`, (await page.textContent('#verify-result')).includes('authentique'));
    await page.fill('#v-score', String(exam.score - 1)); await page.click('#verify-form button'); await page.waitForTimeout(200);
    check(`${label} : certificat falsifié rejeté`, (await page.textContent('#verify-result')).includes('ne correspond pas'));
  }
  await runCourse('niveau-1', 'Academy niveau 1');
  await runCourse('parcours-dirigeant', 'Parcours dirigeant');
  await page.goto(BASE + 'academy/');
  check('Parcours dirigeant : statut « Certifié » au catalogue', (await page.textContent('[data-level="parcours-dirigeant"] [data-status]')) === 'Certifié');

  // Démo ARCHIVA360
  const D = BASE + 'archiva360/demo-interactive/';
  await page.goto(D + '#dashboard');
  await page.waitForSelector('.kpi', { timeout: 15000 });
  check('Démo : espace d’exemple créé', Number(await page.textContent('.kpi b')) >= 13);
  await page.fill('#top-q', 'Factures supérieures à 5 millions FCFA'); await page.press('#top-q', 'Enter');
  check('Démo : recherche en langage naturel', (await page.textContent('#view .box h2')).startsWith('3 résultat'));
  await page.click('[data-go="documents"]');
  await page.setInputFiles('#file-input', { name: 'Facture_TEST.txt', mimeType: 'text/plain', buffer: Buffer.from('SOCIETE TEST SA\nFACTURE N° FAC-9001\nDate : 15/09/2026\nTotal TTC : 2 500 000 FCFA') });
  await page.waitForSelector('.drawer');
  check('Démo : métadonnées proposées à l’import', (await page.locator('.field.proposed').count()) >= 4);
  await page.click('#meta-form button'); await page.waitForTimeout(200);
  await page.click('[data-act="archive"]'); await page.waitForTimeout(500);
  check('Démo : versement au SAE', (await page.textContent('.drawer .sub')).includes('Archivé'));
  await page.click('[data-tab="versions"]'); await page.click('[data-act="tamper"]'); await page.waitForTimeout(300);
  await page.click('[data-act="verify"]'); await page.waitForTimeout(500);
  check('Démo : altération détectée par l’empreinte', (await page.textContent('#verify-out')).includes('altéré'));
  await page.keyboard.press('Escape');
  await page.click('[data-go="retention"]'); await page.selectOption('#horizon', 'past');
  const holdBtn = await page.$('[data-act="eliminate"][disabled]');
  check('Démo : élimination bloquée par le gel juridique', !!holdBtn);
  const free = await page.$('[data-act="eliminate"]:not([disabled])');
  await free.click(); await page.click('[data-act="eliminate-confirm"]'); await page.waitForTimeout(500);
  check('Démo : élimination avec certificat', (await page.textContent('#view')).includes('CERT-ELIM-'));
  await page.selectOption('#who', 'u2'); await page.click('[data-go="documents"]');
  check('Démo : documents confidentiels masqués pour un employé', (await page.textContent('#view')).includes('ne sont pas visibles'));
  await page.selectOption('#who', 'u1');
  await page.click('[data-go="backup"]');
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('[data-act="backup-export"]')]);
  const bp = path.join(require('os').tmpdir(), 'ada-backup-test.json'); await dl.saveAs(bp);
  await page.setInputFiles('#restore-input', bp); await page.waitForSelector('#restore-result .notice', { timeout: 10000 });
  check('Démo : sauvegarde puis restauration', /Restauration/.test(await page.textContent('#restore-result')));
  await page.click('[data-go="audit"]'); await page.click('[data-act="verify-chain"]');
  await page.waitForSelector('#chain-result .notice', { timeout: 10000 });
  check('Démo : journal d’audit chaîné intègre', (await page.textContent('#chain-result')).includes('intègre'));
  await page.goto(D + '#dashboard'); await page.reload(); await page.waitForSelector('.kpi');
  check('Démo : données conservées après rechargement', Number(await page.textContent('.kpi b')) >= 13);

  // Application installable (PWA)
  const man = await (await ctx.request.get(BASE + 'archiva360/manifest.webmanifest')).json();
  const iconsOk = await Promise.all(man.icons.map(async i => (await ctx.request.get(new URL(i.src, BASE + 'archiva360/').href)).ok()));
  check('Application : manifeste et icônes', man.display === 'standalone' && man.icons.some(i => i.sizes === '512x512' && i.purpose === 'maskable') && iconsOk.every(Boolean));
  const app = await ctx.newPage();
  await app.goto(BASE + 'archiva360/demo-interactive/');
  const scope = await app.evaluate(() => navigator.serviceWorker.ready.then(r => r.scope));
  check('Application : service worker actif', scope === BASE + 'archiva360/', scope);
  check('Application : la démo se présente comme une démo', /Démo/.test(man.name) && man.start_url === './demo-interactive/', man.name);
  await app.reload(); await app.waitForFunction(() => navigator.serviceWorker.controller);
  await ctx.setOffline(true);
  await app.goto(BASE + 'archiva360/demo-interactive/#dashboard'); await app.waitForSelector('.kpi', { timeout: 15000 });
  check('Application : démo disponible hors connexion', true);
  await ctx.setOffline(false); await app.close();

  // Connexion : le site renvoie vers le produit, plus vers l'ancien prototype
  const LOGIN = 'https://archiva.adarchives.pro/connexion/';
  for (const old of ['archiva360/connexion/', 'archiva360/espace/']) {
    const html = fs.readFileSync(path.join(ROOT, old, 'index.html'), 'utf8');
    check('Connexion : ' + old + ' renvoie vers le produit',
      html.includes(`content="0; url=${LOGIN}"`) && html.includes(`href="${LOGIN}"`) && !/appwrite|archiva360-auth/.test(html));
  }
  const ec = fs.readFileSync(path.join(ROOT, 'espace-client/index.html'), 'utf8');
  check('Connexion : « Espace client » mène au produit', ec.includes(`href="${LOGIN}"`) && !ec.includes('archiva360/connexion/'));
  let leftovers = [];
  for (const p of pages()) { const h = fs.readFileSync(path.join(ROOT, p, 'index.html'), 'utf8'); if (/appwrite\.io|archiva360-auth\.js/.test(h)) leftovers.push(p); }
  check('Connexion : plus aucune page ne charge l’ancien prototype', leftovers.length === 0, leftovers.join(', '));

  // Téléphone : la barre du haut est masquée, la connexion doit rester accessible
  const phone = await browser.newContext({ viewport: { width: 390, height: 844 } }); const ph = await phone.newPage();
  await ph.goto(BASE);
  check('Téléphone : bouton « Connexion » visible dans l’en-tête', await ph.isVisible('.header-login') && !(await ph.isVisible('.top-bar')));
  await ph.evaluate(() => { const n = document.getElementById('cookie-notice'); if (n) n.remove(); });
  await ph.click('.menu-toggle');
  check('Téléphone : « Espace client » et « Demander un audit » dans le menu', (await ph.locator('.menu-item-extra:visible').count()) === 2);
  await ph.click('.header-login'); await ph.waitForLoadState('load');
  check('Téléphone : « Connexion » mène à l’espace client', ph.url().endsWith('/espace-client/'));
  const wide = await ctx.newPage(); await wide.goto(BASE);
  check('Ordinateur : pas de doublon de connexion dans l’en-tête', !(await wide.isVisible('.header-login')) && (await wide.locator('.menu-item-extra:visible').count()) === 0);
  await wide.close(); await phone.close();

  await browser.close();
  const failed = results.filter(r => !r.ok);
  console.log(`\n${results.length - failed.length}/${results.length} tests réussis`);
  process.exit(failed.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
