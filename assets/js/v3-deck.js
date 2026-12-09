/* v3 Selected work, staged like new_site's deck (styles: assets/css/v3-deck.css; the logic is
   new_site assets/js/fx.js "stacked work"). Each card gets --cover (how far the next project has
   slid over it, 0..1) and .is-live while it is the one on stage. Also adds, per card, the tool
   chips that orbit it (tools from site_v11 projects.js) and a "Full page · hover to scroll" note
   in the screen's browser bar when the capture is a full-length page. */
(() => {
  const stack = document.getElementById('workstack');
  if (!stack) return;
  const items = [...stack.querySelectorAll(':scope > .wcard')];
  if (!items.length) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const light = () => document.documentElement.getAttribute('data-theme') === 'light';

  const TINT = { 'w-smile': '#4FA3C7', 'w-brightcone': '#2F7BF6', 'w-formulary': '#E08A2E', 'w-theskillsite': '#5B8CFF',
    'w-onlinecompiler': '#F05A3C', 'w-veridx': '#14B8A6', 'w-cinenetra': '#F2B33D', 'w-ketaki': '#B0303F', 'w-runcode': '#8B5CF6', 'w-concrete': '#B07A4E' };
  // what each project was made with (site_v11 projects.js tools + stack): design tool first, then the build
  const TOOLS = { 'w-smile': ['Claude Code', 'HTML5', 'Three.js'], 'w-brightcone': ['Figma', 'Figma Make', 'Penpot'],
    'w-formulary': ['Figma', 'Claude Code', 'Tailwind'], 'w-theskillsite': ['Claude Code', 'HTML5', 'Three.js'],
    'w-onlinecompiler': ['Claude Code', 'HTML5', 'CSS3'], 'w-veridx': ['Figma', 'Penpot', 'Tailwind'],
    'w-cinenetra': ['Claude Code', 'HTML5', 'SVG charts'], 'w-ketaki': ['Claude Code', 'Three.js', 'Web Audio'],
    'w-runcode': ['Figma', 'Adobe XD', 'Zeplin'], 'w-concrete': ['Claude Code', 'HTML5', 'CSS3'] };
  const LOGO = { 'Claude Code': 'claude', 'Figma': 'figma', 'Figma Make': 'figma-make', 'Penpot': 'penpot', 'Adobe XD': 'adobe-xd', 'Zeplin': 'zeplin',
    'HTML5': 'html5', 'CSS3': 'css3', 'Tailwind': 'tailwind' };

  items.forEach((it) => {
    if (TINT[it.id]) it.style.setProperty('--tint', TINT[it.id]);
    const back = it.querySelector('.wx-back');
    const tools = TOOLS[it.id];
    if (back && tools && !back.querySelector('.wx-orbit')) {
      const ul = document.createElement('ul');
      ul.className = 'wx-orbit';
      tools.slice(0, 3).forEach((t, k) => {
        const li = document.createElement('li');
        li.style.setProperty('--k', k);
        const logo = LOGO[t];
        li.innerHTML = (logo ? `<img src="assets/img/tools/${logo}.svg" data-dark="${logo === 'penpot' ? 'penpot-dark' : ''}" alt="">` : '<i></i>') + `<span>${t}</span>`;
        ul.appendChild(li);
      });
      back.appendChild(ul);
      const swap = () => ul.querySelectorAll('img[data-dark]').forEach((im) => { if (im.dataset.dark) im.src = `assets/img/tools/${light() ? 'penpot' : im.dataset.dark}.svg`; });
      swap(); new MutationObserver(swap).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
    }
    // a full-length capture says so in its browser bar
    const img = it.querySelector('.shot-img'), chrome = it.querySelector('.shot-chrome');
    if (img && chrome) {
      const mark = () => {
        if (!img.naturalWidth || chrome.querySelector('.shot-hint')) return;
        if (img.naturalHeight / img.naturalWidth > 1.2) {
          const s = document.createElement('span');
          s.className = 'shot-hint';
          s.textContent = matchMedia('(hover:hover)').matches ? 'Full page · hover to scroll' : 'Full page';
          chrome.appendChild(s);
        }
      };
      if (img.complete) mark(); else img.addEventListener('load', mark, { once: true });
    }
  });

  // the side screens and tool chips are placed from the card's real size and the room beside it:
  // --cw / --ch = the card, --fw = side-screen width, so 60% of it fits beside the card (12px margin)
  const measure = () => {
    items.forEach((it) => {
      const card = it.querySelector('.wcard-in');
      if (!card) return;
      const cw = card.offsetWidth, ch = card.offsetHeight;
      const room = (document.documentElement.clientWidth - cw) / 2 - 24;
      it.style.setProperty('--cw', cw + 'px');
      it.style.setProperty('--ch', ch + 'px');
      it.style.setProperty('--fw', Math.round(Math.max(200, Math.min(460, room / 0.6))) + 'px');
    });
  };
  // hovering the project (the card or its side screens) draws the screens out; the stage itself is
  // full-screen, so plain :hover on .wcard would always be on
  items.forEach((it) => {
    const zones = [it.querySelector('.wcard-in'), ...it.querySelectorAll('.wx-float')].filter(Boolean);
    let t = 0;
    zones.forEach((z) => {
      z.addEventListener('pointerenter', () => { clearTimeout(t); it.classList.add('is-open'); });
      z.addEventListener('pointerleave', () => { clearTimeout(t); t = setTimeout(() => it.classList.remove('is-open'), 140); });
    });
  });
  measure();
  addEventListener('resize', measure);
  addEventListener('load', measure);
  if (document.fonts) document.fonts.ready.then(measure);

  let raf = 0;
  const upd = () => {
    raf = 0;
    if (innerWidth <= 960 || reduce.matches) {
      items.forEach((it) => { it.style.removeProperty('--cover'); it.classList.add('is-live'); });
      return;
    }
    const vh = innerHeight;
    for (let i = 0; i < items.length; i++) {
      const me = items[i].getBoundingClientRect();
      let k = 0;
      if (i < items.length - 1) {
        const nx = items[i + 1].getBoundingClientRect();
        k = Math.max(0, Math.min(1, 1 - (nx.top - me.top) / me.height));
      }
      items[i].style.setProperty('--cover', k.toFixed(3));
      const onStage = me.top < vh * 0.5 && me.bottom > vh * 0.5;
      items[i].classList.toggle('is-live', onStage && k < 0.2);
    }
  };
  addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(upd); }, { passive: true });
  addEventListener('resize', upd);
  reduce.addEventListener('change', upd);
  upd();
})();
