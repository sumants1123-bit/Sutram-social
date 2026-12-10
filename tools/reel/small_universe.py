"""Sutram Reel 12: "You are a small universe". The twelve signs on the body, Aries the head to Pisces the feet.

His idea (Sumant, 9 Dec 2026): "video fo body and showing it as a universe aries head i mean . and matchrd with concept of
yath pinde tath brahamnde". Video 12 of the Koham list, for Lesson 1 of the course Who am I? by Sutram (The Chariot &
The Vessel: the rising sign as the shape of the vessel). Approved with the whole list on 9 Dec 11:43 AM.

The opening says the topic in plain words, and at the bottom what you learn about your chart (his rule, 9 Dec). Then the
old saying, the old book of healing, the twelve signs flying from the ring of the sky onto one body, psychology, your
rising sign as house 1, and the Lesson 1 mirror question. Drawn flat in the Reels' look.

Sources, each opened on 10 Dec 2026:
- Brihat Parashara Hora Shastra, R. Santhanam's translation (archive.org, ParasharaHoraSastra djvu text): ch. 4, 4 to 4.5,
  the limbs of the time-person from Aries: head, face, arms, heart, stomach, hip, space below navel, privities, thighs,
  knees, ankles and feet. The same verses at enjoylearningsanskrit.com/scriptures/parashara/chapter-4 (verses 2 to 5:
  Vishnu in the form of time, his limbs the signs from Aries, from the head down to the two feet).
  Ch. 11.2: physique, appearance, intellect, complexion, vigour, ... and innate nature are judged from the ascending sign.
- Charaka Samhita, Sharira Sthana 5.3 to 5.5 (carakasamhitaonline.com, Purusha Vichaya Sharira): the person is similar
  to the world; whatever is in the world is in the person, and whatever is in the person is in the world; earth is the
  body's form, air its vital breath.
- William James, The Principles of Psychology (1890), ch. 10, p. 301 (psychclassics.yorku.ca): in one person at least,
  the Self of selves is found to consist mainly of peculiar motions in the head or between the head and throat.
- "Yat pinde tat brahmande" is an old saying; no single verse is given for it, so none is named.
- The question at the end is Lesson 1's mirror question, word for word (plan/koham_course_brief.txt).
Signs on the body, never grahas (the brief: never link grahas to chakras or body parts). No chart of any person.

    python3 tools/reel/small_universe.py stills 3 12 40 52 ...
    python3 tools/reel/small_universe.py build
"""
import math, os, shutil, subprocess, sys, wave
import numpy as np
import skia

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seven_grahas_one_life as M
from seven_grahas_one_life import (W, H, FPS, MX, TW, BG, BGH, NAVY, SLATE, WARM, TERRA, TERRA_DK, ORANGE_DK, GOLD, GOLD_LT, BRASS,
                                   L_BODY, font, col, paint, clamp, ease, ramp, lerp, text, block, Cut, with_alpha, mixhex)

REPO = M.REPO
ID = 'you-are-a-small-universe'
WORK = f'/tmp/reel/{ID}'
SA4 = 138.59 * 4

S = [(0, 7.0), (7.0, 18.0), (18.0, 30.0), (30.0, 47.0), (47.0, 58.0), (58.0, 72.0), (72.0, 84.0), (84.0, 91.0)]
TOTAL = S[-1][1]
I_PIC, I_BOOKS, I_SIGNS, I_PSY, I_CHART, I_ASK, I_END = 1, 2, 3, 4, 5, 6, 7

GTF = skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
GLYPH = skia.Font(GTF, 22)
SIGNS = ['♈', '♉', '♊', '♋', '♌', '♍', '♎', '♏', '♐', '♑', '♒', '♓']
NAMES = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
LIMBS = ['head', 'face', 'arms', 'heart', 'belly', 'hips', 'below the navel', 'hidden parts', 'thighs', 'knees', 'ankles', 'feet']
# where each sign sits on the body, in the figure's frame (feet on y = 0, 620 tall)
ON_BODY = [(0, -594), (0, -547), (-98, -432), (0, -462), (0, -408), (0, -356), (0, -314), (0, -270),
           (-34, -212), (-33, -150), (-31, -82), (-40, -16)]
LAND0, LAND_DT, LAND_D = 2.4, 1.0, 0.9                       # in the signs scene: first landing, gap, flight time
DISC = 17


# ---------------- the stage: where the figure and the ring stand at time t ----------------
def stage(t):
    """(k, cy, ring_a, chart_a, disc_a): figure scale, the figure's middle, and how visible the ring, chart and signs are"""
    s1, s5 = S[I_PIC][0], S[I_CHART][0]
    u1 = ease(clamp((t - s1) / 1.4))
    k, cy = lerp(0.6, 0.9, u1), lerp(1000, 1160, u1)
    u5 = ease(clamp((t - s5) / 1.6))
    k, cy = lerp(k, 0.28, u5), lerp(cy, 1063, u5)
    return k, cy, 1 - u5, u5, 1 - ramp(t, s5, s5 + 0.8)


def ring_pos(i, t, cx, cy, rr):
    a = math.radians(-90 + 30 * i + 2.0 * t)
    return cx + rr * math.cos(a), cy + rr * math.sin(a)


def body_pos(i, cx, cy, k):
    bx, by = ON_BODY[i]
    return cx + bx * k, cy + (by + 310) * k


def disc_pos(i, t, cx, cy, k, rr):
    """on the ring until its turn in the signs scene, then a short flight onto the body"""
    t0 = S[I_SIGNS][0] + LAND0 + LAND_DT * i
    u = ease(clamp((t - t0) / LAND_D))
    if u <= 0:
        return ring_pos(i, t, cx, cy, rr), 0.0
    p0, p1 = ring_pos(i, min(t, t0), cx, cy, rr), body_pos(i, cx, cy, k)
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 - 60 * math.sin(math.pi * u)
    x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * mx + u * u * p1[0]
    y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * my + u * u * p1[1]
    return (x, y), u


def disc(c, x, y, i, a, s=1.0, lit=0.0):
    if a <= 0.003:
        return
    if lit > 0:
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), 60 * s, [col(GOLD_LT, 0.8 * lit * a), col(GOLD_LT, 0.0)]))
        c.drawCircle(x, y, 60 * s, g)
    c.drawCircle(x, y, DISC * s, paint(BGH, a))
    c.drawCircle(x, y, DISC * s, paint(mixhex(BRASS, GOLD, lit), a, True, 1.8 * s))
    f = GLYPH if s == 1.0 else skia.Font(GTF, 22 * s)
    w = f.measureText(SIGNS[i])
    c.drawString(SIGNS[i], x - w / 2, y + 8 * s, f, paint(TERRA_DK, a))


def figure(c, cx, feet_y, k, a):
    """one person standing, facing us, arms down: the time-person"""
    if a <= 0.003:
        return
    mid, dark = L_BODY['mid'], L_BODY['dark']
    limb = mixhex(mid, dark, 0.22)

    def fn():
        c.save()
        c.translate(cx, feet_y)
        c.scale(k, k)
        legs = Cut()
        for sx in (-1, 1):
            legs.cap((34 * sx, -292), (33 * sx, -150), 31, 23).cap((33 * sx, -150), (30 * sx, -26), 23, 15)
            legs.oval(30 * sx - 22 + 6 * sx, -22, 30 * sx + 22 + 6 * sx, 2)
        legs.draw(c, limb, 4.0)
        arms = Cut()
        for sx in (-1, 1):
            arms.cap((84 * sx, -494), (104 * sx, -392), 22, 18).cap((104 * sx, -392), (100 * sx, -304), 18, 14).circle(100 * sx, -294, 14)
        arms.draw(c, limb, 4.0)
        tor = skia.Path()
        tor.moveTo(-82, -500)
        tor.cubicTo(-86, -468, -58, -404, -52, -364)
        tor.cubicTo(-56, -332, -66, -302, -64, -278)
        tor.lineTo(64, -278)
        tor.cubicTo(66, -302, 56, -332, 52, -364)
        tor.cubicTo(58, -404, 86, -468, 82, -500)
        tor.cubicTo(52, -518, -52, -518, -82, -500)
        tor.close()
        Cut().add(tor).rrect(-14, -540, 14, -506, 5).circle(0, -572, 46).draw(c, mid, 4.0)
        c.restore()
    with_alpha(c, a, fn)


def chart(c, a, t):
    """the North Indian chart square in thin lines, with house 1 lit"""
    if a <= 0.003:
        return
    x0, y0, s = 280, 920, 520
    x1, y1, cxm, cym = x0 + s, y0 + s, x0 + s / 2, y0 + s / 2
    h1 = skia.Path()
    h1.moveTo(cxm, y0)
    h1.lineTo((x0 + cxm) / 2, (y0 + cym) / 2)
    h1.lineTo(cxm, cym)
    h1.lineTo((x1 + cxm) / 2, (y0 + cym) / 2)
    h1.close()
    c.drawPath(h1, paint(GOLD_LT, (0.55 + 0.1 * math.sin(1.6 * t)) * a))
    ln = paint(BRASS, 0.9 * a, True, 2.0)
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), ln)
    c.drawLine(x0, y0, x1, y1, ln)
    c.drawLine(x1, y0, x0, y1, ln)
    dm = skia.Path()
    dm.moveTo(cxm, y0)
    dm.lineTo(x1, cym)
    dm.lineTo(cxm, y1)
    dm.lineTo(x0, cym)
    dm.close()
    c.drawPath(dm, ln)
    c.drawPath(h1, paint(GOLD, 0.9 * a, True, 2.4))
    text(c, 'House 1: your rising sign', cxm, y0 - 24, font('in500', 30), TERRA_DK, a, 'center')


def draw_stage(c, t):
    k, cy, ring_a, chart_a, disc_a = stage(t)
    s7 = S[I_END][0]
    out = 1 - ramp(t, s7 - 0.6, s7)
    if out <= 0.003:
        return
    cx = 540
    rr = 333 * k
    chart(c, chart_a * out, t)
    if ring_a * out > 0.003:
        c.drawCircle(cx, cy, rr, paint(BRASS, 0.55 * ring_a * out, True, 1.6))
    lit_head = ramp(t, S[I_PSY][0] + 1.0, S[I_PSY][0] + 2.0) * (1 - ramp(t, S[I_PSY][1] - 0.6, S[I_PSY][1]))
    figure(c, cx, cy + 310 * k, k, out)
    if lit_head > 0:
        g = skia.Paint(AntiAlias=True)
        hx, hy = cx, cy + (310 - 572) * k
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(hx, hy), 120 * k, [col(GOLD_LT, 0.75 * lit_head), col(GOLD_LT, 0.0)]))
        c.drawCircle(hx, hy, 120 * k, g)
    for i in range(12):
        (x, y), u = disc_pos(i, t, cx, cy, k, rr)
        lit = lit_head if i == 0 else 0.0
        disc(c, x, y, i, disc_a * out, 1.0, max(lit, 0.6 * math.sin(math.pi * u) if 0 < u < 1 else 0.0))
    # the name of each sign and its limb, beside the body while it lands
    s3 = S[I_SIGNS][0]
    for i in range(12):
        t0 = s3 + LAND0 + LAND_DT * i + LAND_D * 0.6
        la = ramp(t, t0, t0 + 0.25) * (1 - ramp(t, t0 + LAND_DT - 0.05, t0 + LAND_DT + 0.2))
        if la > 0:
            x, y = body_pos(i, cx, cy, k)
            lx = cx + 140
            c.drawLine(x + DISC + 4, y, lx - 12, y, paint(BRASS, 0.7 * la, True, 1.4))
            text(c, f'{NAMES[i]} · {LIMBS[i]}', lx, y + 10, font('in500', 30), TERRA_DK, la)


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
    text(c, s, MX, 1530, f, WARM, sa(t, i, delay) * 0.95)


def scene_text(c, t):
    # 1 the opening: the topic in plain words, and at the bottom what you learn about your chart
    i = 0
    a = sa(t, i)
    if a > 0:
        text(c, 'Know yourself · The body and the sky', MX, 300, font('in500', 32), TERRA, a)
        f = font('fr600', 84)
        for k, ln in enumerate(fit(['You are a', 'small universe'], f)):
            text(c, ln, MX, 446 + k * 100, f, NAVY, a)
        text(c, 'Your body, drawn as the sky.', MX, 660, font('fr400i', 50), SLATE, a)
        text(c, 'What you will learn', MX, 1356, font('in500', 30), TERRA, a)
        for k, ln in enumerate(fit(['The twelve signs,', 'and your rising sign'], font('fr500i', 52))):
            text(c, ln, MX, 1418 + k * 62, font('fr500i', 52), NAVY, a)
    # 2 the picture
    i = I_PIC
    kicker(c, t, i, 'The picture')
    yh = head(c, t, i, ['One person,', 'as big as the sky'])
    body(c, t, i, ['An old Sanskrit saying:', 'yat pinde tat brahmande.', 'As in the body, so in the universe.'], yh + 100)
    accent(c, t, i, 'And that person is you.', yh + 292, 5.0)
    source(c, t, i, 'An old saying · pinda, the body; brahmanda, the universe')
    # 3 the old book of healing
    i = I_BOOKS
    kicker(c, t, i, 'What the old books say')
    yh = head(c, t, i, ['Whatever is out there', 'is in you'])
    body(c, t, i, ['India’s old book of healing says', 'the person is like the world. What is', 'in the world is in the person,', 'and what is in the person is in the world.'], yh + 100)
    accent(c, t, i, 'Its earth is your body. Its air, your breath.', yh + 352, 6.0)
    source(c, t, i, 'Charaka Samhita, Sharira Sthana 5.3 to 5.5')
    # 4 the twelve signs
    i = I_SIGNS
    kicker(c, t, i, 'In Vedic astrology')
    yh = head(c, t, i, ['The twelve signs,', 'head to feet'])
    body(c, t, i, ['Vedic astrology draws the whole sky', 'as one person: the person of time.'], yh + 100)
    accent(c, t, i, 'Aries is the head. Pisces is the feet.', yh + 232, LAND0 + LAND_DT * 12 + 0.4)
    source(c, t, i, 'Brihat Parashara Hora Shastra 4.4')
    # 5 psychology
    i = I_PSY
    kicker(c, t, i, 'In psychology')
    yh = head(c, t, i, ['Where do you', 'feel “I”?'])
    body(c, t, i, ['William James, 1890, looked inside', 'himself for the feeling of “I”. He found', 'it mostly as movements in his head', 'and throat.'], yh + 100)
    accent(c, t, i, 'The old wheel starts at the head too.', yh + 352, 6.2)
    source(c, t, i, 'William James, The Principles of Psychology (1890), chapter 10')
    # 6 your chart
    i = I_CHART
    kicker(c, t, i, 'In your chart')
    yh = head(c, t, i, ['Your rising sign', 'is your vessel'])
    body(c, t, i, ['Your Lagna, or rising sign, is the sign', 'rising in the east when you were born.', 'It is house 1 of your chart: your body,', 'your looks and your nature.'], yh + 100)
    accent(c, t, i, 'Lesson 1 asks: who rides in it?', yh + 352, 6.4)
    source(c, t, i, 'Hora Shastra 11.2 · Who am I? by Sutram, Lesson 1')
    # 7 the question to carry
    i = I_ASK
    kicker(c, t, i, 'A question to carry today')
    f = font('fr500i', 60)
    for k, ln in enumerate(fit(['The next time you walk', 'into a room, notice what', 'your body does before you', 'have decided anything.', 'Who is the one noticing?'], f)):
        d = 0.3 + (1.8 if k >= 4 else 0.0)
        text(c, ln, MX, 384 + k * 82 + slide(t, i, d), f, NAVY, sa(t, i, d))
    source(c, t, i, 'From the course Who am I? by Sutram, Lesson 1', 2.8)
    # 8 the end card
    i = I_END
    a = sa(t, i, 0.5)
    if a > 0:
        text(c, 'As in the body, so in the sky.', W / 2, 960 + slide(t, i, 0.5), font('fr500i', 64), NAVY, a, 'center')
    a = sa(t, i, 1.4)
    if a > 0:
        dy = slide(t, i, 1.4)
        text(c, 'Sutram', W / 2, 1196 + dy, font('fr600', 128), NAVY, a, 'center')
        text(c, 'sutram.ca', W / 2, 1276 + dy, font('in500', 46), ORANGE_DK, a, 'center')
        text(c, 'Know yourself · Know your time', W / 2, 1344 + dy, font('in400', 36), SLATE, a, 'center')


def draw_end(c, t):
    """the end card: the time-person small, every sign on the body, inside a thin ring"""
    s0 = S[I_END][0]
    a = ramp(t, s0 + 0.3, s0 + 1.2)
    if a <= 0.003:
        return
    k, cx, cy = 0.62, 540, 560
    c.drawCircle(cx, cy, 333 * k, paint(BRASS, 0.55 * a, True, 1.6))
    figure(c, cx, cy + 310 * k, k, a)
    for i in range(12):
        x, y = body_pos(i, cx, cy, k)
        disc(c, x, y, i, a, 0.78)


SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    c.clear(skia.Color(*BG))
    draw_stage(c, t)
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


def bells(path):
    """a soft note as each sign lands, stepping down the scale from the head to the feet"""
    import sab_tera as ST
    with wave.open(path, 'rb') as w:
        sr, nch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64).reshape(-1, nch) / 32767
    steps = [2, 15 / 8, 5 / 3, 3 / 2, 4 / 3, 5 / 4, 9 / 8, 1, 15 / 16, 5 / 6, 3 / 4, 2 / 3]
    hits = [(S[I_SIGNS][0] + LAND0 + LAND_DT * i + LAND_D, 0.045, steps[i]) for i in range(12)]
    hits.append((0.6, 0.12, 1.0))
    for t0, peak, r in hits:
        b = ST.bell(sr, peak, f0=SA4 * r)
        i0 = int(t0 * sr)
        i1 = min(len(x), i0 + len(b))
        for ch in range(nch):
            x[i0:i1, ch] += b[: i1 - i0]
    x = np.clip(x, -0.95, 0.95)
    with wave.open(path, 'wb') as w:
        w.setnchannels(nch); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def build():
    from tanpura import drone
    scenes()
    out = os.path.join(REPO, 'posts', ID)
    os.makedirs(out, exist_ok=True)
    run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
    run('-f', 'concat', '-safe', '0', '-i', WORK + '/scenes/list.txt', '-c', 'copy', WORK + '/video.tmp.mp4')
    os.replace(WORK + '/video.tmp.mp4', WORK + '/video.mp4')
    drone(TOTAL, WORK + '/drone.wav')
    bells(WORK + '/drone.wav')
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
