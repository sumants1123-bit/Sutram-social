"""The three quote cards still scheduled, as short moving reels (strategy v1, plan/strategy.md, 9 Dec: quote cards become
8 to 12 second reels, because reels brought 62% of Instagram views with 9% of the posts).

The words are the cards' own, from plan/wisdom_bank.json via specs/wisdom-*.json: nothing is added to what a teacher said.
Each reel opens with a small plain-words line naming the topic (Sumant's opening rule, 9 Dec). The Reels' cream look,
tanpura drone, Sutram mark at the end, a soft fade so the loop starts clean.

    python3 tools/reel/quote_reels.py stills iyengar 2 8
    python3 tools/reel/quote_reels.py build iyengar|kabir|sivananda|all
Writes posts/<post-id>/<post-id>-reel.mp4, -reel-x.mp4 (720 x 1280) and -reel.jpg (the cover). The card jpgs stay as they are.
"""
import math, os, shutil, subprocess, sys, wave
import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import seven_grahas_one_life as M
from seven_grahas_one_life import (W, H, FPS, BG, NAVY, SLATE, WARM, TERRA_DK, GOLD, GOLD_LT, BRASS, L_BODY,
                                   font, col, paint, clamp, ease, ramp, text, with_alpha, mixhex, wrap, person, seated)
import sab_tera as ST                                       # spaced(), MARK, BG_HEX, bell()

REPO = M.REPO
SA4 = 138.59 * 4                                            # the drone's Sa, two octaves up (tanpura.py)


def up(t, t0, d=0.7):
    return ease(clamp((t - t0) / d))


def lines_in(c, t, lines, y0, lh, f, t0, stagger=0.4, hexc=NAVY):
    for i, s in enumerate(lines):
        u = up(t, t0 + i * stagger)
        text(c, s, 540, y0 + i * lh + 10 * (1 - u), f, hexc, u, 'center')


def rule(c, t, y, t0):
    ru = up(t, t0, 0.8)
    if ru > 0:
        c.drawLine(540 - 130 * ru, y, 540 - 14, y, paint(BRASS, 0.8, True, 1.6))
        c.drawLine(540 + 14, y, 540 + 130 * ru, y, paint(BRASS, 0.8, True, 1.6))
        c.drawCircle(540, y, 4.5, paint(GOLD, ru))


def who(c, t, name, where, y, t0):
    u = up(t, t0, 0.8)
    ST.spaced(c, name, 540, y, font('in500', 28), TERRA_DK, u, 5.0)
    text(c, where, 540, y + 58, font('fr400i', 34), SLATE, up(t, t0 + 0.3, 0.8), 'center')


def footer(c, t, y, t0):
    fa = ramp(t, t0, t0 + 0.8)
    if fa <= 0:
        return
    s = 64 / ST.MARK.height()
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(fa)
    c.save()
    c.translate(540, y)
    c.scale(s, s)
    c.drawImage(ST.MARK, -ST.MARK.width() / 2, -ST.MARK.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()
    text(c, 'SUTRAM.CA', 540, y + 70, font('in500', 26), WARM, fa, 'center')


def glow(c, x, y, r, a, hexc=GOLD_LT):
    if a <= 0.003:
        return
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col(hexc, a), col(hexc, 0.0)]))
    c.drawCircle(x, y, r, g)


# ---------------- Iyengar: one person standing still, a plumb line, attention rising from the feet ----------------
def iyengar(c, t):
    a = ramp(t, 0.0, 1.2)
    FX, FY, K = 528, 846, 1.55
    sway = 2.4 * math.exp(-t / 1.3) * math.sin(2.4 * t)     # a small sway that settles into stillness
    pts = {}

    def fig():
        c.save()
        c.translate(FX, FY)
        c.rotate(sway)
        pts.update(person(c, L_BODY, t, k=K, hr=1.0, lean=0, legs=(0, 0, 0, 0), near=(3, 2), far=(-3, 2), cloth='dhoti'))
        c.restore()
    with_alpha(c, a, fig)
    # the plumb line: still, while the body comes to rest on it
    pa = ramp(t, 0.8, 1.8)
    if pa > 0 and pts:
        top_y = FY + pts['top'][1] - 70
        c.drawLine(FX, top_y, FX, FY - 26, paint(BRASS, 0.75 * pa, True, 1.6))
        c.drawCircle(FX, top_y, 4, paint(BRASS, pa))
        bob = skia.Path()
        bob.moveTo(FX, FY - 2)
        bob.cubicTo(FX - 9, FY - 14, FX - 7, FY - 26, FX, FY - 28)
        bob.cubicTo(FX + 7, FY - 26, FX + 9, FY - 14, FX, FY - 2)
        bob.close()
        c.drawPath(bob, paint(BRASS, pa))
    # attention rising: feet, then the breath at the chest, then the head
    if pts:
        heart_y, head_y = FY + pts['heart'][1], FY + pts['head'][1]
        u = ease(clamp((t - 3.0) / 4.2))
        y = lerp3(FY - 18, heart_y, head_y, u)
        glow(c, FX + 6, y, 74, 0.62 * ramp(t, 2.6, 3.2) * a)
    ST.spaced(c, 'ON THE BODY AND THE MIND', 540, 930, font('in500', 27), TERRA_DK, ramp(t, 0.5, 1.2), 5.5)
    lines_in(c, t, ['Steady the body with care,', 'and the mind follows it inward.'], 1036, 72, font('fr500i', 58), 1.4)
    rule(c, t, 1160, 3.0)
    who(c, t, 'B.K.S. IYENGAR', 'His teaching in our words · Light on Yoga, 1966', 1240, 3.4)
    footer(c, t, 1420, 4.6)


def lerp3(a, b, c_, u):
    return a + (b - a) * (u / 0.5) if u < 0.5 else b + (c_ - b) * ((u - 0.5) / 0.5)


# ---------------- Kabir: one person sitting, the breath moving in and out ----------------
def kabir(c, t):
    a = ramp(t, 0.0, 1.2)
    SX, SY, S = 540, 790, 1.42
    cy = SY - 110 * S
    br = 0.5 - 0.5 * math.cos(2 * math.pi * t / 8.0)        # in for 4 s, out for 4 s
    r = 168 + 62 * br
    for rr, al in ((r, 0.42), (r * 1.2, 0.22)):
        c.drawCircle(SX, cy, rr, paint(GOLD, al * a, True, 2.0))
    glow(c, SX, cy, r, (0.10 + 0.08 * br) * a)
    seated(c, SX, SY, S, a, t)
    ST.spaced(c, 'ON THE BREATH', 540, 958, font('in500', 27), TERRA_DK, ramp(t, 0.5, 1.2), 5.5)
    lines_in(c, t, ['“God is the breath', 'of all breath.”'], 1066, 78, font('fr500i', 66), 1.4)
    rule(c, t, 1196, 3.0)
    who(c, t, 'KABIR', 'Songs of Kabir, tr. Rabindranath Tagore, 1915', 1276, 3.4)
    footer(c, t, 1450, 4.6)


# ---------------- Sivananda: six words, six beads on one thread ----------------
SIX = ['Serve', 'Love', 'Give', 'Purify', 'Meditate', 'Realize']
SIX_T0, SIX_DT = 1.4, 0.62


def sivananda(c, t):
    ST.spaced(c, 'SIX WORDS FOR A WHOLE PATH', 540, 400, font('in500', 27), TERRA_DK, ramp(t, 0.3, 1.0), 5.5)
    BXc, Y0, DY = 402, 506, 112
    ta = ramp(t, 0.6, 1.4)
    c.drawLine(BXc, Y0 - 40, BXc, Y0 + DY * 5 + 40, paint(BRASS, 0.7 * ta, True, 1.6))
    f = font('fr500i', 66)
    for i, w in enumerate(SIX):
        y = Y0 + DY * i
        u = up(t, SIX_T0 + SIX_DT * i, 0.6)
        last = i == len(SIX) - 1
        if u > 0:
            glow(c, BXc, y, (70 if last else 44) * (0.6 + 0.4 * u), (0.75 if last else 0.55) * u)
        c.drawCircle(BXc, y, 11, paint(BG_HEX(), ta))
        c.drawCircle(BXc, y, 11, paint(mixhex(BRASS, GOLD, u), max(ta, u)))
        c.drawCircle(BXc, y, 11, paint(BRASS, 0.9 * ta, True, 1.6))
        text(c, w, BXc + 44, y + 23 + 8 * (1 - u), f, NAVY, u)
    rule(c, t, 1236, 5.4)
    who(c, t, 'SWAMI SIVANANDA', 'His motto · Divine Life Society, Rishikesh', 1316, 5.8)
    footer(c, t, 1494, 6.8)


def BG_HEX():
    return ST.BG_HEX


REELS = {
    'iyengar': dict(post='wisdom-iyengar-body', draw=iyengar, total=10.0, cover=8.0,
                    bells=[(0.5, 0.14, 1.0)]),
    'kabir': dict(post='wisdom-kabir-breath', draw=kabir, total=10.0, cover=8.0,
                  bells=[(0.5, 0.14, 1.0)]),
    'sivananda': dict(post='wisdom-sivananda-six-steps', draw=sivananda, total=12.0, cover=9.5,
                      bells=[(0.4, 0.12, 1.0)] + [(SIX_T0 + SIX_DT * i, 0.05, r)
                                                  for i, r in enumerate((1, 9 / 8, 5 / 4, 4 / 3, 3 / 2, 5 / 3))]),
}

SURF = skia.Surface(W, H)


def frame(name, t):
    R = REELS[name]
    c = SURF.getCanvas()
    c.clear(skia.Color(*BG))
    R['draw'](c, t)
    fo = ramp(t, R['total'] - 0.6, R['total'])
    if fo > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), paint(ST.BG_HEX, fo))
    return SURF.makeImageSnapshot()


def stills(name, times):
    out = f'/tmp/reel/quotes/{name}'
    os.makedirs(out, exist_ok=True)
    for t in times:
        p = f'{out}/t{float(t):05.1f}.png'
        frame(name, float(t)).save(p, skia.kPNG)
        print(p)


def sound(path, total, bells):
    with wave.open(path, 'rb') as w:
        sr, nch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64).reshape(-1, nch) / 32767
    for t0, peak, ratio in bells:
        b = ST.bell(sr, peak, f0=SA4 * ratio)
        i0 = int(t0 * sr)
        i1 = min(len(x), i0 + len(b))
        for ch in range(nch):
            x[i0:i1, ch] += b[: i1 - i0]
    fade = int(0.6 * sr)
    x[-fade:] *= np.linspace(1.0, 0.0, fade)[:, None]
    x = np.clip(x, -0.95, 0.95)
    with wave.open(path, 'wb') as w:
        w.setnchannels(nch); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def build(name):
    from tanpura import drone
    R = REELS[name]
    pid, total = R['post'], R['total']
    work = f'/tmp/reel/quotes/{name}'
    os.makedirs(work, exist_ok=True)
    out = os.path.join(REPO, 'posts', pid)
    tmp = work + '/video.tmp.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(round(total * FPS)):
        arr = frame(name, k / FPS).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
        pr.stdin.write(arr.tobytes())
    pr.stdin.close()
    assert pr.wait() == 0
    os.replace(tmp, work + '/video.mp4')
    drone(total, work + '/drone.wav')
    sound(work + '/drone.wav', total, R['bells'])
    run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
    run('-i', work + '/video.mp4', '-i', work + '/drone.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
        '-shortest', '-movflags', '+faststart', work + '/final.tmp.mp4')
    shutil.move(work + '/final.tmp.mp4', f'{out}/{pid}-reel.mp4')
    run('-i', f'{out}/{pid}-reel.mp4', '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', work + '/x.tmp.mp4')
    shutil.move(work + '/x.tmp.mp4', f'{out}/{pid}-reel-x.mp4')
    run('-ss', str(R['cover']), '-i', f'{out}/{pid}-reel.mp4', '-frames:v', '1', '-q:v', '2', f'{out}/{pid}-reel.jpg')
    print('built', out)


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        stills(sys.argv[2], sys.argv[3:])
    else:
        for n in (REELS if sys.argv[2] == 'all' else [sys.argv[2]]):
            build(n)
