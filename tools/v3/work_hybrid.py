# Selected work, hybrid card (re-runnable): the new_site "each told the same way" card (one
# template, one outcome box, quick proof points, role + year, one main action, process screens
# behind the card that slide out on hover) carrying v3's facts in the v3 look.
# Rebuilds, inside index.html: every <article class="wcard"> in #workstack, the jump tabs
# (#workNav), and the order of the "Websites and storefronts" tiles (#workSites), so no
# project shows twice. Hooks main-v3.js relies on are kept: #workstack, .wcard[id][data-i][--i],
# .wcard-shot/.shot-open/.shot-img, h3, .domain, .wcard-summary, .wcard-outcome-n, .wcard-link.
# Facts come from site_v11 projects.js (source of truth) and, for the three live sites, from the
# live pages on 2026-11-13. Styles: the .wx block in assets/css/v3.css.
import re

ROOT = 'D:/santharao-portfolio/'
html = open(ROOT + 'index.html', encoding='utf-8', newline='').read()
NL = '\r\n' if '\r\n' in html else '\n'

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>'
OUT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg>'
EXPAND = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
          '<path d="M8 3H3v5m13-5h5v5M3 16v5h5m13-5v5h-5M3 3l6 6m12-6-6 6M3 21l6-6m12 6-6-6"/></svg>')
W = 'assets/img/v4/work/'

# badge: 'live' (recently launched site), 'case' (has a case-study page), 'product'
CARDS = [
    dict(id='w-smile', tab='Smile Galleries', badge='live', kind='Physiologic dentistry website',
         logo=('assets/img/v4/logos/smile-galleries.svg', 'The Smile Galleries'),
         name='The Smile Galleries',
         line='A dental practice that measures what the eye can’t see, explained in plain language for patients.',
         fig='20', fig_text='pages that tell the practice through the doctor, the technology and patients’ own stories.',
         facts=[('5', 'instruments, one page each'), ('30+', 'years of practice told')],
         role='Design + build', year='2026', case=None, site=('https://thesmilegalleries.com/', 'The Smile Galleries'),
         shot=(W + 'smile/live.webp', 'thesmilegalleries.com', 'The Smile Galleries homepage: “A smile is the visible part of a much larger system”, with the anatomy illustration and booking'),
         back=[(W + 'smile/structure.webp', 'Blueprint', 'Page structure', 'top'), (W + 'smile/g1.webp', 'System', 'Technology pages', 'top')]),
    dict(id='w-brightcone', tab='Brightcone', badge='case', kind='Enterprise AI platform',
         logo=('assets/img/v3/logos/brightcone.webp', 'Brightcone.ai'),
         name='Brightcone.ai',
         line='Agents that show what they did and why, and leave the final call to a person.',
         fig='~25%', fig_text='faster handoff to developers (my estimate), with every screen designed on one Figma style guide.',
         facts=[('11', 'feature areas'), ('3', 'verticals, no redesign'), ('4', 'actors designed, the agent included')],
         role='Lead UI/UX, end to end', year='2025–26', case='case-brightcone.html', site=('https://www.brightcone.ai/', 'Brightcone.ai'),
         shot=('assets/img/v3/screens/brightcone/brightcone_screen.webp', 'brightcone.ai/workspace', 'Brightcone.ai work queue: AI insights, agent actions and workspace metrics'),
         back=[('assets/img/v3/case/brightcone/workqueue.webp', 'Flow', 'Work queue', 'top'), ('assets/img/v3/case/brightcone/insights.webp', 'System', 'Insights', 'top')]),
    dict(id='w-formulary', tab='Formulary IQ', badge='case', kind='Clinical decision support',
         logo=('assets/img/v3/logos/inpharmd.webp', 'InpharmD'),
         name='Formulary IQ',
         line='Drug spend, savings and alternatives on one screen a pharmacy committee can act on.',
         fig='5 → 1', fig_text='five working files became one screen a pharmacy committee can decide from.',
         facts=[('8', 'feature areas'), ('3', 'breakpoints, shipped in HTML/CSS'), ('4', 'roles at one table')],
         role='UI/UX + front end', year='2025–26', case='case-formulary.html', site=('https://formularyiq.inpharmd.com/', 'Formulary IQ'),
         shot=('assets/img/v3/screens/formulary/Dashboard.webp', 'formularyiq.inpharmd.com', 'Formulary IQ financial analysis: savings opportunity, drug spend and therapeutic alternatives'),
         back=[(W + 'formulary/structure.webp', 'Blueprint', 'Page structure', 'top'), (W + 'formulary/system.webp', 'System', 'Financial analysis', 'top')]),
    dict(id='w-theskillsite', tab='The Skill Site', badge='live', kind='Teaching & assessment platform',
         logo=('assets/img/v4/logos/theskillsite.webp', 'The Skill Site'),
         name='The Skill Site',
         line='Lessons, recorded and written work, and code marked by the teacher’s own tests, in one place.',
         fig='1', fig_text='gradebook for every kind of work, with the timetable and attendance beside it.',
         facts=[('4', 'kinds of teaching: music, languages, school, training'), ('AA', 'WCAG 2.2, written into the brief')],
         role='UX brief, design + build', year='2026', case=None, site=('https://theskillsite.com/', 'The Skill Site'),
         shot=(W + 'theskillsite/live.webp', 'theskillsite.com', 'The Skill Site homepage: “Every subject. Every next step.” with a 3D classroom showing a fractions lesson'),
         back=[(W + 'theskillsite/s02.webp', 'Flow', 'Course builder', 'top'), (W + 'theskillsite/s07.webp', 'System', 'Client reports', 'top')]),
    dict(id='w-onlinecompiler', tab='OnlineCompiler', badge='live', kind='Code execution API',
         logo=('assets/img/v4/logos/onlinecompiler.svg', 'OnlineCompiler.io'),
         name='OnlineCompiler.io',
         line='Send code, get a verdict: a code execution API for 46 languages, with judging built in.',
         fig='46', fig_text='languages explained as one request becoming a verdict, instead of a feature list.',
         facts=[('100K', 'free runs a month'), ('2', 'drop-in swaps: Judge0 and Piston')],
         role='Design + build', year='2026', case=None, site=('https://onlinecompiler.io/', 'OnlineCompiler.io'),
         shot=(W + 'online-compiler/live.webp', 'onlinecompiler.io', 'OnlineCompiler.io homepage: “Send code. Get a verdict.” with a sandbox returning a judged result'),
         back=[(W + 'online-compiler/structure.webp', 'Blueprint', 'Page structure', 'top'), (W + 'online-compiler/hero-dark.webp', 'System', 'Dark theme', 'top')]),
    dict(id='w-veridx', tab='Veridx', badge='case', kind='AI legal-tech',
         logo=('assets/img/v3/logos/veridx.webp', 'Veridx.ai'),
         name='Veridx.ai',
         line='A case-analysis workspace where every AI action stays linked to its evidence.',
         fig='100%', fig_text='of AI findings open the record page they came from.',
         facts=[('5', 'portals'), ('4', 'roles, each with its own home'), ('6', 'case questions, one tab each')],
         role='Product UX', year='2025', case='case-veridx.html', site=('https://veridx.ai/', 'Veridx.ai'),
         shot=('assets/img/v3/screens/veridx/veridx_screen.webp', 'veridx.ai/workspace', 'Veridx.ai plaintiff attorney portal: AI case analysis, document vault and trends'),
         back=[(W + 'veridx/cited.webp', 'Flow', 'Cited findings', 'center'), (W + 'veridx/verify.webp', 'System', 'Verify step', 'top')]),
    dict(id='w-cinenetra', tab='Cine Netra', badge='client', kind='Film finance console',
         logo=None,
         name='Cine Netra',
         line='One trusted view of every film’s money, deals and deadlines, built on the producer’s own Tally books.',
         fig='16', fig_text='pain points fixed, after rating all 28 concept screens Keep, Improve or Rethink.',
         facts=[('28', 'concept screens reviewed'), ('6', 'roles mapped'), ('7', 'versions to the final')],
         role='UX review, design + build', year='2026', case=None, site=None,
         shot=('assets/img/v4/cine-netra/v7.webp', 'cine-netra / premiere briefing', 'Cine Netra Premiere Briefing: the console opens on the answer, cash runway, then the films that need a decision today'),
         back=[(W + 'cine-netra/blueprint.webp', 'Blueprint', 'Full layout', 'top'), (W + 'cine-netra/system.webp', 'System', 'Producer console', 'top')]),
    dict(id='w-ketaki', tab='Ketaki Music', badge='client', kind='Music school website',
         logo=('assets/img/v4/logos/ketaki-lotus.webp', 'Ketaki Music School'),
         name='Ketaki Music School',
         line='A guru’s classes online: hear her sing, choose who is learning, then practise at home with a free drone.',
         fig='3', fig_text='ways in, for a child, an adult or a student abroad, each with its own class and exam route.',
         facts=[('9', 'Gandharva exam levels, drawn as a rising scale'), ('1', 'free tanpura drone, tuned to your Sa')],
         role='Design + build', year='2026', case=None, site=None,
         alt=('work/ketaki/house.html', 'See it in 3D', 'See the Ketaki Music School 3D house version (opens in a new tab)'),
         shot=(W + 'ketaki/ketaki_full.webp', 'ketakimusic.com · redesign', 'Ketaki Music School homepage, full length: Hindustani classical vocal classes, three ways in for a child, an adult or a student abroad, a riyaz studio and the Gandharva exam path'),
         back=[(W + 'ketaki/aaroha.webp', 'Flow', 'Exam path', 'top'), (W + 'ketaki/riyaz.webp', 'System', 'Riyaz studio', 'top')]),
    dict(id='w-runcode', tab='RunCode', badge='product', kind='Cloud coding workspace',
         logo=('assets/img/logos/micropyramid.svg', 'MicroPyramid'),
         name='RunCode.io',
         line='Code in the browser in one click: no installs, no setup screens, and workspaces a team can share.',
         fig='170K+', fig_text='developers on the platform. HackerNoon Startup of the Year 2023.',
         facts=[('−20%', 'design-to-dev time'), ('1', 'click from signup to code')],
         role='UI Lead', year='2020–24', case=None, site=('https://runcode.io/', 'RunCode.io'),
         shot=('assets/img/v3/screens/runcode/runcode_screen_2.webp', 'runcode.io', 'RunCode.io: online developer workspace landing page'),
         back=[(W + 'runcode/templates.webp', 'Flow', 'Workspace templates', 'top'), (W + 'runcode/pricing.webp', 'System', 'Pricing plans', 'top')]),
]
BADGES = {'live': '<span class="wx-badge is-live"><i aria-hidden="true"></i>Live</span>',
          'case': '<span class="wx-badge is-case">Case study</span>',
          'client': '<span class="wx-badge">Client project</span>',
          'product': '<span class="wx-badge">Product</span>'}
LABEL = {'live': 'Shipped', 'case': 'Design outcome', 'client': 'Design outcome', 'product': 'Outcome'}
WEBSITES = ['w-ketaki', 'w-concrete', 'w-discoveredby', 'w-redriver']
# Ketaki Music School: the 2026 redesign built in D:\ketaki_music (not live yet; ketakimusic.com still
# runs the earlier design, so no "Visit website" link until the redesign ships)
KETAKI = ('<article class="v3-site" id="w-ketaki">'
          '<button class="v3-site-open" type="button" aria-haspopup="dialog" aria-controls="workLightbox" '
          'aria-label="Explore screen: Ketaki Music School — Online Classical Music Classes">'
          '<img class="shot-img" src="assets/img/v4/work/ketaki/ketaki_full.webp" alt="Ketaki Music School homepage: '
          'Hindustani classical vocal classes, three ways in for a child, an adult or a student abroad, a riyaz studio and the Gandharva exam path" '
          'loading="lazy" decoding="async"><span class="v3-site-hint" aria-hidden="true">Explore screen</span></button>'
          '<div class="v3-site-copy"><span class="domain">Music education · Redesign 2026</span>'
          '<h4>Ketaki Music School <span class="wcard-sub">Online Classical Music Classes</span></h4>'
          '<p class="wcard-summary">Live online Hindustani classical singing with Dr. Ketaki Ingle. Three doors in, for a child, '
          'an adult or a student abroad, plus a free practice tanpura and the Gandharva exam path from Sa to Alankar.</p>'
          '<div class="v3-site-foot"><span class="v3-site-role"><span>Role</span>Design + build</span>'
          '<span class="v3-site-links">'
          '<a class="wcard-link" href="work/ketaki/house.html" target="_blank" rel="noopener" '
          'aria-label="See the Ketaki Music School 3D house version (opens in a new tab)">See it in 3D'
          '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg></a>'
          '<a class="v3-site-alt" href="work/ketaki/index.html" target="_blank" rel="noopener" '
          'aria-label="Open the full Ketaki Music School homepage design (opens in a new tab)">Full homepage</a>'
          '</span></div></div></article>')

def esc(s):
    return s.replace('&', '&amp;').replace('"', '&quot;')

def card_html(i, c):
    ind = '        '
    floats = ''.join(
        f'<figure class="wx-float wx-float--{side}"><img src="{src}" alt="" loading="lazy" decoding="async" style="object-position:{pos}">'
        f'<figcaption><b>{kick}</b>{label}</figcaption></figure>'
        for side, (src, kick, label, pos) in zip(('l', 'r'), c['back']))
    same = c['logo'] and c['logo'][1].split('.')[0].lower() == c['name'].split('.')[0].lower()
    logo = ''
    if c['logo']:
        logo = (f'<img class="wx-logo" src="{c["logo"][0]}" alt="{"" if same else "Client: " + c["logo"][1]}" '
                'loading="lazy" decoding="async" onerror="this.remove()">')
    fig_cls = 'wcard-outcome-n is-word' if c.get('word') else 'wcard-outcome-n'
    facts = ''.join(f'<li><b>{n}</b> {t}</li>' for n, t in c['facts'])
    explore = (f'<button class="{{cls}}" type="button" data-wx-open aria-label="Explore the {esc(c["name"])} screens">'
               f'Explore the screens{{tail}}</button>')
    if c['badge'] == 'live':
        main = (f'<a class="wx-cta wx-live" href="{c["site"][0]}" target="_blank" rel="noopener noreferrer" '
                f'aria-label="Visit the live site: {esc(c["site"][1])} (opens in a new tab)">Visit the live site<span class="wx-arrow">{OUT}</span></a>')
        second = explore.format(cls='wx-sec', tail='')
    elif c['case']:
        main = (f'<a class="wx-cta" href="{c["case"]}" aria-label="Read the {esc(c["name"])} case study">'
                f'Read the case study<span class="wx-arrow">{ARROW}</span></a>')
        second = ''
    else:
        main = explore.format(cls='wx-cta', tail=f'<span class="wx-arrow">{ARROW}</span>')
        second = ''
    if c.get('alt'):   # no public site yet: a secondary link to another view of the work
        href, text, aria = c['alt']
        second = (f'<a class="wcard-link" href="{href}" target="_blank" rel="noopener" '
                  f'aria-label="{esc(aria)}">{text}{OUT}</a>')
    if c['site'] and c['badge'] != 'live':
        second = (f'<a class="wcard-link" href="{c["site"][0]}" target="_blank" rel="noopener noreferrer" '
                  f'aria-label="Visit website: {esc(c["site"][1])} (opens in a new tab)">Visit website{OUT}</a>')
    src, url, alt = c['shot']
    shot = (f'<div class="wcard-shot"><button class="shot-open" type="button" aria-haspopup="dialog" aria-controls="workLightbox" '
            f'aria-label="Explore screen: {esc(c["name"])} — {esc(c["kind"])}"><span class="shot-open-hint">{EXPAND} Explore screen</span></button>'
            f'<div class="shot-chrome" aria-hidden="true"><i></i><i></i><i></i><span class="shot-url">{url}</span></div>'
            f'<div class="shot-body"><img class="shot-img" src="{src}" alt="{esc(alt)}" loading="lazy" '
            f'onerror="this.parentNode.classList.add(\'is-failed\');this.remove()">'
            f'<div class="shot-ph" aria-hidden="true"><span class="shot-ph-chip">Loading preview</span>'
            f'<span class="v3-ph-fail">Preview unavailable — visit the live site</span></div></div></div>')
    return NL.join([
        f'{ind}<article class="wcard" id="{c["id"]}" style="--i:{i}" data-i="{i}">',
        f'{ind}  <div class="wx-back" aria-hidden="true"><span class="wx-glow"></span>{floats}</div>',
        f'{ind}  <div class="wcard-in">',
        f'{ind}    {shot}',
        f'{ind}    <div class="wx-text">',
        f'{ind}      <div class="wx-top">{BADGES[c["badge"]]}<span class="domain">{c["kind"]}</span>{logo}</div>',
        f'{ind}      <h3>{c["name"]}</h3>',
        f'{ind}      <p class="wcard-summary">{c["line"]}</p>',
        f'{ind}      <div class="wx-outcome"><span class="wx-k">{LABEL[c["badge"]]}</span><div class="wx-outcome-b">'
        f'<strong class="{fig_cls}">{c["fig"]}</strong><p>{c["fig_text"]}</p></div></div>',
        f'{ind}      <ul class="wx-facts">{facts}</ul>',
        f'{ind}      <dl class="wx-meta"><div><dt>Role</dt><dd>{c["role"]}</dd></div><div><dt>Year</dt><dd>{c["year"]}</dd></div></dl>',
        f'{ind}      <div class="wx-foot">{main}{second}</div>',
        f'{ind}    </div>',
        f'{ind}  </div>',
        f'{ind}</article>',
    ])

# ---- 1. the deck ----
if '<div class="workstack" id="workstack">' in html:
    html = html.replace('<div class="workstack" id="workstack">', '<div class="workstack wx" id="workstack">', 1)
s_open = '<div class="workstack wx" id="workstack">'
a = html.index(s_open) + len(s_open)
first = html.index('<article class="wcard"', a)
end_sites = html.index('<div class="v3-sites-head reveal">', a)
last = html.rindex('</article>', a, end_sites) + len('</article>')
line_start = html.rindex(NL, 0, first) + len(NL)
html = html[:line_start] + (NL + NL).join(card_html(i, c) for i, c in enumerate(CARDS)) + html[last:]

# ---- 2. jump tabs ----
na = html.index('<ol class="work-nav-list">') + len('<ol class="work-nav-list">')
nb = html.index('</ol>', na)
tabs = ''.join(f'{NL}          <li><a href="#{c["id"]}" data-i="{i}">{c["tab"]}</a></li>' for i, c in enumerate(CARDS))
html = html[:na] + tabs + NL + '        ' + html[nb:]

# ---- 3. websites and storefronts: only work that is not already in the deck, storefront first ----
if 'id="siteIndex"' in html or 'id="siteStack"' in html:  # websites are their own index (tools/v3/site_index.py)
    open(ROOT + 'index.html', 'w', encoding='utf-8', newline='').write(html)
    print('ok', len(CARDS), 'cards; websites left to site_index.py')
    raise SystemExit
ga = html.index('<div class="v3-sites" id="workSites">') + len('<div class="v3-sites" id="workSites">')
gb = html.index('<div class="v3-sites-head reveal" id="all-projects">', ga)
gb = html.rindex('</div>', ga, gb)
tiles = {}
for m in re.finditer(r'<article class="v3-site" id="([^"]+)">', html[ga:gb]):
    s = ga + m.start()
    e = html.index('</article>', s) + len('</article>')
    tiles[m.group(1)] = html[s:e]
tiles.setdefault('w-ketaki', KETAKI)
missing = [t for t in WEBSITES if t not in tiles]
assert not missing, missing
html = html[:ga] + NL + NL.join('          ' + tiles[t].lstrip() for t in WEBSITES) + NL + '      ' + html[gb:]

# ---- 4. section intro ----
for old in ['Four case studies with the decisions behind them, then recent builds.',
            'Three case studies with the decisions behind them, then three products I designed and built.']:
    html = html.replace(old, 'Three sites that went live this year, three case studies with the decisions behind them, then the products I designed and built.', 1)

open(ROOT + 'index.html', 'w', encoding='utf-8', newline='').write(html)
print('ok', len(CARDS), 'cards;', 'websites:', ', '.join(WEBSITES))
