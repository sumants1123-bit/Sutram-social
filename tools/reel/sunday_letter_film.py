"""Sutram Reel: "Every Sunday, a letter about you". The Sunday Letter (sutram.ca/newsletter), made to promote it.

Asked by Sumant, Wed 9 Dec 2026 2:01 PM Toronto: "and after this make highest quality video to promote sutram newsletter."
His 9:50 AM rule shapes the opening: the topic in plain words, and at the bottom the chart idea (your week, read from
your own birth chart). The course brief's rules hold on every line (plan/koham_course_brief.txt): no dashes, no
"not this, but that" sentence, each Sanskrit word explained where it first appears, no predictions, no invented numbers.

Every claim is the live site's own public description of the Letter (src/components/home/LetterShowcase.tsx in the
Lovable project, read 9 Dec 2026): "The Sunday Letter"; "Free · every Sunday, 9 AM ET"; "Your week, read through your
own chart."; "One calm email on Sunday morning. Five readings for the week ahead, and a little more if you want it.";
the eight parts and their lines; "Plus a special edition in your birthday week."; the sign-up box and its consent line;
"Your first Letter comes right away. Free, always."; "You're in. Your first Letter is on its way." Each picture follows
the site's own picture of that part and is an example (the example week is the site's). Through the lens says "old
voices", because src/lib/letters/lens.ts sends two or three quotes, never padded to three.
The verse is the site's: Bhagavad Gita 2.47, first line, checked 9 Dec at shlokam.org/bhagavad-gita/2-47.

The look: the Reels' (cream, cut paper, Fraunces and Inter, large words held long, tanpura drone), with the site's
paper letter, its ring of petals and its thread of beads. The seal carries the Sutram mark (tools/look.py mark_seal).
A soft bell, tuned to the drone's Sa, when the seal opens and when it closes.

    python3 tools/reel/sunday_letter_film.py stills 3 10 ...   look at every still at full size first
    python3 tools/reel/sunday_letter_film.py build             scenes, concat, drone and bells, mux into posts/<ID>/
"""
import math, os, shutil, subprocess, sys, wave
import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import seven_grahas_one_life as M
from seven_grahas_one_life import (W, H, FPS, MX, TW, BG, BGH, NAVY, SLATE, WARM, TERRA, TERRA_DK, ORANGE_DK, GOLD, GOLD_LT, BRASS,
                                   font, col, paint, clamp, ease, ramp, lerp, text, block, Cut, with_alpha, mixhex, part_of)
import look as LOOK

REPO = M.REPO
ID = 'the-sunday-letter'
WORK = f'/tmp/reel/{ID}'
FD = os.path.join(REPO, 'assets', 'fonts')

PAPER = '#FFFDF8'
PAPER_BK = mixhex(PAPER, BGH, 0.6)
HAIR = mixhex(BGH, WARM, 0.24)
CARD = '#FFFFFF'
ENV, ENV_IN, ENV_FLAP = '#F0E4CF', '#E2D1B4', '#F4EBDC'
ENV_LINE = mixhex(ENV_IN, WARM, 0.3)
WAX = '#A8553A'
WAX_DK = mixhex(WAX, NAVY, 0.32)
WAX_LT = mixhex(WAX, '#FFFFFF', 0.3)
SAGE, SKYB, APRI = '#6C8F6A', '#7F93A8', '#D5873A'
DAYC = {'Act': ('#A5542F', '#FFFFFF'), 'Steady': ('#E3EADF', '#3F5A3D'), 'Plan': ('#E2EAF1', '#3F5878'), 'Rest': ('#ECE7F1', '#5E4E7A')}
WEEK = [('SUN', 'Act'), ('MON', 'Steady'), ('TUE', 'Plan'), ('WED', 'Act'), ('THU', 'Rest'), ('FRI', 'Steady'), ('SAT', 'Plan')]

# ---------------- scene timing ----------------
S = [(0, 6.0), (6.0, 13.5), (13.5, 20.0), (20.0, 26.5), (26.5, 33.0), (33.0, 39.5), (39.5, 46.0),
     (46.0, 50.5), (50.5, 55.5), (55.5, 61.5), (61.5, 65.5), (65.5, 72.5), (72.5, 79.0)]
TOTAL = S[-1][1]
I_OPEN, I_ARRIVE, I_WEEK, I_SKY, I_LENS, I_LESSON, I_CHART, I_MOON, I_FEST, I_VERSE, I_BDAY, I_JOIN, I_END = range(13)
PARTS = list(range(I_WEEK, I_VERSE + 1))           # the eight parts, one bead each
BELLS = [7.35, 75.8]                               # the seal opens; the seal closes

# ---------------- where things stand ----------------
STAGE = (110.0, 620.0, 970.0, 1460.0)              # the letter at full size
THREAD_Y = STAGE[3] - 64
BEAD_X = [190 + k * 100 for k in range(8)]
ENV_W, ENV_H = 640.0, 400.0
CY_OPEN, CY_ARRIVE, CY_END = 1000.0, 1190.0, 790.0
T_SEAL = (7.0, 7.7)                                # the seal breaks
T_FLAP = (7.7, 8.7)                                # the flap opens
T_RISE = (8.6, 10.4)                               # the letter rises out of the envelope
T_GROW = (10.4, 11.8)                              # and grows to the stage
T_SHRINK = (72.5, 74.2)                            # at the end it shrinks back
T_SINK = (74.2, 75.0)                              # sinks into the envelope
T_CLOSE = (75.0, 75.8)                             # the flap closes
T_RESEAL = (75.6, 76.1)                            # and the seal comes back


# ---------------- words ----------------
def sa(t, i, delay=0.0, out=None):
    s0, s1 = S[i]
    if out is not None:
        s1 = out
    if t < s0 or t >= s1:
        return 0.0
    a = ramp(t, s0 + 0.15 + delay, s0 + 1.0 + delay) if i else 1.0      # the opening is whole from the first frame
    if i < len(S) - 1 or out is not None:
        a *= 1 - ramp(t, s1 - 0.6, s1)
    return a


def slide(t, i, delay=0.0):
    if i == 0:
        return 0.0
    return 24 * (1 - ramp(t, S[i][0] + 0.15 + delay, S[i][0] + 1.1 + delay))


def fit(lines, f, maxw=TW):
    for ln in lines:
        assert f.measureText(ln) <= maxw, (ln, f.measureText(ln))
    return lines


def caps(c, s, x, y, f, hexc, a=1.0, track=0.14, align='left'):
    """letter-spaced capitals"""
    if a <= 0.003:
        return
    sp = f.getSize() * track
    ws = [f.measureText(ch) for ch in s]
    w = sum(ws) + sp * (len(s) - 1)
    x = x - w / 2 if align == 'center' else x - w if align == 'right' else x
    p = paint(hexc, a)
    for ch, cw in zip(s, ws):
        c.drawString(ch, x, y, f, p)
        x += cw + sp


def kicker(c, t, i, s):
    f = font('in500', 32)
    fit([s], f)
    text(c, s, MX, 258 + slide(t, i, 0.0), f, TERRA, sa(t, i, 0.0))


def head(c, t, i, s, y=352, delay=0.15):
    f = font('fr500i', 76)
    ls = fit(s if isinstance(s, list) else [s], f)
    return block(c, ls, MX, y + slide(t, i, delay), f, NAVY, sa(t, i, delay), 88)


def body(c, t, i, s, y, delay=0.5):
    f = font('in400', 44)
    return block(c, fit(s, f), MX, y + slide(t, i, delay), f, SLATE, sa(t, i, delay), 60)


HEADS = {  # kicker, heading, body: the site's own words for each part
    I_ARRIVE: ('The Sunday Letter · Sunday, 9 AM ET', 'One calm email a week', ['Five readings for the week ahead,', 'and a little more if you want it.']),
    I_WEEK: ('Every Sunday · 1 of 5', 'Your week', ['Seven days from your own chart:', 'when to act, steady, plan or rest.']),
    I_SKY: ('Every Sunday · 2 of 5', 'The sky this week', ['The next 30 days of the sky,', 'dated on your own clock.']),
    I_LENS: ('Every Sunday · 3 of 5', 'Through the lens', ['Old voices from different traditions', 'on one idea, side by side.']),
    I_LESSON: ('Every Sunday · 4 of 5', 'The lesson', ['One lesson in Vedic astrology: the idea,', 'your chart, and one thing to do.']),
    I_CHART: ('Every Sunday · 5 of 5', 'From your chart', ['One real fact from your birth chart,', 'and where you are in your life chapter.']),
    I_MOON: ('More, if you want it', 'The Moon this week', ['Each day’s star,', 'and the new or full Moon.']),
    I_FEST: ('More, if you want it', 'Fasts and festival days', ['Worked out for the place you live.']),
    I_VERSE: ('More, if you want it', 'Verse of the week', ['A line to carry through the week.']),
    I_BDAY: ('And once a year', 'Your birthday edition', ['A special edition', 'in your birthday week.']),
    I_JOIN: ('How to join', 'An email and one tick', ['Your first Letter comes right away.', 'Free, always.']),
}


# ---------------- small parts ----------------
def glow(c, x, y, r, a, hexc=GOLD_LT):
    if a <= 0.003:
        return
    sh = skia.Paint(AntiAlias=True)
    sh.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col(hexc, a), col(hexc, 0.0)]))
    c.drawCircle(x, y, r, sh)


def shadow(c, rr, a, sigma=22.0, dy=14.0, hexc=NAVY, k=0.10):
    if a <= 0.003:
        return
    p = paint(hexc, k * a)
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma))
    c.save()
    c.translate(0, dy)
    c.drawRRect(rr, p)
    c.restore()


def rr(l, t_, r, b, rad):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, t_, r, b), rad, rad)


def star4(c, x, y, s, a, hexc=GOLD):
    if a <= 0.003:
        return
    p = skia.Path()
    p.moveTo(x, y - s)
    for dx, dy in ((0.22, -0.22), (1, 0), (0.22, 0.22), (0, 1), (-0.22, 0.22), (-1, 0), (-0.22, -0.22), (0, -1)):
        p.lineTo(x + dx * s, y + dy * s)
    p.close()
    c.drawPath(p, paint(hexc, a))


def drop(x, y, h, w=None):
    """a flame shape standing on (x, y), h tall"""
    w = w or h * 0.42
    p = skia.Path()
    p.moveTo(x, y)
    p.cubicTo(x - w, y - h * 0.12, x - w * 0.9, y - h * 0.58, x, y - h)
    p.cubicTo(x + w * 0.9, y - h * 0.58, x + w, y - h * 0.12, x, y)
    p.close()
    return p


def diya(c, x, y, s, a, t, lit=1.0):
    """a clay lamp with its flame; (x, y) is the middle of the bowl's rim"""
    def fn():
        b = skia.Path()
        b.moveTo(x - 46 * s, y)
        b.cubicTo(x - 40 * s, y + 30 * s, x + 40 * s, y + 30 * s, x + 46 * s, y)
        b.lineTo(x + 62 * s, y - 8 * s)
        b.lineTo(x + 40 * s, y - 2 * s)
        b.close()
        Cut().add(b).draw(c, '#9A7B5A', 3.0)
        c.drawLine(x - 40 * s, y + 1 * s, x + 38 * s, y + 1 * s, paint(mixhex('#9A7B5A', NAVY, 0.25), 0.5, True, 2.2 * s))
        if lit > 0.02:
            fx, fy = x + 44 * s, y - 6 * s
            fl = 1 + 0.06 * math.sin(9 * t) + 0.04 * math.sin(13.7 * t)
            glow(c, fx, fy - 26 * s, 90 * s, 0.75 * lit)
            Cut().add(drop(fx, fy, 50 * s * fl * lit)).draw(c, mixhex(GOLD, '#E8742A', 0.35), 2.5)
            Cut().add(drop(fx, fy - 2 * s, 26 * s * fl * lit)).draw(c, '#F6C453', 0)
    with_alpha(c, a, fn)


# ---------------- the Sutram mark on the seal (tools/look.py, drawn once) ----------------
def _mark_image(px=220):
    P = dict(orn='#F8EBDC', paper=WAX, flame=GOLD_LT)
    svg = LOOK.mark_seal(px, P, 5.0).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' style="overflow:visible"', '')
    os.makedirs(WORK, exist_ok=True)
    fn = os.path.join(WORK, 'mark.svg')
    open(fn, 'w').write(svg)
    dom = skia.SVGDOM.MakeFromStream(skia.FILEStream.Make(fn))
    sz = dom.containerSize()
    surf = skia.Surface(int(sz.width() + 40), int(sz.height() + 40))
    cv = surf.getCanvas()
    cv.clear(skia.Color4f(0, 0, 0, 0))
    cv.translate(20, 20)
    dom.render(cv)
    return surf.makeImageSnapshot()


MARK = _mark_image()


def seal(c, x, y, R, a, t, glow_a=0.0):
    """the wax seal with the Sutram mark, centred on (x, y)"""
    if a <= 0.003:
        return
    glow(c, x, y, R * 2.6, glow_a)

    def fn():
        p = skia.Path()
        for k in range(73):
            th = 2 * math.pi * k / 72
            r = R + 3.2 * math.sin(14 * th) + 1.6 * math.sin(5 * th + 1.3)
            (p.moveTo if k == 0 else p.lineTo)(x + r * math.cos(th), y + r * math.sin(th))
        p.close()
        sh = paint(NAVY, 0.16)
        sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))
        c.save(); c.translate(0, 5); c.drawPath(p, sh); c.restore()
        c.drawPath(p, paint(WAX))
        c.drawCircle(x, y, R - 11, paint(WAX_DK, 0.45, True, 2.4))
        hl = skia.Path()
        hl.addArc(skia.Rect.MakeLTRB(x - R + 7, y - R + 7, x + R - 7, y + R - 7), 200, 70)
        c.drawPath(hl, paint(WAX_LT, 0.55, True, 3.4))
        s = (R * 1.22) / MARK.height()
        c.save()
        c.translate(x, y + R * 0.04)
        c.scale(s, s)
        c.drawImage(MARK, -MARK.width() / 2, -MARK.height() / 2)
        c.restore()
    with_alpha(c, a, fn)


# ---------------- the envelope ----------------
def env_geo(cy):
    L_, R_ = 540 - ENV_W / 2, 540 + ENV_W / 2
    T_, B_ = cy - ENV_H / 2, cy + ENV_H / 2
    return L_, T_, R_, B_


def env_back(c, cy, a):
    L_, T_, R_, B_ = env_geo(cy)
    r = rr(L_, T_, R_, B_, 12)
    shadow(c, r, a, 26, 18, k=0.12)
    def fn():
        c.drawRRect(r, paint(ENV_IN))
    with_alpha(c, a, fn)


def env_pocket(c, cy, a):
    L_, T_, R_, B_ = env_geo(cy)
    apex = (540, cy + 0.10 * ENV_H)
    def fn():
        p = skia.Path()
        p.moveTo(L_, T_ + 6)
        p.lineTo(*apex)
        p.lineTo(R_, T_ + 6)
        p.lineTo(R_, B_ - 12)
        p.quadTo(R_, B_, R_ - 12, B_)
        p.lineTo(L_ + 12, B_)
        p.quadTo(L_, B_, L_, B_ - 12)
        p.close()
        c.drawPath(p, paint(ENV))
        ln = paint(ENV_LINE, 0.55, True, 2.0)
        c.drawLine(L_ + 10, B_ - 8, 540, cy + 0.04 * ENV_H, ln)
        c.drawLine(R_ - 10, B_ - 8, 540, cy + 0.04 * ENV_H, ln)
        c.drawLine(L_ + 2, T_ + 8, apex[0] - 6, apex[1] - 4, paint(ENV_LINE, 0.4, True, 1.6))
        c.drawLine(R_ - 2, T_ + 8, apex[0] + 6, apex[1] - 4, paint(ENV_LINE, 0.4, True, 1.6))
    with_alpha(c, a, fn)


def env_flap(c, cy, a, k):
    """k = 1: closed, the tip down over the front; k = -1: open, the tip up behind"""
    L_, T_, R_, B_ = env_geo(cy)
    tip = T_ + 0.62 * ENV_H * k
    def fn():
        p = skia.Path()
        p.moveTo(L_ - 1, T_ + 4)
        p.quadTo(L_ + 6, T_ - 2, L_ + 14, T_)
        p.lineTo(R_ - 14, T_)
        p.quadTo(R_ - 6, T_ - 2, R_ + 1, T_ + 4)
        p.lineTo(540 + 18 * abs(k), tip - 8 * k)
        p.quadTo(540, tip + 2 * k, 540 - 18 * abs(k), tip - 8 * k)
        p.close()
        if k >= 0:
            sh = paint(NAVY, 0.10 * k)
            sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8))
            c.save(); c.translate(0, 6); c.drawPath(p, sh); c.restore()
        c.drawPath(p, paint(ENV_FLAP if k >= 0 else mixhex(ENV_IN, ENV_LINE, 0.25)))
        c.drawPath(p, paint(ENV_LINE, 0.5, True, 1.6))
    with_alpha(c, a, fn)


def flap_k(t):
    if t < T_FLAP[0]:
        return 1.0
    if t < T_CLOSE[0]:
        return 1 - 2 * ease(clamp((t - T_FLAP[0]) / (T_FLAP[1] - T_FLAP[0])))
    return -1 + 2 * ease(clamp((t - T_CLOSE[0]) / (T_CLOSE[1] - T_CLOSE[0])))


def env_cy(t):
    if t < S[I_ARRIVE][0]:
        return CY_OPEN + 4 * math.sin(1.1 * t)
    if t < T_GROW[0]:
        return lerp(CY_OPEN, CY_ARRIVE, ease(clamp((t - 6.0) / 1.0)))
    if t < T_SHRINK[0]:
        return CY_ARRIVE + 320 * ease(clamp((t - T_GROW[0]) / 1.2))
    return lerp(2150, CY_END, ease(clamp((t - T_SHRINK[0]) / 1.2)))


def env_alpha(t):
    if t < T_GROW[0]:
        return 1.0
    if t < T_SHRINK[0]:
        return 1 - ramp(t, T_GROW[0] + 0.1, T_GROW[0] + 1.0)
    return ramp(t, T_SHRINK[0], T_SHRINK[0] + 0.5)


# ---------------- the letter ----------------
def letter_small(cy):
    """the letter inside the envelope, as (l, t, r, b)"""
    L_, T_, R_, B_ = env_geo(cy)
    w = 0.86 * ENV_W
    return (540 - w / 2, T_ + 0.06 * ENV_H, 540 + w / 2, T_ + 0.96 * ENV_H)


def float_dy(t):
    return 3.0 * math.sin(0.55 * t)


def letter_state(t):
    """(rect, in_front, full) where full runs 0..1 from the letter in the envelope to the letter on the stage"""
    if t < T_RISE[0]:
        return letter_small(env_cy(t)), False, 0.0
    if t < T_GROW[0]:
        l, t0, r, b = letter_small(env_cy(t))
        T_ = env_geo(env_cy(t))[1]
        up = ease(clamp((t - T_RISE[0]) / (T_RISE[1] - T_RISE[0])))
        dy = up * ((T_ - 0.02 * ENV_H) - b)
        return (l, t0 + dy, r, b + dy), up > 0.999, 0.0
    if t < T_SHRINK[0]:
        T_ = env_geo(CY_ARRIVE)[1]
        l, t0, r, b = letter_small(CY_ARRIVE)
        a0 = (l, T_ - 0.02 * ENV_H - (b - t0), r, T_ - 0.02 * ENV_H)
        g = ease(clamp((t - T_GROW[0]) / (T_GROW[1] - T_GROW[0])))
        rect = tuple(lerp(a0[k], STAGE[k], g) for k in range(4))
        fy = float_dy(t) * g
        return (rect[0], rect[1] + fy, rect[2], rect[3] + fy), True, g
    T_ = env_geo(CY_END)[1]
    l, t0, r, b = letter_small(CY_END)
    above = (l, T_ - 0.02 * ENV_H - (b - t0), r, T_ - 0.02 * ENV_H)
    if t < T_SINK[0]:
        g = 1 - ease(clamp((t - T_SHRINK[0]) / (T_SHRINK[1] - T_SHRINK[0])))
        rect = tuple(lerp(above[k], STAGE[k], g) for k in range(4))
        fy = float_dy(t) * g
        return (rect[0], rect[1] + fy, rect[2], rect[3] + fy), True, g
    d = ease(clamp((t - T_SINK[0]) / (T_SINK[1] - T_SINK[0])))
    dy = d * (t0 - above[1])
    return (above[0], above[1] + dy, above[2], above[3] + dy), False, 0.0


def draw_letter(c, rect, a, full, t):
    l, t0, r, b = rect
    rad = lerp(8, 16, full)
    # the two papers behind, on the stage only
    ba = a * ramp(full, 0.7, 1.0)
    if ba > 0.003:
        cx, cy = (l + r) / 2, (t0 + b) / 2
        for ang, ox, oy in ((-2.6, -16, 12), (2.1, 18, 18)):
            c.save()
            c.rotate(ang, cx, cy)
            q = rr(l + ox, t0 + oy, r + ox, b + oy, rad)
            shadow(c, q, ba, 18, 10, k=0.07)
            def fn(q=q):
                c.drawRRect(q, paint(PAPER_BK))
                c.drawRRect(q, paint(HAIR, 0.6, True, 1.4))
            with_alpha(c, ba, fn)
            c.restore()
    q = rr(l, t0, r, b, rad)
    shadow(c, q, a, lerp(12, 26, full), lerp(8, 16, full), k=lerp(0.08, 0.11, full))
    def fn():
        c.drawRRect(q, paint(PAPER))
        c.drawRRect(q, paint(HAIR, 0.8, True, 1.6))
        # the small letter: a little masthead and lines, fading as it grows
        sa_ = 1 - ramp(full, 0.0, 0.45)
        if sa_ > 0.003:
            text(c, 'Sutram', l + 30, t0 + 48, font('fr600', 30), NAVY, sa_)
            c.drawLine(l + 26, t0 + 66, r - 26, t0 + 66, paint(BRASS, 0.45 * sa_, True, 1.4))
            for k, w in enumerate((0.78, 0.62, 0.7, 0.5)):
                y = t0 + 100 + 34 * k
                if y < b - 20:
                    c.drawRoundRect(skia.Rect.MakeLTRB(l + 30, y, l + 30 + (r - l - 60) * w, y + 10), 5, 5, paint(HAIR, 0.9 * sa_))
        # the masthead on the stage
        ma = ramp(full, 0.65, 1.0)
        if ma > 0.003:
            text(c, 'Sutram', l + 52, t0 + 80, font('fr600', 46), NAVY, ma)
            caps(c, 'SUNDAY EDITION', r - 52, t0 + 76, font('in500', 24), WARM, ma, 0.16, 'right')
            c.drawLine(l + 40, t0 + 108, r - 40, t0 + 108, paint(BRASS, 0.55 * ma, True, 1.6))
    with_alpha(c, a, fn)


# ---------------- the ring of petals behind (the site's .ls-rings) ----------------
def rings(c, x, y, a, t, k=2.7):
    if a <= 0.003:
        return
    def fn():
        p = paint(BRASS, 0.16, True, 1.6)
        for r in (190, 160, 128, 92, 56):
            c.drawCircle(x, y, r * k, p)
        c.save()
        c.translate(x, y)
        c.rotate(0.8 * t)
        for n in range(16):
            c.save()
            c.rotate(n * 22.5)
            q = skia.Path()
            q.moveTo(0, -56 * k)
            q.cubicTo(22 * k, -90 * k, 22 * k, -130 * k, 0, -160 * k)
            q.cubicTo(-22 * k, -130 * k, -22 * k, -90 * k, 0, -56 * k)
            q.close()
            c.drawPath(q, p)
            c.restore()
        c.restore()
    with_alpha(c, a, fn)


def ring_centre(t):
    if t < 6.0:
        return 540.0, CY_OPEN
    if t < T_SHRINK[0]:
        u = ease(clamp((t - 6.0) / 5.8))
        return 540.0, lerp(CY_OPEN, 1040.0, u)
    u = ease(clamp((t - T_SHRINK[0]) / 2.5))
    return 540.0, lerp(1040.0, CY_END, u)


# ---------------- the thread of beads ----------------
def light_x(t):
    b = 0.0
    for k, i in enumerate(PARTS):
        if t >= S[i][0]:
            b = k - 1 + ease(clamp((t - S[i][0]) / 0.9)) if k else 0.0
    return lerp(BEAD_X[0], BEAD_X[-1], b / 7.0), b


def thread(c, t, dy):
    a = ramp(t, T_GROW[1] - 0.2, T_GROW[1] + 0.4) * (1 - ramp(t, S[I_BDAY][0], S[I_BDAY][0] + 0.7))
    if a <= 0.003:
        return
    y = THREAD_Y + dy
    lx, b = light_x(t)
    def fn():
        c.drawLine(BEAD_X[0] - 40, y, BEAD_X[-1] + 40, y, paint(BRASS, 0.5, True, 2.0))
        for k, x in enumerate(BEAD_X):
            u = ramp(t, T_GROW[1] + 0.12 * k, T_GROW[1] + 0.12 * k + 0.4)
            if u <= 0:
                continue
            r = 10.5 * (0.6 + 0.4 * u)
            done = k <= b + 0.02
            c.drawCircle(x, y, r + 3, paint(PAPER, u))
            if done:
                c.drawCircle(x, y, r, paint(GOLD, u))
            else:
                c.drawCircle(x, y, r, paint(PAPER, u))
                c.drawCircle(x, y, r, paint(BRASS, u, True, 2.2))
        glow(c, lx, y, 46, 0.9)
        c.drawCircle(lx, y, 6.5, paint('#FFFFFF', 0.95))
    with_alpha(c, a, fn)


# ---------------- the eight pictures, drawn on the stage ----------------
def p_week(c, lt, a):
    TW_, TH_, G = 158, 138, 18
    for r, row in enumerate((WEEK[:4], WEEK[4:])):
        wrow = len(row) * TW_ + (len(row) - 1) * G
        x0 = 540 - wrow / 2
        y0 = 852 + r * (TH_ + 24)
        for k, (d, wd) in enumerate(row):
            j = r * 4 + k
            u = ease(clamp((lt - (0.5 + 0.2 * j)) / 0.45))
            if u <= 0:
                continue
            fill, ink = DAYC[wd]
            x, y = x0 + k * (TW_ + G), y0 + 18 * (1 - u)
            def fn(x=x, y=y, fill=fill, ink=ink, d=d, wd=wd):
                q = rr(x, y, x + TW_, y + TH_, 18)
                shadow(c, q, 1.0, 8, 5, k=0.06)
                c.drawRRect(q, paint(fill))
                c.drawRRect(q, paint(mixhex(fill, ink, 0.22), 1.0, True, 1.6))
                caps(c, d, x + TW_ / 2, y + 46, font('in500', 26), ink, 0.8, 0.14, 'center')
                text(c, wd, x + TW_ / 2, y + 106, font('fr500i', 46), ink, 1.0, 'center')
            with_alpha(c, a * u, fn)
    text(c, 'An example week', 540, 1220, font('fr400i', 38), WARM, a * ramp(lt, 2.4, 3.0), 'center')


def p_sky(c, lt, a, t):
    cx, cy, R = 540, 1196, 318
    at = lambda day, r: (cx + r * math.cos(math.pi - day / 30 * math.pi), cy - r * math.sin(math.pi - day / 30 * math.pi))
    u = ease(clamp((lt - 0.3) / 1.1))
    def fn():
        p = skia.Path()
        p.addArc(skia.Rect.MakeLTRB(cx - R, cy - R, cx + R, cy + R), 180, 180 * u)
        c.drawPath(p, paint(mixhex(HAIR, WARM, 0.25), 1.0, True, 4))
        for k in range(31):
            if k / 30 > u + 1e-6:
                break
            big = k % 7 == 0
            x1, y1 = at(k, R - (16 if big else 10))
            x2, y2 = at(k, R + (16 if big else 10))
            c.drawLine(x1, y1, x2, y2, paint(WARM, 0.75 if big else 0.45, True, 2.6 if big else 1.8))
        w = ease(clamp((lt - 1.3) / 0.9))
        if w > 0:
            q = skia.Path()
            q.addArc(skia.Rect.MakeLTRB(cx - R, cy - R, cx + R, cy + R), 180, 180 * 7 / 30 * w)
            c.drawPath(q, paint(GOLD, 1.0, True, 11))
        for n, (day, bigd) in enumerate(((3, False), (9, True), (17, False), (24, True))):
            e = ease(clamp((lt - (1.9 + 0.3 * n)) / 0.35))
            if e <= 0:
                continue
            x, y = at(day, R)
            rd = (13 if bigd else 9) * (0.4 + 0.6 * e)
            if bigd:
                glow(c, x, y, 40, 0.8 * e)
            c.drawCircle(x, y, rd + 4, paint(PAPER, e))
            c.drawCircle(x, y, rd, paint(GOLD if bigd else TERRA, e))
        x, y = at(0, R)
        c.drawCircle(x, y, 12, paint(PAPER))
        c.drawCircle(x, y, 9, paint(NAVY))
        f = font('in500', 26)
        caps(c, 'TODAY', cx - R, cy + 58, f, WARM, 1.0, 0.16, 'center')
        caps(c, '30 DAYS', cx + R, cy + 58, f, WARM, ramp(lt, 1.2, 1.6), 0.16, 'center')
        lx, ly = at(4.2, R - 118)
        caps(c, 'THIS WEEK', lx + 40, ly + 10, f, TERRA_DK, ramp(lt, 1.6, 2.2), 0.16, 'center')
    with_alpha(c, a, fn)


def p_lens(c, lt, a):
    r = 140
    cs = [(462, 968, SKYB, 'Jyotish', 'astrology', (-130, -30)), (618, 968, SAGE, 'Vedanta', 'philosophy', (130, -30)),
          (540, 1104, APRI, 'Yoga', 'practice', (0, 120))]
    us = [ease(clamp((lt - (0.3 + 0.28 * j)) / 0.8)) for j in range(3)]
    def fn():
        for (x, y, hexc, _, _, (ox, oy)), u in zip(cs, us):
            if u <= 0:
                continue
            xx, yy = x + ox * (1 - u), y + oy * (1 - u)
            c.drawCircle(xx, yy, r, paint(hexc, 0.17 * u))
            c.drawCircle(xx, yy, r, paint(hexc, 0.9 * u, True, 3.2))
        fn_, fg = font('fr500i', 46), font('in400', 28)
        la = ramp(lt, 1.3, 1.9)
        text(c, 'Jyotish', 300, 940, fn_, NAVY, la, 'right')
        text(c, 'astrology', 300, 980, fg, WARM, la, 'right')
        text(c, 'Vedanta', 780, 940, fn_, NAVY, la)
        text(c, 'philosophy', 780, 980, fg, WARM, la)
        w1, w2 = fn_.measureText('Yoga'), fg.measureText('  practice')
        x0 = 540 - (w1 + w2) / 2
        text(c, 'Yoga', x0, 1296, fn_, NAVY, la)
        text(c, '  practice', x0 + w1, 1296, fg, WARM, la)
        ca = ramp(lt, 2.0, 2.6)
        glow(c, 540, 1012, 90, 0.8 * ca)
        text(c, 'one idea', 540, 1024, font('fr500i', 40), NAVY, ca, 'center')
    with_alpha(c, a, fn)


def tag(c, s, x, y, a, rot=0.0, f=None, ink=TERRA_DK, padx=20.0):
    if a <= 0.003:
        return
    f = f or font('fr500i', 38)
    h = f.getSize() * 1.6
    w = f.measureText(s) + 2 * padx
    def fn():
        c.save()
        c.rotate(rot, x, y)
        q = rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 10)
        shadow(c, q, 1.0, 6, 4, k=0.06)
        c.drawRRect(q, paint(CARD))
        c.drawRRect(q, paint(mixhex(ink, PAPER, 0.55), 1.0, True, 1.6))
        text(c, s, x, y + f.getSize() * 0.33, f, ink, 1.0, 'center')
        c.restore()
    with_alpha(c, a, fn)


def p_lesson(c, lt, a):
    x0, y0, x1, y1 = 350, 820, 730, 1200
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    sq = skia.Path(); sq.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
    dg = skia.Path(); dg.moveTo(x0, y0); dg.lineTo(x1, y1); dg.moveTo(x1, y0); dg.lineTo(x0, y1)
    dm = skia.Path(); dm.moveTo(mx, y0); dm.lineTo(x1, my); dm.lineTo(mx, y1); dm.lineTo(x0, my); dm.close()
    def fn():
        f1 = ramp(lt, 2.0, 2.6)
        if f1 > 0:
            h1 = skia.Path(); h1.moveTo(mx, y0); h1.lineTo((mx + x1) / 2, (y0 + my) / 2); h1.lineTo(mx, my); h1.lineTo((x0 + mx) / 2, (y0 + my) / 2); h1.close()
            h7 = skia.Path(); h7.moveTo(mx, my); h7.lineTo((mx + x1) / 2, (my + y1) / 2); h7.lineTo(mx, y1); h7.lineTo((x0 + mx) / 2, (my + y1) / 2); h7.close()
            c.drawPath(h1, paint(mixhex(TERRA, PAPER, 0.72), f1))
            c.drawPath(h7, paint(mixhex(SAGE, PAPER, 0.68), f1))
        ln = paint(NAVY, 0.82, True, 3.0)
        for path, t0, t1 in ((sq, 0.3, 1.1), (dg, 0.9, 1.6), (dm, 1.4, 2.1)):
            u = ease(clamp((lt - t0) / (t1 - t0)))
            if u > 0:
                c.drawPath(part_of(path, u), ln)
        text(c, '1', mx, (y0 + my) / 2 + 16, font('fr600', 46), NAVY, f1, 'center')
        text(c, '7', mx, (my + y1) / 2 + 16, font('fr600', 46), NAVY, f1, 'center')
    with_alpha(c, a, fn)
    tag(c, 'This week’s lesson', 540, 1262 + 12 * (1 - ramp(lt, 2.6, 3.2)), a * ramp(lt, 2.6, 3.2), -1.5)


def mini_chart(c, x, y, s, a):
    def fn():
        ln = paint(NAVY, 0.8, True, 2.2)
        c.drawRect(skia.Rect.MakeLTRB(x, y, x + s, y + s), ln)
        c.drawLine(x, y, x + s, y + s, ln); c.drawLine(x + s, y, x, y + s, ln)
        p = skia.Path(); p.moveTo(x + s / 2, y); p.lineTo(x + s, y + s / 2); p.lineTo(x + s / 2, y + s); p.lineTo(x, y + s / 2); p.close()
        c.drawPath(p, ln)
        h1 = skia.Path(); h1.moveTo(x + s / 2, y); h1.lineTo(x + 3 * s / 4, y + s / 4); h1.lineTo(x + s / 2, y + s / 2); h1.lineTo(x + s / 4, y + s / 4); h1.close()
        c.drawPath(h1, paint(TERRA, 0.85))
    with_alpha(c, a, fn)


def p_chart(c, lt, a):
    x0, x1, y = 200, 880, 948
    segs = [7, 18, 16, 19]
    gap = 8
    tot = sum(segs)
    span = x1 - x0 - gap * (len(segs) - 1)
    def fn():
        caps(c, 'YOUR LIFE CHAPTERS', x0, y - 30, font('in500', 26), WARM, ramp(lt, 0.2, 0.7), 0.14)
        u = ease(clamp((lt - 0.3) / 1.0))
        x = x0
        nowx = None
        for k, sgm in enumerate(segs):
            w = span * sgm / tot
            vis = clamp((u * (x1 - x0) - (x - x0)) / w)
            if vis > 0:
                c.drawRoundRect(skia.Rect.MakeLTRB(x, y, x + w * vis, y + 26), 13, 13, paint(mixhex(BRASS, PAPER, 0.74)))
                if k == 2:
                    fu = ease(clamp((lt - 1.1) / 0.5))
                    if fu > 0:
                        c.drawRoundRect(skia.Rect.MakeLTRB(x, y, x + w * vis * fu, y + 26), 13, 13, paint(TERRA))
            if k == 2:
                nowx = x + w * 0.4
            x += w + gap
        d = ease(clamp((lt - 1.6) / 0.4))
        if d > 0:
            dy = -40 * (1 - d)
            c.drawCircle(nowx, y + 13 + dy, 19, paint(PAPER, d))
            c.drawCircle(nowx, y + 13 + dy, 14, paint(NAVY, d))
            text(c, 'You are here', nowx, y + 86, font('fr500i', 42), NAVY, ramp(lt, 1.9, 2.4), 'center')
    with_alpha(c, a, fn)
    cu = ease(clamp((lt - 2.4) / 0.7))
    if cu > 0:
        cy0 = 1122 + 30 * (1 - cu)
        def card():
            q = rr(220, cy0, 860, cy0 + 170, 18)
            shadow(c, q, 1.0, 14, 8, k=0.08)
            c.drawRRect(q, paint(CARD))
            c.drawRRect(q, paint(HAIR, 1.0, True, 1.6))
            mini_chart(c, 256, cy0 + 50, 72, 1.0)
            text(c, 'A fact from your chart', 358, cy0 + 72, font('fr500i', 40), NAVY)
            c.drawRoundRect(skia.Rect.MakeLTRB(358, cy0 + 98, 760, cy0 + 112), 7, 7, paint(HAIR))
            c.drawRoundRect(skia.Rect.MakeLTRB(358, cy0 + 126, 680, cy0 + 140), 7, 7, paint(HAIR))
        with_alpha(c, a * cu, card)


MOON_F = [0.18, 0.32, 0.47, 0.62, 0.77, 0.9, 1.0]


def moon(c, x, y, r, f):
    c.drawCircle(x, y, r, paint('#D9DCE2'))
    lit = '#F7E7BC'
    if f >= 0.999:
        c.drawCircle(x, y, r, paint(lit))
    else:
        p = skia.Path()
        p.moveTo(x, y - r)
        p.arcTo(r, r, 0, skia.Path.ArcSize.kSmall_ArcSize, skia.PathDirection.kCW, x, y + r)
        p.arcTo(max(abs(1 - 2 * f) * r, 0.01), r, 0, skia.Path.ArcSize.kSmall_ArcSize,
                skia.PathDirection.kCW if f > 0.5 else skia.PathDirection.kCCW, x, y - r)
        p.close()
        c.drawPath(p, paint(lit))
    c.drawCircle(x, y, r, paint(mixhex(BRASS, PAPER, 0.35), 1.0, True, 2.0))


def p_moon(c, lt, a, t):
    xs = [540 + (k - 3) * 106 for k in range(7)]
    y, r = 1066, 43
    def fn():
        for k, x in enumerate(xs):
            u = ease(clamp((lt - (0.4 + 0.2 * k)) / 0.5))
            if u <= 0:
                continue
            def one(x=x, k=k, u=u):
                if k == 6:
                    glow(c, x, y, 110, 0.85)
                moon(c, x, y + 14 * (1 - u), r, MOON_F[k])
                caps(c, WEEK[k][0], x, y + 92, font('in500', 26), WARM, 1.0, 0.14, 'center')
                tw = 0.55 + 0.45 * math.sin(2.2 * t + 1.7 * k)
                star4(c, x, y - 92, 11, tw)
            with_alpha(c, u, one)
        la = ramp(lt, 2.0, 2.6)
        text(c, 'each day’s star', xs[1], 930, font('fr400i', 34), WARM, la, 'center')
        text(c, 'full Moon', xs[6], 930, font('fr400i', 34), WARM, la, 'center')
    with_alpha(c, a, fn)


FESTS = [('Ekadashi', ['the Moon’s', '11th day'], TERRA, 'diya'), ('Purnima', ['the full', 'Moon'], GOLD, 'moon'),
         ('Sankranti', ['the Sun enters', 'a new sign'], SAGE, 'sun')]


def p_fest(c, lt, a, t):
    cw, ch, gap = 248, 340, 20
    x0 = 540 - (3 * cw + 2 * gap) / 2
    y0 = 862
    for k, (name, gl, hexc, icon) in enumerate(FESTS):
        u = ease(clamp((lt - (0.3 + 0.25 * k)) / 0.55))
        if u <= 0:
            continue
        x, y = x0 + k * (cw + gap), y0 + 26 * (1 - u)
        def fn(x=x, y=y, name=name, gl=gl, hexc=hexc, icon=icon):
            q = rr(x, y, x + cw, y + ch, 18)
            shadow(c, q, 1.0, 12, 7, k=0.07)
            c.drawRRect(q, paint(CARD))
            c.save(); c.clipRRect(q, True)
            c.drawRect(skia.Rect.MakeLTRB(x, y, x + cw, y + 12), paint(hexc))
            c.restore()
            c.drawRRect(q, paint(HAIR, 1.0, True, 1.6))
            ix, iy = x + cw / 2, y + 120
            if icon == 'diya':
                diya(c, ix - 8, iy + 26, 0.92, 1.0, t)
            elif icon == 'moon':
                glow(c, ix, iy, 80, 0.9)
                c.drawCircle(ix, iy, 36, paint('#F7E7BC'))
                c.drawCircle(ix, iy, 36, paint(BRASS, 0.8, True, 2.2))
            else:
                glow(c, ix, iy, 70, 0.6)
                for n in range(8):
                    th = n * math.pi / 4
                    c.drawLine(ix + 32 * math.cos(th), iy + 32 * math.sin(th), ix + 46 * math.cos(th), iy + 46 * math.sin(th), paint(GOLD, 1.0, True, 4))
                c.drawCircle(ix, iy, 23, paint(GOLD))
            text(c, name, x + cw / 2, y + 226, font('fr500i', 46), NAVY, 1.0, 'center')
            for j, ln in enumerate(gl):
                text(c, ln, x + cw / 2, y + 272 + 36 * j, font('in400', 30), WARM, 1.0, 'center')
        with_alpha(c, a * u, fn)


def _deva_words():
    f = ImageFont.truetype(os.path.join(FD, 'noto-serif-devanagari-500.ttf'), 78, layout_engine=ImageFont.Layout.RAQM)
    out = []
    for w in 'कर्मण्येवाधिकारस्ते मा फलेषु कदाचन'.split():
        l, t_, r, b = f.getbbox(w, anchor='ls')
        pad = 8
        im = Image.new('RGBA', (r - l + 2 * pad, b - t_ + 2 * pad), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((pad - l, pad - t_), w, font=f, fill=(0x1E, 0x2A, 0x44, 255), anchor='ls')
        img = skia.Image.fromarray(np.ascontiguousarray(np.array(im)), colorType=skia.kRGBA_8888_ColorType)
        out.append(dict(img=img, x_off=l - pad, y_off=t_ - pad, adv=f.getlength(w)))
    space = f.getlength(' ')
    return out, space


DEVA, DEVA_SP = _deva_words()


def p_verse(c, lt, a):
    lines = [[0], [1, 2, 3]]
    ys = [956, 1052]
    def fn():
        j = 0
        for ln, yb in zip(lines, ys):
            wtot = sum(DEVA[k]['adv'] for k in ln) + DEVA_SP * (len(ln) - 1)
            x = 540 - wtot / 2
            for k in ln:
                u = ease(clamp((lt - (0.3 + 0.4 * j)) / 0.5))
                d = DEVA[k]
                if u > 0:
                    p = skia.Paint(AntiAlias=True)
                    p.setAlphaf(u)
                    c.drawImage(d['img'], x + d['x_off'], yb + d['y_off'] + 10 * (1 - u), skia.SamplingOptions(skia.FilterMode.kLinear), p)
                x += d['adv'] + DEVA_SP
                j += 1
        ra = ramp(lt, 1.7, 2.2)
        c.drawLine(408, 1104, 510, 1104, paint(BRASS, 0.7 * ra, True, 1.6))
        c.drawLine(570, 1104, 672, 1104, paint(BRASS, 0.7 * ra, True, 1.6))
        if ra > 0:
            c.drawPath(drop(540, 1118, 30), paint(mixhex(GOLD, '#E8742A', 0.35), ra))
        ea = ramp(lt, 2.0, 2.7)
        f = font('fr500i', 52)
        text(c, 'Your right is to the work,', 540, 1188, f, NAVY, ea, 'center')
        text(c, 'never to its fruits.', 540, 1252, f, NAVY, ea, 'center')
        text(c, 'Bhagavad Gita 2.47', 540, 1312, font('in400', 30), WARM, ramp(lt, 2.6, 3.2), 'center')
    with_alpha(c, a, fn)


def p_bday(c, lt, a, t):
    l, t0, r, b = STAGE
    def fn():
        for ins, wdt in ((26, 3.0), (36, 1.4)):
            p = skia.Path()
            p.addRRect(rr(l + ins, t0 + ins + 108, r - ins, b - ins, 10))
            u = ease(clamp((lt - 0.2) / 1.2))
            c.drawPath(part_of(p, u), paint(GOLD, 0.95, True, wdt))
        diya(c, 520, 1060, 2.2, ramp(lt, 0.3, 0.9), t)
        for k, (dx, dy, s) in enumerate(((-190, -150, 14), (200, -170, 11), (-230, 10, 9), (240, -20, 13), (-120, -205, 9), (130, -210, 10))):
            star4(c, 540 + dx, 1000 + dy, s, ramp(lt, 0.8 + 0.15 * k, 1.2 + 0.15 * k) * (0.55 + 0.45 * math.sin(2.4 * t + k)))
        text(c, 'Birthday edition', 540, 1226, font('fr500i', 58), NAVY, ramp(lt, 1.0, 1.6), 'center')
    with_alpha(c, a, fn)


def p_join(c, lt, a, t):
    done = ramp(lt, 4.3, 4.8)
    fa = 1 - done
    def form():
        q = rr(180, 900, 900, 1000, 16)
        c.drawRRect(q, paint(CARD))
        c.drawRRect(q, paint(mixhex(HAIR, NAVY, 0.15), 1.0, True, 2.0))
        addr = 'you@email.com'
        n = int(len(addr) * clamp((lt - 0.5) / 1.5))
        f = font('in400', 40)
        if n == 0:
            text(c, 'you@email.com', 212, 964, f, mixhex(HAIR, WARM, 0.4), 1.0)
        else:
            text(c, addr[:n], 212, 964, f, NAVY, 1.0)
        if 0.5 <= lt < 2.6 and (int(lt * 2.4) % 2 == 0):
            cx_ = 212 + f.measureText(addr[:n]) + 4
            c.drawLine(cx_, 926, cx_, 974, paint(NAVY, 0.9, True, 2.4))
        tk = ease(clamp((lt - 2.6) / 0.35))
        bq = rr(180, 1036, 228, 1084, 9)
        c.drawRRect(bq, paint(TERRA_DK if tk > 0.5 else CARD))
        c.drawRRect(bq, paint(TERRA_DK if tk > 0 else NAVY, 1.0, True, 2.4))
        if tk > 0:
            ck = skia.Path(); ck.moveTo(191, 1060); ck.lineTo(201, 1071); ck.lineTo(218, 1048)
            c.drawPath(part_of(ck, tk), paint('#FFFFFF', 1.0, True, 5))
        fc = font('in400', 30)
        text(c, 'Yes, add me to the free Sutram Letter by', 252, 1060, fc, SLATE)
        text(c, 'email. I can unsubscribe any time.', 252, 1100, fc, SLATE)
        pr = ramp(lt, 3.6, 3.75) * (1 - ramp(lt, 3.85, 4.05))
        s = 1 - 0.035 * pr
        c.save()
        c.translate(540, 1196); c.scale(s, s); c.translate(-540, -1196)
        bt = rr(180, 1148, 900, 1244, 48)
        shadow(c, bt, 1.0 - pr, 12, 8, k=0.1)
        c.drawRRect(bt, paint(mixhex(TERRA_DK, NAVY, 0.15 * pr)))
        text(c, 'Get the free Letter', 540, 1210, font('in500', 40), '#FFFFFF', 1.0, 'center')
        c.restore()
    with_alpha(c, a * fa, form)
    if done > 0:
        def ok():
            u = ease(done)
            glow(c, 540, 980, 120, 0.8)
            c.drawCircle(540, 980, 48 * (0.7 + 0.3 * u), paint(GOLD))
            ck = skia.Path(); ck.moveTo(518, 980); ck.lineTo(534, 996); ck.lineTo(564, 964)
            c.drawPath(part_of(ck, ease(ramp(lt, 4.6, 5.0))), paint('#FFFFFF', 1.0, True, 7))
            text(c, 'You’re in.', 540, 1130, font('fr500i', 66), NAVY, 1.0, 'center')
            text(c, 'Your first Letter is on its way.', 540, 1196, font('in400', 40), SLATE, 1.0, 'center')
        with_alpha(c, a * done, ok)


INDEX = ['Your week', 'The sky this week', 'Through the lens', 'The lesson', 'From your chart']


def p_index(c, lt, a):
    """the Letter's own index box ('In this letter'), the five readings and the extras"""
    def fn():
        caps(c, 'IN THIS LETTER', 200, 828, font('in500', 26), WARM, 1.0, 0.16)
        for k, s in enumerate(INDEX):
            u = ease(clamp((lt - 0.12 * k) / 0.35))
            y = 906 + 64 * k + 10 * (1 - u)
            text(c, str(k + 1), 200, y, font('in500', 32), TERRA, u)
            text(c, s, 250, y, font('fr500i', 44), NAVY, u)
        text(c, 'More, if you want it', 250, 906 + 64 * 5 + 6, font('fr400i', 36), WARM, ramp(lt, 0.7, 1.1))
    with_alpha(c, a, fn)


PICS = {I_WEEK: p_week, I_SKY: p_sky, I_LENS: p_lens, I_LESSON: p_lesson, I_CHART: p_chart, I_MOON: p_moon, I_FEST: p_fest,
        I_VERSE: p_verse, I_BDAY: p_bday, I_JOIN: p_join}
NEEDS_T = {I_SKY, I_MOON, I_FEST, I_BDAY, I_JOIN}


def pictures(c, t, dy):
    """the picture of the current part inside the letter: the next one slides in from the right while the last slides
    out to the left, so the letter is never empty between parts"""
    l, t0, r, b = STAGE

    def draw(fn, lt, a, dx, need_t):
        c.save()
        c.translate(dx, dy)
        c.clipRRect(rr(l + 2 - dx, t0 + 112, r - 2 - dx, b - 2, 14), True)
        if need_t:
            fn(c, lt, a, t)
        else:
            fn(c, lt, a)
        c.restore()

    s0, s1 = T_GROW[1] - 0.2, S[I_ARRIVE][1]           # the Letter's index, before the first part
    if s0 <= t < s1 + 0.25:
        a = ramp(t, s0, s0 + 0.5) * (1 - ramp(t, s1 - 0.3, s1 + 0.25))
        draw(p_index, t - s0, a, -70 * ease(clamp((t - (s1 - 0.3)) / 0.55)), False)
    for i, fn in PICS.items():
        s0, s1 = S[i]
        tail = 0.0 if i == I_JOIN else 0.25            # the last picture leaves before the letter folds away
        e0 = s0 - 0.35
        if not (e0 <= t < s1 + tail):
            continue
        a = ramp(t, e0, s0 + 0.4) * (1 - ramp(t, s1 - 0.3, s1 + tail))
        if a <= 0.003:
            continue
        dx = 70 * (1 - ease(clamp((t - e0) / 0.75))) - 70 * ease(clamp((t - (s1 - 0.3)) / (0.3 + tail)))
        draw(fn, t - s0 + 0.3, a, dx, i in NEEDS_T)


# ---------------- the opening and the end ----------------
def open_text(c, t):
    a = sa(t, I_OPEN)
    if a <= 0:
        return
    text(c, 'Know yourself · The Sunday Letter', MX, 300, font('in500', 32), TERRA, a)
    f = font('fr600', 92)
    for k, ln in enumerate(fit(['Every Sunday,', 'a letter about you'], f)):
        text(c, ln, MX, 432 + k * 102, f, NAVY, a)
    f = font('fr400i', 48)
    for k, ln in enumerate(fit(['One calm email to start your week,', 'with one old idea to carry.'], f)):
        text(c, ln, MX, 632 + k * 60, f, SLATE, a)
    text(c, 'What you get', MX, 1296, font('in500', 30), TERRA, a)
    f = font('fr500i', 54)
    for k, ln in enumerate(fit(['Your week, read from', 'your own birth chart'], f)):
        text(c, ln, MX, 1360 + k * 64, f, NAVY, a)
    text(c, 'Free · every Sunday, 9 AM ET', MX, 1494, font('in400', 34), SLATE, a)


def end_text(c, t):
    s0 = S[I_END][0]
    a1 = ramp(t, s0 + 3.5, s0 + 4.3)
    f = font('fr500i', 64)
    for k, ln in enumerate(fit(['Know yourself,', 'one Sunday at a time.'], f)):
        text(c, ln, 540, 352 + k * 80, f, NAVY, a1, 'center')
    a2 = ramp(t, s0 + 3.8, s0 + 4.6)
    text(c, 'The Sunday Letter', 540, 1150, font('fr600', 92), NAVY, a2, 'center')
    a3 = ramp(t, s0 + 4.1, s0 + 4.9)
    text(c, 'sutram.ca/newsletter', 540, 1238, font('in500', 56), ORANGE_DK, a3, 'center')
    text(c, 'Free · every Sunday, 9 AM ET', 540, 1304, font('in400', 36), SLATE, a3, 'center')


def header_text(c, t):
    for i, (k, h, bd) in HEADS.items():
        if not (S[i][0] <= t < S[i][1]):
            continue
        kicker(c, t, i, k)
        yh = head(c, t, i, h)
        body(c, t, i, bd, yh + 100)


# ---------------- one frame ----------------
SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    c.clear(skia.Color(*BG))
    # light and the ring of petals
    rx, ry = ring_centre(t)
    on_stage = T_GROW[0] <= t < T_SINK[0]
    glow(c, rx, ry, 640, 0.42)
    rings(c, rx, ry, 1.0, t)
    cy = env_cy(t)
    ea = env_alpha(t)
    k = flap_k(t)
    rect, front, full = letter_state(t)
    la = 1.0
    if k < 0:                                         # the open flap stands behind everything
        env_flap(c, cy, ea, k)
    env_back(c, cy, ea)
    if not front:
        draw_letter(c, rect, la, full, t)
    env_pocket(c, cy, ea)
    if k >= 0:
        env_flap(c, cy, ea, k)
    # the seal: whole on the opening, breaking at T_SEAL, back at T_RESEAL
    L_, T_, R_, B_ = env_geo(cy)
    sx, sy = 540, T_ + 0.62 * ENV_H * max(k, 0) - 14
    if t < T_SEAL[1]:
        br = ease(clamp((t - T_SEAL[0]) / (T_SEAL[1] - T_SEAL[0])))
        g = 0.55 + 0.25 * math.sin(2.0 * t) if t < T_SEAL[0] else 0.8 * (1 - br)
        if br <= 0:
            seal(c, sx, sy, 58, ea, t, g)
        else:
            for side in (-1, 1):
                c.save()
                clip = skia.Rect.MakeLTRB(sx - 80, sy - 80, sx, sy + 80) if side < 0 else skia.Rect.MakeLTRB(sx, sy - 80, sx + 80, sy + 80)
                c.translate(side * 22 * br, 30 * br ** 1.6)
                c.rotate(side * 14 * br, sx, sy)
                c.clipRect(clip, True)
                seal(c, sx, sy, 58, ea * (1 - ease(clamp((br - 0.35) / 0.65))), t, g * 0.5)
                c.restore()
    elif t >= T_RESEAL[0]:
        u = ease(clamp((t - T_RESEAL[0]) / (T_RESEAL[1] - T_RESEAL[0])))
        c.save()
        sc = 1.25 - 0.25 * u
        c.translate(sx, sy); c.scale(sc, sc); c.translate(-sx, -sy)
        seal(c, sx, sy, 58, u, t, 0.9 * u * (0.7 + 0.3 * math.sin(2.0 * t)))
        c.restore()
    if front:
        draw_letter(c, rect, la, full, t)
    if on_stage:
        dy = float_dy(t)
        pictures(c, t, dy)
        thread(c, t, dy)
    open_text(c, t)
    header_text(c, t)
    end_text(c, t)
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
               '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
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


def bell(sr, dur=4.5, f0=138.59 * 4, peak=0.17):
    """a soft temple bell on the drone's Sa (tanpura.py: Sa = 138.59 Hz, C#3), two octaves up"""
    t = np.arange(int(sr * dur)) / sr
    y = np.zeros_like(t)
    for m, amp, dec in ((1.0, 1.0, 3.0), (2.0, 0.40, 1.9), (2.76, 0.28, 1.3), (4.07, 0.16, 0.8), (5.4, 0.09, 0.5)):
        y += amp * np.sin(2 * np.pi * f0 * m * t) * np.exp(-t / dec)
    y *= np.minimum(1.0, t / 0.005)
    return peak * y / np.max(np.abs(y))


def add_bells(path):
    with wave.open(path, 'rb') as w:
        sr, nch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64).reshape(-1, nch) / 32767
    for t0 in BELLS:
        b = bell(sr)
        i0 = int(t0 * sr)
        i1 = min(len(x), i0 + len(b))
        for ch in range(nch):
            x[i0:i1, ch] += b[: i1 - i0] * (1.0 if ch == 0 else 0.96)
    x = np.clip(x, -0.95, 0.95)
    with wave.open(path, 'wb') as w:
        w.setnchannels(nch); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    print('bells at', BELLS, 'peak dBFS', round(20 * np.log10(np.max(np.abs(x))), 1))


def build(only=None):
    """scenes, then join, drone and bells, mux into posts/<ID>/<ID>-1.mp4, an X copy at 720x1280 and the cover still"""
    from tanpura import drone
    scenes(only=only)
    out = os.path.join(REPO, 'posts', ID)
    os.makedirs(out, exist_ok=True)
    run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
    run('-f', 'concat', '-safe', '0', '-i', WORK + '/scenes/list.txt', '-c', 'copy', WORK + '/video.tmp.mp4')
    os.replace(WORK + '/video.tmp.mp4', WORK + '/video.mp4')
    drone(TOTAL, WORK + '/drone.wav')
    add_bells(WORK + '/drone.wav')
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
    elif sys.argv[1] == 'rebuild':                             # rebuild 3 7: render only those scenes again, then join
        build(only=[int(x) for x in sys.argv[2:]])
    else:
        scenes()
