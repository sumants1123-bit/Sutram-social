"""Drawings for Muse's posts (7 Dec 2026). Sumant, after the first examples: "More drawings per slide", a picture that
shows each idea, as in the gemstone post he loved. Every drawing is shapes only, no words, so Muse's rule (every word on
the image comes from her file) still holds. Each function takes a style S (tools/look2.py) and returns an <svg>; the same
drawing is line art with flat fills in one look and soft flat shapes in another, from S['lineart']."""
import math

_N = [0]


def uid(p='g'):
    _N[0] += 1
    return f'{p}{_N[0]}'


def svg(w, h, body, width=None):
    W = width or w
    return f'<svg viewBox="0 0 {w} {h}" width="{W:.0f}" height="{W * h / w:.0f}" style="display:block;overflow:visible">{body}</svg>'


def st(S, k=1.0, col=None):
    """the stroke of line art; nothing in the flat look"""
    if not S['lineart']: return ''
    return f' stroke="{col or S["line"]}" stroke-width="{S["sw"] * k:.2f}" stroke-linejoin="round" stroke-linecap="round"'


def P(x, y): return f'{x:.1f},{y:.1f}'


# ------------------------------------------------------------------ parts
def glow(cx, cy, r, col, op=.5):
    g = uid('gl')
    return (f'<defs><radialGradient id="{g}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#{g})"/>')


def sun(cx, cy, r, S, rays=16, petals=True, thin=True, ring=True, k_in=1.14, k_out=1.62, hot=False):
    """an Indian sun: a disc, lotus-petal rays and thin rays between; hot=True: sharp, long, uneven rays (the hard Sun)"""
    g = uid('sn'); o = [f'<defs><radialGradient id="{g}" cx="40%" cy="36%" r="72%"><stop offset="0" stop-color="{S["sun0"]}"/>'
                        f'<stop offset=".55" stop-color="{S["sun1"]}"/><stop offset="1" stop-color="{S["sun2"]}"/></radialGradient></defs>']
    o.append(glow(cx, cy, r * 2.3, S['sun1'], .28))
    if rays:
        for k in range(rays):
            a = 360 * k / rays
            if hot:
                L = r * (k_out + (.55 if k % 2 else .15)); w = r * .13
                d = f'M{r * 1.06:.1f},{-w:.1f} L{L:.1f},0 L{r * 1.06:.1f},{w:.1f} Z'
                o.append(f'<path d="{d}" transform="translate({cx:.1f} {cy:.1f}) rotate({a:.1f})" fill="{S["hot"]}"{st(S, .8)}/>')
                continue
            if petals:
                r1, r2, w = r * k_in, r * k_out, r * .17
                d = f'M{r1:.1f},0 Q{(r1 + r2) / 2:.1f},{-w:.1f} {r2:.1f},0 Q{(r1 + r2) / 2:.1f},{w:.1f} {r1:.1f},0 Z'
                o.append(f'<path d="{d}" transform="translate({cx:.1f} {cy:.1f}) rotate({a:.1f})" fill="{S["ray"]}"{st(S, .8)}/>')
            if thin:
                a2 = math.radians(a + 180 / rays)
                o.append(f'<line x1="{cx + r * 1.12 * math.cos(a2):.1f}" y1="{cy + r * 1.12 * math.sin(a2):.1f}" x2="{cx + r * (k_out - .2) * math.cos(a2):.1f}" '
                         f'y2="{cy + r * (k_out - .2) * math.sin(a2):.1f}" stroke="{S["ray2"]}" stroke-width="{max(2.2, S["sw"]):.1f}" stroke-linecap="round"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#{g})"{st(S)}/>')
    if ring: o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * .7:.1f}" fill="none" stroke="{S["sunring"]}" stroke-width="{max(1.6, S["sw"] * .7):.1f}" opacity=".55"/>')
    return ''.join(o)


def crown(cx, cy, w, S):
    """a crown standing on (cx, cy)"""
    h = w * .62; X = lambda f: cx + f * w; Y = lambda f: cy - f * h
    d = (f'M{P(X(-.5), Y(0))} L{P(X(-.5), Y(.72))} L{P(X(-.36), Y(.42))} L{P(X(-.24), Y(.9))} L{P(X(-.12), Y(.44))} L{P(X(0), Y(1))} '
         f'L{P(X(.12), Y(.44))} L{P(X(.24), Y(.9))} L{P(X(.36), Y(.42))} L{P(X(.5), Y(.72))} L{P(X(.5), Y(0))} Z')
    o = [f'<path d="{d}" fill="{S["gold"]}"{st(S)}/>',
         f'<rect x="{X(-.5):.1f}" y="{Y(.2):.1f}" width="{w:.1f}" height="{h * .2:.1f}" fill="{S["gold2"]}"{st(S, .8)}/>']
    for f, hh in ((-.5, .72), (-.24, .9), (0, 1), (.24, .9), (.5, .72)):
        o.append(f'<circle cx="{X(f):.1f}" cy="{Y(hh) - w * .03:.1f}" r="{w * .045:.1f}" fill="{S["jewel"]}"{st(S, .6)}/>')
    return ''.join(o)


def orb(name, cx, cy, r, S):
    """a small graha: its classical colour, Saturn's ring, the Moon's soft light, Rahu and Ketu as smoke"""
    c0, c1 = S['grahas'][name]; g = uid('ob')
    o = [f'<defs><radialGradient id="{g}" cx="38%" cy="34%" r="75%"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></radialGradient></defs>']
    ring = (f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r * 1.75:.1f}" ry="{r * .5:.1f}" fill="none" stroke="{S["ringcol"]}" stroke-width="{r * .16:.1f}" '
            f'transform="rotate(-14 {cx:.1f} {cy:.1f})"/>')
    if name == 'Saturn': o.append(ring)
    if name == 'Ketu':
        o.append(f'<path d="M{P(cx + r * .2, cy - r * .9)} Q{P(cx + r * 2.2, cy - r * 1.2)} {P(cx + r * 3.1, cy - r * .2)} Q{P(cx + r * 1.8, cy + r * .1)} {P(cx + r * .4, cy + r * .9)} Z" fill="{c1}" opacity=".35"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#{g})"{st(S, .7)}/>')
    if name == 'Saturn':   # the front half of the ring passes over the disc
        cid = uid('cl')
        o.append(f'<defs><clipPath id="{cid}"><rect x="{cx - 3 * r:.1f}" y="{cy:.1f}" width="{6 * r:.1f}" height="{3 * r:.1f}" transform="rotate(-14 {cx:.1f} {cy:.1f})"/></clipPath></defs>'
                 f'<g clip-path="url(#{cid})">{ring}</g>')
    if name == 'Rahu':
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 1.28:.1f}" fill="none" stroke="{c0}" stroke-width="{r * .1:.1f}" stroke-dasharray="{r * .25:.1f} {r * .18:.1f}" opacity=".7"/>')
    if name == 'Moon':
        o.append(f'<circle cx="{cx - r * .3:.1f}" cy="{cy - r * .2:.1f}" r="{r * .16:.1f}" fill="{c1}" opacity=".35"/><circle cx="{cx + r * .3:.1f}" cy="{cy + r * .3:.1f}" r="{r * .11:.1f}" fill="{c1}" opacity=".3"/>')
    if name == 'Jupiter':
        for f in (-.35, .1, .45):
            o.append(f'<path d="M{P(cx - r * .95, cy + f * r)} Q{P(cx, cy + f * r + r * .12)} {P(cx + r * .95, cy + f * r)}" fill="none" stroke="{c1}" stroke-width="{r * .12:.1f}" opacity=".45"/>')
    return ''.join(o)


def person(x, y, h, S, pose='stand', col=None, halo=None):
    """a simple figure standing on (x, y), h tall; pose stand | up (arms raised) | hold (left hand out to a child) | proud"""
    col = col or S['figure']; hr = h * .115; hy = y - h + hr; y0 = hy + hr * 1.45
    o = []
    if halo: o.append(halo)
    body = (f'M{P(x - h * .15, y0 + h * .07)} Q{P(x - h * .15, y0)} {P(x - h * .08, y0)} L{P(x + h * .08, y0)} Q{P(x + h * .15, y0)} {P(x + h * .15, y0 + h * .07)} '
            f'L{P(x + h * .19, y)} L{P(x - h * .19, y)} Z')
    aw = h * .065
    arm = lambda x1, y1, x2, y2: f'<path d="M{P(x1, y1)} L{P(x2, y2)}" stroke="{col}" stroke-width="{aw:.1f}" stroke-linecap="round" fill="none"/>'
    if pose == 'up':
        o += [arm(x - h * .12, y0 + h * .05, x - h * .27, y0 - h * .3), arm(x + h * .12, y0 + h * .05, x + h * .27, y0 - h * .3)]
    elif pose == 'hold':
        o += [arm(x - h * .13, y0 + h * .06, x - h * .3, y0 + h * .36)]
    elif pose == 'proud':
        o += [arm(x - h * .13, y0 + h * .06, x - h * .21, y0 + h * .3), arm(x - h * .21, y0 + h * .3, x - h * .05, y0 + h * .27),
              arm(x + h * .13, y0 + h * .06, x + h * .21, y0 + h * .3), arm(x + h * .21, y0 + h * .3, x + h * .05, y0 + h * .27)]
    o.append(f'<path d="{body}" fill="{col}"/>')
    o.append(f'<circle cx="{x:.1f}" cy="{hy - (h * .03 if pose == "proud" else 0):.1f}" r="{hr:.1f}" fill="{col}"/>')
    return ''.join(o)


def arrow(x1, y1, x2, y2, col, w=5.0, head=16.0):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
    px, py = -math.sin(a) * head * .55, math.cos(a) * head * .55
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{w:.1f}" stroke-linecap="round"/>'
            f'<path d="M{P(x2, y2)} L{P(bx + px, by + py)} L{P(bx - px, by - py)} Z" fill="{col}"/>')


FLAME = 'M50,128 C22,128 6,108 11,82 C15,58 38,44 43,3 C57,22 62,37 58,54 C66,50 72,42 74,30 C91,52 94,75 89,91 C84,113 70,128 50,128 Z'


def flame(x, y, h, col):
    s = h / 128
    return f'<path d="{FLAME}" fill="{col}" transform="translate({x - 50 * s:.1f} {y - 128 * s:.1f}) scale({s:.4f})"/>'


def diya(cx, cy, w, S):
    """an oil lamp on (cx, cy), w wide, with its flame and light"""
    o = [glow(cx + w * .3, cy - w * .55, w * 1.05, S['flame1'], .5)]
    bowl = (f'M{P(cx - w * .5, cy - w * .1)} Q{P(cx - w * .42, cy + w * .32)} {P(cx, cy + w * .3)} Q{P(cx + w * .36, cy + w * .26)} {P(cx + w * .52, cy - w * .02)} '
            f'L{P(cx + w * .66, cy - w * .2)} L{P(cx + w * .4, cy - w * .14)} Q{P(cx, cy - w * .02)} {P(cx - w * .5, cy - w * .1)} Z')
    o.append(f'<path d="{bowl}" fill="{S["clay"]}"{st(S)}/>')
    o.append(f'<path d="M{P(cx - w * .4, cy + w * .08)} Q{P(cx, cy + w * .2)} {P(cx + w * .42, cy + w * .06)}" fill="none" stroke="{S["clay2"]}" stroke-width="{w * .03:.1f}" stroke-linecap="round" opacity=".7"/>')
    o.append(flame(cx + w * .55, cy - w * .18, w * .5, S['flame1']))
    o.append(flame(cx + w * .55, cy - w * .2, w * .28, S['flame0']))
    return ''.join(o)


def houses(s):
    """the twelve houses of the North Indian chart as polygons in a square of side s, house 1 at the top"""
    T, R, B, L, C = (s / 2, 0), (s, s / 2), (s / 2, s), (0, s / 2), (s / 2, s / 2)
    TL, TR, BR, BL = (0, 0), (s, 0), (s, s), (0, s)
    a, b, c, d = (s / 4, s / 4), (3 * s / 4, s / 4), (3 * s / 4, 3 * s / 4), (s / 4, 3 * s / 4)
    return {1: [T, b, C, a], 2: [TL, T, a], 3: [TL, a, L], 4: [L, a, C, d], 5: [L, d, BL], 6: [BL, d, B], 7: [B, d, C, c],
            8: [B, c, BR], 9: [BR, c, R], 10: [R, c, C, b], 11: [R, b, TR], 12: [TR, b, T]}


def chart(x, y, s, S, lit=None, sun_in=None):
    """the North Indian chart; lit: a house tinted; sun_in: a small Sun drawn in that house"""
    H = houses(s); o = [f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{S["paper"]}" stroke="{S["chartline"]}" stroke-width="3" rx="4"/>']
    if lit:
        pts = ' '.join(P(x + px, y + py) for px, py in H[lit]); o.append(f'<polygon points="{pts}" fill="{S["tint1"]}" stroke="none"/>')
    o.append(f'<g stroke="{S["chartline"]}" stroke-width="3" fill="none"><line x1="{x}" y1="{y}" x2="{x + s}" y2="{y + s}"/><line x1="{x + s}" y1="{y}" x2="{x}" y2="{y + s}"/>'
             f'<polygon points="{P(x + s / 2, y)} {P(x + s, y + s / 2)} {P(x + s / 2, y + s)} {P(x, y + s / 2)}"/></g>')
    if sun_in:
        pts = H[sun_in]; cx = x + sum(p[0] for p in pts) / len(pts); cy = y + sum(p[1] for p in pts) / len(pts)
        o.append(sun(cx, cy, s * .055, S, rays=12, thin=False, ring=False, k_out=1.55))
    return ''.join(o)


# ------------------------------------------------------------------ the Sun post
def sun_hero(S, width=620):
    return svg(700, 700, sun(350, 350, 150, S, rays=16), width)


def sun_king(S, width=860):
    """The Sun is the king of the chart: the Sun, crowned, and the other eight grahas around it like a court"""
    o = [sun(430, 236, 96, S, rays=16, k_out=1.5), crown(430, 104, 120, S)]
    names = ['Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu']
    for k, n in enumerate(names):
        t = math.radians(166 - k * (152 / 7))   # a wide arc under the Sun, like a court
        x = 430 + 350 * math.cos(t); y = 250 + 250 * math.sin(t)
        o.append(orb(n, x, y, 30, S))
    return svg(860, 560, ''.join(o), width)


def sun_three(S, width=880):
    """It rules your sense of self, your father, and authority: three pictures in that order"""
    o = []
    for k in range(3):
        cx = 150 + k * 290
        o.append(f'<circle cx="{cx}" cy="250" r="128" fill="{S["tint" + str(k + 1)]}"/>')
    # self: a figure with a small Sun at the heart
    o.append(person(150, 350, 210, S)); o.append(sun(150, 238, 17, S, rays=10, thin=False, ring=False, k_out=1.7))
    # father: a tall figure holding a child's hand
    o.append(person(470, 350, 220, S, 'hold')); o.append(person(392, 352, 118, S, col=S['figure2']))
    # authority: a building with columns
    x0, y0 = 580 + 70, 330; w = 160
    o.append(f'<path d="M{P(x0 - 12, y0 - 140)} L{P(x0 + w / 2, y0 - 205)} L{P(x0 + w + 12, y0 - 140)} Z" fill="{S["gold"]}"{st(S)}/>')
    o.append(f'<rect x="{x0 - 6}" y="{y0 - 140}" width="{w + 12}" height="16" fill="{S["gold2"]}"{st(S, .8)}/>')
    for i in range(4):
        o.append(f'<rect x="{x0 + 8 + i * 42:.1f}" y="{y0 - 120}" width="20" height="104" rx="4" fill="{S["figure"]}"/>')
    o.append(f'<rect x="{x0 - 16}" y="{y0 - 16}" width="{w + 32}" height="20" rx="3" fill="{S["figure"]}"/>')
    return svg(880, 400, ''.join(o), width)


def sunrise(S, width=860):
    """It is the energy you wake up with: the Sun coming up and someone stretching to meet it"""
    o = [f'<defs><clipPath id="hz"><rect x="0" y="0" width="860" height="352"/></clipPath></defs>',
         f'<g clip-path="url(#hz)">{sun(430, 352, 130, S, rays=18, k_out=1.7)}</g>',
         f'<path d="M0,352 Q190,300 380,352 Z" fill="{S["hill1"]}"/><path d="M470,352 Q680,286 860,352 Z" fill="{S["hill2"]}"/>',
         f'<line x1="20" y1="352" x2="840" y2="352" stroke="{S["line"]}" stroke-width="3" opacity=".7"/>',
         person(650, 352, 170, S, 'up')]
    for bx, by, s in ((180, 150, 1), (232, 128, .8), (690, 96, .9)):
        o.append(f'<path d="M{P(bx - 16 * s, by)} Q{P(bx - 8 * s, by - 9 * s)} {P(bx, by)} Q{P(bx + 8 * s, by - 9 * s)} {P(bx + 16 * s, by)}" fill="none" stroke="{S["line"]}" stroke-width="3.2" stroke-linecap="round"/>')
    return svg(860, 420, ''.join(o), width)


def sun_strong(S, width=640):
    """Strong Sun: calm confidence, no need to shout. A figure standing still in a steady, even light"""
    halo = sun(320, 190, 120, S, rays=24, petals=False, k_out=1.45)
    return svg(640, 480, person(320, 452, 330, S, halo=halo) + f'<line x1="140" y1="452" x2="500" y2="452" stroke="{S["line"]}" stroke-width="3" opacity=".6"/>', width)


def sun_hard(S, width=720):
    """Hard Sun: pride, and taking everything personally. A crowned figure, arms folded, with every arrow aimed at it"""
    o = [f'<circle cx="360" cy="270" r="170" fill="{S["tint1"]}"/>', person(360, 430, 300, S, 'proud'), crown(360, 136, 70, S)]
    for a in (-155, -125, -55, -25, 8, 172, 32, 148):   # from every side but straight above and below
        t = math.radians(a); R1, R2 = 335, 212
        x1, y1 = 360 + R1 * math.cos(t), 280 + R1 * .85 * math.sin(t); x2, y2 = 360 + R2 * math.cos(t), 280 + R2 * .85 * math.sin(t)
        o.append(arrow(x1, y1, x2, y2, S['hot'], 5, 18))
    o.append(f'<line x1="200" y1="430" x2="520" y2="430" stroke="{S["line"]}" stroke-width="3" opacity=".6"/>')
    return svg(720, 470, ''.join(o), width)


def one_step(S, width=600):
    """One step: do one thing today that is yours alone. One lamp lit"""
    o = [diya(300, 330, 230, S)]
    for k, (x, y) in enumerate(((110, 380), (490, 384))):
        o.append(f'<g opacity=".35">{diya(x, y, 110, dict(S, flame0=S["clay2"], flame1=S["clay2"]))}</g>')
    return svg(600, 470, ''.join(o), width)


def find_sun(S, width=520):
    """Check your own chart: the chart, with the Sun in one house"""
    return svg(520, 520, chart(20, 20, 480, S, lit=10, sun_in=10), width)


SUN_POST = [sun_hero, sun_king, sun_three, sunrise, sun_strong, sun_hard, one_step, find_sun]
