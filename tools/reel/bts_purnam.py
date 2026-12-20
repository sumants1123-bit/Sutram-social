"""Beyond the Self, episode 2: "Am I already whole?" The peace verse purnam adah purnam idam.

Text as printed at wisdomlib.org (Ishavasya Upanishad with Shankara's commentary, tr. Sitarama), where it opens the
Isha Upanishad; read 20 Dec 2026. The English is Sutram's own, in plain words.
The drawing: a gold circle; whole circles are born from it and return to it, and it stays whole; in the chart scene its
light changes like the Moon's phases while the circle itself never changes.
The chart scene: the Moon as the mind (Brihat Parashara Hora Shastra, chapter 3); that the Moon is always a whole ball
while its lit part waxes and wanes is plain astronomy.

    python3 tools/reel/bts_purnam.py stills 3 11 16 26 33 38 43 47.5
    python3 tools/reel/bts_purnam.py build
"""
import math, os, sys
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import beyond_self as B
import bts_common as C
from beyond_self import col, paint, clamp, ease, ramp, deva, GOLD, GOLD_LT, GOLD_DK, TERRA, INK, IVORY_2, IVORY_3

ID = 'purnam-adah'
WORK = f'/tmp/reel/{ID}'
D1 = deva('पूर्णमदः पूर्णमिदं पूर्णात्पूर्णमुदच्यते', 54, INK)
D2 = deva('पूर्णस्य पूर्णमादाय पूर्णमेवावशिष्यते', 54, INK)

CXY = (540, 1290)
R = 196
KIDS = 6
BIRTH = [7.0 + 1.3 * k for k in range(KIDS)]
RETURN_T0 = 23.4


def ring(c, x, y, r, a, sweep=360.0, w=3.0):
    if a <= 0.003 or r <= 0.5:
        return
    if sweep >= 359.9:
        c.drawCircle(x, y, r, paint(GOLD, a, True, w))
    else:
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -90, sweep)
        c.drawPath(p, paint(GOLD, a, True, w))


def moon_shade(c, x, y, r, a, ph):
    """the shadow of a phase: the circle minus a circle slid sideways; the outline never changes"""
    if a <= 0.003:
        return
    disc = skia.Path(); disc.addCircle(x, y, r)
    lit = skia.Path(); lit.addCircle(x + ph * 2 * r, y, r)
    shadow = skia.Op(disc, lit, skia.PathOp.kDifference_PathOp)
    if shadow is not None:
        c.drawPath(shadow, paint(GOLD_LT, 0.42 * a))


def draw(c, t):
    a = ramp(t, 0.6, 1.4) * (1 - ramp(t, C.END_T0 - 0.4, C.END_T0 + 0.4)) * (1 - 0.3 * ramp(t, C.MEAN_T0, C.MEAN_T0 + 1.0))
    if a <= 0.003:
        return
    x0, y0 = CXY
    c.drawCircle(x0, y0, R, paint(IVORY_2, 0.55 * a))
    sweep = 360 * ease(clamp((t - 0.7) / 1.6))
    ring(c, x0, y0, R, a, sweep, 3.2)
    ring(c, x0, y0, R + 14, 0.25 * a, sweep, 1.2)
    ph = math.sin((t - C.CHART_T0) * 0.9) if t > C.CHART_T0 - 0.5 else 0.0
    moon_shade(c, x0, y0, R - 2, ramp(t, C.CHART_T0 - 0.4, C.CHART_T0 + 0.8) * (1 - ramp(t, C.Q_END - 0.5, C.Q_END)) * a, 0.9 * ph)
    c.drawCircle(x0, y0, 6, paint(TERRA, a))
    back = ease(clamp((t - RETURN_T0) / 3.0))
    for k in range(KIDS):
        tb = BIRTH[k]
        if t < tb:
            continue
        u = ease(clamp((t - tb) / 1.6))
        ang = -math.pi / 2 + k * 2 * math.pi / KIDS + 0.05 * (t - 7.0)
        dist = (R + 104) * u * (1 - back)
        r = (16 + 46 * u) * (1 - 0.7 * back)
        x, y = x0 + dist * math.cos(ang), y0 + dist * math.sin(ang)
        ka = a * ramp(t, tb, tb + 0.3) * (1 - ramp(t, RETURN_T0 + 2.4, RETURN_T0 + 3.0))
        c.drawCircle(x, y, r, paint('#FBF6EA', ka))
        ring(c, x, y, r, ka, 360.0, 2.4)
        c.drawCircle(x, y, 3.2, paint(TERRA, ka))
        if 0 < t - tb < 1.4:                       # a thin thread back to the first circle while it is born
            c.drawLine(x0, y0, x, y, paint(GOLD, 0.35 * ka * (1 - (t - tb) / 1.4), True, 1.2))


E = dict(
    title=['Am I already', 'whole?'],
    source_line='The peace verse of the Isha Upanishad',
    source_gloss='Purnam: whole, complete',
    beats=[['A circle is complete.', 'Nothing is missing.'],
           ['From it, more circles are born,', 'each one complete.'],
           ['And the first circle', 'is still whole.']],
    kicker_verse='ISHA UPANISHAD, PEACE VERSE',
    e1=['That is whole. This is whole.', 'From the whole, the whole comes out.'],
    e2=['Take the whole from the whole,'],
    e2_big='and the whole remains.',
    word='purnam', word_gloss='WHOLE, COMPLETE',
    mean_big=['Nothing has to be added', 'for you to be whole.'],
    mean_small=['Praise, success and love come and go.', 'The verse says the whole remains.'],
    chart_big=['The Moon is the mind.'],
    chart_src='Brihat Parashara Hora Shastra, chapter 3',
    chart_small=['It waxes and wanes,', 'yet the Moon is always whole.'],
    question=['What are you still waiting for', 'before you feel whole?'],
    draw=draw)

PHRASES = [(0.4, [(0, 'G'), (1, 'P'), (2, 'D'), (4, "S'"), (6, 'D')], 0.55),
           (5.6, [(0, 'P'), (1, 'G'), (2, 'R'), (3, 'G'), (5, 'P')], 0.6),
           (11.2, [(0, 'D'), (1, "S'"), (2, "R'"), (3, "S'"), (5, 'D')], 0.55),
           (17.8, [(0, 'G'), (1, 'R'), (2, 'S'), (3, 'R'), (4, 'G'), (6, 'P'), (8, 'G')], 0.5),
           (24.2, [(0, 'D'), (1, 'P'), (2, 'G'), (4, 'R'), (6, 'S')], 0.6),
           (30.0, [(0, 'S'), (1, 'R'), (2, 'G'), (4, 'P'), (6, 'D')], 0.6),
           (35.4, [(0, "S'"), (1, 'D'), (2, 'P'), (3, 'G'), (5, 'R'), (7, 'G')], 0.55),
           (40.8, [(0, 'G'), (2, 'P'), (4, 'D'), (6, 'P'), (8, 'G')], 0.5),
           (46.2, [(0, 'R'), (1, 'G'), (2, 'S')], 0.7)]
music = C.music_for(PHRASES, extra_bells=[(BIRTH[0], 0.06), (RETURN_T0 + 2.6, 0.07)])


def render(t):
    return C.render_episode(t, E, D1, D2)


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        B.stills(render, sys.argv[2:], WORK)
    else:
        B.build(render, C.TOTAL, ID, WORK, music, cover_t=3.4)
