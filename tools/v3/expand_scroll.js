// Shared by hx_capture.js and capture_pages.js: app-style pages (fixed shell, scrolling content
// panel) keep their content inside an inner scroller, so a full-page capture still stops at one
// screen. This unrolls every tall inner scroller and its ancestors to their full content height.
module.exports = function expandScrollers() {
  const tall = [...document.querySelectorAll('body *')].filter(e => {
    const s = getComputedStyle(e);
    return /(auto|scroll)/.test(s.overflowY) && e.clientHeight > 200 && e.scrollHeight > e.clientHeight + 24 && s.position !== 'fixed';
  });
  const set = (n, k, v) => n.style.setProperty(k, v, 'important');
  for (const e of tall) {
    for (let n = e; n && n !== document.documentElement; n = n.parentElement) {
      set(n, 'height', 'auto'); set(n, 'max-height', 'none'); set(n, 'overflow', 'visible');
    }
  }
  for (const n of [document.documentElement, document.body]) { set(n, 'height', 'auto'); set(n, 'overflow', 'visible'); }
  return tall.length;
};
