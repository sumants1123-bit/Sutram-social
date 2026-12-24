"""Sutram series "Beyond the Self": one old verse a reel, ivory and gold, Sanskrit with English, Indian instruments.

Sumant, Sat 19 Dec 2026 9:27 PM, sharing Gemini's list (Tat Tvam Asi, Purnam Adah, Kena, Shiva Manasa Puja,
Drig Drishya Viveka, Asato Ma, Pratah Smaranam): "let's create a series of these mantras. Do not create that we
already posted, okay? Make it a nice design and post it." Shivoham and the two birds already went out, so they are not
remade here.

This file is the series' look and sound. Each episode (tools/reel/bts_*.py) gives its own drawing, words and timeline.
  Look: the course's palette (plan/koham_course_brief.txt: ivory #f8f4ec, near-black ink, gold hairlines, terracotta),
        Cormorant Garamond headlines, DM Sans labels, Noto Serif Devanagari for the Sanskrit, a thin gold frame and the
        North Indian chart square as a faint line motif. Every drawing is original line art in gold.
  Sound: made here. The tanpura drone (tanpura.py), a hammered-string melody in raga Bhupali (Sa Re Ga Pa Dha) on the
        drone's Sa, temple bells, and a light room. No voice: a recited Sanskrit track needs a real reciter.
  Rules: the opening names the topic in plain words (9 Dec); the last 2.8 s are the Letter card (strategy v2).
"""
import math, os, shutil, subprocess, sys, wave
import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import seven_grahas_one_life as M
from seven_grahas_one_life import W, H, FPS, col, paint, clamp, ease, ramp, with_alpha
import look as LOOK
import shivoham as S

REPO = M.REPO
FD = os.path.join(REPO, 'assets', 'fonts')

# ---------------- the palette ----------------
IVORY, IVORY_2, IVORY_3 = '#F8F4EC', '#F1E9DA', '#E9DDC6'
INK, INK_SOFT, INK_DIM = '#1F1C19', '#57504A', '#8E857A'
GOLD, GOLD_LT, GOLD_DK = '#B68D40', '#D9BC7C', '#8A6726'
TERRA = '#A8553A'

# ---------------- type ----------------
TF = {'cg600': 'cormorant-garamond-latin-600-normal.ttf', 'cg500': 'cormorant-garamond-latin-500-normal.ttf',
      'cg500i': 'cormorant-garamond-latin-500-italic.ttf', 'cg600i': 'cormorant-garamond-latin-600-italic.ttf',
      'dm400': 'dm-sans-latin-400-normal.ttf', 'dm500': 'dm-sans-latin-500-normal.ttf'}
_TF = {k: skia.Typeface.MakeFromFile(os.path.join(FD, v)) for k, v in TF.items()}
_F = {}


def font(key, size):
    k = (key, round(size, 1))
    if k not in _F:
        f = skia.Font(_TF[key], size)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        f.setSubpixel(True)
        _F[k] = f
    return _F[k]


def fit(key, size, s, maxw=940):
    while font(key, size).measureText(s) > maxw and size > 22:
        size -= 1
    return font(key, size)


from noperiods import tidy


def text(c, s, x, y, f, hexc, a=1.0, align='center'):
    s = tidy(s)      # Sumant, 24 Dec 2026: no periods in any video or post
    if a <= 0.003:
        return
    w = f.measureText(s)
    x = x - w / 2 if align == 'center' else x - w if align == 'right' else x
    c.drawString(s, x, y, f, paint(hexc, a))


def lines(c, rows, x, y0, step, f, hexc, a, t=None, t0=None, stagger=0.25, rise=10):
    """several centred lines, each easing in after the one before"""
    for k, s in enumerate(rows):
        u = a if t is None else ease(clamp((t - (t0 + stagger * k)) / 0.7)) * a
        text(c, s, x, y0 + step * k + rise * (1 - (u / a if a > 0 else 0)), f, hexc, u)


def spaced(c, s, x, y, f, hexc, a, track=5.0):
    if a <= 0.003:
        return
    ws = [f.measureText(ch) for ch in s]
    total = sum(ws) + track * (len(s) - 1)
    cx = x - total / 2
    p = paint(hexc, a)
    for ch, w_ in zip(s, ws):
        c.drawString(ch, cx, y, f, p)
        cx += w_ + track


def kicker(c, s, y, a):
    spaced(c, s, 540, y, font('dm500', 26), GOLD_DK, a, 6.0)


def rule(c, cy, a, w=120):
    """a gold hairline with a small terracotta diamond: the series' divider"""
    if a <= 0.003:
        return
    L = w * ease(a)
    c.drawLine(540 - L, cy, 540 - 16, cy, paint(GOLD, 0.85 * a, True, 1.6))
    c.drawLine(540 + 16, cy, 540 + L, cy, paint(GOLD, 0.85 * a, True, 1.6))
    d = skia.Path(); d.moveTo(540, cy - 7); d.lineTo(547, cy); d.lineTo(540, cy + 7); d.lineTo(533, cy); d.close()
    c.drawPath(d, paint(TERRA, a))


def deva(s, size=56, hexc=INK, maxw=940):
    return S.deva(s, size, hexc, maxw)


draw_deva = S.draw_deva

# ---------------- the page ----------------
_rng = np.random.default_rng(11)
_noise = (_rng.random((H // 2, W // 2)) * 255).astype(np.uint8)
_g = np.zeros((H // 2, W // 2, 4), np.uint8)
_g[..., 0] = 120; _g[..., 1] = 96; _g[..., 2] = 60; _g[..., 3] = (_noise * 0.07).astype(np.uint8)
GRAIN = skia.Image.fromarray(_g, colorType=skia.kRGBA_8888_ColorType)


def page(c, t, frame_a=1.0):
    c.clear(col(IVORY))
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 760), 1250, [col('#FDFBF6'), col(IVORY), col(IVORY_3)], [0.0, 0.55, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)
    c.drawImageRect(GRAIN, skia.Rect.MakeWH(W, H), skia.SamplingOptions(skia.FilterMode.kLinear))
    if frame_a > 0.003:                       # the thin double frame
        c.drawRect(skia.Rect.MakeLTRB(40, 40, W - 40, H - 40), paint(GOLD, 0.45 * frame_a, True, 1.4))
        c.drawRect(skia.Rect.MakeLTRB(52, 52, W - 52, H - 52), paint(GOLD, 0.25 * frame_a, True, 1.0))
        for (x, y) in ((40, 40), (W - 40, 40), (40, H - 40), (W - 40, H - 40)):
            d = skia.Path(); d.moveTo(x, y - 9); d.lineTo(x + 9, y); d.lineTo(x, y + 9); d.lineTo(x - 9, y); d.close()
            c.drawPath(d, paint(GOLD, 0.6 * frame_a))


def chart_square(c, cx, cy, size, a, hexc=GOLD):
    """the North Indian chart: a square, its two diagonals, and the inner diamond"""
    if a <= 0.003:
        return
    h = size / 2
    pp = paint(hexc, a, True, 1.4)
    c.drawRect(skia.Rect.MakeLTRB(cx - h, cy - h, cx + h, cy + h), pp)
    c.drawLine(cx - h, cy - h, cx + h, cy + h, pp)
    c.drawLine(cx + h, cy - h, cx - h, cy + h, pp)
    d = skia.Path(); d.moveTo(cx, cy - h); d.lineTo(cx + h, cy); d.lineTo(cx, cy + h); d.lineTo(cx - h, cy); d.close()
    c.drawPath(d, pp)


def _mark():
    P = dict(orn=GOLD_DK, paper=IVORY, flame=TERRA)
    svg = LOOK.mark_seal(120, P, 4.0).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' style="overflow:visible"', '')
    os.makedirs('/tmp/reel/beyond-self', exist_ok=True)
    fn = '/tmp/reel/beyond-self/mark.svg'
    open(fn, 'w').write(svg)
    dom = skia.SVGDOM.MakeFromStream(skia.FILEStream.Make(fn))
    sz = dom.containerSize()
    surf = skia.Surface(int(sz.width() + 20), int(sz.height() + 20))
    cv = surf.getCanvas(); cv.clear(skia.Color4f(0, 0, 0, 0)); cv.translate(10, 10); dom.render(cv)
    return surf.makeImageSnapshot()


MARK = _mark()


def footer(c, t, a=None):
    fa = ramp(t, 1.4, 2.2) if a is None else a
    if fa <= 0.003:
        return
    s = 58 / MARK.height()
    p = skia.Paint(AntiAlias=True); p.setAlphaf(fa)
    c.save(); c.translate(540, 1752); c.scale(s, s)
    c.drawImage(MARK, -MARK.width() / 2, -MARK.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()
    spaced(c, 'SUTRAM.CA', 540, 1814, font('dm500', 22), INK_DIM, fa, 3.0)


def end_card(c, t, t0):
    a = ramp(t, t0 - 0.1, t0 + 0.5)
    if a <= 0.003:
        return
    kicker(c, 'EVERY SUNDAY, A LETTER ABOUT YOU', 680, a)
    text(c, 'Free Sunday Letter', 540, 820, font('cg600', 104), INK, a)
    rule(c, 880, a, 130)
    text(c, 'Link in bio', 540, 972, font('cg500i', 66), GOLD_DK, a)


def question(c, t, t0, t1, rows):
    """the closing question: a rule, the label, then the question itself"""
    a = ramp(t, t0, t0 + 0.6) * (1 - ramp(t, t1 - 0.5, t1))
    if a <= 0.003:
        return
    u = ease(clamp((t - (t0 + 0.1)) / 0.8)) * a
    rule(c, 560, u)
    text(c, 'A question to carry today', 540, 640, font('dm500', 30), GOLD_DK, u)
    for k, s in enumerate(rows):
        uk = ease(clamp((t - (t0 + 0.6 + 0.35 * k)) / 0.8)) * a
        text(c, s, 540, 748 + 80 * k + 10 * (1 - uk), fit('cg600', 70, s), INK, uk)


# ---------------- the sound ----------------
SR = 48000
SA = 138.59                     # tanpura.py's Sa (C#3)
BHUPALI = {'S': 1.0, 'R': 9 / 8, 'G': 5 / 4, 'P': 3 / 2, 'D': 5 / 3}


def note_hz(name, octave=1):
    """'S', 'R', 'G', 'P', 'D' with an octave above the drone's Sa (1 = one octave up); a trailing ',' is one octave lower"""
    low = name.endswith(',')
    high = name.endswith("'")
    base = BHUPALI[name.rstrip(",'")]
    return SA * (2 ** octave) * base * (0.5 if low else 2.0 if high else 1.0)


def hammered(f0, dur=3.2, amp=1.0, seed=0):
    """a hammered string, like a santoor's: bright attack, harmonics that fade from the top, two strings a hair apart"""
    rs = np.random.default_rng(seed)
    t = np.arange(int(SR * dur)) / SR
    y = np.zeros_like(t)
    for det in (1.0, 1.0017):
        for n in range(1, 14):
            fn = n * f0 * det * math.sqrt(1 + 0.00035 * n * n)
            if fn > 11000:
                break
            tau = 2.6 / (1 + 0.42 * (n - 1))
            y += (1 / n ** 0.85) * np.exp(-t / tau) * np.sin(2 * math.pi * fn * t + rs.uniform(0, 6.28))
    y *= np.minimum(1.0, t / 0.002)
    k = int(0.006 * SR)
    burst = rs.standard_normal(k) * np.exp(-np.arange(k) / (0.0015 * SR)) * 0.35
    y[:k] += np.convolve(burst, np.ones(6) / 6, 'same')
    return amp * y / np.max(np.abs(y))


def plink(dur=1.6, f0=920, f1=1500, amp=1.0):
    """a drop into still water"""
    t = np.arange(int(SR * dur)) / SR
    f = f0 + (f1 - f0) * (1 - np.exp(-t / 0.03))
    ph = 2 * math.pi * np.cumsum(f) / SR
    y = np.sin(ph) * np.exp(-t / 0.09) + 0.35 * np.sin(ph * 1.5) * np.exp(-t / 0.05)
    return amp * y / np.max(np.abs(y))


def room(x, mix=0.18, secs=1.8, seed=5):
    """a light hall: the dry signal plus a decaying noise impulse response"""
    rs = np.random.default_rng(seed)
    n = int(SR * secs)
    ir = rs.standard_normal(n) * np.exp(-np.arange(n) / (SR * secs / 6.5))
    ir = np.convolve(ir, np.ones(8) / 8, 'same')
    ir /= np.sqrt(np.sum(ir ** 2))
    L = len(x) + n
    N = 1 << (L - 1).bit_length()
    wet = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:len(x)]
    return x + mix * wet


def score(total, phrases, bells=(), plinks=(), mel_peak=0.30):
    """the melody line: phrases is a list of (start, [(beat, note), ...], beat_seconds)"""
    n = int(SR * total)
    mel = np.zeros(n)
    k = 0
    for start, notes, beat in phrases:
        for b, nm in notes:
            f0 = note_hz(nm)
            s = hammered(f0, 3.4, 1.0, seed=k); k += 1
            i0 = int((start + b * beat) * SR); i1 = min(n, i0 + len(s))
            if i0 < n:
                mel[i0:i1] += 0.55 * s[: i1 - i0]
    mel = room(mel, 0.22)
    mel = mel_peak * mel / (np.max(np.abs(mel)) + 1e-9)
    fx = np.zeros(n)
    for t0, peak in bells:
        b = S.bell(SR, peak)
        i0 = int(t0 * SR); i1 = min(n, i0 + len(b))
        fx[i0:i1] += b[: i1 - i0]
    for t0, peak in plinks:
        p = plink(amp=peak)
        i0 = int(t0 * SR); i1 = min(n, i0 + len(p))
        fx[i0:i1] += p[: i1 - i0]
    fx = room(fx, 0.25)
    return mel, fx


def add_music(path, mel, fx, pan=0.15):
    with wave.open(path, 'rb') as w:
        sr, nch, nn = w.getframerate(), w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(nn), dtype=np.int16).astype(np.float64).reshape(-1, nch) / 32767
    m = min(len(x), len(mel))
    x[:m, 0] += (1 - pan) * mel[:m] + fx[:m]
    x[:m, 1 % nch] += (1 + pan) * mel[:m] * 0.92 + fx[:m]
    fade = int(0.9 * sr)
    x[-fade:] *= np.linspace(1.0, 0.0, fade)[:, None]
    x = np.clip(x, -0.95, 0.95)
    with wave.open(path, 'wb') as w:
        w.setnchannels(nch); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


# ---------------- making the files ----------------
def stills(render, times, work):
    os.makedirs(work + '/stills', exist_ok=True)
    for t in times:
        p = f'{work}/stills/t{float(t):05.1f}.png'
        render(float(t)).save(p, skia.kPNG)
        print(p)


def build(render, total, ID, work, music, cover_t=3.4):
    """render every frame to one file, add the drone and the music, then the X copy and the cover"""
    from tanpura import drone
    os.makedirs(work, exist_ok=True)
    out = os.path.join(REPO, 'posts', ID)
    os.makedirs(out, exist_ok=True)
    tmp = work + '/video.tmp.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(round(total * FPS)):
        arr = render(k / FPS).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
        pr.stdin.write(arr.tobytes())
    pr.stdin.close()
    assert pr.wait() == 0
    os.replace(tmp, work + '/video.mp4')
    drone(total, work + '/drone.wav', level_db=-22)
    mel, fx = music(total)
    add_music(work + '/drone.wav', mel, fx)
    run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
    run('-i', work + '/video.mp4', '-i', work + '/drone.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
        '-shortest', '-movflags', '+faststart', work + '/final.tmp.mp4')
    shutil.move(work + '/final.tmp.mp4', f'{out}/{ID}-1.mp4')
    run('-i', f'{out}/{ID}-1.mp4', '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', work + '/x.tmp.mp4')
    shutil.move(work + '/x.tmp.mp4', f'{out}/{ID}-x.mp4')
    run('-ss', str(cover_t), '-i', f'{out}/{ID}-1.mp4', '-frames:v', '1', '-q:v', '2', f'{out}/{ID}-1.jpg')
    print('built', out, f'{total:.1f} s')
