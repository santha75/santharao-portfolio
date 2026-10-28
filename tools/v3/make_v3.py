# Builds index-v3.html and assets/js/main-v3.js from the current index.html and
# main.js. The originals are only read, never written.
import json, os, re, sys

ROOT = r'D:\santharao-portfolio'
os.chdir(ROOT)
imgmap = json.load(open(sys.argv[1]))
NL = chr(13) + chr(10)
SITE = 'https://santha75.github.io/santharao-portfolio/'
EMAIL = 'san.nowpada@gmail.com'

def rep(s, old, new, count=1):
    n = s.count(old)
    assert n == count, f'expected {count}x, found {n}x: {old[:90]!r}'
    return s.replace(old, new)

def swap_images(s):
    for old in sorted(imgmap, key=len, reverse=True):
        s = s.replace(old, imgmap[old])
    return s

COPY_SVG = ('<svg class="v3-ic-copy" viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/>'
            '<path d="M5 15V5a1 1 0 0 1 1-1h10"/></svg>'
            '<svg class="v3-ic-done" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>')

# ---------------------------------------------------------------- page
html = open('index.html', encoding='utf-8', newline='').read()

# head: title, description, social preview, canonical, structured data
html = rep(html, '<title>Santharao Nowpada — UI/UX Designer</title>',
           '<title>Santharao Nowpada — Senior UI/UX Designer · AI &amp; B2B SaaS</title>')
html = rep(html, 'developer platforms, and I build the front end myself.">',
           'developer platforms, and I build the front end myself. Open to Senior / Lead roles and freelance projects.">')
html = rep(html, '<!-- Open Graph / social preview. Replace og:url and og:image with your live URLs once hosted. -->',
           '<!-- Open Graph / social preview -->')
html = rep(html, '<meta property="og:url" content="https://your-domain.com/">',
           f'<link rel="canonical" href="{SITE}">' + NL + f'<meta property="og:url" content="{SITE}">')
html = rep(html, '<meta property="og:image" content="https://your-domain.com/og-image.png">',
           f'<meta property="og:image" content="{SITE}assets/img/v3/og-image.png">' + NL +
           '<meta property="og:image:width" content="1200">' + NL +
           '<meta property="og:image:height" content="630">' + NL +
           '<meta property="og:image:alt" content="Santharao Nowpada, Senior UI/UX Designer — AI and B2B SaaS products people trust">')
html = rep(html, '<meta name="twitter:image" content="https://your-domain.com/og-image.png">',
           f'<meta name="twitter:image" content="{SITE}assets/img/v3/og-image.png">')
person = {
    '@context': 'https://schema.org', '@type': 'Person',
    'name': 'Santharao Nowpada', 'jobTitle': 'Senior UI/UX Designer',
    'url': SITE, 'image': SITE + 'assets/img/v3/profile-portrait-hd.webp',
    'email': 'mailto:' + EMAIL,
    'address': {'@type': 'PostalAddress', 'addressLocality': 'Hyderabad', 'addressRegion': 'Telangana', 'addressCountry': 'IN'},
    'sameAs': ['https://www.linkedin.com/in/santharao-nowpada', 'https://behance.net/santha75'],
    'knowsAbout': ['UI/UX design', 'Product design', 'Enterprise B2B SaaS', 'AI product design',
                   'Clinical decision support', 'Design systems', 'Front-end development'],
}
html = rep(html, '<link rel="stylesheet" href="assets/css/theme-light.css">',
           '<link rel="stylesheet" href="assets/css/theme-light.css">' + NL +
           '<link rel="stylesheet" href="assets/css/v3.css">' + NL +
           '<script type="application/ld+json">' + json.dumps(person, ensure_ascii=False) + '</script>')

# skip link
html = rep(html, '<body>' + NL, '<body>' + NL + '<a class="v3-skip" href="#work">Skip to selected work</a>' + NL)

# one role level everywhere, freelance said out loud
html = rep(html, '<span class="live" aria-hidden="true"></span>Open to Lead / Principal roles</span>',
           '<span class="live" aria-hidden="true"></span><span class="v3-av-full">Open to Senior / Lead roles &middot; Freelance</span>'
           '<span class="v3-av-short">Senior / Lead &middot; Freelance</span></span>')
html = rep(html, '<i aria-hidden="true"></i>Open to Senior &amp; Principal roles</span>',
           '<i aria-hidden="true"></i>Open to Senior / Lead roles &amp; freelance</span>')
html = rep(html, '<p>Senior, Lead and Principal UI/UX Designer roles at AI-first and enterprise-SaaS companies — ideally where design owns outcomes, not just screens. Open to full-time and select consulting.</p>',
           '<p>Senior and Lead UI/UX Designer roles at AI-first and enterprise-SaaS companies — ideally where design owns outcomes, not just screens. I also take on freelance projects: product UX, design systems and front-end builds. Email <a href="mailto:' + EMAIL + '">' + EMAIL + '</a>.</p>')
html = rep(html, 'I’m exploring senior &amp; principal design roles and select consulting.',
           'I’m exploring senior and lead design roles, and taking on freelance projects.')

# hero: copy-email button beside "Get in touch"
hero_mail = re.search(r'(\n\s*)(<a class="btn btn-ghost" href="mailto:' + re.escape(EMAIL) + r'">.*?Get in touch</a>)', html)
assert hero_mail and html.count(hero_mail.group(2)) >= 1
start = html.index('<div class="hero-actions reveal">')
i = html.index(hero_mail.group(2), start)
j = i + len(hero_mail.group(2))
html = html[:j] + NL + '          <button class="btn btn-ghost v3-copy" type="button" data-copy="' + EMAIL + '" aria-label="Copy email address">' + COPY_SVG + '</button>' + html[j:]

# case-study screens: no developer instructions while a screen loads, honest message if it fails
ph = re.compile(r'<div class="shot-ph"><span class="shot-ph-chip">Screen placeholder</span><span class="shot-ph-file">[^<]*</span><span class="shot-ph-hint">[^<]*</span></div>')
html, n = ph.subn('<div class="shot-ph" aria-hidden="true"><span class="shot-ph-chip">Loading preview</span>'
                  '<span class="v3-ph-fail">Preview unavailable — visit the live site</span></div>', html)
assert n == 9, n
html, n = re.subn(r'(<img class="shot-img"[^>]*?) onerror="this.remove\(\)"',
                  r'''\1 onerror="this.parentNode.classList.add('is-failed');this.remove()"''', html)
assert n == 9, n

# two freelance cards (2026), built from the Veridx card so the structure matches the other nine.
# Not live yet, so no "Visit website": the footer names the client and says the work is in progress.
va = html.index('<article class="wcard" id="w-veridx"')
TPL = html[va:html.index('</article>', va) + len('</article>')]

def sub1(s, pattern, new):
    out, n = re.subn(pattern, lambda m: new, s, count=1, flags=re.S)
    assert n == 1, pattern
    return out

def card(cid, i, domain, role, name, subt, summary, token, word, outcome, scope, client, url, shot, alt):
    c = TPL
    c = rep(c, 'id="w-veridx" style="--i:5" data-i="5"', f'id="{cid}" style="--i:{i}" data-i="{i}"')
    c = rep(c, '<span class="domain">AI Legal-Tech</span>', f'<span class="domain">{domain}</span>')
    c = rep(c, '<span class="wcard-role-k">Role</span>Product UX</span>', f'<span class="wcard-role-k">Role</span>{role}</span>')
    c = rep(c, '<h3>Veridx.ai <span class="wcard-sub">Plaintiff Attorney Portal</span></h3>', f'<h3>{name} <span class="wcard-sub">{subt}</span></h3>')
    c = sub1(c, r'<p class="wcard-summary">.*?</p>', f'<p class="wcard-summary">{summary}</p>')
    c = rep(c, '<strong class="wcard-outcome-n is-word">Traceable</strong>',
            f'<strong class="wcard-outcome-n{" is-word" if word else ""}">{token}</strong>')
    c = sub1(c, r'<div class="wcard-outcome-t"><span>Outcome</span><p>.*?</p></div>',
             f'<div class="wcard-outcome-t"><span>Outcome</span><p>{outcome}</p></div>')
    c = sub1(c, r'<div><dt>Scope</dt><dd>.*?</dd></div>', f'<div><dt>Scope</dt><dd>{scope}</dd></div>')
    c = sub1(c, r'<div class="wcard-brand">.*?</div>',
             f'<div class="wcard-brand"><span class="wcard-brand-k"><i aria-hidden="true"></i>Client</span>'
             f'<span class="v3-brand-name">{client}</span></div>')
    c = sub1(c, r'<a class="wcard-link".*?</a>', '<span class="v3-status">In progress · 2026</span>')
    c = sub1(c, r'aria-label="Explore screen: [^"]*"', f'aria-label="Explore screen: {name} — {subt}"')
    c = rep(c, '<span class="shot-url">veridx.ai/workspace</span>', f'<span class="shot-url">{url}</span>')
    c = sub1(c, r'<img class="shot-img" src="[^"]*" alt="[^"]*"', f'<img class="shot-img" src="{shot}" alt="{alt}"')
    return c

FREELANCE = NL + '        ' + card(
    'w-smile', 9, 'Healthcare · Dental practice, US', 'Design + build',
    'Smile Gallery', 'Physiologic Dentistry Website',
    'A site for a Melbourne, Florida practice that explains a whole-bite approach to dentistry in plain language, through the doctor, the technology and patients’ own stories.',
    '1 tap', True,
    'to book an appointment or call the practice, from a header that stays with every section.',
    'Content structure, editorial layout, technology explainer, team, light and dark themes, front end',
    'Smile Gallery', 'smile-gallery · preview', 'assets/img/v3/screens/smile/smile_screen.webp',
    'Smile Gallery website — doctor-led hero, how the practice measures the bite, treatments, technology and team'
) + NL + NL + '        ' + card(
    'w-concrete', 10, 'Architecture · Surface finishes', 'Design + build',
    'Anything Concrete', 'Wall &amp; Floor Finishes Website',
    'A site for a Hyderabad finishes maker that helps architects, builders and homeowners choose a surface, and shows how a real project found its finish.',
    '9', False,
    'finish systems in one picker, walls and floors side by side, so a client can choose before they call.',
    'Finish picker, project story, four-step process, enquiry form with drawing upload, front end',
    'Anything Concrete', 'anythingconcrete · preview', 'assets/img/v3/screens/concrete/concrete_screen.webp',
    'Anything Concrete website — finish picker for walls and floors, a project story, the process and the enquiry form'
)
ra = html.index('<article class="wcard" id="w-refactored"')
rb = html.index('</article>', ra) + len('</article>')
html = html[:rb] + NL + FREELANCE + html[rb:]
html = rep(html, '<li><a href="#w-refactored" data-i="8">Refactored</a></li>',
           '<li><a href="#w-refactored" data-i="8">Refactored</a></li>' + NL +
           '          <li><a href="#w-smile" data-i="9">Smile Gallery</a></li>' + NL +
           '          <li><a href="#w-concrete" data-i="10">Anything Concrete</a></li>')

# ---- credibility: facts confirmed by the user on 2026-10-28 ----
# years: 11+ in-house (MicroPyramid 2013–2024), then independent since Oct 2024
html = rep(html, '<span>UI/UX designer &middot; 11+ years<span class="hero-mobile-reach">',
           '<span>Senior UI/UX designer &middot; 11+ years in-house<span class="hero-mobile-reach">')
html = rep(html, '<div class="hs" style="--i:0"><dt>Years</dt>', '<div class="hs" style="--i:0"><dt>Years in-house</dt>')
html = rep(html, '<p>11+ years on one dial. The hour hand marks',
           '<p>11+ years in-house at MicroPyramid, then two independent years of consulting, part-time leadership and freelance work, all on one dial. The hour hand marks')
html = rep(html, '<span class="pf-role-exp">11+ years</span>', '<span class="pf-role-exp">11+ years in-house · independent since 2024</span>')
# InnPro: designed it (80+ screens), did not code it
html = rep(html, 'Sole UI/UX designer from 0&rarr;1 &middot; IA, interaction flows, reusable UI kit &amp; Figma-to-HTML/CSS handoff.',
           'Sole UI/UX designer from 0&rarr;1 &middot; IA, interaction flows, a reusable UI kit and developer-ready Figma handoff.')
# RunCode is a MicroPyramid product; no Colaberry
html = rep(html, '<img class="wcard-logo" style="--mark-w:114" src="assets/img/logos/colaberry.png" alt="Colaberry"',
           '<img class="wcard-logo" style="--mark-w:225" src="assets/img/logos/micropyramid.svg" alt="MicroPyramid"')
# Recognition: say exactly what it was, and what the role was
html = rep(html, '<p class="rec-sub">Two national nods for products I helped shape — earned for the experience, not just the pixels.</p>',
           '<p class="rec-sub">Two awards for RunCode.io, the developer platform whose UI I led at MicroPyramid.</p>')
html = rep(html, '<p class="rec-desc">Contributed to the product experience for a platform recognised by Telangana IT Minister KTR.</p>',
           '<p class="rec-desc">Recognised by Telangana’s IT Minister, K. T. Rama Rao, for a product whose UI I led.</p>')
html = rep(html, '<span class="rec-issuer">Recognised by<br>Telangana IT Minister · KTR</span>',
           '<span class="rec-issuer">Recognised by<br>Telangana IT Minister · K. T. Rama Rao</span>')
html = rep(html, '<span class="rec-badge">National</span>', '<span class="rec-badge">Telangana</span>')
html = rep(html, '<p class="rec-desc">Helped design the user-centred experiences that contributed to the award.</p>',
           '<p class="rec-desc">Named HackerNoon’s Startup of the Year 2023, with 100,000+ developers on the platform. I led the UI.</p>')
# FAQ 06: point at the published case study
html = rep(html, '<p>Yes — a deeper Brightcone.ai case study is in the works, and there’s more on my Behance. Happy to walk through project specifics and NDA-safe details on a call.</p>',
           '<p>Yes. There are three full case studies: <a href="case-brightcone.html">Brightcone.ai</a>, <a href="case-formulary.html">Formulary IQ</a> and <a href="case-veridx.html">Veridx.ai</a>, each with the problem, six key decisions and their trade-offs. There’s more on my Behance, and I’m happy to walk through any project on a call, including NDA work.</p>')
# the hero's −25% proof is Brightcone's, so it leads to that case study
html = rep(html, '<a class="hero-proof reveal" href="#work">', '<a class="hero-proof reveal" href="case-brightcone.html">')
# Brightcone card: a primary "Read case study" beside "Visit website" (after it, so the
# project preview still picks up the website link as the card's first .wcard-link)
for cid, page in [('w-brightcone', 'case-brightcone.html'), ('w-formulary', 'case-formulary.html'), ('w-veridx', 'case-veridx.html')]:
    bc = html.index(f'id="{cid}"')
    bl = re.compile(r'<a class="wcard-link"[^>]*>.*?</a>', re.S).search(html, bc)
    html = html[:bl.end()] + NL + (f'            <a class="v3-case-link" href="{page}">Read case study'
           '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg></a>') + html[bl.end():]

# ---- scannability: Work = six product cards, then a compact Websites grid ----
PRODUCTS = [('w-brightcone', 'Brightcone'), ('w-formulary', 'Formulary IQ'), ('w-runcode', 'RunCode'),
            ('w-veridx', 'Veridx'), ('w-ezmedtech', 'EzMedTech'), ('w-pietrack', 'PieTrack')]
SITES_W = ['w-redriver', 'w-pulse', 'w-refactored', 'w-smile', 'w-concrete']

def article(cid):
    a = html.rindex('<article', 0, html.index(f'id="{cid}"'))
    return html[a:html.index('</article>', a) + len('</article>')]

blocks = {cid: article(cid) for cid, _ in PRODUCTS}
blocks.update({cid: article(cid) for cid in SITES_W})

def tile(block):
    g = lambda p: re.search(p, block, re.S).group(1).strip()
    cid = g(r'id="([^"]+)"')
    domain = g(r'<span class="domain">(.*?)</span>')
    role = g(r'<span class="wcard-role-k">Role</span>(.*?)</span>')
    name, subt = re.search(r'<h3>(.*?) <span class="wcard-sub">(.*?)</span></h3>', block, re.S).groups()
    summary = g(r'<p class="wcard-summary">(.*?)</p>')
    src, alt = re.search(r'<img class="shot-img" src="([^"]*)" alt="([^"]*)"', block).groups()
    link = re.search(r'<a class="wcard-link".*?</a>', block, re.S)
    status = re.search(r'<span class="v3-status">.*?</span>', block)
    act = link.group(0) if link else status.group(0)
    return NL.join([
        f'          <article class="v3-site" id="{cid}">',
        f'            <button class="v3-site-open" type="button" aria-haspopup="dialog" aria-controls="workLightbox" aria-label="Explore screen: {name} — {subt}">',
        f'              <img class="shot-img" src="{src}" alt="{alt}" loading="lazy" decoding="async">',
        '              <span class="v3-site-hint" aria-hidden="true">Explore screen</span>',
        '            </button>',
        '            <div class="v3-site-copy">',
        f'              <span class="domain">{domain}</span>',
        f'              <h4>{name} <span class="wcard-sub">{subt}</span></h4>',
        f'              <p class="wcard-summary">{summary}</p>',
        f'              <div class="v3-site-foot"><span class="v3-site-role"><span>Role</span>{role}</span>{act}</div>',
        '            </div>',
        '          </article>'])

s0 = html.index('<div class="workstack" id="workstack">') + len('<div class="workstack" id="workstack">')
s1 = html.index('</article>', html.index('id="w-concrete"')) + len('</article>')
stack = ''
for n, (cid, _) in enumerate(PRODUCTS):
    b = re.sub(r'style="--i:\d+" data-i="\d+"', f'style="--i:{n}" data-i="{n}"', blocks[cid], count=1)
    stack += NL + '        ' + b + NL
html = html[:s0] + stack + '      ' + html[s1:]
sites = NL.join([
    '      <div class="v3-sites-head reveal">',
    '        <span class="eyebrow"><span class="dot">◆</span> Websites</span>',
    '        <h3 class="v3-sites-h">Websites and storefronts</h3>',
    '        <p>Brand sites and storefronts for clients in real estate, healthcare, education and architecture, designed and often built by me.</p>',
    '      </div>',
    '      <div class="v3-sites" id="workSites">',
    NL.join(tile(blocks[c]) for c in SITES_W),
    '      </div>'])
k = html.index('<a class="work-more reveal" id="workMore"')
k = html.rindex(NL, 0, html.rindex('<!--', 0, k))
html = html[:k] + NL + sites + html[k:]
nav = NL.join(f'          <li><a href="#{cid}" data-i="{n}">{label}</a></li>' for n, (cid, label) in enumerate(PRODUCTS))
html = sub1(html, r'<ol class="work-nav-list">.*?</ol>', '<ol class="work-nav-list">' + NL + nav + NL + '        </ol>')
assert html.count('class="wcard') - html.count('class="wcard-') == len(PRODUCTS)

# toolkit chips scroll sideways, so keyboard users need to reach them
html = rep(html, '<div class="hud-swap" id="hudTools"><div class="hud-chips"></div></div>',
           '<div class="hud-swap" id="hudTools"><div class="hud-chips" tabindex="0" role="group" aria-label="Toolkit"></div></div>')

# footer becomes a contact strip
foot_old = re.search(r'<footer>\s*<div class="wrap foot">.*?</footer>', html, re.S).group(0)
foot_new = NL.join([
    '<footer>',
    '  <div class="wrap foot">',
    '    <a class="brand" href="#top">',
    '      <img class="mark" src="assets/img/profile-avatar.jpg" alt="" width="26" height="26" decoding="async">',
    '      Santharao Nowpada',
    '    </a>',
    '    <nav class="v3-foot-links" aria-label="Contact">',
    f'      <span class="v3-foot-mail"><a href="mailto:{EMAIL}">{EMAIL}</a><button class="v3-copy" type="button" data-copy="{EMAIL}" aria-label="Copy email address">{COPY_SVG}</button></span>',
    '      <a href="https://www.linkedin.com/in/santharao-nowpada" target="_blank" rel="noopener">LinkedIn<span class="v3-sr"> (opens in a new tab)</span></a>',
    '      <a href="https://behance.net/santha75" target="_blank" rel="noopener">Behance<span class="v3-sr"> (opens in a new tab)</span></a>',
    '      <a href="assets/downloads/Santharao-Nowpada-Senior-UIUX-Designer.pdf" download="Santharao-Nowpada-Senior-UIUX-Designer.pdf">Download CV <span class="v3-tag">PDF</span></a>',
    '    </nav>',
    '    <div class="copy">© 2026 Santharao Nowpada · Senior UI/UX Designer · Hyderabad, India</div>',
    '  </div>',
    '</footer>',
    '<p class="v3-sr" id="v3Status" role="status" aria-live="polite"></p>',
])
html = html.replace(foot_old, foot_new)

# scripts
html = rep(html, '<script src="assets/js/main.js"></script>',
           '<script src="assets/js/main-v3.js"></script>' + NL + '<script src="assets/js/v3.js"></script>')

# links that open a new tab say so
NEWTAB = '<span class="v3-sr"> (opens in a new tab)</span>'
html = rep(html, 'Behance</span><svg class="bi nav-x-go"', 'Behance' + NEWTAB + '</span><svg class="bi nav-x-go"')
hdr_be = re.search(r'<a class="btn btn-ghost" href="https://behance.net/santha75" target="_blank" rel="noopener">.*?Behance</a>', html)
assert hdr_be and html.count(hdr_be.group(0)) == 1
html = html.replace(hdr_be.group(0), hdr_be.group(0)[:-len('</a>')] + NEWTAB + '</a>')

# one "Pause motion" control under the client globe and one in the footer
MOTION = ('<button class="v3-motion" type="button" aria-pressed="false">'
          '<svg class="v3-ic-pause" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5v14m6-14v14"/></svg>'
          '<svg class="v3-ic-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
          '<span>Pause motion</span></button>')
i = html.index('id="hudTools"')
j = html.index('</section>', i)
k = html.rindex('</div>', i, j)            # closes .clients-inner, after the globe band
html = html[:k] + '  <div class="v3-motion-row">' + MOTION + '</div>' + NL + '    ' + html[k:]
html = rep(html, '    <div class="copy">© 2026 Santharao Nowpada · Senior UI/UX Designer · Hyderabad, India</div>',
           '    ' + MOTION + NL + '    <div class="copy">© 2026 Santharao Nowpada · Senior UI/UX Designer · Hyderabad, India</div>')

html = swap_images(html)
assert 'your-domain' not in html and 'Principal' not in html.replace('principal', '')
open('index-v3.html', 'w', encoding='utf-8', newline='').write(html)

# ---------------------------------------------------------------- script
js = open('assets/js/main.js', encoding='utf-8', newline='').read()
js = rep(js, "elTools.innerHTML=`<div class=\"hud-chips\">",
         "elTools.innerHTML=`<div class=\"hud-chips\" tabindex=\"0\" role=\"group\" aria-label=\"Toolkit\">")
# clients strip: the loop copy is hidden from screen readers, and dropped when the row is static
js = rep(js, "const build=()=>SITES.forEach((s,i)=>{", "const build=clone=>SITES.forEach((s,i)=>{")
js = rep(js, "d.className='logo'+(s.logo?' has-mark':'')+(s.logoIcon?' has-icon':''); d.dataset.idx=i;",
         "d.className='logo'+(s.logo?' has-mark':'')+(s.logoIcon?' has-icon':''); d.dataset.idx=i;" + chr(10) +
         "        if(clone) d.setAttribute('aria-hidden','true');")
js = rep(js, "build(); build();                              // two copies → seamless -50% loop",
         "build(false); if(!REDUCE) build(true);       // two copies → seamless -50% loop (one when static)")
# auto-advance stays quiet for screen readers; a deliberate click or arrow key is announced
js = rep(js, "autoTimer=setInterval(()=>{ if(!paused && !document.hidden) selectClient(activeIdx+1); }, 2800);",
         "autoTimer=setInterval(()=>{ if(!paused && !document.hidden && !v3Still()){ if(actEl) actEl.setAttribute('aria-live','off'); selectClient(activeIdx+1); } }, 2800);")
js = rep(js, "d.addEventListener('click',()=>{ paused=true; selectClient(i); });",
         "d.addEventListener('click',()=>{ paused=true; if(actEl) actEl.setAttribute('aria-live','polite'); selectClient(i); });")
js = rep(js, "        selectClient(activeIdx+(e.key==='ArrowLeft'? -1 : 1));",
         "        if(actEl) actEl.setAttribute('aria-live','polite');" + chr(10) +
         "        selectClient(activeIdx+(e.key==='ArrowLeft'? -1 : 1));")
# "Pause motion" holds the globe, the headline word, both phone mock-ups and the testimonials
js = rep(js, "      const dt=Math.min(now-last,50)/1000; last=now;" + chr(10) + "      phase+=dt;",
         "      const dt=Math.min(now-last,50)/1000; last=now;" + chr(10) + "      if(!v3Still()) phase+=dt;")
js = rep(js, "        if(OMEGA_BASE>0){" + chr(10) + "          if(targetYaw!=null",
         "        if(OMEGA_BASE>0 && !v3Still()){" + chr(10) + "          if(targetYaw!=null")
js = rep(js, "        setInterval(()=>{" + chr(10) + "          const ghost=inner.cloneNode(true);",
         "        setInterval(()=>{" + chr(10) + "          if(v3Still()) return;" + chr(10) + "          const ghost=inner.cloneNode(true);")
js = rep(js, "timer=setInterval(()=>show((i+1)%3), i===1?4200:3200);",
         "timer=setInterval(()=>{ if(!v3Still()) show((i+1)%3); }, i===1?4200:3200);")
js = rep(js, "timer=setInterval(()=>show((i+1)%scr.length),4600);",
         "timer=setInterval(()=>{ if(!v3Still()) show((i+1)%scr.length); },4600);")
js = rep(js, "const running=!paused && !keyboardFocus && visible && !document.hidden;",
         "const running=!paused && !keyboardFocus && visible && !document.hidden && !v3Still();")
js = rep(js, "    vio.observe(root);", "    vio.observe(root);" + chr(10) + "    document.addEventListener('v3:motion',schedule);")
# Experience: the 2026 chapter becomes the current freelance practice (R-Clinic + two client sites)
js = rep(js, "{name:'MedOnGo · R-Clinic', span:'2026'}", "{name:'Freelance', span:'2026 – Present'}")
js = rep(js, "{ era:3, mark:'2026', when:'2026'," + chr(10) + "        role:'Consultant', co:'R-Clinic · MedOnGo',"
         + chr(10) + "        thesis:'Care workflows, with nothing in the way.',",
         "{ era:3, mark:'2026', when:'2026 – Present'," + chr(10) + "        role:'Freelance UI/UX Designer', co:'Independent · US and India',"
         + chr(10) + "        thesis:'From brief to browser, for clinics and brands.',")
js = rep(js, "          'Refined UI/UX across consultation, pre- and post-consultation modules for a telehealth platform.'," + chr(10)
         + "          'Improved usability, visual consistency and workflow efficiency for patients and clinicians alike.'",
         "          'Smile Gallery, a physiologic-dentistry practice in Melbourne, Florida: designing and building an editorial site that leads with the doctor, the technology and patient video stories, with booking one tap away.'," + chr(10)
         + "          'Anything Concrete, an architectural finishes brand in Hyderabad: an interactive finish picker across wall and floor systems, project stories, technical specs and an enquiry form that takes drawings.'," + chr(10)
         + "          'R-Clinic (MedOnGo): refined the consultation, pre- and post-consultation flows of a telehealth platform for patients and clinicians.'")

# Experience: InnPro was design only (80+ screens), confirmed 2026-10-28
js = rep(js, "'Converted Figma designs into responsive, pixel-perfect HTML/CSS for InnPro, a cloud hotel-management system — 3 modules, ~48 mobile screens.',",
         "'Designed InnPro, a cloud hotel-management system, from 0→1: three role-based mobile apps for managers, owners and laundry teams, 80+ screens and a reusable UI kit.',")
# clients HUD: RunCode shows as a name (no Colaberry mark); Brightcone loses the unsourced "Decision time"
js = rep(js, "logo:'assets/img/logos/colaberry.png', logoW:114,", "logo:'', logoW:114,")
js = rep(js, "['Decision time','−25%'],", "")
# project preview also opens the Websites tiles (h4 titles, their own open button)
js = rep(js, "const cards=[...document.querySelectorAll('#workstack .wcard')];",
         "const cards=[...document.querySelectorAll('#workstack .wcard, #workSites .v3-site')];")
js = rep(js, "const button=card.querySelector('.shot-open'), source=card.querySelector('.shot-img');",
         "const button=card.querySelector('.shot-open, .v3-site-open'), source=card.querySelector('.shot-img');")
js = rep(js, "      const heading=card.querySelector('h3');", "      const heading=card.querySelector('h3, h4');")

# project preview: cards without a live site (the freelance ones) show no "Visit website"
js = rep(js, "      website.href=sourceLink.href;" + chr(10) + "      website.setAttribute('aria-label',sourceLink.getAttribute('aria-label'));",
         "      website.style.display=sourceLink?'':'none';" + chr(10) +
         "      if(sourceLink){ website.href=sourceLink.href; website.setAttribute('aria-label',sourceLink.getAttribute('aria-label')); }")

# testimonial LinkedIn link opens a new tab
js = rep(js, "qli.innerHTML=LI+' LinkedIn';", "qli.innerHTML=LI+' LinkedIn<span class=\"v3-sr\"> (opens in a new tab)</span>';")

js = ('/* main-v3.js — generated from main.js for index-v3.html: optimised image paths, a focusable toolkit row,' + chr(10) +
      '   screen-reader fixes for the client strip, and the "Pause motion" checks (v3Still). */' + chr(10) +
      "const v3Still=()=>document.documentElement.classList.contains('v3-still');" + chr(10) + swap_images(js))
open('assets/js/main-v3.js', 'w', encoding='utf-8', newline='').write(js)
print('ok', len(html), len(js))
