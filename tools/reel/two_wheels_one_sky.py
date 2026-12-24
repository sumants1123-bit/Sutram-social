"""Sutram Reel: "Two wheels, one sky". Western and Vedic astrology told apart in plain words, no degrees.

Asked by Sumant, Mon 7 Dec 2026 9:48 AM: "make a nice high quality video like samkhya chariot wheel explaining difference
between western and eastern. Without going into any technical jargons, degress etc. just mention that eastern follows
real sky - meaning u can see jupiter in cancer with naked eyes. With western its like seasons new year always falls on
31. Spring always start from april etc. with planets, they always are 1 sign ahead or behind as compared to vedic never
more." He sent the script to use with it ("Two Wheels, One Sky", about 90 seconds).

Checked before drawing (scratchpad sky_check*.py, sky_data.py; data in tools/reel/two_wheels_sky.json): positions from
Sutram's engine (Swiss Ephemeris, Lahiri), the star a graha sits among from the IAU borders that sky apps use (astropy).
- On Jan 24 Jupiter enters the Vedic sign Cancer but sits among the stars of Leo (the Western chart says Leo too). It
  sits among Cancer's stars from Wed 17 Mar to Mon 10 May 2027 while the Western chart says Leo. Told to Sumant; he
  picked (9:51 AM) "Mars now, Jupiter in spring".
- Mars: Western Virgo, Vedic Leo, among the stars of Leo from Nov 2026 to 21 Feb 2027 (Western Leo from 21 Feb).
  Closest to Regulus on Sat 20 Feb 2027, 4.0 degrees, straight above it (same longitude).
- Regulus, the lion's heart: Western Virgo since 2012, Vedic Leo (about 6 degrees), among Leo's stars.
- The Sun in late March: Western Aries, Vedic Pisces, among the stars of Pisces; Vedic Aries from Wed 14 Apr 5:58 AM.
  Nobody sees the stars behind the Sun, so the script's "just your eyes" line went to the grahas.
- The two zodiacs agreed in 285 AD (Lahiri ayanamsa zero): about 1,700 years ago, not 2,000.
- The Moon: 27.32 days / 12 = 2.28 days a sign, "about every two and a quarter days".
- "New Year is always December 31" became New Year's Eve. "Planet" became graha, glossed once.

The look is the Samkhya and chariot Reels' (tools/reel/samkhya_map_of_reality.py, chariot_inner_world.py): cream, flat
shapes, large words at the top held long, one idea a scene, tanpura drone. Two wheels: the Western one slate blue,
nailed to the seasons; the Vedic one terracotta and gold with the night sky inside, turning with the stars. The proof
scenes are night-sky cards drawn from the real positions, with two strips under each: what the Vedic and the Western
chart call that stretch of sky.

    python3 tools/reel/two_wheels_one_sky.py stills 3 12 33 ...   look at every still at full size first
    python3 tools/reel/two_wheels_one_sky.py build                scenes, concat, drone, mux into posts/<ID>/
"""
import datetime as dt, json, math, os, shutil, subprocess, sys
import numpy as np
import skia

W, H, FPS = 1080, 1920, 30
MX, TW = 96, 888

BG = (246, 240, 228)
BGH = '#F6F0E4'
NAVY, SLATE, WARM = '#1E2A44', '#4E586C', '#756E61'
TERRA, TERRA_DK, ORANGE_DK = '#C2603E', '#8E3F22', '#C8552A'
GOLD, GOLD_LT, BRASS = '#D9A441', '#F6E3B0', '#A9813A'
WEST = dict(pale='#E2EAF1', mid='#6F8FB0', dark='#3F5878')     # the season wheel (the mind blue of the Samkhya Reel)
VEDA = dict(pale='#FBE6D5', mid='#C2603E', dark='#8E3F22')      # the sky wheel (terracotta, gold inside)
NIGHT_T, NIGHT_B = '#141C33', '#243158'
STAR = '#FFF6E2'
MARS_C, JUP_C, SUN_C = '#EE6A3C', '#F6EBD2', '#F4B83E'

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ID = 'two-wheels-one-sky'
FD = os.path.join(REPO, 'assets', 'fonts') + '/'
WORK = f'/tmp/reel/{ID}'
SKY = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'two_wheels_sky.json')))
AY = SKY['ayanamsa']
SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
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


def caps(c, s, x, y, size, hexc, a=1.0, align='left', track=0.16, key='in500'):
    """small capitals with letter spacing, as the Reels' kickers and labels"""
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
    """wrapped text, first baseline at y; returns the baseline of the last line"""
    ls = wrap(s, f, maxw)
    for i, ln in enumerate(ls):
        text(c, ln, x, y + i * lh, f, hexc, a, align)
    return y + (len(ls) - 1) * lh


# ---------------- scene timing: one idea a scene, words held long ----------------
S = [(0, 6.5), (6.5, 17.5), (17.5, 28), (28, 39), (39, 49), (49, 59), (59, 68), (68, 78.5), (78.5, 88), (88, 98), (98, 106)]
TOTAL = 106.0


def sa(t, i, delay=0.0):
    s0, s1 = S[i]
    if t < s0 or t >= s1:
        return 0.0
    a = ramp(t, s0 + 0.15 + delay, s0 + 1.0 + delay)
    if i < len(S) - 1:
        a *= 1 - ramp(t, s1 - 0.6, s1)
    return a


def slide(t, i, delay=0.0):
    s0, _ = S[i]
    return 24 * (1 - ramp(t, s0 + 0.15 + delay, s0 + 1.1 + delay))


def head(c, t, i, s, y=330, delay=0.0):
    return block(c, s, MX, y + slide(t, i, delay), font('fr500i', 76), NAVY, sa(t, i, delay), 88)


def body(c, t, i, s, y, delay=0.0, hexc=SLATE):
    return block(c, s, MX, y + slide(t, i, delay), font('in400', 44), hexc, sa(t, i, delay), 60)


def accent(c, t, i, s, y, delay=0.0):
    return block(c, s, MX, y + slide(t, i, delay), font('fr500i', 46), TERRA_DK, sa(t, i, delay), 58)


def source(c, t, i, s, delay=2.0):
    size = 28
    while font('in400', size).measureText(s) > TW and size > 20:
        size -= 1
    text(c, s, MX, 1508, font('in400', size), WARM, sa(t, i, delay) * 0.95)


def va(t, t0, t1, fin=0.9, fout=0.6):
    """alpha of a visual shown from t0 to t1"""
    if t < t0 or t >= t1:
        return 0.0
    return ramp(t, t0, t0 + fin) * (1 - ramp(t, t1 - fout, t1))


# ---------------- the two wheels ----------------
def wpos(cx, cy, r, lam):
    """a point on a wheel: longitude 0 at the top, growing counter-clockwise, as on a chart"""
    th = math.radians(90 + lam)
    return cx + r * math.cos(th), cy - r * math.sin(th)


def sparkle(c, x, y, r, hexc, a):
    if a <= 0.003:
        return
    p = skia.Path()
    k = 0.28
    p.moveTo(x, y - r)
    p.quadTo(x + r * k, y - r * k, x + r, y)
    p.quadTo(x + r * k, y + r * k, x, y + r)
    p.quadTo(x - r * k, y + r * k, x - r, y)
    p.quadTo(x - r * k, y - r * k, x, y - r)
    p.close()
    c.drawPath(p, paint(hexc, a))


def flag(c, cx, cy, R, lam, hexc, a):
    """a small marker at the start of the year (Aries) on the rim"""
    if a <= 0.003:
        return
    x0, y0 = wpos(cx, cy, R + 10, lam)
    x1, y1 = wpos(cx, cy, R + 40, lam)
    x2, y2 = wpos(cx, cy, R + 30, lam - 9)
    p = skia.Path()
    p.moveTo(x0, y0)
    p.lineTo(x1, y1)
    p.lineTo(x2, y2)
    p.close()
    c.drawPath(p, paint(hexc, a))


SEASONS = [(0, 'Spring', 'March'), (90, 'Summer', 'June'), (180, 'Autumn', 'September'), (270, 'Winter', 'December')]


def season_wheel(c, cx, cy, R, a, t, nail=1.0, labels=1.0, mark=0.0, wobble=0.0):
    """the Western wheel: slate blue, cream inside, twelve spokes, nailed at the hub to the seasons"""
    if a <= 0.003:
        return
    rot = wobble
    c.drawCircle(cx, cy, R + 6, paint(BGH, a))
    c.drawCircle(cx, cy, R, paint('#FBF8F1', a))
    for k in range(12):
        x0, y0 = wpos(cx, cy, R * 0.16, k * 30 + rot)
        x1, y1 = wpos(cx, cy, R * 0.86, k * 30 + rot)
        c.drawLine(x0, y0, x1, y1, paint(WEST['mid'], a, True, max(3.0, R * 0.026)))
    c.drawCircle(cx, cy, R - R * 0.045, paint(WEST['dark'], a, True, R * 0.09))
    c.drawCircle(cx, cy, R * 0.86, paint(WEST['mid'], a * 0.8, True, 2.5))
    c.drawCircle(cx, cy, R * 0.15, paint(BGH, a))
    c.drawCircle(cx, cy, R * 0.125, paint(WEST['mid'], a))
    # the nail: driven in, its head dark iron with a glint
    if nail > 0.003:
        drop = (1 - nail) * 140
        bounce = 6 * math.sin(nail * math.pi) * (1 - nail)
        ny = cy - drop - bounce
        sh = R * 0.075
        c.drawCircle(cx + 3, cy + 4, sh, paint('#000000', a * 0.12 * nail))
        c.drawCircle(cx, ny, sh, paint('#2B2F3A', a * clamp(nail * 1.6)))
        c.drawCircle(cx - sh * 0.3, ny - sh * 0.3, sh * 0.32, paint('#9AA3B5', a * clamp(nail * 1.6)))
    for lam, s, m in SEASONS:
        la = a * labels
        if la <= 0.003:
            continue
        x, y = wpos(cx, cy, R + 58 + (14 if lam in (90, 270) else 0), lam)
        f1, f2 = font('fr500i', max(26, R * 0.15)), font('in400', max(20, R * 0.095))
        al = 'center' if lam in (0, 180) else ('right' if lam == 90 else 'left')
        dy = -14 if lam == 0 else (30 if lam == 180 else 0)
        text(c, s, x, y + dy, f1, WEST['dark'], la, al)
        text(c, m, x, y + dy + f2.getSize() + 8, f2, WARM, la, al)
    flag(c, cx, cy, R, 0, WEST['dark'], a * mark)


RNG = np.random.default_rng(27)
WHEEL_STARS = [(float(RNG.uniform(0, 360)), float(RNG.uniform(0.22, 0.8)), float(RNG.uniform(0.5, 1.0)), float(RNG.uniform(0, 6.3))) for _ in range(46)]


def sky_wheel(c, cx, cy, R, a, rot, t, mark=0.0):
    """the Vedic wheel: terracotta rim, gold spokes, the night sky inside, turning with its stars"""
    if a <= 0.003:
        return
    c.drawCircle(cx, cy, R + 6, paint(BGH, a))
    sh = skia.GradientShader.MakeRadial((cx, cy - R * 0.2), R * 1.2, [col(NIGHT_B, a), col(NIGHT_T, a)], [0.0, 1.0])
    p = skia.Paint(AntiAlias=True)
    p.setShader(sh)
    c.drawCircle(cx, cy, R, p)
    for lam, rr, br, ph in WHEEL_STARS:
        x, y = wpos(cx, cy, R * rr, lam + rot)
        tw = 0.65 + 0.35 * math.sin(t * 1.7 + ph)
        if br > 0.85:
            sparkle(c, x, y, R * 0.035, GOLD_LT, a * tw)
        else:
            c.drawCircle(x, y, max(1.4, R * 0.008 * (1 + br)), paint(STAR, a * 0.75 * tw))
    for k in range(12):
        x0, y0 = wpos(cx, cy, R * 0.16, k * 30 + rot)
        x1, y1 = wpos(cx, cy, R * 0.86, k * 30 + rot)
        c.drawLine(x0, y0, x1, y1, paint(GOLD, a * 0.9, True, max(3.0, R * 0.024)))
    c.drawCircle(cx, cy, R - R * 0.045, paint(VEDA['mid'], a, True, R * 0.09))
    c.drawCircle(cx, cy, R * 0.86, paint(GOLD, a * 0.7, True, 2.5))
    c.drawCircle(cx, cy, R * 0.15, paint(BGH, a))
    c.drawCircle(cx, cy, R * 0.125, paint(GOLD, a))
    c.drawCircle(cx, cy, R * 0.06, paint(VEDA['dark'], a))
    flag(c, cx, cy, R, rot, VEDA['dark'], a * mark)


# ---------------- the night-sky cards ----------------
CL, CT, CW, CH = 72, 832, 936, 420
CR_, CB = CL + CW, CT + CH
CCX, CCY = CL + CW / 2, CT + CH / 2
SC = 15.0                                         # pixels a degree
CARDS = {
    'mars': dict(l0=155.0, b0=5.0, figs=['Leo', 'Cancer', 'Virgo'], borders={'Cancer|Leo', 'Leo|Virgo'},
                 labels=[('Leo', 165.0, -3.0), ('Virgo', 181.5, -5.0), ('Cancer', 130.5, -6.0)]),
    'jupiter': dict(l0=130.0, b0=3.0, figs=['Leo', 'Cancer', 'Gemini'], borders={'Cancer|Leo', 'Cancer|Gemini'},
                    labels=[('Cancer', 128.5, 6.6), ('Leo', 150.5, -6.0), ('Gemini', 106.5, 5.0)]),
    'sun': dict(l0=10.0, b0=3.0, figs=['Pisces', 'Aries'], borders={'Aquarius|Pisces', 'Aries|Pisces'},
                labels=[('Pisces', 12.0, 8.6), ('Aries', 33.5, 13.4), ('Aquarius', -14.0, -6.0)]),
}
RNG2 = np.random.default_rng(11)
BGSTARS = [(float(RNG2.uniform(CL, CR_)), float(RNG2.uniform(CT, CB)), float(RNG2.uniform(0.5, 1.5)), float(RNG2.uniform(0.15, 0.5)), float(RNG2.uniform(0, 6.3)))
           for _ in range(230)]


def cxy(key, lon, lat):
    cd = CARDS[key]
    return CCX - fold(lon - cd['l0']) * SC, CCY - (lat - cd['b0']) * SC


def lon_x(key, lon):
    return CCX - fold(lon - CARDS[key]['l0']) * SC


def track_at(name, day):
    """a graha's (lon, lat) on a date, from the engine's daily table, between days by straight line"""
    tab = SKY[name]
    d0 = dt.date.fromisoformat(tab[0][0])
    x = (day - d0).days if isinstance(day, dt.date) else day
    i = int(clamp(math.floor(x), 0, len(tab) - 2))
    u = clamp(x - i, 0, 1)
    l0, b0 = tab[i][1], tab[i][2]
    l1, b1 = tab[i + 1][1], tab[i + 1][2]
    return l0 + fold(l1 - l0) * u, lerp(b0, b1, u)


def day_index(name, iso):
    return (dt.date.fromisoformat(iso) - dt.date.fromisoformat(SKY[name][0][0])).days


def glow(c, x, y, r, hexc, a, k=3.2):
    if a <= 0.003:
        return
    sh = skia.GradientShader.MakeRadial((x, y), r * k, [col(hexc, 0.55 * a), col(hexc, 0.16 * a), col(hexc, 0.0)], [0.0, 0.4, 1.0])
    p = skia.Paint(AntiAlias=True)
    p.setShader(sh)
    c.drawCircle(x, y, r * k, p)


def card(c, key, a, t):
    """the night sky over one stretch of the zodiac: stars, figures, the borders sky apps draw, names"""
    if a <= 0.003:
        return
    cd = CARDS[key]
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(CL, CT, CR_, CB), 28, 28)
    c.save()
    c.clipRRect(rr, doAntiAlias=True)
    sh = skia.GradientShader.MakeLinear([(0, CT), (0, CB)], [col(NIGHT_T, a), col(NIGHT_B, a)])
    p = skia.Paint(AntiAlias=True)
    p.setShader(sh)
    c.drawRect(skia.Rect.MakeLTRB(CL, CT, CR_, CB), p)
    for x, y, r, al, ph in BGSTARS:
        c.drawCircle(x, y, r, paint(STAR, a * al * (0.75 + 0.25 * math.sin(t * 1.3 + ph))))
    # the borders between the star groups, as sky apps draw them
    bp = paint(STAR, a * 0.30)
    for lon, lat, pair in SKY['cards'][key]['border']:
        if pair in cd['borders']:
            x, y = cxy(key, lon, lat)
            if CL < x < CR_ and CT < y < CB:
                c.drawCircle(x, y, 1.5, bp)
    st = SKY['stars']
    for fg in cd['figs']:
        for s1, s2 in SKY['figures'][fg]:
            x1, y1 = cxy(key, st[s1][0], st[s1][1])
            x2, y2 = cxy(key, st[s2][0], st[s2][1])
            c.drawLine(x1, y1, x2, y2, paint(GOLD, a * 0.42, True, 2.2))
    for n, (lon, lat, mag, con) in st.items():
        if con not in cd['figs']:
            continue
        x, y = cxy(key, lon, lat)
        if n == 'Beehive':
            for k in range(9):
                ang = k * 2.4
                c.drawCircle(x + 7 * math.cos(ang) * (k % 3 + 1) / 3, y + 6 * math.sin(ang) * (k % 3 + 1) / 3, 1.3, paint(STAR, a * 0.7))
            continue
        r = max(1.8, 6.6 - 1.15 * mag)
        if mag < 2.2:
            glow(c, x, y, r, STAR, a * 0.8, 2.6)
        c.drawCircle(x, y, r, paint(STAR, a))
    for nm, lon, lat in cd['labels']:
        x, y = cxy(key, lon, lat)
        caps(c, nm, x, y, 22, GOLD_LT, a * 0.85, 'center', 0.22)
    c.restore()
    c.drawRRect(rr, paint(mixhex(NIGHT_B, GOLD, 0.3), a * 0.6, True, 2))


def graha(c, key, x, y, hexc, r, a, t, name=None, sub=None, side='right'):
    if a <= 0.003:
        return
    pulse = 1 + 0.06 * math.sin(t * 2.4)
    glow(c, x, y, r * pulse, hexc, a, 3.4)
    c.drawCircle(x, y, r, paint(hexc, a))
    c.drawCircle(x - r * 0.3, y - r * 0.3, r * 0.35, paint('#FFFFFF', a * 0.35))
    if name:
        f1, f2 = font('in500', 28), font('in400', 23)
        dx = r + 16 if side == 'right' else -(r + 16)
        al = 'left' if side == 'right' else 'right'
        text(c, name, x + dx, y - 4, f1, STAR, a, al)
        if sub:
            text(c, sub, x + dx, y + 24, f2, GOLD_LT, a * 0.85, al)


def drop(c, x, y0, a, t, hexc=STAR):
    """the dashed line from a graha down through both strips"""
    if a <= 0.003:
        return
    c.drawLine(x, y0, x, CB, paint(hexc, a * 0.55, True, 2, [7, 7], -t * 14))
    c.drawLine(x, CB, x, SW1 + 4, paint(NAVY, a * 0.55, True, 2, [7, 7], -t * 14))


SV0, SV1 = CB + 62, CB + 108          # the Vedic strip
SW0, SW1 = CB + 158, CB + 204         # the Western strip


def strips(c, key, a, hv=None, hw=None, gv=0.0, gw=0.0, notes=None):
    """what each chart calls this stretch of sky: the Vedic signs (terracotta) and the Western ones (slate blue)"""
    if a <= 0.003:
        return
    caps(c, 'Vedic chart', CR_ - 4, SV0 - 16, 22, VEDA['dark'], a, 'right', 0.2)
    caps(c, 'Western chart', CR_ - 4, SW0 - 16, 22, WEST['dark'], a, 'right', 0.2)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(CL, SV0 - 2, CR_, SW1 + 2))
    for off, y0, y1, pal, hl, g in ((AY, SV0, SV1, VEDA, hv, gv), (0.0, SW0, SW1, WEST, hw, gw)):
        l0 = CARDS[key]['l0']
        for k in range(-2, 15):
            lo = 30 * k + off
            xr, xl = lon_x(key, lo), lon_x(key, lo + 30)
            if xl > CR_ or xr < CL:
                continue
            if abs(fold(lo + 15 - l0)) > 75:
                continue
            on = hl is not None and SIGNS[k % 12] == hl
            fill = mixhex(pal['pale'], pal['mid'], 0.85 * g) if on else pal['pale']
            rrx = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(xl + 2.5, y0, xr - 2.5, y1), 12, 12)
            c.drawRRect(rrx, paint(fill, a))
            c.drawRRect(rrx, paint(pal['mid'], a * 0.7, True, 1.6))
            vl, vr = max(xl, CL), min(xr, CR_)
            f = font('in500', 26)
            nm = SIGNS[k % 12]
            if vr - vl > f.measureText(nm) + 24:
                tc = mixhex(pal['dark'], '#FFFFFF', g) if on else pal['dark']
                text(c, nm, (vl + vr) / 2, y0 + 32, f, tc, a, 'center')
    c.restore()
    for nt in notes or []:
        x, y, s, hexc, al = nt
        text(c, s, x, y, font('fr500i', 30), hexc, a * al, 'center')


# ---------------- the rule: two rings, one sign apart at most ----------------
RCX, RCY = 540, 1190
R_W1, R_W0 = 318, 258        # Western ring, outside
R_V1, R_V0 = 250, 188        # Vedic ring, inside


def sector(cx, cy, r0, r1, l1, l2, gap=0.7):
    a1, a2 = l1 + gap, l2 - gap
    p = skia.Path()
    p.arcTo(skia.Rect.MakeLTRB(cx - r1, cy - r1, cx + r1, cy + r1), -(90 + a1), -(a2 - a1), True)
    p.arcTo(skia.Rect.MakeLTRB(cx - r0, cy - r0, cx + r0, cy + r0), -(90 + a2), (a2 - a1), False)
    p.close()
    return p


def arc_label(c, cx, cy, r, lam, s, f, hexc, a):
    """a sign's name laid along its ring, turned so it never reads upside down"""
    th = 90 + lam
    x, y = cx + r * math.cos(math.radians(th)), cy - r * math.sin(math.radians(th))
    rot = ((90 - th) + 180) % 360 - 180
    if abs(rot) > 90:
        rot += 180
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    text(c, s, 0, f.getSize() * 0.36, f, hexc, a, 'center')
    c.restore()


def ring(c, cx, cy, r0, r1, off, pal, a, hl=None, g=0.0, size=22, names=True):
    if a <= 0.003:
        return
    for k in range(12):
        lo = 30 * k + off
        on = hl is not None and k == hl
        fill = mixhex(pal['pale'], pal['mid'], 0.9 * g) if on else pal['pale']
        pth = sector(cx, cy, r0, r1, lo, lo + 30)
        c.drawPath(pth, paint(fill, a))
        c.drawPath(pth, paint(pal['mid'], a * 0.75, True, 1.6))
    if names:
        ring_names(c, cx, cy, r0, r1, off, pal, a, hl, g, size)


def ring_names(c, cx, cy, r0, r1, off, pal, a, hl=None, g=0.0, size=22):
    for k in range(12):
        on = hl is not None and k == hl
        tc = mixhex(pal['dark'], '#FFFFFF', g) if on else pal['dark']
        arc_label(c, cx, cy, (r0 + r1) / 2, 30 * k + off + 15, SIGNS[k], font('in500', size), tc, a)


# ---------------- scene visuals ----------------
def visuals(c, t):
    # 0 cover: one wheel turning slowly under the stars
    a = va(t, 0.2, S[0][1])
    if a > 0:
        for k in range(16):
            ang = k * 2.39996
            rr = 300 + 70 * ((k * 37) % 5) / 5
            x, y = 540 + rr * math.cos(ang), 1250 + rr * 0.9 * math.sin(ang)
            sparkle(c, x, y, 9 + (k % 3) * 4, GOLD, a * (0.35 + 0.3 * math.sin(t * 1.5 + k)))
        sky_wheel(c, 540, 1250, 240, a, t * 6.0, t)
    # 1 the Western wheel, nailed to the seasons
    s0, s1 = S[1]
    a = va(t, s0 + 0.2, s1)
    if a > 0:
        nail = ramp(t, s0 + 2.2, s0 + 2.9)
        wob = 4 * math.sin((t - s0) * 5) * (1 - ramp(t, s0 + 1.0, s0 + 2.4)) if t < s0 + 2.9 else 0.0
        season_wheel(c, 540, 1205, 200, a, t, nail=nail, labels=ramp(t, s0 + 3.2, s0 + 4.2), wobble=wob)
    # 2 the Vedic wheel joins; they agreed once, then the stars drifted
    s0, s1 = S[2]
    a = va(t, s0 + 0.2, s1)
    if a > 0:
        turn = ramp(t, s0 + 5.0, s0 + 8.6)
        season_wheel(c, 292, 1150, 168, a, t, nail=1.0, labels=0.0, mark=ramp(t, s0 + 1.4, s0 + 2.2))
        sky_wheel(c, 788, 1150, 168, a, AY * turn, t, mark=ramp(t, s0 + 1.4, s0 + 2.2))
        la = ramp(t, s0 + 2.2, s0 + 3.0) * (1 - ramp(t, s0 + 4.8, s0 + 5.6))
        if la > 0:
            y = 1150 - 168 - 40
            c.drawLine(292 + 12, y, 788 - 12, y, paint(GOLD, a * la, True, 3, [10, 9], -t * 20))
        caps(c, 'Western', 292, 1406, 24, WEST['dark'], a, 'center', 0.2)
        caps(c, 'Vedic', 788, 1406, 24, VEDA['dark'], a, 'center', 0.2)
        yr = int(round(lerp(285, 2026, turn)))
        lab = '285 AD' if turn < 0.02 else ('today' if turn > 0.98 else f'{yr} AD')
        text(c, lab, 540, 1460, font('fr500i', 40), TERRA_DK, a * ramp(t, s0 + 2.2, s0 + 3.0), 'center')
    # 3 and 4: Mars in the stars of Leo, then by Regulus
    s0, s1 = S[3][0], S[4][1]
    a = va(t, s0 + 0.2, s1)
    if a > 0:
        card(c, 'mars', a, t)
        i24 = day_index('mars', '2027-01-24')
        i20 = day_index('mars', '2027-02-20')
        mv = ramp(t, S[4][0] + 0.8, S[4][0] + 4.8)
        x_ = lerp(i24, i20, mv)
        # the path Mars has walked, faint
        if mv > 0.01:
            pth = skia.Path()
            for k in range(0, 41):
                lon, lat = track_at('mars', lerp(i24, x_, k / 40))
                px, py = cxy('mars', lon, lat)
                (pth.moveTo if k == 0 else pth.lineTo)(px, py)
            c.drawPath(pth, paint(MARS_C, a * 0.45, True, 2.4, [3, 7]))
        lon, lat = track_at('mars', x_)
        mx, my = cxy('mars', lon, lat)
        day = dt.date(2027, 1, 24) + dt.timedelta(days=int(round(x_ - i24)))
        ga = ramp(t, s0 + 1.6, s0 + 2.4)
        graha(c, 'mars', mx, my, MARS_C, 11, a * ga, t, 'Mars', day.strftime('%b %-d'), 'right')
        dv = ramp(t, s0 + 3.0, s0 + 3.8)
        drop(c, mx, my + 16, a * dv, t)
        rg = ramp(t, S[4][0] + 5.0, S[4][0] + 5.8)
        rx, ry = cxy('mars', SKY['stars']['Regulus'][0], SKY['stars']['Regulus'][1])
        if rg > 0:
            c.drawCircle(rx, ry, 20 + 3 * math.sin(t * 2), paint(GOLD_LT, a * rg * 0.8, True, 2))
            text(c, 'Regulus', rx + 28, ry + 34, font('fr500i', 30), GOLD_LT, a * rg, 'left')
            text(c, 'the heart of the lion', rx + 28, ry + 64, font('in400', 22), GOLD_LT, a * rg * 0.8, 'left')
        strips(c, 'mars', a, hv='Leo', hw='Virgo', gv=ramp(t, s0 + 3.6, s0 + 4.4), gw=ramp(t, s0 + 4.4, s0 + 5.2))
    # 5 Jupiter in Cancer's stars, from March 17
    s0, s1 = S[5]
    a = va(t, s0 + 0.2, s1)
    if a > 0:
        card(c, 'jupiter', a, t)
        i0, i1 = day_index('jupiter', '2027-03-17'), day_index('jupiter', '2027-05-09')
        pa = ramp(t, s0 + 2.4, s0 + 4.4)
        if pa > 0:
            pth = skia.Path()
            for k in range(0, 61):
                lon, lat = track_at('jupiter', lerp(i0, i1, k / 60))
                px, py = cxy('jupiter', lon, lat)
                (pth.moveTo if k == 0 else pth.lineTo)(px, py)
            c.drawPath(pth, paint(JUP_C, a * 0.5 * pa, True, 2.4, [3, 7]))
        lon, lat = track_at('jupiter', day_index('jupiter', '2027-03-25'))
        jx, jy = cxy('jupiter', lon, lat)
        graha(c, 'jupiter', jx, jy, JUP_C, 12, a * ramp(t, s0 + 1.4, s0 + 2.2), t, 'Jupiter', 'Mar 17 to May 10', 'left')
        drop(c, jx, jy + 16, a * ramp(t, s0 + 2.6, s0 + 3.4), t)
        strips(c, 'jupiter', a, hv='Cancer', hw='Leo', gv=ramp(t, s0 + 3.2, s0 + 4.0), gw=ramp(t, s0 + 4.0, s0 + 4.8))
    # 6 the Sun in late March
    s0, s1 = S[6]
    a = va(t, s0 + 0.2, s1)
    if a > 0:
        card(c, 'sun', a, t)
        lon, lat = track_at('sun', day_index('sun', '2027-03-25'))
        sx, sy = cxy('sun', lon, lat)
        graha(c, 'sun', sx, sy, SUN_C, 17, a * ramp(t, s0 + 1.4, s0 + 2.2), t, 'Sun', 'late March', 'right')
        drop(c, sx, sy + 22, a * ramp(t, s0 + 2.6, s0 + 3.4), t)
        ax = lon_x('sun', AY)
        na = ramp(t, s0 + 4.6, s0 + 5.4)
        strips(c, 'sun', a, hv='Pisces', hw='Aries', gv=ramp(t, s0 + 3.2, s0 + 4.0), gw=ramp(t, s0 + 4.0, s0 + 4.8),
               notes=[(ax, SV0 - 14, 'April 14', VEDA['dark'], na)])
        if na > 0:
            c.drawLine(ax, SV0 - 6, ax, SV1 + 4, paint(VEDA['dark'], a * na, True, 3))
    # 7 the rule: the two rings, a graha walking round
    s0, s1 = S[7]
    a = va(t, s0 + 0.2, s1)
    if a > 0:
        # the graha stops in each case long enough to read it: one sign ahead, the same sign, one sign ahead
        keys = [(s0 + 2.4, 8.0), (s0 + 4.8, 8.0), (s0 + 5.8, 27.0), (s0 + 8.0, 27.0), (s0 + 8.8, 46.0), (s1, 46.0)]
        lam = keys[0][1]
        for (ta, la_), (tb, lb_) in zip(keys, keys[1:]):
            if t >= ta:
                lam = lerp(la_, lb_, ramp(t, ta, tb))
        hv, hw = int(((lam - AY) % 360) // 30), int((lam % 360) // 30)
        ring(c, RCX, RCY, R_W0, R_W1, 0.0, WEST, a, hw, 1.0, 22, False)
        ring(c, RCX, RCY, R_V0, R_V1, AY, VEDA, a, hv, 1.0, 20, False)
        ring_names(c, RCX, RCY, R_W0, R_W1, 0.0, WEST, a, hw, 1.0, 22)
        ring_names(c, RCX, RCY, R_V0, R_V1, AY, VEDA, a, hv, 1.0, 20)
        x0, y0 = wpos(RCX, RCY, R_V0 - 12, lam)
        x1, y1 = wpos(RCX, RCY, R_W1 + 26, lam)
        c.drawLine(x0, y0, x1, y1, paint(NAVY, a, True, 3))
        glow(c, x1, y1, 10, GOLD, a, 2.8)
        c.drawCircle(x1, y1, 11, paint(GOLD, a))
        same = hv == hw
        la = ramp(t, s0 + 2.4, s0 + 3.2)
        text(c, 'Vedic: ' + SIGNS[hv], RCX, RCY - 44, font('in500', 30), VEDA['dark'], a * la, 'center')
        text(c, 'Western: ' + SIGNS[hw], RCX, RCY - 4, font('in500', 30), WEST['dark'], a * la, 'center')
        text(c, 'same sign' if same else 'one sign ahead', RCX, RCY + 52, font('fr500i', 38), NAVY, a * la, 'center')
    # 8 the Moon, a new sign about every two and a quarter days
    s0, s1 = S[8]
    a = va(t, s0 + 0.2, s1)
    if a > 0:
        run = clamp((t - (s0 + 2.0)) / 1.0, 0, 99)
        days = run * 2.28
        lam = 60.0 + run * 30.0                    # one sign a second, starting in Gemini
        hv = int((lam % 360) // 30)
        ring(c, RCX, RCY, 206, 300, 0.0, VEDA, a, hv, 1.0, 26)
        x, y = wpos(RCX, RCY, 340, lam)
        glow(c, x, y, 16, GOLD_LT, a, 2.8)
        c.drawCircle(x, y, 18, paint('#FFFCF3', a))
        cres = skia.Path()
        cres.addCircle(x, y, 18)
        cut = skia.Path()
        cut.addCircle(x + 9, y - 4, 16)
        c.save()
        c.clipPath(cres, doAntiAlias=True)
        c.drawPath(cut, paint('#D9D3C4', a * 0.9))
        c.restore()
        c.drawCircle(x, y, 18, paint(WEST['dark'], a * 0.8, True, 2.2))
        text(c, f'day {int(days)}', RCX, RCY + 4, font('fr500i', 52), NAVY, a * ramp(t, s0 + 2.0, s0 + 2.6), 'center')
        text(c, 'Moon in ' + SIGNS[(hv) % 12], RCX, RCY + 50, font('in500', 28), VEDA['dark'], a * ramp(t, s0 + 2.0, s0 + 2.6), 'center')
    # 9 the close: the two wheels again
    s0, s1 = S[9]
    a = va(t, s0 + 0.2, s1)
    if a > 0:
        season_wheel(c, 292, 1110, 168, a, t, nail=1.0, labels=0.0)
        sky_wheel(c, 788, 1110, 168, a, AY + (t - s0) * 3.0, t)
        caps(c, 'Western', 292, 1356, 24, WEST['dark'], a, 'center', 0.2)
        caps(c, 'Vedic', 788, 1356, 24, VEDA['dark'], a, 'center', 0.2)
        text(c, 'a calendar', 292, 1404, font('fr500i', 40), NAVY, a * ramp(t, s0 + 2.0, s0 + 2.8), 'center')
        text(c, 'the night sky', 788, 1404, font('fr500i', 40), NAVY, a * ramp(t, s0 + 2.6, s0 + 3.4), 'center')
    # 10 end: a small wheel turning
    s0, s1 = S[10]
    a = va(t, s0 + 0.2, s1 + 1, 0.9, 0.01)
    if a > 0:
        sky_wheel(c, 540, 600, 150, a, AY + (t - s0) * 4.0, t)


def scene_text(c, t):
    # 0 cover
    i = 0
    caps(c, 'Western and Vedic astrology', MX, 300 + slide(t, i, 0.0), 30, TERRA, sa(t, i, 0.0), 'left', 0.12)
    a = sa(t, i, 0.25)
    for k, ln in enumerate(['Two wheels,', 'one sky']):
        text(c, ln, MX, 430 + k * 108 + slide(t, i, 0.25), font('fr600', 104), NAVY, a)
    block(c, 'There are two ways to read the sky. They look the same. They are not.', MX, 700 + slide(t, i, 0.6), font('fr400i', 50), SLATE,
          sa(t, i, 0.6), 64)
    # 1 the Western wheel
    i = 1
    yh = head(c, t, i, 'The Western wheel is nailed to the seasons.')
    yb = body(c, t, i, 'It never moves. Spring always starts in March. Summer always starts in June. It is like the calendar: New Year’s Eve is always December 31.', yh + 100, 0.5)
    accent(c, t, i, 'It is always on time, because it never looks at the sky.', yb + 74, 3.6)
    # 2 the Vedic wheel
    i = 2
    yh = head(c, t, i, 'The Vedic wheel turns with the stars.')
    yb = body(c, t, i, 'It follows the real sky. About 1,700 years ago, both wheels agreed.', yh + 100, 0.5)
    accent(c, t, i, 'Then the stars slowly drifted, and only one wheel kept turning with them.', yb + 74, 4.6)
    # 3 the proof: Mars
    i = 3
    yh = head(c, t, i, 'Here is the proof. You do not need a telescope.')
    yb = body(c, t, i, 'This winter, the Western chart puts Mars in Virgo. The Vedic chart says Leo. Go outside on a clear night and look up.', yh + 100, 0.5)
    accent(c, t, i, 'The red light sits in the stars of Leo.', yb + 74, 4.2)
    source(c, t, i, 'Positions from Sutram’s engine. Star borders as sky apps draw them.', 2.5)
    # 4 Regulus
    i = 4
    yh = head(c, t, i, 'On February 20, Mars stands just above Regulus.')
    body(c, t, i, 'The heart of the lion. The Western chart has even this star in Virgo, since 2012. The Vedic chart has it in Leo, where your eyes see it.', yh + 100, 0.5)
    source(c, t, i, 'Positions from Sutram’s engine. Star borders as sky apps draw them.', 2.5)
    # 5 Jupiter
    i = 5
    yh = head(c, t, i, 'In spring, look for Jupiter.')
    yb = body(c, t, i, 'From March 17, it sits in the stars of Cancer. The Western chart still says Leo.', yh + 100, 0.5)
    accent(c, t, i, 'That is what Vedic astrology reads. The real sky. Where the graha (the planet) actually is.', yb + 74, 4.6)
    source(c, t, i, 'Positions from Sutram’s engine. Star borders as sky apps draw them.', 2.5)
    # 6 the Sun
    i = 6
    yh = head(c, t, i, 'Try the Sun.')
    yb = body(c, t, i, 'In late March, the Western chart says the Sun is in Aries. But the real Sun is still standing in Pisces.', yh + 100, 0.5)
    accent(c, t, i, 'It does not enter Aries until April 14.', yb + 74, 4.4)
    # 7 the rule
    i = 7
    yh = head(c, t, i, 'Here is the simple rule.')
    yb = body(c, t, i, 'The two systems never disagree by more than one sign. A graha is either in the same sign in both charts, or one sign ahead in the Western chart.', yh + 100, 0.5)
    accent(c, t, i, 'Never more. One sign. That is the whole gap.', yb + 74, 5.0)
    # 8 the Moon
    i = 8
    yh = head(c, t, i, 'It matters most for the Moon.')
    yb = body(c, t, i, 'The Moon changes sign about every two and a quarter days, and Vedic astrology reads your Moon sign.', yh + 100, 0.5)
    accent(c, t, i, 'So the real sky is not a detail. It is the whole chart.', yb + 74, 4.6)
    # 9 the close
    i = 9
    yh = head(c, t, i, 'One is a calendar. The other is the night sky.')
    body(c, t, i, 'The Western chart tells you the season you were born in. The Vedic chart tells you the sky you were born under.', yh + 100, 0.5)
    # 10 end
    i = 10
    a = sa(t, i, 0.5)
    if a > 0:
        dy = slide(t, i, 0.5)
        f = font('fr500i', 60)
        for k, ln in enumerate(['The night sky is still up there,', 'waiting for you to look.']):
            text(c, ln, W / 2, 880 + k * 78 + dy, f, NAVY, a, 'center')
    a = sa(t, i, 1.4)
    if a > 0:
        dy = slide(t, i, 1.4)
        text(c, 'Sutram', W / 2, 1150 + dy, font('fr600', 128), NAVY, a, 'center')
        text(c, 'asksutram.com', W / 2, 1230 + dy, font('in500', 46), ORANGE_DK, a, 'center')
        text(c, 'Know yourself · Know your time', W / 2, 1298 + dy, font('in400', 36), SLATE, a, 'center')


SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    c.clear(skia.Color(*BG))
    visuals(c, t)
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


def build():
    """scenes, then join, drone and mux into posts/<ID>/<ID>-1.mp4, an X copy at 720x1280 and the cover still"""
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
