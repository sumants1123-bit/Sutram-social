"""Sutram Reel: "Where is Mars, really?" Western and Vedic zodiacs held up against NASA's own planet data.

Sumant, Mon 7 Dec 2026 10:37 AM, on the first cut (Two Wheels, One Sky): "Graphics of videos are quite mediocre western
one. Reduce the length. U do[n't] need to keep mentioning about checking all planets yourself. Rethink yourself, make
a nice video. Add nasa angle and tell where nasa say a planet is. Thats even more accurate."

So: about 57 seconds, one sky drawn large, and NASA as the judge of where a graha is. The picture is a sky wheel seen
from inside: a band of the real zodiac stars (twelve constellations, checked against the IAU borders with astropy) with
two engraved rings under it, the Vedic signs (fixed to the stars) and the Western signs (fixed to the seasons). The
grahas come from NASA JPL's DE421 ephemeris (Skyfield), which agrees with Sutram's engine to 0.1 arcsecond; the
constellation a graha is in is read with the IAU borders, as JPL Horizons does. Data: tools/reel/sky_wheel.json
(scratchpad wheel_data.py and nasa_check.py).

What NASA JPL's data says (and the two charts):
- Mars, this winter: among the stars of Leo from 1 Nov 2026 to 3 Jul 2027; Vedic Leo; Western Virgo until 21 Feb.
  Closest to Regulus on Sat 20 Feb 2027, 4.0 degrees.
- Jupiter: among the stars of Cancer from Wed 17 Mar to Sun 9 May 2027; Vedic Cancer; Western Leo. (On 24 Jan it is
  among Leo's stars while Vedic says Cancer, so the film does not use that day.)
- The Sun, late March: among the stars of Pisces from 13 Mar to 18 Apr; Vedic Pisces until 14 Apr; Western Aries
  from 20 Mar.
- The two zodiacs matched in 285 AD (Lahiri ayanamsa zero). The Moon takes 2.28 days a sign.
The film says "graha" and glosses it once; it shows no NASA logo and claims nothing for NASA beyond where a graha is.

    python3 tools/reel/where_is_mars.py stills 3 9 ...
    python3 tools/reel/where_is_mars.py build
"""
import datetime as dt, json, math, os, shutil, subprocess, sys
import numpy as np
import skia

W, H, FPS = 1080, 1920, 30
MX, TW = 96, 888
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ID = 'where-is-mars'
FD = os.path.join(REPO, 'assets', 'fonts') + '/'
WORK = f'/tmp/reel/{ID}'
SKY = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sky_wheel.json')))
AY = SKY['ayanamsa']
SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
CON_NAME = {'Capricornus': 'Capricorn', 'Scorpius': 'Scorpius'}

# night palette (the dark twin of the posts), brass and terracotta for the Vedic ring, steel blue for the Western one
BG_T, BG_M, BG_B = '#070B18', '#0D1430', '#16204A'
INK, INK2, MUTE = '#F6EBD2', '#C9C3B6', '#8E93A6'
GOLD, GOLD_LT, BRASS = '#E2B453', '#F6E3B0', '#A9813A'
TERRA, TERRA_LT = '#C9663F', '#F0B58F'
STEEL, STEEL_LT, STEEL_DK = '#7D9CC0', '#C9D8EA', '#22324F'
VED_FILL, WES_FILL = '#2A1C1A', '#141F36'
STAR = '#FFF6E6'
NASA_C = '#EEF3FF'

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
    k = (key, round(size, 2))
    if k not in _fonts:
        f = skia.Font(TF[key], size)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        f.setSubpixel(True)
        _fonts[k] = f
    return _fonts[k]


def col(hexc, a=1.0):
    h = hexc.lstrip('#')
    return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(round(255 * max(0.0, min(1.0, a)))))


def mixhex(h1, h2, u):
    a = [int(h1.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    b = [int(h2.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    return '#' + ''.join(f'{int(round(x + (y - x) * u)):02X}' for x, y in zip(a, b))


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


def fold(x):
    return ((x + 180) % 360) - 180


def text(c, s, x, y, f, hexc, a=1.0, align='left'):
    if a <= 0.003:
        return
    w = f.measureText(s)
    if align == 'center':
        x -= w / 2
    elif align == 'right':
        x -= w
    c.drawString(s, x, y, f, paint(hexc, a))


def caps(c, s, x, y, size, hexc, a=1.0, align='left', track=0.16, key='in500'):
    if a <= 0.003:
        return
    f = font(key, size)
    s = s.upper()
    ws = [f.measureText(ch) for ch in s]
    tot = sum(ws) + track * size * (len(s) - 1)
    if align == 'center':
        x -= tot / 2
    elif align == 'right':
        x -= tot
    p = paint(hexc, a)
    for ch, w in zip(s, ws):
        c.drawString(ch, x, y, f, p)
        x += w + track * size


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
    ls = wrap(s, f, maxw)
    for i, ln in enumerate(ls):
        text(c, ln, x, y + i * lh, f, hexc, a, align)
    return y + (len(ls) - 1) * lh


def glow(c, x, y, r, hexc, a, k=3.2):
    if a <= 0.003:
        return
    sh = skia.GradientShader.MakeRadial((x, y), r * k, [col(hexc, 0.55 * a), col(hexc, 0.16 * a), col(hexc, 0.0)], [0.0, 0.4, 1.0])
    p = skia.Paint(AntiAlias=True)
    p.setShader(sh)
    c.drawCircle(x, y, r * k, p)


# ---------------- timing ----------------
S = [(0, 5.5), (5.5, 15.5), (15.5, 24), (24, 33.5), (33.5, 41.5), (41.5, 50), (50, 57)]
TOTAL = 57.0


def sa(t, i, delay=0.0):
    s0, s1 = S[i]
    if t < s0 or t >= s1:
        return 0.0
    a = ramp(t, s0 + 0.15 + delay, s0 + 0.9 + delay)
    if i < len(S) - 1:
        a *= 1 - ramp(t, s1 - 0.5, s1)
    return a


def slide(t, i, delay=0.0):
    return 22 * (1 - ramp(t, S[i][0] + 0.15 + delay, S[i][0] + 1.0 + delay))


def head(c, t, i, s, y=300, delay=0.0):
    return block(c, s, MX, y + slide(t, i, delay), font('fr500i', 70), INK, sa(t, i, delay), 82)


def body(c, t, i, s, y, delay=0.0):
    return block(c, s, MX, y + slide(t, i, delay), font('in400', 40), INK2, sa(t, i, delay), 56)


def accent(c, t, i, s, y, delay=0.0):
    return block(c, s, MX, y + slide(t, i, delay), font('fr500i', 42), GOLD, sa(t, i, delay), 54)


def source(c, t, i, s, y, delay=2.5):
    size = 24
    while font('in400', size).measureText(s) > TW and size > 18:
        size -= 1
    text(c, s, MX, y + slide(t, i, delay), font('in400', size), MUTE, sa(t, i, delay) * 0.9)


# ---------------- the background ----------------
RNG = np.random.default_rng(5)
FIELD = [(float(RNG.uniform(0, W)), float(RNG.uniform(0, H)), float(RNG.uniform(0.5, 1.9)), float(RNG.uniform(0.15, 0.7)), float(RNG.uniform(0, 6.3)))
         for _ in range(760)]


def background(c, t):
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col(BG_T), col(BG_M), col(BG_B)], [0.0, 0.55, 1.0])
    p = skia.Paint(AntiAlias=True)
    p.setShader(sh)
    c.drawRect(skia.Rect.MakeWH(W, H), p)
    for x, y, r, a, ph in FIELD:
        c.drawCircle(x, y, r, paint(STAR, a * (0.7 + 0.3 * math.sin(t * 1.1 + ph))))


# ---------------- the sky wheel, seen from inside (the arc view) ----------------
CX, CY = 540, 2430
R0, K = 1350.0, 20.0          # radius of the ecliptic line, pixels a degree of latitude
RV0, RV1 = 1090.0, 1140.0     # the Vedic ring
RW0, RW1 = 1028.0, 1078.0     # the Western ring
BAND_IN = 1152.0


def apos(lam, r, view):
    """screen point for sidereal longitude lam at radius r, with view at the top; east (more longitude) to the left"""
    ph = math.radians(90 + (lam - view))
    return CX + r * math.cos(ph), CY - r * math.sin(ph)


def rlat(b):
    return R0 + b * K


def sector(r0, r1, l1, l2, view, gap=0.5):
    a1, a2 = l1 + gap, l2 - gap
    p = skia.Path()
    s1, s2 = -(90 + a1 - view), -(90 + a2 - view)
    p.arcTo(skia.Rect.MakeLTRB(CX - r1, CY - r1, CX + r1, CY + r1), s1, s2 - s1, True)
    p.arcTo(skia.Rect.MakeLTRB(CX - r0, CY - r0, CX + r0, CY + r0), s2, s1 - s2, False)
    p.close()
    return p


def along(c, s, lam, r, view, f, hexc, a, cx=CX, cy=CY, tilt=True):
    """text laid along the circle at lam, never upside down"""
    if a <= 0.003:
        return
    ph = 90 + (lam - view)
    x, y = cx + r * math.cos(math.radians(ph)), cy - r * math.sin(math.radians(ph))
    rot = ((90 - ph) + 180) % 360 - 180 if tilt else 0
    if abs(rot) > 90:
        rot += 180
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    text(c, s, 0, f.getSize() * 0.36, f, hexc, a, 'center')
    c.restore()


def visible(lam, view, span=48):
    return abs(fold(lam - view)) < span


def star_dot(c, x, y, mag, a, t, ph=0.0):
    r = max(1.8, 7.6 - 1.35 * mag)
    tw = 0.85 + 0.15 * math.sin(t * 1.7 + ph)
    if mag < 2.3:
        glow(c, x, y, r, STAR, a * 0.7 * tw, 3.0)
        fl = r * 3.2
        c.drawLine(x - fl, y, x + fl, y, paint(STAR, a * 0.35 * tw, True, 1.2))
        c.drawLine(x, y - fl, x, y + fl, paint(STAR, a * 0.35 * tw, True, 1.2))
    c.drawCircle(x, y, r, paint(STAR, a * tw))


def sky_band(c, view, t, a, focus=None, borders=True):
    """the zodiac stars, their figures, the IAU borders and the constellation names"""
    if a <= 0.003:
        return
    c.save()
    ring = skia.Path()
    ring.addCircle(CX, CY, rlat(17.0))
    ring.addCircle(CX, CY, BAND_IN)
    ring.setFillType(skia.PathFillType.kEvenOdd)
    c.clipPath(ring, doAntiAlias=True)
    # the zodiac's own faint light along the band, and its centre line
    rr = R0 + 2 * K + 260
    sh = skia.GradientShader.MakeRadial((CX, CY), rr, [col('#E9C98A', 0.0), col('#E9C98A', 0.0), col('#E9C98A', 0.075 * a), col('#E9C98A', 0.0)],
                                        [0.0, (R0 - 170) / rr, (R0 + 2 * K) / rr, 1.0])
    gp = skia.Paint(AntiAlias=True)
    gp.setShader(sh)
    c.drawCircle(CX, CY, rr, gp)
    c.drawCircle(CX, CY, R0, paint(GOLD, a * 0.12, True, 2, [3, 9]))
    if borders:
        bp = paint(STEEL_LT, a * 0.22)
        for lon, lat, pair in SKY['borders']:
            if visible(lon, view, 40):
                x, y = apos(lon, rlat(lat), view)
                c.drawCircle(x, y, 1.6, bp)
    st = SKY['stars']
    for con, lines in SKY['figures'].items():
        lam0 = SKY['labels'][con]
        if not visible(lam0, view, 60):
            continue
        fa = 1.0 if focus in (None, con) else 0.45
        for s1, s2 in lines:
            x1, y1 = apos(st[s1][0], rlat(st[s1][1]), view)
            x2, y2 = apos(st[s2][0], rlat(st[s2][1]), view)
            c.drawLine(x1, y1, x2, y2, paint(GOLD, a * (0.72 if focus == con else 0.34) * fa, True, 2.8 if focus == con else 1.7))
    for n, (lon, lat, mag, con) in st.items():
        if not visible(lon, view, 45):
            continue
        fa = 1.0 if focus in (None, con) else 0.5
        x, y = apos(lon, rlat(lat), view)
        if n == 'Beehive':
            for k in range(10):
                ang = k * 2.4
                c.drawCircle(x + 9 * math.cos(ang) * (k % 3 + 1) / 3, y + 8 * math.sin(ang) * (k % 3 + 1) / 3, 1.4, paint(STAR, a * 0.7 * fa))
            continue
        star_dot(c, x, y, mag, a * fa, t, lon)
    c.restore()
    for con, lam in SKY['labels'].items():
        if not visible(lam, view, 24):
            continue
        nm = CON_NAME.get(con, con).upper()
        big = focus == con
        f = font('in500', 30 if big else 22)
        spaced = ' '.join(nm) if big else nm
        along(c, spaced, lam, rlat(15.4), view, f, GOLD_LT, a * (0.95 if big else 0.5))


def rings(c, view, a, west_off, hv=None, hw=None, gv=0.0, gw=0.0):
    """the Vedic signs, fixed to the stars, and the Western signs, fixed to the seasons (west_off back from the stars)"""
    if a <= 0.003:
        return
    for r0, r1, off, fill, edge, ink, hl, g, size in ((RV0, RV1, 0.0, VED_FILL, TERRA, TERRA_LT, hv, gv, 25),
                                                     (RW0, RW1, -west_off, WES_FILL, STEEL, STEEL_LT, hw, gw, 25)):
        for k in range(12):
            lo = 30 * k + off
            if abs(fold(lo + 15 - view)) > 75:
                continue
            on = hl is not None and k == hl
            pth = sector(r0, r1, lo, lo + 30, view)
            c.drawPath(pth, paint(mixhex(fill, edge, 0.85 * g) if on else fill, a * 0.96))
            c.drawPath(pth, paint(edge, a * 0.9, True, 1.8))
            tc = mixhex(ink, '#FFFFFF', g) if on else ink
            along(c, SIGNS[k], lo + 15, (r0 + r1) / 2, view, font('in500', size), tc, a)


def ring_titles(c, a):
    """what the two rings are, under them"""
    if a <= 0.003:
        return
    for k, (fill, edge, name, what) in enumerate(((VED_FILL, TERRA, 'Vedic signs', 'fixed to the stars'), (WES_FILL, STEEL, 'Western signs', 'fixed to the seasons'))):
        y = 1478 + 42 * k
        f1, f2 = font('in500', 26), font('in400', 26)
        w = 30 + f1.measureText(name) + 14 + f2.measureText(what)
        x = 540 - w / 2
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x, y - 19, x + 20, y + 1), 5, 5), paint(fill, a))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x, y - 19, x + 20, y + 1), 5, 5), paint(edge, a, True, 2))
        text(c, name, x + 30, y, f1, TERRA_LT if k == 0 else STEEL_LT, a)
        text(c, what, x + 30 + f1.measureText(name) + 14, y, f2, INK2, a)


def planet(c, kind, x, y, r, a, t):
    """a graha as a lit sphere: Mars red, Jupiter banded cream, the Sun gold, the Moon pale"""
    if a <= 0.003:
        return
    pal = {'mars': ('#FFB08A', '#D65A31', '#6E2412', '#FF7A45'), 'jupiter': ('#FFF8E6', '#E9D3AA', '#8F7550', '#FFE9C4'),
           'sun': ('#FFFBEA', '#FFC94D', '#E07A1F', '#FFB23E'), 'moon': ('#FFFFFF', '#DCD8CE', '#8D887C', '#F2EEE4')}[kind]
    gk = 4.6 if kind == 'sun' else 3.4
    glow(c, x, y, r * (1 + 0.05 * math.sin(t * 2.2)), pal[3], a, gk)
    sh = skia.GradientShader.MakeRadial((x - r * 0.35, y - r * 0.4), r * 1.6, [col(pal[0], a), col(pal[1], a), col(pal[2], a)], [0.0, 0.5, 1.0])
    p = skia.Paint(AntiAlias=True)
    p.setShader(sh)
    c.drawCircle(x, y, r, p)
    if kind == 'jupiter':
        c.save()
        clip = skia.Path()
        clip.addCircle(x, y, r)
        c.clipPath(clip, doAntiAlias=True)
        for k, (dy, w_, hexc) in enumerate(((-0.45, 0.16, '#B98F62'), (-0.12, 0.14, '#C79F70'), (0.2, 0.18, '#A97E55'), (0.52, 0.1, '#C9A57A'))):
            c.drawRect(skia.Rect.MakeLTRB(x - r, y + dy * r, x + r, y + (dy + w_) * r), paint(hexc, a * 0.55))
        c.restore()
    if kind == 'moon':
        for dx, dy, rr in ((-0.3, -0.2, 0.22), (0.25, 0.15, 0.18), (0.05, 0.42, 0.12)):
            c.drawCircle(x + dx * r, y + dy * r, rr * r, paint('#B8B3A6', a * 0.5))


def nasa_tag(c, x, y, con, a, side='up'):
    """'NASA JPL · Leo': where NASA's data puts the graha"""
    if a <= 0.003:
        return
    f1, f2 = font('in500', 22), font('in500', 30)
    w = f1.measureText('NASA JPL') + 0.18 * 22 * 7 + 22 + f2.measureText(con)
    l, r_ = x - w / 2 - 22, x + w / 2 + 22
    top = y - 30
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, top, r_, top + 58), 29, 29), paint('#0A1022', a * 0.92))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, top, r_, top + 58), 29, 29), paint(NASA_C, a * 0.85, True, 2))
    caps(c, 'NASA JPL', l + 22, top + 37, 22, NASA_C, a * 0.8, 'left', 0.18)
    text(c, con, r_ - 22, top + 40, f2, '#FFFFFF', a, 'right')


def drop(c, x0, y0, lam, view, a, t):
    """a dashed line from a graha straight down through both rings"""
    if a <= 0.003:
        return
    x1, y1 = apos(lam, RW0 - 6, view)
    c.drawLine(x0, y0, x1, y1, paint(STAR, a * 0.6, True, 2.2, [8, 8], -t * 16))


def view_at(t):
    """which longitude sits at the top: Leo, then Cancer, then round to Pisces and Aries"""
    keys = [(0.0, 133.0), (S[2][0] + 0.3, 133.0), (S[2][0] + 2.0, 112.0), (S[3][0] + 0.4, 112.0), (S[3][0] + 2.8, 352.0 + 360 - 360), (S[5][0], 352.0)]
    v = keys[0][1]
    for (ta, va_), (tb, vb_) in zip(keys, keys[1:]):
        if t >= ta:
            d = fold(vb_ - va_)
            v = va_ + d * ramp(t, ta, tb)
    return v % 360


def sky_at(name, iso):
    for d, lon, lat in SKY[name]:
        if d == iso:
            return lon, lat
    raise KeyError(iso)


def arc_scene(c, t):
    """scenes 0 to 4"""
    a = 1.0 - ramp(t, S[5][0] - 0.2, S[5][0] + 0.7)
    if a <= 0.003:
        return
    view = view_at(t)
    zoom = lerp(1.0, 0.82, ramp(t, S[5][0] - 0.2, S[5][0] + 0.7))
    c.save()
    c.translate(540, 1180)
    c.scale(zoom, zoom)
    c.translate(-540, -1180)
    # the drift: the Western ring sits 24 degrees back from the stars today; in 285 AD it sat on them
    s0 = S[3][0]
    drift = 1.0
    if s0 <= t < s0 + 3.4:
        drift = 1.0 - ramp(t, s0 + 0.6, s0 + 2.8)        # turning to Pisces, time runs back to 285 AD
    elif s0 + 3.4 <= t < S[4][0]:
        drift = ramp(t, s0 + 3.4, s0 + 7.4)              # then forward again to today
    off = AY * drift
    focus = None
    hv = hw = None
    gv = gw = 0.0
    if S[1][0] <= t < S[2][0] or t < S[1][0]:
        focus = 'Leo'
    elif S[2][0] <= t < S[3][0]:
        focus = 'Cancer'
    elif t >= S[4][0]:
        focus = 'Pisces'
    sky_band(c, view, t, a, focus)
    # Mars, scenes 0 and 1
    ma = a * (va(t, 0.6, S[2][0] + 0.8))
    if ma > 0:
        lon, lat = sky_at('mars', '2027-01-24')
        x, y = apos(lon, rlat(lat), view)
        planet(c, 'mars', x, y, 15, ma, t)
        text(c, 'Mars', x + 26, y - 6, font('in500', 30), STAR, ma * ramp(t, 1.2, 2.0))
        text(c, 'this winter', x + 26, y + 26, font('in400', 24), GOLD_LT, ma * ramp(t, 1.2, 2.0) * 0.85)
        s1 = S[1][0]
        if t >= s1:
            hv, hw = 4, 5                                    # Vedic Leo, Western Virgo
            gv, gw = ramp(t, s1 + 1.4, s1 + 2.0), ramp(t, s1 + 2.2, s1 + 2.8)
            drop(c, x, y + 20, lon, view, ma * ramp(t, s1 + 1.0, s1 + 1.6), t)
            nasa_tag(c, x, y - 64, 'Leo', ma * ramp(t, s1 + 4.2, s1 + 4.9))
            rx, ry = apos(SKY['stars']['Regulus'][0], rlat(SKY['stars']['Regulus'][1]), view)
            ra = ma * ramp(t, s1 + 6.0, s1 + 6.8)
            if ra > 0:
                c.drawCircle(rx, ry, 22 + 2 * math.sin(t * 2), paint(GOLD_LT, ra * 0.8, True, 2))
                text(c, 'Regulus', rx + 30, ry + 8, font('fr500i', 30), GOLD_LT, ra)
                text(c, 'the lion’s heart', rx + 30, ry + 38, font('in400', 22), GOLD_LT, ra * 0.8)
    # Jupiter, scene 2
    s2 = S[2][0]
    ja = a * va(t, s2 + 1.6, S[3][0] + 0.5)
    if ja > 0:
        lon, lat = sky_at('jupiter', '2027-03-25')
        x, y = apos(lon, rlat(lat), view)
        planet(c, 'jupiter', x, y, 17, ja, t)
        text(c, 'Jupiter', x + 28, y - 6, font('in500', 30), STAR, ja)
        text(c, 'from March 17', x + 28, y + 26, font('in400', 24), GOLD_LT, ja * 0.85)
        hv, hw = 3, 4                                        # Vedic Cancer, Western Leo
        gv, gw = ramp(t, s2 + 2.8, s2 + 3.4), ramp(t, s2 + 3.4, s2 + 4.0)
        drop(c, x, y + 22, lon, view, ja * ramp(t, s2 + 2.4, s2 + 3.0), t)
        nasa_tag(c, x, y - 64, 'Cancer', ja * ramp(t, s2 + 2.2, s2 + 2.9))
    # the drift, scene 3: the start of spring against the stars
    s3 = S[3][0]
    da = a * va(t, s3 + 2.8, S[4][0] + 0.4)
    if da > 0:
        # the Western start of Aries: the first day of spring
        xa, ya = apos(-off, RW0 - 4, view)
        xb, yb_ = apos(-off, RV1 + 64, view)
        c.drawLine(xa, ya, xb, yb_, paint(STEEL_LT, da, True, 3, [10, 6]))
        c.drawCircle(xb, yb_, 6, paint(STEEL_LT, da))
        tx, ty = apos(-off, RV1 + 84, view)
        text(c, 'first day of spring', tx, ty, font('in500', 25), STEEL_LT, da, 'center')
        text(c, 'Western Aries starts', tx, ty - 32, font('in400', 22), STEEL_LT, da * 0.8, 'center')
        # the Vedic start of Aries: where the stars of Aries begin
        xa, ya = apos(0, RV0 + 2, view)
        xb, yb_ = apos(0, RV1 + 150, view)
        c.drawLine(xa, ya, xb, yb_, paint(TERRA_LT, da, True, 3))
        c.drawCircle(xb, yb_, 6, paint(TERRA_LT, da))
        tx, ty = apos(0, RV1 + 170, view)
        text(c, 'by the stars', tx, ty, font('in500', 25), TERRA_LT, da, 'center')
        text(c, 'Vedic Aries starts', tx, ty - 32, font('in400', 22), TERRA_LT, da * 0.8, 'center')
        yr = int(round(lerp(285, 2026, drift)))
        lab = 'today' if yr >= 2026 else f'{yr} AD'
        text(c, lab, 540, 1000, font('fr500i', 56), GOLD, da, 'center')
    # the Sun, scene 4
    s4 = S[4][0]
    sa_ = a * va(t, s4 + 0.8, S[5][0] + 0.4)
    if sa_ > 0:
        lon, lat = sky_at('sun', '2027-03-25')
        x, y = apos(lon, rlat(lat), view)
        planet(c, 'sun', x, y, 22, sa_, t)
        text(c, 'Sun', x + 34, y - 6, font('in500', 30), STAR, sa_)
        text(c, 'late March', x + 34, y + 26, font('in400', 24), GOLD_LT, sa_ * 0.85)
        hv, hw = 11, 0                                       # Vedic Pisces, Western Aries
        gv, gw = ramp(t, s4 + 2.4, s4 + 3.0), ramp(t, s4 + 3.0, s4 + 3.6)
        drop(c, x, y + 26, lon, view, sa_ * ramp(t, s4 + 2.0, s4 + 2.6), t)
        nasa_tag(c, x, y - 72, 'Pisces', sa_ * ramp(t, s4 + 1.8, s4 + 2.5))
    rings(c, view, a, off, hv, hw, gv, gw)
    ring_titles(c, a * ramp(t, S[1][0] + 0.6, S[1][0] + 1.4))
    c.restore()


def va(t, t0, t1, fin=0.8, fout=0.6):
    if t < t0 or t >= t1:
        return 0.0
    return ramp(t, t0, t0 + fin) * (1 - ramp(t, t1 - fout, t1))


# ---------------- the whole wheel (scenes 5 and 6) ----------------
FX, FY = 540, 1190
FR_STAR0, FR_STAR1 = 352, 492
FRV0, FRV1 = 290, 338
FRW0, FRW1 = 236, 284


def f_pos(lam, r, rot):
    ph = math.radians(90 + lam - rot)
    return FX + r * math.cos(ph), FY - r * math.sin(ph)


def f_lat(b):
    return (FR_STAR0 + FR_STAR1) / 2 + b * 4.2


def full_wheel(c, t, a, rot, moon_lam=None, scale=1.0):
    if a <= 0.003:
        return
    c.save()
    c.translate(FX, FY)
    c.scale(scale, scale)
    c.translate(-FX, -FY)
    # the sky ring
    c.drawCircle(FX, FY, FR_STAR1 + 14, paint('#0A1124', a * 0.7))
    c.drawCircle(FX, FY, FR_STAR1 + 14, paint(GOLD, a * 0.35, True, 1.5))
    st = SKY['stars']
    for con, lines in SKY['figures'].items():
        for s1, s2 in lines:
            x1, y1 = f_pos(st[s1][0], f_lat(clamp(st[s1][1], -16, 18)), rot)
            x2, y2 = f_pos(st[s2][0], f_lat(clamp(st[s2][1], -16, 18)), rot)
            c.drawLine(x1, y1, x2, y2, paint(GOLD, a * 0.35, True, 1.3))
    for n, (lon, lat, mag, con) in st.items():
        x, y = f_pos(lon, f_lat(clamp(lat, -16, 18)), rot)
        c.drawCircle(x, y, max(1.2, 4.2 - 0.8 * mag), paint(STAR, a * (0.9 if mag < 2.5 else 0.65)))
    for lo_s, ring_r, off, fill, edge, ink in ((0.0, (FRV0, FRV1), 0.0, VED_FILL, TERRA, TERRA_LT), (0.0, (FRW0, FRW1), -AY, WES_FILL, STEEL, STEEL_LT)):
        r0, r1 = ring_r
        hl = None
        if moon_lam is not None:
            hl = int(((moon_lam - off) % 360) // 30)
        for k in range(12):
            lo = 30 * k + off
            pth = skia.Path()
            a1, a2 = lo + 0.6, lo + 29.4
            s1, s2 = -(90 + a1 - rot), -(90 + a2 - rot)
            pth.arcTo(skia.Rect.MakeLTRB(FX - r1, FY - r1, FX + r1, FY + r1), s1, s2 - s1, True)
            pth.arcTo(skia.Rect.MakeLTRB(FX - r0, FY - r0, FX + r0, FY + r0), s2, s1 - s2, False)
            pth.close()
            on = hl == k
            c.drawPath(pth, paint(mixhex(fill, edge, 0.85) if on else fill, a))
            c.drawPath(pth, paint(edge, a * 0.9, True, 1.4))
            along(c, SIGNS[k], lo + 15, (r0 + r1) / 2, rot, font('in500', 17), '#FFFFFF' if on else ink, a, FX, FY)
    c.drawCircle(FX, FY, FRW0 - 8, paint('#0B1226', a))
    c.drawCircle(FX, FY, FRW0 - 8, paint(GOLD, a * 0.3, True, 1.2))
    if moon_lam is not None:
        x, y = f_pos(moon_lam, f_lat(0), rot)
        planet(c, 'moon', x, y, 16, a, t)
        v = SIGNS[int((moon_lam % 360) // 30)]
        w_ = SIGNS[int(((moon_lam + AY) % 360) // 30)]
        caps(c, 'Moon in', FX, FY - 78, 20, MUTE, a, 'center', 0.2)
        text(c, 'Vedic: ' + v, FX, FY - 22, font('in500', 36), TERRA_LT, a, 'center')
        text(c, 'Western: ' + w_, FX, FY + 26, font('in500', 36), STEEL_LT, a, 'center')
        text(c, 'same sign' if v == w_ else 'one sign apart', FX, FY + 82, font('fr500i', 32), GOLD, a, 'center')
    c.restore()


def wheel_scene(c, t):
    s5, s6 = S[5][0], S[6][0]
    a = ramp(t, s5 - 0.1, s5 + 0.8)
    if a <= 0.003:
        return
    scale = lerp(1.0, 0.86, ramp(t, s5 - 0.1, s5 + 0.9))
    rot = 352.0 - 360 + (t - s5) * 2.0
    if t < s6:
        run = clamp((t - (s5 + 1.6)) / 6.6, 0, 1)
        moon = 300.0 + run * 270.0                     # the Moon walks about nine signs: about 20 days in 6.6 seconds
        full_wheel(c, t, a, rot, moon, scale)
    else:
        e = 1 - ramp(t, s6 - 0.2, s6 + 0.6)
        if e > 0:
            full_wheel(c, t, a * e, rot, 300.0 + 270.0, scale)
        b = ramp(t, s6, s6 + 0.8)
        c.save()
        c.translate(540, 560)
        c.scale(0.6, 0.6)
        c.translate(-FX, -FY)
        full_wheel(c, t, b, rot)
        c.restore()


# ---------------- words ----------------
def scene_text(c, t):
    i = 0
    caps(c, 'Western and Vedic astrology', MX, 268 + slide(t, i, 0.0), 28, TERRA_LT, sa(t, i, 0.0), 'left', 0.12)
    a = sa(t, i, 0.25)
    for k, ln in enumerate(['Where is Mars,', 'really?']):
        text(c, ln, MX, 386 + k * 104 + slide(t, i, 0.25), font('fr600', 100), INK, a)
    block(c, 'Two zodiacs, two answers. NASA’s data shows which one matches the sky.', MX, 640 + slide(t, i, 0.6), font('fr400i', 46), INK2, sa(t, i, 0.6), 58)
    i = 1
    yh = head(c, t, i, 'This winter the Western chart says Virgo. The Vedic chart says Leo.')
    yb = body(c, t, i, 'NASA’s Jet Propulsion Laboratory maps where Mars is, night by night. Its data puts Mars among the stars of Leo, by Regulus.', yh + 92, 0.5)
    source(c, t, i, 'Positions: NASA JPL (DE421). Star borders: IAU, as sky apps draw them.', yb + 52)
    i = 2
    yh = head(c, t, i, 'Jupiter, this spring.')
    yb = body(c, t, i, 'From March 17, NASA’s data has it among the stars of Cancer. The Vedic chart says Cancer. The Western chart still says Leo.', yh + 92, 0.5)
    source(c, t, i, 'Positions: NASA JPL (DE421). Star borders: IAU, as sky apps draw them.', yb + 52)
    i = 3
    yh = head(c, t, i, 'Why do they differ?')
    yb = body(c, t, i, 'The Western zodiac starts on the first day of spring, around March 20, every year. The Vedic zodiac starts at the stars.', yh + 92, 0.5)
    accent(c, t, i, 'They matched about 1,700 years ago. Since then the seasons have slipped back almost one sign.', yb + 70, 3.6)
    i = 4
    yh = head(c, t, i, 'Even the Sun.')
    yb = body(c, t, i, 'In late March the Western chart puts the Sun in Aries. NASA’s data puts it among the stars of Pisces, like the Vedic chart, until mid-April.', yh + 92, 0.5)
    source(c, t, i, 'Positions: NASA JPL (DE421). Star borders: IAU, as sky apps draw them.', yb + 52)
    i = 5
    yh = head(c, t, i, 'Never more than one sign apart.')
    body(c, t, i, 'Every graha (planet) is in the same sign in both, or one sign ahead in the Western chart.', yh + 92, 0.5)
    i = 6
    a = sa(t, i, 0.4)
    if a > 0:
        dy = slide(t, i, 0.4)
        f = font('fr500i', 60)
        text(c, 'One is a calendar.', W / 2, 1000 + dy, f, INK, a, 'center')
        text(c, 'The other is the night sky.', W / 2, 1076 + dy, f, INK, a, 'center')
    a = sa(t, i, 1.3)
    if a > 0:
        dy = slide(t, i, 1.3)
        text(c, 'Sutram', W / 2, 1268 + dy, font('fr600', 110), INK, a, 'center')
        text(c, 'asksutram.com', W / 2, 1342 + dy, font('in500', 42), TERRA_LT, a, 'center')
        text(c, 'Know yourself · Know your time', W / 2, 1404 + dy, font('in400', 32), INK2, a, 'center')


SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    background(c, t)
    arc_scene(c, t)
    wheel_scene(c, t)
    scene_text(c, t)
    return SURF.makeImageSnapshot()


def stills(times, outdir=WORK + '/stills'):
    os.makedirs(outdir, exist_ok=True)
    for t in times:
        img = render(float(t))
        p = f'{outdir}/t{float(t):05.1f}.png'
        img.save(p, skia.kPNG)
        print(p)


def scenes(outdir=WORK + '/scenes'):
    if os.path.isdir(outdir):
        shutil.rmtree(outdir)
    os.makedirs(outdir, exist_ok=True)
    names = []
    for n, (s0, s1) in enumerate(S):
        f0, f1 = round(s0 * FPS), round(s1 * FPS)
        final = f'{outdir}/scene{n + 1:02d}.mp4'
        tmp = f'{outdir}/scene{n + 1:02d}.tmp.mp4'
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
               '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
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


def build():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from tanpura import drone
    scenes()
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
    else:
        scenes()
