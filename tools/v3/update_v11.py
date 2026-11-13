# Bring index-v3.html and main-v3.js up to date with site_v11 (D:\santha_website\site_v11), 2026-11-12.
# Edits the v3 files in place; every replacement must match exactly once, so drift fails loudly.
# From here on index-v3.html / main-v3.js are edited directly (make_v3.py is frozen at commit 4eebdcb).
import re, sys

ROOT = 'D:/santharao-portfolio/'
html = open(ROOT + 'index-v3.html', encoding='utf-8', newline='').read()
js = open(ROOT + 'assets/js/main-v3.js', encoding='utf-8', newline='').read()
NL = '\n'

def rep(s, old, new, count=1):
    n = s.count(old)
    assert n == count, f'expected {count}x, found {n}x: {old[:100]!r}'
    return s.replace(old, new)

def sub1(s, pattern, new):
    # a replacement that starts with a group reference keeps group 1, the rest is literal text
    if new.startswith('\\g<1>'):
        tail = new[len('\\g<1>'):]
        repl = (lambda m: m.group(1) + tail[:-len('\\g<2>')] + m.group(2)) if tail.endswith('\\g<2>') else (lambda m: m.group(1) + tail)
    else:
        repl = lambda m: new
    out, n = re.subn(pattern, repl, s, count=1, flags=re.S)
    assert n == 1, pattern
    return out

# ---------------------------------------------------------------- title, meta, structured data
TITLE = 'Senior Product &amp; UI/UX Designer'
html = rep(html, '<title>Santharao Nowpada — Senior UI/UX Designer · AI &amp; B2B SaaS</title>',
           f'<title>Santharao Nowpada — {TITLE} · AI &amp; B2B SaaS</title>')
html = sub1(html, r'<meta name="description" content="[^"]*">',
            '<meta name="description" content="Santharao Nowpada, Senior Product &amp; UI/UX Designer in Hyderabad. 13 years designing and building AI and B2B SaaS products: enterprise AI agents, clinical decision support, legal-tech and developer platforms. Open to Senior / Lead roles and freelance projects.">')
html = sub1(html, r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="Santharao Nowpada — {TITLE}">')
html = sub1(html, r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="Santharao Nowpada — {TITLE}">')
html = sub1(html, r'<meta property="og:description" content="[^"]*">',
            '<meta property="og:description" content="I design AI and B2B SaaS products people trust, and I build the front end myself. 13 years, 34 projects, four case studies.">')
html = sub1(html, r'<meta name="twitter:description" content="[^"]*">',
            '<meta name="twitter:description" content="I design AI and B2B SaaS products people trust, and I build the front end myself. 13 years, 34 projects.">')
html = rep(html, '"jobTitle": "Senior UI/UX Designer"', '"jobTitle": "Senior Product & UI/UX Designer"')

# ---------------------------------------------------------------- hero: 13 years explained, 34 projects
html = rep(html, '<span>Senior UI/UX designer &middot; 11+ years in-house<span class="hero-mobile-reach">',
           '<span>Senior product &amp; UI/UX designer &middot; 13 years<span class="hero-mobile-reach">')
html = rep(html, '<div class="hs" style="--i:0"><dt>Years in-house</dt><dd class="hs-n"><span data-count="11">11</span><em>+</em></dd></div>',
           '<div class="hs" style="--i:0"><dt>Years<span class="v3-sr">: 11 in-house, 2 independent</span></dt><dd class="hs-n"><span data-count="13">13</span></dd></div>')
html = rep(html, '<div class="hs" style="--i:1"><dt>Products</dt><dd class="hs-n"><span data-count="12">12</span><em>+</em></dd></div>',
           '<div class="hs" style="--i:1"><dt>Projects</dt><dd class="hs-n"><span data-count="34">34</span></dd></div>')

# ---------------------------------------------------------------- selected work: 6 product cards
va = html.index('<article class="wcard" id="w-veridx"')
TPL = html[va:html.index('</article>', va) + len('</article>')]

def card(cid, i, domain, role, name, subt, summary, token, word, outcome, scope, client, status, url, shot, alt, w, h):
    c = TPL
    c = sub1(c, r'id="w-veridx" style="--i:\d+" data-i="\d+"', f'id="{cid}" style="--i:{i}" data-i="{i}"')
    c = sub1(c, r'<span class="domain">[^<]*</span>', f'<span class="domain">{domain}</span>')
    c = re.sub(r'(<span class="wcard-role-k">Role</span>)[^<]*(</span>)', lambda m: m.group(1) + role + m.group(2), c, count=1)
    c = sub1(c, r'<h3>.*?</h3>', f'<h3>{name} <span class="wcard-sub">{subt}</span></h3>')
    c = sub1(c, r'<p class="wcard-summary">.*?</p>', f'<p class="wcard-summary">{summary}</p>')
    c = sub1(c, r'<strong class="wcard-outcome-n[^"]*">.*?</strong>', f'<strong class="wcard-outcome-n{" is-word" if word else ""}">{token}</strong>')
    c = sub1(c, r'<div class="wcard-outcome-t"><span>Outcome</span><p>.*?</p></div>', f'<div class="wcard-outcome-t"><span>Outcome</span><p>{outcome}</p></div>')
    c = sub1(c, r'<div><dt>Scope</dt><dd>.*?</dd></div>', f'<div><dt>Scope</dt><dd>{scope}</dd></div>')
    c = sub1(c, r'<div class="wcard-brand">.*?</div>', f'<div class="wcard-brand"><span class="wcard-brand-k"><i aria-hidden="true"></i>Client</span><span class="v3-brand-name">{client}</span></div>')
    c = sub1(c, r'<a class="wcard-link".*?</a>', f'<span class="v3-status">{status}</span>')
    c = sub1(c, r'aria-label="Explore screen: [^"]*"', f'aria-label="Explore screen: {name} — {subt}"')
    c = sub1(c, r'<span class="shot-url">[^<]*</span>', f'<span class="shot-url">{url}</span>')
    c = sub1(c, r'<img class="shot-img" src="[^"]*" alt="[^"]*"', f'<img class="shot-img" src="{shot}" alt="{alt}" width="{w}" height="{h}"')
    return c

CINE = card('w-cinenetra', 3, 'Film finance · case study', 'UX review, design + build',
    'Cine Netra', 'Film Finance Console',
    'One trusted view of every film’s money, deals and deadlines, built on the producer’s own Tally books.',
    '16', False, 'pain points fixed, after rating all 28 concept screens Keep, Improve or Rethink.',
    'Screen audit, metrics glossary, decision-first console, six role desks, built in code',
    'Film production house', '7 versions · built 2026', 'cine-netra / premiere briefing',
    'assets/img/v4/cine-netra/v7.webp',
    'Cine Netra Premiere Briefing: the console opens on the answer, cash runway, then the films that need a decision today', 1280, 800)
OC = card('w-onlinecompiler', 4, 'Developer tools · code execution API', 'Design + build',
    'OnlineCompiler.io', 'Product Homepage',
    'Send code, get a verdict: 46 languages and a fresh sandbox for every run.',
    '46', False, 'languages, explained as one request turning into a verdict instead of a feature list.',
    'Product story, homepage, API explainer, language catalogue, front end',
    'OnlineCompiler.io', 'Design + build · 2026', 'onlinecompiler.io',
    'assets/img/v4/online-compiler/final.webp',
    'OnlineCompiler.io homepage: one code request travelling through a sandbox and coming back as a verdict', 1280, 800)

def article(s, cid):
    a = s.rindex('<article', 0, s.index(f'id="{cid}"'))
    return a, s.index('</article>', a) + len('</article>')

for cid in ['w-ezmedtech', 'w-pietrack']:
    a, b = article(html, cid)
    html = html[:a] + html[b:]
a, b = article(html, 'w-veridx')
html = html[:b] + NL + '        ' + CINE + NL + NL + '        ' + OC + html[b:]
# RunCode moves to the end of the stack, after the new cards
a, b = article(html, 'w-runcode')
rc = html[a:b]; html = html[:a] + html[b:]
a, b = article(html, 'w-onlinecompiler')
html = html[:b] + NL + NL + '        ' + rc + html[b:]
ORDER = [('w-brightcone', 'Brightcone'), ('w-formulary', 'Formulary IQ'), ('w-veridx', 'Veridx'),
         ('w-cinenetra', 'Cine Netra'), ('w-onlinecompiler', 'OnlineCompiler'), ('w-runcode', 'RunCode')]
for n, (cid, _) in enumerate(ORDER):
    a, b = article(html, cid)
    html = html[:a] + re.sub(r'style="--i:\d+" data-i="\d+"', f'style="--i:{n}" data-i="{n}"', html[a:b], count=1) + html[b:]
nav = NL.join(f'          <li><a href="#{cid}" data-i="{n}">{label}</a></li>' for n, (cid, label) in enumerate(ORDER))
html = sub1(html, r'<ol class="work-nav-list">.*?</ol>', '<ol class="work-nav-list">' + NL + nav + NL + '        </ol>')
html = rep(html, '<p>A decade turning dense AI output, clinical data, and enterprise workflows into interfaces people trust and use every day.</p>',
           '<p>Four case studies with the decisions behind them, then recent builds. Thirteen years of turning dense AI output, clinical data and enterprise workflows into screens people trust.</p>')

# ---------------------------------------------------------------- websites grid
sa = html.index('<div class="v3-sites" id="workSites">')
def site_tile(slug, domain, name, subt, summary, role, act, src, alt):
    return NL.join([
        f'          <article class="v3-site" id="w-{slug}">',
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
def tile_of(slug):
    a, b = article(html, f'w-{slug}'); return html[a:b]
keep = {s: tile_of(s) for s in ['smile', 'concrete', 'redriver', 'pulse']}
DISC = site_tile('discoveredby', 'AI search visibility · landing pages', 'DiscoveredBy.ai', 'Marketing Site + Docs',
    'See how ChatGPT, Gemini, Perplexity, Grok and Claude talk about your brand. Features, engines and plans come from one source, so pages never disagree.',
    'Site design + build',
    '<a class="wcard-link" href="https://discoveredby.ai/" target="_blank" rel="noopener noreferrer" aria-label="Visit website: DiscoveredBy.ai (opens in a new tab)">Visit website <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg></a>',
    'assets/img/v4/discoveredby/final.webp', 'DiscoveredBy.ai homepage: AI engines and how each one describes a brand')
SKILL = site_tile('theskillsite', 'B2B course marketplace', 'The Skill Site', 'Marketing Site, Two Directions',
    'Course providers list their courses in full detail; organisations find them and enrol their people in bulk. Two visitors, two labelled doors.',
    'UX brief, design + build', '<span class="v3-status">Design + build · 2026</span>',
    'assets/img/v4/theskillsite/s01.webp', 'The Skill Site homepage with separate paths for course providers and organisations')
grid_start = html.index('>', sa) + 1
grid_end =html.rindex('</article>', sa, html.index('<!-- The whole strip is the link', sa)) + len('</article>')
html = html[:grid_start] + NL + NL.join([keep['smile'], keep['concrete'], DISC, SKILL, keep['redriver'], keep['pulse']]) + html[grid_end:]
html = rep(html, '<p>Brand sites and storefronts for clients in real estate, healthcare, education and architecture, designed and often built by me.</p>',
           '<p>Brand sites, product homepages and storefronts for clients in healthcare, AI, education, architecture and real estate, designed and built by me.</p>')

# ---------------------------------------------------------------- all 34 projects index
PROJ = [  # slug, name, kind, year, cats (from site_v11 projects.js), line
 ('brightcone','Brightcone.ai','Enterprise AI platform','2025–26','case ai ds','Agents that show what they did and why, and leave the final call to a person.'),
 ('formulary','Formulary IQ','Clinical decision support','2025–26','case hc ai','Drug spend, savings and alternatives on one screen a pharmacy committee can act on.'),
 ('veridx','Veridx.ai','AI legal-tech','2025','case ai','A case-analysis workspace where every AI action stays linked to its evidence.'),
 ('cine-netra','Cine Netra','Film finance intelligence','2026','case ai','One trusted view of every film’s money, deals and deadlines.'),
 ('online-compiler','OnlineCompiler.io','Code execution API','2026','ai web','Send code, get a verdict: 46 languages, a fresh sandbox every run.'),
 ('smile','The Smile Gallery','Physiologic dentistry website','2026','web hc','A site built to explain the system behind a smile.'),
 ('concrete','Anything Concrete','Architectural finishes website','2026','web ds','Concrete as a design material, with a living style guide.'),
 ('discoveredby','DiscoveredBy.ai','AI search visibility','2026','ai web ds','How ChatGPT, Gemini, Perplexity, Grok and Claude talk about your brand.'),
 ('theskillsite','The Skill Site','B2B course marketplace','2026','web ds','Course providers list courses; organisations enrol people in bulk.'),
 ('runcode','RunCode.io','Cloud developer platform','2020–24','ai web','Signup to a running cloud workspace in one click, for 100,000+ developers.'),
 ('warehouse-os','Warehouse OS','WMS design system','2026','ai ds mob','A design system for people who work standing up: ten roles, three devices.'),
 ('healthxperts','Health Xperts','Clinic platform · web + mobile','2026','hc mob ds','OTP sign-in to prescription to pharmacy, for six roles in three languages.'),
 ('intentport-deck','Intentport pitch deck','Sales presentation','2026','deck ai','A voice sales agent pitched in fifteen slides, with a live demo in the middle.'),
 ('intentport-ds','Concierge design system','Product system deck','2026','deck ds ai','Voice AI explained as a system: understand, guide, refine, hand over.'),
 ('design-systems','Design systems','Five living systems','2026','ds','Every sample is the shipping component. Nothing is a picture of a button.'),
 ('hu2','HU² Treats','Cinematic bakery site','2026','web','A small bakery that feels like a film commercial.'),
 ('rk-group','RK Group','Bilingual business website','2026','web ds','Three businesses, one vision, in English and Telugu.'),
 ('design-atlas','Design Atlas','Living design encyclopedia','2026','ds web','Find any design idea, see it working, use it today: 2,811 live entries.'),
 ('orangecarrot','Orange Carrot Media','Healthcare growth agency','2026','web hc ds','Growth marketing for healthcare, with the proof above the fold.'),
 ('bottlecrm','BottleCRM','Open-source CRM','2026','ai web','Bring the whole team into one CRM. Leave the seat count.'),
 ('rpa','RPA Infotech','Automation · UX audit + redesign','2026','ai web','Automate the routine. Keep the human.'),
 ('redriver','RedRiver One','Real-estate redevelopment','2026','web ds','From opportunity to execution: eight solutions, one outcome.'),
 ('microp','MicroPyramid','AI engineering studio site','2026','ai web','AI agents in production. Software that holds up.'),
 ('santech','SAN TECH','Custom PC brand','2026','web','Built to spec. Proven on the bench.'),
 ('intentport','Intentport','AI website concierge','2026','ai web','An AI concierge that talks with visitors and books the visit.'),
 ('relay-wms','Relay WMS','Warehouse management','2026','ai mob ds','The right information, to the right person, when they need to act.'),
 ('inpharmd-share','InpharmD Share','Secure file sharing','2026','hc ai','Files, folders and people, finally in sync.'),
 ('jansankalp','Jansankalp Foundation','NGO website','2026','web','Five elements, five pillars of care.'),
 ('furrypari','FurryPari','Pet food commerce · mobile','2025','mob web','A pet-food shop for India, prototyped as the reference for a Flutter build.'),
 ('ezmedtech','EzMedTech.ai','Connected care','2025','hc ai','Patient, staff and doctor each get their own queue and a clear next step.'),
 ('innpro','InnPro','Hotel operations · mobile','2024','mob','Three role-based apps on one live inventory.'),
 ('pietrack','PieTrack','Workforce & sales suite','2016–24','ai mob','HR, projects and sales, from a pile of modules into one product.'),
 ('pulse','Pulse Healthcare','Medical supplies store','2019–22','web hc','Department-led browsing, with trust cues through to checkout.'),
 ('refactored','Refactored.ai','Career and skills platform','2019–21','web ai','A platform for learners, organisations and hiring teams.'),
]
assert len(PROJ) == 34
FILTERS = [('all', 'All'), ('case', 'Case studies'), ('ai', 'AI products'), ('hc', 'Healthcare'), ('ds', 'Design systems'),
           ('web', 'Websites'), ('mob', 'Mobile'), ('deck', 'Decks')]
counts = {k: (34 if k == 'all' else sum(k in p[4].split() for p in PROJ)) for k, _ in FILTERS}
chips = NL.join(f'          <button class="v3-chip" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{lab} <span>{counts[k]}</span></button>' for k, lab in FILTERS)
cards = []
for slug, name, kind, year, cats, line in PROJ:
    cards.append(NL.join([
        f'          <article class="v3-site v3-proj" id="p-{slug}" data-cats="{cats}">',
        f'            <button class="v3-site-open" type="button" aria-haspopup="dialog" aria-controls="workLightbox" aria-label="Explore screen: {name} — {kind}">',
        f'              <img class="shot-img" src="assets/img/v4/covers/{slug}.webp" alt="{name}: {line}" loading="lazy" decoding="async">',
        '            </button>',
        '            <div class="v3-site-copy">',
        f'              <span class="domain">{kind} · {year}</span>',
        f'              <h4>{name}' + (' <span class="v3-case-tag">Case study</span>' if 'case' in cats.split() else '') + '</h4>',
        f'              <p class="wcard-summary">{line}</p>',
        '            </div>',
        '          </article>']))
INDEX = NL.join([
    '      <div class="v3-sites-head reveal" id="all-projects">',
    '        <span class="eyebrow"><span class="dot">◆</span> Every project</span>',
    '        <h3 class="v3-sites-h">All 34 projects</h3>',
    '        <p>Products, websites, mobile apps, design systems and decks from 2016 to now. Filter by what you’re hiring for.</p>',
    '      </div>',
    '      <div class="v3-chips" role="group" aria-label="Filter projects">',
    chips,
    '      </div>',
    '      <div class="v3-projs" id="workAll" data-collapsed="true">',
    NL.join(cards),
    '      </div>',
    '      <div class="v3-projs-more"><button class="v3-motion" type="button" id="projMore" aria-controls="workAll" aria-expanded="false">Show all 34 projects</button></div>',
    '      <p class="v3-sr" id="projStatus" role="status" aria-live="polite"></p>'])
k = html.index('<!-- The whole strip is the link')
k = html.rindex(NL, 0, k)
html = html[:k] + NL + INDEX + html[k:]

# ---------------------------------------------------------------- mobile: Health Xperts leads
SVG_PHONE = '<svg class="bi" viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/></svg>'
HX = NL.join([
 '        <!-- ============ Health Xperts ============ -->',
 '        <article class="mob-card mob-card--wide reveal">',
 '          <div class="mob-top">',
 '            <span class="mob-status"><i aria-hidden="true"></i>In progress</span>',
 '            <span class="mob-plat">iOS &middot; Android &middot; staff web</span>',
 '          </div>',
 '          <div class="mob-stage">',
 '            <div class="phone">',
 '              <div class="phone-screen">',
 '                <figure class="pscreen on"><img src="assets/img/v4/healthxperts/patient-today.webp" alt="Health Xperts patient app: today’s doses with after-lunch timing, the next appointment token and the family switcher" loading="lazy" onerror="this.remove()"></figure>',
 '                <figure class="pscreen"><img src="assets/img/v4/healthxperts/patient-family.webp" alt="Health Xperts patient app: one phone managing the whole family’s records" loading="lazy" onerror="this.remove()"></figure>',
 '                <figure class="pscreen"><img src="assets/img/v4/healthxperts/doctor-today.webp" alt="Health Xperts doctor app: today’s patients by token number with the next consult first" loading="lazy" onerror="this.remove()"></figure>',
 '              </div>',
 '            </div>',
 '          </div>',
 '          <div class="mob-switch" role="group" aria-label="Health Xperts &mdash; screens">',
 f'            <button type="button" class="on" aria-pressed="true"  data-cap="Today’s doses, the next token and the family, on one screen.">{SVG_PHONE}Patient</button>',
 f'            <button type="button"           aria-pressed="false" data-cap="One phone manages the whole family’s records.">{SVG_PHONE}Family</button>',
 f'            <button type="button"           aria-pressed="false" data-cap="The doctor’s day, by token number, next consult first.">{SVG_PHONE}Doctor</button>',
 '          </div>',
 '          <p class="mob-cap">Today’s doses, the next token and the family, on one screen.</p>',
 '          <div class="mob-copy">',
 '            <span class="domain">Healthcare &middot; Clinic platform</span>',
 '            <div class="mob-name">',
 '              <h3>Health Xperts</h3>',
 '              <span class="mob-tagline">Patient and doctor apps</span>',
 '            </div>',
 '            <p class="mob-lede">OTP sign-in to prescription to pharmacy, redesigned for six roles and three languages.</p>',
 '            <dl class="mob-pm">',
 '              <div><dt>Need</dt><dd>155 staff screens across five roles had been built feature by feature, with nothing tying them together.</dd></div>',
 '              <div><dt>Design</dt><dd>Designed for an Indian clinic: token numbers, “after lunch” dose windows, UPI or pay at the clinic, and one phone for the family. Language is chosen first, at sign-in.</dd></div>',
 '            </dl>',
 '            <ul class="mob-stats">',
 '              <li><b>155</b><span>Screens audited</span></li>',
 '              <li><b>6</b><span>Roles</span></li>',
 '              <li><b>3</b><span>Languages</span></li>',
 '            </ul>',
 '            <p class="mob-role"><span>My role</span>Product design and build: audit, four design directions explored across ten versions, then the patient and doctor apps.</p>',
 '            <div class="tags"><span class="tag">Multilingual</span><span class="tag">Role-based UX</span><span class="tag">Design System</span></div>',
 '          </div>',
 '        </article>', ''])
html = rep(html, '        <!-- ============ InnPro ============ -->', HX + '        <!-- ============ InnPro ============ -->')
html = rep(html, '<h2>Enterprise, in one hand.</h2>', '<h2>Role-based apps, in one hand.</h2>')
html = sub1(html, r'(<section class="band mob-sec" id="mobile">.*?<div class="shead reveal">.*?)<p>.*?</p>',
            r'\g<1>' + '<p>A clinic platform, a hotel group’s operations stack and an all-in-one business suite, each built for the people who carry it all day. Same rigour as the dashboards above, a third of the room, and none of the hover.</p>')
html = rep(html, '<span class="eyebrow"><span class="dot">&#9670;</span> Mobile Product &middot; 0&rarr;1</span>',
           '<span class="eyebrow"><span class="dot">&#9670;</span> Mobile &middot; 3 products</span>')

# ---------------------------------------------------------------- process: one real project
def step(n, label, icon, title, text, img, cap):
    return NL.join([
        '        <div class="pstep">',
        f'          <span class="pnum">{n} · {label}</span>',
        f'          <span class="pico pico--{icon}">' + re.search(rf'<span class="pico pico--{icon}">(.*?)</span>\s*<h3>', html, re.S).group(1) + '</span>',
        f'          <h3>{title}</h3>',
        f'          <p>{text}</p>',
        f'          <figure class="v3-pfig"><img src="assets/img/v4/cine-netra/{img}" alt="{cap}" width="1280" height="800" loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>',
        '        </div>'])
steps = [
    step('01', 'Understand', 'talk', 'Review before redesign', 'I rated all 28 concept screens Keep, Improve or Rethink and named 16 pain points, each with a fix. The worst: the producer had to hunt for the decision.', 'notes.webp', 'Design notes on the concept screens'),
    step('02', 'Plan', 'plan', 'Structure in grey first', 'A low-fidelity wireframe set the order before any colour: decisions on top, then five health numbers, then the slate of films.', 'lofi.webp', 'Low-fidelity wireframe, numbered against the notes'),
    step('03', 'Test', 'test', 'Seven versions, each shorter', 'Every round cut what the producer didn’t read. One number, one definition; three signals per film instead of one badge.', 'v4.webp', 'Version 4: one definition per number'),
    step('04', 'Build', 'code', 'Coded, leading with the answer', 'I built the final console myself. V7, the “Premiere Briefing”, opens on “Cash lasts 10 months” and is about a third shorter than V1.', 'v7.webp', 'V7 Premiere Briefing, built in code'),
]
pa = html.index('<div class="process reveal">')
pb = html.index('<div class="cap-panel skills-panel reveal">', pa)
RULES = NL.join([
    '      <div class="v3-rules reveal">',
    '        <span class="v3-rules-k">Every screen passes</span>',
    '        <ul>',
    '          <li><b>Lead with the decision</b><span>What needs attention comes first.</span></li>',
    '          <li><b>No answer without a receipt</b><span>Every number opens its source.</span></li>',
    '          <li><b>Design the recovery</b><span>Failure and hand-off get the same care.</span></li>',
    '          <li><b>Honest by default</b><span>Sample data and drafts are labelled.</span></li>',
    '        </ul>',
    '      </div>', ''])
html = html[:pa] + '<div class="process v3-proc reveal">' + NL + NL.join(steps) + NL + '      </div>' + NL + NL + RULES + NL + '      ' + html[pb:]
html = sub1(html, r'<h2>How I work\.</h2>\s*<p>[^<]*</p>',
           '<h2>How I work, on one real project.</h2>' + NL + '        <p>Cine Netra, a film-finance console: from 28 concept screens to the version I built in code.</p>')

# ---------------------------------------------------------------- about card + experience intro
html = sub1(html, r'<p class="nv-lead">.*?</p>',
            '<p class="nv-lead">I make complex products feel effortless: AI agents an enterprise can audit, pharmacy analytics a committee can defend, warehouse tools a picker can read while walking. I carry the work from research and flows to design systems and a <span class="nw">hand-coded</span> front end, and I’ve mentored six designers along the way.</p>')
html = rep(html, '<span class="pf-role-title">Senior UI/UX Designer</span>', '<span class="pf-role-title">Senior Product &amp; UI/UX Designer</span>')
html = rep(html, '<span class="pf-role-exp">11+ years in-house · independent since 2024</span>', '<span class="pf-role-exp">13 years · 11 in-house, 2 independent</span>')
html = rep(html, '<p>11+ years in-house at MicroPyramid, then two independent years of consulting, part-time leadership and freelance work, all on one dial.',
           '<p>Thirteen years: eleven in-house at MicroPyramid, then two independent years of consulting, part-time leadership and freelance work, all on one dial.')
html = rep(html, '<div class="copy">© 2026 Santharao Nowpada · Senior UI/UX Designer · Hyderabad, India</div>',
           '<div class="copy">© 2026 Santharao Nowpada · Senior Product &amp; UI/UX Designer · Hyderabad, India</div>')

# ---------------------------------------------------------------- FAQ
html = sub1(html, r'(<div class="faq-a" id="fa3"[^>]*><div class="faq-a-in"><p>).*?(</p>)',
            r'\g<1>Most of my recent work is AI decision support: human-in-the-loop review, automated actions and recommendations turned into screens experts can actually trust. Brightcone.ai, Formulary IQ for InpharmD and Veridx.ai have full case studies; Cine Netra shows the same thinking in film finance.\g<2>')
html = sub1(html, r'(<div class="faq-a" id="fa5"[^>]*><div class="faq-a-in"><p>).*?(</p>)',
            r'\g<1>I’m based in Hyderabad and work comfortably with distributed teams across time zones, including the US. Remote-first is ideal; I’ll consider relocation for the right team.\g<2>')
FQ7 = NL.join([
    '          <div class="faq-item">',
    '            <button class="faq-q" id="fq7" aria-expanded="false" aria-controls="fa7"><span class="faq-idx">07</span><span class="faq-qt">How do freelance projects work?</span><span class="ic" aria-hidden="true"></span></button>',
    '            <div class="faq-a" id="fa7" role="region" aria-labelledby="fq7"><div class="faq-a-in"><p>A short call to understand the problem, a written scope with milestones, then weekly working sessions. You get a design system and a production-ready front end, not just pictures of screens. NDA work is fine.</p></div></div>',
    '          </div>'])
fa6 = html.index('id="fa6"'); end6 = html.index('</div>', html.index('</div></div>', fa6) + 12) + len('</div>')
html = html[:end6] + NL + FQ7 + html[end6:]

open(ROOT + 'index-v3.html', 'w', encoding='utf-8', newline='').write(html)

# ================================================================ main-v3.js
# experience: the current chapter names the latest freelance work
js = rep(js, "          'Smile Gallery, a physiologic-dentistry practice in Melbourne, Florida: designing and building an editorial site that leads with the doctor, the technology and patient video stories, with booking one tap away.',",
         "          'Cine Netra, a film-finance console: reviewed 28 concept screens, fixed 16 pain points, and built the decision-first version in code over seven rounds.',\n"
         "          'Health Xperts, a clinic platform: patient and doctor apps for six roles in three languages, from an audit of 155 staff screens.',\n"
         "          'Websites designed and built for The Smile Gallery (Florida), Anything Concrete, DiscoveredBy.ai, OnlineCompiler.io and The Skill Site.',")
js = rep(js, "          'Anything Concrete, an architectural finishes brand in Hyderabad: an interactive finish picker across wall and floor systems, project stories, technical specs and an enquiry form that takes drawings.',\n", '')
js = rep(js, "thesis:'From brief to browser, for clinics and brands.',", "thesis:'From brief to browser, for products and brands.',")
js = rep(js, "const cards=[...document.querySelectorAll('#workstack .wcard, #workSites .v3-site')];", "const cards=[...document.querySelectorAll('#workstack .wcard, #workSites .v3-site, #workAll .v3-proj')];")
open(ROOT + 'assets/js/main-v3.js', 'w', encoding='utf-8', newline='').write(js)
print('ok', len(html), len(js))
