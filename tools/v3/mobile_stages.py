# Mobile section as three scroll stages (re-runnable). Idea taken from new_site's roomsStage
# (a live room inventory tips into a floor and three role apps rise out of it), extended so each
# product tells its own story with its own motion:
#   Health Xperts  155 audited staff screens sort themselves by role -> a phone rises on the
#                  language-first sign-in -> one visit travels through all six roles
#   InnPro         the live room floor; three role phones rise on beams and read live numbers
#                  from it (occupancy, pickups, last change); a thumb-reach zone for "one hand"
#   PieTrack       six mismatched modules tidy into one phone; the company switcher drives every
#                  module; dashboard -> list -> detail with chat beside the work
# Replaces the .mob-grid cards inside #mobile (between the MOBILE-STAGES markers once built).
# Styles: assets/css/v3-mobile.css. Motion: assets/js/v3-mobile.js. Facts: site_v11 projects.js.
import re, html as H

ROOT = 'D:/santharao-portfolio/'
src = open(ROOT + 'index.html', encoding='utf-8', newline='').read()
NL = '\r\n' if '\r\n' in src else '\n'
e = H.escape


def rng(seed):
    s = [seed]
    def r():
        s[0] = (s[0] * 16807) % 2147483647
        return (s[0] - 1) / 2147483646
    return r


def copy(n, name, status, plat, h3, phases, prog, stats, role, extra=''):
    ph = ''.join(
        f'<div class="mx-ph" data-ph="{i}"><p class="mx-pk"><span>{i + 1:02d}</span>{e(k)}</p><p class="mx-pd">{d}</p></div>'
        for i, (k, d) in enumerate(phases))
    pg = ''.join(
        f'<li><button type="button" data-go="{i}" aria-label="{e(name)}: show step {i + 1}, {e(k)}"><i><b></b></i>{e(k)}</button></li>'
        for i, k in enumerate(prog))
    st = ''.join(f'<li><b>{v}</b><span>{e(l)}</span></li>' for v, l in stats)
    return f'''<div class="mx-copy">
          <p class="mx-k"><span class="mx-n">{n} / 03</span><span class="mx-name">{e(name)}</span><span class="mx-st">{e(status)}</span></p>
          <h3 class="mx-h">{h3}</h3>
          <p class="mx-plat">{plat}</p>
          <div class="mx-phases">{ph}</div>
          <ol class="mx-prog">{pg}</ol>{extra}
          <ul class="mx-stats">{st}</ul>
          <p class="mx-role"><span>My role</span>{role}</p>
        </div>'''


def phone(img, cls='', inner='', tag=None, loading='lazy'):
    t = f'<span class="mx-tag"><b>{e(tag[0])}</b>{e(tag[1])}</span>' if tag else ''
    im = f'<img src="{img}" alt="" loading="{loading}" decoding="async">' if img else ''
    return f'<div class="mx-phone {cls}"><span class="mx-beam"></span><div class="mx-dev">{im}{inner}</div>{t}</div>'


# ---------------------------------------------------------------- Health Xperts
ROLES5 = ['Owner', 'Manager', 'Doctor', 'Front desk', 'Pharmacy']
r = rng(5)
tiles = []
for i in range(155):
    g = i % 5
    tiles.append(f'<i data-g="{g}" data-s="{r():.3f},{r():.3f},{(r() - .5) * 50:.1f},{r() * .5:.3f}"></i>')
hx_wall = (f'<div class="hx-wall">{"".join(tiles)}</div>'
           f'<ul class="hx-cols">{"".join(f"<li style=\"--g:{i}\">{e(n)}</li>" for i, n in enumerate(ROLES5))}</ul>'
           '<p class="hx-count"><b>155</b>staff screens, five roles, no shared pattern</p>')
LANGS = [('EN', 'English', 'Welcome'), ('తె', 'తెలుగు', 'స్వాగతం'), ('हि', 'हिन्दी', 'स्वागत है')]
hx_sign = ('<div class="hx-sign">'
           '<span class="hx-logo"><i></i>Health Xperts</span>'
           f'<p class="hx-hello">{"".join(f"<span>{e(w)}</span>" for _, _, w in LANGS)}</p>'
           '<p class="hx-q">Choose your language</p>'
           f'<ul class="hx-langs">{"".join(f"<li><b>{e(a)}</b>{e(b)}</li>" for a, b, _ in LANGS)}</ul>'
           '<p class="hx-q hx-q2">Enter the code sent to +91 ••• •• 4821</p>'
           '<ul class="hx-otp"><li>4</li><li>8</li><li>2</li><li>9</li><li>1</li><li>6</li></ul>'
           '<span class="hx-cta">Continue</span>'
           '</div>')
HX_STOPS = [
    ('Patient', 'Language, then a one-time code'),
    ('Front desk', 'Token A-07 · 4 waiting'),
    ('Doctor', 'Consult · 5 of 14 seen'),
    ('Pharmacist', '650 mg · after lunch · UPI'),
    ('Clinic manager', 'Morning session, 12 min behind'),
    ('Platform owner', 'Every clinic in one view'),
]
hx_route = ('<div class="hx-route">'
            '<svg viewBox="0 0 600 60" preserveAspectRatio="none"><path class="hx-path" d="M10 40 C 90 6, 150 6, 120 30 S 220 56, 250 30 S 330 6, 360 30 S 460 56, 490 30 S 560 10, 590 30" pathLength="1"/></svg>'
            + ''.join(f'<span class="hx-stop" style="--k:{i}"><i></i><b>{e(a)}</b><em>{e(b)}</em></span>' for i, (a, b) in enumerate(HX_STOPS))
            + '<span class="hx-dot"></span></div>')
hx_scene = f'''<div class="mx-scene" aria-hidden="true">
          <div class="mx-rig hx-rig">
            {hx_wall}
            {phone('assets/img/v4/healthxperts/doctor-today.webp', 'hx-side hx-l', tag=('Doctor', 'Today, by token number'))}
            {phone('assets/img/v4/healthxperts/patient-family.webp', 'hx-side hx-r', tag=('Family', 'One phone, every record'))}
            {phone('assets/img/v4/healthxperts/patient-today.webp', 'hx-main', inner=hx_sign, tag=('Patient', 'Doses, token, family'))}
            {hx_route}
          </div>
        </div>'''
hx = f'''<div class="mx mx--hx" data-mx="hx" id="mob-healthxperts">
      <div class="mx-pin">
        <div class="mx-bg" aria-hidden="true"></div>
        {copy('01', 'Health Xperts', 'In progress', 'Clinic platform &middot; patient iOS + Android &middot; staff web',
              'Token to tablet, in three languages.',
              [('Start from what exists', '155 staff screens across five roles had been built feature by feature. I sorted every one by role before drawing anything new.'),
               ('Language first', 'Telugu, Hindi or English is the first choice at sign-in, then a one-time code instead of a password.'),
               ('One visit, six roles', 'Front-desk token, consult, a prescription with &ldquo;after lunch&rdquo; dose windows, then the pharmacy by UPI or at the clinic. One phone carries the whole family.')],
              ['Audit', 'Sign-in', 'Visit'],
              [('155', 'screens audited'), ('6', 'roles'), ('3', 'languages')],
              'Product design and build: the audit, four directions across ten versions, then the patient and doctor apps.')}
        {hx_scene}
      </div>
    </div>'''

# ---------------------------------------------------------------- InnPro
ST = ['occ', 'vac', 'cln', 'hold']
r = rng(11)
rooms = []
for f in range(4):
    for n in range(7):
        s = ST[int(r() * 4)]
        rooms.append(f'<li class="rm" data-st="{s}"><span>{(4 - f) * 100 + n + 1}</span></li>')
legend = ('<ul class="ip-legend" aria-label="Room status colours">'
          + ''.join(f'<li data-st="{k}"><i></i>{l}<b aria-hidden="true" data-n="{k}"></b></li>'
                    for k, l in [('occ', 'Occupied'), ('vac', 'Ready'), ('cln', 'Cleaning'), ('hold', 'On hold')])
          + '</ul>')
ip_scene = f'''<div class="mx-scene" aria-hidden="true">
          <div class="mx-rig ip-rig">
            <div class="ip-floor"><ol class="ip-grid">{"".join(rooms)}</ol><span class="ip-label">InnPro &middot; live room inventory</span></div>
            {phone('assets/img/v3/mobile_app/innpro/manager/manager_menu-1.webp', 'ip-ph', tag=('Manager', 'Check-ins, rooms and cash')).replace('class="mx-phone ip-ph"', 'class="mx-phone ip-ph" style="--i:0;--c:#E0563B"').replace('</div><span class="mx-tag">', '<span class="ip-chip" data-chip="mgr"><i></i><b>Room 204</b> now cleaning</span></div><span class="mx-tag">')}
            {phone('assets/img/v3/mobile_app/innpro/admin/Admin_dashboard.webp', 'ip-ph', tag=('Owner', 'Revenue across every hotel')).replace('class="mx-phone ip-ph"', 'class="mx-phone ip-ph" style="--i:1;--c:#B8EF43"').replace('</div><span class="mx-tag">', '<span class="ip-chip" data-chip="own"><i></i><b>61%</b> occupancy</span><span class="ip-thumb"><em>Thumb zone</em></span></div><span class="mx-tag">')}
            {phone('assets/img/v3/mobile_app/innpro/laundry/Admin_dashboard.webp', 'ip-ph', tag=('Laundry', 'Pickups and returns')).replace('class="mx-phone ip-ph"', 'class="mx-phone ip-ph" style="--i:2;--c:#3FBF83"').replace('</div><span class="mx-tag">', '<span class="ip-chip" data-chip="lnd"><i></i><b>6</b> rooms to pick up</span></div><span class="mx-tag">')}
          </div>
        </div>'''
ip = f'''<div class="mx mx--ip" data-mx="ip" id="mob-innpro">
      <div class="mx-pin">
        <div class="mx-bg" aria-hidden="true"></div>
        {copy('02', 'InnPro', 'Live', 'Hotel operations &middot; iOS + Android &middot; Dubai',
              'Enterprise, in one hand.',
              [('One live inventory', 'Every room in every hotel, in one place. Its colour is its status, so a room announces itself before you read a label.'),
               ('Three people, three apps', 'The manager, the owner and the laundry team each get an app that shows only their job, all reading the same live data.'),
               ('Built for one hand', 'Big targets, status first, one task per screen: 80+ screens and a shared UI kit, handed over as developer-ready Figma.')],
              ['Inventory', 'Roles', 'One hand'],
              [('3', 'role-based apps'), ('80<i>+</i>', 'screens designed'), ('7', 'operations modules')],
              'Sole UI/UX designer, 0&rarr;1: IA, interaction flows, a reusable UI kit and developer-ready Figma handoff.',
              extra=NL + '          ' + legend)}
        {ip_scene}
      </div>
    </div>'''

# ---------------------------------------------------------------- PieTrack
# module, metric label, colour, icon path, MicroPyramid figure (from the real screen_12), two
# illustrative tenants
MODS = [
    ('HR Management', 'Employees', '#2F6FB0', 'M9 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Zm-6.5 9a6.5 6.5 0 0 1 13 0M16 4.3a3.5 3.5 0 0 1 0 6.4m2 3.5a6.5 6.5 0 0 1 3.5 5.8', ['20', '64', '9']),
    ('Sales', 'Leads', '#E07B39', 'M4 19V9m6 10V5m6 14v-7m4 7H3', ['113', '342', '58']),
    ('Projects', 'Projects', '#2F8F7B', 'M4 6h16M4 12h10M4 18h6', ['30', '12', '7']),
    ('Marketing', 'Campaigns', '#2A7DC0', 'M4 10v4l11 5V5L4 10Zm11 0h3a2 2 0 0 1 0 4h-3', ['21', '8', '14']),
    ('SEO Tools', 'Traffic', '#6B3FA0', 'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14Zm5-2 5 5', ['21k', '96k', '4k']),
    ('Administrator', 'People', '#3A4A8A', 'M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6l-8-3Z', ['2', '5', '1']),
]
TENANTS = [('MicroPyramid', '#B8EF43'), ('RunCode', '#56C7F2'), ('Client workspace', '#F2A65A')]
MESS = [  # scatter (rig fractions), rotation, scale, mess style index
    (.16, .2, -11, 1.05, 0), (.8, .14, 8, .9, 1), (.1, .62, 6, .95, 2),
    (.86, .56, -7, 1.1, 3), (.32, .88, -4, .85, 4), (.7, .9, 10, 1, 5),
]
mods = ''.join(
    f'<li class="pt-mod" data-mess="{m[4]}" data-s="{m[0]},{m[1]},{m[2]},{m[3]}" style="--c:{c}">'
    f'<i class="pt-ico"><svg viewBox="0 0 24 24"><path d="{p}"/></svg></i>'
    f'<span class="pt-nm"><b>{e(n)}</b><small>{e(l)} <em data-v="{",".join(v)}">{v[0]}</em></small></span>'
    f'<span class="pt-dot"></span></li>'
    for (n, l, c, p, v), m in zip(MODS, MESS))
pt_dev = (f'<div class="pt-head"><span class="pt-bar">Companies</span>'
          f'<span class="pt-switch" data-tenants="{e("|".join(t for t, _ in TENANTS))}" data-tc="{"|".join(c for _, c in TENANTS)}"><i></i><b>{TENANTS[0][0]}</b><svg viewBox="0 0 24 24"><path d="m7 10 5 5 5-5"/></svg></span></div>'
          f'<ol class="pt-list">{mods}</ol>')
FLOW = ['Dashboard', 'List', 'Detail']
pt_scene = f'''<div class="mx-scene" aria-hidden="true">
          <div class="mx-rig pt-rig">
            {phone('assets/img/v3/mobile_app/pietrack/pietrack_spiraldeck/screen_22.webp', 'pt-side pt-l', tag=('HR dashboard', 'Hours, roles and leave'))}
            {phone('assets/img/v3/mobile_app/pietrack/pietrack_spiraldeck/screen_29.webp', 'pt-side pt-r', tag=('Team chat', 'Beside the work'))}
            {phone('', 'pt-main', inner=pt_dev, tag=('Workspace', 'Company first, then module'))}
            <ol class="pt-flow">{"".join(f"<li><b>{f}</b></li>" for f in FLOW)}<i class="pt-run"></i></ol>
          </div>
        </div>'''
pt = f'''<div class="mx mx--pt" data-mx="pt" id="mob-pietrack">
      <div class="mx-pin">
        <div class="mx-bg" aria-hidden="true"></div>
        {copy('03', 'PieTrack', 'Live · now SpiralDeck', 'Workforce, HR and sales suite &middot; iOS + Android',
              'Six modules, one login.',
              [('Six ways of doing things', 'HR, sales, projects, marketing, SEO and admin had each grown on its own, and nothing told you whose company you were in.'),
               ('Tenant before module', 'Whose data am I looking at is the first control. Switch company and all six modules follow.'),
               ('One flow everywhere', 'Dashboard &rarr; list &rarr; detail in every module, with team chat beside the work. 51 mobile screens on one set of components.')],
              ['Before', 'Tenant', 'Flow'],
              [('6', 'business modules'), ('51', 'screens designed'), ('3', 'shared UI layers')],
              'Lead UI/UX designer: mobile IA, interaction flows and the components that keep web and mobile aligned.')}
        {pt_scene}
      </div>
    </div>'''

block = ('<!-- MOBILE-STAGES:START (tools/v3/mobile_stages.py) -->\n    <div class="mx-stages">\n    '
         + hx + '\n    ' + ip + '\n    ' + pt + '\n    </div>\n    <!-- MOBILE-STAGES:END -->').replace('\n', NL)

if '<!-- MOBILE-STAGES:START' in src:
    src = re.sub(r'<!-- MOBILE-STAGES:START.*?<!-- MOBILE-STAGES:END -->', lambda m: block, src, count=1, flags=re.S)
else:
    # first run: close the .wrap after the section head, drop the old card grid, reopen .wrap for the craft row
    a = src.index('<div class="mob-grid">')
    b = src.index('<!-- The hiring-manager payload')
    head_end = src.rindex('</div>', 0, a) + len('</div>')  # end of .shead
    src = (src[:head_end] + NL + '    </div>' + NL + NL + '    ' + block + NL + NL + '    <div class="wrap">' + NL + '      '
           + src[b:])
open(ROOT + 'index.html', 'w', encoding='utf-8', newline='').write(src)

# stylesheet + script links (once)
src = open(ROOT + 'index.html', encoding='utf-8', newline='').read()
if 'v3-mobile.css' not in src:
    src = src.replace('<link rel="stylesheet" href="assets/css/v3.css">', '<link rel="stylesheet" href="assets/css/v3.css">' + NL + '<link rel="stylesheet" href="assets/css/v3-mobile.css">', 1)
if 'v3-mobile.js' not in src:
    src = src.replace('<script src="assets/js/v3.js"></script>', '<script src="assets/js/v3.js"></script>' + NL + '<script src="assets/js/v3-mobile.js"></script>', 1)
open(ROOT + 'index.html', 'w', encoding='utf-8', newline='').write(src)
print('ok')
