"""Sutram Reel: "Your week, in one email". A short film for the free Sunday Letter (sutram.ca/newsletter).

Asked by Sumant, Mon 7 Dec 2026 9:53 AM: "After this mke video. To promote newsletter again". The Letter is "the number
one product" (his words, 28 Nov).

Every claim is what the live Letter does (project doc claude/sutram-letter-first.md, the door prompt of REDESIGN 16
and the Rhythm sentence bank): sent free every Sunday morning (9 AM Toronto); a reader joins with an email and one
unticked box ("Yes, add me to the free Sutram Letter by email. I can unsubscribe any time."; "No password, no card.
One email a week."); a reader with a full birth chart gets "Your week" first, seven days with one word each (Act,
Steady, Plan, Rest, with the legend words of the site) "from where the Moon travels each day, counted from your birth
chart"; then the sky at a glance for the next 30 days, the lesson with its sources, Through the lens (quotes), and a
fact from the reader's chart. Sections only in the 29 Nov rebuild in preview (the Moon this week, fasts and festival
days, verse of the week) are left out until it is published. The sample week is the made-up test chart's, 6 to 12 Dec
(Sun Act, Mon Steady, Tue Act, Wed Rest, Thu Rest, Fri Plan, Sat Act), shown without dates and labelled as a sample.

The look is the Reels' (two_wheels_one_sky.py): cream, flat shapes, large words held long, tanpura drone.

    python3 tools/reel/sunday_letter.py stills 3 10 ...
    python3 tools/reel/sunday_letter.py build
"""
import math, os, shutil, subprocess, sys
import skia

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import two_wheels_one_sky as T

W, H, FPS = 1080, 1920, 30
MX, TW = 96, 888
BG, BGH = T.BG, T.BGH
NAVY, SLATE, WARM = T.NAVY, T.SLATE, T.WARM
TERRA, TERRA_DK, ORANGE_DK = T.TERRA, T.TERRA_DK, T.ORANGE_DK
GOLD, GOLD_LT, BRASS = T.GOLD, T.GOLD_LT, T.BRASS
font, col, mixhex, paint, clamp, ramp, lerp, text, caps, block, sparkle, glow = (T.font, T.col, T.mixhex, T.paint, T.clamp, T.ramp, T.lerp,
                                                                                T.text, T.caps, T.block, T.sparkle, T.glow)
# the day words in the site's own colours (REDESIGN 13 config): fill, text
WORDS = {'Act': ('#A5542F', '#FFFFFF'), 'Steady': ('#E3EADF', '#3F5A3D'), 'Plan': ('#E2EAF1', '#3F5878'), 'Rest': ('#ECE7F1', '#5E4E7A')}
LEGEND = [('Act', 'move on what matters'), ('Steady', 'keep going'), ('Plan', 'prepare, launch later'), ('Rest', 'recover')]
WEEK = [('Sun', 'Act'), ('Mon', 'Steady'), ('Tue', 'Act'), ('Wed', 'Rest'), ('Thu', 'Rest'), ('Fri', 'Plan'), ('Sat', 'Act')]
PAPER = '#FFFDF8'
LINE = '#E6DCCB'

REPO = T.REPO
ID = 'sunday-letter'
WORK = f'/tmp/reel/{ID}'

S = [(0, 5.5), (5.5, 15), (15, 23), (23, 32.5), (32.5, 40), (40, 48.5), (48.5, 56)]
TOTAL = 56.0


def sa(t, i, delay=0.0):
    s0, s1 = S[i]
    if t < s0 or t >= s1:
        return 0.0
    a = ramp(t, s0 + 0.15 + delay, s0 + 1.0 + delay)
    if i < len(S) - 1:
        a *= 1 - ramp(t, s1 - 0.6, s1)
    return a


def slide(t, i, delay=0.0):
    return 24 * (1 - ramp(t, S[i][0] + 0.15 + delay, S[i][0] + 1.1 + delay))


def head(c, t, i, s, y=330, delay=0.0):
    return block(c, s, MX, y + slide(t, i, delay), font('fr500i', 76), NAVY, sa(t, i, delay), 88)


def body(c, t, i, s, y, delay=0.0):
    return block(c, s, MX, y + slide(t, i, delay), font('in400', 44), SLATE, sa(t, i, delay), 60)


def va(t, t0, t1, fin=0.9, fout=0.6):
    if t < t0 or t >= t1:
        return 0.0
    return ramp(t, t0, t0 + fin) * (1 - ramp(t, t1 - fout, t1))


def rrect(l, t_, r, b, rad):
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, t_, r, b), rad, rad)


# ---------------- the envelope ----------------
def flame(c, x, y, s, hexc, a):
    p = skia.Path()
    p.moveTo(x, y - 1.0 * s)
    p.cubicTo(x + 0.55 * s, y - 0.45 * s, x + 0.62 * s, y + 0.15 * s, x + 0.36 * s, y + 0.52 * s)
    p.cubicTo(x + 0.18 * s, y + 0.76 * s, x - 0.18 * s, y + 0.76 * s, x - 0.36 * s, y + 0.52 * s)
    p.cubicTo(x - 0.62 * s, y + 0.15 * s, x - 0.55 * s, y - 0.45 * s, x, y - 1.0 * s)
    p.close()
    c.drawPath(p, paint(hexc, a))


def envelope(c, cx, cy, w, h, a, open_=0.0, t=0.0, part='all'):
    """a cream envelope with a terracotta seal; open_ lifts the flap. part: 'back', 'front' or 'all'"""
    if a <= 0.003:
        return
    l, r, tp, bt = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    if part in ('back', 'all'):
        c.drawRRect(rrect(l + 6, tp + 10, r + 6, bt + 10, 18), paint('#000000', a * 0.06))
        c.drawRRect(rrect(l, tp, r, bt, 18), paint('#EADFC9', a))
        c.drawRRect(rrect(l, tp, r, bt, 18), paint(BRASS, a * 0.5, True, 2))
        if open_ >= 0.5:
            fy = lerp(cy + h * 0.12, tp - h * 0.55, ease_(open_))
            q = skia.Path()
            q.moveTo(l, tp)
            q.lineTo(cx, fy)
            q.lineTo(r, tp)
            q.close()
            c.drawPath(q, paint('#F7EFE0', a))
            c.drawPath(q, paint(BRASS, a * 0.5, True, 2))
    if part in ('front', 'all'):
        # the pocket: the two side folds and the bottom fold, in front of whatever is inside
        p = skia.Path()
        p.moveTo(l, tp + 8)
        p.lineTo(cx, cy + h * 0.16)
        p.lineTo(r, tp + 8)
        p.lineTo(r, bt - 18)
        p.quadTo(r, bt, r - 18, bt)
        p.lineTo(l + 18, bt)
        p.quadTo(l, bt, l, bt - 18)
        p.close()
        c.drawPath(p, paint('#F3E9D6', a))
        c.drawPath(p, paint(BRASS, a * 0.5, True, 2))
        v = skia.Path()
        v.moveTo(l + 4, bt - 4)
        v.lineTo(cx, cy + h * 0.16)
        v.lineTo(r - 4, bt - 4)
        c.drawPath(v, paint(BRASS, a * 0.3, True, 2))
        if open_ < 0.5:
            fy = lerp(cy + h * 0.12, tp - h * 0.55, ease_(open_))
            q = skia.Path()
            q.moveTo(l, tp)
            q.lineTo(cx, fy)
            q.lineTo(r, tp)
            q.close()
            c.drawPath(q, paint('#EDE0C8', a))
            c.drawPath(q, paint(BRASS, a * 0.5, True, 2))
            sa_ = a * (1 - ramp(open_, 0.0, 0.3))
            c.drawCircle(cx, cy + h * 0.1, 46 * w / 560, paint(TERRA, sa_))
            c.drawCircle(cx, cy + h * 0.1, 46 * w / 560, paint(TERRA_DK, sa_ * 0.6, True, 3))
            flame(c, cx, cy + h * 0.1 + 4 * w / 560, 26 * w / 560, '#FBE6D5', sa_)


def ease_(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


# ---------------- the Letter, drawn as a card ----------------
CARD_L, CARD_R = 120, 960


def tile(c, x, y, w, h, day, word, a, outline=False):
    fill, ink = WORDS[word]
    c.drawRRect(rrect(x, y, x + w, y + h, 14), paint(fill, a))
    if outline:
        c.drawRRect(rrect(x, y, x + w, y + h, 14), paint(NAVY, a, True, 3))
    text(c, day.upper(), x + w / 2, y + 38, font('in500', 22), ink, a * 0.85, 'center')
    text(c, word, x + w / 2, y + h - 26, font('in500', 26), ink, a, 'center')


def week_row(c, y, a, t, t0, step=0.35):
    """seven tiles, coming in one by one from t0"""
    n = 7
    gap = 10
    w = (CARD_R - CARD_L - 2 * 28 - gap * (n - 1)) / n
    for k, (d, wd) in enumerate(WEEK):
        u = ramp(t, t0 + k * step, t0 + k * step + 0.5)
        if u <= 0.003:
            continue
        x = CARD_L + 28 + k * (w + gap)
        tile(c, x, y + 18 * (1 - u), w, 118, d, wd, a * u, outline=(k == 0))


def legend(c, y, a, t, t0):
    for k, (wd, mean) in enumerate(LEGEND):
        u = ramp(t, t0 + 0.5 * k, t0 + 0.5 * k + 0.6)
        if u <= 0.003:
            continue
        fill, ink = WORDS[wd]
        yy = y + k * 66
        c.drawRRect(rrect(CARD_L + 40, yy - 30, CARD_L + 76, yy + 6, 8), paint(fill, a * u))
        c.drawRRect(rrect(CARD_L + 40, yy - 30, CARD_L + 76, yy + 6, 8), paint(ink if wd != 'Act' else fill, a * u * 0.8, True, 1.5))
        f1 = font('in500', 38)
        text(c, wd, CARD_L + 98, yy, f1, NAVY, a * u)
        text(c, mean, CARD_L + 98 + f1.measureText(wd) + 20, yy, font('in400', 36), SLATE, a * u)


def masthead(c, y, a):
    text(c, 'The Sutram Letter', W / 2, y, font('fr600', 50), NAVY, a, 'center')
    text(c, 'Sunday', W / 2, y + 42, font('fr500i', 30), TERRA_DK, a, 'center')
    c.drawLine(CARD_L + 40, y + 70, CARD_R - 40, y + 70, paint(LINE, a, True, 2))


def section(c, y, title, a, kind, t, t0):
    """one band of the Letter: a small capital title and a drawn hint of what it holds"""
    if a <= 0.003:
        return
    caps(c, title, CARD_L + 40, y, 22, TERRA_DK, a, 'left', 0.16)
    if kind == 'sky':
        y0 = y + 48
        c.drawLine(CARD_L + 40, y0, CARD_R - 40, y0, paint(BRASS, a * 0.6, True, 3))
        for k, u_ in enumerate((0.08, 0.27, 0.41, 0.66, 0.9)):
            x = lerp(CARD_L + 40, CARD_R - 40, u_)
            g = ramp(t, t0 + 0.2 * k, t0 + 0.2 * k + 0.4)
            c.drawCircle(x, y0, 9, paint(TERRA if k % 2 == 0 else GOLD, a * g))
        text(c, 'today', CARD_L + 40, y0 + 40, font('in400', 22), WARM, a, 'left')
        text(c, '30 days', CARD_R - 40, y0 + 40, font('in400', 22), WARM, a, 'right')
    elif kind == 'lesson':
        for k, wpart in enumerate((0.92, 0.85, 0.6)):
            c.drawRRect(rrect(CARD_L + 40, y + 30 + 30 * k, CARD_L + 40 + (CARD_R - CARD_L - 80) * wpart, y + 44 + 30 * k, 7), paint('#E9E1D2', a))
        text(c, 'with its sources', CARD_L + 40, y + 150, font('fr500i', 26), WARM, a, 'left')
    elif kind == 'lens':
        text(c, '“', CARD_L + 36, y + 96, font('fr600', 96), GOLD, a, 'left')
        for k, wpart in enumerate((0.7, 0.55)):
            c.drawRRect(rrect(CARD_L + 100, y + 42 + 30 * k, CARD_L + 100 + (CARD_R - CARD_L - 140) * wpart, y + 56 + 30 * k, 7), paint('#ECE6F6', a))
    elif kind == 'chart':
        sz = 120
        x0, y0 = CARD_L + 40, y + 26
        Hs = {1: [(sz / 2, 0), (3 * sz / 4, sz / 4), (sz / 2, sz / 2), (sz / 4, sz / 4)]}
        pts = [(x0 + px, y0 + py) for px, py in Hs[1]]
        pth = skia.Path()
        pth.moveTo(*pts[0])
        for p in pts[1:]:
            pth.lineTo(*p)
        pth.close()
        c.drawPath(pth, paint('#FFEFCB', a))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + sz, y0 + sz), paint(BRASS, a, True, 2))
        c.drawLine(x0, y0, x0 + sz, y0 + sz, paint(BRASS, a, True, 2))
        c.drawLine(x0 + sz, y0, x0, y0 + sz, paint(BRASS, a, True, 2))
        dp = skia.Path()
        dp.moveTo(x0 + sz / 2, y0)
        dp.lineTo(x0 + sz, y0 + sz / 2)
        dp.lineTo(x0 + sz / 2, y0 + sz)
        dp.lineTo(x0, y0 + sz / 2)
        dp.close()
        c.drawPath(dp, paint(BRASS, a, True, 2))
        for k, wpart in enumerate((0.62, 0.5, 0.36)):
            c.drawRRect(rrect(x0 + sz + 30, y0 + 22 + 30 * k, x0 + sz + 30 + (CARD_R - CARD_L - sz - 110) * wpart, y0 + 36 + 30 * k, 7), paint('#E2EAF1', a))


def letter_card(c, top, a, t, show, bottom=None):
    """the Letter as a white card from top to bottom; show: what is drawn on it"""
    if a <= 0.003:
        return
    bottom = bottom or top + 640
    c.drawRRect(rrect(CARD_L + 6, top + 10, CARD_R + 6, bottom + 10, 28), paint('#000000', a * 0.05))
    c.drawRRect(rrect(CARD_L, top, CARD_R, bottom, 28), paint(PAPER, a))
    c.drawRRect(rrect(CARD_L, top, CARD_R, bottom, 28), paint(LINE, a, True, 2))
    c.save()
    c.clipRRect(rrect(CARD_L, top, CARD_R, bottom, 28), doAntiAlias=True)
    masthead(c, top + 74, a)
    for fn in show:
        fn()
    c.restore()


def icon(c, kind, x, y, a):
    """a small drawing for each part of the Letter, in a 76 px box at (x, y)"""
    if kind == 'week':
        for k, (_, wd) in enumerate(WEEK):
            fill, ink = WORDS[wd]
            c.drawRRect(rrect(x + k * 11, y + 22, x + k * 11 + 9, y + 54, 3), paint(fill, a))
            if wd != 'Act':
                c.drawRRect(rrect(x + k * 11, y + 22, x + k * 11 + 9, y + 54, 3), paint(ink, a * 0.5, True, 1))
    elif kind == 'sky':
        c.drawLine(x, y + 38, x + 76, y + 38, paint(BRASS, a, True, 3))
        for k, u_ in enumerate((0.1, 0.45, 0.85)):
            c.drawCircle(x + 76 * u_, y + 38, 7, paint(TERRA if k != 1 else GOLD, a))
    elif kind == 'lesson':
        p = skia.Path()
        p.moveTo(x + 38, y + 20)
        p.quadTo(x + 18, y + 12, x + 2, y + 18)
        p.lineTo(x + 2, y + 60)
        p.quadTo(x + 18, y + 54, x + 38, y + 62)
        p.quadTo(x + 58, y + 54, x + 74, y + 60)
        p.lineTo(x + 74, y + 18)
        p.quadTo(x + 58, y + 12, x + 38, y + 20)
        p.close()
        c.drawPath(p, paint('#ECE6F6', a))
        c.drawPath(p, paint('#7E72B8', a, True, 2.5))
        c.drawLine(x + 38, y + 20, x + 38, y + 62, paint('#7E72B8', a, True, 2.5))
    elif kind == 'lens':
        text(c, '“', x + 38, y + 84, font('fr600', 110), GOLD, a, 'center')
    elif kind == 'chart':
        sz = 64
        x0, y0 = x + 6, y + 6
        pth = skia.Path()
        pth.moveTo(x0 + sz / 2, y0)
        pth.lineTo(x0 + 3 * sz / 4, y0 + sz / 4)
        pth.lineTo(x0 + sz / 2, y0 + sz / 2)
        pth.lineTo(x0 + sz / 4, y0 + sz / 4)
        pth.close()
        c.drawPath(pth, paint('#FFE2A8', a))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + sz, y0 + sz), paint(BRASS, a, True, 2))
        c.drawLine(x0, y0, x0 + sz, y0 + sz, paint(BRASS, a, True, 2))
        c.drawLine(x0 + sz, y0, x0, y0 + sz, paint(BRASS, a, True, 2))
        dp = skia.Path()
        dp.moveTo(x0 + sz / 2, y0)
        dp.lineTo(x0 + sz, y0 + sz / 2)
        dp.lineTo(x0 + sz / 2, y0 + sz)
        dp.lineTo(x0, y0 + sz / 2)
        dp.close()
        c.drawPath(dp, paint(BRASS, a, True, 2))


INSIDE = [('week', 'Your week', 'seven days, one word each'), ('sky', 'Sky at a glance', 'the next 30 days'),
          ('lesson', 'The lesson', 'in plain words, with its sources'), ('lens', 'Through the lens', 'quotes from great teachers'),
          ('chart', 'From your chart', 'one fact each week, in plain words')]


def inside_list(c, top, a, t, times, focus=None):
    """the parts of every Letter, one row each; times: when each row comes in; focus: the row to light"""
    for k, (kind, title, sub) in enumerate(INSIDE):
        u = ramp(t, times[k], times[k] + 0.6) if times[k] is not None else 0.0
        if u <= 0.003:
            continue
        y = top + 140 + k * 118
        dim = 1.0 if focus is None or focus == k else 0.35
        aa = a * u * dim
        if focus == k:
            c.drawRRect(rrect(CARD_L + 22, y - 10, CARD_R - 22, y + 96, 18), paint('#FBE6D5', a * u))
        icon(c, kind, CARD_L + 46, y, aa)
        text(c, title, CARD_L + 156, y + 40, font('in500', 38), NAVY, aa)
        text(c, sub, CARD_L + 156, y + 80, font('in400', 30), SLATE, aa)
        if k < len(INSIDE) - 1:
            c.drawLine(CARD_L + 40, y + 108, CARD_R - 40, y + 108, paint(LINE, aa, True, 1.5))


# ---------------- the sign-up form ----------------
def form(c, y, a, t, t0):
    if a <= 0.003:
        return
    l, r = CARD_L, CARD_R
    c.drawRRect(rrect(l, y, r, y + 96, 20), paint(PAPER, a))
    c.drawRRect(rrect(l, y, r, y + 96, 20), paint(LINE, a, True, 2))
    addr = 'you@email.com'
    n = int(clamp((t - t0) / 1.4, 0, 1) * len(addr))
    shown = addr[:n]
    f = font('in400', 40)
    if n == 0:
        text(c, 'Your email', l + 32, y + 62, f, '#A79F90', a)
    else:
        text(c, shown, l + 32, y + 62, f, NAVY, a)
    if (t * 2) % 2 < 1.2 and n < len(addr) + 1:
        cx_ = l + 32 + f.measureText(shown) + 4
        c.drawLine(cx_, y + 28, cx_, y + 70, paint(NAVY, a * 0.8, True, 2.5))
    # the tick, unticked until the reader ticks it
    tk = ramp(t, t0 + 2.0, t0 + 2.4)
    by = y + 140
    c.drawRRect(rrect(l, by, l + 48, by + 48, 10), paint(PAPER, a))
    c.drawRRect(rrect(l, by, l + 48, by + 48, 10), paint(NAVY, a, True, 3))
    if tk > 0.003:
        c.drawRRect(rrect(l, by, l + 48, by + 48, 10), paint(TERRA, a * tk))
        p = skia.Path()
        p.moveTo(l + 11, by + 25)
        p.lineTo(l + 20, by + 35)
        p.lineTo(l + 38, by + 14)
        c.drawPath(p, paint('#FFFFFF', a * tk, True, 5))
    block(c, 'Yes, add me to the free Sutram Letter by email. I can unsubscribe any time.', l + 72, by + 32, font('in400', 34), NAVY, a, 46, maxw=r - l - 72)


# ---------------- scene visuals ----------------
def visuals(c, t):
    # 0 cover: the envelope, sealed. 1: it opens and the Letter rises out of it
    s1 = S[1][0]
    op = ramp(t, s1 + 0.5, s1 + 1.5)
    rise = ramp(t, s1 + 1.3, s1 + 3.2)
    ea = va(t, 0.2, s1 + 3.6, 0.9, 0.7)
    ey = 1250 + 8 * math.sin(t * 1.4) + 520 * ramp(t, s1 + 2.2, s1 + 3.6)
    W_E, H_E = 620, 400
    if ea > 0:
        for k in range(12):
            ang = k * 2.39996
            rr = 360 + 50 * ((k * 37) % 5) / 5
            sparkle(c, 540 + rr * math.cos(ang), 1250 + rr * 0.75 * math.sin(ang), 8 + (k % 3) * 4, GOLD, ea * (0.3 + 0.3 * math.sin(t * 1.5 + k)) * (1 - op))
        envelope(c, 540, ey, W_E, H_E, ea, op, t, 'back')
    # the Letter with your week (scenes 1 and 2)
    a = va(t, s1 + 1.3, S[2][1], 0.4, 0.6)
    if a > 0:
        top = lerp(ey - 120, 830, rise)

        def wk():
            caps(c, 'Your week', CARD_L + 40, top + 196, 26, TERRA_DK, a, 'left', 0.16)
            text(c, 'a sample week', CARD_R - 40, top + 196, font('fr500i', 30), WARM, a * ramp(t, s1 + 5.0, s1 + 5.8), 'right')
            week_row(c, top + 222, a, t, s1 + 2.8)
            legend(c, top + 424, a, t, S[2][0] + 0.8)
        if rise < 1:
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(0, 0, W, ey + H_E / 2 - 4))
            letter_card(c, top, a, t, [wk], top + 690)
            c.restore()
        else:
            letter_card(c, top, a, t, [wk], top + 690)
    if ea > 0:
        envelope(c, 540, ey, W_E, H_E, ea, op, t, 'front')
    # 3 and 4: what is inside every Letter
    s0, s1_ = S[3][0], S[4][1]
    a = va(t, s0 + 0.2, s1_)
    if a > 0:
        top = 800
        times = [s0 + 0.9, s0 + 1.8, s0 + 2.8, s0 + 3.8, S[4][0] + 0.8]
        focus = 4 if t >= S[4][0] + 0.8 else None
        letter_card(c, top, a, t, [lambda: inside_list(c, top, a, t, times, focus)], top + 740)
    # 5: join with an email and one tick
    s0, s1 = S[5]
    a = va(t, s0 + 0.2, s1)
    if a > 0:
        form(c, 900, a, t, s0 + 1.2)
        ea = ramp(t, s0 + 4.6, s0 + 5.4)
        if ea > 0:
            x = lerp(540, 1300, ramp(t, s0 + 6.2, s0 + 7.6))
            y = lerp(1330, 1150, ramp(t, s0 + 6.2, s0 + 7.6))
            envelope(c, x, y, 300, 190, a * ea, 0.0, t)
    # 6: end, the sealed envelope small
    s0, s1 = S[6]
    a = va(t, s0 + 0.2, s1 + 1, 0.9, 0.01)
    if a > 0:
        envelope(c, 540, 640, 300, 190, a, 0.0, t)


def scene_text(c, t):
    i = 0
    caps(c, 'The Sutram Letter', MX, 300 + slide(t, i, 0.0), 30, TERRA, sa(t, i, 0.0), 'left', 0.12)
    a = sa(t, i, 0.25)
    for k, ln in enumerate(['Your week,', 'in one email']):
        text(c, ln, MX, 430 + k * 108 + slide(t, i, 0.25), font('fr600', 104), NAVY, a)
    text(c, 'Free, every Sunday.', MX, 700 + slide(t, i, 0.6), font('fr400i', 54), SLATE, sa(t, i, 0.6))
    i = 1
    yh = head(c, t, i, 'It opens on your week.')
    body(c, t, i, 'Add your birth details once. Every Sunday the Letter starts with your next seven days, one word each, from where the Moon travels through your chart.', yh + 100, 0.5)
    i = 2
    yh = head(c, t, i, 'Four words for your days.')
    body(c, t, i, 'So you know when to push, when to keep going, when to prepare and when to rest.', yh + 100, 0.5)
    i = 3
    yh = head(c, t, i, 'Then the sky, and a lesson.')
    body(c, t, i, 'The sky at a glance for the next 30 days. One lesson in plain words, with its sources. Quotes from great teachers on the week’s idea.', yh + 100, 0.5)
    i = 4
    yh = head(c, t, i, 'And something from your own chart.')
    body(c, t, i, 'Each week, a fact from your chart, in plain words.', yh + 100, 0.5)
    i = 5
    yh = head(c, t, i, 'Free. An email and one tick.')
    body(c, t, i, 'No password, no card. One email a week. Unsubscribe any time.', yh + 100, 0.5)
    i = 6
    a = sa(t, i, 0.5)
    if a > 0:
        dy = slide(t, i, 0.5)
        text(c, 'Your week, every Sunday.', W / 2, 900 + dy, font('fr500i', 60), NAVY, a, 'center')
        text(c, 'sutram.ca/newsletter', W / 2, 1000 + dy, font('in500', 56), ORANGE_DK, a, 'center')
    a = sa(t, i, 1.4)
    if a > 0:
        dy = slide(t, i, 1.4)
        text(c, 'Sutram', W / 2, 1200 + dy, font('fr600', 112), NAVY, a, 'center')
        text(c, 'asksutram.com', W / 2, 1270 + dy, font('in500', 40), SLATE, a, 'center')
        text(c, 'Know yourself · Know your time', W / 2, 1330 + dy, font('in400', 34), SLATE, a, 'center')


SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    c.clear(skia.Color(*BG))
    visuals(c, t)
    # the words sit on a cream band so the rising Letter never runs under them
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
