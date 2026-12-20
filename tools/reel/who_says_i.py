"""Sutram Reel 2: "Who says I?" The I-maker (ahankara) drawn as a stamp that prints "mine" on whatever happens.

Video 2 of the Koham list (plan/state.json koham_9dec.videos["2"]), for Lesson 4 of the course Who am I? by Sutram
(The Light & The 'I'-Maker, the Sun). Approved with the whole list on 9 Dec. Same Reels look as video 12
(tools/reel/small_universe.py): the topic in plain words first, what you learn about your chart at the bottom; then the
picture, the old books, yoga, a practice, your chart, and Lesson 4's mirror question word for word; the Letter card last.

Sources, each opened on 20 Dec 2026:
- Vivekachudamani 93 to 94 (wisdomlib.org, Madhavananda 1921): manas weighs, buddhi decides, ahankara identifies this
  body as one's own self, chitta seeks what is pleasant.
- Bhagavad Gita 3.27 (holy-bhagavad-gita.org): prakriteh kriyamanani gunaih karmani sarvashah, ahankara-vimudhatma
  kartaham iti manyate. All actions are done by the modes of nature; one bewildered by the ego thinks "I am the doer".
- Yoga Sutra 2.6 (wisdomlib.org, with Vyasa): drg-darshana-shaktyor ekatmatevasmita. Asmita is the appearance of
  identity between the power that sees and the power of seeing.
- Ramana Maharshi, Who am I? (archive.arunachala.org), section 9: "the 'I' thought is the first"; when another thought
  rises, ask to whom it rose, then "Who am I?", and it goes quiet.
- The Sun as the atma, the self: Brihat Parashara Hora Shastra, chapter 3. The Sun as the I-maker is the course's reading.

    python3 tools/reel/who_says_i.py stills 3 15 26 39 52 63 75 81
    python3 tools/reel/who_says_i.py build
"""
import math, os, shutil, subprocess, sys, wave
import numpy as np
import skia

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seven_grahas_one_life as M
from seven_grahas_one_life import (W, H, FPS, MX, TW, BG, BGH, NAVY, SLATE, WARM, TERRA, TERRA_DK, ORANGE_DK, GOLD, GOLD_LT, BRASS,
                                   font, col, paint, clamp, ease, ramp, lerp, text, block)
import shivoham as SH

REPO = M.REPO
ID = 'who-says-i'
WORK = f'/tmp/reel/{ID}'

S = [(0, 7.0), (7.0, 20.0), (20.0, 33.0), (33.0, 45.0), (45.0, 58.0), (58.0, 68.0), (68.0, 80.0), (80.0, 82.8)]
TOTAL = S[-1][1]
I_PIC, I_GITA, I_YOGA, I_ASK, I_CHART, I_Q, I_END = 1, 2, 3, 4, 5, 6, 7

D1 = SH.deva('प्रकृतेः क्रियमाणानि गुणैः कर्माणि सर्वशः', 50, NAVY, TW)
D2 = SH.deva('अहङ्कारविमूढात्मा कर्ताहमिति मन्यते', 50, NAVY, TW)


# ---------------- scene timing helpers (as in small_universe.py) ----------------
def sa(t, i, delay=0.0, out=None):
    s0, s1 = S[i]
    if out is not None:
        s1 = out
    if t < s0 or t >= s1:
        return 0.0
    a = ramp(t, s0 + 0.15 + delay, s0 + 1.0 + delay) if i else 1.0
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
    return block(c, fit(s if isinstance(s, list) else [s], f), MX, y + slide(t, i, delay), f, NAVY, sa(t, i, delay), 88)


def body(c, t, i, s, y, delay=0.5, hexc=SLATE):
    f = font('in400', 44)
    return block(c, fit(s, f), MX, y + slide(t, i, delay), f, hexc, sa(t, i, delay), 60)


def accent(c, t, i, s, y, delay):
    f = font('fr500i', 46)
    return block(c, fit(s if isinstance(s, list) else [s], f), MX, y + slide(t, i, delay), f, TERRA_DK, sa(t, i, delay), 58)


def source(c, t, i, s, delay=1.8):
    f = font('in400', 28)
    fit([s], f)
    text(c, s, MX, 1640, f, WARM, sa(t, i, delay) * 0.95)


# ---------------- the stage: four cards and the stamp ----------------
CARDS = [('my body', 100, 940), ('my thoughts', 560, 940), ('my job', 100, 1210), ('my mood', 560, 1210)]
CW, CH = 420, 230
STAMP_T = [S[I_PIC][0] + 3.2 + 2.0 * k for k in range(4)]     # when each card is stamped
PRESS = 0.32
INK_OFF = [S[I_ASK][0] + 3.0 + 1.1 * k for k in range(4)]     # when each print fades in the practice scene
Q_T = S[I_ASK][0] + 7.6


def stage_alpha(t):
    a = ramp(t, S[I_PIC][0] + 0.2, S[I_PIC][0] + 1.2)
    a *= 1 - 0.55 * ramp(t, S[I_CHART][0], S[I_CHART][0] + 1.0)
    a *= 1 - ramp(t, S[I_END][0] - 0.6, S[I_END][0])
    return a


def icon(c, k, cx, cy, a):
    p = paint(BRASS, a, True, 3.0)
    if k == 0:                                   # a person
        c.drawCircle(cx, cy - 30, 14, p)
        b = skia.Path(); b.moveTo(cx - 26, cy + 26); b.quadTo(cx, cy - 22, cx + 26, cy + 26); c.drawPath(b, p)
    elif k == 1:                                 # a thought cloud
        for (dx, dy, r) in ((-18, 0, 15), (2, -10, 19), (22, 0, 14), (2, 10, 13)):
            c.drawCircle(cx + dx, cy + dy, r, p)
        c.drawCircle(cx - 34, cy + 26, 4, p); c.drawCircle(cx - 44, cy + 36, 2.5, p)
    elif k == 2:                                 # a briefcase
        c.drawRoundRect(skia.Rect.MakeLTRB(cx - 30, cy - 14, cx + 30, cy + 26), 5, 5, p)
        c.drawRoundRect(skia.Rect.MakeLTRB(cx - 11, cy - 26, cx + 11, cy - 14), 4, 4, p)
        c.drawLine(cx - 30, cy + 4, cx + 30, cy + 4, p)
    else:                                        # weather: a sun behind a cloud
        c.drawCircle(cx - 8, cy - 8, 15, p)
        for j in range(8):
            ang = j * math.pi / 4
            c.drawLine(cx - 8 + 21 * math.cos(ang), cy - 8 + 21 * math.sin(ang), cx - 8 + 28 * math.cos(ang), cy - 8 + 28 * math.sin(ang), p)
        cl = skia.Path(); cl.moveTo(cx - 10, cy + 26); cl.lineTo(cx + 30, cy + 26)
        cl.quadTo(cx + 40, cy + 10, cx + 24, cy + 6); cl.quadTo(cx + 18, cy - 10, cx + 2, cy + 4); cl.quadTo(cx - 14, cy + 6, cx - 10, cy + 26)
        c.drawPath(cl, paint(BGH, a)); c.drawPath(cl, p)


def print_mark(c, cx, cy, a, word='MINE', rot=-8):
    """the stamp's print: the word in a box, rotated a little, the ink a little uneven"""
    if a <= 0.003:
        return
    c.save(); c.translate(cx, cy); c.rotate(rot)
    f = font('fr600', 54)
    w = f.measureText(word)
    r = skia.Rect.MakeLTRB(-w / 2 - 22, -44, w / 2 + 22, 24)
    c.drawRoundRect(r, 8, 8, paint(TERRA, 0.85 * a, True, 4.0))
    c.drawRoundRect(r.makeInset(7, 7), 5, 5, paint(TERRA, 0.45 * a, True, 1.6))
    text(c, word, 0, 6, f, TERRA, 0.88 * a, 'center')
    c.restore()


def stamp(c, x, y, a, squash=0.0):
    """a rubber stamp seen from the side: a round knob, a neck, a block, the rubber"""
    if a <= 0.003:
        return
    c.save(); c.translate(x, y)
    p_wood = paint(TERRA_DK, a)
    c.drawCircle(0, -150, 34, p_wood)
    c.drawRoundRect(skia.Rect.MakeLTRB(-14, -122, 14, -70), 6, 6, p_wood)
    sq = 1 - 0.12 * squash
    c.drawRoundRect(skia.Rect.MakeLTRB(-92, -72, 92, -72 + 52 * sq), 10, 10, paint(TERRA, a))
    c.drawRoundRect(skia.Rect.MakeLTRB(-86, -20 * sq - 2, 86, 0), 4, 4, paint(NAVY, 0.85 * a))
    c.drawLine(-70, -48, 70, -48, paint(GOLD_LT, 0.6 * a, True, 2.0))
    c.restore()


def stamp_path(t):
    """where the stamp is: above each card in turn, pressing down at its time; later it rises and leaves"""
    pts = [(cx + CW / 2, cy + CH / 2 + 10) for _, cx, cy in CARDS]
    home = (540, 880)
    t0 = S[I_PIC][0] + 1.2
    if t < t0:
        return home[0], home[1] - 40, 0.0
    if t >= STAMP_T[-1] + 0.9:                     # after the last print it rises away and fades
        u = ease(clamp((t - STAMP_T[-1] - 0.9) / 1.0))
        return pts[3][0], pts[3][1] - 60 - 120 * u, 0.0
    prev = home
    for k, ts in enumerate(STAMP_T):
        start = ts - 1.2 if k else t0
        if t < ts:
            u = ease(clamp((t - start) / (ts - 0.25 - start)))
            x = lerp(prev[0], pts[k][0], u); y = lerp(prev[1] - 60, pts[k][1] - 60, u)
            return x, y, 0.0
        if t < ts + PRESS:
            v = math.sin(math.pi * (t - ts) / PRESS)
            return pts[k][0], pts[k][1] - 60 + 60 * v, v
        prev = pts[k]
        if k == 3 or t < STAMP_T[k + 1] - 1.2:
            u = ease(clamp((t - ts - PRESS) / 0.6))
            return pts[k][0], pts[k][1] - 60 * u, 0.0
    return home[0], home[1], 0.0


def draw_stage(c, t):
    a = stage_alpha(t)
    if a <= 0.003:
        return
    for k, (lab, x, y) in enumerate(CARDS):
        r = skia.Rect.MakeLTRB(x, y, x + CW, y + CH)
        c.drawRoundRect(r, 22, 22, paint('#FBF7EF', a))
        c.drawRoundRect(r, 22, 22, paint(BRASS, 0.7 * a, True, 1.6))
        icon(c, k, x + 70, y + 92, a)
        text(c, lab, x + 128, y + 108, font('fr500i', 46), NAVY, a)
        ink = ramp(t, STAMP_T[k] + PRESS * 0.5, STAMP_T[k] + PRESS * 0.5 + 0.12) * (1 - ramp(t, INK_OFF[k], INK_OFF[k] + 0.9))
        print_mark(c, x + CW / 2 + 70, y + CH - 52, ink * a, 'MINE', -8 + 5 * (k % 2))
    sx, sy, squash = stamp_path(t)
    sa_ = ramp(t, S[I_PIC][0] + 0.8, S[I_PIC][0] + 1.6) * (1 - ramp(t, STAMP_T[-1] + 0.9, STAMP_T[-1] + 1.7))
    stamp(c, sx, sy, sa_ * a, squash)
    qa = ramp(t, Q_T, Q_T + 0.8) * (1 - ramp(t, S[I_CHART][0] - 0.2, S[I_CHART][0] + 0.8))
    if qa > 0.003:
        text(c, 'to whom?', 540, 860, font('fr500i', 72), TERRA_DK, qa, 'center')


# ---------------- the words ----------------
def scene_text(c, t):
    i = 0
    a = sa(t, i)
    if a > 0:
        text(c, 'Know yourself · The sense of “I”', MX, 300, font('in500', 32), TERRA, a)
        f = font('fr600', 96)
        for k, ln in enumerate(fit(['Who says', '“I”?'], f)):
            text(c, ln, MX, 456 + k * 112, f, NAVY, a)
        text(c, 'The voice that calls everything mine.', MX, 690, font('fr400i', 50), SLATE, a)
        text(c, 'What you will learn', MX, 1356, font('in500', 30), TERRA, a)
        for k, ln in enumerate(fit(['The I-maker,', 'and the Sun in your chart'], font('fr500i', 52))):
            text(c, ln, MX, 1418 + k * 62, font('fr500i', 52), NAVY, a)
        print_mark(c, 760, 560, a, 'MINE', -10)
    i = I_PIC
    kicker(c, t, i, 'The picture')
    yh = head(c, t, i, ['A stamp that says', '“mine”'])
    body(c, t, i, ['All day, something in you stamps', '“mine” on whatever happens.'], yh + 96)
    accent(c, t, i, 'Its name is ahankara, the I-maker.', yh + 250, 4.2)
    source(c, t, i, 'Vivekachudamani 93 to 94: ahankara takes the body as “me”', 2.6)
    i = I_GITA
    kicker(c, t, i, 'What the old books say')
    yh = head(c, t, i, ['Who is the doer?'])
    for k, d in enumerate((D1, D2)):
        u = sa(t, i, 0.5 + 0.3 * k)
        if u > 0:
            SH.draw_deva(c, d, yh + 90 + 70 * k, u, slide(t, i, 0.5 + 0.3 * k))
    body(c, t, i, ['Every action is done by nature’s', 'three strands. Confused by the', 'I-maker, a person thinks:'], yh + 250, 1.6)
    accent(c, t, i, '“I am the doer.”', yh + 430, 3.4)
    source(c, t, i, 'Bhagavad Gita 3.27 · ahankara, the I-maker; karta, the doer')
    i = I_YOGA
    kicker(c, t, i, 'In yoga')
    yh = head(c, t, i, ['Mixing up the seer', 'and the seeing'])
    body(c, t, i, ['Patanjali calls it asmita, the “I am”', 'feeling: taking the one who sees and', 'the tools it sees through as one.'], yh + 96)
    source(c, t, i, 'Yoga Sutra 2.6')
    i = I_ASK
    kicker(c, t, i, 'A practice')
    yh = head(c, t, i, ['Ask: to whom?'])
    body(c, t, i, ['Ramana Maharshi taught that of', 'all thoughts, “the ‘I’ thought is the', 'first”. When a thought comes, ask:', 'to whom? To me. Then: who am I?'], yh + 96)
    source(c, t, i, 'Ramana Maharshi, Who am I? (Nan Yar?), section 9')
    i = I_CHART
    kicker(c, t, i, 'In your chart')
    yh = head(c, t, i, ['The Sun and', 'the sense of “I”'])
    body(c, t, i, ['The old texts call the Sun the atma,', 'the self. The course reads the', 'I-maker through it too.'], yh + 96)
    accent(c, t, i, 'Find your Sun at sutram.ca.', yh + 310, 3.0)
    source(c, t, i, 'Hora Shastra, ch. 3 · Who am I?, Lesson 4 · Sutram’s reading')
    i = I_Q
    kicker(c, t, i, 'A question to carry today')
    f = font('fr500i', 60)
    rows = ['Notice the next moment', 'you want to be seen. Stay', 'with the bare feeling of “I”', 'before any story attaches', 'to it. What is it made of?']
    for k, ln in enumerate(fit(rows, f)):
        d = 0.3 + (1.8 if k >= 4 else 0.0)
        text(c, ln, MX, 384 + k * 82 + slide(t, i, d), f, NAVY, sa(t, i, d))
    source(c, t, i, 'From the course Who am I? by Sutram, Lesson 4', 2.8)
    i = I_END
    a = sa(t, i, 0.0)
    if a > 0:
        text(c, 'EVERY SUNDAY, A LETTER ABOUT YOU', W / 2, 760, font('in500', 30), TERRA, a, 'center')
        text(c, 'Free Sunday Letter', W / 2, 900, font('fr600', 104), NAVY, a, 'center')
        text(c, 'Link in bio', W / 2, 1010, font('fr500i', 66), TERRA_DK, a, 'center')
        text(c, 'sutram.ca', W / 2, 1110, font('in500', 40), ORANGE_DK, a, 'center')


SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    c.clear(skia.Color(*BG))
    draw_stage(c, t)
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
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
               '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for k in range(f0, f1):
            pr.stdin.write(render(k / FPS).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).tobytes())
        pr.stdin.close()
        if pr.wait() != 0:
            sys.exit(f'scene {n + 1} failed')
        os.replace(tmp, final)
        names.append(final)
    with open(f'{outdir}/list.txt', 'w') as fh:
        for p in names:
            fh.write(f"file '{p}'\n")


def thud(sr, peak):
    """a rubber stamp meeting paper: a low knock with a short papery tail"""
    n = int(0.35 * sr)
    tt = np.arange(n) / sr
    rs = np.random.default_rng(3)
    y = 0.8 * np.sin(2 * math.pi * 105 * tt) * np.exp(-tt / 0.045) + 0.5 * np.sin(2 * math.pi * 190 * tt) * np.exp(-tt / 0.03)
    nz = rs.standard_normal(n) * np.exp(-tt / 0.012)
    y += 0.35 * np.convolve(nz, np.ones(12) / 12, 'same')
    return peak * y / np.max(np.abs(y))


def sounds(path):
    import sab_tera as ST
    with wave.open(path, 'rb') as w:
        sr, nch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64).reshape(-1, nch) / 32767
    hits = [(ts + PRESS * 0.5, thud(sr, 0.16)) for ts in STAMP_T]
    SA4 = 138.59 * 4
    for t0, r, pk in ((0.6, 1.0, 0.12), (S[I_GITA][0], 3 / 2, 0.07), (S[I_YOGA][0], 5 / 4, 0.07), (Q_T, 2.0, 0.08),
                      (S[I_CHART][0], 1.0, 0.07), (S[I_Q][0], 3 / 2, 0.09), (S[I_END][0], 1.0, 0.10)):
        hits.append((t0, ST.bell(sr, pk, f0=SA4 * r)))
    for t0, b in hits:
        i0 = int(t0 * sr); i1 = min(len(x), i0 + len(b))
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
    sounds(WORK + '/drone.wav')
    run('-i', WORK + '/video.mp4', '-i', WORK + '/drone.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
        '-shortest', '-movflags', '+faststart', WORK + '/final.tmp.mp4')
    shutil.move(WORK + '/final.tmp.mp4', f'{out}/{ID}-1.mp4')
    run('-i', f'{out}/{ID}-1.mp4', '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', WORK + '/x.tmp.mp4')
    shutil.move(WORK + '/x.tmp.mp4', f'{out}/{ID}-x.mp4')
    run('-ss', '3.0', '-i', f'{out}/{ID}-1.mp4', '-frames:v', '1', '-q:v', '2', f'{out}/{ID}-1.jpg')
    print('built', out, TOTAL)


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        stills(sys.argv[2:])
    elif sys.argv[1] == 'build':
        build()
    else:
        scenes()
