# Hero sunrise scene for index-v3.html (re-runnable: replaces the scene if present).
# The About section ends the page at dusk; the hero opens it at dawn with the same landscape language.
# Ridges are generated with midpoint displacement so the silhouettes read as real mountains.
import random, re

ROOT = 'D:/santharao-portfolio/'
html = open(ROOT + 'index-v3.html', encoding='utf-8', newline='').read()
NL = '\r\n' if '\r\n' in html else '\n'

def ridge(seed, base, amp, rough, peaks=()):
    """A 1600-wide silhouette: midpoint displacement plus a few named peaks (x, height)."""
    rnd = random.Random(seed)
    n = 128
    ys = [0.0] * (n + 1)
    step, scale = n, amp
    ys[0], ys[n] = rnd.uniform(-amp, amp) * .4, rnd.uniform(-amp, amp) * .4
    while step > 1:
        half = step // 2
        for i in range(half, n, step):
            ys[i] = (ys[i - half] + ys[i + half]) / 2 + rnd.uniform(-scale, scale)
        step, scale = half, scale * rough
    pts = []
    for i, y in enumerate(ys):
        x = 1600 * i / n
        for px, ph, pw in peaks:
            y -= ph * max(0.0, 1 - abs(x - px) / pw) ** 1.6
        pts.append((x, base + y))
    return pts

def path(pts):
    d = 'M0,900 L' + ' L'.join(f'{x:.0f},{y:.1f}' for x, y in pts) + ' L1600,900 Z'
    return d

def line(pts, x0, x1):
    sel = [(x, y) for x, y in pts if x0 <= x <= x1]
    return 'M' + ' L'.join(f'{x:.0f},{y:.1f}' for x, y in sel)

# far range = one vector path drawn with the pen tool: it climbs steadily (no dips) to a summit
# under the sun, where the anchor is selected and its bezier handles show.
# Each segment is (control 1, control 2, end); handles mirror across every anchor so the curve stays smooth.
PEN_START = (0, 626)
PEN = [((150, 622), (290, 612), (430, 606)),
       ((570, 600), (720, 592), (860, 580)),
       ((1000, 568), (1180, 498), (1270, 498)),   # summit: horizontal handles
       ((1360, 498), (1470, 540), (1600, 546))]
PEN_D = f'M{PEN_START[0]},{PEN_START[1]} ' + ' '.join(f'C{a[0]},{a[1]} {b[0]},{b[1]} {e[0]},{e[1]}' for a, b, e in PEN)
PEN_FILL = f'M0,900 L{PEN_START[0]},{PEN_START[1]} ' + PEN_D.split(' ', 1)[1] + ' L1600,900 Z'
ANCHORS = [PEN[0][2], PEN[1][2]]  # unselected anchors along the climb (hollow squares)
HANDLE_IN, HANDLE_OUT = PEN[2][1], PEN[3][0]

R2 = ridge(23, 650, 30, .55, [(180, 60, 220), (560, 40, 180), (1380, 50, 220)])
R3 = ridge(37, 700, 26, .52, [(980, 34, 260)])
R4 = ridge(41, 752, 20, .5)
R5 = ridge(53, 812, 16, .5, [(120, 40, 300)])

BIRD = ('<g class="hs-bird" transform="translate({x},{y}) scale({s})" opacity="{o}">'
        '<path class="hs-wing hs-wing-l" style="--fp:{fp}s;--fd:{fd}s" d="M0,0 C-3,-2.6 -7,-4.2 -12,-3.4 C-14,-3.1 -15.5,-2 -17,-.6"/>'
        '<path class="hs-wing hs-wing-r" style="--fp:{fp}s;--fd:{fd}s" d="M0,0 C3,-2.6 7,-4.2 12,-3.4 C14,-3.1 15.5,-2 17,-.6"/></g>')
birds = ''.join(BIRD.format(**b) for b in [
    dict(x=0, y=0, s=1.0, o=.8, fp=1.9, fd=0), dict(x=-26, y=-13, s=.88, o=.7, fp=2.1, fd=-.7),
    dict(x=-50, y=-24, s=.78, o=.6, fp=1.75, fd=-1.2), dict(x=-24, y=15, s=.92, o=.7, fp=2, fd=-1.5),
    dict(x=-48, y=28, s=.78, o=.58, fp=1.8, fd=-.9)])

rnd = random.Random(7)
stars = ''.join(f'<circle cx="{rnd.uniform(0,1600):.0f}" cy="{rnd.uniform(0,360)**1.0:.0f}" r="{rnd.choice([.6,.8,1,1.3])}" opacity="{rnd.uniform(.18,.5):.2f}"/>' for _ in range(40))

SX, SY = 1270, 512  # sun centre, rising behind the pen path's summit (1270, 498)

SCENE = f'''<div class="hs-scene" aria-hidden="true">
    <svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg" focusable="false">
    <defs>
      <linearGradient id="hsSky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" class="hs-s0"/><stop offset=".3" class="hs-s1"/><stop offset=".46" class="hs-s2"/>
        <stop offset=".56" class="hs-s3"/><stop offset=".64" class="hs-s4"/><stop offset=".7" class="hs-s5"/>
      </linearGradient>
      <radialGradient id="hsBand" cx=".5" cy=".5" r=".5"><stop offset="0" class="hs-g0"/><stop offset=".45" class="hs-g1"/><stop offset="1" class="hs-g2"/></radialGradient>
      <radialGradient id="hsBloom"><stop offset="0" class="hs-b0"/><stop offset=".3" class="hs-b1"/><stop offset="1" class="hs-b2"/></radialGradient>
      <radialGradient id="hsSun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fbfff0"/><stop offset=".5" stop-color="#e9fbb4"/><stop offset=".85" stop-color="#c9f36b"/><stop offset="1" stop-color="#b8ef43"/></radialGradient>
      <linearGradient id="hsRay" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e6f8b8" stop-opacity=".3"/><stop offset=".45" stop-color="#e6f8b8" stop-opacity=".06"/><stop offset="1" stop-color="#e6f8b8" stop-opacity="0"/></linearGradient>
      <filter id="hsSoft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14"/></filter>
      <linearGradient id="hsRim" gradientUnits="userSpaceOnUse" x1="{SX-560}" y1="0" x2="{SX+560}" y2="0">
        <stop offset="0" stop-color="#d9f59a" stop-opacity="0"/><stop offset=".5" stop-color="#e6f8b8" stop-opacity=".8"/><stop offset="1" stop-color="#d9f59a" stop-opacity="0"/>
      </linearGradient>
      <linearGradient id="hsFar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="hs-f0"/><stop offset="1" class="hs-f1"/></linearGradient>
      <radialGradient id="hsMist"><stop offset="0" class="hs-m0"/><stop offset="1" class="hs-m1"/></radialGradient>
    </defs>

    <rect width="1600" height="900" fill="url(#hsSky)"/>
    <rect width="1600" height="900" class="hs-flat"/>
    <g class="hs-stars">{stars}</g>

    <!-- depth layers, far to near: data-z drives the pointer/scroll parallax in v3.js (near hills move most) -->
    <g class="hs-layer" data-z=".06"><g class="hs-lay-sun">
      <ellipse cx="{SX}" cy="{SY+60}" rx="1100" ry="170" fill="url(#hsBand)" class="hs-band"/>
      <circle cx="{SX}" cy="{SY}" r="335" fill="url(#hsBloom)" class="hs-bloom"/>
      <circle cx="{SX}" cy="{SY}" r="50" fill="url(#hsSun)" class="hs-sun"/>
    </g></g>

    <!-- far ridge: drawn by the pen tool (v3.js) -->
    <g class="hs-layer" data-z=".2"><g class="hs-lay-far">
    <path d="{PEN_FILL}" fill="url(#hsFar)" class="hs-far-fill"/>
    <path class="hs-chart" pathLength="1" d="{PEN_D}"/>
    <g class="hs-pts">{''.join(f'<rect x="{x-3.5}" y="{y-3.5}" width="7" height="7" class="hs-pt"/>' for x, y in ANCHORS)}</g>
    <g class="hs-peak">
      <path d="M{HANDLE_IN[0]},{HANDLE_IN[1]} H{HANDLE_OUT[0]}" class="hs-handle"/>
      <circle cx="{HANDLE_IN[0]}" cy="{HANDLE_IN[1]}" r="3.6" class="hs-knob"/><circle cx="{HANDLE_OUT[0]}" cy="{HANDLE_OUT[1]}" r="3.6" class="hs-knob"/>
      <rect x="{SX-5}" y="493" width="10" height="10" class="hs-anchor"/>
    </g>
    <g class="hs-pen" transform="translate({PEN_START[0]},{PEN_START[1]})"><g class="hs-pen-r" transform="rotate(38) scale(1.15)">
      <path d="M0,0 L-6.5,-12 L-6.5,-18 L6.5,-18 L6.5,-12 Z" class="hs-pen-nib"/>
      <path d="M0,-1.5 V-8.5" class="hs-pen-slit"/><circle cx="0" cy="-10.2" r="1.6" class="hs-pen-cap"/>
      <rect x="-6.5" y="-25" width="13" height="5.5" rx="1.5" class="hs-pen-cap"/>
    </g></g>
    </g></g>

    <!-- nearer hills land as layers, one after another -->
    <g class="hs-layer" data-z=".42"><g class="hs-lay-in" style="--li:0">
    <ellipse cx="{SX-40}" cy="610" rx="620" ry="30" fill="url(#hsMist)" class="hs-mist" style="--dx:60px;--p:34s"/>
    <path class="hs-r2" d="{path(R2)}"/>
    <path d="{line(R2, SX-560, SX+560)}" fill="none" stroke="url(#hsRim)" stroke-width="1.2" class="hs-rim" opacity=".55"/>
    </g></g>
    <g class="hs-layer" data-z=".62"><g class="hs-lay-in" style="--li:1">
    <ellipse cx="460" cy="700" rx="620" ry="34" fill="url(#hsMist)" class="hs-mist" style="--dx:-50px;--p:40s;--dl:-12s"/>
    <path class="hs-r3" d="{path(R3)}"/>
    </g></g>
    <g class="hs-layer" data-z=".82"><g class="hs-lay-in" style="--li:2">
    <ellipse cx="1000" cy="752" rx="560" ry="26" fill="url(#hsMist)" class="hs-mist hs-mist--low" style="--dx:40px;--p:46s;--dl:-20s"/>
    <path class="hs-r4" d="{path(R4)}"/>
    </g></g>
    <g class="hs-layer" data-z="1"><g class="hs-lay-in" style="--li:3">
    <path class="hs-r5" d="{path(R5)}"/>
    </g></g>

    <!-- design-tool overlays for the intro only: the gradient tool fills the sky, the ellipse tool draws the sun -->
    <g class="hs-tools">
      <g class="hs-grad">
        <path d="M1460,150 V560" pathLength="1" class="hs-grad-shadow"/><path d="M1460,150 V560" pathLength="1" class="hs-grad-line"/>
        <circle cx="1460" cy="150" r="7" class="hs-grad-stop hs-grad-a"/><circle cx="1460" cy="560" r="7" class="hs-grad-stop hs-grad-b"/>
        <g class="hs-grad-tag"><rect x="1384" y="140" width="62" height="20" rx="4"/><text x="1415" y="154" text-anchor="middle">Linear</text></g>
      </g>
      <g class="hs-ell">
        <rect x="{SX-50}" y="{SY-50}" width="100" height="100" class="hs-ell-box"/>
        <rect x="{SX-54}" y="{SY-54}" width="8" height="8" class="hs-ell-h"/><rect x="{SX+46}" y="{SY-54}" width="8" height="8" class="hs-ell-h"/>
        <rect x="{SX-54}" y="{SY+46}" width="8" height="8" class="hs-ell-h"/><rect x="{SX+46}" y="{SY+46}" width="8" height="8" class="hs-ell-h"/>
        <g class="hs-ell-tag"><rect x="{SX-38}" y="{SY+62}" width="76" height="20" rx="4"/><text x="{SX}" y="{SY+76}" text-anchor="middle">100 × 100</text></g>
      </g>
    </g>
    </svg>
  </div>
'''.replace('\n', NL)

if 'class="hs-scene"' in html:
    a = html.index('<div class="hs-scene"')
    b = html.index('</svg>', a)
    b = html.index('</div>', b) + len('</div>')
    b = html.index('\n', b) + 1
    html = html[:a] + SCENE.lstrip() + html[b:]
else:
    anchor = '    <div class="hero-glow" aria-hidden="true"></div>' + NL
    assert html.count(anchor) == 1
    html = html.replace(anchor, anchor + '    ' + SCENE)
    html = html.replace('<section class="hero" data-hero="portrait">', '<section class="hero has-scene" data-hero="portrait">', 1)
assert html.count('class="hs-scene"') == 1 and 'class="hero has-scene"' in html
open(ROOT + 'index-v3.html', 'w', encoding='utf-8', newline='').write(html)
print('ok', len(SCENE))
