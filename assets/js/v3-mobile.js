/* v3 Mobile section: three scroll stages (markup: tools/v3/mobile_stages.py, styles: v3-mobile.css).
   Each [data-mx] block is ~3 viewports tall; its panel pins and plays one scene from 0 to 1:
     hx  Health Xperts  155 audit tiles sort by role -> language-first sign-in -> one visit, six roles
     ip  InnPro         live room floor -> three role phones rise on beams and read it live
     pt  PieTrack       six mismatched modules tidy into one phone -> company switcher -> flow
   Scenes only animate while on screen. Reduced motion: no pinning, final state, no loops.
   "Pause motion" (html.v3-still) holds the timed loops; scrolling still moves the scenes. */
(() => {
  const stages = [...document.querySelectorAll('[data-mx]')];
  if (!stages.length) return;
  const root = document.documentElement;
  const $ = (s, r) => r.querySelector(s), $$ = (s, r) => [...r.querySelectorAll(s)];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const still = () => root.classList.contains('v3-still');
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const lerp = (a, b, t) => a + (b - a) * t;
  const ease = (t) => t * t * (3 - 2 * t);
  const easeOut = (t) => 1 - Math.pow(1 - t, 3);
  const seg = (p, a, b) => clamp((p - a) / (b - a));
  const f2 = (v) => v.toFixed(2), f3 = (v) => v.toFixed(3);

  let mx = 0, my = 0;
  addEventListener('pointermove', (e) => { mx = e.clientX / innerWidth - 0.5; my = e.clientY / innerHeight - 0.5; }, { passive: true });

  const scrollP = (el) => { const r = el.getBoundingClientRect(); return clamp(-r.top / Math.max(1, r.height - innerHeight)); };
  const cover = (el) => { const r = el.getBoundingClientRect(); return Math.min(clamp((innerHeight - r.top) / innerHeight), clamp(r.bottom / innerHeight)); };
  const STARTS = [0, 0.34, 0.64];
  const GO = [0.12, 0.52, 0.9];

  /* ------------------------------------------------------------ Health Xperts */
  function hx(st, live) {
    const wall = $('.hx-wall', st), cols = $('.hx-cols', st), count = $('.hx-count', st);
    const tiles = $$('.hx-wall i', st).map((el) => { const [sx, sy, rot, d] = el.dataset.s.split(',').map(Number); return { el, g: +el.dataset.g, sx, sy, rot, d }; });
    const per = [0, 0, 0, 0, 0]; tiles.forEach((t) => (t.j = per[t.g]++));
    const main = $('.hx-main', st), sides = $$('.hx-side', st), sign = $('.hx-sign', st), shot = $('.hx-main .mx-dev > img', st);
    const hello = $$('.hx-hello span', st), langs = $$('.hx-langs li', st), otp = $$('.hx-otp li', st);
    const route = $('.hx-route', st), path = $('.hx-path', st), stops = $$('.hx-stop', st), dot = $('.hx-dot', st);
    let W = 0, Hh = 0, tw = 20, th = 32, pts = [], len = 1, act = -1, sgn = -1;
    const layout = () => {
      W = wall.offsetWidth; Hh = wall.offsetHeight;
      const gap = W * 0.03, gw = (W - 4 * gap) / 5, rows = Math.ceil(Math.max(...per) / 4);
      tw = Math.min((gw - 9) / 4, ((Hh * 0.8 - (rows - 1) * 3) / rows) / 1.55); th = tw * 1.55;
      wall.style.setProperty('--tw', f2(tw) + 'px'); wall.style.setProperty('--th', f2(th) + 'px');
      const top = Hh * 0.02, pad = (gw - (4 * tw + 9)) / 2;
      tiles.forEach((t) => { t.gx = t.g * (gw + gap) + pad + (t.j % 4) * (tw + 3); t.gy = top + Math.floor(t.j / 4) * (th + 3); });
      cols.style.setProperty('--colsY', f2(top + rows * (th + 3) + 8) + 'px');
      len = path.getTotalLength();
      pts = stops.map((s, i) => { const p = path.getPointAtLength(len * (0.02 + 0.96 * i / (stops.length - 1))); s.style.setProperty('--x', f2(p.x / 6) + '%'); s.style.setProperty('--y', f2(p.y / 0.6) + '%'); return p; });
    };
    new ResizeObserver(layout).observe(wall); layout();
    const setSign = (lang, digits) => {
      const k = lang * 10 + digits; if (k === sgn) return; sgn = k;
      hello.forEach((el, i) => el.classList.toggle('on', i === lang));
      langs.forEach((el, i) => el.classList.toggle('on', i === lang));
      otp.forEach((el, i) => el.classList.toggle('f', i < digits));
    };
    const setAct = (n) => { if (n === act) return; act = n; stops.forEach((s, i) => s.classList.toggle('is-act', i === n)); };
    return (sp, t) => {
      // 1 · the audit: 155 screens sort themselves by role
      const S = ease(seg(sp, 0.04, 0.3));
      for (const s of tiles) {
        const u = easeOut(clamp((S - s.d) / 0.5));
        const x = lerp(s.sx * (W - tw), s.gx, u), y = lerp(s.sy * (Hh * 0.82 - th), s.gy, u);
        s.el.style.transform = `translate3d(${f2(x)}px,${f2(y)}px,0) rotate(${f2(s.rot * (1 - u))}deg)`;
        s.el.style.setProperty('--t', f2(u));
      }
      const T = ease(seg(sp, 0.32, 0.5));
      wall.style.transform = `translateY(${f2(lerp(0, 16, T))}%) rotateX(${f2(lerp(0, 62, T))}deg) scale(${f3(lerp(1, 0.94, T))})`;
      wall.style.opacity = f3(lerp(1, 0.4, T) * lerp(1, 0.55, seg(sp, 0.62, 0.8)));
      cols.style.opacity = f3(seg(S, 0.7, 1) * (1 - T));
      count.style.opacity = f3(1 - seg(sp, 0.2, 0.32));
      // 2 · a phone rises on the language-first sign-in
      const R = easeOut(seg(sp, 0.34, 0.52));
      const F = ease(seg(sp, 0.64, 0.84));
      main.style.transform = `translateX(-50%) translate3d(0,${f2(lerp(60, 0, R))}%,${f2(lerp(-30, 30, F))}px) rotateX(${f2(lerp(14, 0, R))}deg)`;
      main.style.opacity = f3(R);
      main.style.setProperty('--bh', f3(R * lerp(1, 0.5, F)));
      main.style.setProperty('--tg', f3(F));
      const time = t / 1000;
      if (live && !still()) {
        const c = time % 6.4;
        setSign(c < 3.6 ? Math.floor(c / 1.2) : 1, c < 3.6 ? 0 : Math.min(6, Math.floor((c - 3.6) / 0.3) + 1));
      } else setSign(1, 6);
      sign.style.setProperty('--sg', f3(1 - ease(seg(sp, 0.64, 0.74))));
      shot.style.objectPosition = `50% ${f2(seg(sp, 0.74, 1) * 70)}%`;
      // 3 · the visit: doctor and family apps slide out, the route plays through six roles
      sides.forEach((el, i) => {
        const d = i ? 1 : -1;
        el.style.transform = `translateX(-50%) translate3d(${f2(d * W * lerp(0.05, 0.31, F))}px,${f2(lerp(8, 4, F))}%,${f2(lerp(-80, -20, F))}px) rotateY(${f2(d * -16 * F)}deg)`;
        el.style.opacity = f3(F);
        el.style.setProperty('--bh', f3(F * 0.5));
        el.style.setProperty('--tg', f3(F));
      });
      const RD = ease(seg(sp, 0.66, 0.86));
      route.style.setProperty('--ro', f3(seg(sp, 0.62, 0.7)));
      route.style.setProperty('--rd', f3(1 - RD));
      stops.forEach((s, i) => s.classList.toggle('on', RD >= (0.02 + 0.96 * i / (stops.length - 1)) - 0.01));
      if (RD >= 1) {
        let fr;
        if (live && !still()) fr = (time % 10.8) / 10.8; else fr = 0.02 + 0.96 * 3 / 5;
        const p = path.getPointAtLength(len * fr);
        dot.style.left = f2(p.x / 6) + '%'; dot.style.top = f2(p.y / 0.6) + '%'; dot.style.opacity = '1';
        setAct(clamp(Math.round((fr - 0.02) / 0.96 * 5), 0, 5));
      } else { dot.style.opacity = '0'; setAct(RD > 0.1 ? Math.min(5, Math.floor(RD * 6)) : -1); }
    };
  }

  /* ------------------------------------------------------------ InnPro */
  function ip(st, live) {
    const floor = $('.ip-floor', st), rig = $('.ip-rig', st);
    const phones = $$('.ip-ph', st), cells = $$('.rm', st);
    const chips = { mgr: $('[data-chip="mgr"]', st), own: $('[data-chip="own"]', st), lnd: $('[data-chip="lnd"]', st) };
    const thumb = $('.ip-thumb', st), nums = Object.fromEntries($$('[data-n]', st).map((b) => [b.dataset.n, b]));
    const ST = ['occ', 'vac', 'cln', 'hold'], NAME = { occ: 'now occupied', vac: 'ready for guests', cln: 'now cleaning', hold: 'on hold' };
    let W = 0, last = 0, lastRoom = null;
    new ResizeObserver(() => (W = rig.offsetWidth)).observe(rig); W = rig.offsetWidth;
    const bump = (el) => { el.classList.remove('is-new'); void el.offsetWidth; el.classList.add('is-new'); };
    const tally = (fresh) => {
      const n = { occ: 0, vac: 0, cln: 0, hold: 0 };
      cells.forEach((c) => n[c.dataset.st]++);
      ST.forEach((k) => (nums[k].textContent = n[k]));
      const occ = Math.round((n.occ / cells.length) * 100) + '%';
      const own = $('b', chips.own), lnd = $('b', chips.lnd);
      if (own.textContent !== occ) { own.textContent = occ; if (fresh) bump(chips.own); }
      if (lnd.textContent !== String(n.cln)) { lnd.textContent = n.cln; if (fresh) bump(chips.lnd); }
      if (lastRoom) { $('b', chips.mgr).textContent = 'Room ' + $('span', lastRoom).textContent; chips.mgr.lastChild.textContent = ' ' + NAME[lastRoom.dataset.st]; if (fresh) bump(chips.mgr); }
    };
    tally(false);
    return (sp, t) => {
      // the inventory is live: a room or two changes status every 1.1s
      if (live && !still() && t - last > 1100) {
        last = t;
        for (let k = 0; k < 2; k++) {
          const c = cells[(Math.random() * cells.length) | 0], s = ST[(Math.random() * 4) | 0];
          if (c.dataset.st === s) continue;
          c.dataset.st = s; c.classList.remove('is-ping'); void c.offsetWidth; c.classList.add('is-ping'); lastRoom = c;
        }
        tally(true);
      }
      const T = ease(seg(sp, 0.08, 0.38));   // the board tips back into a floor
      const R = seg(sp, 0.3, 0.62);          // three role apps rise out of it
      const F = ease(seg(sp, 0.62, 0.84));   // and turn to face you
      floor.style.transform = `translateY(${f2(lerp(-18, 12, T))}%) rotateX(${f2(lerp(8, 64, T))}deg) scale(${f3(lerp(1, 1.08, T))})`;
      floor.style.opacity = f3(lerp(1, 0.75, F));
      phones.forEach((el, i) => {
        const d = i - 1, r = easeOut(clamp((R - [0.15, 0, 0.3][i]) / 0.7));
        const x = d * W * lerp(0.3, 0.34, F), y = lerp(70, 0, r) - Math.abs(d) * lerp(0, 18, F), z = lerp(-40, 40 - Math.abs(d) * 50, F);
        el.style.transform = `translateX(-50%) translate3d(${f2(x)}px,${f2(y)}%,${f2(z)}px) rotateY(${f2(d * lerp(0, -16, F))}deg) rotateX(${f2(lerp(12, 0, F))}deg)`;
        el.style.opacity = f3(r);
        el.style.setProperty('--bh', f3(r * lerp(1, 0.55, F)));
        el.style.setProperty('--tg', f3(F));
      });
      thumb.style.setProperty('--th', f3(ease(seg(sp, 0.84, 0.96))));
    };
  }

  /* ------------------------------------------------------------ PieTrack */
  function pt(st, live) {
    const rig = $('.pt-rig', st), main = $('.pt-main', st), dev = $('.pt-main .mx-dev', st);
    const mods = $$('.pt-mod', st).map((el) => { const [sx, sy, rot, sc] = el.dataset.s.split(',').map(Number); return { el, sx, sy, rot, sc, em: $('em', el), v: $('em', el).dataset.v.split(',') }; });
    const sw = $('.pt-switch', st), swName = $('b', sw), names = sw.dataset.tenants.split('|'), tcs = sw.dataset.tc.split('|');
    const sides = $$('.pt-side', st), flow = $('.pt-flow', st), steps = $$('.pt-flow li', st);
    let ten = 0, tenAt = 0, stp = -1;
    const measure = () => {
      // slot centres relative to the rig, measured through the offsetParent chain (transforms ignored)
      const W = rig.offsetWidth, H = rig.offsetHeight;
      const off = (el) => { let x = 0, y = 0, n = el; while (n && n !== rig) { x += n.offsetLeft; y += n.offsetTop; n = n.offsetParent; } return [x, y]; };
      // the phone is centred with translateX(-50%), which offsetLeft does not see
      const shift = main.offsetWidth / 2, k = W < 520 ? 0.6 : 1; // pull the pile in on narrow screens
      mods.forEach((m) => { const [x, y] = off(m.el); m.dx = (0.5 + (m.sx - 0.5) * k) * W - (x - shift + m.el.offsetWidth / 2); m.dy = (0.5 + (m.sy - 0.5) * (k < 1 ? 0.85 : 1)) * H - (y + m.el.offsetHeight / 2); });
    };
    new ResizeObserver(measure).observe(rig); measure();
    const setTenant = (k, fresh) => {
      if (k === ten && !fresh) return; ten = k;
      main.style.setProperty('--tc', tcs[k]); swName.textContent = names[k];
      mods.forEach((m, i) => { m.em.textContent = m.v[k]; if (fresh) { m.el.style.animationDelay = i * 60 + 'ms'; m.el.classList.remove('is-sw'); void m.el.offsetWidth; m.el.classList.add('is-sw'); } });
      if (fresh) { sw.classList.remove('is-new'); void sw.offsetWidth; sw.classList.add('is-new'); }
    };
    return (sp, t) => {
      const time = t / 1000;
      // 1 · before: six modules, six styles, floating apart
      const N = ease(seg(sp, 0.16, 0.44));
      rig.classList.toggle('is-tidy', N > 0.45);
      mods.forEach((m, i) => {
        const u = easeOut(clamp((N - i * 0.06) / 0.7)), f = 1 - u, wob = live && !still() ? f * 6 : 0;
        m.el.style.transform = `translate3d(${f2(m.dx * f + Math.sin(time * 0.8 + i) * wob)}px,${f2(m.dy * f + Math.cos(time * 0.7 + i * 2) * wob)}px,${f2(f * 40)}px) rotate(${f2(m.rot * f)}deg) scale(${f3(lerp(m.sc * (rig.offsetWidth < 520 ? 1 : 1.25), 1, u))})`;
      });
      // 2 · they land in one phone, and the company switcher comes first
      main.style.setProperty('--fr', f3(ease(seg(sp, 0.3, 0.46))));
      main.style.setProperty('--sw', f3(ease(seg(sp, 0.42, 0.54))));
      if (sp > 0.5 && live && !still()) {
        if (t - tenAt > 2600) { tenAt = t; setTenant((ten + 1) % names.length, true); }
      } else if (sp <= 0.5) { tenAt = t; setTenant(0, false); }
      // 3 · dashboard -> list -> detail, chat beside the work
      const F = ease(seg(sp, 0.64, 0.84));
      main.style.transform = `translateX(-50%) translateZ(${f2(lerp(0, 40, F))}px)`;
      main.style.setProperty('--tg', f3(seg(sp, 0.46, 0.6)));
      sides.forEach((el, i) => {
        const d = i ? 1 : -1;
        el.style.transform = `translateX(-50%) translate3d(${f2(d * rig.offsetWidth * lerp(0.04, 0.33, F))}px,${f2(lerp(6, 2, F))}%,${f2(lerp(-90, -20, F))}px) rotateY(${f2(d * -18 * F)}deg)`;
        el.style.opacity = f3(F);
        el.style.setProperty('--bh', f3(F * 0.5));
        el.style.setProperty('--tg', f3(F));
      });
      flow.style.setProperty('--fo', f3(seg(sp, 0.72, 0.86)));
      const k = sp < 0.86 ? -1 : live && !still() ? Math.floor(time / 1.1) % 3 : 2;
      if (k !== stp) { stp = k; steps.forEach((s, i) => s.classList.toggle('on', i === k)); }
    };
  }

  const SCENES = { hx, ip, pt };

  stages.forEach((st) => {
    const live = !reduced;
    st.classList.toggle('is-live', live);
    const bg = $('.mx-bg', st), rig = $('.mx-rig', st);
    const phs = $$('.mx-ph', st), gos = $$('[data-go]', st), bars = $$('.mx-prog b', st);
    const update = SCENES[st.dataset.mx](st, live);
    // lazy images never fire inside a 3D-transformed rig: load them as the stage approaches
    new IntersectionObserver(([e], io) => { if (e.isIntersecting) { $$('img[loading="lazy"]', st).forEach((im) => (im.loading = 'eager')); io.disconnect(); } }, { rootMargin: '150% 0px' }).observe(st);
    let sp = live ? 0 : 1, cur = -1, rx = 0, ry = 0, on = false, raf = 0;
    gos.forEach((b) => b.addEventListener('click', () => {
      const r = st.getBoundingClientRect();
      scrollTo({ top: scrollY + r.top + GO[+b.dataset.go] * (r.height - innerHeight) + 2, behavior: 'smooth' });
    }));
    const frame = (t) => {
      const p = live ? scrollP(st) : 1;
      sp += (p - sp) * 0.14; if (Math.abs(p - sp) < 0.0005) sp = p;
      if (live) bg.style.setProperty('--in', f3(1 - ease(clamp(cover(st) * 1.25))));
      update(sp, t);
      const trx = live ? my * -5 : 0, try_ = live ? mx * 9 : 0;
      rx += (trx - rx) * 0.08; ry += (try_ - ry) * 0.08;
      rig.style.transform = `rotateX(${f2(rx)}deg) rotateY(${f2(ry)}deg)`;
      const ph = sp < STARTS[1] ? 0 : sp < STARTS[2] ? 1 : 2;
      if (ph !== cur) { cur = ph; phs.forEach((el, i) => el.classList.toggle('is-on', !live || i === ph)); gos.forEach((b, i) => b.closest('li').classList.toggle('is-on', i === ph)); }
      bars.forEach((b, i) => b.style.setProperty('--f', f3(clamp((sp - STARTS[i]) / ((STARTS[i + 1] ?? 1) - STARTS[i])))));
    };
    const loop = (t) => { frame(t); if (on) raf = requestAnimationFrame(loop); };
    if (live) {
      new IntersectionObserver(([e]) => { const was = on; on = e.isIntersecting; if (on && !was) raf = requestAnimationFrame(loop); if (!on) cancelAnimationFrame(raf); }, { rootMargin: '15% 0px' }).observe(st);
    } else {
      new ResizeObserver(() => frame(performance.now())).observe(st);
    }
    frame(performance.now());
  });
})();
