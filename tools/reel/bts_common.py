"""Shared scene layout for Beyond the Self episodes 2 onward: the same six scenes and timing as episode 1
(tools/reel/bts_tat_tvam_asi.py), so each episode file only gives its words, its drawing and its tune.

An episode is a dict:
  title (two lines), source_line, source_gloss, kicker_verse,
  beats: three (rows) pairs for the picture scene,
  d1, e1 (list of lines), d2, e2 (list), e2_big,
  word, word_gloss, mean_big (two lines), mean_small (two lines),
  chart_big (list), chart_src, chart_small (two lines), question (two lines),
  draw(c, t): the episode's own drawing, phrases: the tune.
"""
import os, sys
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import beyond_self as B
from beyond_self import (W, H, paint, clamp, ease, ramp, font, fit, text, kicker, rule, deva, draw_deva,
                         INK, INK_SOFT, INK_DIM, GOLD, GOLD_DK, IVORY)

OPEN_END = 5.2
STORY_T0, STORY_END = 5.6, 17.6
VERSE_T0, VERSE_END = 18.0, 29.6
MEAN_T0, MEAN_END = 30.0, 35.0
CHART_T0, CHART_END = 35.4, 40.4
Q_T0, Q_END = 40.8, 45.8
END_T0 = 46.2
TOTAL = END_T0 + 2.8
CX = 540


def opening(c, t, E):
    a = ramp(t, 0.25, 0.9) * (1 - ramp(t, OPEN_END - 0.5, OPEN_END))
    if a <= 0.003:
        return
    B.chart_square(c, CX, 640, 470, 0.07 * a)
    kicker(c, 'BEYOND THE SELF', 452, a)
    for k, ln in enumerate(E['title']):
        u = ease(clamp((t - (0.6 + 0.25 * k)) / 0.7)) * a
        text(c, ln, CX, 590 + 104 * k + 12 * (1 - u), fit('cg600', 100, ln), INK, u)
    u = ease(clamp((t - 1.5) / 0.7)) * a
    rule(c, 770, u, 110)
    u = ease(clamp((t - 1.9) / 0.7)) * a
    text(c, E['source_line'], CX, 1600, font('dm500', 28), INK_SOFT, u)
    text(c, E['source_gloss'], CX, 1656, fit('cg500i', 48, E['source_gloss']), GOLD_DK, u)


def story(c, t, E):
    a = ramp(t, STORY_T0, STORY_T0 + 0.5) * (1 - ramp(t, STORY_END - 0.5, STORY_END))
    if a <= 0.003:
        return
    kicker(c, 'THE PICTURE', 430, a)
    beats = [(5.8, 9.4), (9.6, 13.2), (13.4, STORY_END)]
    for (t0, t1), rows in zip(beats, E['beats']):
        b = ramp(t, t0, t0 + 0.6) * (1 - ramp(t, t1 - 0.4, t1)) * a
        if b <= 0.003:
            continue
        for k, s in enumerate(rows):
            u = ease(clamp((t - (t0 + 0.3 * k)) / 0.7)) * b
            f = fit('cg600', 62, s) if k == 0 else fit('cg500i', 58, s)
            text(c, s, CX, 560 + 82 * k + 10 * (1 - u), f, INK if k == 0 else GOLD_DK, u)


def verse(c, t, E, D1, D2):
    a = ramp(t, VERSE_T0, VERSE_T0 + 0.6) * (1 - ramp(t, VERSE_END - 0.6, VERSE_END))
    if a <= 0.003:
        return
    kicker(c, E['kicker_verse'], 430, a)
    u = ease(clamp((t - (VERSE_T0 + 0.2)) / 0.8)) * a
    draw_deva(c, D1, 530, u, 12 * (1 - u))
    y = 610
    for k, s in enumerate(E['e1']):
        u = ease(clamp((t - (VERSE_T0 + 1.2 + 0.3 * k)) / 0.8)) * a
        text(c, s, CX, y + 8 * (1 - u), fit('cg500i', 46, s), INK_SOFT, u)
        y += 56
    u = ease(clamp((t - (VERSE_T0 + 3.6)) / 0.8)) * a
    draw_deva(c, D2, y + 70, u, 12 * (1 - u))
    y += 150
    for k, s in enumerate(E['e2']):
        u = ease(clamp((t - (VERSE_T0 + 4.6 + 0.3 * k)) / 0.8)) * a
        text(c, s, CX, y + 8 * (1 - u), fit('cg500i', 46, s), INK_SOFT, u)
        y += 56
    if E.get('e2_big'):
        u = ease(clamp((t - (VERSE_T0 + 5.8)) / 0.9)) * a
        text(c, E['e2_big'], CX, y + 24 + 10 * (1 - u), fit('cg600i', 64, E['e2_big']), GOLD_DK, u)


def meaning(c, t, E):
    a = ramp(t, MEAN_T0, MEAN_T0 + 0.6) * (1 - ramp(t, MEAN_END - 0.5, MEAN_END))
    if a <= 0.003:
        return
    kicker(c, 'IN PLAIN WORDS', 430, a)
    u = ease(clamp((t - (MEAN_T0 + 0.2)) / 0.8)) * a
    text(c, E['word'], CX, 560 + 10 * (1 - u), font('cg600i', 100), GOLD_DK, u)
    B.spaced(c, E['word_gloss'], CX, 618, font('dm500', 24), INK_DIM, u, 5.0)
    u = ease(clamp((t - (MEAN_T0 + 1.2)) / 0.8)) * a
    for k, s in enumerate(E['mean_big']):
        text(c, s, CX, 730 + 70 * k + 10 * (1 - u), fit('cg600', 60, s), INK, u)
    u = ease(clamp((t - (MEAN_T0 + 2.4)) / 0.8)) * a
    for k, s in enumerate(E['mean_small']):
        text(c, s, CX, 886 + 46 * k + 8 * (1 - u), fit('dm400', 33, s), INK_SOFT, u)


def chart(c, t, E):
    a = ramp(t, CHART_T0, CHART_T0 + 0.6) * (1 - ramp(t, CHART_END - 0.5, CHART_END))
    if a <= 0.003:
        return
    kicker(c, 'IN YOUR CHART', 430, a)
    u = ease(clamp((t - (CHART_T0 + 0.2)) / 0.8)) * a
    y = 550
    for s in E['chart_big']:
        text(c, s, CX, y + 10 * (1 - u), fit('cg600i', 74, s), GOLD_DK, u)
        y += 80
    u = ease(clamp((t - (CHART_T0 + 1.0)) / 0.8)) * a
    text(c, E['chart_src'], CX, y - 20, font('dm400', 24), INK_DIM, u)
    u = ease(clamp((t - (CHART_T0 + 1.7)) / 0.8)) * a
    rule(c, y + 42, u, 110)
    for k, s in enumerate(E['chart_small']):
        text(c, s, CX, y + 126 + 48 * k + 8 * (1 - u), fit('dm500' if k else 'dm400', 36, s), INK if k else INK_SOFT, u)


SURF = skia.Surface(W, H)


def render_episode(t, E, D1, D2):
    c = SURF.getCanvas()
    B.page(c, t)
    E['draw'](c, t)
    opening(c, t, E)
    story(c, t, E)
    verse(c, t, E, D1, D2)
    meaning(c, t, E)
    chart(c, t, E)
    B.question(c, t, Q_T0, Q_END, E['question'])
    B.end_card(c, t, END_T0)
    B.footer(c, t)
    fo = ramp(t, TOTAL - 0.5, TOTAL)
    if fo > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), paint(IVORY, fo))
    return SURF.makeImageSnapshot()


def music_for(phrases, extra_bells=()):
    def music(total):
        bells = [(0.5, 0.12), (VERSE_T0, 0.10), (MEAN_T0, 0.08), (Q_T0, 0.12)] + list(extra_bells)
        return B.score(total, phrases, bells, ())
    return music
