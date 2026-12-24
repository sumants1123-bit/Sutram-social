"""Sutram Reel: "Seven grahas, one life". The stages of a human life, as Jyotish counts them, in one picture.

Asked by Sumant, Tue 8 Dec 2026 9:48 AM Toronto, after the chariot Reel "really took off": "planet is nothing but stages
of life ... that's one sutram thread. This is all one life ... moon is your child, very early child, and Mercury is your
teen, then come Guru, then come Saturn as old age ... It's nothing but stages of life, both psychological and physical.
And that's what whole life is, reality is ... So the absolute is composed of all these parts." At 10:20 AM he chose the
classical order over his own.

Drawn flat, in the chariot Reel's look (tools/reel/chariot_inner_world.py): cream, one idea a scene, large words held
long, cut paper with a cream edge. The picture is the old steps of life: seven steps that rise and fall, one figure on
each, every figure cut from its graha's colour. Each stage is shown alone, then the whole life is walked from the first
step to the last, a thread runs through it, and the seven come together as the parts of one person.

Sources, each opened on 8 Dec 2026:
- The order and the years: Varahamihira, Brihat Jataka 8.9 (Moon 1, Mars 2, Mercury 9, Venus 20, Jupiter 18, Sun 20,
  Saturn 50 years) and Kalyanavarma, Saravali 41.21 (the order), as given by Sanjay Rath, srath.com/?p=742. The ages are
  the years added up: Moon 0 to 1, Mars 1 to 3, Mercury 3 to 12, Venus 12 to 32, Jupiter 32 to 50, Sun 50 to 70,
  Saturn 70 to 120. 120 years is the full span Jyotish counts.
- The parts of one person: Brihat Jataka 2.1, the Sun the soul of Time, the Moon its mind, Mars its strength, Mercury
  its speech, Jupiter its knowledge and happiness, Venus its desire, Saturn its sorrow (claude/instagram-quote-bank.md, 8).
- The thread: Bhagavad Gita 7.7, "All this is strung on me, like pearls on a thread" (the quote bank's rendering, 6).
The body and mind lines for each stage are Sutram's plain reading of the stage and are not quoted from a text.
No chart of any person and no engine value.

    python3 tools/reel/seven_grahas_one_life.py stills 3 9 16 ...   look at every still at full size first
    python3 tools/reel/seven_grahas_one_life.py build              scenes, concat, drone, mux into posts/<ID>/
"""
import math, os, shutil, subprocess, sys
import skia

W, H, FPS = 1080, 1920, 30
MX, TW = 96, 888

BG = (246, 240, 228)
BGH = '#F6F0E4'
NAVY, SLATE, WARM = '#1E2A44', '#4E586C', '#756E61'
TERRA, TERRA_DK, ORANGE_DK = '#C2603E', '#8E3F22', '#C8552A'
GOLD, GOLD_LT, BRASS = '#D9A441', '#F6E3B0', '#A9813A'


def mixhex(h1, h2, u):
    a = [int(h1.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    b = [int(h2.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    return '#' + ''.join(f'{int(round(x + (y - x) * u)):02X}' for x, y in zip(a, b))


def trio(mid, pale_u=0.78, dark_u=0.38):
    return dict(pale=mixhex(mid, BGH, pale_u), mid=mid, dark=mixhex(mid, NAVY, dark_u))


# the seven, in the order of a life; colours are the site's graha colours (tools/look_zodiac.py GRAHA), the Sun a little
# deeper so it does not read as Jupiter beside it
STAGES = [
    dict(key='moon', name='The Moon', skt='Chandra', P=trio('#8B97A8', 0.72, 0.45), years=1, a0=0, a1=1, role='the mind'),
    dict(key='mars', name='Mars', skt='Mangala', P=trio('#C2643A'), years=2, a0=1, a1=3, role='strength'),
    dict(key='mercury', name='Mercury', skt='Budha', P=trio('#6C8F6A'), years=9, a0=3, a1=12, role='speech'),
    dict(key='venus', name='Venus', skt='Shukra', P=trio('#C79AB4', 0.72, 0.42), years=20, a0=12, a1=32, role='desire'),
    dict(key='jupiter', name='Jupiter', skt='Guru', P=trio('#D8B25A', 0.74, 0.40), years=18, a0=32, a1=50, role='knowledge and joy'),
    dict(key='sun', name='The Sun', skt='Surya', P=trio('#D5873A', 0.74, 0.40), years=20, a0=50, a1=70, role='the soul'),
    dict(key='saturn', name='Saturn', skt='Shani', P=trio('#4B5C8C', 0.74, 0.30), years=50, a0=70, a1=120, role='sorrow'),
]
L_BODY = dict(pale='#EDE3D0', mid='#A08A64', dark=mixhex('#A08A64', NAVY, 0.34))

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ID = 'seven-grahas-one-life'
FD = os.path.join(REPO, 'assets', 'fonts') + '/'
WORK = f'/tmp/reel/{ID}'
TF = {
    'fr600': skia.Typeface.MakeFromFile(FD + 'fraunces-latin-600-normal.ttf'),
    'fr500i': skia.Typeface.MakeFromFile(FD + 'fraunces-latin-500-italic.ttf'),
    'fr400i': skia.Typeface.MakeFromFile(FD + 'fraunces-latin-400-italic.ttf'),
    'in400': skia.Typeface.MakeFromFile(FD + 'Inter-Regular.otf'),
    'in500': skia.Typeface.MakeFromFile(FD + 'Inter-Medium.otf'),
}
assert all(TF.values())
_fonts = {}


def font(key, size):
    k = (key, size)
    if k not in _fonts:
        f = skia.Font(TF[key], size)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        f.setSubpixel(True)
        _fonts[k] = f
    return _fonts[k]


def col(hexc, a=1.0):
    h = hexc.lstrip('#')
    return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(round(255 * max(0.0, min(1.0, a)))))


def paint(hexc, a=1.0, stroke=False, width=0.0, dash=None, phase=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setColor(col(hexc, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(width)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    if dash:
        p.setPathEffect(skia.DashPathEffect.Make(dash, phase))
    return p


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ramp(t, t0, t1):
    if t1 <= t0:
        return 1.0 if t >= t1 else 0.0
    return ease((t - t0) / (t1 - t0))


def lerp(a, b, u):
    return a + (b - a) * u


from noperiods import tidy


def text(c, s, x, y, f, hexc, a=1.0, align='left'):
    s = tidy(s)      # Sumant, 24 Dec 2026: no periods in any video or post
    if a <= 0.003:
        return
    w = f.measureText(s)
    if align == 'center':
        x -= w / 2
    elif align == 'right':
        x -= w
    c.drawString(s, x, y, f, paint(hexc, a))


def wrap(s, f, maxw):
    lines, cur = [], ''
    for w_ in s.split():
        t_ = (cur + ' ' + w_).strip()
        if not cur or f.measureText(t_) <= maxw:
            cur = t_
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def block(c, s, x, y, f, hexc, a, lh, maxw=TW, align='left'):
    ls = list(s) if isinstance(s, (list, tuple)) else wrap(s, f, maxw)      # a list is already broken into lines
    for i, ln in enumerate(ls):
        text(c, ln, x, y + i * lh, f, hexc, a, align)
    return y + (len(ls) - 1) * lh


# ---------------- cut paper ----------------
def tone(hexc, ghost=False):
    """a colour as it is, or as a faint warm grey when the piece is only a ghost of itself"""
    if not ghost:
        return hexc
    h = hexc.lstrip('#')
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255
    return mixhex(BGH, WARM, 0.07 + 0.25 * (1 - lum))


def dirv(a):
    """a direction a degrees from straight down, turning toward the way the figure faces (+x)"""
    r = math.radians(a)
    return (math.sin(r), math.cos(r))


def along(p, a, l):
    d = dirv(a)
    return (p[0] + d[0] * l, p[1] + d[1] * l)


class Cut:
    """one piece of cut paper: shapes filled in one colour, with a cream edge that parts it from what lies behind"""

    def __init__(self):
        self.ps = []

    def add(self, p):
        self.ps.append(p)
        return self

    def circle(self, x, y, r):
        p = skia.Path()
        p.addCircle(x, y, r)
        return self.add(p)

    def oval(self, l, t, r, b):
        p = skia.Path()
        p.addOval(skia.Rect.MakeLTRB(l, t, r, b))
        return self.add(p)

    def rrect(self, l, t, r, b, rad):
        p = skia.Path()
        p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, t, r, b), rad, rad))
        return self.add(p)

    def cap(self, p0, p1, r0, r1):
        """a limb: two circles and the straight sides between them"""
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        d = math.hypot(dx, dy) or 1e-6
        nx, ny = -dy / d, dx / d
        q = skia.Path()
        q.moveTo(p0[0] + nx * r0, p0[1] + ny * r0)
        q.lineTo(p1[0] + nx * r1, p1[1] + ny * r1)
        q.lineTo(p1[0] - nx * r1, p1[1] - ny * r1)
        q.lineTo(p0[0] - nx * r0, p0[1] - ny * r0)
        q.close()
        self.circle(p0[0], p0[1], r0)
        self.circle(p1[0], p1[1], r1)
        return self.add(q)

    def draw(self, c, hexc, edge=4.0):
        if edge > 0:
            hp = paint(BGH, 1.0, True, edge * 2)
            for p in self.ps:
                c.drawPath(p, hp)
        fp = paint(hexc)
        for p in self.ps:
            c.drawPath(p, fp)


def with_alpha(c, a, fn):
    """draw a whole piece at one opacity, so its overlapping shapes do not show through each other"""
    if a <= 0.003:
        return
    if a < 0.999:
        c.saveLayerAlpha(None, int(round(255 * clamp(a))))
        fn()
        c.restore()
    else:
        fn()


def head_profile(cut, cx, cy, r=22.0):
    """a head in profile, looking right, at any size"""
    s = r / 22.0
    cut.circle(cx, cy, r)
    q = skia.Path()
    P = lambda x, y: (cx + x * s, cy + y * s)
    q.moveTo(*P(8, -21))
    q.cubicTo(*P(19, -16), *P(24, -9), *P(24, -3))
    q.lineTo(*P(31, 5))
    q.lineTo(*P(24, 8))
    q.lineTo(*P(25.5, 12.5))
    q.lineTo(*P(22.5, 15.5))
    q.cubicTo(*P(22.5, 22), *P(17, 27), *P(9, 27))
    q.lineTo(*P(-6, 24))
    q.close()
    return cut.add(q)


def eye(c, cx, cy, r=22.0, shut=False):
    s = r / 22.0
    if shut:
        e = skia.Path()
        e.moveTo(cx + 8 * s, cy - 3 * s)
        e.quadTo(cx + 13 * s, cy + 1 * s, cx + 19 * s, cy - 3 * s)
        c.drawPath(e, paint(BGH, 1, True, 2.2 * s))
        return
    e = skia.Path()
    e.moveTo(cx + 7 * s, cy - 3 * s)
    e.quadTo(cx + 13 * s, cy - 8.5 * s, cx + 20 * s, cy - 3 * s)
    e.quadTo(cx + 13 * s, cy + 0.5 * s, cx + 7 * s, cy - 3 * s)
    c.drawPath(e, paint(BGH))


def hair_path(kind, cx, cy, r):
    s = r / 22.0
    P = lambda x, y: (cx + x * s, cy + y * s)
    q = skia.Path()
    q.moveTo(*P(10, -21))
    q.cubicTo(*P(-4, -31), *P(-27, -20), *P(-25, 2))
    if kind == 'long':                                  # falls behind to the shoulders
        q.cubicTo(*P(-26, 22), *P(-30, 44), *P(-36, 62))
        q.cubicTo(*P(-24, 64), *P(-14, 56), *P(-9, 44))
        q.cubicTo(*P(-8, 30), *P(-9, 18), *P(-8, 8))
    else:
        q.cubicTo(*P(-24, 12), *P(-19, 20), *P(-12, 23))
        q.lineTo(*P(-8, 8))
    q.cubicTo(*P(-6, -6), *P(2, -13), *P(13, -13))
    q.close()
    return q


# ---------------- one person, any age ----------------
HIP = (0.0, -150.0)


def person(c, P, t=0.0, ghost=False, k=1.0, hr=1.0, lean=0.0, legs=(4, 0, -4, 0), near=(6, 8), far=(-8, 4),
           cloth='dhoti', hair='short', beard=False, white=False, grey=0.0, head_tilt=0.0, shut=False, props=None, behind=None):
    """A person in profile, facing right, feet on y=0. Angles are degrees from straight down, turning forward.
    k scales the body; hr scales the head beyond that (children have big heads). props(c, pts) draws what the hands hold,
    behind(c, pts) what stands behind the figure. Both get the points the figure is built from, in the figure's frame."""
    mid, dark, pale = tone(P['mid'], ghost), tone(P['dark'], ghost), tone(P['pale'], ghost)
    skin, farc, clothc = mid, mixhex(mid, dark, 0.38), mixhex(mid, pale, 0.5)
    hairc = tone(mixhex(P['pale'], '#FFFFFF', 0.25), ghost) if white else (mixhex(dark, '#D9D3C8', grey) if grey else dark)
    c.save()
    c.scale(k, k)
    # legs, then set the lower foot on the ground
    nk = along(HIP, legs[0], 78)
    na = along(nk, legs[1], 72)
    fk = along(HIP, legs[2], 78)
    fa = along(fk, legs[3], 72)
    dy = -7 - max(na[1], fa[1])
    sh = lambda p: (p[0], p[1] + dy)
    hip, nk, na, fk, fa = sh(HIP), sh(nk), sh(na), sh(fk), sh(fa)
    pts = dict(hip=hip, na=na, fa=fa, dy=dy)
    # the upper body turns about the hip
    def up(p):
        x, y = p[0] - hip[0], p[1] - hip[1]
        a = math.radians(lean)
        return (hip[0] + x * math.cos(a) - y * math.sin(a), hip[1] + x * math.sin(a) + y * math.cos(a))
    shoulder_y = hip[1] - 86
    hr_ = 22.0 * hr
    head_c = up((5, shoulder_y - 12 - hr_))
    heart = up((10, shoulder_y + 30))
    nsh, fsh = up((6, shoulder_y + 8)), up((-6, shoulder_y + 8))
    ne = along(nsh, near[0] + lean, 46)
    nh = along(ne, near[1] + lean, 42)
    fe = along(fsh, far[0] + lean, 46)
    fh = along(fe, far[1] + lean, 42)
    pts.update(head=head_c, r=hr_, heart=heart, nh=nh, fh=fh, ne=ne, fe=fe, nsh=nsh, top=(head_c[0], head_c[1] - hr_))
    if behind:
        behind(c, pts)
    # far arm and far leg
    Cut().cap(fsh, fe, 10.5, 8.5).cap(fe, fh, 8.5, 6.5).circle(fh[0], fh[1], 7.8).draw(c, farc)
    Cut().cap(fk, fa, 9.5, 6.5).cap(fa, (fa[0] + 19, fa[1] + 1), 6.5, 5.2).cap(hip, fk, 12, 9.5).draw(c, farc)
    # near leg
    Cut().cap(hip, nk, 12, 9.5).cap(nk, na, 9.5, 6.5).cap(na, (na[0] + 19, na[1] + 1), 6.5, 5.2).draw(c, skin)
    # cloth
    lo_x, hi_x = min(na[0], fa[0], nk[0], fk[0]), max(na[0], fa[0], nk[0], fk[0])
    if cloth in ('dhoti', 'robe', 'shorts', 'frock'):
        top_y = shoulder_y + (2 if cloth == 'frock' else 66)
        hem_y = {'dhoti': (nk[1] + na[1]) / 2 + 8, 'robe': max(na[1], fa[1]) - 8, 'shorts': min(nk[1], fk[1]) + 4,
                 'frock': min(nk[1], fk[1]) - 2}[cloth]
        flare = {'dhoti': 14, 'robe': 20, 'shorts': 8, 'frock': 18}[cloth]
        hl, hrx = lo_x - flare, hi_x + flare
        wl, wr = -21, 21
        if cloth == 'frock':
            wl, wr = -30, 30
        top_l, top_r = up((wl, top_y)), up((wr, top_y))
        g = skia.Path()
        g.moveTo(*top_l)
        g.lineTo(*top_r)
        g.cubicTo(top_r[0] + 8, (top_r[1] + hem_y) / 2, hrx - 2, hem_y - 30, hrx, hem_y)
        n = 4
        for i in range(n):
            x0 = hrx + (hl - hrx) * i / n
            x1 = hrx + (hl - hrx) * (i + 1) / n
            g.quadTo((x0 + x1) / 2, hem_y + 9, x1, hem_y)
        g.cubicTo(hl + 2, hem_y - 30, top_l[0] - 8, (top_l[1] + hem_y) / 2, *top_l)
        g.close()
        Cut().add(g).draw(c, clothc)
        for u in (0.35, 0.65):                         # folds
            x0 = lerp(top_l[0], top_r[0], u)
            c.drawLine(x0, top_l[1] + 10, lerp(hl, hrx, u), hem_y - 8, paint(BGH, 0.5, True, 1.6))
    # torso, neck and head turn with the lean
    c.save()
    c.rotate(lean, hip[0], hip[1])
    sy = shoulder_y
    tp = skia.Path()
    tp.moveTo(-36, sy + 10)
    tp.cubicTo(-36, sy - 1, -22, sy - 4, -9, sy - 2)
    tp.lineTo(9, sy - 2)
    tp.cubicTo(22, sy - 4, 36, sy - 1, 36, sy + 10)
    tp.cubicTo(36, sy + 32, 23, sy + 52, 19, sy + 74)
    tp.lineTo(-19, sy + 74)
    tp.cubicTo(-23, sy + 52, -36, sy + 32, -36, sy + 10)
    tp.close()
    cut = Cut()
    if cloth != 'frock':
        cut.add(tp)
    hcx, hcy = 5, sy - 12 - hr_
    cut.rrect(-7, sy - 18, 7, sy + 2, 3)
    c.save()
    c.rotate(head_tilt, 0, sy - 6)
    head_profile(cut, hcx, hcy, hr_)
    cut.draw(c, skin)
    eye(c, hcx, hcy, hr_, shut)
    Cut().add(hair_path(hair, hcx, hcy, hr_)).draw(c, hairc, 3.0)
    if hair == 'bun':
        Cut().circle(hcx - 20 * hr_ / 22, hcy - 16 * hr_ / 22, 9 * hr_ / 22).draw(c, hairc, 3.0)
    if hair == 'tuft':
        Cut().circle(hcx + 2, hcy - hr_ - 3, 5.5 * hr_ / 22).draw(c, hairc, 2.5)
    if beard:
        s = hr_ / 22
        b = skia.Path()
        b.moveTo(hcx + 21 * s, hcy + 12 * s)
        b.cubicTo(hcx + 24 * s, hcy + 28 * s, hcx + 16 * s, hcy + 40 * s, hcx + 6 * s, hcy + 44 * s)
        b.cubicTo(hcx - 2 * s, hcy + 34 * s, hcx - 6 * s, hcy + 24 * s, hcx - 6 * s, hcy + 18 * s)
        b.close()
        Cut().add(b).draw(c, hairc, 2.5)
        c.drawLine(hcx + 13 * s, hcy + 14 * s, hcx + 22 * s, hcy + 13 * s, paint(BGH, 0.8, True, 1.8 * s))
    c.restore()
    if cloth != 'frock':                               # the thread across the chest, and a sash at the waist
        th = skia.Path()
        th.moveTo(-22, sy + 2)
        th.cubicTo(-8, sy + 28, 8, sy + 50, 15, sy + 70)
        c.drawPath(th, paint(BGH, 0.55, True, 1.7))
    c.restore()
    # near arm, and what it holds
    if props:
        props(c, pts, 'under')
    Cut().cap(nsh, ne, 10.5, 8.5).cap(ne, nh, 8.5, 6.5).circle(nh[0], nh[1], 7.8).draw(c, skin)
    if props:
        props(c, pts, 'over')
    c.restore()
    return {kk: ((v[0] * k, v[1] * k) if isinstance(v, tuple) else v * k) for kk, v in pts.items()}


# ---------------- the seven ----------------
def moon_fig(c, t, ghost=False):
    """the first year: a baby asleep in the crescent, rocking"""
    P = STAGES[0]['P']
    mid, dark, pale = tone(P['mid'], ghost), tone(P['dark'], ghost), tone(P['pale'], ghost)
    c.save()
    c.rotate(4.0 * math.sin(1.3 * t), 0, -40)
    boat = skia.Path()
    boat.moveTo(-96, -98)
    boat.cubicTo(-88, 4, 88, 4, 96, -98)
    boat.cubicTo(58, -40, -58, -40, -96, -98)
    boat.close()
    # the swaddled baby lies in the bowl, head to the right
    Cut().rrect(-58, -96, 30, -62, 17).draw(c, mixhex(mid, pale, 0.55))
    for x in (-34, -12, 10):
        c.drawLine(x, -94, x + 8, -64, paint(BGH, 0.6, True, 1.8))
    hc = (44, -82)
    Cut().circle(hc[0], hc[1], 21).draw(c, mid)
    Cut().circle(hc[0] - 2, hc[1] - 22, 5.5).draw(c, dark, 2.5)
    e = skia.Path()
    e.moveTo(hc[0] + 3, hc[1] - 4)
    e.quadTo(hc[0] + 9, hc[1] + 1, hc[0] + 15, hc[1] - 4)
    c.drawPath(e, paint(BGH, 1, True, 2.4))
    Cut().circle(hc[0] - 10, hc[1] + 10, 7.5).draw(c, mid, 2.5)       # a small fist by the cheek
    Cut().add(boat).draw(c, mixhex(mid, pale, 0.5), 4.0)
    rim = skia.Path()
    rim.moveTo(-84, -86)
    rim.cubicTo(-50, -38, 50, -38, 84, -86)
    c.drawPath(rim, paint(BGH, 0.7, True, 2.0))
    c.restore()
    return dict(heart=(0.0, -70.0), top=(0.0, -120.0))


def mars_fig(c, t, ghost=False):
    """ages 1 to 3: a toddler taking a step, arms out for balance"""
    P = STAGES[1]['P']
    w = math.sin(2.6 * t)
    return person(c, P, t, ghost, k=0.5, hr=1.62, lean=4 + 2 * w, legs=(16 + 3 * w, -4, -12 + 3 * w, 6), near=(72, 92 + 6 * w),
                  far=(-58, -40), cloth='frock', hair='tuft')


def mercury_fig(c, t, ghost=False):
    """ages 3 to 12: a child with a book, reading as it walks"""
    P = STAGES[2]['P']
    mid, pale, dark = tone(P['mid'], ghost), tone(P['pale'], ghost), tone(P['dark'], ghost)

    def book(c, pts, layer):
        if layer != 'under':
            return
        hx, hy = pts['nh']
        sx, sy = hx + 6, hy + 4                         # the spine of an open book, tipped up toward the eyes
        L = skia.Path()
        L.moveTo(sx, sy)
        L.lineTo(sx - 30, sy - 26)
        L.lineTo(sx - 22, sy - 52)
        L.lineTo(sx + 6, sy - 30)
        L.close()
        R = skia.Path()
        R.moveTo(sx, sy)
        R.lineTo(sx + 6, sy - 30)
        R.lineTo(sx + 40, sy - 34)
        R.lineTo(sx + 36, sy - 4)
        R.close()
        Cut().add(L).add(R).draw(c, mixhex(pale, BGH, 0.1), 3.0)
        c.drawLine(sx, sy, sx + 6, sy - 30, paint(dark, 0.6, True, 2.0))
        for k_ in range(3):
            c.drawLine(sx + 11, sy - 26 + 8 * k_, sx + 31, sy - 28 + 8 * k_, paint(mid, 0.55, True, 1.6))
            c.drawLine(sx - 20, sy - 40 + 8 * k_, sx - 4, sy - 26 + 8 * k_, paint(mid, 0.55, True, 1.6))
    return person(c, P, t, ghost, k=0.7, hr=1.3, lean=3, legs=(10, 2, -8, 6), near=(26, 112 + 3 * math.sin(1.4 * t)),
                  far=(22, 104), cloth='shorts', hair='short', head_tilt=14, props=book)


def lotus(c, x, y, s, P, ghost=False, sway=0.0):
    pale, mid = tone(P['pale'], ghost), tone(P['mid'], ghost)
    c.save()
    c.translate(x, y)
    c.rotate(sway)
    c.scale(s, s)
    for ang, ln in ((-38, 0.8), (38, 0.8), (-16, 1.0), (16, 1.0), (0, 1.1)):
        pt = skia.Path()
        c.save()
        c.rotate(ang)
        pt.moveTo(0, 0)
        pt.cubicTo(-11, -12 * ln, -9, -30 * ln, 0, -40 * ln)
        pt.cubicTo(9, -30 * ln, 11, -12 * ln, 0, 0)
        pt.close()
        Cut().add(pt).draw(c, mixhex(mid, pale, 0.25 if ang == 0 else 0.5), 2.5)
        c.restore()
    c.restore()


def venus_fig(c, t, ghost=False):
    """ages 12 to 32: youth in bloom, a lotus held up to the face"""
    P = STAGES[3]['P']
    sw = 5 * math.sin(1.1 * t)

    def flower(c, pts, layer):
        hx, hy = pts['nh']
        if layer == 'under':
            st = skia.Path()
            st.moveTo(hx + 2, hy + 6)
            st.cubicTo(hx + 4, hy - 8, hx + 8, hy - 22, hx + 14, hy - 34)
            c.drawPath(st, paint(tone('#6C8F6A', ghost), 1, True, 3.0))
        else:
            lotus(c, hx + 14, hy - 32, 0.72, P, ghost, sw)
    return person(c, P, t, ghost, k=1.0, hr=1.0, lean=-2, legs=(6, 0, -6, 2), near=(34, 158), far=(4, 12), cloth='robe',
                  hair='long', props=flower)


def jupiter_fig(c, t, ghost=False):
    """ages 32 to 50: the householder who teaches, a hand raised and a book held close"""
    P = STAGES[4]['P']
    mid, pale, dark = tone(P['mid'], ghost), tone(P['pale'], ghost), tone(P['dark'], ghost)

    def teach(c, pts, layer):
        if layer == 'over':                             # the open palm, fingers up, turned to the listener
            hx, hy = pts['nh']
            palm = Cut().rrect(hx - 9, hy - 16, hx + 9, hy + 4, 7)
            for k_, (dx_, ln) in enumerate(((-6.5, 15), (-2, 18), (2.5, 18), (7, 14))):
                palm.cap((hx + dx_, hy - 12), (hx + dx_ + 0.6, hy - 12 - ln), 2.6, 2.4)
            palm.cap((hx + 7, hy - 2), (hx + 15, hy - 12), 3.2, 2.6)
            palm.draw(c, mid, 2.5)
        if layer == 'under':                            # the long palm-leaf book under the far arm
            fx, fy = pts['fh']
            Cut().rrect(fx - 40, fy - 10, fx + 22, fy + 4, 3).draw(c, mixhex(pale, BRASS, 0.25), 3.0)
            c.drawLine(fx - 36, fy - 3, fx + 18, fy - 3, paint(dark, 0.5, True, 1.6))
    return person(c, P, t, ghost, k=1.0, hr=1.0, lean=0, legs=(5, 0, -5, 0), near=(56, 172 + 4 * math.sin(1.2 * t)),
                  far=(18, 96), cloth='dhoti', hair='bun', beard=True, props=teach)


def sun_fig(c, t, ghost=False):
    """ages 50 to 70: the elder upright in their own light, a staff in hand"""
    P = STAGES[5]['P']
    mid, pale, dark = tone(P['mid'], ghost), tone(P['pale'], ghost), tone(P['dark'], ghost)

    def halo(c, pts):
        hx, hy = pts['head']
        rot = 8 * t
        c.save()
        c.translate(hx - 2, hy + 2)
        c.rotate(rot)
        for i in range(12):
            ray = skia.Path()
            a = math.radians(i * 30)
            ca, sa_ = math.cos(a), math.sin(a)
            ray.moveTo(54 * ca - 6 * sa_, 54 * sa_ + 6 * ca)
            ray.lineTo(74 * ca, 74 * sa_)
            ray.lineTo(54 * ca + 6 * sa_, 54 * sa_ - 6 * ca)
            ray.close()
            Cut().add(ray).draw(c, mixhex(mid, pale, 0.45), 2.0)
        c.restore()
        Cut().circle(hx - 2, hy + 2, 48).draw(c, mixhex(pale, BGH, 0.2), 3.0)

    def staff(c, pts, layer):
        if layer != 'under':
            return
        hx, hy = pts['nh']
        Cut().rrect(hx - 4.5, hy - 120, hx + 4.5, pts['na'][1] + 7, 4).draw(c, mixhex(dark, BRASS, 0.3), 3.0)
        Cut().circle(hx, hy - 124, 9).draw(c, tone(GOLD, ghost), 3.0)
    return person(c, P, t, ghost, k=1.0, hr=1.0, lean=0, legs=(4, 0, -4, 0), near=(30, 84), far=(-6, 6), cloth='robe',
                  hair='short', beard=True, grey=0.45, behind=halo, props=staff)


def saturn_fig(c, t, ghost=False):
    """ages 70 to 120: bent with the years, walking slowly with a stick"""
    P = STAGES[6]['P']
    mid, pale, dark = tone(P['mid'], ghost), tone(P['pale'], ghost), tone(P['dark'], ghost)
    w = math.sin(0.9 * t)

    def cane(c, pts, layer):
        if layer != 'under':
            return
        hx, hy = pts['nh']
        gx = hx + 16
        cn = skia.Path()
        cn.moveTo(hx - 14, hy - 6)
        cn.quadTo(hx - 8, hy - 18, hx + 4, hy - 6)
        cn.lineTo(gx, pts['na'][1] + 7)
        c.drawPath(cn, paint(BGH, 1, True, 13))
        c.drawPath(cn, paint(mixhex(dark, BRASS, 0.35), 1, True, 7))
    return person(c, P, t, ghost, k=0.94, hr=1.0, lean=20, legs=(14 + 3 * w, -8, -6 - 3 * w, 4), near=(46, 38), far=(-20, 70),
                  cloth='robe', hair='short', beard=True, white=True, head_tilt=-8, props=cane)


FIGS = [moon_fig, mars_fig, mercury_fig, venus_fig, jupiter_fig, sun_fig, saturn_fig]


# ---------------- the steps of life ----------------
STEP_X = [126 + 138 * i for i in range(7)]
STEP_TOP = [1296, 1262, 1226, 1192, 1166, 1188, 1240]     # they rise to the middle of life and come down again
STEP_W = 128
GROUND = 1360
FIG_S = 0.5                                                # the figures' size on the steps


def step(c, i, a=1.0, ghost=False, label=True):
    s = STAGES[i]
    P = s['P']
    x = STEP_X[i]

    def fn():
        Cut().rrect(x - STEP_W / 2, STEP_TOP[i], x + STEP_W / 2, GROUND, 6).draw(c, tone(P['pale'], ghost), 3.0)
        c.drawLine(x - STEP_W / 2 + 8, STEP_TOP[i] + 9, x + STEP_W / 2 - 8, STEP_TOP[i] + 9, paint(tone(P['mid'], ghost), 0.9, True, 3.4))
        if label:
            f = font('in500', 26)
            yy = STEP_TOP[i] + 44
            text(c, f"{s['a0']} to {s['a1']}", x, yy, f, tone(P['dark'], ghost), 1.0, 'center')
    with_alpha(c, a, fn)


def fig_on_step(c, t, i, a=1.0, ghost=False, dx=0.0, dy=0.0, s=FIG_S):
    """draw stage i's figure standing on its step; returns its heart point on the canvas"""
    out = {}

    def fn():
        c.save()
        c.translate(STEP_X[i] + dx, STEP_TOP[i] + dy)
        c.scale(s, s)
        out.update(FIGS[i](c, t, ghost))
        c.restore()
    if a > 0.003:
        with_alpha(c, a, fn)
    else:
        c.save()
        c.translate(STEP_X[i] + dx, STEP_TOP[i] + dy)
        c.scale(s, s)
        rec = skia.PictureRecorder()
        out.update(FIGS[i](rec.beginRecording(skia.Rect(-400, -600, 400, 100)), t, ghost))
        c.restore()
    hx, hy = out.get('heart', (0, -70))
    return (STEP_X[i] + dx + hx * s, STEP_TOP[i] + dy + hy * s)


def hearts(t):
    """where each figure's heart sits on the steps, for the thread"""
    out = []
    rec = skia.PictureRecorder()
    cc = rec.beginRecording(skia.Rect(0, 0, W, H))
    for i in range(7):
        out.append(fig_on_step(cc, t, i, 1.0))
    return out


def smooth_path(pts):
    """a smooth curve through the points (Catmull-Rom, as cubics)"""
    p = skia.Path()
    p.moveTo(*pts[0])
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        p.cubicTo(*c1, *c2, *p2)
    return p


def part_of(path, u):
    """the first u of a path"""
    if u >= 0.999:
        return path
    m = skia.PathMeasure(path, False)
    out = skia.Path()
    m.getSegment(0, m.getLength() * clamp(u), out, True)
    return out


def pearl(c, x, y, i, r=10.0, a=1.0, ghost=False):
    P = STAGES[i]['P']

    def fn():
        c.drawCircle(x, y, r + 3.5, paint(BGH))
        c.drawCircle(x, y, r, paint(tone(P['mid'], ghost)))
        c.drawCircle(x - r * 0.32, y - r * 0.32, r * 0.3, paint('#FFFFFF', 0.5))
    with_alpha(c, a, fn)


def thread(c, hs, u, a=1.0, ghost=False, pearls=True, pu=None):
    """the gold thread from birth to the last step, through each figure's heart; u is how much of it is drawn"""
    pts = [(STEP_X[0] - 110, hs[0][1] + 18)] + list(hs) + [(STEP_X[6] + 100, hs[6][1] + 10)]
    path = smooth_path(pts)
    seg = part_of(path, u)

    def fn():
        c.drawPath(seg, paint(BGH, 1, True, 8))
        c.drawPath(seg, paint(tone(GOLD, ghost), 1, True, 3.4))
    with_alpha(c, a, fn)
    if pearls:
        n = len(pts) - 1
        for i, h in enumerate(hs):
            at = (i + 1) / n                           # the thread reaches a heart, then its pearl shows
            pa = a * ramp(u, at - 0.02, at + 0.04) if pu is None else a * pu[i]
            pearl(c, h[0], h[1], i, 10.0, pa, ghost)


def arch(c, t, a=1.0, ghost=False, only=None, figs=True, thread_u=1.0, appear=None):
    """the steps of life; appear[i] fades each figure in on its own"""
    def fn():
        for i in range(7):
            g = ghost or (only is not None and i != only)
            step(c, i, 1.0, g)
        hs = []
        for i in range(7):
            g = ghost or (only is not None and i != only)
            fa = 1.0 if appear is None else appear[i]
            dy = 0 if appear is None else 18 * (1 - appear[i])
            if figs:
                hs.append(fig_on_step(c, t, i, fa, g, 0, dy))
        if figs and thread_u > 0:
            thread(c, hs, thread_u, 1.0, ghost)
    with_alpha(c, a, fn)


# ---------------- scene timing: one idea a scene, words held long ----------------
STAGE_LEN = 11.5
_st0 = 15.0
_wk0 = _st0 + 7 * STAGE_LEN
S = [(0, 6), (6, _st0)] + [(_st0 + STAGE_LEN * k, _st0 + STAGE_LEN * (k + 1)) for k in range(7)] + [(_wk0, _wk0 + 12), (_wk0 + 12, _wk0 + 24.5), (_wk0 + 24.5, _wk0 + 31.5)]
TOTAL = S[-1][1]
SOLO0 = 2                                                  # scenes 2 to 8 are the seven stages, one each
HEADS = ['The first year: the Moon', 'Ages 1 to 3: Mars', 'Ages 3 to 12: Mercury', 'Ages 12 to 32: Venus',
         'Ages 32 to 50: Jupiter', 'Ages 50 to 70: the Sun', 'Ages 70 to 120: Saturn']
LINES = [  # body, mind: Sutram's plain reading of each stage
    ('Fed, held and rocked to sleep.', 'All feeling. A mother’s face.'),
    ('You stand, fall and stand again.', 'Will arrives, and the first no.'),
    ('Running, climbing, growing fast.', 'Words, school, friends, questions.'),   # no body part beside a graha (course brief, 9 Dec)
    ('The body comes into bloom.', 'Love, beauty and wanting.'),
    ('You carry a home and a craft.', 'You teach, and look for meaning.'),
    ('Upright, steady and seen.', 'You stand in your own light.'),
    ('The body slows and wears.', 'Patience, sorrow, letting go.'),
]
TODAY = [  # the same stage in today's Western life, Sutram's own examples
    ('Parental leave, night feeds,', 'a phone full of baby photos.'),
    ('First steps across the living room,', 'the terrible twos, daycare drop-offs.'),
    ('Homework, screens, the school bus,', 'best friends and sleepovers.'),
    ('College, first jobs, dating apps,', 'the gym and a first apartment.'),
    ('A mortgage, kids\u2019 weekend games,', 'leading a team, coaching new hires.'),
    ('A senior role or your own business,', 'people come to you for advice.'),
    ('Retirement and slower mornings,', 'grandchildren, giving things away.'),
]
ROLES = ['The Moon is the mind.', 'Mars is strength.', 'Mercury is speech.', 'Venus is desire.',
         'Jupiter is knowledge and joy.', 'The Sun is the soul.', 'Saturn is sorrow.']


def sa(t, i, delay=0.0, out=None):
    s0, s1 = S[i]
    if out is not None:
        s1 = out
    if t < s0 or t >= s1:
        return 0.0
    a = ramp(t, s0 + 0.15 + delay, s0 + 1.0 + delay) if i else 1.0      # the cover is whole from the first frame
    if i < len(S) - 1 or out is not None:
        a *= 1 - ramp(t, s1 - 0.6, s1)
    return a


def slide(t, i, delay=0.0):
    s0, _ = S[i]
    if i == 0:
        return 0.0
    return 24 * (1 - ramp(t, s0 + 0.15 + delay, s0 + 1.1 + delay))


def head(c, t, i, s, y=330, delay=0.0):
    return block(c, s, MX, y + slide(t, i, delay), font('fr500i', 76), NAVY, sa(t, i, delay), 88)


def body(c, t, i, s, y, delay=0.0, hexc=SLATE, out=None):
    return block(c, s, MX, y + slide(t, i, delay), font('in400', 44), hexc, sa(t, i, delay, out), 60)


def source(c, t, i, s, delay=2.0, right=False):
    text(c, s, W - MX if right else MX, 1508, font('in400', 28), WARM, sa(t, i, delay) * 0.95, 'right' if right else 'left')


# ---------------- the pictures ----------------
COVER_UP = -110


def draw_cover(c, t):
    a = sa(t, 0)
    if a > 0:
        c.save()
        c.translate(0, COVER_UP)                               # the picture sits higher on the opening, so "What you will learn" fits under it
        arch(c, t, a)
        c.restore()


RULER_Y, RULER_H = 860, 30


def ruler_x(age):
    return MX + (W - 2 * MX) * age / 120.0


def draw_ruler(c, t):
    """scene 2: one life of 120 years, cut into the seven stretches in their order"""
    i = 1
    s0, s1 = S[i]
    a = sa(t, i, 0.3)
    if a <= 0:
        return
    grow = ramp(t, s0 + 1.0, s0 + 5.2)
    edge = ruler_x(120 * grow)
    f_lab, f_age = font('in500', 26), font('in400', 26)
    for k, st in enumerate(STAGES):
        x0, x1 = ruler_x(st['a0']), min(ruler_x(st['a1']), edge)
        if x1 <= x0:
            continue
        P = st['P']
        r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 + 1.5, RULER_Y, x1 - 1.5 if x1 - x0 > 4 else x1, RULER_Y + RULER_H), 4, 4)
        c.drawRRect(r, paint(P['mid'], a))
        done = ramp(edge, ruler_x(st['a1']) - 30, ruler_x(st['a1']) - 1)
        if done > 0 and k >= 2:
            lx = (x0 + ruler_x(st['a1'])) / 2 + (8 if k == 2 else 0)
            ly = RULER_Y - (46 if k == 2 else 18)             # Mercury's stretch is narrow, so its name sits a tier up
            text(c, st['name'].replace('The ', ''), lx, ly, f_lab, P['dark'], a * done, 'center')
    # the first two stretches are too short to label in place
    d2 = ramp(edge, ruler_x(3), ruler_x(3) + 40)
    if d2 > 0:
        lx = ruler_x(0.8)
        c.drawLine(lx, RULER_Y - 6, lx, RULER_Y - 70, paint(WARM, a * d2, True, 1.6))
        text(c, 'Moon, Mars', MX, RULER_Y - 80, f_lab, SLATE, a * d2)
    for age in (0, 12, 32, 50, 70, 120):
        x = ruler_x(age)
        u = ramp(edge, x - 30, x - 1) if age else ramp(edge, 0, MX + 20)
        if u > 0:
            c.drawLine(x, RULER_Y + RULER_H + 6, x, RULER_Y + RULER_H + 16, paint(WARM, a * u, True, 1.6))
            text(c, str(age), x, RULER_Y + RULER_H + 50, f_age, WARM, a * u, 'center' if 0 < age < 120 else ('left' if age == 0 else 'right'))
    text(c, 'years of age', W / 2, RULER_Y + RULER_H + 96, font('in400', 26), WARM, a * ramp(t, s0 + 5.0, s0 + 5.8), 'center')
    # the seven steps wait, faint, below
    arch(c, t, a * 0.9 * ramp(t, s0 + 5.6, s0 + 6.6), ghost=True, thread_u=0)


SOLO_GROUND = 1190
SOLO_SCALE = [2.3, 2.4, 2.0, 1.42, 1.42, 1.42, 1.48]


def minimap(c, t, k, a):
    """the steps of life, small, with this stage in colour"""
    def fn():
        c.save()
        c.translate(540, 1452)
        c.scale(0.33, 0.33)
        c.translate(-540, -GROUND)
        arch(c, t, 1.0, only=k, thread_u=0)
        c.restore()
    with_alpha(c, a, fn)


def draw_solo(c, t):
    for k in range(7):
        i = SOLO0 + k
        s0, s1 = S[i]
        if not (s0 <= t < s1):
            continue
        st = STAGES[k]
        P = st['P']
        a = sa(t, i, 0.1)
        dy = 30 * (1 - ramp(t, s0 + 0.1, s0 + 1.2))

        def fn():
            Cut().rrect(540 - 230, SOLO_GROUND, 540 + 230, SOLO_GROUND + 34, 8).draw(c, P['pale'], 3.0)
            c.drawLine(540 - 220, SOLO_GROUND + 10, 540 + 220, SOLO_GROUND + 10, paint(P['mid'], 0.9, True, 3.4))
            c.save()
            c.translate(540 - (0 if k else 0), SOLO_GROUND + dy)
            sc = SOLO_SCALE[k]
            c.scale(sc, sc)
            FIGS[k](c, t)
            c.restore()
        with_alpha(c, a, fn)
        la = sa(t, i, 0.6)
        if la > 0:
            nm, sk = st['name'], st['skt']
            yrs = f"{st['years']} year" + ('' if st['years'] == 1 else 's')
            f1, f2 = font('fr500i', 52), font('in400', 30)
            w1 = f1.measureText(nm)
            tail = f'  {sk} · {yrs}'
            w2 = f2.measureText(tail)
            x = 540 - (w1 + w2) / 2
            text(c, nm, x, 1290, f1, NAVY, la)
            text(c, tail, x + w1, 1290, f2, WARM, la)
        minimap(c, t, k, sa(t, i, 1.0) * 0.95)


def draw_walk(c, t):
    """scene 10: the whole life, step by step, then the thread through it"""
    i = 9
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = ramp(t, s0 + 0.15, s0 + 1.0)                       # no fade at the end: the next scene picks the picture up as it is
    appear = [ramp(t, s0 + 0.8 + 0.7 * k, s0 + 1.5 + 0.7 * k) for k in range(7)]
    tu = ramp(t, s0 + 5.8, s0 + 8.6)
    arch(c, t, a, appear=appear, thread_u=tu)


MALA_C, MALA_R = (540, 1080), 236
ROLE_WORDS = ['the soul', 'the mind', 'strength', 'speech', 'knowledge and joy', 'desire', 'sorrow']
# the verse's order is Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn; their places on the ring, from the top
MALA_ORDER = [5, 0, 1, 2, 4, 3, 6]


def mala_pt(j, spin=0.0):
    ang = math.radians(-90 + j * 360 / 7 + spin)
    return (MALA_C[0] + MALA_R * math.cos(ang), MALA_C[1] + MALA_R * math.sin(ang))


def seated(c, x, y, s, a, t):
    """one person, seated and still, hands in the lap, the light at the heart"""
    P = L_BODY

    def fn():
        c.save()
        c.translate(x, y)
        c.scale(s, s)
        glow = 0.55 + 0.15 * math.sin(1.6 * t)
        sh = skia.Paint(AntiAlias=True)
        sh.setShader(skia.GradientShader.MakeRadial(skia.Point(0, -110), 170, [col(GOLD_LT, glow), col(GOLD_LT, 0.0)]))
        c.drawCircle(0, -110, 170, sh)
        mid, dark, pale = P['mid'], P['dark'], P['pale']
        Cut().oval(-128, -46, 128, 14).draw(c, mixhex(mid, dark, 0.55), 4.0)            # the crossed legs
        Cut().oval(-70, -40, -18, -20).oval(18, -40, 70, -20).draw(c, mixhex(mid, pale, 0.25), 3.0)   # the soles
        tor = skia.Path()
        tor.moveTo(-54, -176)
        tor.cubicTo(-62, -150, -44, -110, -38, -84)
        tor.cubicTo(-46, -64, -58, -48, -60, -34)
        tor.lineTo(60, -34)
        tor.cubicTo(58, -48, 46, -64, 38, -84)
        tor.cubicTo(44, -110, 62, -150, 54, -176)
        tor.cubicTo(30, -190, -30, -190, -54, -176)
        tor.close()
        Cut().add(tor).rrect(-11, -204, 11, -178, 4).circle(0, -230, 33).draw(c, mid, 4.0)
        arm = mixhex(mid, dark, 0.25)
        Cut().cap((-52, -168), (-78, -98), 13, 11).cap((-78, -98), (-26, -50), 11, 9).cap((52, -168), (78, -98), 13, 11).cap((78, -98), (26, -50), 11, 9).draw(c, arm, 3.5)
        Cut().oval(-34, -62, 34, -36).draw(c, mid, 3.0)                                 # hands in the lap
        hr = skia.Path()
        hr.moveTo(-33, -232)
        hr.cubicTo(-34, -268, 34, -268, 33, -232)
        hr.cubicTo(20, -250, -20, -250, -33, -232)
        hr.close()
        Cut().add(hr).circle(0, -268, 12).draw(c, dark, 2.5)
        for ex in (-12, 12):
            e = skia.Path()
            e.moveTo(ex - 7, -228)
            e.quadTo(ex, -222, ex + 7, -228)
            c.drawPath(e, paint(BGH, 1, True, 2.4))
        c.drawCircle(0, -126, 22, paint(GOLD, 0.28))
        c.drawCircle(0, -126, 12, paint(GOLD))
        c.restore()
    with_alpha(c, a, fn)


def draw_one(c, t):
    """scene 11: the seven pearls leave the steps and string themselves round one person"""
    i = 10
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = 1 - ramp(t, s1 - 0.6, s1)
    hs = hearts(t)
    fade = ramp(t, s0 + 1.4, s0 + 2.8)                     # the steps and figures go as the pearls lift off
    arch(c, t, a * (1 - fade), thread_u=1.0)
    seated(c, MALA_C[0], MALA_C[1] + 120, 0.95, a * ramp(t, s0 + 2.4, s0 + 3.6), t)
    ring = ramp(t, s0 + 3.2, s0 + 4.6)
    if ring > 0:                                           # the thread comes round again, as a ring
        rp = skia.Path()
        rp.addArc(skia.Rect.MakeLTRB(MALA_C[0] - MALA_R, MALA_C[1] - MALA_R, MALA_C[0] + MALA_R, MALA_C[1] + MALA_R), -90, 359.9 * ring)
        c.drawPath(rp, paint(BGH, a, True, 8))
        c.drawPath(rp, paint(GOLD, a, True, 3.4))
    for k in range(7):
        j = MALA_ORDER.index(k)
        u = ramp(t, s0 + 1.2 + 0.16 * j, s0 + 3.4 + 0.16 * j)
        if u <= 0:
            continue
        tgt = mala_pt(j)
        lift = math.sin(math.pi * u) * -60
        x = lerp(hs[k][0], tgt[0], u)
        y = lerp(hs[k][1], tgt[1], u) + lift
        pearl(c, x, y, k, lerp(10, 17, u), a)
        la = a * ramp(t, s0 + 4.4 + 0.4 * j, s0 + 5.2 + 0.4 * j)
        if la > 0:
            st = STAGES[k]
            ang = math.radians(-90 + j * 360 / 7)
            dx_, dy_ = math.cos(ang), math.sin(ang)
            ax, ay = MALA_C[0] + (MALA_R + 34) * dx_, MALA_C[1] + (MALA_R + 34) * dy_
            al = 'center' if abs(dx_) < 0.2 else ('left' if dx_ > 0 else 'right')
            if dy_ < -0.9:                              # the top one sits above its pearl
                y_name, y_role = ay - 44, ay - 6
            elif dy_ > 0.5:                             # the bottom two hang below theirs
                y_name, y_role = ay + 14, ay + 50
            else:
                y_name, y_role = ay - 8, ay + 28
            name = st['name'].replace('The ', '')
            text(c, name, ax, y_name, font('in500', 26), st['P']['dark'], la, al)
            text(c, ROLE_WORDS[j], ax, y_role, font('fr500i', 36), NAVY, la, al)


LEGEND = [(s['name'].replace('The ', ''), s['P']) for s in STAGES]


def draw_end(c, t):
    """the closing card keeps the whole picture, small, with the seven names in their colours under it"""
    i = 11
    s0 = S[i][0]
    a = ramp(t, s0 + 0.3, s0 + 1.2)
    if a <= 0.003:
        return

    def fn():
        c.save()
        c.translate(540, 640)
        c.scale(0.56, 0.56)
        c.translate(-540, -GROUND)
        arch(c, t, 1.0)
        c.restore()
    with_alpha(c, a, fn)
    f = font('in500', 27)
    dot, gap = 25, 22
    ws = [dot + f.measureText(n) for n, _ in LEGEND]
    x = (W - sum(ws) - gap * (len(ws) - 1)) / 2
    la = a * ramp(t, s0 + 0.7, s0 + 1.5)
    for (n, P), w in zip(LEGEND, ws):
        c.drawCircle(x + 8, 735, 8.5, paint(P['mid'], la))
        text(c, n, x + dot, 744, f, SLATE, la)
        x += w + gap


def scene_text(c, t):
    acc = font('fr500i', 46)
    # 1 the opening: the topic in plain words, and at the bottom what you learn about your chart (his rule, 9 Dec)
    i = 0
    a = sa(t, i)
    if a > 0:
        text(c, 'Know yourself · The seven ages', MX, 300, font('in500', 32), TERRA, a)
        f = font('fr600', 84)
        for k, ln in enumerate(['Seven stages of life,', 'seven parts of you']):
            assert f.measureText(ln) <= TW, ln
            text(c, ln, MX, 440 + k * 100, f, NAVY, a)
        text(c, 'Body and mind, in one picture.', MX, 648, font('fr400i', 50), SLATE, a)
        y0 = GROUND + COVER_UP
        text(c, 'What you will learn', MX, y0 + 88, font('in500', 30), TERRA, a)
        text(c, 'The seven grahas in your chart', MX, y0 + 150, font('fr500i', 52), NAVY, a)
        block(c, ['The Moon, Mars, Mercury, Venus,', 'Jupiter, the Sun and Saturn'], MX, y0 + 212, font('in400', 38), SLATE, a, 50)
    # 2 one life
    i = 1
    yh = head(c, t, i, 'One life, seven stages')
    body(c, t, i, 'Vedic astrology, called Jyotish, gives each graha one stretch of a life, always in the same order.', yh + 100, 0.4)
    text(c, '120 years, the full span it counts.', MX, yh + 292 + slide(t, i, 3.6), acc, TERRA_DK, sa(t, i, 3.6))
    source(c, t, i, 'Brihat Jataka 8.9 · Saravali 41.21')
    # 3 to 9 the seven stages
    for k in range(7):
        i = SOLO0 + k
        if not (S[i][0] <= t < S[i][1]):
            continue
        P = STAGES[k]['P']
        yh = head(c, t, i, HEADS[k])
        s0 = S[i][0]
        fl, fb = font('in500', 42), font('in400', 42)          # a wider label column, so "Today" has room
        lab_c = mixhex(P['dark'], NAVY, 0.15)
        IND = 150
        for r, (lab, ln) in enumerate((('Body', LINES[k][0]), ('Mind', LINES[k][1]))):
            d = 0.4 + 0.9 * r
            y = yh + 100 + 60 * r + slide(t, i, d)
            al = sa(t, i, d, out=s0 + 6.6)
            text(c, lab, MX, y, fl, lab_c, al)
            text(c, ln, MX + IND, y, fb, SLATE, al)
        for r, ln in enumerate(TODAY[k]):              # then the same stage in today's life
            d = 6.8 + 0.5 * r
            y = yh + 100 + 60 * r + slide(t, i, d)
            al = sa(t, i, d)
            if r == 0:
                text(c, 'Today', MX, y, fl, ORANGE_DK, al)
            text(c, ln, MX + IND, y, fb, SLATE, al)
        text(c, ROLES[k], MX, yh + 292 + slide(t, i, 3.2), acc, TERRA_DK, sa(t, i, 3.2))
        source(c, t, i, 'Years: Brihat Jataka 8.9 · Parts of a person: Brihat Jataka 2.1', 1.6)
    # 10 walk it
    i = 9
    yh = head(c, t, i, 'Now walk it')
    body(c, t, i, ['One life, from the first breath', 'to the last step.'], yh + 100, 0.4)
    block(c, ['“All this is strung on me,', 'like pearls on a thread”'], MX, yh + 292 + slide(t, i, 8.2), acc, TERRA_DK, sa(t, i, 8.2), 58)
    source(c, t, i, 'Bhagavad Gita 7.7 · the verse Sutram is named for', 8.6)
    # 11 one person
    i = 10
    yh = head(c, t, i, 'And all seven are you')
    body(c, t, i, 'Varahamihira puts the same seven in one person, the person of Time.', yh + 100, 0.4)
    block(c, ['The absolute is composed', 'of all these parts.'], MX, yh + 292 + slide(t, i, 8.4), acc, TERRA_DK, sa(t, i, 8.4), 58)
    source(c, t, i, 'Brihat Jataka 2.1', 5.0)
    # 12 end
    i = 11
    a = sa(t, i, 0.5)
    if a > 0:
        dy = slide(t, i, 0.5)
        text(c, 'This is all one life.', W / 2, 900 + dy, font('fr500i', 66), NAVY, a, 'center')
    a = sa(t, i, 1.4)
    if a > 0:
        dy = slide(t, i, 1.4)
        text(c, 'Sutram', W / 2, 1196 + dy, font('fr600', 128), NAVY, a, 'center')
        text(c, 'sutram.ca', W / 2, 1276 + dy, font('in500', 46), ORANGE_DK, a, 'center')
        text(c, 'Know yourself · Know your time', W / 2, 1344 + dy, font('in400', 36), SLATE, a, 'center')


SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    c.clear(skia.Color(*BG))
    draw_cover(c, t)
    draw_ruler(c, t)
    draw_solo(c, t)
    draw_walk(c, t)
    draw_one(c, t)
    draw_end(c, t)
    scene_text(c, t)
    return SURF.makeImageSnapshot()


def stills(times, outdir=WORK + '/stills'):
    os.makedirs(outdir, exist_ok=True)
    for t in times:
        img = render(float(t))
        p = f'{outdir}/t{float(t):05.1f}.png'
        img.save(p, skia.kPNG)
        print(p)


def scenes(outdir=WORK + '/scenes', only=None):
    """only: scene numbers (from 1) to render again; the other scene files are kept as they are"""
    if only is None and os.path.isdir(outdir):
        shutil.rmtree(outdir)
    os.makedirs(outdir, exist_ok=True)
    names = []
    for n, (s0, s1) in enumerate(S):
        f0, f1 = round(s0 * FPS), round(s1 * FPS)
        final = f'{outdir}/scene{n + 1:02d}.mp4'
        tmp = f'{outdir}/scene{n + 1:02d}.tmp.mp4'
        if only is not None and (n + 1) not in only:
            assert os.path.isfile(final), final
            names.append(final)
            continue
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
               '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for k in range(f0, f1):
            arr = render(k / FPS).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
            pr.stdin.write(arr.tobytes())
        pr.stdin.close()
        if pr.wait() == 0:
            os.replace(tmp, final)
            names.append(final)
            print('scene', n + 1, f1 - f0, 'frames', flush=True)
        else:
            sys.exit(f'scene {n + 1} failed')
    with open(f'{outdir}/list.txt', 'w') as fh:
        for p in names:
            fh.write(f"file '{p}'\n")


def build(only=None):
    """scenes, then join, drone and mux into posts/<ID>/<ID>-1.mp4, an X copy at 720x1280 and the cover still"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from tanpura import drone
    scenes(only=only)
    out = os.path.join(REPO, 'posts', ID)
    os.makedirs(out, exist_ok=True)
    run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
    run('-f', 'concat', '-safe', '0', '-i', WORK + '/scenes/list.txt', '-c', 'copy', WORK + '/video.tmp.mp4')
    os.replace(WORK + '/video.tmp.mp4', WORK + '/video.mp4')
    drone(TOTAL, WORK + '/drone.wav')
    run('-i', WORK + '/video.mp4', '-i', WORK + '/drone.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
        '-shortest', '-movflags', '+faststart', WORK + '/final.tmp.mp4')
    shutil.move(WORK + '/final.tmp.mp4', f'{out}/{ID}-1.mp4')
    run('-i', f'{out}/{ID}-1.mp4', '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', WORK + '/x.tmp.mp4')
    shutil.move(WORK + '/x.tmp.mp4', f'{out}/{ID}-x.mp4')
    run('-ss', '3.0', '-i', f'{out}/{ID}-1.mp4', '-frames:v', '1', '-q:v', '2', f'{out}/{ID}-1.jpg')
    print('built', out)


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        stills(sys.argv[2:])
    elif sys.argv[1] == 'build':
        build()
    elif sys.argv[1] == 'rebuild':                             # rebuild 1 2 5: render only those scenes again, then join
        build(only=[int(x) for x in sys.argv[2:]])
    else:
        scenes()
