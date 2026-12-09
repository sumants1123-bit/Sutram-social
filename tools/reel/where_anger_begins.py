"""Sutram Reel: "Where does anger begin?". The Gita's eight steps from one thought to a fall, in one picture.

Asked by Sumant, Wed 9 Dec 2026 8:08 AM Toronto, after the chariot Reel "really took off": "attract psychologists
enthusiast by explaining so many concept through ancient texts as psychological structure. And through jyotish the same
such as Moon is emotion, mercury intellect. Make more video and posts covering around that."

Drawn flat, in the chariot Reel's look and with the seven-grahas Reel's parts (tools/reel/seven_grahas_one_life.py): cream,
one idea a scene, large words held long, cut paper with a cream edge. The picture is one staircase of eight steps going
down. Each step is shown alone, large, with the thought a person has on it; a small staircase below shows where we are.
Then the whole staircase: anger is step four, and it began at step one. Then the other road, and the steps in a chart.

Sources, each opened on 9 Dec 2026:
- The eight steps: Bhagavad Gita 2.62 and 2.63 (holy-bhagavad-gita.org/chapter/2/verse/62; wisdomlib.org, Shrimad
  Bhagavad-gita 2.63). Dwelling on sense objects, attachment (sanga), desire (kama), anger (krodha), delusion (sammoha),
  confused memory (smriti-vibhrama), loss of reason (buddhi-nasha), one is lost (pranashyati).
- Why wanting turns to anger: the commentary at holy-bhagavad-gita.org on 2.62 (a want that is blocked becomes anger).
- The other road: Bhagavad Gita 2.64 and 2.65 (holy-bhagavad-gita.org): moving among the same objects free of attachment
  and aversion one reaches prasada (calm; also read as grace); in it all sorrows end and the mind soon stands steady.
- The grahas: Brihat Jataka 2.1 (the Moon the mind, Venus desire, Mercury speech, Jupiter knowledge; the quote bank, 8)
  and Brihat Parashara Hora Shastra 3.12 to 3.13 and 3.25 (Mars "given to anger"), R. Santhanam's translation at
  archive.org. Which graha stands on which step is Sutram's reading and is marked so on screen.
The words in quotation marks under each step are Sutram's own examples of the thought on that step.
No chart of any person and no engine value.

    python3 tools/reel/where_anger_begins.py stills 3 9 16 ...   look at every still at full size first
    python3 tools/reel/where_anger_begins.py build              scenes, concat, drone, mux into posts/<ID>/
"""
import math, os, shutil, subprocess, sys
import skia

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seven_grahas_one_life as M
from seven_grahas_one_life import (W, H, FPS, MX, TW, BG, BGH, NAVY, SLATE, WARM, TERRA, TERRA_DK, ORANGE_DK, GOLD, GOLD_LT,
                                   font, col, paint, clamp, ease, ramp, lerp, text, block, tone, Cut, with_alpha, person,
                                   mixhex, trio, smooth_path, part_of)

REPO = M.REPO
ID = 'where-anger-begins'
WORK = f'/tmp/reel/{ID}'

# the eight steps, each with its own colour: cool, then rose, then red, then greyer and darker
STEPS = [
    dict(n=1, skt='dhyana', en='dwelling on a thing', head='1. You keep thinking of it',
         body=('One thing takes your attention,', 'again and again.'), say='“I can’t stop thinking about it.”', P=trio('#7F93A8', 0.74, 0.42)),
    dict(n=2, skt='sanga', en='attachment', head='2. You get attached',
         body=('It starts to feel', 'like a part of you.'), say='“This is mine.”', P=trio('#B58FA6', 0.74, 0.42)),
    dict(n=3, skt='kama', en='desire', head='3. You want it',
         body=('Now it has to happen,', 'and happen your way.'), say='“I need this.”', P=trio('#C9798A', 0.76, 0.42)),
    dict(n=4, skt='krodha', en='anger', head='4. Anger',
         body=('Something stands in the way,', 'and the wanting turns hot.'), say='“How dare they.”', P=trio('#C4502F', 0.78, 0.40)),
    dict(n=5, skt='sammoha', en='delusion', head='5. The fog',
         body=('You stop seeing the moment', 'as it is.'), say='“They always do this.”', P=trio('#A08C7C', 0.74, 0.40)),
    dict(n=6, skt='smriti-vibhrama', en='confused memory', head='6. Memory slips',
         body=('You forget what you know,', 'and what you promised yourself.'), say='“I don’t care what I said.”', P=trio('#8A8580', 0.74, 0.40)),
    dict(n=7, skt='buddhi-nasha', en='loss of reason', head='7. Reason goes',
         body=('The part of you that weighs', 'and decides goes quiet.'), say='“I don’t care what happens.”', P=trio('#6F6E78', 0.76, 0.38)),
    dict(n=8, skt='pranashyati', en='one is lost', head='8. The fall',
         body=('You say it, send it or do it.', 'For a while, you are not yourself.'), say='“What have I done?”', P=trio('#4B5065', 0.78, 0.30)),
]
CALM = M.L_BODY

# ---------------- the staircase ----------------
SW = 108
SX = [162 + SW * i for i in range(8)]
STOP = [900 + 58 * i for i in range(8)]
SGROUND = 1400
FIG_K = 0.42


def stairs(c, a=1.0, lit=None, nums=True, glow=None):
    """the eight steps; lit is the set of steps in colour (None: all), the rest are ghosts. glow[i] rings a step in gold"""
    def fn():
        for i in range(8):
            g = lit is not None and i not in lit
            P = STEPS[i]['P']
            Cut().rrect(SX[i] - SW / 2, STOP[i], SX[i] + SW / 2, SGROUND, 6).draw(c, tone(P['pale'], g), 3.0)
            c.drawLine(SX[i] - SW / 2 + 8, STOP[i] + 9, SX[i] + SW / 2 - 8, STOP[i] + 9, paint(tone(P['mid'], g), 0.9, True, 3.4))
            if nums:
                text(c, str(i + 1), SX[i], STOP[i] + 52, font('in500', 34), tone(P['dark'], g), 1.0, 'center')
            if glow and glow.get(i, 0) > 0:
                r = skia.Rect.MakeLTRB(SX[i] - SW / 2 - 5, STOP[i] - 5, SX[i] + SW / 2 + 5, SGROUND + 5)
                c.drawRRect(skia.RRect.MakeRectXY(r, 10, 10), paint(GOLD, glow[i], True, 5))
    with_alpha(c, a, fn)


def thing(c, x, y, r=15.0, a=1.0, t=0.0, dark=False):
    """the thing the mind is on: a small gold disc with a soft light (dark: a thing one pushes away)"""
    if a <= 0.003:
        return
    base = '#6C6F7C' if dark else GOLD
    lt = '#B9BBC4' if dark else GOLD_LT
    pulse = 0.55 + 0.2 * math.sin(2.2 * t)
    sh = skia.Paint(AntiAlias=True)
    sh.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r * 3.4, [col(lt, a * pulse), col(lt, 0.0)]))
    c.drawCircle(x, y, r * 3.4, sh)
    c.drawCircle(x, y, r + 3.5, paint(BGH, a))
    c.drawCircle(x, y, r, paint(base, a))
    c.drawCircle(x - r * 0.3, y - r * 0.3, r * 0.3, paint('#FFFFFF', 0.5 * a))


def small_fig(c, i, t, a=1.0, pose='stand', P=None, dx=0.0):
    """a small figure standing on step i of the staircase"""
    P = P or STEPS[i]['P']

    def fn():
        c.save()
        c.translate(SX[i] + dx, STOP[i])
        c.scale(FIG_K, FIG_K)
        kw = POSES[pose](t)
        person(c, P, t, **kw)
        c.restore()
    with_alpha(c, a, fn)


# ---------------- the eight poses (angles are degrees from straight down, turning forward) ----------------
def _b(t, w=1.0):
    return math.sin(1.4 * t) * w                      # a slow breath


POSES = {
    'stand': lambda t: dict(k=1.0, lean=0.5 * _b(t), legs=(4, 0, -4, 0), near=(8, 12), far=(-6, 6)),
    # 1 the eyes rest on the thing; the body is still
    'dwell': lambda t: dict(k=1.0, lean=1 + 0.5 * _b(t), legs=(4, 0, -4, 0), near=(10, 16), far=(-6, 8), head_tilt=-7),
    # 2 one hand goes out to it
    'attach': lambda t: dict(k=1.0, lean=4 + 0.6 * _b(t), legs=(8, 0, -6, 2), near=(66 + 2 * _b(t), 84), far=(-4, 10), head_tilt=-6),
    # 3 both arms, up on the toes
    'want': lambda t: dict(k=1.0, lean=11 + _b(t), legs=(14, -4, -14, 8), near=(84, 78 + 3 * _b(t)), far=(72, 66 + 3 * _b(t)), head_tilt=-8),
    # 4 the fist goes up
    'anger': lambda t: dict(k=1.0, lean=7 + 0.8 * math.sin(9 * t), legs=(18, 2, -16, 4), near=(106, 158 + 3 * math.sin(9 * t)), far=(-30, 40), head_tilt=5),
    # 5 feeling the way, in fog
    'fog': lambda t: dict(k=1.0, lean=5 + _b(t), legs=(10, 0, -8, 4), near=(58 + 4 * _b(t), 74), far=(40 + 4 * _b(t, -1), 58), head_tilt=2),
    # 6 looking back for what was dropped
    'forget': lambda t: dict(k=1.0, lean=-2 + _b(t), legs=(6, 0, -6, 2), near=(18, 60), far=(-20, -40), head_tilt=10),
    # 7 a lurch forward
    'lurch': lambda t: dict(k=1.0, lean=19 + 1.5 * _b(t), legs=(28, 8, -22, 14), near=(52, 30), far=(-48, -20), head_tilt=12),
    # 8 down on the ground, knees up, head low
    'fallen': lambda t: dict(k=1.0, lean=24 + _b(t), legs=(100, 78, 92, 84), near=(118, 205), far=(60, 100), head_tilt=28, shut=True),
}
POSE_OF = ['dwell', 'attach', 'want', 'anger', 'fog', 'forget', 'lurch', 'fallen']


def fallen(c, P, t):
    """step 8: down on the ground, knees drawn up, arms round the shins, the head on the knees. Feet on y=0, facing right."""
    mid, dark, pale = P['mid'], P['dark'], P['pale']
    farc, clothc = mixhex(mid, dark, 0.38), mixhex(mid, pale, 0.5)
    b = 1.4 * math.sin(1.2 * t)                          # a slow, heavy breath
    Hp, Sh, K, A = (0, -21), (46, -100 + b), (54, -82), (86, -12)
    Cut().cap((Hp[0] + 6, Hp[1]), (K[0] + 12, K[1] - 4), 12, 9.5).cap((K[0] + 12, K[1] - 4), (A[0] + 13, A[1]), 9.5, 6.5) \
        .cap((A[0] + 13, A[1]), (A[0] + 32, A[1] + 1), 6.5, 5.2).draw(c, farc)
    Cut().cap((Sh[0] + 4, Sh[1] + 6), (86, -64 + b), 10, 8).cap((86, -64 + b), (100, -34), 8, 6.5).draw(c, farc)
    Cut().cap(Hp, Sh, 21, 19).draw(c, mid)
    Cut().cap(Hp, K, 16, 11.5).draw(c, clothc)
    Cut().cap(K, A, 9.5, 6.5).cap(A, (A[0] + 19, A[1] + 1), 6.5, 5.2).draw(c, mid)
    hc = (78, -111 + b)
    c.save()
    c.rotate(50, hc[0], hc[1])
    cut = Cut()
    M.head_profile(cut, hc[0], hc[1], 22)
    cut.draw(c, mid)
    M.eye(c, hc[0], hc[1], 22, True)
    Cut().add(M.hair_path('short', hc[0], hc[1], 22)).draw(c, dark, 3.0)
    c.restore()
    Cut().cap((Sh[0] + 2, Sh[1] + 5), (82, -58 + b), 10.5, 8.5).cap((82, -58 + b), (101, -28), 8.5, 6.5).circle(101, -28, 7.8).draw(c, mid)
    return dict(head=hc, nh=(101, -28), heart=(40, -70), r=22.0)

# ---------------- scene timing ----------------
STEP_LEN = 6.0
_s0 = 13.5
_e0 = _s0 + 8 * STEP_LEN
S = [(0, 5.5), (5.5, _s0)] + [(_s0 + STEP_LEN * k, _s0 + STEP_LEN * (k + 1)) for k in range(8)] + \
    [(_e0, _e0 + 10.5), (_e0 + 10.5, _e0 + 21.0), (_e0 + 21.0, _e0 + 33.0), (_e0 + 33.0, _e0 + 39.5)]
TOTAL = S[-1][1]
SOLO0 = 2
I_TURN, I_ROAD, I_CHART, I_END = 10, 11, 12, 13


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


def body(c, t, i, s, y, delay=0.0, hexc=SLATE):
    return block(c, s, MX, y + slide(t, i, delay), font('in400', 44), hexc, sa(t, i, delay), 60)


def source(c, t, i, s, delay=2.0):
    text(c, s, MX, 1508, font('in400', 28), WARM, sa(t, i, delay) * 0.95)


# ---------------- the pictures ----------------
def draw_cover(c, t):
    a = sa(t, 0)
    if a <= 0:
        return
    stairs(c, a)
    small_fig(c, 0, t, a, 'dwell')
    hop = skia.Path()                                  # the road the thing leads down, one hop a step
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


def draw_intro(c, t):
    """scene 2: the staircase, the numbers arriving one by one, a calm figure at the top"""
    i = 1
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    u = [ramp(t, s0 + 1.0 + 0.45 * k, s0 + 1.6 + 0.45 * k) for k in range(8)]

    def fn():
        for k in range(8):
            if u[k] <= 0:
                continue
            P = STEPS[k]['P']
            dy = 26 * (1 - u[k])
            c.saveLayerAlpha(None, int(255 * u[k]))
            Cut().rrect(SX[k] - SW / 2, STOP[k] + dy, SX[k] + SW / 2, SGROUND, 6).draw(c, P['pale'], 3.0)
            c.drawLine(SX[k] - SW / 2 + 8, STOP[k] + 9 + dy, SX[k] + SW / 2 - 8, STOP[k] + 9 + dy, paint(P['mid'], 0.9, True, 3.4))
            text(c, str(k + 1), SX[k], STOP[k] + 52 + dy, font('in500', 34), P['dark'], 1.0, 'center')
            c.restore()
    with_alpha(c, a, fn)
    small_fig(c, 0, t, a * u[0], 'dwell')
    thing(c, SX[1] + 34, STOP[0] - 108 + 5 * math.sin(1.7 * t), 12, a * u[1], t)


SOLO_GROUND = 1190
SOLO_K = 1.42
SOLO_K8 = 1.95                               # the seated figure of step 8, drawn larger
FX, FY = 430, SOLO_GROUND                    # where the large figure stands


def cloud(c, x, y, s, a, hexc='#D9D2C6'):
    def fn():
        cut = Cut()
        for dx, dy, r in ((-58, 6, 34), (-20, -16, 44), (28, -8, 40), (64, 10, 30), (6, 16, 40), (-36, 22, 30), (42, 24, 28)):
            cut.circle(x + dx * s, y + dy * s, r * s)
        cut.draw(c, hexc, 4.0)
    with_alpha(c, a, fn)


def lamp(c, x0, y0, u, a, s=1.0):
    """a small clay lamp; u is how much flame is left (1 full, 0 out, with a thread of smoke)"""
    x, y = 0.0, 0.0

    def fn():
        c.save()
        c.translate(x0, y0)
        c.scale(s, s)
        bowl = skia.Path()
        bowl.moveTo(x - 30, y)
        bowl.cubicTo(x - 24, y + 24, x + 24, y + 24, x + 34, y - 2)
        bowl.lineTo(x + 46, y - 6)
        bowl.lineTo(x + 30, y)
        bowl.close()
        Cut().add(bowl).draw(c, '#9A7B5A', 3.5)
        if u > 0.03:
            fl = skia.Path()
            hgt = 44 * u
            fl.moveTo(x + 38, y - 4)
            fl.cubicTo(x + 26, y - 4 - hgt * 0.5, x + 36, y - 4 - hgt * 0.8, x + 40, y - 4 - hgt)
            fl.cubicTo(x + 46, y - 4 - hgt * 0.7, x + 52, y - 4 - hgt * 0.4, x + 38, y - 4)
            fl.close()
            Cut().add(fl).draw(c, mixhex(GOLD, '#E8742A', 0.35), 3.0)
        if u < 0.5:
            sm = skia.Path()
            sm.moveTo(x + 40, y - 12)
            sm.cubicTo(x + 32, y - 26, x + 50, y - 36, x + 40, y - 50)
            sm.cubicTo(x + 33, y - 58, x + 46, y - 64, x + 43, y - 72)
            c.drawPath(sm, paint(WARM, 0.55 * (1 - 2 * u), True, 3.0))
        c.restore()
    with_alpha(c, a, fn)


def draw_solo(c, t):
    for k in range(8):
        i = SOLO0 + k
        s0, s1 = S[i]
        if not (s0 <= t < s1):
            continue
        st = STEPS[k]
        P = st['P']
        a = sa(t, i, 0.1)
        if a <= 0.003:
            continue
        rise = 30 * (1 - ramp(t, s0 + 0.1, s0 + 1.2))
        lt = t - s0
        out = {}

        def fn():
            Cut().rrect(540 - 300, SOLO_GROUND, 540 + 300, SOLO_GROUND + 34, 8).draw(c, P['pale'], 3.0)
            c.drawLine(540 - 290, SOLO_GROUND + 10, 540 + 290, SOLO_GROUND + 10, paint(P['mid'], 0.9, True, 3.4))
            if k == 3:                                 # the wall that stands in the way
                Cut().rrect(676, SOLO_GROUND - 330, 706, SOLO_GROUND, 6).draw(c, mixhex(P['dark'], NAVY, 0.3), 4.0)
            c.save()
            kk = SOLO_K8 if k == 7 else SOLO_K
            c.translate(FX if k != 7 else FX + 30, FY + rise)
            c.scale(kk, kk)
            out.update(fallen(c, P, t) if k == 7 else person(c, P, t, **POSES[POSE_OF[k]](t)))
            c.restore()
        with_alpha(c, a, fn)
        kk = SOLO_K8 if k == 7 else SOLO_K
        pt = lambda key: (FX + (30 if k == 7 else 0) + out[key][0] * kk, FY + rise + out[key][1] * kk)
        hd, hand, heart = pt('head'), pt('nh'), pt('heart')
        ex, ey = hd[0] + 18, hd[1] - 4                 # about where the eye is
        tx, ty = 760, hd[1] - 6 + 6 * math.sin(1.7 * t)
        if k == 0:                                      # the same thing, again and again
            for j in range(3):
                ph = (lt * 0.55 + j / 3.0) % 1.0
                ra = a * math.sin(math.pi * ph) * 0.55
                c.drawCircle(tx, ty, 26 + 46 * ph, paint(GOLD, ra, True, 3))
            dp = skia.Path()
            dp.moveTo(ex + 16, ey)
            dp.lineTo(tx - 26, ty)
            c.drawPath(dp, paint(GOLD, a * 0.8 * ramp(t, s0 + 1.0, s0 + 1.8), True, 3, dash=[2, 12]))
            thing(c, tx, ty, 17, a, t)
        elif k == 1:                                    # a thread from the heart to the thing
            th = skia.Path()
            th.moveTo(*heart)
            th.cubicTo(heart[0] + 90, heart[1] + 60, tx - 110, ty + 90, tx - 4, ty + 4)
            u = ramp(t, s0 + 1.0, s0 + 2.4)
            seg = part_of(th, u)
            c.drawPath(seg, paint(BGH, a, True, 8))
            c.drawPath(seg, paint(GOLD, a, True, 3.4))
            thing(c, tx, ty, 17, a, t)
        elif k == 2:                                    # the thread pulled tight, the thing a little further off
            tx2 = 800
            c.drawLine(heart[0], heart[1], tx2, ty, paint(BGH, a, True, 8))
            c.drawLine(heart[0], heart[1], tx2, ty, paint(GOLD, a, True, 3.4))
            thing(c, tx2, ty, 19, a, t)
        elif k == 3:                                    # the thing behind the wall; heat off the head
            thing(c, 800, SOLO_GROUND - 150 + 5 * math.sin(1.7 * t), 17, a * 0.9, t)
            for j in range(3):
                x0 = hd[0] - 30 + 30 * j
                ph = (lt * 0.9 + j * 0.3) % 1.0
                w = skia.Path()
                y0 = hd[1] - 58 - 34 * ph
                w.moveTo(x0, y0)
                w.cubicTo(x0 - 9, y0 - 12, x0 + 9, y0 - 22, x0, y0 - 34)
                c.drawPath(w, paint(P['mid'], a * math.sin(math.pi * ph) * 0.9, True, 4))
        elif k == 4:                                    # fog over the eyes
            drift = 14 * math.sin(0.8 * t)
            cloud(c, hd[0] + 30 + drift, hd[1] - 8, 1.25, a * ramp(t, s0 + 0.6, s0 + 1.8) * 0.94)
            cloud(c, 770 - drift, hd[1] + 60, 0.9, a * ramp(t, s0 + 1.0, s0 + 2.2) * 0.8, '#E3DDD2')
        elif k == 5:                                    # what you knew drifts away behind you
            for j in range(4):
                if lt < 0.7 + 0.5 * j:
                    continue
                ph = ((lt - 0.7) * 0.2 + j * 0.25) % 1.0
                x0 = hd[0] - 62 - 280 * ph
                y0 = hd[1] - 6 - 64 * ph + 14 * math.sin(6.28 * ph + j)
                aa = a * math.sin(math.pi * ph) ** 0.6

                def card(x0=x0, y0=y0, j=j):
                    c.save()
                    c.rotate(-10 - 8 * j, x0, y0)
                    Cut().rrect(x0 - 40, y0 - 27, x0 + 40, y0 + 27, 6).draw(c, mixhex(P['pale'], P['mid'], 0.22), 4.0)
                    c.drawLine(x0 - 25, y0 - 9, x0 + 25, y0 - 9, paint(P['dark'], 0.75, True, 3.2))
                    c.drawLine(x0 - 25, y0 + 7, x0 + 8, y0 + 7, paint(P['dark'], 0.75, True, 3.2))
                    c.restore()
                with_alpha(c, aa, card)
            cloud(c, hd[0] + 46, hd[1] - 74, 0.8, a * 0.7, '#DDD6CA')
        elif k == 7:                                    # the thing lies on the ground, dull; nobody wants it now
            da = a * ramp(t, s0 + 0.8, s0 + 1.6)
            c.drawCircle(792, SOLO_GROUND - 15, 18.5, paint(BGH, da))
            c.drawCircle(792, SOLO_GROUND - 15, 15, paint(mixhex(GOLD, '#9A9488', 0.6), da))
        elif k == 6:                                    # the lamp goes out
            u = 1 - ramp(t, s0 + 2.0, s0 + 4.0)
            lamp(c, hd[0] + 176, hd[1] - 4, u, a, 1.8)
        # the step's own name under the picture
        la = sa(t, i, 0.6)
        if la > 0:
            f1, f2 = font('fr500i', 52), font('in400', 30)
            tail = f"  {st['en']} · step {st['n']} of 8"
            w1, w2 = f1.measureText(st['skt']), f2.measureText(tail)
            x = 540 - (w1 + w2) / 2
            text(c, st['skt'], x, 1290, f1, NAVY, la)
            text(c, tail, x + w1, 1290, f2, WARM, la)
        minimap(c, t, k, sa(t, i, 1.0) * 0.95)


def minimap(c, t, k, a):
    """the staircase, small, with this step in colour and a figure on it"""
    def fn():
        c.save()
        c.translate(540, 1462)
        c.scale(0.25, 0.25)
        c.translate(-540, -SGROUND)
        stairs(c, 1.0, lit={k}, nums=False)
        c.drawCircle(SX[k], STOP[k] - 44, 22, paint(STEPS[k]['P']['mid']))
        c.restore()
    with_alpha(c, a, fn)


def draw_turn(c, t):
    """anger is step four; it began at step one"""
    i = I_TURN
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    back = [ramp(t, s0 + 4.0 + 0.5 * j, s0 + 4.8 + 0.5 * j) for j in range(3)]      # the light walks back: 3, 2, 1
    lit = {3}
    for j, kk in enumerate((2, 1, 0)):
        if back[j] > 0.5:
            lit.add(kk)
    pulse = 0.55 + 0.35 * math.sin(4.0 * t)
    g4 = ramp(t, s0 + 0.9, s0 + 1.6) * (1 - ramp(t, s0 + 6.6, s0 + 7.4))
    g1 = ramp(t, s0 + 5.6, s0 + 6.4)
    stairs(c, a, lit=lit, glow={3: g4 * pulse, 0: g1 * (0.7 + 0.3 * math.sin(3.0 * t))})
    # the label on step four, and the arc back to step one
    la = a * ramp(t, s0 + 1.0, s0 + 1.8)
    text(c, 'anger', SX[3], STOP[3] - 26, font('fr500i', 44), STEPS[3]['P']['dark'], la, 'center')
    arc = skia.Path()
    arc.moveTo(SX[3], STOP[3] - 82)
    arc.cubicTo(SX[3] - 10, STOP[3] - 262, SX[0] + 200, STOP[0] - 58, SX[0] + 36, STOP[0] - 52)
    u = ramp(t, s0 + 3.6, s0 + 5.8)
    if u > 0:
        seg = part_of(arc, u)
        c.drawPath(seg, paint(GOLD, a, True, 4.5, dash=[3, 14]))
    ba = a * g1
    text(c, 'it began here', MX, STOP[0] - 112, font('fr500i', 44), NAVY, ba)
    thing(c, SX[0] + 6, STOP[0] - 52, 13, ba, t)


def draw_road(c, t):
    """the other road: the same things pass, one liked and one disliked, and the figure stays seated"""
    i = I_ROAD
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    M.seated(c, 540, 1230, 1.0, a, t)
    u = clamp((t - s0 - 1.2) / 7.6)
    thing(c, lerp(150, 930, ease(u)), 842 + 16 * math.sin(2 * math.pi * u), 17, a * math.sin(math.pi * clamp(u * 1.02)), t)
    u2 = clamp((t - s0 - 2.6) / 7.2)
    thing(c, lerp(930, 150, ease(u2)), 900 - 14 * math.sin(2 * math.pi * u2), 17, a * math.sin(math.pi * clamp(u2 * 1.02)), t, dark=True)

    def fn():
        c.save()
        c.translate(540, 1462)
        c.scale(0.25, 0.25)
        c.translate(-540, -SGROUND)
        stairs(c, 1.0, lit=set(), nums=False)
        c.restore()
    with_alpha(c, a * 0.9 * ramp(t, s0 + 1.0, s0 + 2.0), fn)


GRAHA = [  # which graha stands on which step: Sutram's reading
    dict(step=0, name='The Moon', says='what your mind returns to', c='#8B97A8'),
    dict(step=2, name='Venus', says='what you want', c='#C79AB4'),
    dict(step=3, name='Mars', says='how your anger shows', c='#C2643A'),
    dict(step=6, name='Mercury', says='how you reason', c='#6C8F6A'),
]


def gpearl(c, x, y, hexc, r, a):
    def fn():
        c.drawCircle(x, y, r + 3.5, paint(BGH))
        c.drawCircle(x, y, r, paint(hexc))
        c.drawCircle(x - r * 0.32, y - r * 0.32, r * 0.3, paint('#FFFFFF', 0.5))
    with_alpha(c, a, fn)


def draw_chart(c, t):
    i = I_CHART
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    a = sa(t, i, 0.1)
    lit = set()
    us = []
    for j, g in enumerate(GRAHA):
        u = ramp(t, s0 + 1.2 + 1.5 * j, s0 + 2.0 + 1.5 * j)
        us.append(u)
        if u > 0.5:
            lit.add(g['step'])
    stairs(c, a, lit=lit)
    for g, u in zip(GRAHA, us):
        if u <= 0:
            continue
        x, y = SX[g['step']], STOP[g['step']] - 34 - 70 * (1 - ease(u))
        gpearl(c, x, y, g['c'], 22, a * u)


def draw_end(c, t):
    i = I_END
    s0 = S[i][0]
    a = ramp(t, s0 + 0.3, s0 + 1.2)
    if a <= 0.003:
        return

    def fn():
        c.save()
        c.translate(540, 700)
        c.scale(0.56, 0.56)
        c.translate(-540, -SGROUND)
        stairs(c, 1.0, lit={0})
        c.restore()
    with_alpha(c, a, fn)
    px, py = 540 + (SX[0] - 540) * 0.56, 700 + (STOP[0] - SGROUND) * 0.56
    thing(c, px, py - 40, 11, a, t)
    c.drawCircle(px, py - 40, 26 + 6 * math.sin(3 * t), paint(GOLD, a * 0.7, True, 3))


def scene_text(c, t):
    acc = font('fr500i', 46)
    # 1 cover
    i = 0
    text(c, 'Know yourself · The eight steps', MX, 300 + slide(t, i, 0.0), font('in500', 32), TERRA, sa(t, i, 0.0))
    for k, ln in enumerate(['Where does', 'anger begin?']):
        text(c, ln, MX, 430 + k * 108 + slide(t, i, 0.25), font('fr600', 100), NAVY, sa(t, i, 0.25))
    block(c, ['Eight steps from one thought', 'to a fall, in one picture'], MX, 652 + slide(t, i, 0.6), font('fr400i', 50), SLATE, sa(t, i, 0.6), 62)
    # 2 the map
    i = 1
    yh = head(c, t, i, 'How a mind falls')
    body(c, t, i, ['On the chariot, Krishna gives Arjuna', 'two verses. Eight steps, each one', 'leading to the next.'], yh + 100, 0.4)
    text(c, 'Anger is only step four.', MX, yh + 292 + slide(t, i, 4.4), acc, TERRA_DK, sa(t, i, 4.4))
    source(c, t, i, 'Bhagavad Gita 2.62 and 2.63')
    # 3 to 10 the eight steps
    for k in range(8):
        i = SOLO0 + k
        if not (S[i][0] <= t < S[i][1]):
            continue
        st = STEPS[k]
        yh = head(c, t, i, st['head'])
        body(c, t, i, list(st['body']), yh + 100, 0.4)
        text(c, st['say'], MX, yh + 292 + slide(t, i, 2.2), acc, TERRA_DK, sa(t, i, 2.2))
        source(c, t, i, 'Bhagavad Gita 2.62' if k < 4 else 'Bhagavad Gita 2.63', 1.6)
    # 11 the turn
    i = I_TURN
    yh = head(c, t, i, 'Anger is step four')
    body(c, t, i, ['It began three steps earlier,', 'with what you kept thinking about.'], yh + 100, 0.4)
    text(c, 'The way out is at step one.', MX, yh + 292 + slide(t, i, 6.2), acc, TERRA_DK, sa(t, i, 6.2))
    source(c, t, i, 'Bhagavad Gita 2.62 and 2.63')
    # 12 the other road
    i = I_ROAD
    yh = head(c, t, i, 'The other road')
    body(c, t, i, ['Meet the same things without clinging', 'and without pushing away.', 'The mind turns clear.'], yh + 100, 0.4)
    text(c, '“In that calm, all sorrows end.”', MX, yh + 292 + slide(t, i, 5.4), acc, TERRA_DK, sa(t, i, 5.4))
    source(c, t, i, 'Bhagavad Gita 2.64 and 2.65')
    # 13 the steps in a chart
    i = I_CHART
    yh = head(c, t, i, 'Find it in your chart')
    s0 = S[i][0]
    fl, fb = font('in500', 42), font('in400', 42)
    for j, g in enumerate(GRAHA):
        d = 1.2 + 1.5 * j
        y = yh + 100 + 62 * j + slide(t, i, d)
        al = sa(t, i, d)
        if al > 0:
            c.drawCircle(MX + 12, y - 14, 12, paint(g['c'], al))
            text(c, g['name'], MX + 40, y, fl, NAVY, al)
            text(c, g['says'], MX + 272, y, fb, SLATE, al)
    block(c, ['Their signs and houses in your chart', 'show how each step plays out in you.'], MX, yh + 400 + slide(t, i, 7.6), acc, TERRA_DK, sa(t, i, 7.6), 58)
    source(c, t, i, 'Sutram’s reading · Brihat Jataka 2.1 · Hora Shastra 3.12, 3.13, 3.25', 1.6)
    # 14 end
    i = I_END
    a = sa(t, i, 0.5)
    if a > 0:
        dy = slide(t, i, 0.5)
        text(c, 'Catch it at step one.', W / 2, 900 + dy, font('fr500i', 66), NAVY, a, 'center')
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
    draw_intro(c, t)
    draw_solo(c, t)
    draw_turn(c, t)
    draw_road(c, t)
    draw_chart(c, t)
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
