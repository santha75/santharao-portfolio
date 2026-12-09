// Capture every Health Xperts redesign page (demo data only) for the project sheet.
// Usage: node tools/v3/hx_capture.js desk|app
// Reads D:\healthxperts (served locally so scripts and fetch work), writes
// assets/img/v4/proj/healthxperts/all/<group>__<page>.webp and a manifest hx-pages.json used by
// tools/v3/project_sheets.py. Needs playwright-core (the session scratchpad has it).
const { chromium } = require(process.env.PW || 'playwright-core'); const http = require('http'); const fs = require('fs'); const path = require('path');
const ROOT = 'D:/healthxperts', OUT = 'D:/santharao-portfolio/assets/img/v4/proj/healthxperts/all/';
fs.mkdirSync(OUT, { recursive: true });
const MAN = OUT + 'hx-pages.json'; const man = fs.existsSync(MAN) ? JSON.parse(fs.readFileSync(MAN, 'utf8')) : {};
const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.woff2': 'font/woff2', '.webmanifest': 'application/manifest+json' };
const SKIP = /^(index|splash|verify-code|welcome)\.html$/;
const mode = process.argv[2] || 'desk';
const GROUPS = mode === 'desk'
  ? ['clinic-manager', 'front-desk', 'doctor', 'pharmacist', 'platform-owners', 'patient'].map(g => ['desktop/' + g, g])
  : [['aura', 'app']];
const srv = http.createServer((q, r) => {
  let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
}).listen(8792);
(async () => {
  const b = await chromium.launch({ channel: 'msedge', headless: true });
  const mob = mode === 'app';
  const ctx = await b.newContext({ viewport: mob ? { width: 390, height: 844 } : { width: 1440, height: 900 }, isMobile: mob, hasTouch: mob, deviceScaleFactor: mob ? 2 : 1 });
  for (const [dir, g] of GROUPS) {
    const pages = fs.readdirSync(path.join(ROOT, dir)).filter(f => f.endsWith('.html') && !SKIP.test(f)).sort();
    for (const f of pages) {
      const name = `${g}__${f.replace('.html', '')}`;
      const p = await ctx.newPage();
      try {
        await p.goto(`http://localhost:8792/${dir}/${f}`, { waitUntil: 'load', timeout: 40000 });
        await p.addStyleTag({ content: '*,*::before,*::after{transition:none!important;animation-duration:0s!important;animation-delay:0s!important}' });
        await p.waitForTimeout(1200); await p.mouse.move(2, 2);
        await p.evaluate(`(${require('./expand_scroll.js').toString()})()`); await p.waitForTimeout(300);
        // full length: walk the page first so lazy content renders, then capture top to bottom
        const H0 = await p.evaluate(() => document.documentElement.scrollHeight);
        for (let y = 0; y < H0; y += 600) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(60); }
        await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(400);
        const png = (await p.screenshot({ fullPage: true })).toString('base64');
        const [webp, w, h] = await p.evaluate(async png => { const i = new Image(); i.src = 'data:image/png;base64,' + png; await i.decode();
          const k = Math.min(1, 15000 / i.height, 1100 / i.width < 1 && i.width > 1200 ? 1100 / i.width : 1);
          const c = document.createElement('canvas'); c.width = Math.round(i.width * k); c.height = Math.round(i.height * k);
          const g = c.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(i, 0, 0, c.width, c.height);
          return [c.toDataURL('image/webp', .8).split(',')[1], c.width, c.height]; }, png);
        fs.writeFileSync(OUT + name + '.webp', Buffer.from(webp, 'base64'));
        const title = (await p.title()).replace(/\s*·\s*Health Xperts.*$/, '').trim();
        man[name] = { group: g, page: f, title, w, h };
        process.stdout.write('.');
      } catch (e) { console.log('\n' + name + ' FAILED ' + e.message.split('\n')[0]); }
      await p.close();
    }
  }
  fs.writeFileSync(MAN, JSON.stringify(man, null, 1));
  console.log('\n' + mode, 'done;', Object.keys(man).length, 'pages in manifest');
  await b.close(); srv.close();
})();
