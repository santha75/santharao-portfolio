/* v3 Websites and storefronts index (styles: assets/css/v3-sites.css). Fine pointers: the row
   under the cursor shows its peek window, which follows the cursor along the row and leans a
   little with the movement. Keyboard focus shows the peek beside the row. The full-page scroll
   inside the peek runs longer for longer pages (--dur). */
(() => {
  const list = document.getElementById('siteIndex');
  if (!list) return;
  const rows = [...list.querySelectorAll('.sx-row')];
  const fine = matchMedia('(hover:hover) and (pointer:fine)');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');

  rows.forEach((row) => {
    const img = row.querySelector('.sx-view img');
    const setDur = () => { if (img.naturalWidth) row.style.setProperty('--dur', Math.min(26, Math.max(6, (img.naturalHeight / img.naturalWidth) * 2.4)).toFixed(1) + 's'); };
    if (img.complete) setDur(); else img.addEventListener('load', setDur, { once: true });

    let lastX = null, raf = 0, ev = null;
    const place = () => {
      raf = 0; if (!ev) return;
      const r = row.getBoundingClientRect(), half = row.querySelector('.sx-peek').offsetWidth / 2 + 8;
      const x = Math.max(half, Math.min(r.width - half, ev.clientX - r.left + 40));
      row.style.setProperty('--px', x.toFixed(0) + 'px');
      const lean = lastX == null || reduced.matches ? 0 : Math.max(-8, Math.min(8, (ev.clientX - lastX) * 0.6));
      row.style.setProperty('--pr', lean.toFixed(2) + 'deg');
      lastX = ev.clientX;
    };
    row.addEventListener('pointerenter', (e) => { if (!fine.matches) return; ev = e; lastX = null; place(); row.classList.add('is-peek'); });
    row.addEventListener('pointermove', (e) => { if (!fine.matches) return; ev = e; if (!raf) raf = requestAnimationFrame(place); }, { passive: true });
    row.addEventListener('pointerleave', () => { ev = null; row.classList.remove('is-peek'); row.style.setProperty('--pr', '0deg'); });
    // keyboard: the peek stands beside the row
    row.addEventListener('focusin', (e) => {
      if (!e.target.matches(':focus-visible')) return;
      row.style.setProperty('--px', Math.round(row.offsetWidth * 0.62) + 'px'); row.style.setProperty('--pr', '0deg');
      row.classList.add('is-peek');
    });
    row.addEventListener('focusout', (e) => { if (!row.contains(e.relatedTarget)) row.classList.remove('is-peek'); });
  });
})();

/* "Explore the screens" on a row without a public link opens the row's own preview */
(() => {
  const list = document.getElementById('siteIndex'); if (!list) return;
  list.addEventListener('click', (e) => {
    const b = e.target.closest('[data-sx-open]'); if (!b) return;
    const open = b.closest('.sx-row')?.querySelector('.sx-open');
    if (open && !open.disabled) open.click();
  });
})();
