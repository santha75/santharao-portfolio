# Hero sunrise scene for index.html (re-runnable: replaces the scene if present).
# The About section ends the page at dusk; the hero opens it at dawn with the same landscape language.
# Ridges are generated with midpoint displacement so the silhouettes read as real mountains.
import math, random, re

ROOT = 'D:/santharao-portfolio/'
html = open(ROOT + 'index.html', encoding='utf-8', newline='').read()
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

# ---- pencil sketch of the same scene (the intro): drawn first, then washed into colour from the sun ----
# The hand wobble is baked into the geometry here (jittered points, two passes per line), so the
# browser runs no live filters while the reveal animates.
def bez(p0, c1, c2, e, t):
    u = 1 - t
    return (u**3*p0[0] + 3*u*u*t*c1[0] + 3*u*t*t*c2[0] + t**3*e[0],
            u**3*p0[1] + 3*u*u*t*c1[1] + 3*u*t*t*c2[1] + t**3*e[1])
PEN_PTS = [PEN_START]
_p0 = PEN_START
for _c1, _c2, _e in PEN:
    PEN_PTS += [bez(_p0, _c1, _c2, _e, i / 32) for i in range(1, 33)]
    _p0 = _e
sk = random.Random(91)
def wobble(pts, amp=.9, dy=0.0, dx=0.0, a=0.0, b=1.0):
    n = len(pts); sel = pts[int(a * (n - 1)):int(b * (n - 1)) + 1]
    return 'M' + ' L'.join(f'{x + dx + sk.uniform(-amp, amp) * .6:.1f},{y + dy + sk.uniform(-amp, amp):.1f}' for x, y in sel)
def shape(pts):
    return 'M0,900 L' + ' L'.join(f'{x:.0f},{y:.1f}' for x, y in pts) + ' L1600,900 Z'
def sk_circle(cx, cy, r, amp, start):
    pts = [(cx + (r + sk.uniform(-amp, amp)) * math.cos(start + 2 * math.pi * i / 48 * 1.06),
            cy + (r + sk.uniform(-amp, amp)) * math.sin(start + 2 * math.pi * i / 48 * 1.06)) for i in range(49)]
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
SK_RIDGES = [('far', PEN_PTS, 'A'), ('r2', R2, 'A'), ('r3', R3, 'B'), ('r4', R4, 'B'), ('r5', R5, 'C')]
# Painting order (the intro's second half): sky first, top to bottom, then each ridge far to near, each
# with a soft brush sweeping left to right. Every region is a "band" (paper + hatching) masked by its own
# brush; its pencil lines live in a separate "ink" group that stays on the fresh colour a moment, then
# dissolves. Ink groups are clipped above the next nearer ridge, so occluded pencil never shows through.
WASH_SKY = 1.6                           # s: when the sky wash starts (the sketch is finished by then)
WASH = [1.9, 2.1, 2.3, 2.45, 2.6]        # s: when each ridge wash starts, far to near; all painted by ~3.8s
def above(pts):
    """Region above a ridge crest (where a farther ridge's pencil may show)."""
    return 'M0,0 H1600 V' + f'{pts[-1][1]:.1f} L' + ' L'.join(f'{x:.0f},{y:.1f}' for x, y in reversed(pts)) + ' Z'
SK_CLIPS = f'<clipPath id="hsSkClipSky"><path d="{above(PEN_PTS)}"/></clipPath>' + ''.join(f'<clipPath id="hsSkClip{i}"><path d="{above(SK_RIDGES[i + 1][1])}"/></clipPath>' for i in range(len(SK_RIDGES) - 1))
SK_MASKS = (f'<mask id="hsWashSky" maskUnits="userSpaceOnUse" x="0" y="0" width="1600" height="900">'
            f'<rect x="0" y="-1440" width="1600" height="2800" fill="url(#hsBrushY)" class="hs-brush hs-brush-y" style="--wd:{WASH_SKY}s"/></mask>'
            + ''.join(f'<mask id="hsWash{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="1600" height="900">'
                      f'<rect x="-2120" y="0" width="4000" height="900" fill="url(#hsBrushX)" class="hs-brush hs-brush-x" style="--wd:{w}s"/></mask>'
                      for i, w in enumerate(WASH)))
def sketch_group():
    out = []
    # the sheet itself, washed top to bottom as the sky is painted
    out.append('<g mask="url(#hsWashSky)"><rect width="1600" height="900" class="hs-sk-bg"/><rect width="1600" height="900" fill="url(#hsGrain)"/></g>')
    # ridge bands, far to near: paper (hides what is behind it) and hatching, each under its own brush
    for i, (name, pts, hatch) in enumerate(SK_RIDGES):
        d = .3 + i * .12
        out.append(f'<g mask="url(#hsWash{i})"><path d="{shape(pts)}" class="hs-sk-paper"/>'
                   f'<path d="{shape(pts)}" fill="url(#hsHatch{hatch})" class="hs-sk-hatch" style="--sd:{d + .35:.2f}s"/></g>')
    # sky ink: construction marks, sky strokes, the sun; lingers on the painted sky, then lifts
    sky = [f'<path d="M40,560 H1560" pathLength="1" class="hs-sk-guide" style="--sd:.1s"/>',
           f'<path d="M{SX-78},{SY} H{SX+78} M{SX},{SY-78} V{SY+40}" pathLength="1" class="hs-sk-guide" style="--sd:.25s"/>']
    for i, (x, y, w) in enumerate([(930, 300, 260), (1010, 336, 340), (880, 384, 220), (1120, 410, 300), (960, 446, 180)]):
        sky.append(f'<path d="{wobble([(x + w * k / 12, y + k * .4) for k in range(13)], .7)}" pathLength="1" class="hs-sk-sky" style="--sd:{.3 + i * .07:.2f}s"/>')
    sky.append(f'<path d="{sk_circle(SX, SY, 50, 1.2, -1.2)}" pathLength="1" class="hs-sk-line" style="--sd:.35s"/>')
    sky.append(f'<path d="{sk_circle(SX + 1.5, SY - 1, 52.5, 1.6, 2.1)}" pathLength="1" class="hs-sk-line hs-sk-soft" style="--sd:.5s"/>')
    out.append(f'<g class="hs-sk-ink" clip-path="url(#hsSkClipSky)" style="--fd:{WASH_SKY + .7:.2f}s">' + ''.join(sky) + '</g>')
    # ridge ink, each fading a beat after its own wash
    for i, (name, pts, hatch) in enumerate(SK_RIDGES):
        d = .3 + i * .12
        clip = f' clip-path="url(#hsSkClip{i})"' if i < len(SK_RIDGES) - 1 else ''
        out.append(f'<g class="hs-sk-ink"{clip} style="--fd:{WASH[i] + .7:.2f}s">'
                   f'<path d="{wobble(pts, .9)}" pathLength="1" class="hs-sk-line" style="--sd:{d:.2f}s"/>'
                   f'<path d="{wobble(pts, 1.4, dy=1.6, dx=1.0, a=.04, b=.93)}" pathLength="1" class="hs-sk-line hs-sk-soft" style="--sd:{d + .12:.2f}s"/></g>')
    return '\n      '.join(out)
SKETCH = sketch_group()

# ---- ordered (Bayer) dither: the painted scene ends as a dotted print (user's reference, 2026-11-13) ----
# A 4x4 Bayer threshold tile (each cell DOT viewBox units) is added to the image, then every colour channel
# is snapped to LEVELS steps, so gradients become the classic checker dots. Text sits outside the svg.
DOT, LEVELS = 3, 4
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
_cells = ''.join(f"<rect x='{x*DOT}' y='{y*DOT}' width='{DOT}' height='{DOT}' fill='%23{round((v+.5)/16*255):02x}{round((v+.5)/16*255):02x}{round((v+.5)/16*255):02x}'/>"
                 for y, row in enumerate(BAYER) for x, v in enumerate(row))
BAYER_URI = f"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='{4*DOT}' height='{4*DOT}' shape-rendering='crispEdges'%3E{_cells.replace('<', '%3C').replace('>', '%3E')}%3C/svg%3E"
def dither_filter(fid, levels):
    step = 1 / (levels - 1)
    table = ' '.join(f'{i*step:.3f}' for i in range(levels))
    return (f'<filter id="{fid}" filterUnits="userSpaceOnUse" x="0" y="0" width="1600" height="900" color-interpolation-filters="sRGB">'
            f'<feImage id="{fid}Img" href="{BAYER_URI}" x="0" y="0" width="{4*DOT}" height="{4*DOT}" preserveAspectRatio="none" result="bayer"/>'
            f'<feTile in="bayer" result="tile"/>'
            f'<feComposite in="SourceGraphic" in2="tile" operator="arithmetic" k1="0" k2="1" k3="{step:.4f}" k4="{-step/2:.4f}" result="nudged"/>'
            f'<feComponentTransfer in="nudged" result="print"><feFuncR type="discrete" tableValues="{table}"/>'
            f'<feFuncG type="discrete" tableValues="{table}"/><feFuncB type="discrete" tableValues="{table}"/></feComponentTransfer>'
            # clean paint <-> print: k2 = 1 - t, k3 = t; v3.js develops t from 0 to 1 after the paint has settled
            f'<feComposite id="{fid}Mix" in="SourceGraphic" in2="print" operator="arithmetic" k1="0" k2="0" k3="1" k4="0"/>'
            f'</filter>')
# dark: bold 4-step print; light: a finer 8-step dither so pale sky stays calm behind small text (v3.css swaps it)
DITHER_FILTER = dither_filter('hsDither', LEVELS) + dither_filter('hsDitherLight', 8)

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
      <pattern id="hsHatchA" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-38)"><path d="M0,0 V10" class="hs-sk-h"/></pattern>
      <pattern id="hsHatchB" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(-42)"><path d="M0,0 V7" class="hs-sk-h"/></pattern>
      <pattern id="hsHatchC" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(-40)"><path d="M0,0 V6 M3,0 H6" class="hs-sk-h"/></pattern>
      <filter id="hsNoise" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix type="saturate" values="0"/></filter>
      <pattern id="hsGrain" width="180" height="180" patternUnits="userSpaceOnUse"><rect width="180" height="180" filter="url(#hsNoise)" class="hs-sk-grain"/></pattern>
      <linearGradient id="hsBrushX" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000"/><stop offset=".4" stop-color="#000"/><stop offset=".52" stop-color="#fff"/><stop offset="1" stop-color="#fff"/></linearGradient>
      <linearGradient id="hsBrushY" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset=".36" stop-color="#000"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff"/></linearGradient>
      {SK_MASKS}
      {SK_CLIPS}
      {DITHER_FILTER}
    </defs>

    <g class="hs-dither" filter="url(#hsDither)">
    <rect width="1600" height="900" fill="url(#hsSky)"/>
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
    </g>

    <!-- intro: the same scene as a pencil sketch, then painted back to front: sky, then each ridge far to near -->
    <g class="hs-sketch">
      {SKETCH}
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
open(ROOT + 'index.html', 'w', encoding='utf-8', newline='').write(html)
print('ok', len(SCENE))
