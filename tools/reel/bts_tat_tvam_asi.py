"""Beyond the Self, episode: "Am I separate from everything?" Chandogya Upanishad 6.13, the salt in the water.

The story (6.13.1 to 2): a father asks his son to leave salt in water overnight. In the morning the son cannot find it;
he tastes the water from the top, the middle and the bottom, and it is salt all through (Max Muller, SBE 1, read at
sacred-texts.com 19 Dec 2026). The line shown (6.13.3, the refrain that closes 6.8 to 6.16) as printed at wisdomlib.org
for 6.8.7: "sa ya esho 'nimaitadatmyam idam sarvam tat satyam sa atma tat tvam asi shvetaketo".
The chart scene: the Sun as the atma, the self (Brihat Parashara Hora Shastra, chapter 3).
The drawing: a gold bowl, a salt crystal that drops and dissolves into specks, then the water widening into the ocean.

    python3 tools/reel/bts_tat_tvam_asi.py stills 3 10 15 24 32 37 43 47
    python3 tools/reel/bts_tat_tvam_asi.py build
"""
import math, os, sys
import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import beyond_self as B
from beyond_self import (W, H, col, paint, clamp, ease, ramp, font, fit, text, kicker, rule, deva, draw_deva,
                         INK, INK_SOFT, INK_DIM, GOLD, GOLD_LT, GOLD_DK, TERRA, IVORY, IVORY_2)

ID = 'tat-tvam-asi'
WORK = f'/tmp/reel/{ID}'

# ---------------- timing ----------------
OPEN_END = 5.2
STORY_T0, STORY_END = 5.6, 17.6
DROP_T, DROP_LEN = 7.0, 0.55
DISSOLVE_T0, DISSOLVE_T1 = 7.6, 11.0
OCEAN_T0, OCEAN_T1 = 17.4, 20.2
VERSE_T0, VERSE_END = 18.0, 29.6
MEAN_T0, MEAN_END = 30.0, 35.0
CHART_T0, CHART_END = 35.4, 40.4
Q_T0, Q_END = 40.8, 45.8
END_T0 = 46.2
TOTAL = END_T0 + 2.8

# ---------------- the words ----------------
D1 = deva('स य एषोऽणिमैतदात्म्यमिदं सर्वं', 54, INK)
D2 = deva('तत्सत्यं स आत्मा तत्त्वमसि श्वेतकेतो', 54, INK)

# ---------------- the bowl and the salt ----------------
CX, RIM_Y, WATER_Y, BOT_Y = 540, 1230, 1250, 1470


def bowl_body():
    p = skia.Path()
    p.moveTo(290, RIM_Y)
    p.cubicTo(300, 1400, 440, BOT_Y, CX, BOT_Y)
    p.cubicTo(640, BOT_Y, 780, 1400, 790, RIM_Y)
    p.close()
    return p


BODY = bowl_body()


def half_width(y):
    """the bowl's inside half-width at height y, close enough for placing specks"""
    return 236 * math.sqrt(max(0.0, 1 - ((y - WATER_Y) / (BOT_Y - WATER_Y + 6)) ** 2))


rng = np.random.default_rng(7)
N = 380
PART = []
while len(PART) < N:
    y = rng.uniform(WATER_Y + 14, BOT_Y - 12)
    x = CX + rng.uniform(-1, 1) * (half_width(y) - 16)
    if abs(x - CX) > half_width(y) - 14:
        continue
    PART.append(dict(ts=rng.uniform(DISSOLVE_T0, DISSOLVE_T1), xb=x, yb=y,
                     xo=rng.uniform(64, 1016), yo=1150 + (rng.uniform(0, 1) ** 0.85) * 520,
                     ph=rng.uniform(0, 6.28), sw=rng.uniform(-1, 1), r=rng.uniform(1.8, 3.4),
                     hue=GOLD if rng.uniform() < 0.6 else GOLD_LT))


def crystal_pos(t):
    if t < DROP_T:
        return CX, 1012 + 8 * math.sin(t * 1.7), 1.0
    if t < DROP_T + DROP_LEN:
        u = (t - DROP_T) / DROP_LEN
        return CX, 1012 + (WATER_Y + 18 - 1012) * u * u, 1.0
    u = clamp((t - (DROP_T + DROP_LEN)) / (DISSOLVE_T1 - DROP_T - DROP_LEN))
    return CX, WATER_Y + 18 + 50 * ease(u), 1.0 - ease(u)


def crystal(c, t, a):
    x, y, s = crystal_pos(t)
    if a * s <= 0.01:
        return
    c.save(); c.translate(x, y); c.scale(max(0.05, s), max(0.05, s))
    d = skia.Path(); d.moveTo(0, -24); d.lineTo(17, 0); d.lineTo(0, 24); d.lineTo(-17, 0); d.close()
    c.drawPath(d, paint('#FBF6EA', a))
    c.drawPath(d, paint(GOLD, a, True, 2.4))
    c.drawLine(-17, 0, 17, 0, paint(GOLD, 0.6 * a, True, 1.4))
    c.drawLine(0, -24, 0, 24, paint(GOLD, 0.35 * a, True, 1.2))
    c.restore()
    if t < DROP_T:                                  # a soft glint
        c.drawCircle(x + 6, y - 10, 2.2, paint('#FFFFFF', 0.8 * a))


def ripples(c, t):
    t0 = DROP_T + DROP_LEN
    for k in range(3):
        u = (t - t0 - 0.35 * k) / 1.8
        if 0 < u < 1:
            rx, ry = 20 + 210 * ease(u), 4 + 24 * ease(u)
            c.drawOval(skia.Rect.MakeLTRB(CX - rx, WATER_Y - ry, CX + rx, WATER_Y + ry), paint(GOLD, 0.6 * (1 - u), True, 1.6))


def bowl(c, t, a):
    if a <= 0.003:
        return
    c.save()
    c.clipPath(BODY, skia.ClipOp.kIntersect, True)
    wp = skia.Paint(AntiAlias=True)
    wp.setShader(skia.GradientShader.MakeLinear([skia.Point(0, WATER_Y), skia.Point(0, BOT_Y)], [col('#EFE2C6', 0.55 * a), col('#E3CFA6', 0.7 * a)]))
    c.drawRect(skia.Rect.MakeLTRB(250, WATER_Y, 830, BOT_Y + 4), wp)
    c.restore()
    c.drawOval(skia.Rect.MakeLTRB(CX - 232, WATER_Y - 26, CX + 232, WATER_Y + 26), paint(GOLD, 0.45 * a, True, 1.4))
    body = skia.Path(); body.moveTo(290, RIM_Y); body.cubicTo(300, 1400, 440, BOT_Y, CX, BOT_Y); body.cubicTo(640, BOT_Y, 780, 1400, 790, RIM_Y)
    c.drawPath(body, paint(GOLD, a, True, 3.0))
    c.drawOval(skia.Rect.MakeLTRB(CX - 250, RIM_Y - 34, CX + 250, RIM_Y + 34), paint(GOLD, a, True, 3.0))
    c.drawOval(skia.Rect.MakeLTRB(CX - 64, BOT_Y - 8, CX + 64, BOT_Y + 10), paint(GOLD, 0.8 * a, True, 2.2))
    for k in range(3):                              # three small marks on the bowl, like a potter's line
        x = CX - 120 + 120 * k
        c.drawCircle(x, 1395 + (8 if k != 1 else 18), 3.2, paint(GOLD, 0.55 * a))


def ocean(c, t, a):
    if a <= 0.003:
        return
    grow = ease(clamp((t - OCEAN_T0) / (OCEAN_T1 - OCEAN_T0)))
    half = 240 + 300 * grow
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(CX - half, 1100, CX + half, 1720))
    for k in range(6):
        y0 = 1172 + 86 * k
        amp, lam = 9 - k * 0.8, 250 + 34 * k
        p = skia.Path()
        for i in range(0, 61):
            x = 40 + i * (1000 / 60)
            y = y0 + amp * math.sin(2 * math.pi * x / lam + t * (0.35 + 0.05 * k) + k)
            p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
        c.drawPath(p, paint(GOLD, (0.62 - 0.08 * k) * a, True, 2.3 - 0.22 * k))
    c.restore()


def specks(c, t, a_bowl, a_ocean):
    o = ease(clamp((t - OCEAN_T0) / (OCEAN_T1 - OCEAN_T0 + 0.6)))
    cx0, cy0, _ = crystal_pos(min(t, DISSOLVE_T1))
    for p in PART:
        if t < p['ts']:
            continue
        u = ease(clamp((t - p['ts']) / 2.6))
        swirl = (1 - u) * 26 * p['sw']
        xb = cx0 + (p['xb'] - cx0) * u + swirl * math.cos(p['ph'] + t)
        yb = cy0 + (p['yb'] - cy0) * u + swirl * math.sin(p['ph'] + t) * 0.5
        x = xb + (p['xo'] - xb) * o + 5 * math.sin(t * 0.8 + p['ph'])
        y = yb + (p['yo'] - yb) * o + 3 * math.cos(t * 1.1 + p['ph'])
        tw = 0.55 + 0.45 * math.sin(t * 2.1 + p['ph']) ** 2
        al = ramp(t, p['ts'], p['ts'] + 0.5) * tw * max(a_bowl, a_ocean)
        if al > 0.01:
            c.drawCircle(x, y, p['r'] * (1 + 0.15 * o), paint(p['hue'], 0.85 * al))


# ---------------- the scenes ----------------
def opening(c, t):
    a = ramp(t, 0.25, 0.9) * (1 - ramp(t, OPEN_END - 0.5, OPEN_END))
    if a <= 0.003:
        return
    B.chart_square(c, CX, 640, 470, 0.07 * a)
    kicker(c, 'BEYOND THE SELF', 452, a)
    for k, ln in enumerate(('Am I separate', 'from everything?')):
        u = ease(clamp((t - (0.6 + 0.25 * k)) / 0.7)) * a
        text(c, ln, CX, 590 + 104 * k + 12 * (1 - u), font('cg600', 100), INK, u)
    u = ease(clamp((t - 1.5) / 0.7)) * a
    rule(c, 770, u, 110)
    u = ease(clamp((t - 1.9) / 0.7)) * a
    text(c, 'Chandogya Upanishad 6.13', CX, 1600, font('dm500', 28), INK_SOFT, u)
    text(c, 'Tat tvam asi: you are that', CX, 1656, font('cg500i', 48), GOLD_DK, u)


def story(c, t):
    a = ramp(t, STORY_T0, STORY_T0 + 0.5) * (1 - ramp(t, STORY_END - 0.5, STORY_END))
    if a <= 0.003:
        return
    kicker(c, 'THE STORY', 430, a)
    beats = [(5.8, 9.4, ['A father asks his son', 'to leave salt in water overnight.']),
             (9.6, 13.2, ['In the morning,', 'the salt is gone.']),
             (13.4, STORY_END, ['Taste the top, the middle, the bottom.', 'It is salt, all through.'])]
    for t0, t1, rows in beats:
        b = ramp(t, t0, t0 + 0.6) * (1 - ramp(t, t1 - 0.4, t1)) * a
        if b <= 0.003:
            continue
        for k, s in enumerate(rows):
            u = ease(clamp((t - (t0 + 0.3 * k)) / 0.7)) * b
            f = fit('cg600', 62, s) if k == 0 else fit('cg500i', 58, s)
            text(c, s, CX, 560 + 82 * k + 10 * (1 - u), f, INK if k == 0 else GOLD_DK, u)


def verse(c, t):
    a = ramp(t, VERSE_T0, VERSE_T0 + 0.6) * (1 - ramp(t, VERSE_END - 0.6, VERSE_END))
    if a <= 0.003:
        return
    kicker(c, 'CHANDOGYA UPANISHAD 6.13', 430, a)
    u = ease(clamp((t - (VERSE_T0 + 0.2)) / 0.8)) * a
    draw_deva(c, D1, 540, u, 12 * (1 - u))
    u = ease(clamp((t - (VERSE_T0 + 1.2)) / 0.8)) * a
    text(c, 'That finest essence is the self of all this.', CX, 616 + 8 * (1 - u), fit('cg500i', 46, 'That finest essence is the self of all this.'), INK_SOFT, u)
    u = ease(clamp((t - (VERSE_T0 + 3.4)) / 0.8)) * a
    draw_deva(c, D2, 744, u, 12 * (1 - u))
    u = ease(clamp((t - (VERSE_T0 + 4.4)) / 0.8)) * a
    text(c, 'That is the truth. That is the Self.', CX, 820 + 8 * (1 - u), font('cg500i', 46), INK_SOFT, u)
    u = ease(clamp((t - (VERSE_T0 + 5.6)) / 0.9)) * a
    text(c, 'You are that, Shvetaketu.', CX, 904 + 10 * (1 - u), font('cg600i', 64), GOLD_DK, u)


def meaning(c, t):
    a = ramp(t, MEAN_T0, MEAN_T0 + 0.6) * (1 - ramp(t, MEAN_END - 0.5, MEAN_END))
    if a <= 0.003:
        return
    kicker(c, 'IN PLAIN WORDS', 430, a)
    u = ease(clamp((t - (MEAN_T0 + 0.2)) / 0.8)) * a
    text(c, 'tat tvam asi', CX, 560 + 10 * (1 - u), font('cg600i', 100), GOLD_DK, u)
    B.spaced(c, 'YOU ARE THAT', CX, 618, font('dm500', 24), INK_DIM, u, 5.0)
    u = ease(clamp((t - (MEAN_T0 + 1.2)) / 0.8)) * a
    text(c, 'The salt cannot be seen,', CX, 730 + 10 * (1 - u), font('cg600', 60), INK, u)
    text(c, 'yet it is in every drop.', CX, 800 + 10 * (1 - u), font('cg600', 60), INK, u)
    u = ease(clamp((t - (MEAN_T0 + 2.4)) / 0.8)) * a
    text(c, 'The Upanishad says the same of you:', CX, 886 + 8 * (1 - u), font('dm400', 33), INK_SOFT, u)
    text(c, 'the finest essence of everything is your own self.', CX, 932 + 8 * (1 - u),
         fit('dm400', 33, 'the finest essence of everything is your own self.'), INK_SOFT, u)


def chart(c, t):
    a = ramp(t, CHART_T0, CHART_T0 + 0.6) * (1 - ramp(t, CHART_END - 0.5, CHART_END))
    if a <= 0.003:
        return
    kicker(c, 'IN YOUR CHART', 430, a)
    u = ease(clamp((t - (CHART_T0 + 0.2)) / 0.8)) * a
    text(c, 'The Sun is the atma,', CX, 550 + 10 * (1 - u), font('cg600i', 74), GOLD_DK, u)
    text(c, 'the self.', CX, 630 + 10 * (1 - u), font('cg600i', 74), GOLD_DK, u)
    u = ease(clamp((t - (CHART_T0 + 1.0)) / 0.8)) * a
    text(c, 'Brihat Parashara Hora Shastra, chapter 3', CX, 690, font('dm400', 24), INK_DIM, u)
    u = ease(clamp((t - (CHART_T0 + 1.7)) / 0.8)) * a
    rule(c, 752, u, 110)
    text(c, 'Find your Sun on your free chart', CX, 836 + 8 * (1 - u), font('dm400', 36), INK_SOFT, u)
    text(c, 'at sutram.ca', CX, 884 + 8 * (1 - u), font('dm500', 36), INK, u)


# ---------------- one frame ----------------
SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    B.page(c, t)
    a_bowl = ramp(t, 0.6, 1.6) * (1 - ramp(t, OCEAN_T0, OCEAN_T0 + 1.6))
    a_ocean = ramp(t, OCEAN_T0, OCEAN_T0 + 1.2) * (1 - 0.35 * ramp(t, MEAN_T0, MEAN_T0 + 1.0)) * (1 - ramp(t, END_T0 - 0.4, END_T0 + 0.4))
    ocean(c, t, a_ocean)
    bowl(c, t, a_bowl)
    ripples(c, t)
    specks(c, t, a_bowl, a_ocean)
    if t < DISSOLVE_T1 + 0.2:
        crystal(c, t, ramp(t, 0.8, 1.6))
    opening(c, t)
    story(c, t)
    verse(c, t)
    meaning(c, t)
    chart(c, t)
    B.question(c, t, Q_T0, Q_END, ['Where do you end,', 'and everything else begin?'])
    B.end_card(c, t, END_T0)
    B.footer(c, t)
    fo = ramp(t, TOTAL - 0.5, TOTAL)
    if fo > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), paint(IVORY, fo))
    return SURF.makeImageSnapshot()


# ---------------- the music: raga Bhupali over the drone ----------------
def music(total):
    phrases = [(0.4, [(0, 'S'), (1, 'R'), (2, 'G'), (4, 'P'), (6, 'G')], 0.55),
               (5.6, [(0, 'D'), (1, 'P'), (2, 'G'), (3, 'R'), (5, 'S')], 0.6),
               (11.2, [(0, 'G'), (1, 'G'), (2, 'P'), (3, 'D'), (5, "S'")], 0.55),
               (17.8, [(0, "S'"), (1, 'D'), (2, 'P'), (3, 'G'), (4, 'P'), (6, 'D'), (8, "S'")], 0.5),
               (24.2, [(0, 'P'), (1, 'G'), (2, 'R'), (4, 'G'), (6, 'S')], 0.6),
               (30.0, [(0, 'G'), (1, 'P'), (2, 'D'), (4, 'P'), (6, 'G')], 0.6),
               (35.4, [(0, 'R'), (1, 'G'), (2, 'R'), (3, 'S'), (5, 'D,'), (7, 'S')], 0.55),
               (40.8, [(0, 'S'), (2, 'G'), (4, 'P'), (6, 'G'), (8, 'S')], 0.5),
               (46.2, [(0, 'G'), (1, 'R'), (2, 'S')], 0.7)]
    bells = [(0.5, 0.12), (VERSE_T0, 0.10), (MEAN_T0, 0.08), (Q_T0, 0.12)]
    plinks = [(DROP_T + DROP_LEN, 0.16)]
    return B.score(total, phrases, bells, plinks)


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        B.stills(render, sys.argv[2:], WORK)
    else:
        B.build(render, TOTAL, ID, WORK, music, cover_t=3.4)
