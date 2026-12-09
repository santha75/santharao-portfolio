/* v3.js — for index.html: copy-email buttons (hero, footer) and the "Pause motion" control.
   The tick shows for four seconds; #v3Status announces results to screen readers. */

/* All projects: filter chips + "show all". Collapsed, a filter shows its first nine matches. */
(function(){
  const grid=document.getElementById('workAll'); if(!grid) return;
  // projects already shown above (selected work, websites, mobile stages) move to the end of the grid,
  // so the first nine a visitor sees are new; 'All 34' still lists everything
  const FEATURED=['smile','brightcone','formulary','theskillsite','online-compiler','veridx','cine-netra','runcode',
    'concrete','discoveredby','redriver','healthxperts','innpro','pietrack'];
  const all=[...grid.querySelectorAll('.v3-proj')];
  const isF=t=>FEATURED.includes(t.id.replace(/^p-/,''));
  all.filter(isF).forEach(t=>grid.appendChild(t));
  const tiles=[...grid.querySelectorAll('.v3-proj')], chips=[...document.querySelectorAll('.v3-chip')];
  const more=document.getElementById('projMore'), status=document.getElementById('projStatus');
  let filter='all', open=false;
  const LIMIT=9;
  function apply(announce){
    const match=tiles.filter(t=>filter==='all'||t.dataset.cats.split(' ').includes(filter));
    tiles.forEach(t=>{ t.hidden=true; });
    match.forEach((t,i)=>{ t.hidden=!open && i>=LIMIT; });
    const hiddenCount=match.length-Math.min(match.length,open?match.length:LIMIT);
    more.hidden=match.length<=LIMIT;
    more.setAttribute('aria-expanded',String(open));
    more.textContent=open?'Show fewer':'Show all '+match.length+(filter==='all'?' projects':'');
    if(announce&&status) status.textContent=match.length+' projects'+(hiddenCount?', '+(match.length-hiddenCount)+' shown':'')+'.';
  }
  chips.forEach(c=>c.addEventListener('click',()=>{
    filter=c.dataset.filter; open=false;
    chips.forEach(x=>x.setAttribute('aria-pressed',String(x===c)));
    apply(true);
  }));
  more.addEventListener('click',()=>{
    open=!open; apply(true);
    if(!open) document.getElementById('all-projects').scrollIntoView({block:'start'});
  });
  apply(false);
})();

/* Pause motion: html.v3-still is read by main-v3.js (v3Still) to hold its JS loops, and
   here every looping CSS animation is paused. One-off entrances are left alone so nothing
   is frozen half-revealed. The choice is remembered per browser. */
(function(){
  const root=document.documentElement;
  const btns=[...document.querySelectorAll('.v3-motion[aria-pressed]')];  // not #projMore, which shares the button style
  const status=document.getElementById('v3Status');
  const loops=()=>document.getAnimations().filter(a=>a.effect&&a.effect.getComputedTiming().iterations===Infinity);
  let sweep=null;
  function apply(still,announce){
    root.classList.toggle('v3-still',still);
    btns.forEach(b=>{ b.setAttribute('aria-pressed',String(still)); b.querySelector('span').textContent=still?'Play motion':'Pause motion'; });
    clearInterval(sweep);
    if(still){ loops().forEach(a=>a.pause()); sweep=setInterval(()=>loops().forEach(a=>{ if(a.playState==='running') a.pause(); }),1000); }
    else loops().forEach(a=>{ if(a.playState==='paused') a.play(); });
    document.dispatchEvent(new CustomEvent('v3:motion'));
    if(announce&&status) status.textContent=still?'Motion paused.':'Motion playing.';
    try{ localStorage.setItem('motion',still?'still':'on'); }catch(e){}
  }
  let saved=null; try{ saved=localStorage.getItem('motion'); }catch(e){}
  if(saved==='still') apply(true,false);
  btns.forEach(b=>b.addEventListener('click',()=>apply(!root.classList.contains('v3-still'),true)));
})();

(function(){
  const status=document.getElementById('v3Status');
  document.querySelectorAll('.v3-copy[data-copy]').forEach(btn=>{
    const name=btn.getAttribute('aria-label'); let t=null;
    const say=msg=>{ if(status){ status.textContent=''; setTimeout(()=>{ status.textContent=msg; },50); } };
    btn.addEventListener('click',()=>{
      clearTimeout(t);
      const done=()=>{
        btn.classList.add('is-done'); btn.setAttribute('aria-label','Email address copied');
        say('Email address copied.');
        t=setTimeout(()=>{ btn.classList.remove('is-done'); btn.setAttribute('aria-label',name); },4000);
      };
      const failed=()=>say('Could not copy. The email address is '+btn.dataset.copy+'.');
      if(navigator.clipboard&&navigator.clipboard.writeText){
        navigator.clipboard.writeText(btn.dataset.copy).then(done,failed);
      } else { failed(); }
    });
  });
})();

/* Scene clock: every step of the hero intro (pen, dither, content release) counts from the moment the
   scene's CSS animations actually start, not from navigation start: on a heavy first load the first
   render can come a second or more after navigation. Resolves to a document-timeline time (ms). */
const v3Scene=(function(){
  const sk=document.querySelector('.hs-sketch');
  const a=sk && sk.getAnimations ? sk.getAnimations()[0] : null;
  const now=()=>document.timeline ? document.timeline.currentTime : performance.now();
  if(!a) return Promise.resolve(now());
  return a.ready.then(()=> a.startTime!=null ? a.startTime : now()).catch(now);
})();

/* Hero ridge: the pen tool draws the path left to right, once, as the sun comes up.
   The nib rides the line's tip and leans with the curve; each anchor drops in as the pen
   passes it; at the summit the pen pauses while the bezier handles pull out, then it
   finishes the slope and fades. Reduced motion or "Pause motion": the finished path,
   no pen (the CSS fallback draw in v3.css also covers a page without this script). */
(function(){
  const scene=document.querySelector('.hs-scene'); if(!scene) return;
  const line=scene.querySelector('.hs-chart'), pen=scene.querySelector('.hs-pen');
  const tilt=pen&&pen.querySelector('.hs-pen-r'), peak=scene.querySelector('.hs-peak');
  if(!line||!pen||!tilt||!peak||typeof line.getPointAtLength!=='function') return;
  if(matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  if(document.documentElement.classList.contains('v3-still')) return;
  let saved=null; try{ saved=localStorage.getItem('motion'); }catch(e){}
  if(saved==='still') return;
  // intro already seen this session: the CSS draw (fast-forwarded) shows the finished path
  if(document.documentElement.classList.contains('v3-seen')) return;

  const L=line.getTotalLength();
  // arc length at a given x (x only grows along this path)
  const lenAtX=x=>{ let lo=0,hi=L; for(let i=0;i<30;i++){ const m=(lo+hi)/2; if(line.getPointAtLength(m).x<x) lo=m; else hi=m; } return (lo+hi)/2; };
  const anchors=[...scene.querySelectorAll('.hs-pt')].map(r=>({el:r,at:lenAtX(+r.getAttribute('x')+(+r.getAttribute('width'))/2)}));
  const summit=lenAtX(+peak.querySelector('.hs-anchor').getAttribute('x')+5);

  const easeIO=t=>-(Math.cos(Math.PI*t)-1)/2;          // gentle start and stop
  const easeOut=t=>1-Math.pow(1-t,3);
  const T0=2000, CLIMB=1600, HOLD=350, DESCEND=700;    // ms; inks the ridge just behind the brush that paints it

  scene.classList.add('hs-penning');
  let start=0, angle=0, peakOn=false;

  function place(len){
    const p=line.getPointAtLength(len);
    const q=line.getPointAtLength(Math.min(L,len+6)), o=line.getPointAtLength(Math.max(0,len-6));
    const slope=Math.atan2(q.y-o.y,q.x-o.x)*180/Math.PI;  // follow the curve, half as much
    angle+=((38+slope*.5)-angle)*.18;
    pen.setAttribute('transform','translate('+p.x.toFixed(1)+','+p.y.toFixed(1)+')');
    tilt.setAttribute('transform','rotate('+angle.toFixed(2)+') scale(1.15)');
    line.style.strokeDashoffset=(1-len/L).toFixed(4);
    anchors.forEach(a=>{ if(len>=a.at) a.el.classList.add('is-on'); });
    if(!peakOn&&len>=summit-.5){ peakOn=true; peak.classList.add('is-on'); }
  }
  let skipped=false;
  document.addEventListener('v3:intro-skip',()=>{ skipped=true; },{once:true});
  function frame(now){
    if(!start) start=now;
    if(skipped){ place(L); anchors.forEach(a=>a.el.classList.add('is-on')); peak.classList.add('is-on'); pen.classList.remove('is-on'); return; }
    const t=now-start-T0;
    let len;
    if(t<0) len=0;
    else if(t<CLIMB) len=summit*easeIO(t/CLIMB);
    else if(t<CLIMB+HOLD) len=summit;
    else if(t<CLIMB+HOLD+DESCEND) len=summit+(L-summit)*easeOut((t-CLIMB-HOLD)/DESCEND);
    else { place(L); pen.classList.remove('is-on'); return; }
    if(t>=0) pen.classList.add('is-on');
    place(len);
    requestAnimationFrame(frame);
  }
  angle=38;
  place(0);
  v3Scene.then(t=>{ start=t||1; requestAnimationFrame(frame); });
})();

/* Hero scene depth: every layer of the scenery sits at its own depth (data-z, sun far, near hills 1).
   The pointer tilts the layers against each other with an eased follow, and scrolling lets the far
   layers drift down slower than the near hills, so the sun sets behind the ridges as you leave.
   Off for touch, reduced motion and "Pause motion". */
(function(){
  const hero=document.querySelector('.hero.has-scene'); if(!hero) return;
  const layers=[...hero.querySelectorAll('.hs-layer')].map(g=>({g,z:parseFloat(g.getAttribute('data-z'))||0}));
  if(!layers.length) return;
  const reduced=matchMedia('(prefers-reduced-motion:reduce)'), fine=matchMedia('(hover:hover) and (pointer:fine)');
  const root=document.documentElement;
  const off=()=>reduced.matches||root.classList.contains('v3-still');
  let tx=0,ty=0,cx=0,cy=0,raf=0;
  function frame(){
    raf=0;
    if(off()) return;
    cx+=(tx-cx)*.07; cy+=(ty-cy)*.07;
    const s=Math.max(0,Math.min(window.scrollY,window.innerHeight*1.2));
    layers.forEach(({g,z})=>{
      const x=-cx*z*30, y=-cy*z*12+s*(1-z)*.22;
      g.setAttribute('transform','translate('+x.toFixed(2)+' '+y.toFixed(2)+')');
    });
    if(Math.abs(tx-cx)>.0005||Math.abs(ty-cy)>.0005) raf=requestAnimationFrame(frame);
  }
  const kick=()=>{ if(!raf&&!off()) raf=requestAnimationFrame(frame); };
  if(fine.matches){
    hero.addEventListener('pointermove',e=>{
      const r=hero.getBoundingClientRect();
      tx=(e.clientX-r.left)/r.width-.5; ty=(e.clientY-r.top)/r.height-.5; kick();
    },{passive:true});
    hero.addEventListener('pointerleave',()=>{ tx=0; ty=0; kick(); });
  }
  window.addEventListener('scroll',()=>{ if(window.scrollY<window.innerHeight*1.3) kick(); },{passive:true});
  document.addEventListener('v3:motion',()=>{
    if(off()){ tx=ty=cx=cy=0; layers.forEach(l=>l.g.removeAttribute('transform')); } else kick();
  });
  kick();
})();

/* Hero line three: each letter carries its own slice of the liquid fill (v3.css). --ox shifts
   every letter's wave by its distance from the start of the line, so the crest runs across the
   whole line as one surface. hero-profile.js splits the letters after this file runs, so this
   waits for DOMContentLoaded, then re-measures once fonts are in and on resize. */
(function(){
  const line=document.querySelector('#heroTitle .hl-outline'); if(!line) return;
  function measure(){
    const chars=[...line.querySelectorAll('.hc')]; if(!chars.length) return;
    const x0=line.getBoundingClientRect().left;
    chars.forEach(c=>c.style.setProperty('--ox',(x0-c.getBoundingClientRect().left).toFixed(1)+'px'));
  }
  function start(){
    measure();
    if(document.fonts&&document.fonts.ready) document.fonts.ready.then(measure);
    let t=0; window.addEventListener('resize',()=>{ clearTimeout(t); t=setTimeout(measure,150); },{passive:true});
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',start,{once:true}); else start();
})();

/* Selected work, hybrid cards: "Explore the screens" (products without a case-study page)
   opens the same preview as clicking the screen; and on phones and tablets the floating
   section guide steps aside while the deck is on screen (html.v3-in-work, see v3.css). */
document.querySelectorAll('.workstack').forEach(stack=>{
  stack.addEventListener('click',e=>{
    const b=e.target.closest('[data-wx-open]'); if(!b) return;
    const shot=b.closest('.wcard')?.querySelector('.shot-open');
    if(shot && !shot.disabled) shot.click();
  });
  if(!('IntersectionObserver' in window)) return;
  const root=document.documentElement;
  // the deck and the websites table both carry their own actions; the guide steps aside for either
  const onScreen=new Set();
  const io=new IntersectionObserver(es=>{
    es.forEach(en=>{ if(en.isIntersecting) onScreen.add(en.target); else onScreen.delete(en.target); });
    root.classList.toggle('v3-in-work',onScreen.size>0);
  },{threshold:0});
  [stack,document.getElementById('siteIndex')].filter(Boolean).forEach(el=>io.observe(el));
});

/* Selected work: the front card answers the pointer with a gentle 3D tilt (--tx/--ty on .wcard-in,
   read by v3.css), on top of the scroll-driven deck. Fine pointers only; off for reduced motion
   and "Pause motion". */
document.querySelectorAll('.workstack').forEach(stack=>{
  if(!matchMedia('(hover:hover) and (pointer:fine)').matches) return;
  const reduced=matchMedia('(prefers-reduced-motion:reduce)');
  const root=document.documentElement;
  let raf=0, ev=null, live=null;
  function apply(){
    raf=0; if(!ev) return;
    const inner=ev.target.closest && ev.target.closest('.wcard-in');
    if(live && live!==inner){ live.style.removeProperty('--tx'); live.style.removeProperty('--ty'); }
    live=inner;
    if(!inner || reduced.matches || root.classList.contains('v3-still')) return;
    const r=inner.getBoundingClientRect();
    inner.style.setProperty('--tx',((ev.clientX-r.left)/r.width-.5).toFixed(3));
    inner.style.setProperty('--ty',((ev.clientY-r.top)/r.height-.5).toFixed(3));
  }
  stack.addEventListener('pointermove',e=>{ ev=e; if(!raf) raf=requestAnimationFrame(apply); },{passive:true});
  stack.addEventListener('pointerleave',()=>{ ev=null; if(live){ live.style.removeProperty('--tx'); live.style.removeProperty('--ty'); live=null; } });
});

/* Websites and storefronts: wrap each screenshot in a small browser window (the 3D stage is
   CSS, v3.css) and turn the hovered window toward the pointer via --sx/--sy. */
(function(){
  const grid=document.getElementById('workSites'); if(!grid) return;
  grid.querySelectorAll('.v3-site-open').forEach(btn=>{
    const img=btn.querySelector('img'); if(!img || btn.querySelector('.wx-win')) return;
    const win=document.createElement('span'); win.className='wx-win'; win.setAttribute('aria-hidden','true');
    win.innerHTML='<span class="wx-win-bar"><i></i><i></i><i></i></span><span class="wx-win-view"></span>';
    // lazy loading never fires inside the 3D-transformed window, so these three load up front
    img.loading='eager';
    img.replaceWith(win); win.querySelector('.wx-win-view').appendChild(img);
    if(!matchMedia('(hover:hover) and (pointer:fine)').matches) return;
    btn.addEventListener('pointermove',e=>{
      if(document.documentElement.classList.contains('v3-still')) return;
      const r=btn.getBoundingClientRect();
      btn.style.setProperty('--sx',((e.clientX-r.left)/r.width-.5).toFixed(3));
      btn.style.setProperty('--sy',((e.clientY-r.top)/r.height-.5).toFixed(3));
    },{passive:true});
    btn.addEventListener('pointerleave',()=>{ btn.style.removeProperty('--sx'); btn.style.removeProperty('--sy'); });
  });
})();

/* Hero intro, last step: the painting is shown clean first, then the dither "develops" over it like a
   print coming up: the blend runs clean -> dithered while the dots step down from chunky to fine
   (9 -> 6 -> 4 -> 3 units). Drives the #hsDither / #hsDitherLight filters made by tools/v3/hero_dawn.py.
   Without motion (reduced motion, Pause motion) the filters keep their markup values: the finished print. */
(function(){
  const scene=document.querySelector('.hs-scene'); if(!scene) return;
  if(matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  if(document.documentElement.classList.contains('v3-still')) return;
  let saved=null; try{ saved=localStorage.getItem('motion'); }catch(e){}
  if(saved==='still') return;
  const parts=['hsDither','hsDitherLight'].map(id=>({mix:document.getElementById(id+'Mix'),img:document.getElementById(id+'Img')})).filter(p=>p.mix&&p.img);
  if(!parts.length) return;
  const START=3800, DUR=1300;                       // ms from page start; the brushes finish around 3.8s
  let t0=Infinity; v3Scene.then(t=>{ t0=t; });
  const ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
  let lastCell=0;
  function set(t,cell){
    parts.forEach(p=>{
      p.mix.setAttribute('k2',(1-t).toFixed(3)); p.mix.setAttribute('k3',t.toFixed(3));
      if(cell!==lastCell){ p.img.setAttribute('width',cell*4); p.img.setAttribute('height',cell*4); }
    });
    lastCell=cell;
  }
  if(document.documentElement.classList.contains('v3-seen')) return;   // finished print from the markup
  let skipped=false;
  document.addEventListener('v3:intro-skip',()=>{ skipped=true; },{once:true});
  set(0,9);
  function frame(now){
    if(skipped){ set(1,3); return; }
    const p=Math.min(1,Math.max(0,(now-t0-START)/DUR));
    if(now-t0>=START){
      const cell=p<.3?9:p<.55?6:p<.8?4:3;
      set(ease(p),cell);
    }
    if(p<1) requestAnimationFrame(frame); else set(1,3);
  }
  v3Scene.then(()=>requestAnimationFrame(frame));
})();

/* Hero intro order: sketch -> painted scenery -> dither print -> THEN the hero content.
   html.v3-intro (set in <head>, first visit of the session, motion allowed) holds the hero copy;
   at RELEASE it gets .v3-intro-done and 'v3:intro-done' fires (hero-profile.js starts the headline).
   Any scroll, click, tap or key during the intro skips it: the scene jumps to its finished state
   and the content comes in straight away. It plays on every page load. */
(function(){
  const root=document.documentElement;
  if(!root.classList.contains('v3-intro')) return;
  const RELEASE=4500;                          // ms on the scene clock; lands as the dither finishes developing
  let done=false;
  function release(){
    if(done) return; done=true;
    root.classList.add('v3-intro-done');
    document.dispatchEvent(new CustomEvent('v3:intro-done'));
    ['wheel','touchstart','keydown','pointerdown'].forEach(t=>window.removeEventListener(t,skip,true));
  }
  function skip(){
    if(done) return;
    root.classList.add('v3-seen');           // CSS fast-forwards the scene's one-off animations
    document.dispatchEvent(new CustomEvent('v3:intro-skip'));
    release();
  }
  ['wheel','touchstart','keydown','pointerdown'].forEach(t=>window.addEventListener(t,skip,{capture:true,passive:true}));
  // the timer counts from navigation start, the same clock the scene's CSS animations use
  v3Scene.then(t=>setTimeout(release,Math.max(0,t+RELEASE-document.timeline.currentTime)));
  setTimeout(release,10000);                 // safety net: never hold the copy longer than this
})();
