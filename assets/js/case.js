/* case.js — interactions for the case-study pages.
   Everything is progressive: without JS the pages read top to bottom with every panel's
   content in the markup; with reduced motion, animations jump straight to their end state. */
(function(){
  const doc=document.documentElement;
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  doc.classList.add('cs-js');
  const $$=(s,r=document)=>[...r.querySelectorAll(s)];
  const money=n=>'$'+Math.round(n).toLocaleString('en-US');

  /* ---------- theme toggle (same storage key as the portfolio) ---------- */
  const tt=document.getElementById('themeToggle'), meta=document.querySelector('meta[name="theme-color"]');
  if(tt){
    const label=()=>tt.setAttribute('aria-label',doc.getAttribute('data-theme')==='light'?'Switch to dark mode':'Switch to light mode');
    label();
    tt.addEventListener('click',()=>{
      const next=doc.getAttribute('data-theme')==='light'?'dark':'light';
      doc.setAttribute('data-theme',next);
      if(meta) meta.content=next==='light'?'#F4F7FB':'#05080D';
      try{ localStorage.setItem('theme',next); }catch(e){}
      label();
    });
  }

  /* ---------- scroll progress ---------- */
  const bar=document.querySelector('.cs-progress');
  if(bar){
    let tick=false;
    const set=()=>{ tick=false; const h=doc.scrollHeight-innerHeight; bar.style.transform='scaleX('+(h>0?scrollY/h:0)+')'; };
    addEventListener('scroll',()=>{ if(!tick){ tick=true; requestAnimationFrame(set); } },{passive:true}); set();
  }

  /* ---------- reveal + count-up when in view ---------- */
  const counters=$$('[data-count]');
  function countUp(el){
    const end=parseFloat(el.dataset.count), pre=el.dataset.pre||'', suf=el.dataset.suf||'', dec=+(el.dataset.dec||0);
    const fmt=v=>pre+(dec?v.toFixed(dec):Math.round(v).toLocaleString('en-US'))+suf;
    if(reduce){ el.textContent=fmt(end); return; }
    const t0=performance.now(), dur=1400;
    const step=t=>{ const k=Math.min(1,(t-t0)/dur), e=1-Math.pow(1-k,3); el.textContent=fmt(end*e); if(k<1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  }
  if('IntersectionObserver' in window){
    const io=new IntersectionObserver(es=>es.forEach(en=>{
      if(!en.isIntersecting) return;
      const el=en.target; io.unobserve(el);
      if(el.hasAttribute('data-count')) countUp(el); else el.classList.add('is-in');
      if(el.hasAttribute('data-grow')) $$('.cx-fill[data-w]',el).forEach(f=>f.style.setProperty('--w',f.dataset.w));
    }),{threshold:.2,rootMargin:'0px 0px -6% 0px'});
    $$('.cs-rv,[data-grow]').forEach(el=>io.observe(el));
    counters.forEach(el=>io.observe(el));
  }else{
    $$('.cs-rv').forEach(el=>el.classList.add('is-in'));
    $$('.cx-fill[data-w]').forEach(f=>f.style.setProperty('--w',f.dataset.w));
  }

  /* ---------- tabs: [data-tabs] with role=tab buttons and role=tabpanel panels ---------- */
  function tabs(root,onChange){
    const list=root.querySelector('[role="tablist"]'); if(!list) return;
    const ts=$$('[role="tab"]',list);
    const select=(t,focus)=>{
      ts.forEach(x=>{ const on=x===t; x.setAttribute('aria-selected',on); x.tabIndex=on?0:-1;
        const p=document.getElementById(x.getAttribute('aria-controls')); if(p) p.hidden=!on; });
      if(focus) t.focus();
      if(onChange) onChange(ts.indexOf(t),t);
    };
    ts.forEach((t,i)=>{
      t.addEventListener('click',()=>select(t));
      t.addEventListener('keydown',e=>{
        const k=e.key; let j=-1;
        if(k==='ArrowRight'||k==='ArrowDown') j=(i+1)%ts.length;
        else if(k==='ArrowLeft'||k==='ArrowUp') j=(i-1+ts.length)%ts.length;
        else if(k==='Home') j=0; else if(k==='End') j=ts.length-1;
        if(j>=0){ e.preventDefault(); select(ts[j],true); }
      });
    });
    select(ts.find(t=>t.getAttribute('aria-selected')==='true')||ts[0]);
    return select;
  }
  $$('[data-tabs]').forEach(root=>{
    const meter=root.querySelector('.bc-meter-dot');
    tabs(root,(i,t)=>{
      if(meter){ const n=$$('[role="tab"]',root).length; meter.style.setProperty('--at',((i+.5)/n*100)+'%'); }
      const c=root.querySelector('[data-ring-centre]'); if(c) c.textContent=t.dataset.centre||'';
    });
  });

  /* ---------- hotspots: .cx-pin[data-n] ↔ .cx-notes li[data-n] inside one [data-pins] ---------- */
  $$('[data-pins]').forEach(root=>{
    const pins=$$('.cx-pin',root), notes=$$('.cx-notes li',root);
    const on=n=>{
      pins.forEach(p=>{ const a=p.dataset.n===n; p.classList.toggle('is-on',a); p.setAttribute('aria-pressed',a); });
      notes.forEach(li=>li.classList.toggle('is-on',li.dataset.n===n));
    };
    pins.forEach(p=>{ p.setAttribute('aria-pressed','false'); p.addEventListener('click',()=>on(p.dataset.n)); p.addEventListener('mouseenter',()=>on(p.dataset.n)); });
    notes.forEach(li=>li.addEventListener('mouseenter',()=>on(li.dataset.n)));
  });

  /* ---------- pointer parallax for the hero collage ---------- */
  const tilt=document.querySelector('[data-tilt]');
  if(tilt && !reduce && matchMedia('(hover:hover) and (pointer:fine)').matches){
    const hero=tilt.closest('section')||tilt;
    hero.addEventListener('pointermove',e=>{
      const r=hero.getBoundingClientRect();
      tilt.style.setProperty('--px',((e.clientX-r.left)/r.width-.5).toFixed(3));
      tilt.style.setProperty('--py',((e.clientY-r.top)/r.height-.5).toFixed(3));
    });
  }

  /* ---------- before / after compare: a native range input drives the split ---------- */
  $$('[data-compare]').forEach(root=>{
    const r=root.querySelector('input[type="range"]');
    const set=()=>{ root.style.setProperty('--pos',r.value+'%'); r.setAttribute('aria-valuetext',r.value<35?'Mostly before':r.value>65?'Mostly after':'Half and half'); };
    r.addEventListener('input',set); set();
    // a one-time nudge so people see it moves (skipped for reduced motion)
    if(!reduce && 'IntersectionObserver' in window){
      const io=new IntersectionObserver(es=>{ if(!es[0].isIntersecting) return; io.disconnect();
        const seq=[50,30,70,50]; let i=0; const step=()=>{ if(i>=seq.length||root.dataset.touched) return; r.value=seq[i++]; set(); setTimeout(step,450); }; setTimeout(step,400);
      },{threshold:.5});
      io.observe(root);
      r.addEventListener('pointerdown',()=>root.dataset.touched=1,{once:true});
      r.addEventListener('keydown',()=>root.dataset.touched=1,{once:true});
    }
  });

  /* ---------- strip of screens: moves only as the page scrolls ---------- */
  const strips=$$('[data-strip]');
  if(strips.length && !reduce){
    let ticking=false;
    const move=()=>{ ticking=false;
      strips.forEach(s=>{ const r=s.getBoundingClientRect(); if(r.bottom<0||r.top>innerHeight) return;
        const k=(innerHeight-r.top)/(innerHeight+r.height);           // 0 → 1 while it crosses the screen
        $$('.cs-strip-row',s).forEach((row,i)=>{ const span=row.scrollWidth-s.clientWidth; const t=i%2?1-k:k; row.style.transform='translateX('+(-span*Math.max(0,Math.min(1,t)))+'px)'; });
      });
    };
    addEventListener('scroll',()=>{ if(!ticking){ ticking=true; requestAnimationFrame(move); } },{passive:true}); move();
  }

  /* ---------- stagger: pins pop in turn, brief steps slide in turn ---------- */
  $$('.dz-vis').forEach(v=>$$('.cx-pin',v).forEach((p,i)=>p.style.setProperty('--pi',i)));
  $$('.cs-bf-steps').forEach(o=>$$('li',o).forEach((li,i)=>li.style.setProperty('--si',i)));

  /* ---------- chapter rail: one dot per section, built from what each section already says ---------- */
  const main=document.getElementById('main');
  const chapters=main?$$(':scope > section',main):[];
  if(chapters.length>3 && 'IntersectionObserver' in window){
    const clean=t=>(t||'').replace(/[◆↓]/g,'').split('·')[0].trim();
    const items=chapters.map((sec,i)=>{
      let num='', label='';
      if(sec.classList.contains('cs-hero')) label='Intro';
      else if(sec.classList.contains('dz')){ num=(sec.querySelector('.dz-n')||{}).textContent||''; label=(sec.querySelector('h3')||{}).textContent||''; }
      else label=clean((sec.querySelector(':scope > .wrap .eyebrow, :scope > .wrap > .cs-center .eyebrow, .eyebrow')||{}).textContent)||sec.getAttribute('aria-label')||'';
      if(!sec.id) sec.id='ch-'+(i+1);
      return {sec,num:num.trim(),label:label.trim()};
    }).filter(x=>x.label);
    const nav=document.createElement('nav');
    nav.className='cs-rail'; nav.setAttribute('aria-label','Chapters');
    nav.innerHTML='<ol>'+items.map(x=>'<li><a href="#'+x.sec.id+'"><i aria-hidden="true"></i><span>'+(x.num?'<b>'+x.num+'</b>':'')+x.label+'</span></a></li>').join('')+'</ol>';
    document.body.appendChild(nav);
    const links=$$('a',nav), ol=nav.querySelector('ol');
    const setOn=k=>{
      links.forEach((a,i)=>{ a.classList.toggle('is-on',i===k); a.classList.toggle('is-past',i<k); if(i===k) a.setAttribute('aria-current','location'); else a.removeAttribute('aria-current'); });
      ol.style.setProperty('--rp',items.length>1?k/(items.length-1):0);
      nav.classList.toggle('is-shown',k>0);
    };
    const io=new IntersectionObserver(es=>es.forEach(en=>{ if(en.isIntersecting){ const k=items.findIndex(x=>x.sec===en.target); if(k>=0) setOn(k); } }),{rootMargin:'-45% 0px -54% 0px'});
    items.forEach(x=>io.observe(x.sec));
    setOn(0);
  }

  /* ---------- depth: each decision's screen drifts a little against the scroll ---------- */
  const vis=$$('.dz-vis');
  if(vis.length && !reduce && matchMedia('(min-width:981px)').matches){
    let ticking=false;
    const drift=()=>{ ticking=false;
      vis.forEach(v=>{ const r=v.getBoundingClientRect(); if(r.bottom<-200||r.top>innerHeight+200) return;
        const k=(r.top+r.height/2-innerHeight/2)/innerHeight;        // -1 above centre … 1 below
        v.style.setProperty('--par',(Math.max(-1,Math.min(1,k))*-28).toFixed(1)); });
    };
    addEventListener('scroll',()=>{ if(!ticking){ ticking=true; requestAnimationFrame(drift); } },{passive:true}); drift();
  }

  /* ---------- BRIGHTCONE: agent run simulator ---------- */
  $$('[data-runsim]').forEach(root=>{
    const btn=root.querySelector('[data-run]'), fail=root.querySelector('[data-fail]');
    const states=$$('.bc-states li',root), body=root.querySelector('.bc-agent-body'), badge=root.querySelector('.bc-badge'), live=root.querySelector('[data-live]');
    const timers=[]; const later=(fn,ms)=>timers.push(setTimeout(fn,reduce?0:ms));
    const show=(key,badgeTxt,cls,html)=>{
      const idx=states.findIndex(s=>s.dataset.s===key);
      states.forEach((s,i)=>{ s.classList.toggle('is-now',i===idx); s.classList.toggle('is-done',i<idx && !s.hidden); });
      badge.textContent=badgeTxt; badge.className='bc-badge '+cls; body.innerHTML=html;
      if(live) live.textContent='Agent state: '+badgeTxt+'.';
    };
    const answer='Two laptop requests from Engineering are waiting on approval, and one monitor ticket has passed its 12-hour first-response target. I’ve routed the monitor ticket to IT Hardware.';
    function run(){
      timers.splice(0).forEach(clearTimeout);
      const bad=fail&&fail.checked;
      states.forEach(s=>{ if(s.dataset.alt) s.hidden=s.dataset.alt!==(bad?'bad':'ok'); });
      btn.disabled=true;
      show('running','Running','run','<div class="step"><span class="spin" aria-hidden="true"></span>Reading 14 open tickets from Helpdesk…</div>');
      later(()=>show('running','Running','run','<div class="step"><span class="spin" aria-hidden="true"></span>Checking SLA timers and approval queues…</div>'),900);
      if(bad){
        later(()=>show('failed','Failed','bad','<p><b>The Helpdesk connection timed out.</b> No tickets were changed.</p><p style="margin-top:8px">Nothing is hidden: the run is logged with its error, and nothing half-finished is left behind.</p>'),2000);
        later(()=>{ show('handed','Handed to a person','bad','<p>Assigned to <b>Santharao, IT on-call</b> with the run log and the last good state attached.</p><span class="bc-src">Run #4127 · error log</span>'); btn.disabled=false; btn.textContent='Run again'; },3300);
        return;
      }
      later(()=>{
        show('streaming','Streaming','run','<p class="bc-caret" data-type></p>');
        const p=body.querySelector('[data-type]');
        if(reduce){ p.textContent=answer; return; }
        let i=0; const words=answer.split(' ');
        const type=()=>{ i++; p.textContent=words.slice(0,i).join(' '); if(i<words.length) timers.push(setTimeout(type,55)); };
        type();
      },2000);
      later(()=>{ show('settled','Settled','ok','<p>'+answer+'</p><span class="bc-src">BC-124 · Laptop request</span><span class="bc-src">BC-65 · Laptop request</span><span class="bc-src">BC-325 · Monitor, SLA passed</span>'); btn.disabled=false; btn.textContent='Run again'; },2000+answer.split(' ').length*55+400);
    }
    btn.addEventListener('click',run);
  });

  /* ---------- FORMULARY: conversion simulator ---------- */
  $$('[data-convsim]').forEach(root=>{
    const r=root.querySelector('input[type="range"]'), units=+root.dataset.units, from=+root.dataset.from, to=+root.dataset.to;
    const pct=root.querySelector('[data-pct]'), save=root.querySelector('[data-save]'), now=root.querySelector('[data-now]'), next=root.querySelector('[data-next]');
    const a=root.querySelector('.fiq-split .a'), b=root.querySelector('.fiq-split .b');
    const upd=()=>{
      const p=r.value/100, cur=units*from, nw=units*((1-p)*from+p*to);
      pct.textContent=r.value+'%'; save.textContent=money(cur-nw); now.textContent=money(cur); next.textContent=money(nw);
      a.style.flexBasis=(100-r.value)+'%'; b.style.flexBasis=r.value+'%';
      a.textContent=r.value<90?'Brand '+(100-r.value)+'%':''; b.textContent=r.value>10?'Biosimilar '+r.value+'%':'';
      r.setAttribute('aria-valuetext',r.value+'% switched, saving '+money(cur-nw)+' a quarter');
    };
    r.addEventListener('input',upd); upd();
  });

  /* ---------- FORMULARY: ranking lenses (re-sort with a FLIP animation) ---------- */
  $$('[data-lens]').forEach(root=>{
    const list=root.querySelector('.fiq-rank'), btns=$$('[data-key]',root), verdict=root.querySelector('[data-verdict]');
    const sorters={margin:(x,y)=>y.dataset.margin-x.dataset.margin, pct:(x,y)=>y.dataset.pct-x.dataset.pct, cost:(x,y)=>x.dataset.cost-y.dataset.cost};
    const names={margin:'best margin',pct:'highest % margin',cost:'lowest cost'};
    function apply(key){
      btns.forEach(b=>b.setAttribute('aria-pressed',b.dataset.key===key));
      const items=$$('li',list), first=new Map(items.map(li=>[li,li.getBoundingClientRect().top]));
      items.sort(sorters[key]).forEach((li,i)=>{ list.appendChild(li); li.classList.toggle('is-top',i===0); li.querySelector('.pos').textContent=i+1;
        $$('[data-col]',li).forEach(s=>s.classList.toggle('is-key',s.dataset.col===key)); });
      if(!reduce) items.forEach(li=>{ const dy=first.get(li)-li.getBoundingClientRect().top; if(dy){ li.animate([{transform:'translateY('+dy+'px)'},{transform:'none'}],{duration:450,easing:'cubic-bezier(.22,.61,.36,1)'}); } });
      const top=list.querySelector('li'); verdict.textContent='By '+names[key]+', '+top.querySelector('b').textContent+' wins.';
    }
    btns.forEach(b=>b.addEventListener('click',()=>apply(b.dataset.key)));
    apply('margin');
  });

  /* ---------- VERIDX: verification checklist ---------- */
  $$('[data-checklist]').forEach(root=>{
    const boxes=$$('input[type="checkbox"]',root), out=root.querySelector('.vx-ready'), txt=root.querySelector('[data-ready]');
    const upd=()=>{
      const n=boxes.filter(b=>b.checked).length, all=n===boxes.length;
      out.style.setProperty('--p',n/boxes.length*100); out.classList.toggle('is-done',all);
      txt.textContent=all?'Checked against the record. Ready for counsel to rely on.':n+' of '+boxes.length+' checks done. Not ready to rely on yet.';
    };
    boxes.forEach(b=>b.addEventListener('change',upd)); upd();
  });

  /* ---------- VERIDX: role switcher over the capability matrix ---------- */
  $$('[data-roles]').forEach(root=>{
    const radios=$$('input[type="radio"]',root), cells=$$('[data-col]',root), note=root.querySelector('[data-role-note]');
    const upd=()=>{
      const r=radios.find(x=>x.checked); if(!r) return;
      cells.forEach(c=>{ const on=c.dataset.col===r.value; c.classList.toggle('is-col',on); c.classList.toggle('is-dim',!on); });
      note.textContent=r.dataset.note;
    };
    radios.forEach(x=>x.addEventListener('change',upd)); upd();
  });
})();
