# Case-study pages: adds the "case in 60 seconds" brief right after each hero (problem ->
# the six decisions as links -> result, with a small animated picture of the headline figure)
# and fixes the job title in <title> and the footer. Re-runnable: an existing brief is replaced.
# Brightcone's numbers band is folded into its brief (same three figures), so it is removed.
# Facts only from the pages themselves and the v3 work cards (site_v11 projects.js).
# Styles: "brief" block in assets/css/case.css; motion: assets/js/case.js (.cs-rv / data-count).
import re

ROOT = 'D:/santharao-portfolio/'

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>'

PAGES = {
    'case-brightcone.html': dict(
        part='I led the UI/UX end to end, across eleven feature areas and every kind of user, the operator console included.',
        problem='Agents were working inside the company’s own tools, and nobody could see what they did, why, or who said they could.',
        decisions=['Chat is the front door', 'One surface per role', 'The more it costs, the more human',
                   'No answer without a receipt', 'Cost and privacy: visible, but quiet', 'Meet people where they work'],
        viz=('<div class="cs-viz bc-hand" aria-hidden="true">'
             '<div class="r"><span>Before</span><i style="--to:100%"></i></div>'
             '<div class="r is-after"><span>After</span><i style="--to:75%"></i><em>−25%</em></div>'
             '<small>Design-to-dev handoff time</small></div>'),
        fig='<b data-count="25" data-pre="~" data-suf="%">~25%</b>',
        fig_text='faster design-to-dev handoff (my estimate), with every screen designed on one Figma style guide.',
        stats=[('3', 'verticals launched without a redesign'), ('11', 'feature areas, plus an operator console')],
        drop_band='aria-label="Results in numbers"'),
    'case-formulary.html': dict(
        part='I designed it and shipped the front end, in HTML/CSS across three breakpoints.',
        problem='Every drug choice is clinical and financial, and the evidence lived in five different files that a committee had to stitch together.',
        decisions=['Opportunity first, then dig', 'Model the switch before committing', 'Three lenses, not one score',
                   'Same data, two rooms', 'Close the loop', 'Designed for the meeting'],
        viz=('<div class="cs-viz fiq-merge" aria-hidden="true">'
             '<span class="f f1">340B_invoice.pdf</span><span class="f f2">GPO_prices.xlsx</span><span class="f f3">P&amp;T_notes.docx</span>'
             '<span class="f f4">payer_mix.pdf</span><span class="f f5">utilisation.csv</span>'
             '<span class="one"><i></i><i></i><i></i>One screen</span></div>'),
        fig='<b>5 → 1</b>',
        fig_text='five working files became one screen a pharmacy committee can decide from.',
        stats=[('8', 'feature areas'), ('3', 'breakpoints, shipped in HTML/CSS'), ('4', 'roles at one table')],
        drop_band=None),
    'case-veridx.html': dict(
        part='I designed the product UX across every role, from the attorney’s case work to the expert’s onboarding.',
        problem='Thousands of pages of medical records, and in court a fact without a page number is a liability.',
        decisions=['Every finding opens its page', 'Verify before you rely on it', 'One case, six questions',
                   'One sign-in, separate portals', 'Experts: a trusted flow, not a directory', 'Activity and cost in plain sight'],
        viz=('<div class="cs-viz vx-ring" aria-hidden="true"><svg viewBox="0 0 100 100"><circle class="t" cx="50" cy="50" r="42"/>'
             '<circle class="p" cx="50" cy="50" r="42" pathLength="100"/></svg>'
             '<span class="c">p. 31</span><span class="tag">Finding → source</span></div>'),
        fig='<b data-count="100" data-suf="%">100%</b>',
        fig_text='of AI findings open the record page they came from.',
        stats=[('6', 'case questions, one tab each'), ('4', 'roles, each with its own home')],
        drop_band=None),
}


def brief(c, nl):
    steps = ''.join(f'<li><a href="#d{i + 1}"><i>{i + 1:02d}</i><span>{t}</span>{ARROW}</a></li>'
                    for i, t in enumerate(c['decisions']))
    stats = ''.join(f'<li><b>{n}</b> {t}</li>' for n, t in c['stats'])
    return nl.join([
        '  <!-- BRIEF: the case in 60 seconds (tools/v3/case_brief.py) -->',
        '  <section class="cs-brief tone-light" aria-labelledby="cs-brief-h">',
        '    <div class="wrap">',
        '      <div class="cs-brief-head"><span class="eyebrow"><span class="dot">◆</span> The case in 60 seconds</span>'
        '<h2 id="cs-brief-h" class="cs-sr">The case in 60 seconds</h2></div>',
        '      <ol class="cs-bf-flow">',
        f'        <li class="cs-bf cs-rv"><span class="cs-bf-k"><i>01</i>The problem</span><p class="cs-bf-q">{c["problem"]}</p>'
        f'<p class="cs-bf-part"><b>My part</b>{c["part"]}</p>'
        '<a class="cs-bf-more" href="#cs-problem">See the before and after</a></li>',
        f'        <li class="cs-bf cs-rv"><span class="cs-bf-k"><i>02</i>Six decisions</span><ol class="cs-bf-steps">{steps}</ol></li>',
        f'        <li class="cs-bf cs-bf--res cs-rv"><span class="cs-bf-k"><i>03</i>The result</span>{c["viz"]}'
        f'<div class="cs-bf-fig">{c["fig"]}<p>{c["fig_text"]}</p></div><ul class="cs-bf-stats">{stats}</ul></li>',
        '      </ol>',
        '    </div>',
        '  </section>',
    ])


for name, c in PAGES.items():
    p = ROOT + name
    s = open(p, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in s else '\n'
    # remove an earlier brief
    s = re.sub(r'  <!-- BRIEF: .*?</section>\r?\n', '', s, flags=re.S)
    # fold a numbers band into the brief
    if c['drop_band'] and c['drop_band'] in s:
        a = s.index(c['drop_band'])
        a = s.rindex('<section', 0, a)
        a = s.rindex(nl, 0, s.rindex('<!--', 0, a)) + len(nl)   # include its comment line
        b = s.index('</section>', a) + len('</section>') + len(nl)
        s = s[:a] + s[b:]
    # insert after the hero
    h = s.index('<section class="cs-hero')
    e = s.index('</section>', h) + len('</section>') + len(nl)
    s = s[:e] + nl + brief(c, nl) + nl + s[e:]
    # job title
    s = s.replace('Senior UI/UX Designer', 'Senior Product &amp; UI/UX Designer')
    s = s.replace('<title>' + s[s.index('<title>') + 7:s.index('</title>')],
                  '<title>' + s[s.index('<title>') + 7:s.index('</title>')].replace('&amp;', '&'), 1)
    open(p, 'w', encoding='utf-8', newline='').write(s)
    print('ok', name)
