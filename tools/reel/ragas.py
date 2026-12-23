"""A different soundtrack for every reel. Sumant, 20 Dec 2026: "every video have the same background music...
Make sure the background music is different."

Until 20 Dec every reel sat on the same tanpura drone (tanpura.py, Sa on C#). This file makes each reel its own piece:
its own raga, its own key, its own lead instrument and its own texture, all synthesised here, so nothing is licensed.

  instruments: a plucked string (sitar or veena, Karplus-Strong, with jawari buzz), a bamboo flute (glides, breath,
               vibrato), a bowed string (sarangi-like), a hammered string (beyond_self.hammered), a harmonium drone pad,
               a soft tabla, a thumb piano, a page turn, a swarmandal sweep, glass bells, bowed glass, a dry wooden mallet.
  textures:    a stream, rain, a night of crickets, a breathing swell, a low wind, morning birds.
  ragas:       Yaman, Kafi, Malkauns, Bhairav, Hamsadhwani, Marwa, Bhupali, Desh, Bhimpalasi, Durga, Bilawal.

RECIPES names the recipe used by each reel. A new reel gets a new recipe: change the raga, the key or the lead.
"""
import math, wave
import numpy as np

SR = 48000
SEMI = {'S': 0, 'r': 1, 'R': 2, 'g': 3, 'G': 4, 'M': 5, 'm': 6, 'P': 7, 'd': 8, 'D': 9, 'n': 10, 'N': 11}
RAGAS = {
    'yaman':       dict(scale='S R G m P D N', pakad="N, R G R S | N, D, N, R S | G m D N S'"),
    'kafi':        dict(scale='S R g M P D n', pakad="S R g M P | M g R S | n, S R g R S"),
    'malkauns':    dict(scale='S g M d n', pakad="M g M d n d M | g M g S | n, d, n, S"),
    'bhairav':     dict(scale='S r G M P d N', pakad="S r G M P d P | M G r S | d, N, S r S"),
    'hamsadhwani': dict(scale='S R G P N', pakad="S R G P N S' | N P G R S | P, N, S R G R S"),
    'marwa':       dict(scale='S r G m D N', pakad="N, r G m D | m G r S | D, N, r S"),
    'bhupali':     dict(scale='S R G P D', pakad="S R G P D S' | D P G R S | D, S R G R S"),
    'desh':        dict(scale='S R M P N', pakad="R M P N S' | n D P M G R | R G R n, S"),
    'bhimpalasi':  dict(scale='S g M P n', pakad="n, S M g M P | M g R S | n, S g M"),
    'durga':       dict(scale='S R M P D', pakad="S R M P D S' | D M P D M R | S R M R S"),
    'bilawal':     dict(scale='S R G M P D N', pakad="G R G P D N S' | N D P M G M R S | G P D P M G R S"),   # a morning raga
}
KEYS = {'A2': 110.0, 'B2': 123.47, 'C3': 130.81, 'C#3': 138.59, 'D3': 146.83, 'D#3': 155.56, 'E3': 164.81, 'F3': 174.61, 'F#3': 185.00, 'G3': 196.00}


def hz(sa, tok, octave=1):
    """a note token like R, g, S', N, (with ' one octave up and , one octave down) as a frequency, octave above sa"""
    up = tok.count("'"); down = tok.count(',')
    base = tok.strip("',")
    return sa * 2 ** ((SEMI[base] + 12 * (octave + up - down)) / 12)


def norm(x, peak=1.0):
    m = np.max(np.abs(x)) + 1e-12
    return peak * x / m


def lowpass(x, cutoff):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))


def bandpass(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= (1 / (1 + (lo / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / hi) ** 4))
    return np.fft.irfft(X, len(x))


def room(x, mix=0.22, secs=2.2, seed=5):
    rs = np.random.default_rng(seed)
    n = int(SR * secs)
    ir = rs.standard_normal(n) * np.exp(-np.arange(n) / (SR * secs / 6.5))
    ir = np.convolve(ir, np.ones(8) / 8, 'same'); ir /= np.sqrt(np.sum(ir ** 2))
    L = len(x) + n; N = 1 << (L - 1).bit_length()
    wet = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:len(x)]
    return x + mix * wet


def place(buf, t0, sig, gain=1.0):
    i0 = int(t0 * SR)
    if i0 >= len(buf) or i0 + len(sig) <= 0:
        return
    i1 = min(len(buf), i0 + len(sig))
    buf[max(i0, 0):i1] += gain * sig[max(0, -i0): i1 - i0]


# ---------------- instruments ----------------
def pluck(f0, dur=3.0, t60=2.6, bright=0.55, jawari=0.0, seed=0):
    """Karplus-Strong string, worked in blocks, retuned to the exact pitch; jawari adds a sitar's buzz"""
    rs = np.random.default_rng(seed)
    N = max(2, int(SR / f0)); real = SR / N              # the whole-sample delay gives a pitch a little above f0
    total = int(dur * SR) + 2
    y = np.zeros(total + N + 1)
    burst = rs.uniform(-1, 1, N)
    k = max(1, int(1 + (1 - bright) * 6))
    y[1:N + 1] = np.convolve(burst, np.ones(k) / k, 'same')
    g = 10 ** (-3 / (t60 * real))
    s = N + 1
    while s < total + N + 1:
        e = min(s + N, total + N + 1)
        y[s:e] = g * 0.5 * (y[s - N:e - N] + y[s - N - 1:e - N - 1])
        s = e
    out = y[1:total + 1]
    n_out = int(dur * SR)
    out = np.interp(np.arange(n_out) * (f0 / real), np.arange(len(out)), out)   # read it a little slower: exactly f0
    if jawari:
        out = out + jawari * np.tanh(4 * out) * np.abs(out)
    out *= np.minimum(1, np.arange(n_out) / (0.002 * SR))
    return norm(out)


def flute(events, total, sa, octave=1, breath=0.07, vib=0.007, glide=0.12):
    """one bamboo-flute line: events are (t0, dur, token); glides between notes, vibrato that grows, breath noise"""
    n = int(total * SR)
    f = np.full(n, hz(sa, 'S', octave)); amp = np.zeros(n)
    prev = None
    for t0, d, tok in events:
        i0, i1 = int(t0 * SR), min(n, int((t0 + d) * SR))
        if i0 >= n:
            continue
        ft = hz(sa, tok, octave)
        seg = np.arange(i1 - i0) / SR
        fs = np.full(i1 - i0, ft)
        if prev is not None:
            gl = np.clip(seg / glide, 0, 1)
            fs = prev * (ft / prev) ** (0.5 - 0.5 * np.cos(np.pi * gl))
        vb = 1 + vib * np.sin(2 * np.pi * 5.1 * seg) * np.clip((seg - 0.35) / 0.5, 0, 1)
        f[i0:i1] = fs * vb
        env = np.minimum(1, seg / 0.09) * np.minimum(1, (d - seg) / 0.28 + 0.15)
        amp[i0:i1] = np.maximum(amp[i0:i1], np.clip(env, 0, 1))
        prev = ft
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = amp * (np.sin(ph) + 0.22 * np.sin(2 * ph) + 0.06 * np.sin(3 * ph))
    nz = bandpass(np.random.default_rng(9).standard_normal(n), 900, 5200)
    y += breath * amp * norm(nz)
    return y


def bowed(events, total, sa, octave=1, vib=0.011):
    """a bowed string, sarangi-like: a bright spectrum shaped by two body resonances, slow bow attack, wide vibrato"""
    n = int(total * SR)
    f = np.full(n, hz(sa, 'S', octave)); amp = np.zeros(n)
    prev = None
    for t0, d, tok in events:
        i0, i1 = int(t0 * SR), min(n, int((t0 + d) * SR))
        if i0 >= n:
            continue
        ft = hz(sa, tok, octave); seg = np.arange(i1 - i0) / SR
        fs = np.full(i1 - i0, ft) if prev is None else prev * (ft / prev) ** np.clip(seg / 0.18, 0, 1)
        f[i0:i1] = fs * (1 + vib * np.sin(2 * np.pi * 5.6 * seg) * np.clip((seg - 0.2) / 0.4, 0, 1))
        env = np.minimum(1, seg / 0.22) * np.clip((d - seg) / 0.35 + 0.1, 0, 1)
        amp[i0:i1] = np.maximum(amp[i0:i1], env)
        prev = ft
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.zeros(n)
    for h in range(1, 14):
        fh = h * f
        form = 0.4 + np.exp(-((fh - 900) / 380) ** 2) + 0.7 * np.exp(-((fh - 2400) / 600) ** 2)
        y += (1 / h) * form * np.sin(h * ph)
    return amp * y / 3


def pad(sa, total, toks=('S', 'P', "S'"), octave=0, breathe=0.12, harm=10, seed=1):
    """a harmonium drone: reedy tones on the given notes, two voices a hair apart, a slow bellows swell"""
    rs = np.random.default_rng(seed)
    n = int(total * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for tok in toks:
        f0 = hz(sa, tok, octave)
        for det in (0.9985, 1.0015):
            ph = rs.uniform(0, 6.28)
            for h in range(1, harm + 1):
                y += (1 / h ** 1.15) * np.sin(2 * np.pi * h * f0 * det * t + ph * h)
    swell = 1 - breathe + breathe * np.sin(2 * np.pi * t / 8.0)
    return norm(lowpass(y, 2200) * swell)


def tabla(total, bpm, t_on, t_off, sa, pattern=('dha', 'ge', 'na', 'ti', 'na', 'ka', 'dhi', 'na'), seed=4):
    """a soft tabla: the bayan's low bend and the dayan's tuned ring, a keherwa-like cycle"""
    rs = np.random.default_rng(seed)
    n = int(total * SR); y = np.zeros(n)
    beat = 60 / bpm / 2
    def dayan(gain):
        tt = np.arange(int(0.7 * SR)) / SR
        f = hz(sa, 'S', 2)
        s = sum(a * np.exp(-tt / dk) * np.sin(2 * np.pi * f * r * tt) for r, a, dk in ((1, 1, .32), (2.01, .5, .2), (3.0, .3, .12), (4.12, .15, .08)))
        return gain * s
    def bayan(gain):
        tt = np.arange(int(0.6 * SR)) / SR
        f = 95 * np.exp(-tt / 0.15) + 62
        return gain * np.exp(-tt / 0.28) * np.sin(2 * np.pi * np.cumsum(f) / SR)
    def tick(gain):
        k = int(0.04 * SR)
        return gain * rs.standard_normal(k) * np.exp(-np.arange(k) / (0.006 * SR))
    tt = t_on; i = 0
    while tt < t_off:
        b = pattern[i % len(pattern)]
        if b in ('dha', 'dhi'):
            place(y, tt, bayan(0.8)); place(y, tt, dayan(0.55))
        elif b == 'ge':
            place(y, tt, bayan(0.65))
        elif b == 'na':
            place(y, tt, dayan(0.6))
        else:
            place(y, tt, tick(0.25))
        tt += beat; i += 1
    return y


def sweep(sa, scale_toks, up=True, gap=0.035, seed=3):
    """a swarmandal sweep: the raga's notes over two octaves, plucked one after another"""
    toks = list(scale_toks) + [t + "'" for t in scale_toks] + ["S''"]
    if not up:
        toks = toks[::-1]
    out = np.zeros(int((len(toks) * gap + 3.5) * SR))
    for k, tok in enumerate(toks):
        place(out, k * gap, pluck(hz(sa, tok, 2), 3.2, 3.0, 0.85, 0.0, seed + k), 0.5)
    return out


def glass(f0, dur=3.0):
    tt = np.arange(int(dur * SR)) / SR
    return sum(a * np.exp(-tt / dk) * np.sin(2 * np.pi * f0 * r * tt) for r, a, dk in ((1, 1, 1.2), (2.76, .35, .6), (5.4, .15, .3)))


def bowed_glass(events, total, sa, octave=1, vib=0.0035):
    """a wet finger on the rim of a glass: almost pure tones that swell in slowly, ring on, and shimmer a little"""
    n = int(total * SR); y = np.zeros(n)
    for t0, d, tok in events:
        f0 = hz(sa, tok, octave); k = int((d + 2.4) * SR)
        tt = np.arange(k) / SR
        env = np.minimum(1, tt / 0.42) ** 1.4 * np.where(tt < d, 1.0, np.exp(-(tt - d) / 0.75))
        wob = 1 + vib * np.sin(2 * np.pi * 4.3 * tt) * np.clip((tt - 0.5) / 0.8, 0, 1)
        ph = 2 * np.pi * np.cumsum(f0 * wob) / SR
        note = np.sin(ph) + 0.20 * np.sin(2.003 * ph) + 0.09 * np.sin(2.997 * ph) + 0.05 * np.sin(4.01 * ph)
        note *= env * (1 + 0.07 * np.sin(2 * np.pi * 5.6 * tt))
        place(y, t0, note * np.minimum(1, (k - np.arange(k)) / (0.1 * SR)))
    return y


def mallet(f0, dur=0.5):
    """a short dry wooden key: the machine's note"""
    tt = np.arange(int(dur * SR)) / SR
    y = np.exp(-tt / 0.085) * np.sin(2 * np.pi * f0 * tt) + 0.35 * np.exp(-tt / 0.03) * np.sin(2 * np.pi * 3.93 * f0 * tt)
    return y * np.minimum(1, tt / 0.0015)


def kalimba(f0, dur=2.4):
    """a thumb piano: a round wooden tone with a short metal tick at the start"""
    tt = np.arange(int(dur * SR)) / SR
    y = np.exp(-tt / 0.75) * np.sin(2 * np.pi * f0 * tt) + 0.30 * np.exp(-tt / 0.28) * np.sin(2 * np.pi * 2.0 * f0 * tt)
    y += 0.16 * np.exp(-tt / 0.055) * np.sin(2 * np.pi * 5.9 * f0 * tt)
    return y * np.minimum(1, tt / 0.003)


def page_turn(dur=0.55, seed=12, soft=1.0):
    """a paper page lifting and falling: a band of noise that rises, then a small pat as it lands"""
    rs = np.random.default_rng(seed)
    n = int(dur * SR); tt = np.arange(n) / SR
    air = bandpass(rs.standard_normal(n), 900, 6200) * np.sin(np.pi * np.clip(tt / (dur * 0.8), 0, 1)) ** 2
    pat = lowpass(rs.standard_normal(n), 1400) * np.exp(-np.clip(tt - dur * 0.74, 0, None) / 0.018) * (tt > dur * 0.74)
    return norm(0.55 * soft * norm(air) + 0.9 * norm(pat))


# ---------------- textures ----------------
def stream(total, seed=6):
    rs = np.random.default_rng(seed)
    n = int(total * SR)
    y = lowpass(np.cumsum(rs.standard_normal(n)) * 0.02, 900)
    y = y - lowpass(y, 60)
    for _ in range(int(total * 1.6)):
        t0 = rs.uniform(0, total)
        k = int(0.06 * SR); tt = np.arange(k) / SR
        f = rs.uniform(500, 1100) * (1 + 2.5 * tt)
        place(y, t0, 0.08 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.018))
    return norm(y)


def rain(total, seed=7):
    rs = np.random.default_rng(seed)
    n = int(total * SR)
    y = bandpass(rs.standard_normal(n), 1500, 9000) * 0.3
    for _ in range(int(total * 9)):
        k = int(0.01 * SR)
        place(y, rs.uniform(0, total), rs.standard_normal(k) * np.exp(-np.arange(k) / (0.002 * SR)) * rs.uniform(0.3, 1.0))
    return norm(y)


def wind(total, seed=9, period=7.0):
    """a low wind: dark noise that rises and falls slowly"""
    rs = np.random.default_rng(seed)
    n = int(total * SR)
    y = lowpass(rs.standard_normal(n), 520)
    y = y - lowpass(y, 70)
    t = np.arange(n) / SR
    swell = 0.55 + 0.45 * np.sin(2 * np.pi * t / period + rs.uniform(0, 6.28)) * np.sin(2 * np.pi * t / (period * 2.3))
    return norm(y * swell)


def birds(total, start=0.0, seed=10, per_sec=0.9):
    """morning birds: short rising and falling whistles, a few at a time, from start on"""
    rs = np.random.default_rng(seed)
    n = int(total * SR); y = np.zeros(n)
    t0 = start + rs.uniform(0.2, 0.8)
    while t0 < total - 0.5:
        f0 = rs.uniform(2600, 4200)
        for j in range(rs.integers(2, 5)):                  # one bird's little phrase
            k = int(rs.uniform(0.06, 0.14) * SR); tt = np.arange(k) / SR
            bend = rs.uniform(-0.35, 0.45)
            f = f0 * (1 + bend * tt / tt[-1]) * (1 + 0.04 * np.sin(2 * np.pi * rs.uniform(18, 30) * tt))
            env = np.clip(np.sin(np.pi * tt / tt[-1]), 0, None) ** 1.5
            place(y, t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * env * rs.uniform(0.4, 1.0))
            t0 += tt[-1] + rs.uniform(0.04, 0.12)
        t0 += rs.exponential(1.0 / per_sec)
    return norm(y)


def crickets(total, seed=8):
    rs = np.random.default_rng(seed)
    n = int(total * SR); y = np.zeros(n)
    for voice in range(3):
        f = rs.uniform(4200, 5200); period = rs.uniform(0.6, 0.95); t0 = rs.uniform(0, period)
        while t0 < total:
            k = int(0.12 * SR); tt = np.arange(k) / SR
            chirp = np.sin(2 * np.pi * f * tt) * (0.5 + 0.5 * np.sin(2 * np.pi * 32 * tt)) * np.sin(np.pi * tt / 0.12)
            place(y, t0, chirp * rs.uniform(0.4, 1.0))
            t0 += period * rs.uniform(0.9, 1.1)
    return norm(y)


# ---------------- a raga's phrases ----------------
def phrases(raga, start, end, beat, seed, gap=(1.6, 3.2), hold=(2.0, 3.0)):
    """the raga's own phrase (pakad) in pieces, turned into timed notes, with rests between, until end"""
    rs = np.random.default_rng(seed)
    parts = [p.split() for p in RAGAS[raga]['pakad'].split('|')]
    ev = []; t = start; k = 0
    cells = (1.0, 1.0, 0.5, 0.5, 1.5, 2.0)
    while t < end - 1.0:
        part = parts[k % len(parts)]; k += 1
        for j, tok in enumerate(part):
            d = (rs.uniform(*hold) if j == len(part) - 1 else rs.choice(cells)) * beat
            if t + d > end:
                break
            ev.append((t, d, tok)); t += d
        t += rs.uniform(*gap) * beat
    return ev


def master(mix, fade=0.9):
    mix = np.clip(mix, -1.2, 1.2)
    n = int(fade * SR)
    mix[-n:] *= np.linspace(1, 0, n)[:, None] if mix.ndim == 2 else np.linspace(1, 0, n)
    return mix


def write(path, L, R):
    x = np.stack([L, R], axis=1)
    x = 0.89 * x / (np.max(np.abs(x)) + 1e-9)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
