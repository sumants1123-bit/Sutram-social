"""Sutram Reel: "Are you your body and breath?" Verses 2 and 6 of the Nirvana Shatakam, the third and last reel of the
Shivoham series. Same night, timing and music as tools/reel/are_you_your_thoughts.py, whose scenes this file reuses.

Verse 2 as printed at greenmesg.org/stotras/brahman/nirvana_shatkam.php and, in IAST, at shlokam.org (both read
19 Dec 2026; both print 'saptadhatuh na' and 'copasthapayu'). Verse 6 as printed at both. The refrain is written as in
the first reel. The English is Sutram's own, in plain words.
The chart scene is Lesson 1 of the course (The Chariot & The Vessel: the rising sign as the vessel), shown as Sutram's
reading. The closing question is Lesson 1's mirror question, word for word.

    python3 tools/reel/are_you_your_body.py stills 3 12 25 33 39 43
    python3 tools/reel/are_you_your_body.py build
"""
import os, shutil, subprocess, sys
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shivoham as S
import are_you_your_thoughts as A
from shivoham import W, H, FPS, font, paint, clamp, ease, ramp, text, ASH, ASH_SOFT, ASH_DIM, MOON, GOLD, SKY0

REPO = S.REPO
ID = 'are-you-your-body'
WORK = f'/tmp/reel/{ID}'

V2 = [('न च प्राणसंज्ञो न वै पञ्चवायुः', 'Not the breath of life, not its five currents.'),
      ('न वा सप्तधातुः न वा पञ्चकोशः', "Not the body's seven tissues, not its five layers."),
      ('न वाक्पाणिपादं न चोपस्थपायु', 'Not speech, not hands or feet, not any organ of action.'),
      A.REFRAIN_LINE]
V6 = [('अहं निर्विकल्पो निराकाररूपो', 'I am beyond thought, without form.'),
      ('विभुत्वाच्च सर्वत्र सर्वेन्द्रियाणाम्', 'I am everywhere, behind all the senses.'),
      ('न चासङ्गतं नैव मुक्तिर्न मेयः', 'Never bound, never freed, never measured.'),
      A.REFRAIN_LINE]
D2 = [S.deva(dv, 56, ASH, S.MAXW) for dv, _ in V2]
D6 = [S.deva(dv, 56, ASH, S.MAXW) for dv, _ in V6]
E2 = [(en, S.fit('fr400i', 38, en, S.MAXW)) for _, en in V2]
E6 = [(en, S.fit('fr400i', 38, en, S.MAXW)) for _, en in V6]


def opening(c, t):
    a = ramp(t, 0.3, 1.0) * (1 - ramp(t, A.OPEN_END - 0.5, A.OPEN_END + 0.1))
    if a <= 0.003:
        return
    S.spaced(c, 'KNOW YOURSELF', 540, 424, font('in500', 28), GOLD, a, 6.0)
    f = font('fr600', 84)
    for k, ln in enumerate(('Are you your', 'body and breath?')):
        u = ease(clamp((t - (0.7 + 0.25 * k)) / 0.7)) * a
        text(c, ln, 540, 548 + 100 * k + 12 * (1 - u), f, ASH, u, 'center')
    u = ease(clamp((t - 1.8) / 0.7)) * a
    text(c, 'Six verses from Adi Shankaracharya, 8th century', 540, 1600, font('in400', 30), ASH_SOFT, u, 'center')
    text(c, 'Nirvana Shatakam, verses 2 and 6', 540, 1648, font('fr500i', 38), MOON, u, 'center')


def chart(c, t):
    t0, t1 = A.CHART_T0, A.CHART_END
    a = ramp(t, t0, t0 + 0.6) * (1 - ramp(t, t1 - 0.5, t1))
    if a <= 0.003:
        return
    S.spaced(c, 'IN YOUR CHART', 540, 430, font('in500', 28), GOLD, a, 6.0)
    u = ease(clamp((t - (t0 + 0.3)) / 0.7)) * a
    text(c, 'Your rising sign', 540, 540 + 10 * (1 - u), font('fr500i', 60), MOON, u, 'center')
    u = ease(clamp((t - (t0 + 0.75)) / 0.7)) * a
    text(c, 'is the vessel you ride in.', 540, 620 + 10 * (1 - u), font('fr500i', 60), ASH, u, 'center')
    u = ease(clamp((t - (t0 + 1.6)) / 0.7)) * a
    text(c, "Sutram's reading", 540, 690, font('in400', 26), ASH_DIM, u, 'center')
    u = ease(clamp((t - (t0 + 2.3)) / 0.8)) * a
    S.tripundra(c, 766, u, 110)
    text(c, 'Verse 6 points to the rider,', 540, 846 + 8 * (1 - u), font('in400', 36), ASH_SOFT, u, 'center')
    text(c, 'beyond thought, without form.', 540, 894 + 8 * (1 - u), font('in400', 36), ASH_SOFT, u, 'center')


def question(c, t):
    a = ramp(t, A.Q_T0, A.Q_T0 + 0.6) * (1 - ramp(t, A.END_T0 - 0.5, A.END_T0))
    if a <= 0.003:
        return
    u1 = ease(clamp((t - (A.Q_T0 + 0.1)) / 0.8)) * a
    S.tripundra(c, 540, u1, 110)
    text(c, 'A question to carry today', 540, 620, font('in500', 30), GOLD, u1, 'center')
    u2 = ease(clamp((t - (A.Q_T0 + 0.6)) / 0.8)) * a
    for k, ln in enumerate(('The next time you walk into a room,', 'notice what your body does', 'before you have decided anything.')):
        text(c, ln, 540, 712 + 62 * k + 10 * (1 - u2), S.fit('fr600', 50, ln, S.MAXW), ASH, u2, 'center')
    u3 = ease(clamp((t - (A.Q_T0 + 1.9)) / 0.8)) * a
    text(c, 'Who is the one noticing?', 540, 940 + 10 * (1 - u3), font('fr500i', 60), MOON, u3, 'center')


SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    S.sky(c, t)
    S.moon(c, t, ramp(t, 0.0, 1.2))
    S.ash(c, t, ramp(t, 0.5, 2.0))
    S.kailash(c, t, ramp(t, 0.0, 0.9), ease(clamp(t / 2.2)))
    if t < A.OPEN_END + 0.4:
        S.trishul(c, t, ramp(t, 0.6, 1.6) * (1 - ramp(t, A.OPEN_END - 0.6, A.OPEN_END + 0.3)), top=756, bot=1460, s=1.12)
    opening(c, t)
    A.verse(c, t, A.V1_T0, D2, E2, 'VERSE 2')
    A.verse(c, t, A.V3_T0, D6, E6, 'VERSE 6')
    chart(c, t)
    question(c, t)
    A.end_card(c, t)
    S.footer(c, t)
    fo = ramp(t, A.TOTAL - 0.5, A.TOTAL)
    if fo > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), paint(SKY0, fo))
    return SURF.makeImageSnapshot()


def stills(times, outdir=WORK + '/stills'):
    os.makedirs(outdir, exist_ok=True)
    for t in times:
        p = f'{outdir}/t{float(t):05.1f}.png'
        render(float(t)).save(p, skia.kPNG)
        print(p)


def build():
    from tanpura import drone
    os.makedirs(WORK, exist_ok=True)
    out = os.path.join(REPO, 'posts', ID)
    os.makedirs(out, exist_ok=True)
    tmp = WORK + '/video.tmp.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(round(A.TOTAL * FPS)):
        arr = render(k / FPS).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
        pr.stdin.write(arr.tobytes())
    pr.stdin.close()
    assert pr.wait() == 0
    os.replace(tmp, WORK + '/video.mp4')
    drone(A.TOTAL, WORK + '/drone.wav')
    A.add_music(WORK + '/drone.wav')
    run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
    run('-i', WORK + '/video.mp4', '-i', WORK + '/drone.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
        '-shortest', '-movflags', '+faststart', WORK + '/final.tmp.mp4')
    shutil.move(WORK + '/final.tmp.mp4', f'{out}/{ID}-1.mp4')
    run('-i', f'{out}/{ID}-1.mp4', '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', WORK + '/x.tmp.mp4')
    shutil.move(WORK + '/x.tmp.mp4', f'{out}/{ID}-x.mp4')
    run('-ss', '3.4', '-i', f'{out}/{ID}-1.mp4', '-frames:v', '1', '-q:v', '2', f'{out}/{ID}-1.jpg')
    print('built', out, f'{A.TOTAL:.1f} s')


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        stills(sys.argv[2:])
    else:
        build()
