# Websites and storefronts as a crisp editorial index (re-runnable). Replaces either the old
# #workSites grid or the short-lived #siteStack deck with <div class="sx" id="siteIndex">: one
# hairline row per site (number, name + type, role / year, status, links). Hovering a row brings
# up a tall browser window that follows the cursor and scrolls the site's full-length capture;
# the row itself opens the shared screen preview (main-v3.js lightbox reads .shot-img, h4 +
# .wcard-sub, .wcard-summary, .domain and the first .wcard-link). Styles: assets/css/v3-sites.css,
# motion: assets/js/v3-sites.js. Facts as in site_v11 projects.js and the Ketaki redesign.
import html as H

ROOT = 'D:/santharao-portfolio/'
src = open(ROOT + 'index.html', encoding='utf-8', newline='').read()
NL = '\r\n' if '\r\n' in src else '\n'
e = lambda s: H.escape(s, quote=True)
OUT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M7 7h10v10"/></svg>'
W = 'assets/img/v4/work/'

SITES = [
    dict(id='w-concrete', tint='#B07A4E', name='Anything Concrete', sub='Wall & Floor Finishes Website',
         domain='Architecture · Finishes', status=None, role='Design + build', year='2026',
         summary='A site for a Hyderabad finishes maker that helps architects, builders and homeowners choose a surface, and shows how a real project found its finish.',
         img='assets/img/v3/screens/concrete/concrete_screen.webp', url='anythingconcrete.in',
         alt='Anything Concrete website, full length: finish picker for walls and floors, a project story, the process and the enquiry form',
         links=[]),
    dict(id='w-discoveredby', tint='#E5484D', name='DiscoveredBy.ai', sub='Marketing Site + Docs',
         domain='AI search visibility', status=('live', 'Live'), role='Site design + build', year='2026',
         summary='See how ChatGPT, Gemini, Perplexity, Grok and Claude talk about your brand. Features, engines and plans come from one source, so pages never disagree.',
         img=W + 'discoveredby/full.webp', url='discoveredby.ai',
         alt='DiscoveredBy.ai homepage, full length: how each AI engine describes a brand, the twelve agents, the Monday report and the plans',
         links=[('https://discoveredby.ai/', 'Visit website', 'Visit website: DiscoveredBy.ai (opens in a new tab)', True)]),
    dict(id='w-redriver', tint='#F06A2A', name='RedRiver One', sub='NOI Optimization for Real Assets',
         domain='Real estate', status=('live', 'Live'), role='Product design + build', year='2026',
         summary='An NOI-optimization strategy for real-estate portfolios, given clear positioning and a product experience people can navigate.',
         img='assets/img/v3/screens/redriver/redriver_screen.webp', url='redriver.one',
         alt='RedRiver One website, full length: NOI optimization strategy for real-estate portfolios, the solutions and the project pages',
         links=[('https://redriver.one/', 'Visit website', 'Visit website: RedRiver One (opens in a new tab)', True)]),
]


def row(i, s):
    ind = '        '
    links = ''.join(
        f'<a class="{"wcard-link " if site else ""}sx-link" href="{href}" target="_blank" rel="noopener{" noreferrer" if site else ""}" aria-label="{e(aria)}">{e(text)}{OUT}</a>'
        for href, text, aria, site in s['links'])
    if not s['links']:   # no public link: the row's own preview, as a visible action
        links = f'<button class="sx-link sx-explore" type="button" data-sx-open aria-label="Explore the {e(s["name"])} screens">Explore the screens{OUT}</button>'
    status = (f'<span class="sx-status is-{s["status"][0]}"><i aria-hidden="true"></i>{s["status"][1]}</span>' if s['status'] else '')
    return NL.join([
        f'{ind}<article class="sx-row" id="{s["id"]}" style="--tint:{s["tint"]}">',
        f'{ind}  <button class="v3-site-open sx-open" type="button" aria-haspopup="dialog" aria-controls="workLightbox" aria-label="Explore screen: {e(s["name"])} — {e(s["sub"])}"></button>',
        # the site's own logo in place of a row number (badges built from local logo files: assets/img/v4/marks/)
        f'{ind}  <span class="sx-mark" aria-hidden="true"><img src="assets/img/v4/marks/{s["id"][2:]}.webp" alt="" width="132" height="56" loading="lazy" decoding="async"></span>',
        f'{ind}  <div class="sx-main"><h4>{e(s["name"])} <span class="wcard-sub">{e(s["sub"])}</span></h4>'
        f'<span class="domain">{e(s["domain"])}</span>{status}<p class="wcard-summary">{e(s["summary"])}</p></div>',
        f'{ind}  <dl class="sx-meta"><div><dt>Role</dt><dd>{e(s["role"])}</dd></div><div><dt>Year</dt><dd>{s["year"]}</dd></div></dl>',
        f'{ind}  <div class="sx-links">{links}<span class="sx-go" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 12h14m-6-6 6 6-6 6"/></svg></span></div>',
        f'{ind}  <figure class="sx-peek" aria-hidden="true"><span class="sx-bar"><i></i><i></i><i></i><span>{e(s["url"])}</span></span>'
        f'<span class="sx-view"><img class="shot-img" src="{s["img"]}" alt="{e(s["alt"])}" loading="lazy" decoding="async"></span></figure>',
        f'{ind}</article>',
    ])


# a visual header row for the table (the per-row <dt> labels still carry the meaning for screen readers)
HEAD = ('        <div class="sx-head" aria-hidden="true"><span>Client</span><span>Project</span>'
        '<span>Role</span><span>Year</span><span class="sx-head-end">Links</span></div>')
block = (f'<div class="sx" id="siteIndex">{NL}' + HEAD + NL + NL.join(row(i, s) for i, s in enumerate(SITES)) + f'{NL}      </div>')

for opener in ['<div class="sx" id="siteIndex">', '<div class="workstack wx site-stack" id="siteStack">', '<div class="v3-sites" id="workSites">']:
    if opener in src:
        a = src.index(opener)
        break
else:
    raise SystemExit('websites block not found')
b = src.index('<div class="v3-sites-head reveal" id="all-projects">', a)
b = src.rindex('</div>', a, b) + len('</div>')
src = src[:a] + block + src[b:]

if 'v3-sites.css' not in src:
    src = src.replace('<link rel="stylesheet" href="assets/css/v3-deck.css">', '<link rel="stylesheet" href="assets/css/v3-deck.css">' + NL + '<link rel="stylesheet" href="assets/css/v3-sites.css">', 1)
if 'v3-sites.js' not in src:
    src = src.replace('<script src="assets/js/v3-deck.js"></script>', '<script src="assets/js/v3-deck.js"></script>' + NL + '<script src="assets/js/v3-sites.js"></script>', 1)
open(ROOT + 'index.html', 'w', encoding='utf-8', newline='').write(src)
print('ok', len(SITES), 'site rows in #siteIndex')
