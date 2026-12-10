"""Sutram Reel: "Sab tera" (All is Yours). Sumant's own lines, in Devanagari and English, with Krishna's flute and feather.

Asked by Sumant, Thu 10 Dec 2026 10:16 AM Toronto:
    "Sab Tera sab tera sab tera / Jado me hai hi nahi, ta kya mera.
     Write in both hindi and translate to english and make a beautiful post and post it.
     Add krishna element mininalostc desigj to it"
His words are kept as he said them (the Punjabi 'jadon' and 'taan'), written in Devanagari. The Krishna element is a
bansuri (flute) with one peacock feather (mor pankh) tied to it, drawn minimal in the Reels' look. A small plain-words
kicker names the topic first (his opening rule, 9 Dec). Bhagavad Gita 2.71 (Krishna: free of 'mine' and free of 'I',
one finds peace) goes in the caption; checked 10 Dec at holy-bhagavad-gita.org/chapter/2/verse/71/.
A moving reel (strategy v1, plan/strategy.md: quote cards become short reels).

    python3 tools/reel/sab_tera.py stills 2 6 10
    python3 tools/reel/sab_tera.py build
"""
import math, os, shutil, subprocess, sys, wave
import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import seven_grahas_one_life as M
from seven_grahas_one_life import (W, H, FPS, BG, NAVY, SLATE, WARM, TERRA, TERRA_DK, GOLD, GOLD_LT, BRASS,
                                   font, col, paint, clamp, ease, ramp, text, with_alpha, mixhex)
import look as LOOK

REPO = M.REPO
ID = 'sab-tera'
WORK = f'/tmp/reel/{ID}'
FD = os.path.join(REPO, 'assets', 'fonts')
TOTAL = 12.0
BELLS = [(0.5, 0.16), (4.0, 0.10)]          # (time, loudness): one as the flute appears, one as the last Hindi line lands
BG_HEX = '#%02X%02X%02X' % tuple(BG[:3])

# the feather's colours: Krishna's blue at the heart of the eye
F_GOLD, F_TEAL, F_BLUE, F_NAVY = '#D2AE56', '#3C8C7C', '#2C5DA6', '#1A2C57'
F_VANE, F_BARB, F_SHAFT = '#9BB98F', '#6A9670', '#8C7B50'
# the flute: bamboo, with red thread
B_LT, B_MID, B_DK, B_EDGE, B_HOLE = '#EBD6A6', '#CDAA6B', '#A9854B', '#8A6A3A', '#3A2A18'
THREAD = '#9A3B2C'


# ---------------- the Devanagari lines (shaped by Pillow with raqm, drawn by skia) ----------------
def deva(s, size, hexc=NAVY):
    f = ImageFont.truetype(os.path.join(FD, 'noto-serif-devanagari-500.ttf'), size, layout_engine=ImageFont.Layout.RAQM)
    l, t_, r, b = f.getbbox(s, anchor='ls')
    pad = 10
    im = Image.new('RGBA', (r - l + 2 * pad, b - t_ + 2 * pad), (0, 0, 0, 0))
    rgb = tuple(int(hexc[k:k + 2], 16) for k in (1, 3, 5))
    ImageDraw.Draw(im).text((pad - l, pad - t_), s, font=f, fill=rgb + (255,), anchor='ls')
    img = skia.Image.fromarray(np.ascontiguousarray(np.array(im)), colorType=skia.kRGBA_8888_ColorType)
    return dict(img=img, x_off=l - pad, y_off=t_ - pad, adv=f.getlength(s))


# the font has no Latin comma, and the line breaks already carry the pauses, so the lines go without commas
A = [deva('सब तेरा', 70) for _ in range(3)]
A_GAP = 46
B = deva('जदों मैं है ही नहीं', 86)
C = deva('तां क्या मेरा।', 86)


def draw_deva(c, d, x, yb, a, dy=0.0):
    if a <= 0.003:
        return
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(a)
    c.drawImage(d['img'], x + d['x_off'], yb + d['y_off'] + dy, skia.SamplingOptions(skia.FilterMode.kLinear), p)


def spaced(c, s, x, y, f, hexc, a, track):
    """small capitals with letter spacing, centred on x"""
    if a <= 0.003:
        return
    ws = [f.measureText(ch) for ch in s]
    x0 = x - (sum(ws) + track * (len(s) - 1)) / 2
    for ch, w in zip(s, ws):
        c.drawString(ch, x0, y, f, paint(hexc, a))
        x0 += w + track


# ---------------- the Sutram mark for the footer ----------------
def _mark_image():
    P = dict(orn=NAVY, paper=BG_HEX, flame=GOLD)
    svg = LOOK.mark_seal(120, P, 4.0).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' style="overflow:visible"', '')
    os.makedirs(WORK, exist_ok=True)
    fn = os.path.join(WORK, 'mark.svg')
    open(fn, 'w').write(svg)
    dom = skia.SVGDOM.MakeFromStream(skia.FILEStream.Make(fn))
    sz = dom.containerSize()
    surf = skia.Surface(int(sz.width() + 20), int(sz.height() + 20))
    cv = surf.getCanvas()
    cv.clear(skia.Color4f(0, 0, 0, 0))
    cv.translate(10, 10)
    dom.render(cv)
    return surf.makeImageSnapshot()


MARK = _mark_image()

# ---------------- the flute and the feather ----------------
BX, BY, ANG, FL = 404, 752, 27.0, 640                       # the feather: quill end, lean, length
_s, _c = math.sin(math.radians(ANG)), math.cos(math.radians(ANG))
TX, TY = BX + _s * FL * 0.13, BY - _c * FL * 0.13           # where it is tied to the flute
FANG, FLEN, FTH = -8.0, 660, 26                             # the flute: tilt, length, thickness
FX = 548
FY = TY - math.tan(math.radians(-FANG)) * (FX - TX)
TIE_LOCAL = (TX - FX) / math.cos(math.radians(FANG))        # the tie, along the flute


def feather(c, t, a, dy):
    if a <= 0.003:
        return
    sway = 1.4 * math.sin(0.9 * t) + 0.45 * math.sin(2.1 * t + 0.7)

    def fn():
        c.save()
        c.translate(TX, TY + dy)                             # sway around the tie
        c.rotate(sway)
        c.translate(-TX, -TY - dy)
        c.translate(BX, BY + dy)
        c.rotate(ANG)
        sh = skia.Path()                                     # the shaft, a gentle curve
        sh.moveTo(0, 0)
        sh.quadTo(10, -FL * 0.5, 0, -FL)
        c.drawPath(sh, paint(F_SHAFT, 0.95, True, 3.4))
        for k in range(30):                                  # loose barbs along the lower shaft
            y = -46 - k * 9.2
            ln = 24 + 44 * math.sin(math.pi * (k + 1) / 31)
            wob = 2.5 * math.sin(1.3 * t + k * 0.6)
            for side in (-1, 1):
                b = skia.Path()
                b.moveTo(side * 1.5, y)
                b.quadTo(side * ln * 0.55, y - 10 + wob, side * ln, y - 30 + wob)
                c.drawPath(b, paint(F_BARB, 0.30, True, 1.4))
        cy, rx, ry = -470, 100, 178                          # the vane: a soft fill, then fine barbs to a feathery edge
        vane = skia.Path()
        vane.moveTo(0, cy + ry)
        vane.cubicTo(rx * 1.05, cy + ry * 0.55, rx * 1.08, cy - ry * 0.62, 0, cy - ry)
        vane.cubicTo(-rx * 1.08, cy - ry * 0.62, -rx * 1.05, cy + ry * 0.55, 0, cy + ry)
        vane.close()
        c.drawPath(vane, paint(F_VANE, 0.30))
        N = 46
        for k in range(N):
            s = k / (N - 1)
            y0 = cy + ry * 0.95 - s * ry * 1.86
            for side in (-1, 1):
                y1 = y0 - 22 - 26 * math.sin(math.pi * s)
                u = (y1 - cy) / ry
                w = rx * math.sqrt(max(0.0, 1 - u * u)) * (1.0 + 0.09 * math.sin(k * 2.3 + side * 1.7))
                if w < 6:
                    continue
                b = skia.Path()
                b.moveTo(0, y0)
                b.quadTo(side * w * 0.45, y0 - 5, side * w, y1)
                c.drawPath(b, paint(F_BARB, 0.40, True, 1.2))
        ey = -500                                            # the eye: gold, teal, blue, and the deep heart
        glow = skia.Paint(AntiAlias=True)
        glow.setShader(skia.GradientShader.MakeRadial(skia.Point(0, ey), 132, [col(GOLD_LT, 0.5), col(GOLD_LT, 0.0)]))
        c.drawCircle(0, ey, 132, glow)
        for (erx, ery, ddy, hexc) in ((64, 86, 0, F_GOLD), (50, 68, 6, F_TEAL), (36, 50, 11, F_BLUE)):
            c.drawOval(skia.Rect.MakeLTRB(-erx, ey - ery + ddy, erx, ey + ery + ddy), paint(hexc))
        hp = skia.Path()
        hx, hy = 0, ey + 16
        hp.moveTo(hx, hy + 30)
        hp.cubicTo(hx - 30, hy + 8, hx - 26, hy - 30, hx, hy - 22)
        hp.cubicTo(hx + 26, hy - 30, hx + 30, hy + 8, hx, hy + 30)
        hp.close()
        c.drawPath(hp, paint(F_NAVY))
        c.drawOval(skia.Rect.MakeLTRB(-64, ey - 86, 64, ey + 86), paint(mixhex(F_GOLD, NAVY, 0.25), 0.55, True, 1.3))
        c.restore()
    with_alpha(c, a, fn)


def flute(c, t, a, dy):
    if a <= 0.003:
        return

    def fn():
        c.save()
        c.translate(FX, FY + dy)
        c.rotate(FANG)
        L, T = FLEN, FTH
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-L / 2, -T / 2, L / 2, T / 2), T / 2, T / 2)
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -T / 2), skia.Point(0, T / 2)],
                                                   [col(B_LT), col(B_MID), col(B_DK)], [0.0, 0.45, 1.0]))
        c.drawRRect(rr, p)
        c.drawRRect(rr, paint(B_EDGE, 0.9, True, 1.5))
        for x0 in (-L / 2 + 36, L / 2 - 36):                 # thread bands near both ends
            for d in (-7, 0, 7):
                c.drawLine(x0 + d, -T / 2 + 1, x0 + d, T / 2 - 1, paint(THREAD, 0.85, True, 2.2))
        c.drawOval(skia.Rect.MakeLTRB(-L / 2 + 84, -5, -L / 2 + 102, 5), paint(B_HOLE, 0.85))   # the blowing hole
        for k in range(6):                                   # six finger holes
            x = 46 + k * 40
            c.drawOval(skia.Rect.MakeLTRB(x - 7, -5, x + 7, 5), paint(B_HOLE, 0.85))
        for d in (-8, 0, 8):                                 # the tie that holds the feather
            c.drawLine(TIE_LOCAL + d, -T / 2 - 3, TIE_LOCAL + d, T / 2 + 3, paint(THREAD, 0.95, True, 2.6))
        c.restore()
        # a small tassel hanging from the tie
        sw = 3.0 * math.sin(1.4 * t)
        x0, y0 = TX + 4, TY + dy + 14
        for (ex, ey_, bead) in ((10, 60, 4.6), (22, 52, 4.0)):
            pth = skia.Path()
            pth.moveTo(x0, y0)
            pth.quadTo(x0 + ex * 0.3, y0 + ey_ * 0.6, x0 + ex + sw, y0 + ey_)
            c.drawPath(pth, paint(THREAD, 0.85, True, 1.6))
            c.drawCircle(x0 + ex + sw, y0 + ey_ + bead, bead, paint(GOLD))
    with_alpha(c, a, fn)


# ---------------- one frame ----------------
SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    c.clear(skia.Color(*BG))
    dy = 16 * (1 - ease(clamp(t / 1.4)))
    feather(c, t, ramp(t, 0.25, 1.4), dy)
    flute(c, t, ramp(t, 0.0, 1.1), dy)
    spaced(c, 'ON LETTING GO', 540, 808, font('in500', 27), TERRA_DK, ramp(t, 0.5, 1.2), 5.5)
    wA = sum(d['adv'] for d in A) + A_GAP * 2                # the three "sab tera", one after another
    x = 540 - wA / 2
    for k, d in enumerate(A):
        u = ease(clamp((t - (1.0 + 0.7 * k)) / 0.6))
        draw_deva(c, d, x, 916, u, 12 * (1 - u))
        x += d['adv'] + A_GAP
    for d, yb, t0 in ((B, 1036, 3.3), (C, 1142, 3.9)):
        u = ease(clamp((t - t0) / 0.7))
        draw_deva(c, d, 540 - d['adv'] / 2, yb, u, 14 * (1 - u))
    ru = ease(clamp((t - 4.7) / 0.8))                        # a thin brass rule with a gold dot
    if ru > 0:
        c.drawLine(540 - 130 * ru, 1210, 540 - 14, 1210, paint(BRASS, 0.8, True, 1.6))
        c.drawLine(540 + 14, 1210, 540 + 130 * ru, 1210, paint(BRASS, 0.8, True, 1.6))
        c.drawCircle(540, 1210, 4.5, paint(GOLD, ru))
    e1 = ease(clamp((t - 5.2) / 0.8))
    text(c, 'All is Yours, all is Yours, all is Yours.', 540, 1294 + 10 * (1 - e1), font('fr400i', 44), SLATE, e1, 'center')
    e2 = ease(clamp((t - 6.1) / 0.8))
    f = font('fr500i', 58)
    text(c, 'When the ‘I’ itself is not,', 540, 1388 + 10 * (1 - e2), f, NAVY, e2, 'center')
    text(c, 'what is ‘mine’?', 540, 1458 + 10 * (1 - e2), f, NAVY, e2, 'center')
    fa = ramp(t, 7.0, 7.8)                                    # the footer mark
    if fa > 0:
        s = 64 / MARK.height()
        p = skia.Paint(AntiAlias=True)
        p.setAlphaf(fa)
        c.save()
        c.translate(540, 1566)
        c.scale(s, s)
        c.drawImage(MARK, -MARK.width() / 2, -MARK.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear), p)
        c.restore()
        text(c, 'SUTRAM.CA', 540, 1636, font('in500', 26), WARM, fa, 'center')
    fo = ramp(t, TOTAL - 0.6, TOTAL)                          # a soft fade at the end, so the loop starts clean
    if fo > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), paint(BG_HEX, fo))
    return SURF.makeImageSnapshot()


def stills(times, outdir=WORK + '/stills'):
    os.makedirs(outdir, exist_ok=True)
    for t in times:
        img = render(float(t))
        p = f'{outdir}/t{float(t):05.1f}.png'
        img.save(p, skia.kPNG)
        print(p)


def bell(sr, peak, dur=4.5, f0=138.59 * 4):
    """a soft temple bell on the drone's Sa (tanpura.py: Sa = 138.59 Hz), two octaves up"""
    t = np.arange(int(sr * dur)) / sr
    y = np.zeros_like(t)
    for m, amp, dec in ((1.0, 1.0, 3.0), (2.0, 0.40, 1.9), (2.76, 0.28, 1.3), (4.07, 0.16, 0.8), (5.4, 0.09, 0.5)):
        y += amp * np.sin(2 * np.pi * f0 * m * t) * np.exp(-t / dec)
    y *= np.minimum(1.0, t / 0.005)
    return peak * y / np.max(np.abs(y))


def add_bells(path):
    with wave.open(path, 'rb') as w:
        sr, nch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64).reshape(-1, nch) / 32767
    for t0, peak in BELLS:
        b = bell(sr, peak)
        i0 = int(t0 * sr)
        i1 = min(len(x), i0 + len(b))
        for ch in range(nch):
            x[i0:i1, ch] += b[: i1 - i0]
    fade = int(0.6 * sr)                                      # fade the sound with the picture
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
           '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(round(TOTAL * FPS)):
        arr = render(k / FPS).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
        pr.stdin.write(arr.tobytes())
    pr.stdin.close()
    assert pr.wait() == 0
    os.replace(tmp, WORK + '/video.mp4')
    drone(TOTAL, WORK + '/drone.wav')
    add_bells(WORK + '/drone.wav')
    run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
    run('-i', WORK + '/video.mp4', '-i', WORK + '/drone.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
        '-shortest', '-movflags', '+faststart', WORK + '/final.tmp.mp4')
    shutil.move(WORK + '/final.tmp.mp4', f'{out}/{ID}-1.mp4')
    run('-i', f'{out}/{ID}-1.mp4', '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', WORK + '/x.tmp.mp4')
    shutil.move(WORK + '/x.tmp.mp4', f'{out}/{ID}-x.mp4')
    run('-ss', '9.0', '-i', f'{out}/{ID}-1.mp4', '-frames:v', '1', '-q:v', '2', f'{out}/{ID}-1.jpg')
    print('built', out)


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        stills(sys.argv[2:])
    else:
        build()
