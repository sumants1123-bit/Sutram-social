"""Sutram Reel: "Who you think you are, and who you really are". Two birds on one tree, in one picture.

Asked by Sumant, Wed 9 Dec 2026 9:50 AM Toronto: "all the videos and the post should have an opening ... slide intro
clearly mentioning the topic in plain words, no astrology, no philosophy ... two birds on the [tree], again like who you
think you are and who you really are ... And then at the bottom ... understanding sun, moon through the concept or
whatever astrology concept you're learning. So people really know what is it, and everybody can relate to it ... and then
explanations underneath from philosophy and astrology and psychology ... Share me one to review."

So the opening says the topic in plain words, and at the bottom what you learn about your chart. Then the picture, taken
apart one bird at a time, then the same two in psychology, then in a birth chart, then one question to carry.
Drawn flat in the chariot Reel's look (cream, cut paper with a cream edge, large words held long). One tree in a window;
the camera moves, the picture never leaves.

Sources, each opened on 9 Dec 2026:
- The two birds: Mundaka Upanishad 3.1.1 and 3.1.2, Max Muller's translation (Sacred Books of the East 15),
  sacred-texts.com/hin/sbe15/sbe15020.htm. Two companions on one tree, one eats the sweet fruit, the other looks on;
  sunk on the same tree a person grieves, and when he sees the other, contented, his grief passes away.
- Psychology: William James, The Principles of Psychology (1890), chapter X, The Consciousness of Self, p. 371
  (psychclassics.yorku.ca/James/Principles/prin10.htm): the words ME and I for the person that is known and the
  thought that knows.
- The chart: Brihat Parashara Hora Shastra 3.12 to 3.13, R. Santhanam's translation at archive.org: the Sun is the soul
  of all, the Moon is the mind. Matching them to the two birds is Sutram's reading and is marked so on screen.
- The question at the end is the mirror question of Lesson 2 of the course Who am I? by Sutram, word for word
  (plan/koham_course_brief.txt).
No chart of any person and no engine value.

    python3 tools/reel/two_birds_on_one_tree.py stills 3 12 22 ...   look at every still at full size first
    python3 tools/reel/two_birds_on_one_tree.py build               scenes, concat, drone, mux into posts/<ID>/
"""
import math, os, shutil, subprocess, sys
import skia

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seven_grahas_one_life as M
from seven_grahas_one_life import (W, H, FPS, MX, TW, BG, BGH, NAVY, SLATE, WARM, TERRA, TERRA_DK, ORANGE_DK, GOLD, GOLD_LT, BRASS,
                                   font, col, paint, clamp, ease, ramp, lerp, text, block, Cut, with_alpha, mixhex, trio, part_of)

REPO = M.REPO
ID = 'two-birds-on-one-tree'
WORK = f'/tmp/reel/{ID}'

LEAF = mixhex('#7FA06C', BGH, 0.62)
LEAF_DK = mixhex('#7FA06C', BGH, 0.36)
TRUNK = '#8C6E52'
SKY = mixhex(BGH, '#BCD3DA', 0.34)
HILL = mixhex(BGH, '#B5B083', 0.50)
EATER = trio('#6F86A8', 0.72, 0.42)          # the Moon's blue-grey: the mind
WATCH = trio('#D9A441', 0.72, 0.36)          # the seer's gold
SWEET, BITTER = '#D5753A', '#5E5674'
MOONC, SUNC = '#8B97A8', '#D5873A'
PAPER = '#FFFAF0'

# ---------------- timing ----------------
S = [(0, 6.5), (6.5, 16.5), (16.5, 27.5), (27.5, 37.5), (37.5, 49.5), (49.5, 61.5), (61.5, 72.5), (72.5, 86.5), (86.5, 97.5), (97.5, 104.0)]
TOTAL = S[-1][1]
I_PIC, I_EAT, I_WATCH, I_THINK, I_REAL, I_PSY, I_CHART, I_ASK, I_END = 1, 2, 3, 4, 5, 6, 7, 8, 9
T_TURN = S[I_REAL][0] + 2.2                  # the first bird turns round and looks up

# the window the tree lives in, and where the camera looks in each scene: (zoom, focus x, focus y, screen y of the focus)
WX0, WX1, WY0 = 60, 1020, 800
CAM = [(0.80, 540, 1120, 1068), (0.98, 540, 1120, 1124), (1.70, 330, 1150, 1140), (1.30, 610, 1075, 1130), (1.90, 345, 1140, 1150),
       (1.25, 585, 1085, 1130), (1.25, 585, 1085, 1130), (1.12, 570, 1090, 1125), (0.98, 540, 1120, 1124), (0.98, 540, 1120, 1124)]

EX, EY = 372, 1168                            # the first bird's feet, on the low branch
WXB, WYB = 770, 1002                          # the second bird's feet, on the high branch
FRX, FRY = 244, 1202                          # the fruit, hanging from the twig


def scene_of(t):
    for i, (s0, s1) in enumerate(S):
        if s0 <= t < s1:
            return i
    return len(S) - 1


def cam(t):
    i = scene_of(t)
    if i == 0:
        return CAM[0]
    u = ramp(t, S[i][0], S[i][0] + 1.6)
    a, b = CAM[i - 1], CAM[i]
    return tuple(lerp(a[j], b[j], u) for j in range(4))


def wy1(t):
    return lerp(1330, 1440, ramp(t, S[1][0], S[1][0] + 1.3))


# ---------------- the two birds ----------------
def bump(x):
    return math.sin(math.pi * x) if 0.0 < x < 1.0 else 0.0


def pecks(t):
    """when the first bird's beak goes down"""
    out = [1.2, 3.6]
    s = S[I_PIC][0]
    out += [s + 3.2, s + 5.6, s + 8.0]
    s = S[I_EAT][0]
    out += [s + 1.4, s + 2.1, s + 2.8, s + 5.6, s + 6.3, s + 9.2, s + 9.9]
    s = S[I_WATCH][0]
    out += [s + 1.6, s + 3.8, s + 6.0, s + 8.2]
    return out


PECKS = pecks(0)
T_RECOIL = S[I_EAT][0] + 6.95


def eater_pose(t):
    """x scale (-1 faces left, +1 faces right), tilt in degrees (positive: beak down), eyes shut"""
    tilt = 6 + 2 * math.sin(1.3 * t)
    for tp in PECKS:
        tilt += 46 * bump((t - tp) / 0.55)
    tilt -= 24 * bump((t - T_RECOIL) / 0.9)                          # the bitter one
    s4 = S[I_THINK][0]
    droop = ramp(t, s4 + 1.2, s4 + 2.6) * (1 - ramp(t, T_TURN - 0.4, T_TURN + 0.3))
    tilt += 14 * droop
    shut = (s4 + 2.0) < t < (T_TURN - 0.2)
    f = ramp(t, T_TURN, T_TURN + 0.5)
    xs = lerp(-1.0, 1.0, f)
    up = ramp(t, T_TURN + 0.4, T_TURN + 1.5)
    tilt = lerp(tilt, -24 + 1.5 * math.sin(1.1 * t), up)
    return xs, tilt, shut


def eater_xy(t):
    """where the first bird's feet are: it hops a little up the branch as it turns round"""
    f = ramp(t, T_TURN, T_TURN + 0.5)
    return EX + 46 * f, EY + 13 * f - 20 * math.sin(math.pi * f)


def bird(c, x, y, P, xs=1.0, tilt=0.0, s=1.0, shut=False, a=1.0, beak='#C98A3A'):
    """a bird of cut paper; (x, y) is where its feet are; drawn facing right, xs flips it"""
    mid, dark = P['mid'], P['dark']
    if abs(xs) < 0.04:
        xs = 0.04 if xs >= 0 else -0.04

    def fn():
        c.save()
        c.translate(x, y)
        c.scale(xs * s, s)
        c.drawLine(-8, -16, -8, 3, paint(dark, 1.0, True, 5))
        c.drawLine(10, -16, 10, 3, paint(dark, 1.0, True, 5))
        c.rotate(tilt)
        Cut().cap((-38, -36), (-108, -12), 13, 7).draw(c, dark)
        c.save()
        c.rotate(-12, 0, -42)
        Cut().oval(-58, -78, 58, -6).draw(c, mid)
        c.restore()
        Cut().circle(46, -84, 26).draw(c, mid)
        bk = skia.Path()
        bk.moveTo(66, -93)
        bk.lineTo(96, -82)
        bk.lineTo(66, -74)
        bk.close()
        Cut().add(bk).draw(c, beak, 3.0)
        w = skia.Path()
        w.moveTo(-34, -60)
        w.cubicTo(-6, -80, 40, -62, 30, -36)
        w.cubicTo(8, -22, -26, -28, -34, -60)
        w.close()
        Cut().add(w).draw(c, dark, 3.0)
        if shut:
            e = skia.Path()
            e.moveTo(47, -87)
            e.quadTo(53, -82, 59, -87)
            c.drawPath(e, paint(NAVY, 1.0, True, 3))
        else:
            c.drawCircle(53, -88, 5, paint(NAVY))
            c.drawCircle(51.4, -89.6, 1.7, paint('#FFFFFF', 0.9))
        c.restore()
    with_alpha(c, a, fn)


def glow(c, x, y, r, a, hexc=GOLD_LT):
    if a <= 0.003:
        return
    sh = skia.Paint(AntiAlias=True)
    sh.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col(hexc, a), col(hexc, 0.0)]))
    c.drawCircle(x, y, r, sh)


def fruit_state(t):
    """(colour, size 0..1, how far it has dropped)"""
    s = S[I_EAT][0]
    lt = t - s
    if lt < 0:
        return SWEET, 1.0, 0.0
    if t >= S[I_WATCH][0]:
        return SWEET, lerp(0.5, 1.0, ramp(t, S[I_WATCH][0] + 0.2, S[I_WATCH][0] + 1.2)), 0.0
    hit = 0.27
    if lt < 3.7:                                                     # the sweet one, eaten in three bites
        size = 1.0
        for k, tp in enumerate((1.4, 2.1, 2.8)):
            size -= 0.25 * ramp(lt, tp + hit, tp + hit + 0.12)
        size *= 1 - ramp(lt, 3.2, 3.7)
        return SWEET, size, 0.0
    if lt < 8.0:                                                     # the bitter one, two bites and it is dropped
        size = ramp(lt, 3.9, 4.7)
        for tp in (5.6, 6.3):
            size -= 0.2 * ramp(lt, tp + hit, tp + hit + 0.12)
        return BITTER, size, ramp(lt, 7.2, 7.9)
    size = ramp(lt, 8.0, 8.8)                                        # and a sweet one again
    for tp in (9.2, 9.9):
        size -= 0.25 * ramp(lt, tp + hit, tp + hit + 0.12)
    return SWEET, size, 0.0


def fruit(c, t):
    hexc, size, drop = fruit_state(t)
    c.drawLine(FRX, FRY - 28, FRX, FRY - 12, paint(TRUNK, 1.0, True, 4))
    if size <= 0.02:
        return
    y = FRY + 190 * drop * drop
    r = 6 + 13 * size

    def fn():
        Cut().circle(FRX, y, r).draw(c, hexc, 3.0)
        c.drawCircle(FRX - r * 0.3, y - r * 0.3, r * 0.28, paint('#FFFFFF', 0.4))
    with_alpha(c, 1 - drop, fn)


def tag(c, s, x, y, a, rot=0.0, f=None, ink=TERRA_DK, h=34.0, padx=13.0):
    """a small paper label, in the picture's own space"""
    if a <= 0.003:
        return
    f = f or font('in500', 20)
    w = f.measureText(s) + 2 * padx

    def fn():
        c.save()
        c.rotate(rot, x, y)
        Cut().rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 7).draw(c, PAPER, 2.5)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2), 7, 7),
                    paint(mixhex(ink, BGH, 0.55), 1.0, True, 1.4))
        text(c, s, x, y + f.getSize() * 0.36, f, ink, 1.0, 'center')
        c.restore()
    with_alpha(c, a, fn)


TAGS = [('my win', 196, 1046, -5), ('my loss', 512, 1030, 4), ('my mood', 436, 1262, -3), ('my story', 172, 1246, 5)]


def tree(c, t):
    """the whole picture, in its own space"""
    Cut().oval(-260, 1404, 1340, 1760).draw(c, HILL, 0)
    for x, y, r in ((380, 1040, 190), (600, 990, 205), (770, 1080, 165), (520, 1130, 160), (280, 1120, 135)):
        Cut().circle(x, y, r).draw(c, LEAF, 5.0)
    for x, y, r in ((470, 905, 46), (690, 870, 38), (300, 1010, 34), (850, 1130, 40), (610, 1200, 36)):
        Cut().circle(x, y, r).draw(c, LEAF_DK, 4.0)
    ex, ey = eater_xy(t)
    # the Moon and the Sun, behind the birds
    a7 = ramp(t, S[I_CHART][0] + 1.6, S[I_CHART][0] + 2.6) * (1 - ramp(t, S[I_ASK][1] - 0.7, S[I_ASK][1]))
    if a7 > 0.003:
        def discs():
            Cut().circle(ex - 8, ey - 74, 124).draw(c, mixhex(MOONC, BGH, 0.52), 5.0)
            sx, sy = WXB - 6, WYB - 74
            for k in range(12):
                ang = k * math.pi / 6 + 0.15 * t
                c.drawLine(sx + 122 * math.cos(ang), sy + 122 * math.sin(ang), sx + 146 * math.cos(ang), sy + 146 * math.sin(ang),
                           paint(mixhex(SUNC, BGH, 0.25), 1.0, True, 7))
            Cut().circle(sx, sy, 108).draw(c, mixhex(SUNC, BGH, 0.5), 5.0)
        with_alpha(c, a7, discs)
    cut = Cut()
    cut.cap((540, 1470), (540, 1202), 40, 25)
    cut.cap((540, 1240), (330, 1168), 22, 13)
    cut.cap((330, 1168), (212, 1176), 13, 8)
    cut.cap((540, 1202), (700, 1022), 23, 13)
    cut.cap((700, 1022), (846, 1000), 13, 8)
    cut.draw(c, TRUNK, 4.0)
    fruit(c, t)
    # the second bird: it only watches
    g = 0.42
    g = lerp(g, 0.95, ramp(t, S[I_WATCH][0] + 0.8, S[I_WATCH][0] + 2.0) * (1 - ramp(t, S[I_WATCH][1] - 0.8, S[I_WATCH][1])))
    g = lerp(g, 1.0, ramp(t, T_TURN + 0.6, T_TURN + 1.8) * (1 - ramp(t, S[I_REAL][1] - 0.8, S[I_REAL][1])))
    pulse = 1 + 0.06 * math.sin(1.6 * t)
    glow(c, WXB - 4, WYB - 62, 190 * pulse, 0.85 * g)
    bird(c, WXB, WYB, WATCH, -1.0, 7 + 1.2 * math.sin(0.9 * t), beak=BRASS)
    # the line of sight: the watcher sees every bite; later the first bird looks back along it
    la = ramp(t, S[I_WATCH][0] + 2.2, S[I_WATCH][0] + 3.4) * (1 - ramp(t, S[I_WATCH][1] - 0.7, S[I_WATCH][1]))
    if la > 0.003:
        ln = skia.Path()
        ln.moveTo(706, 922)
        ln.lineTo(352, 1078)
        c.drawPath(part_of(ln, ramp(t, S[I_WATCH][0] + 2.2, S[I_WATCH][0] + 4.2)), paint(GOLD, 0.9 * la, True, 3.2, dash=[2, 12]))
    lb = ramp(t, T_TURN + 1.0, T_TURN + 1.6) * (1 - ramp(t, S[I_PSY][0] - 0.6, S[I_PSY][0] + 0.4))
    if lb > 0.003:
        ln = skia.Path()
        ln.moveTo(ex + 24, ey - 110)
        ln.lineTo(700, 930)
        c.drawPath(part_of(ln, ramp(t, T_TURN + 1.0, T_TURN + 2.6)), paint(GOLD, 0.95 * lb, True, 3.6, dash=[2, 12]))
    # the first bird: it eats
    xs, tilt, shut = eater_pose(t)
    # its labels: what it takes itself to be
    s4 = S[I_THINK][0]
    for j, (s, x, y, rot) in enumerate(TAGS):
        a = ramp(t, s4 + 2.8 + 1.1 * j, s4 + 3.4 + 1.1 * j)
        u = ramp(t, T_TURN + 0.9 + 0.15 * j, T_TURN + 2.1 + 0.15 * j)
        a *= 1 - u
        if a > 0.003:
            yy = y + 260 * u * u
            c.drawLine(x, yy, ex - 4, ey - 60, paint(WARM, 0.55 * a, True, 1.6))
            tag(c, s, x, yy, a, rot + 26 * u)
    bird(c, ex, ey, EATER, xs, tilt, shut=shut)
    # the two names psychology gives them
    s6 = S[I_PSY]
    a6 = ramp(t, s6[0] + 1.8, s6[0] + 2.6) * (1 - ramp(t, s6[1] - 0.6, s6[1]))
    tag(c, 'Me', 352, 1270, a6, -3, font('fr500i', 34), NAVY, 54, 20)
    tag(c, 'I', 884, 1066, a6, 3, font('fr500i', 34), NAVY, 54, 24)
    s7 = S[I_CHART]
    a7b = ramp(t, s7[0] + 2.8, s7[0] + 3.6) * (1 - ramp(t, s7[1] - 0.6, s7[1]))
    tag(c, 'The Moon', 384, 1272, a7b, -2, font('in500', 26), NAVY, 44, 16)
    tag(c, 'The Sun', 876, 1078, a7b, 2, font('in500', 26), NAVY, 44, 16)


def window(c, t, a=1.0):
    """the picture in its window, seen through the camera"""
    if a <= 0.003:
        return
    k, fx, fy, cy = cam(t)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(WX0, WY0, WX1, wy1(t)), 34, 34)

    def fn():
        c.save()
        c.clipRRect(r, skia.ClipOp.kIntersect, True)
        c.drawRRect(r, paint(SKY))
        c.translate(540, cy)
        c.scale(k, k)
        c.translate(-fx, -fy)
        tree(c, t)
        c.restore()
        c.drawRRect(r, paint(mixhex(BGH, WARM, 0.22), 1.0, True, 3))
    with_alpha(c, a, fn)


def to_screen(t, x, y):
    k, fx, fy, cy = cam(t)
    return 540 + (x - fx) * k, cy + (y - fy) * k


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


def scene_text(c, t):
    # 1 the opening: the topic in plain words, and at the bottom what you learn about your chart
    i = 0
    a = sa(t, i)
    if a > 0:
        text(c, 'Know yourself · Two birds on one tree', MX, 300, font('in500', 32), TERRA, a)
        f = font('fr600', 78)
        for k, ln in enumerate(fit(['Who you think you are,', 'and who you really are'], f)):
            text(c, ln, MX, 440 + k * 96, f, NAVY, a)
        text(c, 'One old picture shows both.', MX, 640, font('fr400i', 50), SLATE, a)
        text(c, 'What you will learn', MX, 1404, font('in500', 30), TERRA, a)
        text(c, 'The Sun and the Moon in your chart', MX, 1466, font('fr500i', 52), NAVY, a)
    # 2 the picture
    i = I_PIC
    kicker(c, t, i, 'The picture')
    yh = head(c, t, i, 'Two birds, one tree')
    body(c, t, i, ['Two birds, close friends, live on', 'the same tree. One eats the fruit.', 'The other only watches.'], yh + 100)
    accent(c, t, i, 'Both of them are you.', yh + 292, 4.6)
    source(c, t, i, 'Mundaka Upanishad 3.1.1')
    # 3 the bird that eats
    i = I_EAT
    kicker(c, t, i, 'The picture')
    yh = head(c, t, i, 'One bird eats')
    body(c, t, i, ['It tastes the fruit of the tree.', 'Sweet, then bitter, then sweet again.', 'It never stops.'], yh + 100)
    accent(c, t, i, 'This is the you that lives your day.', yh + 292, 5.0)
    source(c, t, i, 'Mundaka Upanishad 3.1.1')
    # 4 the bird that watches
    i = I_WATCH
    kicker(c, t, i, 'The picture')
    yh = head(c, t, i, 'One bird watches')
    body(c, t, i, ['It eats nothing.', 'It sees every bite the first one takes,', 'and it is content.'], yh + 100)
    accent(c, t, i, 'This is the you that notices.', yh + 292, 4.6)
    source(c, t, i, 'Mundaka Upanishad 3.1.1 and 3.1.2')
    # 5 who you think you are
    i = I_THINK
    kicker(c, t, i, 'What it means')
    yh = head(c, t, i, 'Who you think you are')
    body(c, t, i, ['The first bird forgets the second.', 'It becomes its last bite:', 'my win, my loss, my mood.'], yh + 100)
    accent(c, t, i, 'It feels helpless, and it grieves.', yh + 292, 7.2)
    source(c, t, i, 'Mundaka Upanishad 3.1.2')
    # 6 who you really are
    i = I_REAL
    kicker(c, t, i, 'What it means')
    yh = head(c, t, i, 'Who you really are')
    body(c, t, i, ['Then the first bird looks up. It sees', 'the one who was watching all along,', 'and its sorrow falls away.'], yh + 100)
    accent(c, t, i, 'The watcher was you, all along.', yh + 292, 6.2)
    source(c, t, i, 'Mundaka Upanishad 3.1.2')
    # 7 psychology
    i = I_PSY
    kicker(c, t, i, 'In psychology')
    yh = head(c, t, i, ['Psychology found', 'the same two'])
    body(c, t, i, ['William James, 1890: every person is', 'a Me that is known,', 'and an I that knows.'], yh + 100)
    source(c, t, i, 'William James, The Principles of Psychology (1890), chapter 10')
    # 8 the chart
    i = I_CHART
    kicker(c, t, i, 'In your chart')
    yh = head(c, t, i, 'In your birth chart')
    body(c, t, i, ['Vedic astrology has the same two.'], yh + 100)
    fl, fb = font('in500', 42), font('in400', 40)
    rows = [('The Moon', 'the mind: the bird that eats', MOONC), ('The Sun', 'the soul: the bird that watches', SUNC)]
    for j, (nm, says, hexc) in enumerate(rows):
        d = 2.6 + 1.6 * j
        y = yh + 100 + 82 + 64 * j + slide(t, i, d)
        al = sa(t, i, d)
        if al > 0:
            assert MX + 282 + fb.measureText(says) <= MX + TW, says
            c.drawCircle(MX + 13, y - 14, 13, paint(hexc, al))
            text(c, nm, MX + 42, y, fl, NAVY, al)
            text(c, says, MX + 282, y, fb, SLATE, al)
    accent(c, t, i, ['Your Moon: how the first bird eats.', 'Your Sun: the light it is seen by.'], yh + 100 + 82 + 64 + 92, 6.4)
    source(c, t, i, 'Hora Shastra 3.12 · matching them to the birds is Sutram’s reading')
    # 9 the question to carry
    i = I_ASK
    kicker(c, t, i, 'A question to carry today')
    f = font('fr500i', 60)
    for k, ln in enumerate(fit(['When a mood arrives today,', 'pause and name it in one word.', 'Was this reaction chosen,', 'or was it learned long ago?'], f)):
        d = 0.3 + (1.6 if k >= 2 else 0.0)
        text(c, ln, MX, 384 + k * 82 + slide(t, i, d), f, NAVY, sa(t, i, d))
    source(c, t, i, 'From the course Who am I? by Sutram, Lesson 2', 2.6)
    # 10 the end card
    i = I_END
    a = sa(t, i, 0.5)
    if a > 0:
        text(c, 'Look up.', W / 2, 930 + slide(t, i, 0.5), font('fr500i', 70), NAVY, a, 'center')
    a = sa(t, i, 1.4)
    if a > 0:
        dy = slide(t, i, 1.4)
        text(c, 'Sutram', W / 2, 1196 + dy, font('fr600', 128), NAVY, a, 'center')
        text(c, 'sutram.ca', W / 2, 1276 + dy, font('in500', 46), ORANGE_DK, a, 'center')
        text(c, 'Know yourself · Know your time', W / 2, 1344 + dy, font('in400', 36), SLATE, a, 'center')


def fruit_word(c, t):
    """sweet, bitter, sweet: one small word beside the fruit while the first bird eats"""
    i = I_EAT
    s0, s1 = S[i]
    if not (s0 <= t < s1):
        return
    lt = t - s0
    x, y = to_screen(t, FRX, FRY)
    f = font('fr400i', 44)
    for word, hexc, t0, t1 in (('sweet', mixhex(SWEET, NAVY, 0.25), 1.7, 3.6), ('bitter', BITTER, 4.7, 7.6), ('sweet', mixhex(SWEET, NAVY, 0.25), 8.8, 10.6)):
        a = ramp(lt, t0, t0 + 0.4) * (1 - ramp(lt, t1 - 0.4, t1)) * sa(t, i, 0.0)
        text(c, word, x, y + 86, f, hexc, a, 'center')


def draw_end(c, t):
    """the end card: the tree, small and round, above the name"""
    s0 = S[I_END][0]
    a = ramp(t, s0 + 0.3, s0 + 1.2)
    if a <= 0.003:
        return
    cx, cy, rad = 540, 560, 236

    def fn():
        c.save()
        p = skia.Path()
        p.addCircle(cx, cy, rad)
        c.clipPath(p, skia.ClipOp.kIntersect, True)
        c.drawCircle(cx, cy, rad, paint(SKY))
        c.translate(cx, cy + 20)
        c.scale(0.62, 0.62)
        c.translate(-570, -1090)
        tree(c, t)
        c.restore()
        c.drawCircle(cx, cy, rad, paint(mixhex(BGH, WARM, 0.22), 1.0, True, 3))
    with_alpha(c, a, fn)


SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    c.clear(skia.Color(*BG))
    s9 = S[I_END][0]
    window(c, t, 1 - ramp(t, s9 - 0.6, s9))
    fruit_word(c, t)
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
