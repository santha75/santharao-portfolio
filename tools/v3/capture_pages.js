// Full-length page captures for the project sheets ("display full screens, not slices").
// Usage: node tools/v3/capture_pages.js <slug> [<slug> ...]      (jobs live in tools/v3/pages.json)
//   PW=<path to playwright-core> if it isn't resolvable from here.
// A job is either { "crawl": "https://site/", "max": 12 } (same-origin links from the home page) or
// { "pages": ["https://…", "D:/folder/page.html", ...] }. Local files are served from D:/ so relative
// assets resolve. Each page is captured top to bottom at 1440 wide (390 for "mobile": true), revealed
// by scrolling through it first, cookie bars hidden, scaled to 1100 wide, and split into parts when
// taller than 15000px (WebP's limit is 16383). Output: assets/img/v4/full/<slug>/NN-name[-pK].webp and
// manifest assets/img/v4/full/pages.json { slug: [ {src,w,h,title,url,part,parts} ] }.
const { chromium } = require(process.env.PW || 'playwright-core');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = 'D:/santharao-portfolio/', OUT = ROOT + 'assets/img/v4/full/';
const JOBS = JSON.parse(fs.readFileSync(ROOT + 'tools/v3/pages.json', 'utf8'));
const MAN = OUT + 'pages.json'; fs.mkdirSync(OUT, { recursive: true });
const man = fs.existsSync(MAN) ? JSON.parse(fs.readFileSync(MAN, 'utf8')) : {};
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.gif': 'image/gif', '.avif': 'image/avif', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.mp4': 'video/mp4', '.webm': 'video/webm', '.glb': 'model/gltf-binary', '.webmanifest': 'application/manifest+json' };
const srv = http.createServer((q, r) => {
  let f = path.join('D:/', decodeURIComponent(q.url.split('?')[0]));
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPES[path.extname(f).toLowerCase()] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
}).listen(8793);
const toUrl = p => /^https?:/.test(p) ? p : 'http://localhost:8793/' + p.replace(/^D:\//i, '').split('/').map(encodeURIComponent).join('/');
const slugify = s => s.toLowerCase().replace(/^https?:\/\/[^/]+/, '').replace(/\.html?(#|$)/, '$1').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'home';

async function crawl(ctx, home, max) {
  const p = await ctx.newPage();
  await p.goto(home, { waitUntil: 'load', timeout: 60000 }); await p.waitForTimeout(1500);
  const origin = new URL(home).origin;
  const links = await p.evaluate(o => [...document.querySelectorAll('a[href]')].map(a => a.href.split('#')[0].split('?')[0])
    .filter(h => h.startsWith(o) && !/\.(pdf|png|jpe?g|webp|svg|zip|xml)$/i.test(h)), origin);
  await p.close();
  const seen = []; const norm = u => u.replace(/\/$/, '');
  for (const u of [home, ...links]) if (!seen.some(s => norm(s) === norm(u))) seen.push(u);
  return seen.slice(0, max);
}
// scroll-driven ("cinematic") pages have no static full page: one full-screen frame per scroll step
async function frames(ctx, url, slug, idx) {
  const p = await ctx.newPage();
  await p.goto(url, { waitUntil: 'load', timeout: 60000 });
  await p.waitForLoadState('networkidle', { timeout: 12000 }).catch(() => {});
  await p.waitForTimeout(2000);
  const title = (await p.title()).trim();
  const H = await p.evaluate(() => document.documentElement.scrollHeight), vh = 900, step = Math.round(vh * 0.9);
  const ys = []; for (let y = 0; y < H - vh * 0.5 && ys.length < 16; y += step) ys.push(y);
  const out = []; const base = `${String(idx + 1).padStart(2, '0')}-${slugify(url).slice(0, 40)}`;
  for (let k = 0; k < ys.length; k++) {
    // arrive gradually so scroll-linked scenes play into place
    for (let y = k ? ys[k - 1] : 0; y <= ys[k]; y += 120) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(40); }
    await p.evaluate(y => scrollTo(0, y), ys[k]); await p.waitForTimeout(1100);
    const png = (await p.screenshot()).toString('base64');
    const [webp, w, h] = await p.evaluate(async png => { const i = new Image(); i.src = 'data:image/png;base64,' + png; await i.decode();
      const c = document.createElement('canvas'); c.width = 1100; c.height = Math.round(i.height * 1100 / i.width);
      const g = c.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(i, 0, 0, c.width, c.height); return [c.toDataURL('image/webp', .78).split(',')[1], c.width, c.height]; }, png);
    const name = `${base}-f${String(k + 1).padStart(2, '0')}.webp`;
    fs.mkdirSync(OUT + slug, { recursive: true }); fs.writeFileSync(OUT + slug + '/' + name, Buffer.from(webp, 'base64'));
    out.push({ src: `assets/img/v4/full/${slug}/${name}`, w, h, title, url, part: k + 1, parts: ys.length, mobile: false, frames: true });
  }
  await p.close(); return out;
}
async function shoot(ctx, url, slug, idx, mobile) {
  const p = await ctx.newPage();
  await p.goto(url, { waitUntil: 'load', timeout: 60000 });
  await p.waitForLoadState('networkidle', { timeout: 12000 }).catch(() => {});
  // hash-routed prototypes pick their screen on hashchange, not on first load
  const hash = url.includes('#') ? '#' + url.split('#')[1] : '';
  if (hash) { await p.evaluate(h => { location.hash = ''; location.hash = h; window.dispatchEvent(new HashChangeEvent('hashchange')); }, hash); }
  await p.waitForTimeout(1500);
  // walk the page so lazy images and scroll reveals run, then return to the top
  const H0 = await p.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0; y < Math.min(H0, 40000); y += 500) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(90); }
  await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(900);
  await p.evaluate(() => {
    // cookie / consent bars and chat bubbles: not part of the design
    document.querySelectorAll('body *').forEach(e => { const s = getComputedStyle(e);
      if ((s.position === 'fixed' || s.position === 'sticky') && /cookie|consent|gdpr|privacy choices|we use cookies/i.test(e.textContent || '') && e.getBoundingClientRect().height < 420) e.style.display = 'none'; });
    document.querySelectorAll('img[loading="lazy"]').forEach(i => i.loading = 'eager');
  });
  await p.waitForTimeout(700);
  const title = (await p.title()).trim();
  await p.evaluate(`(${require('./expand_scroll.js').toString()})()`); await p.waitForTimeout(400);
  const H = await p.evaluate(() => Math.ceil(document.documentElement.scrollHeight));
  const W = mobile ? 390 : 1440, TW = mobile ? 390 * 2 : 1100, MAXP = 15000;
  const scale = TW / W, partH = Math.floor(MAXP / scale), parts = Math.ceil(H / partH);
  const base = `${String(idx + 1).padStart(2, '0')}-${slugify(url).slice(0, 40)}`;
  const out = [];
  for (let k = 0; k < parts; k++) {
    const y0 = k * partH, h = Math.min(partH, H - y0);
    // capture in 4000px strips and stitch, so no single screenshot hits Chromium's 16384px limit
    const strips = [];
    for (let y = y0; y < y0 + h; y += 4000) {
      const sh = Math.min(4000, y0 + h - y);
      strips.push((await p.screenshot({ fullPage: true, clip: { x: 0, y, width: W, height: sh } })).toString('base64'));
    }
    const webp = await p.evaluate(async ({ strips, W, h, scale }) => {
      const c = document.createElement('canvas'); c.width = Math.round(W * scale); c.height = Math.round(h * scale);
      const g = c.getContext('2d'); g.imageSmoothingQuality = 'high'; let y = 0;
      for (const s of strips) { const i = new Image(); i.src = 'data:image/png;base64,' + s; await i.decode();
        const k = W / i.width; g.drawImage(i, 0, Math.round(y * scale), c.width, Math.round(i.height * k * scale)); y += i.height * k; }
      return [c.toDataURL('image/webp', .76).split(',')[1], c.width, c.height];
    }, { strips, W, h, scale });
    const name = base + (parts > 1 ? `-p${k + 1}` : '') + '.webp';
    fs.mkdirSync(OUT + slug, { recursive: true });
    fs.writeFileSync(OUT + slug + '/' + name, Buffer.from(webp[0], 'base64'));
    out.push({ src: `assets/img/v4/full/${slug}/${name}`, w: webp[1], h: webp[2], title, url, part: k + 1, parts, mobile: !!mobile });
  }
  await p.close();
  return out;
}
(async () => {
  const b = await chromium.launch({ channel: 'msedge', headless: true });
  for (const slug of process.argv.slice(2)) {
    const job = JOBS[slug]; if (!job) { console.log(slug, 'no job'); continue; }
    const mobile = !!job.mobile;
    const ctx = await b.newContext({ viewport: mobile ? { width: 390, height: 844 } : { width: 1440, height: 900 }, deviceScaleFactor: mobile ? 2 : 1, isMobile: mobile, hasTouch: mobile });
    let urls = [];
    if (job.crawl) { try { urls = await crawl(ctx, job.crawl, job.max || 10); } catch (e) { console.log(slug, 'crawl failed', e.message.split('\n')[0]); } }
    urls = urls.concat((job.pages || []).map(toUrl));
    if (fs.existsSync(OUT + slug)) for (const f of fs.readdirSync(OUT + slug)) fs.unlinkSync(OUT + slug + '/' + f);
    const list = [];
    for (let i = 0; i < urls.length; i++) {
      try { list.push(...await (job.frames ? frames(ctx, urls[i], slug, i) : shoot(ctx, urls[i], slug, i, mobile))); process.stdout.write('.'); }
      catch (e) { console.log(`\n${slug} ${urls[i]} FAILED ${e.message.split('\n')[0]}`); }
    }
    man[slug] = list; fs.writeFileSync(MAN, JSON.stringify(man, null, 1));
    console.log(`\n${slug}: ${urls.length} pages → ${list.length} images`);
    await ctx.close();
  }
  await b.close(); srv.close();
})();
