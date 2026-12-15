"""Generates the Aatundu zebra logo and icons (pure vector SVG), then injects the mark into the splash
screen of docs/index.html.  Run:  python scripts/make_logo.py

The mark is a Hartmann's mountain zebra in profile (inspired by zebraMain.jpg): ears up, a standing
striped mane, and stripes that flow from the muzzle round the cheek and down the neck. Behind it, in the
icon, a Namibian sunset with a kopje on the horizon.  Every element carries a class (zb-*) so the splash
screen can animate it.
"""
import math, os, random, re

ROOT = os.path.join(os.path.dirname(__file__), '..')
OUT = os.path.join(ROOT, 'docs', 'icons')
os.makedirs(OUT, exist_ok=True)

INK = '#141210'      # zebra black (warm)
IVORY = '#FBF6EC'    # zebra white (warm ivory, like the sunlit coat)

# ---------------------------------------------------------------- silhouette (head + neck, facing left)
HEAD = ("M118 318 C 104 302 108 276 128 262 "            # muzzle top
        "C 160 238 196 204 226 172 "                     # nose bridge
        "C 244 152 262 140 282 136 "                     # forehead
        "C 306 132 330 140 350 154 "                     # poll (between the ears)
        "C 392 186 428 244 448 312 "                     # crest (mane line)
        "C 462 362 470 420 474 500 "                     # back of neck
        "L 300 500 "                                     # bottom of neck
        "C 300 452 292 414 270 384 "                     # throat
        "C 250 360 222 352 196 354 "                     # jaw
        "C 168 356 146 350 132 338 Z")                   # chin
# broad, leaf-shaped ears with dark tips
EAR_BACK = "M318 150 C 310 112 318 70 346 36 C 372 62 380 112 362 166 Z"
EAR_FRONT = "M266 150 C 250 112 254 66 276 28 C 306 52 320 102 312 146 Z"
EAR_FRONT_IN = "M276 136 C 266 108 268 78 281 52 C 298 74 304 106 300 134 Z"
EAR_BACK_IN = "M328 146 C 324 116 330 86 348 60 C 362 84 364 118 352 152 Z"
EAR_FRONT_TIP = "M262 60 C 268 44 272 34 276 28 C 290 40 298 52 304 64 C 290 56 276 56 262 60 Z"
EAR_BACK_TIP = "M332 66 C 336 52 340 44 346 36 C 356 46 364 58 368 70 C 356 62 344 62 332 66 Z"
MUZZLE = ("M100 330 C 92 300 104 270 128 256 C 146 246 160 242 170 246 "
          "C 180 266 184 300 178 326 C 172 346 156 360 136 356 C 120 352 106 344 100 330 Z")
MOUTH = "M118 340 C 134 346 150 346 166 340"
EYE = "M230 214 C 240 203 258 200 270 207 C 263 221 246 227 230 214 Z"
CHEEK = "M196 300 C 214 272 250 262 280 280"   # faint cheek contour line


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1])


def band(curve, w, taper=True):
    """A filled band of width w following a polyline (list of points)."""
    n = len(curve)
    L, R = [], []
    for k, (x, y) in enumerate(curve):
        a = curve[max(0, k - 1)]; b = curve[min(n - 1, k + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1
        nx, ny = -dy / m, dx / m
        f = (0.35 + 0.65 * math.sin(math.pi * k / (n - 1))) if taper else 1
        h = w * f / 2
        L.append((x + nx * h, y + ny * h)); R.append((x - nx * h, y - ny * h))
    pts = L + R[::-1]
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z'


def neck_stripes():
    """Big flowing bands over the neck: arcs round a centre behind the head, slightly wobbly."""
    rnd = random.Random(11)
    cx, cy = 560, 190
    out, r, i = [], 150, 0
    while r < 470:
        w = (15 if i % 3 else 21) + rnd.uniform(-2, 2)
        ph = rnd.uniform(0, 6.28)
        pts = []
        for k in range(41):
            a = math.radians(105 + 150 * k / 40)
            rr = r + 5 * math.sin(a * 3 + ph) + 2.5 * math.sin(a * 7 + ph * 2)
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * 1.1))
        out.append(f'<path class="zb-stripe" style="--i:{i + 9}" d="{band(pts, w)}"/>')
        r += w + 12 + rnd.uniform(-2, 3)
        i += 1
    return ''.join(out)


def face_stripes():
    """Face bands: across the nose bridge, then sweeping down and back over the cheek towards the
    throat, the way a zebra's face stripes wrap round the head."""
    rnd = random.Random(5)
    nose = ((128, 262), (160, 238), (196, 204), (226, 172))     # nose bridge bezier
    out = []
    for i, t in enumerate([.22 + k * .155 for k in range(9)]):
        if t <= 1:
            sx, sy = bez(*nose, t)
        else:                                                     # carry on up the forehead
            sx, sy = 226 + (t - 1) * 120, 172 - (t - 1) * 80
        # perpendicular to the nose, bending back towards the throat
        drop = 110 + t * 50
        p0 = (sx - 34, sy - 30)
        p1 = (sx + 14, sy + drop * .30)
        p2 = (sx + 70 + t * 55, sy + drop * .62)
        p3 = (sx + 120 + t * 120, sy + drop + 70)
        pts = [bez(p0, p1, p2, p3, k / 30) for k in range(31)]
        w = (12 if t < .6 else 16) + rnd.uniform(-1.5, 1.5)
        out.append(f'<path class="zb-stripe" style="--i:{i}" d="{band(pts, w)}"/>')
    return ''.join(out)


def crest_points():
    segs = [((282, 136), (306, 132), (330, 140), (350, 154)), ((350, 154), (392, 186), (428, 244), (448, 312)),
            ((448, 312), (462, 362), (470, 420), (474, 500))]
    pts = []
    for s in segs:
        pts += [bez(*s, k / 40) for k in range(40)]
    return pts


def mane_path():
    """Standing mane: a jagged crest just outside the head line, from between the ears down the neck."""
    pts = crest_points()[30:112]
    outer, inner = [], []
    for k, (x, y) in enumerate(pts):
        a = pts[max(0, k - 1)]; b = pts[min(len(pts) - 1, k + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1
        nx, ny = dy / m, -dx / m                                  # outward normal (up/right)
        rise = min(1, k / 10) * min(1, (len(pts) - 1 - k) / 14)
        L = (20 + 11 * max(0, math.sin(k * 2 * math.pi / 7))) * rise
        outer.append((x + nx * L, y + ny * L))
        inner.append((x - nx * 6, y - ny * 6))
    return 'M' + smooth(outer)[1:] + ' L' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in inner[::-1]) + 'Z'


def smooth(pts):
    """Catmull-Rom through the points, as cubic beziers."""
    d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(len(pts) - 1):
        p0 = pts[max(0, i - 1)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(len(pts) - 1, i + 2)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f' C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d


# boundary between the face pattern and the neck pattern (behind the cheek)
FACE_REGION = "M60 80 L 322 120 C 312 200 300 260 300 300 C 300 340 290 370 274 392 L 60 420 Z"


def zebra(uid=''):
    """The zebra head. uid keeps ids unique when several marks share one page."""
    c = f'zc{uid}'
    mane = mane_path()
    return f'''<g class="zb-zebra">
    <defs><clipPath id="{c}"><path d="{HEAD}"/><path d="{mane}"/></clipPath>
      <clipPath id="{c}f"><path d="{FACE_REGION}"/></clipPath>
      <clipPath id="{c}n"><path d="M0 0H600V600H0Z M60 80 L 322 120 C 312 200 300 260 300 300 C 300 340 290 370 274 392 L 60 420 Z" clip-rule="evenodd"/></clipPath>
      <linearGradient id="zs{uid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".72" stop-color="#ffb347" stop-opacity="0"/><stop offset="1" stop-color="#ff9d2e" stop-opacity=".3"/></linearGradient>
      <clipPath id="{c}ef"><path d="{EAR_FRONT}"/></clipPath><clipPath id="{c}eb"><path d="{EAR_BACK}"/></clipPath></defs>
    <g class="zb-ear zb-ear-b"><path d="{EAR_BACK}" fill="{IVORY}"/><path d="{EAR_BACK_IN}" fill="#4a423a"/>
      <path clip-path="url(#{c}eb)" d="{EAR_BACK_TIP}" fill="{INK}"/><path d="{EAR_BACK}" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>
    <path class="zb-mane-base" d="{mane}" fill="{IVORY}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
    <path class="zb-head" d="{HEAD}" fill="{IVORY}"/>
    <g clip-path="url(#{c})" fill="{INK}">
      <g class="zb-stripes" clip-path="url(#{c}n)">{neck_stripes()}</g>
      <g class="zb-stripes zb-face" clip-path="url(#{c}f)">{face_stripes()}</g>
      <path class="zb-muzzle" d="{MUZZLE}"/>
      <rect class="zb-rim" x="300" y="100" width="210" height="420" fill="url(#zs{uid})"/></g>
    <path class="zb-outline" d="{HEAD}" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
    <path d="{MOUTH}" fill="none" stroke="#5a5048" stroke-width="3" stroke-linecap="round"/>
    <g class="zb-ear zb-ear-f"><path d="{EAR_FRONT}" fill="{IVORY}"/><path d="{EAR_FRONT_IN}" fill="#4a423a"/>
      <path clip-path="url(#{c}ef)" d="{EAR_FRONT_TIP}" fill="{INK}"/><path d="{EAR_FRONT}" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>
    <g class="zb-eye"><path d="{EYE}" fill="{INK}" stroke="{IVORY}" stroke-width="3.5"/><circle cx="257" cy="209" r="2.8" fill="#fff"/></g>
    <ellipse class="zb-nostril" cx="118" cy="296" rx="7" ry="12" transform="rotate(-28 118 296)" fill="#4a423a"/>
  </g>'''


def sunset(uid='', full=True):
    """Namibian sunset: sky gradient, sun, kopje on the horizon, sand. For the icon background."""
    return f'''<defs>
    <linearGradient id="sky{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1A10"/><stop offset=".38" stop-color="#9C4A16"/><stop offset=".7" stop-color="#E8892B"/><stop offset="1" stop-color="#F6C46A"/></linearGradient>
    <radialGradient id="sun{uid}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF6D8"/><stop offset=".35" stop-color="#FFD27A"/><stop offset=".7" stop-color="#FFB347" stop-opacity=".45"/><stop offset="1" stop-color="#FFB347" stop-opacity="0"/></radialGradient>
    <linearGradient id="sand{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9C27F"/><stop offset="1" stop-color="#C98B44"/></linearGradient>
  </defs>
  <rect class="zb-sky" width="512" height="512" fill="url(#sky{uid})"{'' if full else ' rx="112"'}/>
  <circle class="zb-sun" cx="168" cy="300" r="150" fill="url(#sun{uid})"/>
  <path class="zb-kopje" d="M0 404 C 40 396 70 372 104 368 C 130 366 140 384 168 380 C 200 376 214 346 250 344 C 290 342 306 380 340 384 C 380 388 420 370 512 376 L512 512 L0 512 Z" fill="#7A3A17" opacity=".55"/>
  <path class="zb-sand" d="M0 440 C 120 424 300 430 512 420 L512 512 L0 512 Z" fill="url(#sand{uid})"/>'''


def icon(full_bleed=False, scale=1.0, uid='i'):
    s = scale; t = 256 * (1 - s)
    bg = sunset(uid, full_bleed)
    clip = '' if full_bleed else '<clipPath id="round"><rect width="512" height="512" rx="112"/></clipPath>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs>{clip}</defs>
  <g{'' if full_bleed else ' clip-path="url(#round)"'}>{bg}
  <g transform="translate({t + 6 * s},{t + 12 * s}) scale({s})">{zebra(uid)}</g></g>
</svg>'''


def mark_svg():
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="70 0 440 512">{zebra("m")}</svg>'


if __name__ == '__main__':
    open(os.path.join(OUT, 'icon.svg'), 'w', encoding='utf8').write(icon(False, 1.0, 'a'))
    open(os.path.join(OUT, 'icon-square.svg'), 'w', encoding='utf8').write(icon(True, 1.0, 'b'))
    open(os.path.join(OUT, 'icon-maskable.svg'), 'w', encoding='utf8').write(icon(True, .78, 'c'))
    open(os.path.join(OUT, 'logo-mark.svg'), 'w', encoding='utf8').write(mark_svg())
    print('icons written')
    idx = os.path.join(ROOT, 'docs', 'index.html')
    if os.path.exists(idx):
        html = open(idx, encoding='utf8').read()
        if '<!--MARK-->' in html:
            html = re.sub(r'<!--MARK-->.*?<!--/MARK-->', lambda m: '<!--MARK-->' + zebra('s') + '<!--/MARK-->', html, count=1, flags=re.S)
            open(idx, 'w', encoding='utf8').write(html)
            print('splash injected')
