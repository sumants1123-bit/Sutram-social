"""Beyond the Self, episode 3: "Who thinks my thoughts?" Kena Upanishad 1.1 to 1.2.

Text as printed at alambayana.github.io/upanishad/kena (read 20 Dec 2026): 1.1 asks by whom the mind is sent to its
objects; 1.2 answers that it is the ear of the ear, the mind of the mind. The English is Sutram's own, in plain words.
The drawing: a seated figure in gold; thoughts appear around it as small labels and fade, fewer and fewer, until only a
quiet glow is left, the one that notices.
The chart scene: the Moon as the mind (Brihat Parashara Hora Shastra, chapter 3).

    python3 tools/reel/bts_kena.py stills 3 11 16 26 33 38 43 47.5
    python3 tools/reel/bts_kena.py build
"""
import math, os, sys
import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import beyond_self as B
import bts_common as C
from beyond_self import col, paint, clamp, ease, ramp, font, text, deva, GOLD, GOLD_LT, GOLD_DK, TERRA, INK, INK_SOFT, IVORY_2

ID = 'kena'
WORK = f'/tmp/reel/{ID}'
D1 = deva('केनेषितं पतति प्रेषितं मनः', 56, INK)
D2 = deva('श्रोत्रस्य श्रोत्रं मनसो मनो', 56, INK)

HEAD = (540, 1196)
HEART = (540, 1318)
WORDS = ['work', 'dinner?', 'what if...', 'they said', 'later', 'my phone', 'tomorrow', 'am I late?', 'that email',
         'why me?', 'remember to...', 'one more thing', 'rent', 'did I lock it?']
rng = np.random.default_rng(23)
THOUGHTS = []
tt, gap = 6.0, 0.9
while tt < 27.5 and len(THOUGHTS) < len(WORDS):
    ang = rng.uniform(-math.pi * 0.95, -math.pi * 0.05)
    dist = rng.uniform(210, 330)
    THOUGHTS.append(dict(t0=tt, w=WORDS[len(THOUGHTS)], x=HEAD[0] + dist * math.cos(ang), y=HEAD[1] + 40 + dist * math.sin(ang) * 0.78,
                         life=2.6 + 0.4 * rng.uniform()))
    tt += gap
    gap *= 1.16                                     # the thoughts come more and more slowly


def figure(c, a):
    hx, hy = HEAD
    body = skia.Path()
    body.moveTo(468, 1300); body.quadTo(540, 1226, 612, 1300); body.lineTo(636, 1392); body.quadTo(540, 1424, 444, 1392); body.close()
    c.drawPath(body, paint(IVORY_2, 0.6 * a)); c.drawPath(body, paint(GOLD, a, True, 3.0))
    legs = skia.Path()
    legs.moveTo(392, 1430); legs.quadTo(540, 1366, 688, 1430); legs.quadTo(540, 1478, 392, 1430); legs.close()
    c.drawPath(legs, paint(IVORY_2, 0.6 * a)); c.drawPath(legs, paint(GOLD, a, True, 3.0))
    for sx in (-1, 1):                               # hands resting on the knees
        c.drawCircle(540 + sx * 118, 1418, 11, paint(GOLD, a, True, 2.4))
    c.drawCircle(hx, hy, 40, paint(IVORY_2, 0.6 * a)); c.drawCircle(hx, hy, 40, paint(GOLD, a, True, 3.0))


def bubble(c, s, x, y, a):
    if a <= 0.003:
        return
    f = font('dm500', 28)
    w = f.measureText(s) + 40
    r = skia.Rect.MakeLTRB(x - w / 2, y - 30, x + w / 2, y + 22)
    c.drawRoundRect(r, 26, 26, paint('#FCF8F0', 0.95 * a))
    c.drawRoundRect(r, 26, 26, paint(GOLD, 0.75 * a, True, 1.6))
    text(c, s, x, y + 6, f, INK_SOFT, a)


def draw(c, t):
    a = ramp(t, 0.6, 1.4) * (1 - ramp(t, C.END_T0 - 0.4, C.END_T0 + 0.4)) * (1 - 0.25 * ramp(t, C.MEAN_T0, C.MEAN_T0 + 1.0))
    if a <= 0.003:
        return
    calm = ramp(t, 22.0, 30.0)
    for k in range(4):                               # the glow of what notices: soft rings from the heart
        period = 3.2
        u = ((t - 14.0) / period + k / 4) % 1.0
        ga = calm * a * 0.45 * (1 - u)
        if ga > 0.01 and t > 14.0:
            c.drawCircle(HEART[0], HEART[1] - 40, 60 + 260 * u, paint(GOLD, ga, True, 1.6))
    figure(c, a)
    c.drawCircle(HEART[0], HEART[1], 6 + 3 * calm, paint(TERRA, a))
    for th in THOUGHTS:
        u = (t - th['t0']) / th['life']
        if 0 <= u <= 1:
            ba = a * ramp(u, 0.0, 0.18) * (1 - ramp(u, 0.65, 1.0))
            bubble(c, th['w'], th['x'], th['y'] - 34 * u, ba)
            if u < 0.5:
                c.drawLine(HEAD[0], HEAD[1] - 40, th['x'], th['y'] + 22 - 34 * u, paint(GOLD, 0.25 * ba * (1 - 2 * u), True, 1.0))


E = dict(
    title=['Who thinks', 'my thoughts?'],
    source_line='Kena Upanishad 1.1 to 1.2',
    source_gloss='Kena: by whom?',
    beats=[['Thoughts arrive all day.', 'You never sent for them.'],
           ['Watch them come and go,', 'like weather.'],
           ['Something sees every one.', 'It stays.']],
    kicker_verse='KENA UPANISHAD 1.1 TO 1.2',
    e1=['Sent by whom does the mind fly out?'],
    e2=['It is the ear of the ear,'],
    e2_big='the mind of the mind.',
    word='kena', word_gloss='BY WHOM?',
    mean_big=['A thought appears,', 'and you notice it.'],
    mean_small=['The Upanishad points to what notices:', 'the mind behind the mind.'],
    chart_big=['The Moon is the mind.'],
    chart_src='Brihat Parashara Hora Shastra, chapter 3',
    chart_small=['Find your Moon on your free chart', 'at sutram.ca'],
    question=['Did you choose your next thought', 'before it appeared?'],
    draw=draw)

PHRASES = [(0.4, [(0, 'S'), (1, 'G'), (2, 'R'), (4, 'P'), (6, 'G')], 0.55),
           (5.6, [(0, 'R'), (1, 'G'), (2, 'P'), (3, 'D'), (5, 'P')], 0.6),
           (11.2, [(0, 'G'), (1, 'R'), (2, 'S'), (3, 'D,'), (5, 'S')], 0.6),
           (17.8, [(0, 'P'), (1, 'D'), (2, "S'"), (3, 'D'), (4, 'P'), (6, 'G'), (8, 'R')], 0.5),
           (24.2, [(0, 'S'), (2, 'G'), (4, 'P')], 0.8),
           (30.0, [(0, 'G'), (1, 'P'), (2, 'G'), (4, 'R'), (6, 'S')], 0.6),
           (35.4, [(0, 'D,'), (1, 'S'), (2, 'R'), (3, 'G'), (5, 'R'), (7, 'S')], 0.55),
           (40.8, [(0, 'P'), (2, 'G'), (4, 'R'), (6, 'G'), (8, 'S')], 0.5),
           (46.2, [(0, 'G'), (1, 'R'), (2, 'S')], 0.7)]
music = C.music_for(PHRASES)


def render(t):
    return C.render_episode(t, E, D1, D2)


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        B.stills(render, sys.argv[2:], WORK)
    else:
        B.build(render, C.TOTAL, ID, WORK, music, cover_t=3.4)
