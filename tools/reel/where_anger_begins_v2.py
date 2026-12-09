"""Sutram Reel: "Where does anger begin?", remade. Same staircase, with the teaching first and the watching after it.

Asked by Sumant, Wed 9 Dec 2026 8:39 AM Toronto: "for anger video, maybe start with little more teaching, add teachings of
lets say krishnamurthi, ramana maharshi etc. mention role clearly of ahamkara etc. Wrong identifying and non observance.
And power of observance. I like the astrology angle here." The ten beats were shown to him on the Koham Video List page
(the lesson's five parts) and he answered at 11:43 AM: "everything is perfect lets go ahead and schedule everything all
the videos as well". His 9:50 AM rule shapes the opening: the topic in plain words, and at the bottom what you learn
about your chart; then each explanation under a plain label. One beat is added to the ten: "In psychology".

The course brief's rules hold on every line (plan/koham_course_brief.txt): no body part or chakra beside a graha, no
prediction, every Sanskrit word explained where it first appears, no "not this, but that" sentence, no dashes.

Sources, each opened on 9 Dec 2026:
- The I-maker: Bhagavad Gita 3.27 (holy-bhagavad-gita.org/chapter/3/verse/27: bewildered by the ego, one thinks "I am
  the doer"); Yoga Sutra 2.6 (wisdomlib, Rama Prasada: asmita is the seer taken to be one with the instrument of seeing);
  Vivekachudamani 93 to 94 (wisdomlib: the ego is the inner organ identifying with this body as one's own self).
- The eight steps and the other road: Bhagavad Gita 2.62 to 2.65 (holy-bhagavad-gita.org; wisdomlib).
- Psychology: Brad J. Bushman, "Does venting anger feed or extinguish the flame?", Personality and Social Psychology
  Bulletin 28(6), 724 to 731, June 2002 (public.websites.umich.edu/~bbushman/PSPB02.pdf): 600 students were angered; the
  group that thought about the person while hitting a punching bag felt angrier than the group that thought about fitness
  and the group that sat quietly for two minutes.
- J. Krishnamurti on anger: Madras 1971, Talk 2, and Rajghat 1967, Talk 2 (kfoundation.org/?p=8173). In our words.
- Ramana Maharshi, Who am I? (archive.arunachala.org/docs/who-ai): to whom has this thought come, to me, who am I; the
  I-thought is the first of all thoughts. In our words.
- Kashmir Shaivism: Spanda Karika 1.22 (Jaideva Singh, bhagavadgitausa.com/Spandakarikas.htm): spanda stands firm in
  extreme anger, extreme joy, an impasse, or running for life. In our words.
- The chart: Brihat Parashara Hora Shastra 3.12 to 3.13 (the Sun the soul, the Moon the mind), 3.20 (fire is governed by
  Mars) and 3.25 (Mars "given to anger"), Santhanam's translation at archive.org; Brihat Jataka 2.1 (Venus desire).
  Which graha stands on which step is Sutram's reading and is marked so on screen.
The last question is Sutram's draft; Lesson 6's own mirror question takes its place once that lesson is written.
No chart of any person and no engine value.

    python3 tools/reel/where_anger_begins_v2.py stills 3 12 ...   look at every still at full size first
    python3 tools/reel/where_anger_begins_v2.py build             scenes, concat, drone, mux into posts/<ID>/
"""
import math, os, shutil, subprocess, sys
import skia

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seven_grahas_one_life as M
from seven_grahas_one_life import (W, H, FPS, MX, TW, BG, BGH, NAVY, SLATE, WARM, TERRA, TERRA_DK, ORANGE_DK, GOLD, GOLD_LT,
                                   font, col, paint, clamp, ease, ramp, lerp, text, block, Cut, with_alpha, person,
                                   mixhex, trio, part_of)
from where_anger_begins import STEPS, SX, STOP, SGROUND, SW, FIG_K, POSES, POSE_OF, stairs, thing, fallen, lamp, gpearl

REPO = M.REPO
ID = 'where-anger-begins'
WORK = f'/tmp/reel/{ID}-v2'
PAPER = '#FFFAF0'
CALM = M.L_BODY
HOT = STEPS[3]['P']                                    # the red of step four
WATCH = trio('#6F7F9A', 0.74, 0.40)                    # the observer who steps out to fight the anger
MOONC, VENUSC, MARSC, MERCC, SUNC = '#8B97A8', '#C79AB4', '#C2643A', '#6C8F6A', '#D5873A'

# ---------------- scene timing: one idea a scene ----------------
S = [(0, 6.5), (6.5, 17.0), (17.0, 27.5), (27.5, 49.5), (49.5, 59.5), (59.5, 70.5), (70.5, 81.5), (81.5, 92.0), (92.0, 103.0),
     (103.0, 116.5), (116.5, 125.0), (125.0, 131.5)]
TOTAL = S[-1][1]
I_OPEN, I_FIRE, I_TWO, I_STEPS, I_PSY, I_JK, I_RM, I_KS, I_LAMP, I_CHART, I_ASK, I_END = range(12)
STEP_T0, STEP_LEN = 1.8, 2.1                           # the walk down the eight steps
SHORT = ['thinking of it', 'clinging', 'wanting', 'anger', 'fog', 'memory goes', 'reason goes', 'the fall']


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


def kicker(c, t, i, s):
    text(c, s, MX, 258 + slide(t, i, 0.0), font('in500', 32), TERRA, sa(t, i, 0.0))


def head(c, t, i, s, y=352, delay=0.15):
    f = font('fr500i', 76)
    ls = fit(s if isinstance(s, list) else [s], f)
    return block(c, ls, MX, y + slide(t, i, delay), f, NAVY, sa(t, i, delay), 88)


def body(c, t, i, s, y, delay=0.5, hexc=SLATE):
    f = font('in400', 44)
    return block(c, fit(s, f), MX, y + slide(t, i, delay), f, hexc, sa(t, i, delay), 60)


def accent(c, t, i, s, y, delay):
    f = font('fr500i', 46)
    return block(c, fit(s if isinstance(s, list) else [s], f), MX, y + slide(t, i, delay), f, TERRA_DK, sa(t, i, delay), 58)


def source(c, t, i, s, delay=1.8):
    f = font('in400', 28)
    fit([s], f)
    text(c, s, MX, 1508, f, WARM, sa(t, i, delay) * 0.95)


# ---------------- small parts ----------------
def glow(c, x, y, r, a, hexc=GOLD_LT):
    if a <= 0.003:
        return
    sh = skia.Paint(AntiAlias=True)
    sh.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col(hexc, a), col(hexc, 0.0)]))
    c.drawCircle(x, y, r, sh)


def flame(c, x, y, h, a, t, flick=1.0):
    """a cut-paper flame standing on (x, y), h tall"""
    if a <= 0.003 or h < 3:
        return
    w = h * 0.46
    sway = flick * (0.10 * math.sin(7.0 * t) + 0.05 * math.sin(11.3 * t + 1.0)) * h

    def shape(hh, ww, sw):
        p = skia.Path()
        p.moveTo(x, y)
        p.cubicTo(x - ww, y - hh * 0.10, x - ww * 0.95, y - hh * 0.55, x + sw, y - hh)
        p.cubicTo(x + ww * 0.75, y - hh * 0.60, x + ww, y - hh * 0.12, x, y)
        p.close()
        return p

    def fn():
        Cut().add(shape(h, w, sway)).draw(c, mixhex(MARSC, '#E8742A', 0.3), 4.0)
        Cut().add(shape(h * 0.56, w * 0.54, sway * 0.5)).draw(c, mixhex(GOLD, '#F6C453', 0.5), 0)
    with_alpha(c, a, fn)


def heat_waves(c, x, y, lt, a, hexc):
    """three short waves of heat rising off the head"""
    if a <= 0.003:
        return
    for j in range(3):
        x0 = x - 30 + 30 * j
        ph = (lt * 0.9 + j * 0.3) % 1.0
        y0 = y - 34 * ph
        w = skia.Path()
        w.moveTo(x0, y0)
        w.cubicTo(x0 - 9, y0 - 12, x0 + 9, y0 - 22, x0, y0 - 34)
        c.drawPath(w, paint(hexc, a * math.sin(math.pi * ph) * 0.9, True, 4))


def tag(c, s, x, y, a, rot=0.0, f=None, ink=TERRA_DK, padx=18.0):
    """a paper label in the picture"""
    if a <= 0.003:
        return
    f = f or font('fr500i', 38)
    h = f.getSize() * 1.58
    w = f.measureText(s) + 2 * padx

    def fn():
        c.save()
        c.rotate(rot, x, y)
        Cut().rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 9).draw(c, PAPER, 3.0)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2), 9, 9),
                    paint(mixhex(ink, BGH, 0.55), 1.0, True, 1.6))
        text(c, s, x, y + f.getSize() * 0.33, f, ink, 1.0, 'center')
        c.restore()
    with_alpha(c, a, fn)


BASE = dict(k=1.0, lean=0.0, legs=(4, 0, -4, 0), near=(6, 8), far=(-8, 4), head_tilt=0.0)


def mixpose(p0, p1, u):
    p0, p1 = {**BASE, **p0}, {**BASE, **p1}
    out = {}
    for key in BASE:
        a_, b_ = p0[key], p1[key]
        out[key] = tuple(lerp(x, y, u) for x, y in zip(a_, b_)) if isinstance(a_, tuple) else lerp(a_, b_, u)
    return out


def mixpal(P0, P1, u):
    return {k: mixhex(P0[k], P1[k], u) for k in ('pale', 'mid', 'dark')}


FX, FY, FK = 400, 1236, 1.36                           # where the large figure stands, and its size
POINT = dict(k=1.0, lean=4.0, legs=(10, 0, -8, 4), near=(84, 92), far=(-10, 8), head_tilt=2.0)


def big(c, t, P, pose, a, x=FX, y=FY, k=FK, flip=False):
    """the large figure, feet at (x, y); returns the points it is built from, on the screen"""
    out = {}

    def fn():
        c.save()
        c.translate(x, y)
        c.scale(-k if flip else k, k)
        out.update(person(c, P, t, **pose))
        c.restore()
    with_alpha(c, max(a, 0.004), fn)
    sgn = -1 if flip else 1
    return {key: (x + sgn * v[0] * k, y + v[1] * k) for key, v in out.items() if isinstance(v, tuple)}


def ground(c, a, y=FY, P=CALM):
    def fn():
        Cut().rrect(540 - 300, y, 540 + 300, y + 34, 8).draw(c, P['pale'], 3.0)
        c.drawLine(540 - 290, y + 10, 540 + 290, y + 10, paint(P['mid'], 0.9, True, 3.4))
    with_alpha(c, a, fn)


def under_label(c, a, word, tail, y=FY + 100, pearl=None):
    """one word under the picture, with a short plain gloss beside it"""
    if a <= 0.003:
        return
    f1, f2 = font('fr500i', 52), font('in400', 30)
    w1, w2 = f1.measureText(word), f2.measureText(tail)
    pw = 46 if pearl else 0
    x = 540 - (pw + w1 + w2) / 2
    if pearl:
        gpearl(c, x + 16, y - 16, pearl, 16, a)
    text(c, word, x + pw, y, f1, NAVY, a)
    text(c, tail, x + pw + w1, y, f2, WARM, a)


def framed(c, k, gy, fn):
    """draw staircase-space things at scale k about x=540, with the staircase's ground on y=gy"""
    c.save()
    c.translate(540, gy)
    c.scale(k, k)
    c.translate(-540, -SGROUND)
    fn()
    c.restore()


def fpt(k, gy, x, y):
    return (540 + (x - 540) * k, gy + (y - SGROUND) * k)


def fig_at(c, x, y, t, P, pose, a, k=FIG_K):
    def fn():
        c.save()
        c.translate(x, y)
        c.scale(k, k)
        person(c, P, t, **pose)
        c.restore()
    with_alpha(c, a, fn)


def lamp_on_one(c, t, a, calm_fig=True):
    """step one with a lamp on it and its light, and a calm figure beside the lamp (staircase space)"""
    lx, ly = SX[0] + 16, STOP[0] - 15
    glow(c, lx + 30, ly - 20, 250, a * (0.62 + 0.08 * math.sin(1.7 * t)))
    if calm_fig:
        fig_at(c, SX[0] - 26, STOP[0], t, CALM, POSES['stand'](t), a)
    lamp(c, lx, ly, 1.0, a, 0.78)


# ---------------- the pictures ----------------
OPEN_K, OPEN_GY = 0.80, 1296


def draw_open(c, t):
    a = sa(t, I_OPEN)
    if a <= 0:
        return

    def fn():
        stairs(c, a)
        fig_at(c, SX[0], STOP[0], t, STEPS[0]['P'], POSES['dwell'](t), a)
        hop = skia.Path()                              # the road the thing leads down, one hop a step
        x0, y0 = SX[1] + 34, STOP[0] - 108
        hop.moveTo(x0, y0)
        for k in range(2, 8):
            x1, y1 = SX[k] + 34, STOP[k - 1] - 108
            hop.cubicTo(x0 + 30, y0 - 26, x1 - 26, y1 - 60, x1, y1)
            x0, y0 = x1, y1
        u = ramp(t, 0.9, 4.2)
        if u > 0:
            c.drawPath(part_of(hop, u), paint(GOLD, a * 0.85, True, 3.4, dash=[2, 13]))
        thing(c, SX[1] + 34, STOP[0] - 108 + 5 * math.sin(1.7 * t), 12, a, t)
    framed(c, OPEN_K, OPEN_GY, fn)


STAMPS = [('my plan', 292, -150, -5), ('my name', 340, -22, 4), ('my way', 284, 106, -4)]


def draw_fire(c, t):
    """something happens and heat rises; then the I-maker stamps it as mine"""
    i = I_FIRE
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    if a <= 0.003:
        return
    lt = t - s0
    heat = ramp(lt, 1.0, 2.4)
    own = ramp(lt, 3.6, 5.6)
    ground(c, a)
    pts = big(c, t, mixpal(CALM, HOT, 0.3 * own), mixpose(POSES['stand'](t), POSES['anger'](t), 0.5 * own), a)
    hx, hy = pts['heart']
    flame(c, hx + 8, hy + 46, 84 * (0.3 + 0.7 * heat), a * ramp(lt, 0.9, 1.5), t)
    heat_waves(c, pts['top'][0] + 8, pts['top'][1] - 22, lt, a * heat * 0.85, HOT['mid'])
    for j, (s, dx, dy, rot) in enumerate(STAMPS):
        u = ramp(lt, 3.6 + 0.65 * j, 4.1 + 0.65 * j)
        if u > 0:
            tx, ty = hx + dx, hy + dy - 16 * (1 - u)
            c.drawLine(hx + 34, hy + 16, tx - 74, ty, paint(GOLD, a * u * 0.85, True, 3, dash=[2, 11]))
            tag(c, s, tx, ty, a * u, rot)
    under_label(c, a * ramp(lt, 6.6, 7.4), 'Mars', '  the fire in your chart', pearl=MARSC)


def draw_two(c, t):
    """the heat is one thing; "I am angry" is a second thing, added; then the two are taken as one"""
    i = I_TWO
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    if a <= 0.003:
        return
    lt = t - s0
    lab = ramp(lt, 1.2, 2.0)
    tg = ramp(lt, 3.4, 4.2)
    one = ramp(lt, 5.4, 7.6)
    ground(c, a)
    pts = big(c, t, mixpal(CALM, HOT, one), mixpose(POSES['stand'](t), POSES['anger'](t), one), a)
    hx, hy = pts['heart']
    flame(c, hx + 8, hy + 46, 80 + 10 * one, a, t)
    heat_waves(c, pts['top'][0] + 8, pts['top'][1] - 22, lt, a * one * 0.85, HOT['mid'])
    la = a * lab * (1 - one)                           # one thing: the heat
    if la > 0.003:
        c.drawLine(hx + 46, hy + 14, hx + 148, hy + 14, paint(WARM, la, True, 2.6))
        text(c, 'heat', hx + 164, hy + 28, font('fr500i', 48), HOT['dark'], la)
    if tg > 0:                                         # a second thing: the words, tied on
        tx, ty = hx + 290, hy - 176 - 16 * (1 - tg)
        hd = pts['head']
        th = skia.Path()
        th.moveTo(tx - 96, ty + 18)
        th.cubicTo(tx - 150, ty + 56, hd[0] + 110, hd[1] + 40, hd[0] + 34, hd[1] + 6)
        c.drawPath(part_of(th, ramp(lt, 4.0, 5.2)), paint(GOLD, a * 0.9, True, 3.2, dash=[2, 11]))
        tag(c, '“I am angry”', tx, ty, a * tg, -4)


def draw_steps(c, t):
    """unwatched, it runs by itself: one figure walks down all eight steps"""
    i = I_STEPS
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    if a <= 0.003:
        return
    lt = t - s0
    kf = clamp((lt - STEP_T0) / STEP_LEN, 0, 7.999)
    k = int(kf)
    fr = kf - k
    end = STEP_T0 + 8 * STEP_LEN
    reached = set(range(k + 1)) if lt >= STEP_T0 else set()
    g4 = ramp(lt, end + 0.2, end + 0.9) * (0.6 + 0.35 * math.sin(4.0 * t))
    stairs(c, a, lit=reached if lt < end else {3}, glow={3: g4})
    hop = ramp(fr, 1 - 0.5 / STEP_LEN, 1.0) if (k < 7 and lt >= STEP_T0) else 0.0
    k2 = min(k + 1, 7)
    x = lerp(SX[k], SX[k2], ease(hop))
    y = lerp(STOP[k], STOP[k2], ease(hop)) - 44 * math.sin(math.pi * hop)
    P = mixpal(STEPS[k]['P'], STEPS[k2]['P'], hop)
    fa = a * (1.0 if lt < end else 1 - 0.55 * ramp(lt, end + 0.2, end + 0.9))
    if k == 7:
        def fn():
            c.save()
            c.translate(SX[7] - 26, STOP[7])
            c.scale(FIG_K * 1.12, FIG_K * 1.12)
            fallen(c, STEPS[7]['P'], t)
            c.restore()
        fig_at(c, SX[7], STOP[7], t, STEPS[7]['P'], POSES['lurch'](t), fa * (1 - ramp(fr, 0.0, 0.12)))
        with_alpha(c, fa * ramp(fr, 0.0, 0.12), fn)
    else:
        nxt = POSES['lurch'](t) if k2 == 7 else POSES[POSE_OF[k2]](t)
        pose = mixpose(POSES[POSE_OF[k]](t), nxt, hop) if lt >= STEP_T0 else POSES['stand'](t)
        fig_at(c, x, y, t, P if lt >= STEP_T0 else CALM, pose, fa)
    # the thing the mind is on leads the way, until the wall of step four
    ta = a * ramp(lt, 0.8, 1.6) * (1 - ramp(kf, 3.15, 3.7))
    thing(c, x + 92, y - 108 + 5 * math.sin(1.7 * t), 12, ta, t)
    if lt >= end:
        text(c, 'anger', SX[3], STOP[3] - 26, font('fr500i', 44), STEPS[3]['P']['dark'], a * ramp(lt, end + 0.3, end + 1.0), 'center')


def draw_psy(c, t):
    """step one in psychology's word: going over it again and again"""
    i = I_PSY
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    if a <= 0.003:
        return
    lt = t - s0
    stairs(c, a, lit={0}, glow={0: ramp(lt, 1.0, 1.8) * (0.6 + 0.3 * math.sin(3.0 * t))})
    fig_at(c, SX[0], STOP[0], t, STEPS[0]['P'], POSES['dwell'](t), a)
    tx, ty = SX[2] + 36, STOP[0] - 62 + 5 * math.sin(1.7 * t)
    for j in range(3):                                 # the same thing, again and again
        ph = (lt * 0.55 + j / 3.0) % 1.0
        c.drawCircle(tx, ty, 20 + 38 * ph, paint(GOLD, a * math.sin(math.pi * ph) * 0.55, True, 3))
    c.drawLine(SX[0] + 34, STOP[0] - 108, tx - 24, ty, paint(GOLD, a * 0.8 * ramp(lt, 1.0, 1.8), True, 3, dash=[2, 12]))
    thing(c, tx, ty, 14, a, t)
    u = ramp(lt, 5.8, 6.6)
    tag(c, 'rumination', SX[5] + 6, STOP[0] - 62 - 14 * (1 - u), a * u, -3)


def draw_jk(c, t):
    """in the moment there is only anger; a second later an observer steps out, names it and fights it"""
    i = I_JK
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    if a <= 0.003:
        return
    lt = t - s0
    out_u = ease(ramp(lt, 3.0, 5.0))
    ground(c, a)
    oa = a * ramp(lt, 3.0, 3.8)
    if oa > 0.003:
        big(c, t, WATCH, {**POINT, 'lean': 4 + 0.6 * math.sin(1.4 * t)}, oa, x=lerp(FX + 30, 806, out_u), flip=True)
    pts = big(c, t, HOT, POSES['anger'](t), a, x=FX - 46)
    hx, hy = pts['heart']
    flame(c, hx + 8, hy + 46, 88, a, t)
    heat_waves(c, pts['top'][0] + 8, pts['top'][1] - 22, lt, a * 0.85, HOT['mid'])
    nm = ramp(lt, 5.2, 5.9)                            # it names it
    tag(c, 'anger', 626, 836 - 12 * (1 - nm), a * nm, -3, ink=mixhex(WATCH['dark'], NAVY, 0.3))
    sp = ramp(lt, 6.4, 7.6)                            # the split between the two
    if sp > 0:
        z = skia.Path()
        ys = [900 + 42 * j for j in range(9)]
        z.moveTo(568, ys[0])
        for j, yy in enumerate(ys[1:]):
            z.lineTo(568 + (16 if j % 2 == 0 else -16), yy)
        seg = part_of(z, sp)
        c.drawPath(seg, paint(BGH, a, True, 10))
        c.drawPath(seg, paint(TERRA_DK, a * 0.9, True, 4))


def draw_rm(c, t):
    """to whom has this anger come? to me. who is this me? the question goes back to the heart, and the anger fades"""
    i = I_RM
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    if a <= 0.003:
        return
    lt = t - s0
    sx, sy, sk = 430, 1300, 1.3
    hx, hy = sx, sy - 126 * sk
    M.seated(c, sx, sy, sk, a, t)
    fx, fy = 824, 1046
    left = 1 - ease(ramp(lt, 7.2, 9.2))                # the anger has nothing to stand on
    p = skia.Path()
    p.moveTo(fx - 42, fy - 52)
    p.cubicTo(fx - 130, fy - 150, hx + 210, hy - 130, hx + 30, hy - 8)
    c.drawPath(part_of(p, ramp(lt, 1.8, 3.4)), paint(GOLD, a * 0.9 * left, True, 3.4, dash=[2, 12]))
    flame(c, fx, fy, 112 * left, a * ramp(left, 0.0, 0.15), t)
    tag(c, 'to whom?', fx, fy - 166, a * ramp(lt, 1.2, 1.9) * left, 3)
    tag(c, 'to me', hx + 214, hy - 196, a * ramp(lt, 3.4, 4.1) * left, -4)
    q = ramp(lt, 4.8, 5.6)
    if q > 0:                                          # the question turns inward
        for j in range(3):
            ph = ((lt - 4.8) * 0.45 + j / 3.0) % 1.0
            c.drawCircle(hx, hy, 170 - 146 * ph, paint(GOLD, a * q * math.sin(math.pi * ph) * 0.7, True, 3.2))
    tag(c, 'who is this “me”?', sx, sy + 92, a * q, 0)


def draw_ks(c, t):
    """the bare heat, with nothing added, and the pulse under it"""
    i = I_KS
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    if a <= 0.003:
        return
    lt = t - s0
    ground(c, a)
    pts = big(c, t, CALM, POSES['stand'](t), a, x=500)
    hx, hy = pts['heart']
    for j in range(3):
        ph = (lt * 0.4 + j / 3.0) % 1.0
        c.drawCircle(hx + 8, hy + 14, 46 + 210 * ph, paint(GOLD, a * math.sin(math.pi * ph) * 0.62, True, 3.4))
    flame(c, hx + 8, hy + 46, 84, a, t, flick=0.4)
    under_label(c, a * ramp(lt, 1.4, 2.2), 'spanda', '  the living pulse')


def draw_lamp(c, t):
    """the same staircase with a lamp on step one; the same things pass, and the figure stays"""
    i = I_LAMP
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    if a <= 0.003:
        return
    lt = t - s0
    stairs(c, a, lit={0})
    lamp_on_one(c, t, a)
    u = clamp((lt - 1.6) / 7.4)
    thing(c, lerp(960, 330, ease(u)), 812 + 14 * math.sin(2 * math.pi * u), 15, a * math.sin(math.pi * clamp(u * 1.02)), t)
    u2 = clamp((lt - 2.8) / 7.0)
    thing(c, lerp(330, 960, ease(u2)), 868 - 12 * math.sin(2 * math.pi * u2), 15, a * math.sin(math.pi * clamp(u2 * 1.02)), t, dark=True)


CHART_K, CHART_GY = 0.74, 1462
GRAHA = [  # which graha stands where: Sutram's reading
    dict(step=0, name='The Moon', says='keeps thinking of it', c=MOONC),
    dict(step=2, name='Venus', says='wants it', c=VENUSC),
    dict(step=3, name='Mars', says='burns', c=MARSC),
    dict(step=6, name='Mercury', says='loses the thread', c=MERCC),
    dict(step=None, name='The Sun', says='says “mine”, and can watch', c=SUNC),
]


def draw_chart(c, t):
    i = I_CHART
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    if a <= 0.003:
        return
    us = [ramp(t, s0 + 1.2 + 1.5 * j, s0 + 2.0 + 1.5 * j) for j in range(len(GRAHA))]
    lit = {g['step'] for g, u in zip(GRAHA, us) if u > 0.5 and g['step'] is not None}

    def fn():
        stairs(c, a, lit=lit)
        for g, u in zip(GRAHA, us):
            if u <= 0:
                continue
            if g['step'] is None:                      # the Sun stands above step one, as the light that can watch
                x, y = SX[0] + 6, STOP[0] - 168
                glow(c, x, y, 150, a * u * 0.8)
                gpearl(c, x, y, g['c'], 26, a * u)
            else:
                gpearl(c, SX[g['step']], STOP[g['step']] - 36 - 70 * (1 - ease(u)), g['c'], 24, a * u)
    framed(c, CHART_K, CHART_GY, fn)


ASK_K, ASK_GY = 0.80, 1400


def draw_ask(c, t):
    i = I_ASK
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    if a <= 0.003:
        return

    def fn():
        stairs(c, a, lit={0})
        lamp_on_one(c, t, a)
    framed(c, ASK_K, ASK_GY, fn)


def draw_end(c, t):
    i = I_END
    s0 = S[i][0]
    a = ramp(t, s0 + 0.3, s0 + 1.2)
    if a <= 0.003:
        return

    def fn():
        stairs(c, a, lit={0})
        lamp_on_one(c, t, a, calm_fig=False)
    framed(c, 0.56, 700, fn)


def scene_text(c, t):
    # 1 the opening: the topic in plain words, and at the bottom what you learn about your chart
    i = I_OPEN
    a = sa(t, i)
    if a > 0:
        text(c, 'Know yourself · The eight steps', MX, 300, font('in500', 32), TERRA, a)
        f = font('fr600', 100)
        for k, ln in enumerate(fit(['Where does', 'anger begin?'], f)):
            text(c, ln, MX, 440 + k * 108, f, NAVY, a)
        f = font('fr400i', 50)
        block(c, fit(['From one thought to a fall', 'in eight steps, and the way out'], f), MX, 660, f, SLATE, a, 62)
        text(c, 'What you will learn', MX, OPEN_GY + 88, font('in500', 30), TERRA, a)
        text(c, 'Mars in your chart', MX, OPEN_GY + 150, font('fr500i', 52), NAVY, a)
        f = font('in400', 38)
        text(c, fit(['with the Moon, Venus, Mercury and the Sun'], f)[0], MX, OPEN_GY + 206, f, SLATE, a)
    # 2 what happens
    i = I_FIRE
    kicker(c, t, i, 'What happens')
    yh = head(c, t, i, 'Fire, with an owner')
    body(c, t, i, ['Something happens, and heat rises.', 'Then ahamkara, the I-maker,', 'stamps it as mine.'], yh + 100)
    accent(c, t, i, 'In your chart, the fire is Mars.', yh + 292, 6.6)
    source(c, t, i, 'Bhagavad Gita 3.27 · Yoga Sutra 2.6 · Hora Shastra 3.20')
    # 3 what it means
    i = I_TWO
    kicker(c, t, i, 'What it means')
    yh = head(c, t, i, 'Two things, taken as one')
    body(c, t, i, ['The heat is one thing.', '“I am angry” is a second thing,', 'added by the I-maker.'], yh + 100)
    accent(c, t, i, 'It takes a passing mood as “me”.', yh + 292, 6.4)
    source(c, t, i, 'Vivekachudamani 93 to 94 · Yoga Sutra 2.6')
    # 4 the picture: the eight steps
    i = I_STEPS
    kicker(c, t, i, 'The picture')
    yh = head(c, t, i, ['Unwatched,', 'it runs by itself'])
    body(c, t, i, ['Eight steps. Each leads to the next.'], yh + 100)
    s0 = S[i][0]
    if S[i][0] <= t < S[i][1]:
        lt = t - s0
        end = STEP_T0 + 8 * STEP_LEN
        f = font('fr500i', 58)
        if STEP_T0 <= lt < end:
            kf = (lt - STEP_T0) / STEP_LEN
            k = int(kf)
            fr = kf - k
            al = sa(t, i) * ramp(fr, 0.0, 0.14) * (1 - ramp(fr, 0.84, 1.0))
            text(c, f'{k + 1}. {SHORT[k]}', MX, yh + 204, f, mixhex(STEPS[k]['P']['dark'], NAVY, 0.25), al)
        elif lt >= end:
            text(c, 'Anger is only step four.', MX, yh + 204, f, TERRA_DK, sa(t, i) * ramp(lt, end + 0.2, end + 0.9))
    source(c, t, i, 'Bhagavad Gita 2.62 and 2.63')
    # 5 psychology
    i = I_PSY
    kicker(c, t, i, 'In psychology')
    yh = head(c, t, i, 'Going over it keeps it hot')
    body(c, t, i, ['In a 2002 study, 600 students were', 'angered. The ones who kept thinking', 'of the person stayed the angriest.'], yh + 100)
    accent(c, t, i, ['Going over it again and again', 'is called rumination.'], yh + 292, 5.8)
    source(c, t, i, 'Bushman, Personality and Social Psychology Bulletin, 2002')
    # 6 J. Krishnamurti
    i = I_JK
    kicker(c, t, i, 'A teacher · J. Krishnamurti')
    yh = head(c, t, i, 'The one who fights it')
    body(c, t, i, ['In the moment of anger there is', 'only anger. A second later an', 'observer appears, names it, fights it.'], yh + 100)
    accent(c, t, i, 'That split is the conflict.', yh + 292, 6.6)
    source(c, t, i, 'Talks at Madras, 1971, and Rajghat, 1967, in our words')
    # 7 Ramana Maharshi
    i = I_RM
    kicker(c, t, i, 'A teacher · Ramana Maharshi')
    yh = head(c, t, i, 'To whom has it come?')
    body(c, t, i, ['Ask: to whom has this anger come?', 'To me. Then ask: who is this me?', 'Every thought hangs on the “I”.'], yh + 100)
    accent(c, t, i, ['Follow the “I” back to its source.', 'The anger has nothing to stand on.'], yh + 292, 6.4)
    source(c, t, i, 'Who am I?, in our words')
    # 8 Kashmir Shaivism
    i = I_KS
    kicker(c, t, i, 'A teaching · Kashmir Shaivism')
    yh = head(c, t, i, 'The pulse under the heat')
    body(c, t, i, ['Spanda is the living pulse under', 'every state. It stands firm in the', 'strong ones, and anger is named first.'], yh + 100)
    accent(c, t, i, 'Stay with the bare heat for one breath.', yh + 292, 6.2)
    source(c, t, i, 'Spanda Karika 1.22, in our words')
    # 9 the way out
    i = I_LAMP
    kicker(c, t, i, 'The way out')
    yh = head(c, t, i, 'A lamp on step one')
    body(c, t, i, ['The same staircase, watched from', 'the top. Seen at step one,', 'it ends at step one.'], yh + 100)
    accent(c, t, i, '“In that calm, all sorrows end.”', yh + 292, 6.4)
    source(c, t, i, 'Bhagavad Gita 2.64 and 2.65')
    # 10 in your chart
    i = I_CHART
    kicker(c, t, i, 'In your chart')
    yh = head(c, t, i, 'Find it in your chart')
    fl, fb = font('in500', 42), font('in400', 42)
    for j, g in enumerate(GRAHA):
        d = 1.2 + 1.5 * j
        y = yh + 100 + 62 * j + slide(t, i, d)
        al = sa(t, i, d)
        if al > 0:
            assert MX + 272 + fb.measureText(g['says']) <= MX + TW, g['says']
            c.drawCircle(MX + 12, y - 14, 12, paint(g['c'], al))
            text(c, g['name'], MX + 40, y, fl, NAVY, al)
            text(c, g['says'], MX + 272, y, fb, SLATE, al)
    accent(c, t, i, ['Their signs and houses show how', 'each step plays out in you.'], yh + 100 + 62 * 4 + 90, 9.2)
    source(c, t, i, 'Sutram’s reading · Brihat Jataka 2.1 · Hora Shastra 3.12 to 3.25', 1.6)
    # 11 the question to carry
    i = I_ASK
    kicker(c, t, i, 'A question to carry today')
    f = font('fr500i', 60)
    for k, ln in enumerate(fit(['The next time heat rises,', 'name the step you are on.', 'Who is the one who is angry?'], f)):
        d = 0.3 + (2.0 if k >= 2 else 0.0)
        text(c, ln, MX, 384 + k * 82 + slide(t, i, d), f, NAVY, sa(t, i, d))
    # 12 the end card
    i = I_END
    a = sa(t, i, 0.5)
    if a > 0:
        text(c, 'Catch it at step one.', W / 2, 900 + slide(t, i, 0.5), font('fr500i', 66), NAVY, a, 'center')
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
    draw_open(c, t)
    draw_fire(c, t)
    draw_two(c, t)
    draw_steps(c, t)
    draw_psy(c, t)
    draw_jk(c, t)
    draw_rm(c, t)
    draw_ks(c, t)
    draw_lamp(c, t)
    draw_chart(c, t)
    draw_ask(c, t)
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
    elif sys.argv[1] == 'rebuild':                             # rebuild 3 7: render only those scenes again, then join
        build(only=[int(x) for x in sys.argv[2:]])
    else:
        scenes()
