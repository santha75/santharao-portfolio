# Convert every raster image the page references into WebP under assets/img/v3/,
# mirroring the original path. Originals are left untouched.
# Writes a JSON map {old_path: new_path} for the page/script rewrite step.
import json, os, re, sys
from PIL import Image

ROOT = r'D:\santharao-portfolio'
os.chdir(ROOT)
src = open('index.html', encoding='utf-8').read() + open('assets/js/main.js', encoding='utf-8').read()
refs = set(re.findall(r'assets/img/(?!v3/)[^"\'>]+?\.(?:png|jpe?g)', src))
refs.discard('assets/img/apple-touch-icon.png')

def max_width(p):
    if p.startswith('assets/img/screens/'): return 1600
    if p.startswith('assets/img/mobile_app/'): return 828
    if p.startswith('assets/img/people/'): return 320
    if p.startswith('assets/img/logos/'): return 640
    if 'portrait' in p: return 960
    return 1200

out = {}
before = after = 0
for p in sorted(refs):
    if not os.path.exists(p):
        print('MISSING', p); continue
    im = Image.open(p)
    im.load()
    has_alpha = im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info)
    im = im.convert('RGBA' if has_alpha else 'RGB')
    mw = max_width(p)
    if im.width > mw:
        im = im.resize((mw, round(im.height * mw / im.width)), Image.LANCZOS)
    if im.height > 16383:  # WebP hard limit
        im = im.resize((round(im.width * 16383 / im.height), 16383), Image.LANCZOS)
    dst = 'assets/img/v3/' + os.path.splitext(p[len('assets/img/'):])[0] + '.webp'
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im.save(dst, 'WEBP', quality=82, method=6)
    a, b = os.path.getsize(p), os.path.getsize(dst)
    if b >= a:
        os.remove(dst); print('KEEP original', p); continue
    before += a; after += b
    out[p] = dst
    print(f'{a//1024:6d}KB -> {b//1024:5d}KB  {im.width}x{im.height}  {p}')

json.dump(out, open(sys.argv[1], 'w'), indent=1)
print(f'TOTAL {before/1048576:.1f}MB -> {after/1048576:.1f}MB, {len(out)} files')
