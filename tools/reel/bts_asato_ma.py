"""Beyond the Self, episode 6: "What is real?" Brihadaranyaka Upanishad 1.3.28 (asato ma sad gamaya), for New Year's Eve.

Text checked 21 Dec 2026: the Sanskrit as printed on Wikipedia's Pavamana Mantra page and shlokam.org; the verse number
and the text's own reading (the unreal is death, darkness is the world cut off from awareness, light is awareness) from
Swami Krishnananda's Brihadaranyaka Upanishad, chapter 1, third brahmana. The English is Sutram's own, in plain words.
The drawing: a small gold figure walks a maze in shadow and comes out into open light.
The chart scene: Jupiter as knowledge (Brihat Parashara Hora Shastra, chapter 3).

    python3 tools/reel/bts_asato_ma.py stills 3 9 16 23 26.5 33 38 43 47.5
    python3 tools/reel/bts_asato_ma.py build
"""
import math, os, sys
from collections import deque
import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import beyond_self as B
import bts_common as C
from beyond_self import col, paint, clamp, ease, ramp, deva, GOLD, GOLD_LT, GOLD_DK, INK, INK_SOFT, IVORY

ID = 'asato-ma'
WORK = f'/tmp/reel/{ID}'
D1 = deva('असतो मा सद्गमय', 60, INK)
D2 = deva('तमसो मा ज्योतिर्गमय', 60, INK)

# ---- the maze: 7 by 7 cells, carved once with a fixed seed, entered at the bottom middle, left at the top middle ----
N, S = 7, 60
X0, Y0 = 540 - N * S / 2, 1110
ENT, EXIT = (N - 1, 3), (0, 3)
LIGHT = (540.0, 1058.0)


def _carve(seed=6):
    rs = np.random.default_rng(seed)
    seen = {ENT}; stack = [ENT]; links = set()
    while stack:
        r, c = stack[-1]
        nb = [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
              if 0 <= r + dr < N and 0 <= c + dc < N and (r + dr, c + dc) not in seen]
        if nb:
            nxt = nb[rs.integers(len(nb))]
            links.add(frozenset(((r, c), nxt))); seen.add(nxt); stack.append(nxt)
        else:
            stack.pop()
    return links


LINKS = _carve()


def _solve():
    prev = {ENT: None}; q = deque([ENT])
    while q:
        cur = q.popleft()
        if cur == EXIT:
            break
        r, c = cur
        for nb in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if nb not in prev and frozenset((cur, nb)) in LINKS:
                prev[nb] = cur; q.append(nb)
    path = []; cur = EXIT
    while cur is not None:
        path.append(cur); cur = prev[cur]
    return path[::-1]


def centre(cell):
    r, c = cell
    return (X0 + (c + 0.5) * S, Y0 + (r + 0.5) * S)


ROUTE = [(centre(ENT)[0], Y0 + N * S + 2)] + [centre(cl) for cl in _solve()] + [(centre(EXIT)[0], Y0 - 26), LIGHT]
_seg = [math.dist(ROUTE[k], ROUTE[k + 1]) for k in range(len(ROUTE) - 1)]
_cum = np.concatenate([[0], np.cumsum(_seg)])

WALLS = []
for r in range(N):
    for c in range(N):
        x, y = X0 + c * S, Y0 + r * S
        if (r == 0 and (r, c) != EXIT) or (r > 0 and frozenset(((r, c), (r - 1, c))) not in LINKS):
            WALLS.append((x, y, x + S, y))
        if c == 0 or frozenset(((r, c), (r, c - 1))) not in LINKS:
            WALLS.append((x, y, x, y + S))
        if c == N - 1:
            WALLS.append((x + S, y, x + S, y + S))
        if r == N - 1 and (r, c) != ENT:
            WALLS.append((x, y + S, x + S, y + S))

WALK_T0, WALK_T1 = 5.9, 26.0


def where(t):
    u = clamp((t - WALK_T0) / (WALK_T1 - WALK_T0))
    u = 0.5 - 0.5 * math.cos(math.pi * u) if u < 0.06 or u > 0.94 else u      # start and stop gently
    d = u * _cum[-1]
    k = min(int(np.searchsorted(_cum, d, side='right')) - 1, len(_seg) - 1)
    f = (d - _cum[k]) / max(_seg[k], 1e-6)
    (x0, y0), (x1, y1) = ROUTE[k], ROUTE[k + 1]
    return x0 + f * (x1 - x0), y0 + f * (y1 - y0), u


def walker(c, x, y, t, moving, a, k=1.2):
    """a small figure seen from the side: head, body, arms and legs that swing while it walks"""
    ph = math.sin(t * 7.5) if moving else 0.0
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y)
    halo = paint(IVORY, 0.85 * a, True, 9.0)
    gold = paint(GOLD_DK, a, True, 4.0)
    for p in (halo, gold):
        c.drawLine(x, y - 15, x, y + 3, p)
        c.drawLine(x, y + 3, x + 4 + 7 * ph, y + 19, p); c.drawLine(x, y + 3, x - 4 - 7 * ph, y + 19, p)
        c.drawLine(x, y - 9, x - 5 - 6 * ph, y + 2, p); c.drawLine(x, y - 9, x + 5 + 6 * ph, y + 2, p)
    c.drawCircle(x, y - 24, 9.5, paint(IVORY, 0.9 * a)); c.drawCircle(x, y - 24, 8.0, paint(GOLD_DK, a))
    c.restore()


def draw(c, t):
    a = ramp(t, 0.6, 1.4) * (1 - ramp(t, C.END_T0 - 0.4, C.END_T0 + 0.4)) * (1 - 0.25 * ramp(t, C.MEAN_T0, C.MEAN_T0 + 1.0))
    if a <= 0.003:
        return
    x, y, u = where(t)
    light = ramp(u, 0.55, 1.0)                        # the shadow lifts as the figure nears the way out
    mx, my = 540, Y0 + N * S / 2
    p = skia.Paint(AntiAlias=True)                   # the maze sits in shadow
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(mx, my), 330, [col(INK, 0.12 * a * (1 - 0.85 * light)), col(INK, 0)], [0.25, 1.0]))
    c.drawCircle(mx, my, 330, p)
    g = skia.Paint(AntiAlias=True)                   # the open light beyond the way out
    gr = 90 + 330 * light
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(*LIGHT), gr, [col('#FFF4DA', (0.35 + 0.6 * light) * a), col(GOLD_LT, 0.22 * a * (0.3 + light)), col(GOLD_LT, 0)], [0.0, 0.45, 1.0]))
    c.drawCircle(LIGHT[0], LIGHT[1], gr, g)
    for k in range(12):                              # thin rays once it opens
        ang = k * math.pi / 6 + 0.05 * t
        r0, r1 = 50, 50 + 80 * light
        c.drawLine(LIGHT[0] + r0 * math.cos(ang), LIGHT[1] + r0 * math.sin(ang), LIGHT[0] + r1 * math.cos(ang), LIGHT[1] + r1 * math.sin(ang),
                   paint(GOLD, 0.35 * light * a, True, 1.6))
    wall = paint(INK_SOFT, (0.62 - 0.4 * light) * a, True, 3.0)
    for (x0, y0, x1, y1) in WALLS:
        c.drawLine(x0, y0, x1, y1, wall)
    if t > WALK_T0:                                  # the way it has come, a faint gold trace
        d = clamp(u) * _cum[-1]
        trail = skia.Path(); trail.moveTo(*ROUTE[0])
        for k in range(1, len(ROUTE)):
            if _cum[k] <= d:
                trail.lineTo(*ROUTE[k])
            else:
                break
        trail.lineTo(x, y)
        c.drawPath(trail, paint(GOLD, 0.35 * a, True, 2.0))
    moving = WALK_T0 < t < WALK_T1
    walker(c, x, y + (0 if u < 0.999 else 8), t, moving, a * ramp(t, 1.0, 2.0))


E = dict(
    title=['What is', 'real?'],
    source_line='Brihadaranyaka Upanishad 1.3.28',
    source_gloss='Asato ma: from the unreal',
    beats=[['A year can feel like a maze.', 'Turn after turn, wall after wall.'],
           ['Many walls were worries', 'that never came true.'],
           ['Keep walking toward the light.', 'The way out was open.']],
    kicker_verse='BRIHADARANYAKA UPANISHAD 1.3.28',
    e1=['Lead me from the unreal to the real.'],
    e2=['Lead me from darkness to light,'],
    e2_big='from death to the deathless.',
    word='sat', word_gloss='WHAT IS REAL',
    mean_big=['Moods, worries and roles', 'come and go.'],
    mean_small=['The prayer asks to be led to what stays', 'when everything else has passed.'],
    chart_big=['Jupiter is knowledge.'],
    chart_src='Brihat Parashara Hora Shastra, chapter 3',
    chart_small=['Find your Jupiter on your free chart', 'at sutram.ca'],
    question=['What from this year', 'will still be true next year?'],
    draw=draw)

music = C.music_for([])                             # replaced by its own recipe in tools/reel/rescore.py


def render(t):
    return C.render_episode(t, E, D1, D2)


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        B.stills(render, sys.argv[2:], WORK)
    else:
        B.build(render, C.TOTAL, ID, WORK, music, cover_t=3.4)
