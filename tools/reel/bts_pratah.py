"""Beyond the Self, episode 7: "Who remains when I sleep?" Pratah Smaranam, verse 1, for the morning of 1 Jan.

Text checked 21 Dec 2026: the verse as printed on kamakoti.org (Pratah Smarana Stotram, which the page credits to
Sri Adi Shankaracharya), with greenmesg.org and shlokam.org alongside. Lines 1 and 3 are shown in Sanskrit; the
English is Sutram's own, in plain words, ending with line 4's "that I am".
The drawing: a sleeping figure under a night sky, a dream that comes and goes, then sunrise; the same small gold
light at the sleeper's heart stays through all three.
The chart scene: the Sun as the soul (Brihat Parashara Hora Shastra, chapter 3).

    python3 tools/reel/bts_pratah.py stills 3 8 11.5 14.8 19 26 33 38 43 47.5
    python3 tools/reel/bts_pratah.py build
"""
import math, os, sys
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import beyond_self as B
import bts_common as C
from beyond_self import W, col, paint, clamp, ease, ramp, deva, GOLD, GOLD_LT, GOLD_DK, INK, IVORY_2

ID = 'pratah-smaranam'
WORK = f'/tmp/reel/{ID}'
D1 = deva('प्रातः स्मरामि हृदि संस्फुरदात्मतत्त्वं', 56, INK)
D2 = deva('यत्स्वप्नजागरसुषुप्तिमवैति नित्यं', 56, INK)

HORIZON = 1450
HEAD = (300, 1402)
LIGHT = (430, 1408)                  # the small gold light at the sleeper's heart
SUN_X = 800
STARS = [(200, 1070), (330, 1005), (470, 1105), (640, 1030), (930, 1180), (890, 1010), (560, 985), (260, 1200)]
NIGHT_END = (14.5, 19.5)
SUN_T = (15.5, 21.0)


def sleeper(c, a):
    pillow = skia.Rect.MakeLTRB(248, 1420, 352, 1450)
    c.drawRoundRect(pillow, 14, 14, paint(IVORY_2, 0.7 * a)); c.drawRoundRect(pillow, 14, 14, paint(GOLD, 0.8 * a, True, 2.2))
    c.drawCircle(*HEAD, 30, paint(IVORY_2, 0.75 * a)); c.drawCircle(*HEAD, 30, paint(GOLD, a, True, 3.0))
    blanket = skia.Path()
    blanket.moveTo(336, 1450); blanket.cubicTo(352, 1392, 420, 1384, 520, 1392); blanket.cubicTo(620, 1398, 690, 1410, 702, 1450); blanket.close()
    c.drawPath(blanket, paint(IVORY_2, 0.7 * a)); c.drawPath(blanket, paint(GOLD, a, True, 3.0))
    fold = skia.Path(); fold.moveTo(560, 1404); fold.quadTo(590, 1426, 640, 1430)
    c.drawPath(fold, paint(GOLD, 0.5 * a, True, 1.6))


def the_light(c, t, a):
    p = skia.Paint(AntiAlias=True)
    r = 40 + 4 * math.sin(t * 1.4)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(*LIGHT), r, [col('#FFF1C9', 0.95 * a), col(GOLD_LT, 0.45 * a), col(GOLD_LT, 0)], [0.0, 0.35, 1.0]))
    c.drawCircle(*LIGHT, r, p)
    c.drawCircle(*LIGHT, 7, paint('#C98A2E', a))
    for k in range(3):                               # while the world is gone, it is still there: soft rings
        u = ((t - 12.8) / 2.6 + k / 3) % 1.0
        ga = a * 0.5 * (1 - u) * ramp(t, 12.8, 13.6) * (1 - ramp(t, 18.0, 19.5))
        if ga > 0.01:
            c.drawCircle(*LIGHT, 18 + 120 * u, paint(GOLD, ga, True, 1.4))


def night(c, t, a):
    n = a * (1 - ramp(t, *NIGHT_END))
    if n <= 0.003:
        return
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 1230), 620, [col('#283152', 0.16 * n), col('#283152', 0.07 * n), col('#283152', 0)], [0.0, 0.6, 1.0]))
    c.drawCircle(540, 1230, 620, p)
    for k, (x, y) in enumerate(STARS):
        tw = 0.55 + 0.45 * math.sin(t * 1.7 + 1.9 * k)
        c.drawCircle(x, y, 3.2, paint(GOLD, 0.8 * n * tw))
        c.drawCircle(x, y, 9, paint(GOLD_LT, 0.18 * n * tw))
    moon = skia.Op(skia.Path().addCircle(820, 1120, 36), skia.Path().addCircle(836, 1108, 31), skia.PathOp.kDifference_PathOp)
    c.drawPath(moon, paint(GOLD_LT, 0.85 * n))


def _cloud():
    path = skia.Path()
    for (x, y, r) in ((500, 1200, 58), (560, 1158, 70), (642, 1164, 64), (692, 1206, 52), (592, 1228, 62)):
        path = skia.Op(path, skia.Path().addCircle(x, y, r), skia.PathOp.kUnion_PathOp)
    return path


CLOUD = _cloud()


def dream(c, t, a):
    d = a * ramp(t, 9.6, 10.2) * (1 - ramp(t, 13.2, 14.2))
    if d <= 0.003:
        return
    for k, (x, y, r) in enumerate(((334, 1352, 5), (366, 1318, 8), (404, 1284, 11))):
        u = d * ramp(t, 9.6 + 0.15 * k, 10.0 + 0.15 * k)
        c.drawCircle(x, y, r, paint('#FCF8F0', 0.95 * u)); c.drawCircle(x, y, r, paint(GOLD, 0.8 * u, True, 1.6))
    c.drawPath(CLOUD, paint('#FCF8F0', 0.94 * d)); c.drawPath(CLOUD, paint(GOLD, 0.8 * d, True, 1.8))
    g = lambda t0: paint(GOLD_DK, d * ramp(t, t0, t0 + 0.6), True, 2.4)
    house = skia.Path()                              # a small world appears inside the dream, one piece at a time
    house.moveTo(512, 1236); house.lineTo(512, 1204); house.lineTo(534, 1186); house.lineTo(556, 1204); house.lineTo(556, 1236)
    c.drawPath(house, g(10.0))
    c.drawLine(610, 1236, 610, 1206, g(10.5)); c.drawCircle(610, 1192, 16, g(10.5))
    road = skia.Path(); road.moveTo(486, 1248); road.quadTo(600, 1262, 694, 1240)
    c.drawPath(road, g(11.0))
    bird = skia.Path(); bird.moveTo(642, 1150); bird.quadTo(652, 1140, 660, 1152); bird.quadTo(668, 1140, 678, 1150)
    c.drawPath(bird, g(11.5))


def sunrise(c, t, a):
    day = ramp(t, *SUN_T)
    if day <= 0.003:
        return
    sy = HORIZON + 70 - 150 * day
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(SUN_X, sy), 640, [col('#F6D9A8', 0.22 * a * day), col('#F6D9A8', 0)], [0.0, 1.0]))
    c.drawCircle(SUN_X, sy, 640, p)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(40, 900, W - 40, HORIZON))
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(SUN_X, sy), 300, [col('#F3C98E', 0.4 * a * day), col('#F3C98E', 0)], [0.2, 1.0]))
    c.drawCircle(SUN_X, sy, 300, g)
    c.drawCircle(SUN_X, sy, 64, paint('#EBC27C', 0.95 * a))
    for k in range(9):
        ang = math.pi * (1.08 + 0.105 * k)
        r0, r1 = 84, 84 + 70 * day
        c.drawLine(SUN_X + r0 * math.cos(ang), sy + r0 * math.sin(ang), SUN_X + r1 * math.cos(ang), sy + r1 * math.sin(ang), paint(GOLD, 0.45 * a * day, True, 1.8))
    c.restore()


def draw(c, t):
    a = ramp(t, 0.6, 1.4) * (1 - ramp(t, C.END_T0 - 0.4, C.END_T0 + 0.4)) * (1 - 0.25 * ramp(t, C.MEAN_T0, C.MEAN_T0 + 1.0))
    if a <= 0.003:
        return
    night(c, t, a)
    sunrise(c, t, a)
    c.drawLine(150, HORIZON, 930, HORIZON, paint(GOLD, 0.5 * a, True, 1.6))
    sleeper(c, a)
    dream(c, t, a)
    the_light(c, t, a)


E = dict(
    title=['Who remains', 'when I sleep?'],
    source_line='Pratah Smaranam, verse 1',
    source_gloss='Pratah smaranam: remembering at dawn',
    beats=[['At night you let go of everything:', 'your name, your plans, your worries.'],
           ['You dream a whole world,', 'then it is gone.'],
           ['Then morning comes.', 'Something was there all night.']],
    kicker_verse='PRATAH SMARANAM, VERSE 1',
    e1=['At dawn I remember', 'the Self that shines in the heart.'],
    e2=['It always knows', 'dreaming, waking and deep sleep.'],
    e2_big='That I am.',
    word='turiya', word_gloss='THE FOURTH',
    mean_big=['Waking, dreaming, deep sleep:', 'three states come and go.'],
    mean_small=['The verse points to a fourth,', 'the one that knows all three.'],
    chart_big=['The Sun is the soul.'],
    chart_src='Brihat Parashara Hora Shastra, chapter 3',
    chart_small=['Find your Sun on your free chart', 'at sutram.ca'],
    question=['Last night you forgot everything.', 'Who woke up this morning?'],
    draw=draw)

music = C.music_for([])                             # replaced by its own recipe in tools/reel/rescore.py


def render(t):
    return C.render_episode(t, E, D1, D2)


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        B.stills(render, sys.argv[2:], WORK)
    else:
        B.build(render, C.TOTAL, ID, WORK, music, cover_t=3.4)
