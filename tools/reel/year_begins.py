"""Sutram Reel: "When does your year really begin?" A New Year teaching reel that leads to the free part of Year Ahead.

Sumant, Mon 21 Dec 2026, 6:38 PM: "my main thing is to get revenue ... build the best idea ... finish that task too".
One everyday picture (a wall calendar) carries the idea: on 1 January every calendar turns together; a life has its own
seasons, each with its own first day; those days are worked out from the Moon's place at birth. Then a question, then the
offer: Year Ahead by Ask Sutram, first three months free, all twelve CA$21 (checked live on asksutram.com, 21 Dec 2026).

Sources, opened on 21 Dec 2026: Vimshottari dasha is given in Brihat Parashara Hora Shastra, chapter 46, and starts from
the Moon's place among the 27 nakshatras at birth (satyori.com glossary, dekhopanchang.com module 11-1, saravali.github.io).
Lengths: a season inside a season can run from days or weeks up to 40 months, so "some last weeks, some last years".
The dates on the little tags are an example, and the reel says so.

    python3 tools/reel/year_begins.py stills 3 5.6 6.6 9 13.5 17.5 22 25 29 33 37 40.5
    python3 tools/reel/year_begins.py build
"""
import math, os, shutil, subprocess, sys
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import seven_grahas_one_life as M
from seven_grahas_one_life import (W, H, FPS, MX, TW, BG, NAVY, SLATE, WARM, TERRA, TERRA_DK, ORANGE_DK, GOLD, GOLD_LT, BRASS,
                                   font, col, paint, clamp, ease, ramp, lerp, text, block)

REPO = M.REPO
ID = 'year-begins'
WORK = f'/tmp/reel/{ID}'
PAPER = '#FCF9F2'

S = [(0, 4.4), (4.4, 11.2), (11.2, 19.2), (19.2, 27.0), (27.0, 32.2), (32.2, 40.0), (40.0, 43.0)]
TOTAL = S[-1][1]
I_ONE, I_OWN, I_MOON, I_Q, I_TRY, I_END = 1, 2, 3, 4, 5, 6


# ---------------- timing and words (as in who_says_i.py) ----------------
def sa(t, i, delay=0.0):
    s0, s1 = S[i]
    if t < s0 or t >= s1:
        return 0.0
    a = ramp(t, s0 + 0.15 + delay, s0 + 0.9 + delay) if i else 1.0
    if i < len(S) - 1:
        a *= 1 - ramp(t, s1 - 0.5, s1)
    return a


def slide(t, i, delay=0.0):
    return 0.0 if i == 0 else 24 * (1 - ramp(t, S[i][0] + 0.15 + delay, S[i][0] + 1.0 + delay))


def fit(rows, f, maxw=TW):
    for ln in rows:
        assert f.measureText(ln) <= maxw, (ln, f.measureText(ln))
    return rows


def kicker(c, t, i, s):
    text(c, s, MX, 258 + slide(t, i), font('in500', 32), TERRA, sa(t, i))


def head(c, t, i, rows, y=352, delay=0.1):
    f = font('fr500i', 80)
    return block(c, fit(rows, f), MX, y + slide(t, i, delay), f, NAVY, sa(t, i, delay), 92)


def body(c, t, i, rows, y, delay=0.45, hexc=SLATE):
    f = font('in400', 44)
    return block(c, fit(rows, f), MX, y + slide(t, i, delay), f, hexc, sa(t, i, delay), 60)


def accent(c, t, i, s, y, delay):
    f = font('fr500i', 46)
    fit([s], f)
    text(c, s, MX, y + slide(t, i, delay), f, TERRA_DK, sa(t, i, delay))


def source(c, t, i, s, delay=1.6):
    f = font('in400', 28)
    fit([s], f)
    text(c, s, MX, 1640, f, WARM, sa(t, i, delay) * 0.95)


# ---------------- a tear-off calendar ----------------
def leaf(c, x, y, w, h, month, num, a, band=TERRA):
    r = skia.Rect.MakeXYWH(x, y, w, h)
    rad = min(w, h) * 0.09
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(r, rad, rad), True)
    c.drawRect(r, paint(PAPER, a))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h * 0.27), paint(band, a))
    c.restore()
    c.drawRoundRect(r, rad, rad, paint(BRASS, 0.75 * a, True, max(1.4, w * 0.007)))
    fm = font('in500', max(12, round(h * 0.135)))
    text(c, month, x + w / 2, y + h * 0.19, fm, PAPER, a, 'center')
    fn = font('fr600', max(18, round(h * 0.50)))
    text(c, num, x + w / 2, y + h * 0.79, fn, NAVY, a, 'center')


def calendar(c, cx, cy, w, h, old, new, u, a, band=TERRA, shadow=True):
    """a page turning up and over the top edge: u runs from 0 (old day showing) to 1 (new day showing)"""
    if a <= 0.003:
        return
    x, y = cx - w / 2, cy - h / 2
    if shadow:
        p = paint('#8A6A3A', 0.13 * a); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, w * 0.045))
        c.drawRoundRect(skia.Rect.MakeXYWH(x + w * 0.02, y + h * 0.05, w * 0.96, h * 0.99), w * 0.08, w * 0.08, p)
    leaf(c, x, y, w, h, *(new if u > 0.002 else old), a, band)
    if 0.002 < u < 0.998:
        s = math.cos(math.pi * u)
        c.save(); c.translate(0, y); c.scale(1, s if abs(s) > 0.01 else 0.01); c.translate(0, -y)
        if s > 0:
            leaf(c, x, y, w, h, *old, a, band)
            c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint('#6B5230', 0.16 * a * (1 - s)))
        else:
            fade = a * (1 - ramp(u, 0.62, 0.98))
            r = skia.Rect.MakeXYWH(x, y, w, h)
            c.drawRoundRect(r, w * 0.08, w * 0.08, paint('#EFE6D3', fade)); c.drawRoundRect(r, w * 0.08, w * 0.08, paint(BRASS, 0.5 * fade, True, 1.4))
        c.restore()
    for k in (-0.24, 0.24):                              # the two rings it hangs on
        c.drawLine(cx + k * w, y - h * 0.075, cx + k * w, y + h * 0.05, paint(BRASS, a, True, max(2.0, w * 0.02)))


def turn(t, t0, d=0.75):
    return ease(clamp((t - t0) / d))


DEC31, JAN1 = ('DECEMBER', '31'), ('JANUARY', '1')
DEC31s, JAN1s = ('DEC', '31'), ('JAN', '1')
GW, GH, GX, GY = 236, 196, 60, 52
CELLS = [(126 + GW / 2 + (GW + GX) * i, 880 + GH / 2 + (GH + GY) * j) for j in range(3) for i in range(3)]
FLIP_ALL = S[I_ONE][0] + 2.0
CENTER = CELLS[4]


def draw_shared(c, t):
    """the cover's one calendar becomes one of nine; all nine turn in the same breath"""
    end = S[I_OWN][0]
    if t >= end + 1.2:
        return
    if t < S[I_ONE][0] - 0.3:
        lift = 0.15 * (0.5 - 0.5 * math.cos(t * 3.4))                           # the page stirs from the first frame, about to turn
        calendar(c, 540, 1045, 360, 318, DEC31, JAN1, lift, 1.0)
        return
    m = ramp(t, S[I_ONE][0] - 0.3, S[I_ONE][0] + 0.8)
    out = 1 - ramp(t, end - 0.3, end + 0.7)
    for k, (cx, cy) in enumerate(CELLS):
        u = turn(t, FLIP_ALL, 0.8)
        if k == 4:
            x, y = lerp(540, cx, m), lerp(1045, cy, m)
            w, h = lerp(360, GW, m), lerp(318, GH, m)
            keep = 1 - ramp(t, end + 0.2, end + 1.0)
            calendar(c, x, y, w, h, DEC31 if m < 0.5 else DEC31s, JAN1s, u, keep)
        else:
            a = ramp(t, S[I_ONE][0] + 0.25 + 0.06 * k, S[I_ONE][0] + 0.9 + 0.06 * k) * out
            calendar(c, cx, cy, GW, GH, DEC31s, JAN1s, u, a)


# ---------------- your own path of seasons ----------------
def _path():
    p = skia.Path()
    p.moveTo(150, 985); p.lineTo(815, 985)
    p.arcTo(skia.Rect.MakeLTRB(700, 985, 930, 1215), -90, 180, False)
    p.lineTo(265, 1215)
    p.arcTo(skia.Rect.MakeLTRB(150, 1215, 380, 1445), -90, -180, False)
    p.lineTo(930, 1445)
    return p


PATH = _path()
PM = skia.PathMeasure(PATH, False)
LEN = PM.getLength()
SEASONS = [('#BCCBB0', 0.0, 0.12), ('#EFCBA6', 0.12, 0.44), ('#B9CBDB', 0.44, 0.57), ('#CBC2DF', 0.57, 0.80), ('#C1DACF', 0.80, 0.93), ('#DFAA93', 0.93, 1.0)]
TURNS = [(0.12, ('MAR', '9'), -1), (0.44, ('OCT', '22'), 1), (0.57, ('DEC', '5'), 1), (0.80, ('JUN', '14'), -1), (0.93, ('AUG', '2'), -1)]
WALK = (S[I_OWN][0] + 1.6, S[I_OWN][0] + 6.4)


def at(u):
    pos, tan = PM.getPosTan(LEN * clamp(u))
    return pos.x(), pos.y(), tan.x(), tan.y()


def seg(u0, u1):
    out = skia.Path()
    PM.getSegment(LEN * u0, LEN * u1, out, True)
    return out


def walk_u(t):
    return clamp((t - WALK[0]) / (WALK[1] - WALK[0]))


def turn_time(u):
    return WALK[0] + u * (WALK[1] - WALK[0])


def tag(c, u, lab, side, a, glow=0.0):
    x, y, tx, ty = at(u)
    nx, ny = -ty * side, tx * side
    cx, cy = x + nx * 92, y + ny * 92
    c.drawLine(x + nx * 27, y + ny * 27, x + nx * 48, y + ny * 48, paint(BRASS, 0.9 * a, True, 2.4))
    if glow > 0.01:
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(cx, cy), 92, [col('#F8DFA0', 0.85 * glow * a), col('#F8DFA0', 0)], [0.25, 1.0]))
        c.drawCircle(cx, cy, 92, p)
    return cx, cy


def draw_path(c, t):
    a = ramp(t, S[I_OWN][0] + 0.5, S[I_OWN][0] + 1.3) * (1 - ramp(t, S[I_TRY][0] - 0.4, S[I_TRY][0] + 0.4))
    a *= 1 - 0.80 * ramp(t, S[I_Q][0] - 0.1, S[I_Q][0] + 0.8)
    if a <= 0.003:
        return
    grown = ramp(t, S[I_OWN][0] + 0.6, S[I_OWN][0] + 2.6)
    edge = paint(BRASS, 0.55 * a, True, 58); edge.setStrokeCap(skia.Paint.kButt_Cap)
    c.drawPath(seg(0, max(0.002, grown)), edge)
    for hexc, u0, u1 in SEASONS:
        if grown <= u0:
            break
        p = paint(hexc, a, True, 54); p.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawPath(seg(u0, min(u1, grown)), p)
    for u, lab, side in TURNS:                            # the first day of each season
        if grown > u:
            x, y, tx, ty = at(u)
            c.drawLine(x - ty * 27, y + tx * 27, x + ty * 27, y - tx * 27, paint(BRASS, a, True, 2.6))
    pulse = ((t - S[I_MOON][0] - 1.6) / 4.2) if t > S[I_MOON][0] else -1
    for u, lab, side in TURNS:
        t0 = turn_time(u)
        b = ramp(t, t0 - 0.1, t0 + 0.25) * a
        if b <= 0.003:
            continue
        glow = math.exp(-((pulse - u) / 0.07) ** 2) if pulse > 0 else 0.0
        cx, cy = tag(c, u, lab, side, b, glow)
        calendar(c, cx, cy, 104, 92, ('', ''), lab, turn(t, t0 - 0.05, 0.6), b, shadow=False)
    w = walk_u(t)
    if w > 0:
        x, y, _, _ = at(w)
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), 46, [col('#FFF3D0', a), col(GOLD, 0.45 * a), col(GOLD, 0)], [0.0, 0.42, 1.0]))
        c.drawCircle(x, y, 46, g)
        c.drawCircle(x, y, 15, paint(PAPER, a)); c.drawCircle(x, y, 15, paint(TERRA_DK, a, True, 3.4))


# ---------------- the Moon that sets the dates ----------------
MOON = (850, 770)
THREAD = skia.Path(); THREAD.moveTo(MOON[0] - 66, MOON[1] + 6); THREAD.cubicTo(560, 800, 150, 690, 150, 956)
TPM = skia.PathMeasure(THREAD, False)


def draw_moon(c, t):
    a = ramp(t, S[I_MOON][0] + 0.2, S[I_MOON][0] + 1.1) * (1 - ramp(t, S[I_Q][0] - 0.3, S[I_Q][0] + 0.4))
    if a <= 0.003:
        return
    x, y = MOON
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), 165, [col('#F5E3B4', 0.75 * a), col('#F5E3B4', 0)], [0.3, 1.0]))
    c.drawCircle(x, y, 165, p)
    lit = 9
    for k in range(27):                                   # the 27 star groups on the Moon's road
        ang = 2 * math.pi * k / 27 - math.pi / 2 + 0.03 * (t - S[I_MOON][0])
        r = 104
        on = k == lit
        c.drawCircle(x + r * math.cos(ang), y + r * math.sin(ang), 8.5 if on else 4.2, paint(TERRA if on else BRASS, a * (1 if on else 0.75)))
    c.drawCircle(x, y, 62, paint('#FBF3DF', a)); c.drawCircle(x, y, 62, paint(BRASS, a, True, 2.6))
    for dx, dy, r in ((-20, -16, 12), (16, 10, 17), (-10, 26, 8), (26, -24, 7)):
        c.drawCircle(x + dx, y + dy, r, paint('#EADDBB', 0.9 * a))
    u = ramp(t, S[I_MOON][0] + 0.8, S[I_MOON][0] + 2.0)
    if u > 0.01:
        part = skia.Path(); TPM.getSegment(0, TPM.getLength() * u, part, True)
        c.drawPath(part, paint(GOLD, 0.95 * a, True, 3.4))
        for k in range(3):
            v = ((t - S[I_MOON][0] - 0.8) / 2.2 - k / 3) % 1.0
            if v < u:
                q, _ = TPM.getPosTan(TPM.getLength() * v)
                c.drawCircle(q.x(), q.y(), 6.5, paint('#FFF3D0', a)); c.drawCircle(q.x(), q.y(), 6.5, paint(BRASS, a, True, 1.8))


# ---------------- twelve months, the first three open ----------------
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
MW, MH, MGX, MGY, MY0 = 276, 148, 30, 26, 902
OPEN_T = [S[I_TRY][0] + 2.0 + 0.55 * k for k in range(3)]
SHORT = [0.72, 0.9, 0.6]


def draw_months(c, t):
    a = ramp(t, S[I_TRY][0] + 0.2, S[I_TRY][0] + 1.0) * (1 - ramp(t, S[I_END][0] - 0.5, S[I_END][0]))
    if a <= 0.003:
        return
    fa = a * ramp(t, OPEN_T[0], OPEN_T[0] + 0.5)
    text(c, 'Free', MX + 2, MY0 - 22, font('fr500i', 40), TERRA_DK, fa)
    c.drawLine(MX + 92, MY0 - 34, MX + TW, MY0 - 34, paint(TERRA, 0.7 * fa, True, 2.0))
    for k, m in enumerate(MONTHS):
        i, j = k % 3, k // 3
        x, y = MX + (MW + MGX) * i, MY0 + (MH + MGY) * j
        b = a * ramp(t, S[I_TRY][0] + 0.25 + 0.05 * k, S[I_TRY][0] + 0.8 + 0.05 * k)
        o = turn(t, OPEN_T[k], 0.6) if k < 3 else 0.0
        r = skia.Rect.MakeXYWH(x, y, MW, MH)
        veil = 0.42 + 0.58 * o
        if o > 0.01:
            sh = paint('#8A6A3A', 0.16 * o * b); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12))
            c.drawRoundRect(skia.Rect.MakeXYWH(x + 4, y + 9, MW - 8, MH), 18, 18, sh)
        c.drawRoundRect(r, 18, 18, paint(PAPER, b * veil))
        c.drawRoundRect(r, 18, 18, paint(GOLD if o > 0.5 else BRASS, b * (0.35 + 0.65 * o), True, 1.6 + 1.2 * o))
        text(c, m, x + 22, y + 54, font('fr500i', 38), NAVY, b * (0.45 + 0.55 * o))
        for q in range(2):                                # the words of the month, waiting or open
            ww = (MW - 44) * (SHORT[(k + q) % 3] if q else 0.94)
            c.drawRoundRect(skia.Rect.MakeXYWH(x + 22, y + 76 + 18 * q, ww, 7), 3.5, 3.5, paint(SLATE, b * (0.10 + 0.24 * o)))
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(r, 18, 18), True)      # the season running through the month
        for hexc, u0, u1 in SEASONS:
            s0, s1 = max(u0, k / 12), min(u1, (k + 1) / 12)
            if s1 > s0:
                c.drawRect(skia.Rect.MakeLTRB(x + MW * (s0 * 12 - k), y + MH - 20, x + MW * (s1 * 12 - k), y + MH), paint(hexc, b * (0.45 + 0.55 * o)))
        c.restore()


# ---------------- the words ----------------
def scene_text(c, t):
    a = sa(t, 0)
    if a > 0:
        text(c, 'Know yourself · Time', MX, 300, font('in500', 32), TERRA, a)
        f = font('fr600', 104)
        for k, ln in enumerate(fit(['When does', 'your year', 'really begin?'], f)):
            text(c, ln, MX, 440 + k * 116, f, NAVY, a)
        text(c, 'What you will learn', MX, 1356, font('in500', 30), TERRA, a)
        for k, ln in enumerate(fit(['Your life has seasons,', 'and each has its own first day'], font('fr500i', 52))):
            text(c, ln, MX, 1420 + k * 62, font('fr500i', 52), NAVY, a)
    i = I_ONE
    kicker(c, t, i, 'The picture')
    yh = head(c, t, i, ['One calendar', 'for everyone'])
    body(c, t, i, ['On January 1 the whole world', 'turns the same page.'], yh + 96)
    i = I_OWN
    kicker(c, t, i, 'Your own calendar')
    yh = head(c, t, i, ['Your life turns', 'its own pages'])
    body(c, t, i, ['Some seasons last weeks, some last', 'years. Each has its own first day.'], yh + 96)
    source(c, t, i, 'Drawn as an example. Your dates come from your own chart.', 2.4)
    i = I_MOON
    kicker(c, t, i, 'In Vedic astrology')
    head(c, t, i, ['The Moon sets', 'the dates'])
    body(c, t, i, ['They are worked out from where', 'the Moon was when you were born.'], 540)
    source(c, t, i, 'Dasha, a season of life · Brihat Parashara Hora Shastra, ch. 46')
    i = I_Q
    kicker(c, t, i, 'A question for you')
    f = font('fr500i', 76)
    for k, ln in enumerate(fit(['Think back over 2026.', 'On which day did', 'your year really turn?'], f)):
        d = 0.1 + 0.5 * (k > 0)
        text(c, ln, MX, 380 + k * 96 + slide(t, i, d), f, NAVY, sa(t, i, d))
    accent(c, t, i, 'Tell me in the comments.', 720, 1.7)
    i = I_TRY
    kicker(c, t, i, 'See yours')
    yh = head(c, t, i, ['Your next', 'twelve months'])
    body(c, t, i, ['Add your birth details. The first', 'three months open free.'], yh + 96)
    source(c, t, i, 'Year Ahead by Ask Sutram · all twelve months CA$21, paid once', 3.4)
    a = sa(t, I_END)
    if a > 0:
        text(c, 'YOUR YEAR AHEAD, FROM YOUR OWN CHART', W / 2, 760, font('in500', 30), TERRA, a, 'center')
        text(c, 'Start free', W / 2, 910, font('fr600', 128), NAVY, a, 'center')
        text(c, 'Link in bio', W / 2, 1020, font('fr500i', 66), TERRA_DK, a, 'center')
        text(c, 'asksutram.com', W / 2, 1120, font('in500', 40), ORANGE_DK, a, 'center')


SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    c.clear(skia.Color(*BG))
    draw_shared(c, t)
    draw_path(c, t)
    draw_moon(c, t)
    draw_months(c, t)
    scene_text(c, t)
    return SURF.makeImageSnapshot()


def stills(times, outdir=WORK + '/stills'):
    os.makedirs(outdir, exist_ok=True)
    for t in times:
        p = f'{outdir}/t{float(t):05.1f}.png'
        render(float(t)).save(p, skia.kPNG)
        print(p)


def scenes(outdir=WORK + '/scenes'):
    if os.path.isdir(outdir):
        shutil.rmtree(outdir)
    os.makedirs(outdir, exist_ok=True)
    names = []
    for n, (s0, s1) in enumerate(S):
        f0, f1 = round(s0 * FPS), round(s1 * FPS)
        final, tmp = f'{outdir}/scene{n + 1:02d}.mp4', f'{outdir}/scene{n + 1:02d}.tmp.mp4'
        pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
        for k in range(f0, f1):
            pr.stdin.write(render(k / FPS).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).tobytes())
        pr.stdin.close()
        if pr.wait() != 0:
            sys.exit(f'scene {n + 1} failed')
        os.replace(tmp, final)
        names.append(final)
    with open(f'{outdir}/list.txt', 'w') as fh:
        fh.writelines(f"file '{p}'\n" for p in names)


def build():
    """picture first, with a silent track; its own music comes from tools/reel/rescore.py (recipe: year-begins)"""
    scenes()
    out = os.path.join(REPO, 'posts', ID)
    os.makedirs(out, exist_ok=True)
    run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
    run('-f', 'concat', '-safe', '0', '-i', WORK + '/scenes/list.txt', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a',
        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '64k', '-shortest', '-movflags', '+faststart', WORK + '/final.tmp.mp4')
    shutil.move(WORK + '/final.tmp.mp4', f'{out}/{ID}-1.mp4')
    run('-i', f'{out}/{ID}-1.mp4', '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
        '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', WORK + '/x.tmp.mp4')
    shutil.move(WORK + '/x.tmp.mp4', f'{out}/{ID}-x.mp4')
    run('-ss', '3.4', '-i', f'{out}/{ID}-1.mp4', '-frames:v', '1', '-q:v', '2', f'{out}/{ID}-1.jpg')
    print('built', out, TOTAL)


if __name__ == '__main__':
    stills(sys.argv[2:]) if sys.argv[1] == 'stills' else build()
