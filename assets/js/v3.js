/* v3.js — for index-v3.html: copy-email buttons (hero, footer) and the "Pause motion" control.
   The tick shows for four seconds; #v3Status announces results to screen readers. */

/* Pause motion: html.v3-still is read by main-v3.js (v3Still) to hold its JS loops, and
   here every looping CSS animation is paused. One-off entrances are left alone so nothing
   is frozen half-revealed. The choice is remembered per browser. */
(function(){
  const root=document.documentElement;
  const btns=[...document.querySelectorAll('.v3-motion')];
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
