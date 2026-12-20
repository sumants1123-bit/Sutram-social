"""Sutram Reel: "Shivoham" (I am Shiva). Verses 4 and 5 of Adi Shankaracharya's Nirvana Shatakam, in Devanagari and
English, at night on Kailash with Shiva's crescent moon, trishul and damaru.

Asked by Sumant, Tue 15 Dec 2026 7:35 PM Toronto:
    "Na punyam na papam, na sokhyam na dukham ... chidananda rupa shivoham shivam ... This is a Shivoham song from
     Lord Shiva's. Take few paragraphs what I spoke, the correct lines actually, not all are correct. Add English
     translations, add a nice design, beautiful design, Shiva design, high quality. Add a nice background music and
     post. And similarly we'll have few more like that."
He sang verses 4 and 5. The text is checked against sanskritdocuments.org (doc_z_misc_shankara/aatmasha.html, read
19 Dec 2026), which prints verse 5's first line as "na mrityur na shanka" with "na me mrityu shanka" as a variant.
The English is Sutram's own, in plain words. Every drawing here is original: a night sky, a crescent moon, Mount
Kailash, a trishul with a damaru tied by red thread, and the tripundra (three ash lines with a red dot) as the rule.
The opening slide names the topic in plain words (his rule, 9 Dec); the last 2.8 s are the Letter card (strategy v2).
The music is made here: the tanpura drone, a low hum on Sa, temple bells and two soft damaru rolls.

    python3 tools/reel/shivoham.py stills 3 11 24 33 37
    python3 tools/reel/shivoham.py build
"""
import math, os, random, shutil, subprocess, sys, wave
import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import seven_grahas_one_life as M
from seven_grahas_one_life import W, H, FPS, font, col, paint, clamp, ease, ramp, text, with_alpha
import look as LOOK

REPO = M.REPO
ID = 'shivoham'
WORK = f'/tmp/reel/{ID}'
FD = os.path.join(REPO, 'assets', 'fonts')

# ---------------- the night palette ----------------
SKY0, SKY1, SKY2 = '#0A0F24', '#141B37', '#232A45'
ASH, ASH_SOFT, ASH_DIM = '#EDEAE3', '#BFC2CD', '#8B90A3'
MOON, MOON_GLOW = '#F4DFA6', '#F6E3B0'
GOLD = '#D9A441'
KUMKUM, THREAD = '#C8452F', '#B0412E'
SNOW, ROCK, ROCK_DK, FAR, NEAR = '#EEF1F7', '#3B4568', '#2A3253', '#2B3454', '#12172C'
WOOD, WOOD_DK, SKIN = '#8B5E3C', '#5E3D25', '#E6DAC1'

# ---------------- the words ----------------
V4 = [('न पुण्यं न पापं न सौख्यं न दुःखं', 'No merit, no sin, no pleasure, no pain.'),
      ('न मन्त्रो न तीर्थं न वेदा न यज्ञाः', 'No mantra, no pilgrimage, no scripture, no ritual.'),
      ('अहं भोजनं नैव भोज्यं न भोक्ता', 'I am not the eating, the food, or the one who eats.'),
      ('चिदानन्दरूपः शिवोऽहं शिवोऽहम्', 'I am consciousness and bliss. I am Shiva, I am Shiva.')]
V5 = [('न मृत्युर्न शङ्का न मे जातिभेदः', 'No death, no fear, no caste in me.'),
      ('पिता नैव मे नैव माता न जन्म', 'No father, no mother. I was never born.'),
      ('न बन्धुर्न मित्रं गुरुर्नैव शिष्यः', 'No kin, no friend, no teacher, no student.'),
      ('चिदानन्दरूपः शिवोऽहं शिवोऽहम्', 'I am consciousness and bliss. I am Shiva, I am Shiva.')]

# ---------------- timing (seconds) ----------------
OPEN_END = 4.8
V4_T0, V5_T0, LINE_DT, VERSE_HOLD = 5.4, 18.4, 2.25, 12.4
CLOSE_T0 = 31.2
END_T0 = 36.0
TOTAL = END_T0 + 2.8
BELLS = [(0.6, 0.15), (V4_T0 + 3 * LINE_DT, 0.10), (V5_T0, 0.08), (V5_T0 + 3 * LINE_DT, 0.10), (CLOSE_T0 + 0.2, 0.14)]
ROLLS = [1.6, CLOSE_T0 + 1.6]                    # the damaru, softly, as it first appears and at the close

# ---------------- Devanagari, shaped by Pillow with raqm, drawn by skia ----------------
_DF = {}


def _dfont(size):
    if size not in _DF:
        _DF[size] = ImageFont.truetype(os.path.join(FD, 'noto-serif-devanagari-500.ttf'), size, layout_engine=ImageFont.Layout.RAQM)
    return _DF[size]


def deva(s, size, hexc=ASH, maxw=None):
    while maxw and _dfont(size).getlength(s) > maxw and size > 30:
        size -= 2
    f = _dfont(size)
    l, t_, r, b = f.getbbox(s, anchor='ls')
    pad = 10
    im = Image.new('RGBA', (r - l + 2 * pad, b - t_ + 2 * pad), (0, 0, 0, 0))
    rgb = tuple(int(hexc[k:k + 2], 16) for k in (1, 3, 5))
    ImageDraw.Draw(im).text((pad - l, pad - t_), s, font=f, fill=rgb + (255,), anchor='ls')
    img = skia.Image.fromarray(np.ascontiguousarray(np.array(im)), colorType=skia.kRGBA_8888_ColorType)
    return dict(img=img, x_off=l - pad, y_off=t_ - pad, adv=f.getlength(s))


def draw_deva(c, d, yb, a, dy=0.0, cx=540):
    if a <= 0.003:
        return
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(a)
    c.drawImage(d['img'], cx - d['adv'] / 2 + d['x_off'], yb + d['y_off'] + dy, skia.SamplingOptions(skia.FilterMode.kLinear), p)


def fit(key, size, s, maxw):
    while font(key, size).measureText(s) > maxw and size > 24:
        size -= 1
    return font(key, size)


def spaced(c, s, x, y, f, hexc, a, track):
    if a <= 0.003:
        return
    ws = [f.measureText(ch) for ch in s]
    x0 = x - (sum(ws) + track * (len(s) - 1)) / 2
    for ch, w in zip(s, ws):
        c.drawString(ch, x0, y, f, paint(hexc, a))
        x0 += w + track


MAXW = 940
D4 = [deva(dv, 56, ASH, MAXW) for dv, _ in V4]
D5 = [deva(dv, 56, ASH, MAXW) for dv, _ in V5]
E4 = [(en, fit('fr400i', 38, en, MAXW)) for _, en in V4]
E5 = [(en, fit('fr400i', 38, en, MAXW)) for _, en in V5]
REFRAIN = deva('शिवोऽहं शिवोऽहम्', 104, MOON)
CHID = deva('चिदानन्दरूपः', 64, ASH_SOFT)


# ---------------- the Sutram mark, in the night colours ----------------
def _mark_image():
    P = dict(orn=ASH, paper=SKY2, flame=GOLD)
    svg = LOOK.mark_seal(120, P, 4.0).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' style="overflow:visible"', '')
    os.makedirs(WORK, exist_ok=True)
    fn = os.path.join(WORK, 'mark.svg')
    open(fn, 'w').write(svg)
    dom = skia.SVGDOM.MakeFromStream(skia.FILEStream.Make(fn))
    sz = dom.containerSize()
    surf = skia.Surface(int(sz.width() + 20), int(sz.height() + 20))
    cv = surf.getCanvas()
    cv.clear(skia.Color4f(0, 0, 0, 0))
    cv.translate(10, 10)
    dom.render(cv)
    return surf.makeImageSnapshot()


MARK = _mark_image()

# ---------------- the night: sky, stars, moon, Kailash, ash in the air ----------------
rng = random.Random(108)
STARS = [(rng.uniform(0, W), rng.uniform(0, 1300) ** 1.0, rng.uniform(0.6, 2.2), rng.uniform(0, 6.28), rng.uniform(0.5, 1.6)) for _ in range(150)]
MOTES = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.0, 2.6), rng.uniform(8, 22), rng.uniform(0, 6.28)) for _ in range(46)]


def sky(c, t):
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H)], [col(SKY0), col(SKY1), col(SKY2)], [0.0, 0.5, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)
    for (x, y, r, ph, sp) in STARS:
        tw = 0.55 + 0.45 * math.sin(sp * t + ph)
        c.drawCircle(x, y, r, paint(ASH, 0.25 + 0.55 * tw * (1 - y / 1500)))


def moon(c, t, a, cx=540, cy=236, R=66):
    if a <= 0.003:
        return
    breathe = 1.0 + 0.04 * math.sin(0.8 * t)
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(cx, cy), R * 3.4 * breathe, [col(MOON_GLOW, 0.32 * a), col(MOON_GLOW, 0.0)]))
    c.drawCircle(cx, cy, R * 3.4 * breathe, g)
    outer, inner = skia.Path(), skia.Path()
    outer.addCircle(cx, cy, R)
    inner.addCircle(cx + R * 0.42, cy - R * 0.30, R * 0.86)         # the bite: the crescent opens up and to the right
    cres = skia.Op(outer, inner, skia.PathOp.kDifference_PathOp)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(cx - R, cy + R), skia.Point(cx + R, cy - R)], [col('#FFF4D6', a), col(MOON, a)]))
    c.drawPath(cres, p)


def kailash(c, t, a, rise):
    """the far ranges, then Kailash: steep faces, a rounded crown, a snow cap, the cleft and the stair ledges, then the foothills"""
    if a <= 0.003:
        return
    oy = 260 * (1 - rise)

    def fn():
        c.save()
        c.translate(0, oy)
        far = skia.Path()
        far.moveTo(0, 1470); far.lineTo(120, 1400); far.lineTo(230, 1450); far.lineTo(330, 1380); far.lineTo(430, 1440)
        far.lineTo(650, 1440); far.lineTo(750, 1385); far.lineTo(850, 1445); far.lineTo(960, 1395); far.lineTo(W, 1440)
        far.lineTo(W, H); far.lineTo(0, H); far.close()
        c.drawPath(far, paint(FAR, 0.95))
        for (x, y) in ((330, 1380), (750, 1385), (120, 1400), (960, 1395)):     # snow on the far tips
            tip = skia.Path(); tip.moveTo(x - 34, y + 22); tip.lineTo(x, y); tip.lineTo(x + 34, y + 22); tip.close()
            c.drawPath(tip, paint('#AEB8CF', 0.55))
        peak = skia.Path()                                              # steep faces, a rounded crown
        peak.moveTo(110, 1780)
        peak.lineTo(500, 1228)
        peak.quadTo(540, 1180, 580, 1228)
        peak.lineTo(970, 1780)
        peak.close()
        pr = skia.Paint(AntiAlias=True)
        pr.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 1200), skia.Point(0, 1780)], [col(ROCK), col(ROCK_DK)]))
        c.drawPath(peak, pr)
        c.save()
        c.clipPath(peak, skia.ClipOp.kIntersect, True)
        for (y, hw) in ((1500, 190), (1560, 230), (1620, 270)):         # the layered rock bands below the snow
            c.drawLine(540 - hw, y, 540 + hw, y, paint('#232B4A', 0.55, True, 2.2))
        edge = [(700, 1394), (660, 1438), (618, 1410), (578, 1462), (540, 1420), (504, 1458), (462, 1408), (420, 1440), (380, 1394)]
        snow = skia.Path()                                              # the snow cap, with a zigzag edge
        snow.moveTo(300, 1100); snow.lineTo(780, 1100); snow.lineTo(780, 1394)
        for (x, y) in edge:
            snow.lineTo(x, y)
        snow.lineTo(300, 1394)
        snow.close()
        sp = skia.Paint(AntiAlias=True)
        sp.setShader(skia.GradientShader.MakeLinear([skia.Point(470, 1190), skia.Point(620, 1450)], [col(SNOW), col('#C9D1E2')]))
        c.drawPath(snow, sp)
        for (y, hw) in ((1264, 30), (1302, 50), (1340, 68), (1376, 84)):  # the stair ledges across the south face
            c.drawLine(540 - hw, y, 540 + hw, y, paint('#A3ADC6', 0.45, True, 1.8))
        c.drawLine(540, 1236, 540, 1418, paint('#97A2BE', 0.62, True, 2.4))   # the cleft, in the snow
        c.drawLine(540, 1470, 540, 1610, paint('#1A2040', 0.55, True, 2.4))   # and below it, in the rock
        shade = skia.Path()                                                 # the shadow side, for light from the left
        shade.moveTo(540, 1170); shade.lineTo(1000, 1170); shade.lineTo(1000, 1790); shade.lineTo(616, 1790); shade.close()
        c.drawPath(shade, paint('#0B1029', 0.26))
        c.restore()
        near = skia.Path()
        near.moveTo(0, 1660); near.quadTo(220, 1610, 420, 1700); near.quadTo(560, 1745, 700, 1705); near.quadTo(880, 1650, W, 1680)
        near.lineTo(W, H); near.lineTo(0, H); near.close()
        c.drawPath(near, paint(NEAR))
        c.restore()
    with_alpha(c, a, fn)


def ash(c, t, a):
    """vibhuti in the air: fine motes drifting up"""
    if a <= 0.003:
        return
    for (x, y0, r, sp, ph) in MOTES:
        y = (y0 - sp * t) % H
        xx = x + 10 * math.sin(0.5 * t + ph)
        c.drawCircle(xx, y, r, paint(ASH, a * (0.10 + 0.12 * math.sin(t + ph) ** 2)))


# ---------------- the trishul and the damaru ----------------
def trishul(c, t, a, cx=540, top=720, bot=1430, s=1.0):
    if a <= 0.003:
        return

    def fn():
        metal = skia.Paint(AntiAlias=True)
        metal.setShader(skia.GradientShader.MakeLinear([skia.Point(cx - 30 * s, 0), skia.Point(cx + 30 * s, 0)], [col('#E7EAF1'), col('#9EA6BC')]))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cx - 7 * s, top + 120 * s, cx + 7 * s, bot), 7 * s, 7 * s), metal)
        c.drawCircle(cx, top + 132 * s, 15 * s, metal)                                   # the collar under the prongs
        mid = skia.Path()                                             # the middle prong: a long leaf blade
        mid.moveTo(cx, top); mid.cubicTo(cx + 22 * s, top + 60 * s, cx + 16 * s, top + 100 * s, cx, top + 126 * s)
        mid.cubicTo(cx - 16 * s, top + 100 * s, cx - 22 * s, top + 60 * s, cx, top); mid.close()
        c.drawPath(mid, metal)
        for side in (-1, 1):                                          # the side prongs curve out, then up to a point
            sp = skia.Path()
            sp.moveTo(cx, top + 132 * s)
            sp.cubicTo(cx + side * 70 * s, top + 132 * s, cx + side * 92 * s, top + 96 * s, cx + side * 84 * s, top + 34 * s)
            sp.cubicTo(cx + side * 100 * s, top + 70 * s, cx + side * 92 * s, top + 148 * s, cx, top + 152 * s)
            sp.close()
            c.drawPath(sp, metal)
        c.drawPath(mid, paint('#6E7690', 0.5, True, 1.4))
        damaru(c, t, cx, top + 300 * s, s)
    with_alpha(c, a, fn)


def damaru(c, t, cx, cy, s):
    """the hourglass drum tied to the shaft by red thread, with its two beads swinging"""
    sw = math.sin(1.6 * t)
    for d in (-6, 0, 6):                                              # the tie on the shaft
        c.drawLine(cx - 9 * s, cy - 64 * s + d * s, cx + 9 * s, cy - 64 * s + d * s, paint(THREAD, 0.95, True, 2.6 * s))
    c.drawLine(cx, cy - 64 * s, cx + 46 * s, cy - 30 * s, paint(THREAD, 0.9, True, 2.4 * s))
    c.save()
    c.translate(cx + 52 * s, cy)
    c.rotate(14 + 3 * sw)
    body = skia.Path()
    w, h = 44 * s, 52 * s
    body.moveTo(-w, -h); body.lineTo(w, -h); body.lineTo(8 * s, 0); body.lineTo(w, h); body.lineTo(-w, h); body.lineTo(-8 * s, 0); body.close()
    bp = skia.Paint(AntiAlias=True)
    bp.setShader(skia.GradientShader.MakeLinear([skia.Point(-w, 0), skia.Point(w, 0)], [col(WOOD), col(WOOD_DK)]))
    c.drawPath(body, bp)
    for yy in (-h, h):                                                # the two skins
        c.drawOval(skia.Rect.MakeLTRB(-w, yy - 9 * s, w, yy + 9 * s), paint(SKIN))
        c.drawOval(skia.Rect.MakeLTRB(-w, yy - 9 * s, w, yy + 9 * s), paint(WOOD_DK, 0.6, True, 1.4 * s))
    for k in range(-3, 4):                                            # the lacing between them
        c.drawLine(-w + 6 * s + (k + 3) * 12 * s, -h + 6 * s, -w + 6 * s + (6 - (k + 3)) * 12 * s, h - 6 * s, paint(THREAD, 0.55, True, 1.2 * s))
    c.drawRect(skia.Rect.MakeLTRB(-10 * s, -7 * s, 10 * s, 7 * s), paint(THREAD, 0.95))   # the waist band
    for side in (-1, 1):                                              # the beads on their cords
        ang = side * (0.9 + 0.5 * sw * side)
        bx, by = side * 58 * s * math.cos(ang * 0.3), 34 * s * math.sin(ang)
        cord = skia.Path(); cord.moveTo(0, 0); cord.quadTo(side * 30 * s, 8 * s, bx, by)
        c.drawPath(cord, paint(THREAD, 0.85, True, 1.4 * s))
        c.drawCircle(bx, by, 6 * s, paint(GOLD))
    c.restore()


def tripundra(c, cy, a, w=150):
    """three ash lines with a red dot: the rule between parts"""
    if a <= 0.003:
        return
    for k, dy in enumerate((-9, 0, 9)):
        c.drawLine(540 - w * a, cy + dy, 540 + w * a, cy + dy, paint(ASH_SOFT, 0.75, True, 2.4))
    c.drawCircle(540, cy, 7.5, paint(KUMKUM, a))


# ---------------- the scenes ----------------
def verse(c, t, t0, D, E, label):
    a_all = ramp(t, t0 - 0.2, t0 + 0.4) * (1 - ramp(t, t0 + VERSE_HOLD - 0.6, t0 + VERSE_HOLD))
    if a_all <= 0.003:
        return
    spaced(c, label, 540, 420, font('in500', 26), GOLD, a_all, 5.0)
    y = 480
    for k in range(4):
        u = ease(clamp((t - (t0 + k * LINE_DT)) / 0.7)) * a_all
        draw_deva(c, D[k], y + 60, u, 14 * (1 - u))
        en, f = E[k]
        ue = ease(clamp((t - (t0 + k * LINE_DT + 0.45)) / 0.7)) * a_all
        hexc = MOON if k == 3 else ASH_SOFT
        text(c, en, 540, y + 118 + 10 * (1 - ue), f, hexc, ue, 'center')
        y += 164


def opening(c, t):
    a = ramp(t, 0.3, 1.0) * (1 - ramp(t, OPEN_END - 0.5, OPEN_END + 0.1))
    if a <= 0.003:
        return
    spaced(c, 'KNOW YOURSELF', 540, 424, font('in500', 28), GOLD, a, 6.0)
    f = font('fr600', 78)
    for k, ln in enumerate(('Who are you,', 'under every label', 'you carry?')):
        u = ease(clamp((t - (0.7 + 0.25 * k)) / 0.7)) * a
        text(c, ln, 540, 540 + 92 * k + 12 * (1 - u), f, ASH, u, 'center')
    u = ease(clamp((t - 1.8) / 0.7)) * a
    text(c, 'Six verses from Adi Shankaracharya, 8th century', 540, 1600, font('in400', 30), ASH_SOFT, u, 'center')
    text(c, 'Nirvana Shatakam, verses 4 and 5', 540, 1648, font('fr500i', 38), MOON, u, 'center')


def closing(c, t):
    a = ramp(t, CLOSE_T0, CLOSE_T0 + 0.6) * (1 - ramp(t, END_T0 - 0.5, END_T0))
    if a <= 0.003:
        return
    u1 = ease(clamp((t - (CLOSE_T0 + 0.1)) / 0.8)) * a
    draw_deva(c, CHID, 450, u1, 12 * (1 - u1))
    u2 = ease(clamp((t - (CLOSE_T0 + 0.5)) / 0.9)) * a
    draw_deva(c, REFRAIN, 590, u2, 16 * (1 - u2))
    u3 = ease(clamp((t - (CLOSE_T0 + 1.2)) / 0.8)) * a
    text(c, 'I am consciousness and bliss.', 540, 690 + 10 * (1 - u3), font('fr500i', 52), ASH, u3, 'center')
    text(c, 'I am Shiva, I am Shiva.', 540, 760 + 10 * (1 - u3), font('fr500i', 52), MOON, u3, 'center')
    u4 = ease(clamp((t - (CLOSE_T0 + 2.0)) / 0.8)) * a
    text(c, 'Here Shiva is the awareness that stays', 540, 850 + 8 * (1 - u4), font('in400', 34), ASH_SOFT, u4, 'center')
    text(c, 'when every label falls away.', 540, 896 + 8 * (1 - u4), font('in400', 34), ASH_SOFT, u4, 'center')
    u5 = ease(clamp((t - (CLOSE_T0 + 2.8)) / 0.8)) * a
    tripundra(c, 966, u5, 110)
    text(c, 'A question to carry today', 540, 1036, font('in500', 30), GOLD, u5, 'center')
    text(c, 'Who is the one noticing?', 540, 1098, font('fr600', 58), ASH, u5, 'center')


def end_card(c, t):
    a = ramp(t, END_T0 - 0.1, END_T0 + 0.5)
    if a <= 0.003:
        return
    spaced(c, 'EVERY SUNDAY, A LETTER ABOUT YOU', 540, 640, font('in500', 26), GOLD, a, 4.5)
    text(c, 'Free Sunday Letter', 540, 790, font('fr600', 96), ASH, a, 'center')
    tripundra(c, 860, a, 90)
    text(c, 'Link in bio', 540, 960, font('fr500i', 60), MOON, a, 'center')


def footer(c, t):
    fa = ramp(t, 1.6, 2.4)
    if fa <= 0.003:
        return
    s = 60 / MARK.height()
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(fa)
    c.save()
    c.translate(540, 1748)
    c.scale(s, s)
    c.drawImage(MARK, -MARK.width() / 2, -MARK.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()
    text(c, 'SUTRAM.CA', 540, 1812, font('in500', 24), ASH_DIM, fa, 'center')


# ---------------- one frame ----------------
SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    sky(c, t)
    moon(c, t, ramp(t, 0.0, 1.2))
    ash(c, t, ramp(t, 0.5, 2.0))
    kailash(c, t, ramp(t, 0.0, 0.9), ease(clamp(t / 2.2)))
    # the trishul stands tall at the opening, leaves the verses room, and returns small on the peak at the close
    if t < OPEN_END + 0.4:
        trishul(c, t, ramp(t, 0.6, 1.6) * (1 - ramp(t, OPEN_END - 0.6, OPEN_END + 0.3)), top=756, bot=1460, s=1.12)
    opening(c, t)
    verse(c, t, V4_T0, D4, E4, 'VERSE 4')
    verse(c, t, V5_T0, D5, E5, 'VERSE 5')
    closing(c, t)
    end_card(c, t)
    footer(c, t)
    fo = ramp(t, TOTAL - 0.5, TOTAL)
    if fo > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), paint(SKY0, fo))
    return SURF.makeImageSnapshot()


def stills(times, outdir=WORK + '/stills'):
    os.makedirs(outdir, exist_ok=True)
    for t in times:
        img = render(float(t))
        p = f'{outdir}/t{float(t):05.1f}.png'
        img.save(p, skia.kPNG)
        print(p)


# ---------------- the music ----------------
SA = 138.59                                         # tanpura.py's Sa (C#3)


def bell(sr, peak, dur=4.5, f0=SA * 4):
    t = np.arange(int(sr * dur)) / sr
    y = np.zeros_like(t)
    for m, amp, dec in ((1.0, 1.0, 3.0), (2.0, 0.40, 1.9), (2.76, 0.28, 1.3), (4.07, 0.16, 0.8), (5.4, 0.09, 0.5)):
        y += amp * np.sin(2 * np.pi * f0 * m * t) * np.exp(-t / dec)
    y *= np.minimum(1.0, t / 0.005)
    return peak * y / np.max(np.abs(y))


def hum(sr, n, peak=0.05):
    """a low, slow swell on Sa, like a held Om under the drone"""
    t = np.arange(n) / sr
    env = 0.55 + 0.45 * np.sin(2 * np.pi * t / 9.0 - 1.2)
    env *= np.minimum(1.0, t / 3.0) * np.minimum(1.0, (t[-1] - t) / 2.0)
    y = (np.sin(2 * np.pi * (SA / 2) * t) + 0.35 * np.sin(2 * np.pi * SA * t) + 0.12 * np.sin(2 * np.pi * (SA * 1.5) * t))
    return peak * env * y / 1.47


def roll(sr, peak=0.07, hits=10, rate=11.0, seed=3):
    """a soft damaru roll: quick alternating taps, each a short thump with a skin's buzz"""
    rs = np.random.default_rng(seed)
    n = int(sr * (hits / rate + 0.4))
    y = np.zeros(n)
    for k in range(hits):
        i0 = int(k / rate * sr)
        L = int(0.11 * sr)
        tt = np.arange(L) / sr
        f = 190 if k % 2 else 236
        body = np.sin(2 * np.pi * f * tt * (1 - 0.25 * tt / 0.11)) * np.exp(-tt / 0.035)
        buzz = rs.standard_normal(L) * np.exp(-tt / 0.012) * 0.35
        g = (0.6 + 0.4 * math.sin(math.pi * k / (hits - 1)))
        y[i0:i0 + L] += g * (body + buzz)
    return peak * y / np.max(np.abs(y))


def add_music(path):
    with wave.open(path, 'rb') as w:
        sr, nch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64).reshape(-1, nch) / 32767
    hm = hum(sr, len(x))
    for ch in range(nch):
        x[:, ch] += hm
    for t0, peak in BELLS:
        b = bell(sr, peak)
        i0 = int(t0 * sr); i1 = min(len(x), i0 + len(b))
        for ch in range(nch):
            x[i0:i1, ch] += b[: i1 - i0]
    for t0 in ROLLS:
        r = roll(sr)
        i0 = int(t0 * sr); i1 = min(len(x), i0 + len(r))
        for ch, pan in ((0, 0.8), (1, 1.0)):
            x[i0:i1, ch % nch] += pan * r[: i1 - i0]
    fade = int(0.8 * sr)
    x[-fade:] *= np.linspace(1.0, 0.0, fade)[:, None]
    x = np.clip(x, -0.95, 0.95)
    with wave.open(path, 'wb') as w:
        w.setnchannels(nch); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def build():
    from tanpura import drone
    os.makedirs(WORK, exist_ok=True)
    out = os.path.join(REPO, 'posts', ID)
    os.makedirs(out, exist_ok=True)
    tmp = WORK + '/video.tmp.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(round(TOTAL * FPS)):
        arr = render(k / FPS).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
        pr.stdin.write(arr.tobytes())
    pr.stdin.close()
    assert pr.wait() == 0
    os.replace(tmp, WORK + '/video.mp4')
    drone(TOTAL, WORK + '/drone.wav')
    add_music(WORK + '/drone.wav')
    run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
    run('-i', WORK + '/video.mp4', '-i', WORK + '/drone.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
        '-shortest', '-movflags', '+faststart', WORK + '/final.tmp.mp4')
    shutil.move(WORK + '/final.tmp.mp4', f'{out}/{ID}-1.mp4')
    run('-i', f'{out}/{ID}-1.mp4', '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', WORK + '/x.tmp.mp4')
    shutil.move(WORK + '/x.tmp.mp4', f'{out}/{ID}-x.mp4')
    run('-ss', '3.4', '-i', f'{out}/{ID}-1.mp4', '-frames:v', '1', '-q:v', '2', f'{out}/{ID}-1.jpg')
    print('built', out, f'{TOTAL:.1f} s')


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        stills(sys.argv[2:])
    else:
        build()
