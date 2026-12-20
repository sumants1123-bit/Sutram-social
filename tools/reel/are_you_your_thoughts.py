"""Sutram Reel: "Are you your thoughts?" Verses 1 and 3 of Adi Shankaracharya's Nirvana Shatakam, the second reel in
the Shivoham series. Same night on Kailash as tools/reel/shivoham.py, whose drawings and music this file reuses.

Sumant, Tue 15 Dec 2026 7:35 PM, after the Shivoham verses: "And similarly we'll have few more like that."
Verse 1 names the mind, the intellect, the ego and memory; verse 3 names hatred, clinging, greed, confusion, pride and
envy. Text as printed at shlokam.org/shloka/nirvana-shatakam.htm (read 19 Dec 2026), the refrain written as in the first
reel. The English is Sutram's own, in plain words.
The chart scene is the course's own map (Who am I?, Lessons 2 to 4: the Moon for the mind, Mercury for the intellect,
the Sun for the 'I'-maker), shown as Sutram's reading. The closing question is Lesson 2's mirror question, word for word.
The opening names the topic in plain words (his rule, 9 Dec); the last 2.8 s are the Letter card (strategy v2).

    python3 tools/reel/are_you_your_thoughts.py stills 3 12 25 33 39 43
    python3 tools/reel/are_you_your_thoughts.py build
"""
import os, shutil, subprocess, sys, wave
import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shivoham as S
from shivoham import W, H, FPS, font, paint, clamp, ease, ramp, text, ASH, ASH_SOFT, ASH_DIM, MOON, GOLD, SKY0

REPO = S.REPO
ID = 'are-you-your-thoughts'
WORK = f'/tmp/reel/{ID}'

# ---------------- the words ----------------
REFRAIN_LINE = ('चिदानन्दरूपः शिवोऽहं शिवोऽहम्', 'I am consciousness and bliss. I am Shiva, I am Shiva.')
V1 = [('मनोबुद्ध्यहङ्कार चित्तानि नाहं', 'I am not the mind, the intellect, the ego, or memory.'),
      ('न च श्रोत्रजिह्वे न च घ्राणनेत्रे', 'Not the ears or the tongue, not the nose or the eyes.'),
      ('न च व्योम भूमिर्न तेजो न वायुः', 'Not space, not earth, not fire, not air.'),
      REFRAIN_LINE]
V3 = [('न मे द्वेषरागौ न मे लोभमोहौ', 'No hatred, no clinging, no greed, no confusion.'),
      ('मदो नैव मे नैव मात्सर्यभावः', 'No pride, no envy in me.'),
      ('न धर्मो न चार्थो न कामो न मोक्षः', 'No duty, no wealth, no desire, no liberation.'),
      REFRAIN_LINE]
D1 = [S.deva(dv, 56, ASH, S.MAXW) for dv, _ in V1]
D3 = [S.deva(dv, 56, ASH, S.MAXW) for dv, _ in V3]
E1 = [(en, S.fit('fr400i', 38, en, S.MAXW)) for _, en in V1]
E3 = [(en, S.fit('fr400i', 38, en, S.MAXW)) for _, en in V3]

# ---------------- timing (seconds) ----------------
OPEN_END = 4.8
V1_T0, V3_T0, LINE_DT, VERSE_HOLD = 5.4, 18.4, 2.25, 12.4
CHART_T0, CHART_END = 31.2, 37.0
Q_T0 = 37.4
END_T0 = 42.6
TOTAL = END_T0 + 2.8
BELLS = [(0.6, 0.15), (V1_T0 + 3 * LINE_DT, 0.10), (V3_T0, 0.08), (V3_T0 + 3 * LINE_DT, 0.10), (CHART_T0 + 0.2, 0.12), (Q_T0 + 0.2, 0.14)]
ROLLS = [1.6, Q_T0 + 1.4]


# ---------------- the scenes ----------------
def verse(c, t, t0, D, E, label):
    a_all = ramp(t, t0 - 0.2, t0 + 0.4) * (1 - ramp(t, t0 + VERSE_HOLD - 0.6, t0 + VERSE_HOLD))
    if a_all <= 0.003:
        return
    S.spaced(c, label, 540, 420, font('in500', 26), GOLD, a_all, 5.0)
    y = 480
    for k in range(4):
        u = ease(clamp((t - (t0 + k * LINE_DT)) / 0.7)) * a_all
        S.draw_deva(c, D[k], y + 60, u, 14 * (1 - u))
        en, f = E[k]
        ue = ease(clamp((t - (t0 + k * LINE_DT + 0.45)) / 0.7)) * a_all
        text(c, en, 540, y + 118 + 10 * (1 - ue), f, MOON if k == 3 else ASH_SOFT, ue, 'center')
        y += 164


def opening(c, t):
    a = ramp(t, 0.3, 1.0) * (1 - ramp(t, OPEN_END - 0.5, OPEN_END + 0.1))
    if a <= 0.003:
        return
    S.spaced(c, 'KNOW YOURSELF', 540, 424, font('in500', 28), GOLD, a, 6.0)
    f = font('fr600', 84)
    for k, ln in enumerate(('Are you your', 'thoughts and moods?')):
        u = ease(clamp((t - (0.7 + 0.25 * k)) / 0.7)) * a
        text(c, ln, 540, 548 + 100 * k + 12 * (1 - u), f, ASH, u, 'center')
    u = ease(clamp((t - 1.8) / 0.7)) * a
    text(c, 'Six verses from Adi Shankaracharya, 8th century', 540, 1600, font('in400', 30), ASH_SOFT, u, 'center')
    text(c, 'Nirvana Shatakam, verses 1 and 3', 540, 1648, font('fr500i', 38), MOON, u, 'center')


def chart(c, t):
    a = ramp(t, CHART_T0, CHART_T0 + 0.6) * (1 - ramp(t, CHART_END - 0.5, CHART_END))
    if a <= 0.003:
        return
    S.spaced(c, 'IN YOUR CHART', 540, 430, font('in500', 28), GOLD, a, 6.0)
    for k, (g, what) in enumerate((('The Moon', 'is the mind.'), ('Mercury', 'is the intellect.'), ('The Sun', 'is the sense of I.'))):
        u = ease(clamp((t - (CHART_T0 + 0.3 + 0.45 * k)) / 0.7)) * a
        y = 534 + 78 * k + 10 * (1 - u)
        text(c, f'{g} {what}', 540, y, font('fr500i', 56), MOON if k == 0 else ASH, u, 'center')
    u = ease(clamp((t - (CHART_T0 + 1.8)) / 0.7)) * a
    text(c, "Sutram's reading", 540, 760, font('in400', 26), ASH_DIM, u, 'center')
    u = ease(clamp((t - (CHART_T0 + 2.5)) / 0.8)) * a
    S.tripundra(c, 826, u, 110)
    text(c, 'The verses point to the one', 540, 906 + 8 * (1 - u), font('in400', 36), ASH_SOFT, u, 'center')
    text(c, 'who sees all three.', 540, 954 + 8 * (1 - u), font('in400', 36), ASH_SOFT, u, 'center')


def question(c, t):
    a = ramp(t, Q_T0, Q_T0 + 0.6) * (1 - ramp(t, END_T0 - 0.5, END_T0))
    if a <= 0.003:
        return
    u1 = ease(clamp((t - (Q_T0 + 0.1)) / 0.8)) * a
    S.tripundra(c, 560, u1, 110)
    text(c, 'A question to carry today', 540, 640, font('in500', 30), GOLD, u1, 'center')
    u2 = ease(clamp((t - (Q_T0 + 0.6)) / 0.8)) * a
    text(c, 'When a mood arrives today,', 540, 736 + 10 * (1 - u2), font('fr600', 54), ASH, u2, 'center')
    text(c, 'pause and name it in one word.', 540, 802 + 10 * (1 - u2), font('fr600', 54), ASH, u2, 'center')
    u3 = ease(clamp((t - (Q_T0 + 1.8)) / 0.8)) * a
    text(c, 'Was this reaction chosen,', 540, 900 + 10 * (1 - u3), font('fr500i', 54), MOON, u3, 'center')
    text(c, 'or was it learned long ago?', 540, 966 + 10 * (1 - u3), font('fr500i', 54), MOON, u3, 'center')


def end_card(c, t):
    a = ramp(t, END_T0 - 0.1, END_T0 + 0.5)
    if a <= 0.003:
        return
    S.spaced(c, 'EVERY SUNDAY, A LETTER ABOUT YOU', 540, 640, font('in500', 26), GOLD, a, 4.5)
    text(c, 'Free Sunday Letter', 540, 790, font('fr600', 96), ASH, a, 'center')
    S.tripundra(c, 860, a, 90)
    text(c, 'Link in bio', 540, 960, font('fr500i', 60), MOON, a, 'center')


# ---------------- one frame ----------------
SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    S.sky(c, t)
    S.moon(c, t, ramp(t, 0.0, 1.2))
    S.ash(c, t, ramp(t, 0.5, 2.0))
    S.kailash(c, t, ramp(t, 0.0, 0.9), ease(clamp(t / 2.2)))
    if t < OPEN_END + 0.4:
        S.trishul(c, t, ramp(t, 0.6, 1.6) * (1 - ramp(t, OPEN_END - 0.6, OPEN_END + 0.3)), top=756, bot=1460, s=1.12)
    opening(c, t)
    verse(c, t, V1_T0, D1, E1, 'VERSE 1')
    verse(c, t, V3_T0, D3, E3, 'VERSE 3')
    chart(c, t)
    question(c, t)
    end_card(c, t)
    S.footer(c, t)
    fo = ramp(t, TOTAL - 0.5, TOTAL)
    if fo > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), paint(SKY0, fo))
    return SURF.makeImageSnapshot()


def stills(times, outdir=WORK + '/stills'):
    os.makedirs(outdir, exist_ok=True)
    for t in times:
        p = f'{outdir}/t{float(t):05.1f}.png'
        render(float(t)).save(p, skia.kPNG)
        print(p)


# ---------------- the music: the first reel's, re-timed ----------------
def add_music(path):
    with wave.open(path, 'rb') as w:
        sr, nch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64).reshape(-1, nch) / 32767
    hm = S.hum(sr, len(x))
    for ch in range(nch):
        x[:, ch] += hm
    for t0, peak in BELLS:
        b = S.bell(sr, peak)
        i0 = int(t0 * sr); i1 = min(len(x), i0 + len(b))
        for ch in range(nch):
            x[i0:i1, ch] += b[: i1 - i0]
    for t0 in ROLLS:
        r = S.roll(sr)
        i0 = int(t0 * sr); i1 = min(len(x), i0 + len(r))
        for ch, pan in ((0, 0.8), (1, 1.0)):
            x[i0:i1, ch % nch] += pan * r[: i1 - i0]
    fade = int(0.8 * sr)
    x[-fade:] *= np.linspace(1.0, 0.0, fade)[:, None]
    x = np.clip(x, -0.95, 0.95)
    with wave.open(path, 'wb') as w:
        w.setnchannels(nch); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def build():
    from tanpura import drone
    os.makedirs(WORK, exist_ok=True)
    out = os.path.join(REPO, 'posts', ID)
    os.makedirs(out, exist_ok=True)
    tmp = WORK + '/video.tmp.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(round(TOTAL * FPS)):
        arr = render(k / FPS).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
        pr.stdin.write(arr.tobytes())
    pr.stdin.close()
    assert pr.wait() == 0
    os.replace(tmp, WORK + '/video.mp4')
    drone(TOTAL, WORK + '/drone.wav')
    add_music(WORK + '/drone.wav')
    run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
    run('-i', WORK + '/video.mp4', '-i', WORK + '/drone.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
        '-shortest', '-movflags', '+faststart', WORK + '/final.tmp.mp4')
    shutil.move(WORK + '/final.tmp.mp4', f'{out}/{ID}-1.mp4')
    run('-i', f'{out}/{ID}-1.mp4', '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', WORK + '/x.tmp.mp4')
    shutil.move(WORK + '/x.tmp.mp4', f'{out}/{ID}-x.mp4')
    run('-ss', '3.4', '-i', f'{out}/{ID}-1.mp4', '-frames:v', '1', '-q:v', '2', f'{out}/{ID}-1.jpg')
    print('built', out, f'{TOTAL:.1f} s')


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        stills(sys.argv[2:])
    else:
        build()
