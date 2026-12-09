# Project sheets for index-v3 "All 34 projects" (re-runnable).
# Source of truth: D:\santha_website\site_v11\assets\data\projects.js (34 projects: story, facts,
# approach, layers, galleries, decisions). This script
#   1. copies every image a project uses into assets/img/v4/proj/<slug>/ (skips files already there),
#   2. writes assets/data/v3-projects.js  ->  window.V3_PROJECTS = { slug: {...} }
# The sheet itself (markup + motion) is assets/js/v3-sheet.js, styles assets/css/v3-sheet.css.
# Rules kept here so a re-run can't undo them:
#   * draft (unapproved) quotes are never exported;
#   * PieTrack screen_22 / screen_29 are excluded (real names and leave reasons; see v3-separate-page memory);
#   * live-site facts checked on 2026-11-13 override older site_v11 copy (Smile name, The Skill Site);
#   * Health Xperts gets the redesign screens captured from D:\healthxperts (demo data only).
import json, os, shutil, subprocess

V11 = 'D:/santha_website/site_v11/'
ROOT = 'D:/santharao-portfolio/'
OUT_IMG = 'assets/img/v4/proj/'

raw = subprocess.run(['node', '-e', "global.window={};require('./assets/data/projects.js');process.stdout.write(JSON.stringify(window.SN_PROJECTS))"],
                     cwd=V11, capture_output=True, text=True, encoding='utf-8', check=True).stdout
P = json.loads(raw)

EXCLUDE = {'assets/img/mob/pietrack/pietrack_spiraldeck/screen_22.webp', 'assets/img/mob/pietrack/pietrack_spiraldeck/screen_29.webp'}
CASE = {'brightcone': 'case-brightcone.html', 'formulary': 'case-formulary.html', 'veridx': 'case-veridx.html'}
LIVE = {'smile': 'https://thesmilegalleries.com/', 'theskillsite': 'https://theskillsite.com/', 'online-compiler': 'https://onlinecompiler.io/',
        'brightcone': 'https://www.brightcone.ai/', 'formulary': 'https://formularyiq.inpharmd.com/', 'veridx': 'https://veridx.ai/',
        'runcode': 'https://runcode.io/', 'discoveredby': 'https://discoveredby.ai/', 'redriver': 'https://redriver.one/'}
TEXT_FIX = [
    ('"hl":["−25% handoff time","one shared system of tokens and components across product, marketing and sales"]',
     '"hl":["~25% faster handoff (my estimate)","one Figma style guide behind every screen"]'),
    ('["−25%","design-to-dev handoff time"]',
     '["~25%","faster handoff to developers (estimate)"]'),
    ('["One system, three verticals","Tokens and components shared across product, marketing and sales, so healthcare, transport and comms launched without a redesign."]',
     '["One style guide, three verticals","One Figma style guide for colour, type and buttons, so healthcare, transport and comms launched without a redesign."]'),
    ('["70","components (Health Xperts)"]',
     '["70","components (Health Xperts, generated with Claude Code)"]'),
    ('"name":"Health Xperts","kind":"Clinic platform · web + mobile","cats":["Healthcare","Mobile","Design systems"],"year":"2026","role":"Product design + build"',
     '"name":"Health Xperts","kind":"Clinic platform · web + mobile","cats":["Healthcare","Mobile","Design systems"],"year":"2026","role":"Product design; built with Claude Code"'),
]

OVERRIDE = {
    'smile': dict(name='The Smile Galleries', status='Live'),
    'theskillsite': dict(kind='Teaching & assessment platform', status='Live',
                         line='Lessons, recorded and written work, and code marked by the teacher’s own tests, in one gradebook.',
                         goal='One place to teach any subject: build a course, run a batch, mark every kind of work and report to each client.'),
    'online-compiler': dict(status='Live'),
}
_UNUSED_HX_DESK = [('desk-manager', 'Clinic manager · the day at a glance'), ('desk-frontdesk', 'Front desk · who is waiting, who pays'),
           ('desk-doctor', 'Doctor · the consultation'), ('desk-pharmacist', 'Pharmacist · prescription queue'),
           ('desk-owner', 'Platform owner · every clinic'), ('desk-patient', 'Patient web · the whole family')]
_UNUSED_HX_APP = [('app-signin', 'Sign in with a mobile number'), ('app-family', 'One phone, the whole family'), ('app-booking', 'Choose a doctor'),
          ('app-prescription', 'The prescription'), ('app-medicines', 'Dose reminders by meal'), ('app-pharmacy', 'Collect at the pharmacy'),
          ('app-doctor', 'Doctor app · today’s list')]

copied = 0
def img(o):
    """copy one site_v11 image into the project folder; returns {src,w,h} or None"""
    global copied, _slug
    if not o or not o.get('u') or o['u'] in EXCLUDE:
        return None
    src = V11 + o['u']
    parts = o['u'].split('/')
    name = parts[-1] if parts[-2] in ('work', _slug, 'p') else parts[-2] + '-' + parts[-1]
    dest_rel = f'{OUT_IMG}{_slug}/{name}'
    dest = ROOT + dest_rel
    if not os.path.exists(dest):
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(src, dest)
        copied += 1
    return {'src': dest_rel, 'w': o.get('w') or 0, 'h': o.get('h') or 0}

FULL_MAN = ROOT + 'assets/img/v4/full/pages.json'
FULL = json.load(open(FULL_MAN, encoding='utf-8')) if os.path.exists(FULL_MAN) else {}
out = {}
for p in P:
    _slug = p['slug']
    seen = set()
    def once(o):
        r = img(o)
        if not r or r['src'] in seen:
            return None
        seen.add(r['src']); return r
    cover = img(p.get('cover'))
    layers = []
    for l in p.get('layers') or []:
        r = img(l[0])
        if r: layers.append({**r, 'title': l[1], 'text': l[2]})
    for l in layers: seen.add(l['src'])
    if cover: seen.add(cover['src'])
    gallery = [g for g in (once(x) for x in (p.get('gallery') or [])) if g]
    decisions = []
    for d in p.get('decisions') or []:
        decisions.append({'title': d[0], 'text': d[1], 'why': d[2], 'trade': d[3], 'img': img(d[4]) if len(d) > 4 else None})
    groups = []
    if _slug == 'healthxperts':
        # every page of the redesign, captured by tools/v3/hx_capture.js (manifest: hx-pages.json)
        base = f'{OUT_IMG}healthxperts/all/'
        man = json.load(open(ROOT + base + 'hx-pages.json', encoding='utf-8'))
        def items(keys):
            return [{'src': base + k + '.webp', 'w': man[k]['w'], 'h': man[k]['h'], 'cap': man[k]['title'].split(' · ')[0]} for k in keys]
        app = sorted(k for k in man if man[k]['group'] == 'app')
        doc_app = [k for k in app if k.split('__')[1].startswith(('doctor-', 'consult-'))]
        pat_app = [k for k in app if k not in doc_app]
        ROLES = [('patient', 'Patient web portal'), ('clinic-manager', 'Clinic manager'), ('front-desk', 'Front desk'),
                 ('doctor', 'Doctor workspace'), ('pharmacist', 'Pharmacist'), ('platform-owners', 'Platform owner')]
        groups = [{'title': f'Patient app · {len(pat_app)} screens', 'kind': 'phone', 'items': items(pat_app)},
                  {'title': f'Doctor app · {len(doc_app)} screens', 'kind': 'phone', 'items': items(doc_app)}]
        for g, t in ROLES:
            ks = sorted(k for k in man if man[k]['group'] == g)
            groups.append({'title': f'{t} · {len(ks)} screens', 'kind': 'desk', 'items': items(ks)})
    c = p.get('contrast')
    rec = {
        'slug': _slug, 'name': p['name'], 'kind': p.get('kind', ''), 'cats': p.get('cats', []), 'year': p.get('year', ''),
        'role': p.get('role', ''), 'client': p.get('client', ''), 'platform': p.get('platform', ''), 'status': p.get('status', ''),
        'tint': p.get('tint', '#0B1320'), 'line': p.get('line', ''), 'headline': p.get('headline', ''), 'intro': p.get('intro', ''),
        'goal': p.get('goal', ''), 'users': p.get('users', ''), 'problem': p.get('problem', ''),
        'hl': p.get('hl'), 'facts': p.get('facts') or [], 'steps': p.get('steps') or [],
        'tools': p.get('tools') or [], 'stack': p.get('stack') or [],
        'cover': cover, 'layers': layers, 'gallery': gallery, 'groups': groups, 'decisions': decisions,
        'contrast': c if c and c.get('before') else None, 'audience': p.get('audience') or [],
        'live': LIVE.get(_slug) or p.get('link') or '', 'case': CASE.get(_slug, ''), 'note': p.get('note', ''),
    }
    rec.update(OVERRIDE.get(_slug, {}))
    # full-length pages (tools/v3/capture_pages.js): shown whole, so the 1280x800 slices of the same
    # pages (cover / gallery crops) are dropped; phone app screens and app-view screens stay
    fp = FULL.get(_slug) or []
    if fp:
        pages = []
        for it in fp:
            if not pages or pages[-1]['url'] != it['url']:
                pages.append({'title': it['title'] or it['url'], 'url': it['url'], 'mobile': it.get('mobile', False), 'frames': it.get('frames', False), 'parts': []})
            pages[-1]['parts'].append({'src': it['src'], 'w': it['w'], 'h': it['h']})
        rec['pages'] = pages
        rec['cover'] = None
        rec['gallery'] = [g for g in rec['gallery'] if g['w'] < 1000 and g['h'] / max(1, g['w']) > 1.55]
    else:
        rec['pages'] = []
    out[_slug] = rec

os.makedirs(ROOT + 'assets/data', exist_ok=True)
with open(ROOT + 'assets/data/v3-projects.js', 'w', encoding='utf-8', newline='\n') as f:
    f.write('/* generated by tools/v3/project_sheets.py from site_v11 projects.js — do not edit by hand */\n')
    js = json.dumps(out, ensure_ascii=False, separators=(',', ':'))
    # 2026-12-09 honesty pass: Brightcone = Figma style guide + estimated ~25%; Health Xperts built with Claude Code
    for a, b in TEXT_FIX:
        js = js.replace(a, b)
    f.write('window.V3_PROJECTS=' + js + ';\n')
n_img = sum(1 + len(r['layers']) + len(r['gallery']) + sum(len(g['items']) for g in r['groups']) for r in out.values())
print('ok', len(out), 'projects;', copied, 'images copied;', n_img, 'image slots')
