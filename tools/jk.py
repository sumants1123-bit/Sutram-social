#!/usr/bin/env python3
"""Jharokha: Muse's posts drawn as scenes inside an Indian arched window (7 Dec 2026, made from scratch).

    python3 tools/jk.py sun          the Sun post, all eight slides, posts/jk-graha-1-sun/

Sumant, Mon 7 Dec 2026, after two rounds of examples: "Quite mediocre design. Re attempt from scratch."
What he loved before (the gemstone post, 18 Nov): a real thing happening on the slide, light and colour, few words.
So each slide is one painted scene, and every scene sits in the same frame, a jharokha: the cusped arch window of a
Rajput or Mughal palace, where the king showed himself at sunrise. The frame is the series' border and its mark.
Every word is Muse's (muse/posts.json); a scene has no words. A few words of a sentence may be set in italic."""
import json, math, os, random, re, sys, html as H
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from playwright.sync_api import sync_playwright
from PIL import Image

NM = os.path.join(HERE, 'node_modules')
CG = NM + '/@fontsource/cormorant-garamond/files/cormorant-garamond-latin-'
FONTS = ''.join(f"@font-face{{font-family:'Cormorant Garamond';font-weight:{w};font-style:{s};src:url('file://{CG}{w}-{s}.woff2')}}" for w, s in ((500, 'normal'), (600, 'normal'), (700, 'normal'), (500, 'italic'), (600, 'italic')))
FONTS += f"@font-face{{font-family:Inter;font-weight:100 900;src:url('file://{NM}/@fontsource-variable/inter/files/inter-latin-wght-normal.woff2')}}"

INK = '#1D2740'; INK2 = '#4A5268'; GOLD = '#B8893B'; GOLD2 = '#D9B36A'; VERM = '#B5452B'; PAPER = '#F6EFE2'


def P(x, y): return f'{x:.1f},{y:.1f}'


_N = [0]


def uid(p='u'):
    _N[0] += 1
    return f'{p}{_N[0]}'


def lin(id_, stops, x1=0, y1=0, x2=0, y2=1):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a is not None else '') + '/>' for o, c, a in [(x[0], x[1], x[2] if len(x) > 2 else None) for x in stops])
    return f'<linearGradient id="{id_}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def rad(id_, stops, cx='50%', cy='50%', r='50%'):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a is not None else '') + '/>' for o, c, a in [(x[0], x[1], x[2] if len(x) > 2 else None) for x in stops])
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">{s}</radialGradient>'


# ------------------------------------------------------------------ the window
def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
            u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1])


def arch_pts(W, rise, x0=0.0, y0=0.0, n=7):
    """points along a pointed arch, from the left springing point over the apex to the right one"""
    L = [bez((x0, y0 + rise), (x0, y0 + rise * .36), (x0 + W * .30, y0 + rise * .06), (x0 + W / 2, y0), k / n) for k in range(n + 1)]
    R = [(2 * x0 + W - x, y) for x, y in reversed(L)]
    return L + R[1:]


def cusped(W, Hh, rise, x0=0.0, y0=0.0, n=7, k=.64):
    """the opening of a cusped arch: lobes between the points of the pointed arch, a straight body below"""
    pts = arch_pts(W, rise, x0, y0, n); d = [f'M{P(x0, y0 + Hh)} L{P(*pts[0])}']
    for a, b in zip(pts, pts[1:]):
        r = math.dist(a, b) * k; d.append(f'A{r:.1f},{r:.1f} 0 0 1 {P(*b)}')
    d.append(f'L{P(x0 + W, y0 + Hh)} Z')
    return ' '.join(d)


def pointed(W, Hh, rise, x0=0.0, y0=0.0):
    p0, p1, p2, p3 = (x0, y0 + rise), (x0, y0 + rise * .36), (x0 + W * .30, y0 + rise * .06), (x0 + W / 2, y0)
    q = [(2 * x0 + W - x, y) for x, y in (p3, p2, p1, p0)]
    return (f'M{P(x0, y0 + Hh)} L{P(*p0)} C{P(*p1)} {P(*p2)} {P(*p3)} C{P(*q[1])} {P(*q[2])} {P(*q[3])} L{P(x0 + W, y0 + Hh)} Z')


def rosette(cx, cy, r, col, op=.8):
    o = [f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * .22:.1f}" fill="{col}" opacity="{op}"/>']
    for k in range(8):
        o.append(f'<path d="M0,{-r * .3:.1f} C{r * .22:.1f},{-r * .5:.1f} {r * .16:.1f},{-r * .9:.1f} 0,{-r:.1f} C{-r * .16:.1f},{-r * .9:.1f} {-r * .22:.1f},{-r * .5:.1f} 0,{-r * .3:.1f} Z" '
                 f'transform="translate({cx:.1f} {cy:.1f}) rotate({k * 45})" fill="none" stroke="{col}" stroke-width="1.5" opacity="{op}"/>')
    return ''.join(o)


def window(scene, W=760, Hh=700, rise=None, x=160, y=140, inner_bg=None, sill=True):
    """the jharokha: an outer pointed arch, the cusped opening with the scene inside, rosettes in the spandrels,
    a kalash on the apex, a sill on three brackets"""
    rise = rise or W * .46; m = 22; cid = uid('clip')
    out = [f'<defs><clipPath id="{cid}"><path d="{cusped(W, Hh, rise, x, y)}"/></clipPath></defs>']
    # the frame's face, between the outer arch and the opening
    out.append(f'<path d="{pointed(W + 2 * m, Hh + m, rise + m * .9, x - m, y - m)}" fill="#EFE2C8" stroke="{GOLD}" stroke-width="2.4"/>')
    out.append(f'<path d="{pointed(W + 2 * m - 10, Hh + m - 5, rise + m * .9 - 5, x - m + 5, y - m + 5)}" fill="none" stroke="{GOLD2}" stroke-width="1" opacity=".8"/>')
    out.append(f'<g clip-path="url(#{cid})"><g transform="translate({x:.1f} {y:.1f})">{scene}</g></g>')
    out.append(f'<path d="{cusped(W, Hh, rise, x, y)}" fill="none" stroke="{GOLD}" stroke-width="3"/>')
    # rosettes where the arch meets the body, and a kalash on top
    for sx in (x + 14, x + W - 14):
        out.append(rosette(sx, y + rise + 30, 13, GOLD, .9))
    ax, ay = x + W / 2, y - m
    out.append(f'<path d="M{P(ax - 14, ay + 2)} Q{P(ax - 16, ay - 18)} {P(ax, ay - 22)} Q{P(ax + 16, ay - 18)} {P(ax + 14, ay + 2)} Z" fill="{GOLD2}" stroke="{GOLD}" stroke-width="1.6"/>')
    out.append(f'<path d="M{P(ax, ay - 22)} C{P(ax + 6, ay - 30)} {P(ax + 4, ay - 40)} {P(ax, ay - 46)} C{P(ax - 4, ay - 40)} {P(ax - 6, ay - 30)} {P(ax, ay - 22)} Z" fill="{VERM}" opacity=".85"/>')
    if sill:
        sy = y + Hh
        out.append(f'<rect x="{x - m - 18}" y="{sy}" width="{W + 2 * m + 36}" height="20" rx="3" fill="#E8D6B2" stroke="{GOLD}" stroke-width="2"/>')
        out.append(f'<rect x="{x - m - 6}" y="{sy + 20}" width="{W + 2 * m + 12}" height="8" fill="#E1CBA2" stroke="{GOLD}" stroke-width="1.4"/>')
        for bx in (x + W * .16, x + W / 2, x + W * .84):
            out.append(f'<path d="M{P(bx - 20, sy + 28)} L{P(bx + 20, sy + 28)} L{P(bx + 13, sy + 40)} L{P(bx + 7, sy + 40)} Q{P(bx, sy + 60)} {P(bx - 7, sy + 40)} L{P(bx - 13, sy + 40)} Z" fill="#E1CBA2" stroke="{GOLD}" stroke-width="1.4"/>')
    return ''.join(out)


def mark(size=46):
    """Sutram's mark in this look: a small jharokha with the Sun's dot inside"""
    W, Hh = 60, 74; d = cusped(W, Hh, W * .5, 0, 0, n=4)
    return (f'<svg viewBox="-8 -14 76 96" width="{size * 76 / 96:.0f}" height="{size}"><path d="{d}" fill="none" stroke="{GOLD}" stroke-width="3.2"/>'
            f'<circle cx="30" cy="44" r="9" fill="{VERM}"/><path d="M{P(21, -8)} Q{P(30, -18)} {P(39, -8)}" fill="none" stroke="{GOLD}" stroke-width="0"/></svg>')


# ------------------------------------------------------------------ the Sun, the grahas
def sun(cx, cy, r, pal=None, petals=24, nrays=120, quiet=False, hot=False):
    """the Sun as a mandala: glow, a ring of fine rays, lotus petals, beads, the disc with its inner rings"""
    pal = pal or {}; g = uid('sd'); gl = uid('sg'); pe = uid('sp')
    d0, d1, d2 = pal.get('disc', ('#FFF6DC', '#F8C556', '#E07A26'))
    o = [f'<defs>{rad(g, [(0, d0), (.55, d1), (1, d2)], "42%", "38%", "70%")}{rad(gl, [(0, pal.get("glow", "#FFD98A"), .75), (.45, pal.get("glow", "#FFD98A"), .25), (1, pal.get("glow", "#FFD98A"), 0)])}'
         f'{lin(pe, [(0, pal.get("p0", "#F9D27A")), (1, pal.get("p1", "#E58A2E"))], 0, 0, 1, 0)}</defs>',
         f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 3.3:.1f}" fill="url(#{gl})"/>']
    rc = pal.get('ray', '#FBE3A0'); rng = random.Random(int(r * 7))
    if nrays:
        for k in range(nrays):
            a = 2 * math.pi * k / nrays
            if hot:
                L = r * (1.5 + rng.random() * 1.3) if k % 3 == 0 else r * (1.25 + rng.random() * .35)
                w = 2.6 if k % 3 == 0 else 1.2
            else:
                L = r * (1.62 if k % 4 == 0 else 1.46 if k % 2 == 0 else 1.34); w = 1.8 if k % 2 == 0 else 1.1
            o.append(f'<line x1="{cx + r * 1.12 * math.cos(a):.1f}" y1="{cy + r * 1.12 * math.sin(a):.1f}" x2="{cx + L * math.cos(a):.1f}" y2="{cy + L * math.sin(a):.1f}" '
                     f'stroke="{rc}" stroke-width="{w}" stroke-linecap="round" opacity="{.95 if not quiet else .7}"/>')
    if petals:
        for k in range(petals):
            a = 360 * k / petals; r1, r2, w = r * 1.0, r * 1.3, r * .1
            o.append(f'<path d="M{r1:.1f},0 C{r1 + (r2 - r1) * .3:.1f},{-w:.1f} {r2 - (r2 - r1) * .25:.1f},{-w * .7:.1f} {r2:.1f},0 C{r2 - (r2 - r1) * .25:.1f},{w * .7:.1f} {r1 + (r2 - r1) * .3:.1f},{w:.1f} {r1:.1f},0 Z" '
                     f'transform="translate({cx:.1f} {cy:.1f}) rotate({a:.2f})" fill="url(#{pe})" stroke="{pal.get("line", "#B4561F")}" stroke-width="1.1" opacity=".95"/>')
        for k in range(petals * 2):
            a = 2 * math.pi * (k + .5) / (petals * 2)
            o.append(f'<circle cx="{cx + r * 1.08 * math.cos(a):.1f}" cy="{cy + r * 1.08 * math.sin(a):.1f}" r="{max(1.4, r * .016):.1f}" fill="{pal.get("bead", "#FFF1C6")}"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#{g})"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * .8:.1f}" fill="none" stroke="#FFF3CF" stroke-width="{max(1.2, r * .012):.1f}" opacity=".75"/>')
    for k in range(36):
        a = 2 * math.pi * k / 36
        o.append(f'<circle cx="{cx + r * .7 * math.cos(a):.1f}" cy="{cy + r * .7 * math.sin(a):.1f}" r="{max(1, r * .012):.1f}" fill="#FFF3CF" opacity=".8"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * .58:.1f}" fill="none" stroke="#FFF3CF" stroke-width="{max(1, r * .008):.1f}" opacity=".55"/>')
    for k in range(8):
        a = k * 45
        o.append(f'<path d="M0,{-r * .1:.1f} C{r * .07:.1f},{-r * .2:.1f} {r * .05:.1f},{-r * .32:.1f} 0,{-r * .38:.1f} C{-r * .05:.1f},{-r * .32:.1f} {-r * .07:.1f},{-r * .2:.1f} 0,{-r * .1:.1f} Z" '
                 f'transform="translate({cx:.1f} {cy:.1f}) rotate({a})" fill="#FFF3CF" opacity=".55"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * .09:.1f}" fill="#FFF8E6"/>')
    return ''.join(o)


GRAHA = {'Moon': ('#FFFFFF', '#D8D4CC'), 'Mars': ('#F08A6C', '#A3311E'), 'Mercury': ('#A9D493', '#3F7D45'), 'Jupiter': ('#FFE29A', '#D39A2A'),
         'Venus': ('#FFFBF4', '#E8D3C6'), 'Saturn': ('#9AAACB', '#36456A'), 'Rahu': ('#7D7787', '#2A2730'), 'Ketu': ('#DDAE84', '#7E5136')}


def graha(name, cx, cy, r):
    c0, c1 = GRAHA[name]; g = uid('gr'); o = [f'<defs>{rad(g, [(0, c0), (1, c1)], "36%", "32%", "78%")}</defs>']
    ring = f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r * 1.8:.1f}" ry="{r * .48:.1f}" fill="none" stroke="#E9D9A8" stroke-width="{r * .14:.1f}" transform="rotate(-16 {cx:.1f} {cy:.1f})"/>'
    if name == 'Saturn': o.append(ring)
    if name == 'Ketu':
        t = uid('kt'); o.append(f'<defs>{lin(t, [(0, "#E7B386", .7), (1, "#E7B386", 0)], 0, 0, 1, 0)}</defs>'
                                f'<path d="M{P(cx, cy - r)} Q{P(cx + r * 2.6, cy - r * 1.3)} {P(cx + r * 3.6, cy - r * .1)} Q{P(cx + r * 2.4, cy + r * .2)} {P(cx, cy + r)} Z" fill="url(#{t})"/>')
    if name == 'Rahu': o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 1.45:.1f}" fill="#4A4552" opacity=".25"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#{g})"/>')
    if name == 'Saturn':
        c = uid('sc'); o.append(f'<defs><clipPath id="{c}"><rect x="{cx - 3 * r:.1f}" y="{cy:.1f}" width="{6 * r:.1f}" height="{3 * r:.1f}" transform="rotate(-16 {cx:.1f} {cy:.1f})"/></clipPath></defs><g clip-path="url(#{c})">{ring}</g>')
    if name == 'Jupiter':
        for f in (-.4, .05, .42): o.append(f'<path d="M{P(cx - r * .96, cy + f * r)} Q{P(cx, cy + f * r + r * .14)} {P(cx + r * .96, cy + f * r)}" fill="none" stroke="#C98A26" stroke-width="{r * .13:.1f}" opacity=".45"/>')
    if name == 'Moon':
        for dx, dy, rr in ((-.3, -.2, .17), (.32, .28, .12), (.05, .45, .08)): o.append(f'<circle cx="{cx + dx * r:.1f}" cy="{cy + dy * r:.1f}" r="{rr * r:.1f}" fill="#C9C3B8" opacity=".55"/>')
    o.append(f'<circle cx="{cx - r * .35:.1f}" cy="{cy - r * .38:.1f}" r="{r * .22:.1f}" fill="#FFFFFF" opacity=".35"/>')
    return ''.join(o)


# ------------------------------------------------------------------ scenery
def sky(W, Hh, stops, id_=None):
    g = id_ or uid('sky')
    return f'<defs>{lin(g, stops)}</defs><rect x="-10" y="-10" width="{W + 20}" height="{Hh + 20}" fill="url(#{g})"/>'


def ridge(W, base, amp, seed, col, bottom, waves=((1.4, 1), (3.1, .45), (7.3, .18)), step=6, op=1.0):
    rng = random.Random(seed); ph = [rng.random() * 6.28 for _ in waves]; pts = []
    for i in range(0, int(W) + step, step):
        x = i; t = x / W; y = base - amp * sum(a * (.5 + .5 * math.sin(f * 6.28 * t + p)) for (f, a), p in zip(waves, ph)) / sum(a for _, a in waves)
        pts.append(P(x, y))
    return f'<path d="M-10,{bottom} L-10,{pts[0].split(",")[1]} L{" L".join(pts)} L{W + 10},{bottom} Z" fill="{col}" opacity="{op}"/>'


def birds(spec, col):
    o = []
    for x, y, s in spec:
        o.append(f'<path d="M{P(x - 14 * s, y)} Q{P(x - 7 * s, y - 8 * s)} {P(x, y)} Q{P(x + 7 * s, y - 8 * s)} {P(x + 14 * s, y)}" fill="none" stroke="{col}" stroke-width="{2.4 * s:.1f}" stroke-linecap="round"/>')
    return ''.join(o)


def stars(W, Hh, n, seed, col='#FFF4D8', maxy=.55):
    rng = random.Random(seed)
    return ''.join(f'<circle cx="{rng.random() * W:.1f}" cy="{rng.random() * Hh * maxy:.1f}" r="{rng.choice((1, 1.2, 1.5, 2.2)):.1f}" fill="{col}" opacity="{.4 + rng.random() * .5:.2f}"/>' for _ in range(n))


def chhatra(cx, cy, w):
    """the royal parasol over a king: a striped dome with a scalloped edge, tassels, a lotus-bud finial"""
    h = w * .36; g = uid('ch'); o = [f'<defs>{lin(g, [(0, "#F7D77E"), (1, "#D69A35")], 0, 0, 1, 1)}</defs>']
    dome = f'M{P(cx - w / 2, cy)} C{P(cx - w / 2, cy - h * .9)} {P(cx - w * .2, cy - h * 1.05)} {P(cx, cy - h * 1.05)} C{P(cx + w * .2, cy - h * 1.05)} {P(cx + w / 2, cy - h * .9)} {P(cx + w / 2, cy)} Z'
    o.append(f'<path d="{dome}" fill="url(#{g})" stroke="#8C4A1C" stroke-width="2.2"/>')
    n = 10
    for k in range(1, n):   # stripes from the crown to the rim
        f = k / n; xr = cx - w / 2 + w * f
        o.append(f'<path d="M{P(cx, cy - h * 1.05)} Q{P(cx + (xr - cx) * .55, cy - h * .78)} {P(xr, cy)}" fill="none" stroke="{VERM if k % 2 else "#8C4A1C"}" stroke-width="{3.2 if k % 2 else 1.2}" opacity=".85"/>')
    sc = w / n   # the scalloped rim and its tassels
    for k in range(n):
        x0 = cx - w / 2 + k * sc
        o.append(f'<path d="M{P(x0, cy)} Q{P(x0 + sc / 2, cy + sc * .62)} {P(x0 + sc, cy)}" fill="{VERM}" stroke="#8C4A1C" stroke-width="1.6"/>')
        o.append(f'<line x1="{x0:.1f}" y1="{cy:.1f}" x2="{x0:.1f}" y2="{cy + sc * .9:.1f}" stroke="#8C4A1C" stroke-width="1.4"/><circle cx="{x0:.1f}" cy="{cy + sc * .95:.1f}" r="{sc * .1:.1f}" fill="#F7D77E" stroke="#8C4A1C" stroke-width="1"/>')
    o.append(f'<path d="M{P(cx - 10, cy - h * 1.05)} Q{P(cx - 12, cy - h * 1.05 - 26)} {P(cx, cy - h * 1.05 - 40)} Q{P(cx + 12, cy - h * 1.05 - 26)} {P(cx + 10, cy - h * 1.05)} Z" fill="#F7D77E" stroke="#8C4A1C" stroke-width="1.6"/>')
    return ''.join(o)


def diya(cx, cy, w, glow=True):
    """a clay lamp on a leaf, its flame and light"""
    o = []
    if glow:
        g = uid('dg'); o.append(f'<defs>{rad(g, [(0, "#FFD27A", .85), (.35, "#FF9F45", .3), (1, "#FF9F45", 0)])}</defs><circle cx="{cx:.1f}" cy="{cy - w * .45:.1f}" r="{w * 1.6:.1f}" fill="url(#{g})"/>')
    leaf = f'M{P(cx - w * .78, cy + w * .02)} Q{P(cx - w * .3, cy + w * .34)} {P(cx + w * .2, cy + w * .3)} Q{P(cx + w * .62, cy + w * .24)} {P(cx + w * .86, cy - w * .06)} Q{P(cx + w * .2, cy + w * .06)} {P(cx - w * .78, cy + w * .02)} Z'
    o.append(f'<path d="{leaf}" fill="#4E6B2E" stroke="#2E441B" stroke-width="1.6"/>')
    o.append(f'<path d="M{P(cx - w * .7, cy + w * .04)} Q{P(cx, cy + w * .16)} {P(cx + w * .8, cy - w * .04)}" fill="none" stroke="#7E9A4E" stroke-width="1.4" opacity=".8"/>')
    bowl = f'M{P(cx - w * .3, cy - w * .05)} Q{P(cx - w * .28, cy + w * .14)} {P(cx, cy + w * .14)} Q{P(cx + w * .26, cy + w * .14)} {P(cx + w * .32, cy - w * .02)} L{P(cx + w * .44, cy - w * .1)} L{P(cx + w * .26, cy - w * .1)} Q{P(cx, cy - w * .02)} {P(cx - w * .3, cy - w * .05)} Z'
    o.append(f'<path d="{bowl}" fill="#B6582E" stroke="#6E2F16" stroke-width="1.6"/>')
    fx, fy = cx + w * .37, cy - w * .1
    o.append(f'<path d="M{P(fx, fy)} C{P(fx - w * .13, fy - w * .05)} {P(fx - w * .08, fy - w * .3)} {P(fx, fy - w * .5)} C{P(fx + w * .09, fy - w * .3)} {P(fx + w * .13, fy - w * .05)} {P(fx, fy)} Z" fill="#FFB547"/>')
    o.append(f'<path d="M{P(fx, fy - w * .02)} C{P(fx - w * .06, fy - w * .06)} {P(fx - w * .04, fy - w * .2)} {P(fx, fy - w * .3)} C{P(fx + w * .04, fy - w * .2)} {P(fx + w * .06, fy - w * .06)} {P(fx, fy - w * .02)} Z" fill="#FFF3C4"/>')
    return ''.join(o)


def cracks(W, top, bottom, seed, col):
    """dry earth: crooked cracks that grow finer toward the horizon"""
    rng = random.Random(seed); o = []
    for _ in range(34):
        x, y = rng.random() * W, top + (bottom - top) * rng.random() ** .7
        a = rng.random() * 6.28; pts = [(x, y)]
        for k in range(rng.randint(4, 9)):
            depth = (y - top) / (bottom - top); step = 18 + 46 * depth
            a += rng.uniform(-.9, .9); x += step * math.cos(a); y += step * .45 * math.sin(a); pts.append((x, y))
            if rng.random() < .3:
                b = a + rng.choice((-1, 1)) * rng.uniform(.8, 1.6); bx, by = x, y; bp = [(bx, by)]
                for _ in range(rng.randint(2, 4)):
                    b += rng.uniform(-.6, .6); bx += step * .7 * math.cos(b); by += step * .32 * math.sin(b); bp.append((bx, by))
                o.append(f'<polyline points="{" ".join(P(*q) for q in bp)}" fill="none" stroke="{col}" stroke-width="{.8 + 1.6 * depth:.1f}" stroke-linejoin="round" opacity=".75"/>')
        wdt = 1.2 + 3.2 * ((pts[0][1] - top) / (bottom - top))
        o.append(f'<polyline points="{" ".join(P(*q) for q in pts)}" fill="none" stroke="{col}" stroke-width="{wdt:.1f}" stroke-linejoin="round" stroke-linecap="round"/>')
    return ''.join(o)


def mud(W, top, bottom, seed, crack='#5A2410', hi='#F2C08A'):
    """dried mud seen in perspective: rows of cells that shrink toward the horizon, each crack with a light lip"""
    rng = random.Random(seed); o = []; ys = [bottom + 12]; h = 150
    while ys[-1] > top + 8:
        h = max(9.0, h * .72); ys.append(ys[-1] - h)
    ys[-1] = top
    def jag(y, amp, step):
        pts = []; x = -30.0
        while x < W + 40: pts.append((x, y + rng.uniform(-amp, amp))); x += step * rng.uniform(.6, 1.2)
        return pts
    def y_at(pts, x):
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if x1 <= x <= x2: return y1 + (y2 - y1) * (x - x1) / (x2 - x1)
        return pts[-1][1]
    dep = lambda y: max(0.0, min(1.0, (y - top) / (bottom - top)))
    bounds = [jag(y, 2 + 8 * dep(y), 16 + 46 * dep(y)) for y in ys]
    line = lambda pts, w, c, op, dx=0, dy=0: (f'<polyline points="{" ".join(P(x + dx, y + dy) for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w:.1f}" '
                                               f'stroke-linejoin="round" stroke-linecap="round" opacity="{op}"/>')
    for i in range(len(bounds) - 1):
        d = dep(ys[i]); cw = 46 + 190 * d; x = rng.uniform(0, cw); w = .7 + 3.6 * d
        o.append(f'<rect x="-10" y="{ys[i + 1]:.1f}" width="{W + 20}" height="{ys[i] - ys[i + 1]:.1f}" fill="{"#C98650" if i % 2 else "#D29660"}" opacity=".35"/>')
        while x < W + 30:
            x2 = x + rng.uniform(-.18, .18) * cw; y1 = y_at(bounds[i], x); y2 = y_at(bounds[i + 1], x2)
            pts = [(x, y1), (x + rng.uniform(-.12, .12) * cw, (y1 + y2) / 2), (x2, y2)]
            o.append(line(pts, w * .7, hi, .45, 1.6, -1.2)); o.append(line(pts, w * .85, crack, .9))
            x += cw * rng.uniform(.7, 1.3)
    for i, pts in enumerate(bounds):
        d = dep(ys[i]); w = .8 + 4.4 * d
        o.append(line(pts, w * .7, hi, .45, 0, -1.8)); o.append(line(pts, w, crack, .95))
    return ''.join(o)


def north_chart(x, y, s, col, lit=None, sun_in=None):
    T, R, B, L, C = (s / 2, 0), (s, s / 2), (s / 2, s), (0, s / 2), (s / 2, s / 2)
    a, b, c, d = (s / 4, s / 4), (3 * s / 4, s / 4), (3 * s / 4, 3 * s / 4), (s / 4, 3 * s / 4)
    Hs = {1: [T, b, C, a], 4: [L, a, C, d], 7: [B, d, C, c], 10: [R, c, C, b]}
    o = []
    if lit: o.append(f'<polygon points="{" ".join(P(x + px, y + py) for px, py in Hs[lit])}" fill="{col}" opacity=".16"/>')
    o.append(f'<g fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"><rect x="{x}" y="{y}" width="{s}" height="{s}"/>'
             f'<line x1="{x}" y1="{y}" x2="{x + s}" y2="{y + s}"/><line x1="{x + s}" y1="{y}" x2="{x}" y2="{y + s}"/>'
             f'<polygon points="{P(x + s / 2, y)} {P(x + s, y + s / 2)} {P(x + s / 2, y + s)} {P(x, y + s / 2)}"/></g>')
    if sun_in:
        pts = Hs[sun_in]; cx = x + sum(p[0] for p in pts) / 4; cy = y + sum(p[1] for p in pts) / 4
        o.append(sun(cx, cy, s * .06, nrays=48, petals=12))
    return ''.join(o)


# ------------------------------------------------------------------ the eight scenes of the Sun post
def sc_cover(W, Hh):
    return (sky(W, Hh, [(0, '#7E2416'), (.42, '#C2481F'), (.78, '#EE8A2F'), (1, '#F8C060')]) + stars(W, Hh, 26, 3, '#FFE2B0', .35)
            + sun(W / 2, Hh * .5, W * .2) + ridge(W, Hh * .93, 40, 5, '#7A2A16', Hh + 10, op=.55) + ridge(W, Hh * .99, 30, 9, '#5C1E10', Hh + 10, op=.8))


def sc_king(W, Hh):
    o = [sky(W, Hh, [(0, '#5A1A12'), (.5, '#A8361C'), (1, '#E98A2E')]), stars(W, Hh, 30, 11, '#FFE2B0', .3)]
    cx, cy = W / 2, Hh * .55
    o.append(f'<line x1="{cx}" y1="{Hh * .3}" x2="{cx}" y2="{cy}" stroke="#8C4A1C" stroke-width="7" stroke-linecap="round"/>')
    o.append(sun(cx, cy, W * .14, nrays=96))
    o.append(chhatra(cx, Hh * .27, W * .5))
    names = ['Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu']
    o.append(f'<path d="M{P(W * .07, Hh * .78)} Q{P(W / 2, Hh * 1.0)} {P(W * .93, Hh * .78)}" fill="none" stroke="#F7D77E" stroke-width="1.6" opacity=".6" stroke-dasharray="2 7"/>')
    for k, n in enumerate(names):
        t = (k + .5) / 8; x = W * .07 + (W * .86) * t; y = (1 - t) ** 2 * Hh * .78 + 2 * (1 - t) * t * Hh * 1.0 + t * t * Hh * .78
        o.append(graha(n, x, y, 21))
    return ''.join(o)


def sc_dawn(W, Hh):
    hz = Hh * .66; o = [sky(W, Hh, [(0, '#253262'), (.38, '#6B4C86'), (.62, '#E4875A'), (.8, '#F8C67A'), (1, '#FBE0A6')])]
    o.append(stars(W, Hh, 18, 21, '#FFFFFF', .22))
    c = uid('hz'); o.append(f'<defs><clipPath id="{c}"><rect x="-10" y="-10" width="{W + 20}" height="{hz + 10}"/></clipPath></defs><g clip-path="url(#{c})">{sun(W * .5, hz + 6, W * .17, nrays=120)}</g>')
    o.append(ridge(W, hz + 4, 70, 31, '#B96A55', Hh + 10, op=.75))
    o.append(f'<rect x="-10" y="{hz - 30}" width="{W + 20}" height="60" fill="#FCE3B8" opacity=".25"/>')
    o.append(ridge(W, hz + 70, 80, 37, '#7D4256', Hh + 10, op=.9))
    o.append(ridge(W, hz + 150, 70, 41, '#4C2A45', Hh + 10))
    o.append(birds([(W * .24, Hh * .3, 1.1), (W * .3, Hh * .27, .8), (W * .72, Hh * .22, .9), (W * .78, Hh * .25, .7)], '#2A2140'))
    return ''.join(o)


def sc_calm(W, Hh):
    hz = Hh * .56; o = [sky(W, Hh, [(0, '#BFD3E3'), (.55, '#F3E3C2'), (1, '#F7D9A0')])]
    o.append(sun(W / 2, Hh * .3, W * .1, nrays=96, quiet=True, pal={'glow': '#FFF1C8'}))
    o.append(ridge(W, hz, 34, 51, '#8FA2B8', hz + 2, op=.8))
    g = uid('wa'); o.append(f'<defs>{lin(g, [(0, "#9DB5C9"), (1, "#557089")])}</defs><rect x="-10" y="{hz}" width="{W + 20}" height="{Hh - hz + 10}" fill="url(#{g})"/>')
    rng = random.Random(4)
    for i in range(16):   # the Sun's road on still water
        y = hz + 14 + i * 15; w = W * .12 * (1 - i / 22) * (.8 + .4 * rng.random())
        o.append(f'<rect x="{W / 2 - w / 2:.1f}" y="{y:.1f}" width="{w:.1f}" height="4" rx="2" fill="#FFE9B0" opacity="{.9 - i * .04:.2f}"/>')
    for i in range(9):
        y = hz + 24 + i * 34; x = rng.random() * W * .7
        o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + 60 + rng.random() * 90:.1f}" y2="{y:.1f}" stroke="#DCE6EE" stroke-width="1.6" opacity=".45"/>')
    o.append(birds([(W * .28, Hh * .2, .8), (W * .33, Hh * .18, .6)], '#4F6073'))
    return ''.join(o)


def sc_hard(W, Hh):
    hz = Hh * .5; o = [sky(W, Hh, [(0, '#F06A2A'), (.4, '#F9A03D'), (.7, '#FCD78A'), (1, '#FFF0C8')])]
    o.append(sun(W / 2, Hh * .26, W * .1, hot=True, nrays=90, petals=0, pal={'disc': ('#FFFFFF', '#FFF3C8', '#FFC35A'), 'glow': '#FFFFFF', 'ray': '#FFF6DA'}))
    g = uid('gd'); o.append(f'<defs>{lin(g, [(0, "#D9935A"), (1, "#8E4423")])}</defs><rect x="-10" y="{hz}" width="{W + 20}" height="{Hh - hz + 10}" fill="url(#{g})"/>')
    o.append(ridge(W, hz + 2, 22, 61, '#C47A45', hz + 6, op=.9))
    o.append(mud(W, hz + 10, Hh, 7))
    for i in range(4):
        y = hz - 16 - i * 13
        o.append(f'<path d="M0,{y:.1f} ' + ' '.join(f'Q{P(x + 15, y - 5)} {P(x + 30, y)}' for x in range(0, int(W), 30)) + f'" fill="none" stroke="#FFF3D6" stroke-width="1.4" opacity=".35"/>')
    return ''.join(o)


def sc_lamp(W, Hh):
    hz = Hh * .52; o = [sky(W, Hh, [(0, '#0F1430'), (.6, '#2A2655'), (1, '#4E3B66')]), stars(W, Hh, 70, 71, '#FFF4D8', .48)]
    # the far bank: a line of temple spires
    bank = [f'M-10,{hz + 6}']; x = -10; rng = random.Random(5); spires = []
    while x < W + 10:
        w = rng.uniform(40, 90); h = rng.uniform(16, 34)
        if rng.random() < .35:
            sh = rng.uniform(60, 110); tx = x + w * .5; ty = hz - h - sh * .58
            bank.append(f'L{P(x, hz - h)} L{P(x + w * .18, hz - h)} Q{P(x + w * .22, ty + 10)} {P(tx - 3, ty)} L{P(tx - 3, ty - 10)} L{P(tx + 3, ty - 10)} L{P(tx + 3, ty)} Q{P(x + w * .78, ty + 10)} {P(x + w * .82, hz - h)} L{P(x + w, hz - h)}')
            spires.append((tx, ty - 10))
        else:
            bank.append(f'L{P(x, hz - h)} L{P(x + w, hz - h)}')
        x += w
    bank.append(f'L{W + 10},{hz + 6} Z'); o.append(f'<path d="{" ".join(bank)}" fill="#141633"/>')
    for tx, ty in spires:
        o.append(f'<line x1="{tx:.1f}" y1="{ty:.1f}" x2="{tx:.1f}" y2="{ty - 22:.1f}" stroke="#141633" stroke-width="2"/><path d="M{P(tx, ty - 22)} L{P(tx + 14, ty - 18)} L{P(tx, ty - 14)} Z" fill="#141633"/>')
    g = uid('rv'); o.append(f'<defs>{lin(g, [(0, "#232A58"), (1, "#0B0F26")])}</defs><rect x="-10" y="{hz}" width="{W + 20}" height="{Hh - hz + 10}" fill="url(#{g})"/>')
    for i in range(7):   # the ghat's steps on the left
        y = hz + 40 + i * 44; o.append(f'<path d="M-10,{y:.1f} L{W * .12 + i * 26:.1f},{y:.1f} L{W * .12 + i * 26 + 30:.1f},{y + 44:.1f} L-10,{y + 44:.1f} Z" fill="#2B2D55" stroke="#3A3C6B" stroke-width="1.2"/>')
    cx, cy = W * .58, Hh * .78
    for i in range(10):   # the lamp's light on the water
        y = cy + 30 + i * 13; w = 40 - i * 3
        o.append(f'<rect x="{cx + 20 - w / 2:.1f}" y="{y:.1f}" width="{w:.1f}" height="3.4" rx="1.7" fill="#FFC970" opacity="{.75 - i * .06:.2f}"/>')
    o.append(diya(cx, cy, 70))
    return ''.join(o)


def sc_chart(W, Hh):
    o = [sky(W, Hh, [(0, '#121A36'), (1, '#24305A')]), stars(W, Hh, 60, 81, '#F7E7C2', 1)]
    s = min(W * .56, Hh * .6); o.append(north_chart((W - s) / 2, Hh * .3, s, '#E2BF6A', lit=1, sun_in=1))
    return ''.join(o)


def three_windows(objs):
    """three small windows side by side on one sill, for a sentence that names three things"""
    o = []; W, Hh, gap, y = 244, 520, 46, 168; x0 = 540 - (3 * W + 2 * gap) / 2
    for k, (bg, draw) in enumerate(objs):
        x = x0 + k * (W + gap)
        o.append(window(sky(W, Hh, bg) + draw(W, Hh), W, Hh, W * .48, x, y, sill=False))
    sy = y + Hh
    o.append(f'<rect x="{x0 - 40}" y="{sy}" width="{3 * W + 2 * gap + 80}" height="20" rx="3" fill="#E8D6B2" stroke="{GOLD}" stroke-width="2"/>')
    o.append(f'<rect x="{x0 - 28}" y="{sy + 20}" width="{3 * W + 2 * gap + 56}" height="8" fill="#E1CBA2" stroke="{GOLD}" stroke-width="1.4"/>')
    return ''.join(o)


def ob_mirror(W, Hh):
    cx, cy = W / 2, Hh * .52; g = uid('mi')
    return (f'<defs>{lin(g, [(0, "#E8F0F4"), (1, "#9FB3C2")], 0, 0, 1, 1)}</defs>'
            f'<rect x="{cx - 9:.1f}" y="{cy + 96:.1f}" width="18" height="92" rx="7" fill="#C9963E" stroke="#7A4A1C" stroke-width="2"/>'
            f'<circle cx="{cx:.1f}" cy="{cy + 196:.1f}" r="13" fill="#D9A441" stroke="#7A4A1C" stroke-width="2"/>'
            f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="86" ry="108" fill="#D9A441" stroke="#7A4A1C" stroke-width="2.4"/>'
            + ''.join(f'<circle cx="{cx + 86 * math.cos(a):.1f}" cy="{cy + 108 * math.sin(a):.1f}" r="5" fill="#F3CF7A" stroke="#7A4A1C" stroke-width="1"/>' for a in [2 * math.pi * k / 20 for k in range(20)])
            + f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="68" ry="88" fill="url(#{g})" stroke="#7A4A1C" stroke-width="2"/>'
            + sun(cx, cy - 6, 24, nrays=40, petals=12) + f'<path d="M{P(cx - 48, cy - 50)} L{P(cx - 20, cy - 70)}" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".6"/>')


def ob_tree(W, Hh):
    gx, gy = W * .42, Hh * .86; o = [f'<rect x="-10" y="{gy:.1f}" width="{W + 20}" height="{Hh - gy + 10:.1f}" fill="#C8A170" opacity=".6"/>']
    o.append(f'<path d="M{P(gx - 16, gy)} C{P(gx - 10, gy - 70)} {P(gx - 18, gy - 120)} {P(gx - 6, gy - 170)} L{P(gx + 8, gy - 170)} C{P(gx + 16, gy - 120)} {P(gx + 12, gy - 70)} {P(gx + 20, gy)} Z" fill="#6E4326" stroke="#3E2414" stroke-width="1.6"/>')
    for dx, bend in ((-54, -8), (-30, 5), (36, -6), (58, 7)):
        o.append(f'<path d="M{P(gx + dx, gy - 156)} Q{P(gx + dx + bend, gy - 80)} {P(gx + dx * 1.08, gy)}" fill="none" stroke="#7A4E2E" stroke-width="1.6" opacity=".75"/>')
    blobs = ((-58, -190, 46), (52, -196, 50), (0, -236, 58), (-30, -168, 44), (34, -166, 42), (0, -190, 46), (-74, -150, 30), (76, -152, 30))
    o.append(''.join(f'<circle cx="{gx + x:.1f}" cy="{gy + y:.1f}" r="{r + 2.2}" fill="#34481E"/>' for x, y, r in blobs))
    o.append(''.join(f'<circle cx="{gx + x:.1f}" cy="{gy + y:.1f}" r="{r}" fill="#557532"/>' for x, y, r in blobs))
    for x, y, r in ((-62, -204, 26), (40, -214, 30), (-6, -252, 32), (-26, -180, 22), (30, -180, 20), (-80, -160, 14), (70, -164, 16)):
        o.append(f'<circle cx="{gx + x:.1f}" cy="{gy + y:.1f}" r="{r}" fill="#7FA14C" opacity=".75"/>')
    sx = W * .8
    o.append(f'<path d="M{P(sx, gy)} Q{P(sx - 3, gy - 30)} {P(sx + 2, gy - 52)}" fill="none" stroke="#5B7A2E" stroke-width="3.2" stroke-linecap="round"/>')
    for a, (lx, ly) in ((-35, (sx - 2, gy - 34)), (30, (sx + 2, gy - 44)), (-10, (sx + 2, gy - 54))):
        o.append(f'<path d="M0,0 C8,-8 20,-8 26,0 C20,8 8,8 0,0 Z" transform="translate({lx:.1f} {ly:.1f}) rotate({a})" fill="#7A9B48" stroke="#34481E" stroke-width="1.2"/>')
    return ''.join(o)


def ob_seal(W, Hh):
    cx, cy = W / 2, Hh * .58; rng = random.Random(3)
    blob = ' '.join(P(cx + (70 + rng.uniform(-6, 6)) * math.cos(2 * math.pi * k / 26), cy + (70 + rng.uniform(-6, 6)) * math.sin(2 * math.pi * k / 26)) for k in range(26))
    o = [f'<path d="M{P(cx - 30, cy + 40)} L{P(cx - 56, cy + 150)} L{P(cx - 34, cy + 136)} L{P(cx - 22, cy + 160)} L{P(cx, cy + 50)} Z" fill="#7A2A1D"/>',
         f'<path d="M{P(cx + 30, cy + 40)} L{P(cx + 56, cy + 150)} L{P(cx + 34, cy + 136)} L{P(cx + 22, cy + 160)} L{P(cx, cy + 50)} Z" fill="#9E3A26"/>',
         f'<polygon points="{blob}" fill="#B23A28" stroke="#6E1F12" stroke-width="2"/>',
         f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="52" fill="none" stroke="#7E2416" stroke-width="3"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="46" fill="#C2452F"/>']
    for k in range(16):
        a = 2 * math.pi * k / 16
        o.append(f'<line x1="{cx + 20 * math.cos(a):.1f}" y1="{cy + 20 * math.sin(a):.1f}" x2="{cx + (36 if k % 2 == 0 else 30) * math.cos(a):.1f}" y2="{cy + (36 if k % 2 == 0 else 30) * math.sin(a):.1f}" stroke="#7E2416" stroke-width="2.6" stroke-linecap="round"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="15" fill="#7E2416"/><circle cx="{cx - 4:.1f}" cy="{cy - 5:.1f}" r="5" fill="#E07A5F" opacity=".7"/>')
    o.append(chhatra(cx, cy - 104, 120))
    return ''.join(o)


# ------------------------------------------------------------------ the page
CSS = f"""{FONTS}
*{{box-sizing:border-box}} body{{margin:0}}
.slide{{position:relative;width:1080px;height:1350px;overflow:hidden;background:radial-gradient(120% 80% at 50% 30%,#FBF6EC 0%,{PAPER} 55%,#EDE2CD 100%)}}
.slide:after{{content:'';position:absolute;inset:0;opacity:.11;mix-blend-mode:multiply;pointer-events:none;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='260' height='260'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .42  0 0 0 0 .3  0 0 0 0 .18  0 0 0 .8 0'/></filter><rect width='260' height='260' filter='url(%23n)'/></svg>")}}
.kick{{position:absolute;top:44px;left:0;right:0;text-align:center;font:600 18px/1 Inter;letter-spacing:.34em;text-transform:uppercase;color:#9A6B3A}}
.txt{{position:absolute;left:80px;right:80px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.lab{{display:flex;align-items:center;gap:18px;font:600 21px/1 Inter;letter-spacing:.3em;text-transform:uppercase;color:{VERM};margin-bottom:22px}}
.lab:before,.lab:after{{content:'';width:54px;height:1.5px;background:{GOLD}}}
.st{{font-family:'Cormorant Garamond';font-weight:600;color:{INK};line-height:1.06;letter-spacing:-.005em;text-wrap:balance;font-variant-numeric:lining-nums;max-width:900px}}
.st em{{font-style:italic;color:{VERM}}}
.t{{font-family:'Cormorant Garamond';font-weight:600;color:{INK};line-height:1;letter-spacing:-.01em;text-wrap:balance}}
.sub{{font:italic 500 44px/1.2 'Cormorant Garamond';color:{VERM};text-wrap:balance;max-width:860px;margin-top:18px}}
.cl{{font:italic 500 40px/1.25 'Cormorant Garamond';color:{INK2};text-wrap:balance;max-width:860px;margin-top:16px}}
.pill{{display:inline-block;font:600 34px/1 Inter;letter-spacing:.02em;color:{INK};padding:18px 40px;border:2px solid {INK};border-radius:999px;margin-top:26px}}
.foot{{position:absolute;bottom:40px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:14px}}
.fs{{font:600 34px/1 'Cormorant Garamond';color:{INK}}} .fu{{font:600 13px/1 Inter;letter-spacing:.32em;color:#8F8371;margin-top:6px}}
.swipe{{position:absolute;right:70px;bottom:52px;font:600 17px/1 Inter;letter-spacing:.3em;text-transform:uppercase;color:#9A6B3A}}
"""


def esc(t):
    t = H.escape(str(t), quote=False).replace("'", '’')
    return re.sub(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{1,2})', r'\1&nbsp;\2', t)


def emph(t, words):
    t = esc(t)
    for w in words or []:
        t = t.replace(esc(w), f'<em>{esc(w)}</em>', 1)
    return t


def page(svg_body, text_html, kicker=None, text_top=905, text_h=300, swipe=False):
    foot = (f'<div class="foot">{mark(44)}<div style="text-align:left"><div class="fs">Sutram</div><div class="fu">ASKSUTRAM.COM</div></div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="slide">'
            f'<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">{svg_body}</svg>'
            + (f'<div class="kick">{esc(kicker)}</div>' if kicker else '')
            + f'<div class="txt" style="top:{text_top}px;height:{text_h}px">{text_html}</div>{foot}'
            + ('<div class="swipe">Swipe &#8594;</div>' if swipe else '') + '</div></body></html>')


def split_label(t):
    m = re.match(r'^([A-Z][^:.?!]{1,44}):\s+(.+)$', t)
    if not m or len(m.group(1).split()) > 7: return None, t
    r = m.group(2); return m.group(1), r[:1].upper() + r[1:]


def statement(t, words, size=None):
    lab, rest = split_label(t); n = len(rest)
    size = size or (84 if n <= 34 else 76 if n <= 48 else 68 if n <= 70 else 60)
    return (f'<div class="lab">{esc(lab)}</div>' if lab else '') + f'<div class="st" style="font-size:{size}px">{emph(rest, words)}</div>'


def sun_post():
    posts = json.load(open(os.path.join(REPO, 'muse', 'posts.json'))); p = posts[3]
    S = p['slides']; check = [c for c in p['caption'] if c.startswith('Check your own chart:')][-1]
    kick = 'The 9 Grahas in Plain Words'
    W, Hh = 760, 680; x, y = 160, 150
    slides = []
    # 1 cover
    slides.append(page(window(sc_cover(820, 760), 820, 760, 820 * .46, 130, 110),
                       f'<div class="t" style="font-size:98px">{esc(p["title"])}</div><div class="sub">{esc(p["subtitle"])}</div>', None, 935, 250, swipe=True))
    # 2 the king
    slides.append(page(window(sc_king(W, Hh), W, Hh, None, x, y), statement(S[0], ['king']), kick))
    # 3 self, father, authority
    objs = [([(0, '#FBE7C4'), (1, '#F1C27E')], ob_mirror), ([(0, '#F3E3C6'), (1, '#D9B98A')], ob_tree), ([(0, '#F9DDB4'), (1, '#E9A766')], ob_seal)]
    slides.append(page(three_windows(objs), statement(S[1], ['self', 'father', 'authority'], 76), kick, 735, 360))
    # 4 dawn
    slides.append(page(window(sc_dawn(W, Hh), W, Hh, None, x, y), statement(S[2], ['energy']), kick))
    # 5 strong, 6 hard
    slides.append(page(window(sc_calm(W, Hh), W, Hh, None, x, y), statement(S[3], ['Calm confidence']), kick))
    slides.append(page(window(sc_hard(W, Hh), W, Hh, None, x, y), statement(S[4], ['Pride']), kick))
    # 7 one step
    slides.append(page(window(sc_lamp(W, Hh), W, Hh, None, x, y), statement(S[5], ['yours alone']), kick))
    # 8 check your own chart
    body = check[len('Check your own chart:'):].strip(); body = body[:1].upper() + body[1:]
    first, _, rest = body.partition('. ')
    cta = (f'<div class="lab">Check your own chart</div><div class="st" style="font-size:54px">{esc(first)}.</div>'
           + (f'<div class="cl">{esc(rest)}</div>' if rest else '') + '<div class="pill">sutram.ca</div>')
    slides.append(page(window(sc_chart(W, 600), W, 600, None, x, y), cta, kick, 820, 390))
    return 'jk-graha-1-sun', slides, p


def render(pid, slides):
    out = os.path.join(REPO, 'posts', pid); os.makedirs(out, exist_ok=True); outs = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
        for i, html in enumerate(slides, 1):
            fn = os.path.join(out, f'_s{i}.html'); open(fn, 'w').write(html); pg.goto('file://' + fn); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(250)
            ov = pg.evaluate("()=>{const t=document.querySelector('.txt');return t.scrollHeight-t.clientHeight}")
            if ov > 0: print(f'  ! slide {i}: text overflows by {ov}px')
            raw = os.path.join(out, f'_raw{i}.png'); pg.screenshot(path=raw); os.remove(fn)
            o = os.path.join(out, f'{pid}-{i}.jpg'); Image.open(raw).convert('RGB').resize((1080, 1350), Image.LANCZOS).save(o, quality=93, optimize=True, progressive=True); os.remove(raw); outs.append(o)
        b.close()
    n = len(outs); cols = 4; rows = (n + cols - 1) // cols
    sheet = Image.new('RGB', (24 + cols * 384, 24 + rows * 474), (230, 223, 210))
    for k, o in enumerate(outs):
        r, c = divmod(k, cols); sheet.paste(Image.open(o).resize((360, 450), Image.LANCZOS), (24 + c * 384, 24 + r * 474))
    sheet.save(os.path.join(out, f'{pid}-overview.jpg'), quality=88); print(pid, '->', n, 'slides')
    return outs


if __name__ == '__main__':
    if sys.argv[1:] == ['sun']:
        pid, slides, p = sun_post(); render(pid, slides)
