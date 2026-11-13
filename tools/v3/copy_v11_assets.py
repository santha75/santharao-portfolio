# Copy the site_v11 images index-v3 needs into assets/img/v4/ (originals in D:\santha_website are only read).
# Project covers for the "all projects" index are resized to 640 px wide.
import json, os, re, subprocess
from PIL import Image

V11 = r'D:\santha_website\site_v11'
OUT = r'D:\santharao-portfolio\assets\img\v4'

def save(src, dst, width=None):
    im = Image.open(os.path.join(V11, src))
    im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
    if width and im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    p = os.path.join(OUT, dst)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    im.save(p, 'WEBP', quality=82, method=6)
    return im.size

# full-size screens used on cards, the process story and the mobile section
FULL = {
    'assets/img/p/cine-netra/v7.webp': 'cine-netra/v7.webp',
    'assets/img/p/cine-netra/notes.webp': 'cine-netra/notes.webp',
    'assets/img/p/cine-netra/lofi.webp': 'cine-netra/lofi.webp',
    'assets/img/p/cine-netra/v4.webp': 'cine-netra/v4.webp',
    'assets/img/p/online-compiler/final.webp': 'online-compiler/final.webp',
    'assets/img/p/discoveredby/final.webp': 'discoveredby/final.webp',
    'assets/img/p/theskillsite/s01.webp': 'theskillsite/s01.webp',
    'assets/img/sp/v3/mobile_app/healthxperts/patient/today.webp': 'healthxperts/patient-today.webp',
    'assets/img/sp/v3/mobile_app/healthxperts/patient/family.webp': 'healthxperts/patient-family.webp',
    'assets/img/sp/v3/mobile_app/healthxperts/doctor/today.webp': 'healthxperts/doctor-today.webp',
}
for src, dst in FULL.items():
    print(dst, save(src, dst))

# every project's cover, small, for the index
node = r"const fs=require('fs');const window={};eval(fs.readFileSync(process.argv[1],'utf8'));console.log(JSON.stringify(window.SN_PROJECTS.map(p=>({slug:p.slug,cover:p.cover&&p.cover.u}))))"
projects = json.loads(subprocess.check_output(['node', '-e', node, os.path.join(V11, 'assets/data/projects.js')], text=True))
for p in projects:
    print('cover', p['slug'], save(p['cover'], f"covers/{p['slug']}.webp", 640))
