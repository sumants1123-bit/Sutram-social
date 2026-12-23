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


def human_astrologer(total):
    """Bhimpalasi in C, for the long version. A clockwork of dry wooden keys while the machine measures; one thumb-piano note
    for each meaning; the same little tune twice for the two babies; a lullaby for the mother's call. When the sky opens the
    clock stops and a bowed glass sings over a deep drone: the bloom, the water that is stirred and calms, two glasses
    answering each other, and the last line."""
    import human_astrologer as H
    sa = R.KEYS['C3']
    n = int(total * SR); t = np.arange(n) / SR
    g = lambda a, b: np.clip((t - a) / (b - a), 0, 1)
    win = lambda a, b, fi=0.8, fo=0.8: g(a, a + fi) * (1 - g(b - fo, b))
    low = R.pad(sa, total, ('S', 'P'), octave=-1, breathe=0.10, seed=3)
    air = R.pad(sa, total, ('S', "M", "S'"), octave=0, breathe=0.16, harm=6, seed=5)
    openn = (0.42 + 0.58 * g(H.T6, H.T6 + 2.6)) * (1 - 0.5 * g(H.T11 + 0.4, H.T11 + 2.4))
    bed = 0.17 * low * openn + 0.080 * air * (0.35 * win(H.T5 + 3.0, H.T6 + 1.0) + g(H.T6 + 0.6, H.T6 + 3.0) * (1 - 0.6 * g(H.T11, H.T11 + 2)))
    fx = np.zeros(n); left = np.zeros(n); right = np.zeros(n)
    # the clockwork: eight keys, exactly in time, thinning out once the meanings come
    cell = ["S'", 'P', 'M', 'P', 'n', 'P', 'M', 'g']; beat = 0.22; k = 0; s0 = 0.1
    while s0 < H.T3 + 3.0:
        lift = (0.62 + 0.38 * min(1, max(0, (s0 - H.T2) / 1.2))) * (1 - 0.75 * min(1, max(0, (s0 - H.T3) / 2.6)))
        place(fx, s0, R.mallet(hz(sa, cell[k % 8], 2)), (0.24 if k % 4 == 0 else 0.155) * lift); s0 += beat; k += 1
    tick = np.exp(-np.arange(int(0.04 * SR)) / (0.004 * SR)) * np.sin(2 * np.pi * 2100 * np.arange(int(0.04 * SR)) / SR)
    s0 = H.T2 + 1.5
    while s0 < H.T2 + 5.5:                                # the hand passing over the wheel
        place(fx, s0, tick, 0.085); s0 += 0.11
    # one warm note for each meaning, then a question left open
    for j, tok in enumerate(['S', 'g', 'M', 'P', 'n', "S'"]):
        place(fx, H.T3 + 4.6 + 0.62 * j, R.kalimba(hz(sa, tok, 2)), 0.20)
    for j, tok in enumerate(['n', "R'"]):
        place(fx, H.T3 + 9.4 + 0.75 * j, R.glass(hz(sa, tok, 2), 3.4), 0.085)
    # two babies: the same small tune on each side, then together, then two different lives
    tune = [(0.0, 'S'), (0.42, 'g'), (0.84, 'M'), (1.26, 'P')]
    for q, s_ in tune:
        place(left, H.T4 + 0.6 + q, R.kalimba(hz(sa, s_, 2)), 0.17); place(right, H.T4 + 2.4 + q, R.kalimba(hz(sa, s_, 2)), 0.17)
        for side in (left, right):
            place(side, H.T4 + 4.5 + q, R.kalimba(hz(sa, s_, 2)), 0.125)
    for q, (up, dn) in enumerate(zip(['M', 'P', 'n', "S'", "g'"], ["S'", 'n', 'P', 'g', 'S'])):
        place(left, H.T4 + 7.6 + 0.46 * q, R.kalimba(hz(sa, up, 2)), 0.145); place(right, H.T4 + 7.83 + 0.46 * q, R.kalimba(hz(sa, dn, 1)), 0.17)
    for q, s_ in tune:                                    # the machine says one thing twice
        for off in (0.0, 1.8):
            place(fx, H.T4 + 11.0 + off + 0.5 * q, R.mallet(hz(sa, s_, 2)), 0.20)
    # the call: a slow lullaby, and her answer
    lull = [(0.4, 'P', 1.6), (2.0, 'M', 1.0), (3.4, 'g', 1.3), (4.7, 'M', 1.0), (5.7, 'P', 1.3)]
    for q, s_, d in lull:
        place(fx, H.T5 + q, R.pluck(hz(sa, s_, 1), 3.4, 2.6, 0.42), 0.30)
    place(left, H.T5 + 7.2, R.glass(hz(sa, 'P', 2), 2.4), 0.10); place(right, H.T5 + 9.7, R.glass(hz(sa, "g'", 2), 2.4), 0.075); place(right, H.T5 + 10.05, R.glass(hz(sa, "R'", 2), 3.0), 0.085)
    for q, s_ in ((11.4, 'S'), (11.9, 'M'), (12.4, 'P'), (12.9, "S'"), (13.7, 'n'), (14.3, "S'")):
        place(fx, H.T5 + q, R.pluck(hz(sa, s_, 1), 3.6, 2.8, 0.42), 0.30)
    place(fx, H.T6 - 0.1, R.sweep(sa, R.RAGAS['bhimpalasi']['scale'].split(), True, gap=0.085), 0.12)
    # the bowed glass
    ev = [(H.T5 + 11.6, 3.0, 'S'), (H.T6 + 1.0, 1.7, 'n'), (H.T6 + 2.6, 1.8, "S'"), (H.T6 + 4.2, 1.5, 'M'), (H.T6 + 5.6, 1.3, 'P'), (H.T6 + 6.8, 1.4, 'n'),
          (H.T6 + 8.2, 1.6, "S'"), (H.T6 + 9.8, 2.2, "R'"), (H.T7 + 0.4, 1.5, 'P'), (H.T7 + 1.8, 1.4, 'n'), (H.T7 + 3.1, 1.8, "S'"),
          (H.FLASH + 0.1, 3.4, "g'"), (H.FLASH + 3.2, 1.8, "R'"), (H.FLASH + 4.9, 2.0, "S'"),
          (H.T8 + 0.9, 2.0, 'n'), (H.T8 + 3.0, 1.7, 'P'), (H.T8 + 4.8, 1.6, 'M'), (H.T8 + 6.3, 2.6, 'P'),
          (H.T9 + 0.7, 1.7, 'g'), (H.T9 + 2.4, 2.0, 'M'), (H.T9 + 8.3, 1.8, 'P'), (H.T9 + 10.0, 2.0, "S'"), (H.T9 + 12.1, 1.5, 'n'), (H.T9 + 13.6, 1.4, 'P'), (H.T9 + 15.0, 1.8, 'M'),
          (H.T10 + 0.6, 1.5, 'M'), (H.T10 + 3.2, 1.5, 'P'), (H.T10 + 6.4, 2.4, "S'"), (H.T10 + 10.5, 1.4, 'n'), (H.T10 + 11.9, 2.2, "S'"), (H.T11 + 2.0, 4.4, "S'")]
    two = [(H.T9 + 4.4 + 0.42 * j, 0.36, s_) for j, s_ in enumerate(['g', 'M', 'g', 'R', 'g', 'M', 'P', 'M', 'g'])]      # stirred water
    two += [(H.T10 + 1.9, 1.5, "S'"), (H.T10 + 4.5, 1.5, 'n'), (H.T10 + 7.4, 2.4, 'P'), (H.T10 + 8.8, 1.6, 'M'), (H.T10 + 12.2, 2.0, 'P'), (H.T11 + 2.2, 4.2, 'P')]
    one_ = room(R.bowed_glass(ev, total, sa, octave=1), 0.42, 3.2); two_ = room(R.bowed_glass(two, total, sa, octave=1, vib=0.005), 0.42, 3.2, 9)
    pk = np.max(np.abs(one_)) + 1e-9
    # every light arriving at once, and the answer
    m0 = int((H.T7 + 1.0) * SR); m1 = int(H.FLASH * SR)
    rise = np.zeros(n); u = np.linspace(0, 1, m1 - m0)
    nz = R.bandpass(np.random.default_rng(21).standard_normal(m1 - m0), 1800, 7500)
    rise[m0:m1] = 0.055 * nz / (np.max(np.abs(nz)) + 1e-9) * u ** 3
    q = np.arange(int(2.6 * SR)) / SR
    place(fx, H.FLASH, np.exp(-q / 0.75) * np.sin(2 * np.pi * np.cumsum(46 + 26 * np.exp(-q / 0.10)) / SR), 0.26)
    for j, tok in enumerate(['S', 'P', "S'", "g'", "P'"]):
        place(fx, H.FLASH + 0.05 * j, R.glass(hz(sa, tok, 2), 4.0), 0.055)
    # the small machine, far away in the sky
    for j in range(26):
        place(fx, H.T8 + 1.2 + beat * j, R.mallet(hz(sa, cell[j % 8], 2)), 0.085 * (1 - j / 26) ** 1.3)
    # water: a little, then stirred, then calm
    calm = win(H.T9 - 0.3, H.T9 + 10.0, 0.9, 2.4) * (0.45 + 0.55 * win(H.T9 + 4.1, H.T9 + 8.6, 0.9, 1.4))
    wide = 0.085 * R.stream(total, 14) * calm + rise
    for t0, tok in ((H.T9 + 1.6, "P"), (H.T9 + 8.6, "S'"), (H.T9 + 10.8, 'S')):
        place(fx, t0, R.glass(hz(sa, tok, 3), 1.8), 0.024)
    for j, tok in enumerate(['S', 'g', 'M', 'P', 'n']):   # the meanings again, and the one that stays
        place(fx, H.T10 + 4.4 + 0.13 * j, R.kalimba(hz(sa, tok, 2)), 0.09)
    place(fx, H.T10 + 6.4, R.kalimba(hz(sa, "S'", 2)), 0.20)
    # the last line: four keys of the machine, then the warm answer
    for j in range(4):
        place(fx, H.T11 + 0.9 + beat * j, R.mallet(hz(sa, cell[j], 2)), 0.17)
    place(fx, H.T11 + 2.05, R.glass(hz(sa, 'S', 2), 4.0), 0.06); place(fx, H.T12 + 0.1, R.glass(hz(sa, "S'", 2), 3.4), 0.05)
    L = bed + room(fx + 0.85 * left + 0.35 * right, 0.18) + 0.20 * one_ / pk + 0.13 * two_ / pk + wide
    Rt = bed + room(fx + 0.35 * left + 0.85 * right, 0.18, 2.2, 7) + 0.16 * one_ / pk + 0.19 * two_ / pk + np.roll(wide, 900)
    return L, Rt


RECIPES = {
    'tat-tvam-asi': (49.0, tat_tvam_asi, 'Yaman in D: bamboo flute, harmonium drone, swarmandal sweeps, a stream, the drop'),
    'who-says-i': (82.8, who_says_i, 'Kafi in E: sitar with buzz, soft tabla (quiet in the practice scene), the stamp thuds'),
    'are-you-your-thoughts': (45.4, are_you_your_thoughts, 'Malkauns in C#: low veena, deep drone, crickets, damaru'),
    'are-you-your-body': (45.4, are_you_your_body, 'Bhairav in D: bowed sarangi-like line, a drone that breathes, damaru'),
    'purnam-adah': (49.0, purnam_adah, 'Hamsadhwani in F: santoor, glass notes as each circle is born'),
    'kena': (49.0, kena, 'Marwa in B: low flute with long silences, rain that thins as the thoughts fade'),
    'asato-ma': (49.0, asato_ma, 'Desh in G: low bowed line, a wind in the maze that drops away, a sweep into the light'),
    'year-begins': (43.0, year_begins, 'Durga in A: thumb piano, a clock tick that stops, page turns, glass for each season'),
    'human-astrologer': (129.0, human_astrologer, 'Bhimpalasi in C: dry wooden keys like a clockwork, thumb piano for the meanings and the babies, a plucked lullaby for the call, then bowed glass over a deep drone'),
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
