"""Give each scheduled reel its own soundtrack (tools/reel/ragas.py) and swap it into the finished files.

Only the sound changes: the picture is copied as it is, for the Instagram file and the X file alike, and the result is
brought to about -18 LUFS. Scene times come from each reel's own script.

    python3 tools/reel/rescore.py tat-tvam-asi        (or: all)
"""
import os, subprocess, sys, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ragas as R
from ragas import SR, hz, place, norm, room

REPO = os.path.dirname(os.path.dirname(HERE))


def env_ramp(n, t_in, t_out=None, total=None):
    t = np.arange(n) / SR
    e = np.clip(t / max(t_in, 1e-3), 0, 1)
    if t_out is not None:
        e *= np.clip((total - t) / t_out, 0, 1)
    return e


def stereo(center, lead=None, wide=None, lead_pan=0.12):
    L = center.copy(); Rt = center.copy()
    if lead is not None:
        L += (1 - lead_pan) * lead; Rt += (1 + lead_pan) * lead
    if wide is not None:
        d = int(0.007 * SR)
        L += wide; Rt[d:] += wide[:-d]
    return L, Rt


def tat_tvam_asi(total):
    sa = R.KEYS['D3']
    n = int(total * SR)
    padv = 0.16 * R.pad(sa, total, ('S', 'P', "S'"), octave=0, breathe=0.10)
    lead = 0.30 * room(R.flute(R.phrases('yaman', 0.8, total - 1.5, 0.62, 11), total, sa, octave=1), 0.28)
    fx = np.zeros(n)
    for t0, up in ((5.6, True), (18.0, True), (30.0, False), (40.8, True)):
        place(fx, t0, R.sweep(sa, R.RAGAS['yaman']['scale'].split(), up), 0.10)
    import beyond_self as B
    place(fx, 7.55, B.plink(amp=1.0), 0.12)
    place(fx, 0.5, R.glass(hz(sa, 'S', 2)), 0.05); place(fx, 46.2, R.glass(hz(sa, 'S', 2)), 0.06)
    wide = 0.05 * R.stream(total) * env_ramp(n, 6.0, 4.0, total)
    return stereo(padv + room(fx, 0.25), lead, wide)


def who_says_i(total):
    import who_says_i as WS
    sa = R.KEYS['E3']
    n = int(total * SR)
    padv = 0.13 * R.pad(sa, total, ('S', 'P'), octave=0, breathe=0.08)
    ev = R.phrases('kafi', 0.8, total - 1.5, 0.42, 21)
    sitar = np.zeros(n)
    for k, (t0, d, tok) in enumerate(ev):
        place(sitar, t0, R.pluck(hz(sa, tok, 1), 2.6, 2.2, 0.7, 0.35, seed=k), 1.0)
        if tok.strip("',") == 'S':
            place(sitar, t0 + 0.01, R.pluck(hz(sa, 'S', 2), 2.6, 3.0, 0.8, 0.0, seed=200 + k), 0.18)
    lead = 0.24 * room(norm(sitar), 0.22)
    tab = 0.10 * norm(R.tabla(total, 76, 7.0, 45.0, sa) + R.tabla(total, 76, 58.0, total - 3.0, sa))
    fx = np.zeros(n)
    for ts in WS.STAMP_T:
        place(fx, ts + WS.PRESS * 0.5, WS.thud(SR, 0.16))
    for t0 in (20.0, 33.0, 45.0, 58.0, 68.0, 80.0):
        place(fx, t0, R.glass(hz(sa, 'S', 2), 2.5), 0.05)
    return stereo(padv + tab + room(fx, 0.15), lead)


def are_you_your_thoughts(total):
    import shivoham as SH
    sa = R.KEYS['C#3']
    n = int(total * SR)
    padv = 0.18 * R.pad(sa, total, ('S', 'M', "S'"), octave=-1, breathe=0.08)
    ev = R.phrases('malkauns', 1.0, total - 1.5, 0.8, 31, gap=(1.4, 2.6))
    veena = np.zeros(n)
    for k, (t0, d, tok) in enumerate(ev):
        place(veena, t0, R.pluck(hz(sa, tok, 0), 4.0, 4.2, 0.45, 0.15, seed=k))
    lead = 0.30 * room(norm(veena), 0.3)
    fx = np.zeros(n)
    for t0 in (1.6, 38.8):
        r = SH.roll(SR); place(fx, t0, r, 0.9)
    place(fx, 0.6, R.glass(hz(sa, 'S', 2), 3.0), 0.06); place(fx, 42.6, R.glass(hz(sa, 'S', 2), 3.0), 0.07)
    wide = 0.03 * R.crickets(total) * env_ramp(n, 3.0, 3.0, total)
    return stereo(padv + room(fx, 0.2), lead, wide)


def are_you_your_body(total):
    import shivoham as SH
    sa = R.KEYS['D3']
    n = int(total * SR)
    padv = 0.16 * R.pad(sa, total, ('S', 'P'), octave=0, breathe=0.35)      # the swell breathes in and out every 8 s
    lead = 0.22 * room(R.bowed(R.phrases('bhairav', 1.0, total - 1.5, 0.7, 41), total, sa, octave=1), 0.28)
    fx = np.zeros(n)
    for t0 in (1.6, 38.8):
        place(fx, t0, SH.roll(SR), 0.9)
    place(fx, 0.6, R.glass(hz(sa, 'S', 2)), 0.05); place(fx, 42.6, R.glass(hz(sa, 'S', 2)), 0.07)
    return stereo(padv + room(fx, 0.2), lead)


def purnam_adah(total):
    import beyond_self as B
    sa = R.KEYS['F3']
    n = int(total * SR)
    padv = 0.14 * R.pad(sa, total, ('S', 'P', "S'"), octave=0, breathe=0.10)
    ev = R.phrases('hamsadhwani', 0.6, total - 1.5, 0.55, 51)
    sant = np.zeros(n)
    for k, (t0, d, tok) in enumerate(ev):
        place(sant, t0, B.hammered(hz(sa, tok, 1), 3.2, 1.0, seed=k), 0.6)
    lead = 0.26 * room(norm(sant), 0.24)
    fx = np.zeros(n)
    scale = R.RAGAS['hamsadhwani']['scale'].split() + ["S'"]
    for k in range(6):                                  # a glass note as each circle is born, climbing the raga
        place(fx, 7.0 + 1.3 * k, R.glass(hz(sa, scale[k], 2), 2.4), 0.05)
    place(fx, 26.0, R.glass(hz(sa, 'S', 2), 3.0), 0.06)
    return stereo(padv + room(fx, 0.3), lead)


def kena(total):
    sa = R.KEYS['B2']
    n = int(total * SR)
    padv = 0.15 * R.pad(sa, total, ('N,', 'S', "S'"), octave=0, breathe=0.08)
    ev = R.phrases('marwa', 1.2, total - 1.5, 0.75, 61, gap=(3.0, 5.0))
    lead = 0.28 * room(R.flute(ev, total, sa, octave=1, breath=0.10, vib=0.006), 0.32)
    t = np.arange(n) / SR
    fade = np.clip((t - 1.0) / 3.0, 0, 1) * (1 - np.clip((t - 14.0) / 14.0, 0, 1))     # the rain thins as the thoughts do
    wide = 0.06 * R.rain(total) * fade
    fx = np.zeros(n)
    place(fx, 30.0, R.glass(hz(sa, 'S', 2), 3.5), 0.07); place(fx, 46.2, R.glass(hz(sa, 'S', 2), 3.5), 0.07)
    return stereo(padv + room(fx, 0.3), lead, wide)


def asato_ma(total):
    sa = R.KEYS['G3']
    n = int(total * SR)
    t = np.arange(n) / SR
    padv = 0.15 * R.pad(sa, total, ('S', 'P'), octave=-1, breathe=0.12)
    lead = 0.24 * room(R.bowed(R.phrases('desh', 1.0, total - 1.5, 0.72, 71), total, sa, octave=0), 0.3)
    maze = np.clip((t - 0.5) / 3.0, 0, 1) * (1 - np.clip((t - 22.0) / 4.0, 0, 1))       # wind in the maze, gone in the light
    wide = 0.06 * R.wind(total) * maze
    fx = np.zeros(n)
    place(fx, 24.6, R.sweep(sa, R.RAGAS['desh']['scale'].split(), True, gap=0.05), 0.11)   # out into the light
    place(fx, 0.5, R.glass(hz(sa, 'S', 2), 3.0), 0.05); place(fx, 30.0, R.glass(hz(sa, 'P', 1), 3.0), 0.05)
    place(fx, 46.2, R.glass(hz(sa, 'S', 2), 3.5), 0.07)
    return stereo(padv + room(fx, 0.25), lead, wide)


def pratah_smaranam(total):
    import beyond_self as B
    sa = R.KEYS['D#3']
    n = int(total * SR)
    t = np.arange(n) / SR
    padv = 0.14 * R.pad(sa, total, ('S', 'P', "S'"), octave=0, breathe=0.10)
    ev = R.phrases('bilawal', 0.8, total - 1.5, 0.5, 81)
    sant = np.zeros(n)
    for k, (t0, d, tok) in enumerate(ev):
        g = 0.45 if t0 < 15.5 else 1.0                 # quiet through the night, fuller once the sun is up
        place(sant, t0, B.hammered(hz(sa, tok, 1), 3.0, 1.0, seed=300 + k), 0.6 * g)
    lead = 0.26 * room(norm(sant), 0.24)
    day = np.clip((t - 16.0) / 3.0, 0, 1) * (1 - np.clip((t - (total - 2.5)) / 2.0, 0, 1))
    wide = 0.05 * R.birds(total, start=16.0) * day
    fx = np.zeros(n)
    place(fx, 15.5, R.sweep(sa, R.RAGAS['bilawal']['scale'].split(), True, gap=0.045), 0.10)   # the sun comes up
    for t0, tok in ((0.5, "S'"), (9.6, 'G'), (46.2, "S'")):
        place(fx, t0, R.glass(hz(sa, tok, 1), 3.0), 0.05)
    return stereo(padv + room(fx, 0.25), lead, wide)


def year_begins(total):
    """Durga in A on a thumb piano: a clock's soft tick while everyone shares one calendar, gone once your own path begins"""
    import year_begins as Y
    sa = R.KEYS['A2']
    n = int(total * SR)
    t = np.arange(n) / SR
    padv = 0.13 * R.pad(sa, total, ('S', 'P', 'R\''), octave=0, breathe=0.11)
    kal = np.zeros(n)
    for k, (t0, d, tok) in enumerate(R.phrases('durga', 0.7, total - 1.6, 0.46, 91, gap=(1.2, 2.4))):
        place(kal, t0, R.kalimba(hz(sa, tok, 2)), 0.62)
        if k % 5 == 0:
            place(kal, t0, R.kalimba(hz(sa, 'S', 1), 3.0), 0.34)
    lead = 0.27 * room(norm(kal), 0.22)
    fx = np.zeros(n)
    tick = lambda g: g * np.exp(-np.arange(int(0.05 * SR)) / (0.006 * SR)) * np.sin(2 * np.pi * 1650 * np.arange(int(0.05 * SR)) / SR)
    s0 = 0.5
    while s0 < Y.S[Y.I_OWN][0]:
        place(fx, s0, tick(0.055 if int(round((s0 - 0.5) * 2)) % 2 == 0 else 0.035), 1.0); s0 += 0.5
    for k in range(4):                                  # nine calendars turning in one breath
        place(fx, Y.FLIP_ALL - 0.02 + 0.035 * k, R.page_turn(0.62, 20 + k), 0.085)
    for u, _, _ in Y.TURNS:                             # each season's first day
        t0 = Y.turn_time(u)
        place(fx, t0 - 0.08, R.page_turn(0.5, int(100 * u)), 0.075)
        place(fx, t0 + 0.22, R.glass(hz(sa, {0.12: 'S', 0.44: 'R', 0.57: 'M', 0.80: 'P', 0.93: 'D'}[u], 2), 3.0), 0.045)
    place(fx, Y.S[Y.I_MOON][0] + 0.8, R.sweep(sa, R.RAGAS['durga']['scale'].split(), True, gap=0.06), 0.075)   # the Moon's thread runs down
    for k, t0 in enumerate(Y.OPEN_T):                   # three months open
        place(fx, t0 - 0.05, R.page_turn(0.5, 60 + k), 0.085)
        place(fx, t0 + 0.2, R.glass(hz(sa, ('S', 'M', 'P')[k], 2), 2.6), 0.05)
    place(fx, Y.S[Y.I_END][0] + 0.1, R.glass(hz(sa, "S'", 2), 3.5), 0.06)
    return stereo(padv + room(fx, 0.2), lead)


RECIPES = {
    'tat-tvam-asi': (49.0, tat_tvam_asi, 'Yaman in D: bamboo flute, harmonium drone, swarmandal sweeps, a stream, the drop'),
    'who-says-i': (82.8, who_says_i, 'Kafi in E: sitar with buzz, soft tabla (quiet in the practice scene), the stamp thuds'),
    'are-you-your-thoughts': (45.4, are_you_your_thoughts, 'Malkauns in C#: low veena, deep drone, crickets, damaru'),
    'are-you-your-body': (45.4, are_you_your_body, 'Bhairav in D: bowed sarangi-like line, a drone that breathes, damaru'),
    'purnam-adah': (49.0, purnam_adah, 'Hamsadhwani in F: santoor, glass notes as each circle is born'),
    'kena': (49.0, kena, 'Marwa in B: low flute with long silences, rain that thins as the thoughts fade'),
    'asato-ma': (49.0, asato_ma, 'Desh in G: low bowed line, a wind in the maze that drops away, a sweep into the light'),
    'year-begins': (43.0, year_begins, 'Durga in A: thumb piano, a clock tick that stops, page turns, glass for each season'),
    'pratah-smaranam': (49.0, pratah_smaranam, 'Bilawal in D#: santoor, quiet at night and fuller at sunrise, morning birds'),
}


def loudness(path):
    out = subprocess.run(['ffmpeg', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = [l for l in out.splitlines() if l.strip().startswith('I:')]
    return float(I[-1].split()[1])


def rescore(ID):
    total, fn, desc = RECIPES[ID]
    work = f'/tmp/reel/{ID}'
    os.makedirs(work, exist_ok=True)
    L, Rt = fn(total)
    L, Rt = R.master(L), R.master(Rt)
    wav = f'{work}/score.wav'
    R.write(wav, L, Rt)
    out = os.path.join(REPO, 'posts', ID)
    res = {}
    for suffix, br in (('-1', '192k'), ('-x', '128k')):
        src = f'{out}/{ID}{suffix}.mp4'
        tmp = f'{work}/re{suffix}.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-c:a', 'aac', '-b:a', br, '-shortest', '-movflags', '+faststart', tmp], check=True)
        gain = -18.0 - loudness(tmp)
        tmp2 = f'{work}/re2{suffix}.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-map', '0:v', '-map', '0:a', '-c:v', 'copy',
                        '-af', f'volume={gain:.2f}dB,alimiter=limit=0.9:level=disabled', '-c:a', 'aac', '-b:a', br, '-movflags', '+faststart', tmp2], check=True)
        os.replace(tmp2, src)
        res[suffix] = round(loudness(src), 1)
    print(ID, desc, res)


if __name__ == '__main__':
    ids = list(RECIPES) if sys.argv[1] == 'all' else sys.argv[1:]
    for i in ids:
        rescore(i)
