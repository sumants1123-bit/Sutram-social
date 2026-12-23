"""Reel: Why AI can never replace a human astrologer.

Sumant, Wed 23 Dec 2026 10:32 AM: "make a video, beautiful video ... the title is why AI can never replace human
astrologer, and make it on the lines that a true astrologer works on intuition. Intuition comes from the connection of
the whole ... in the moment of intuition, you can say that it's a calculation, an analysis done by the whole universe,
and then that's given ... It requires somebody highly spiritual, disciplined, content ... when a human is doing your
reading, is connected to you as part of the whole ... beautiful, minimal, simple, technical, non-technical, make a post
not too long."

  Picture: ivory paper, where everything is measured; one point in the chart opens into the night sky, with a person
           sitting under it; every star sends one thread; the machine is a small disc inside that sky; still water
           mirrors the stars; two people share the same sky; the night closes back into a circle on the paper.
  Sources: Yoga Sutra 3.33 (pratibhad va sarvam). Brihat Parashara Hora Shastra 27.39 (skilled in calculation, master
           of the senses). Graha positions: Swiss Ephemeris, sidereal (Lahiri), 25 Dec 2026, 6:30 PM Toronto.
  Sound:   tools/reel/rescore.py, recipe 'human-astrologer' (Bhimpalasi in C, a clockwork that stops, bowed glass).
"""
import math, os, subprocess, sys
import numpy as np
import cv2
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import beyond_self as B
from beyond_self import (W, H, FPS, paint, col, clamp, ease, ramp, font, fit, text, spaced, deva, draw_deva,
                         INK, INK_SOFT, INK_DIM, GOLD, GOLD_LT, GOLD_DK, IVORY, TERRA)

ID = 'human-astrologer'
WORK = f'/tmp/reel/{ID}'
os.makedirs(WORK, exist_ok=True)
CX = 540
LIN = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)

# ---------------- the clock ----------------
T1, T2, T3, T4, T5, T6, T7, T8, T9, T10 = 0.0, 3.9, 8.6, 12.4, 16.7, 23.7, 27.8, 34.2, 40.2, 45.3
FLASH = 20.35
TOTAL = T10 + 2.9

NIGHT_TXT, NIGHT_GOLD, NIGHT_SOFT = '#F7F0E1', '#E8CE92', '#C9C3D6'
SIL, SIL_2 = '#080C1E', '#0D1230'


def mix(a, b, u):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(round(x + (y - x) * u) for x, y in zip(a, b))


def io(t, a, b, fi=0.6, fo=0.5):
    """0 to 1 and back: in over fi from a, out over fo before b"""
    return ramp(t, a, a + fi) * (1 - ramp(t, b - fo, b))


# ---------------- people ----------------
def mirror(p):
    m = skia.Matrix(); m.setScale(-1, 1)
    q = skia.Path(); p.transform(m, q)
    return q


def union(*ps):
    out = ps[0]
    for p in ps[1:]:
        out = skia.Op(out, p, skia.kUnion_PathOp)
    return out


def limb(pts, widths):
    """a tapering limb through pts, as a union of capsules"""
    out = None
    for (p, q), (w0, w1) in zip(zip(pts, pts[1:]), zip(widths, widths[1:])):
        dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
        k = skia.Path()
        k.moveTo(p[0] + nx * w0, p[1] + ny * w0); k.lineTo(q[0] + nx * w1, q[1] + ny * w1)
        k.lineTo(q[0] - nx * w1, q[1] - ny * w1); k.lineTo(p[0] - nx * w0, p[1] - ny * w0); k.close()
        for c_, w_ in ((p, w0), (q, w1)):
            o = skia.Path(); o.addCircle(c_[0], c_[1], w_); k = skia.Op(k, o, skia.kUnion_PathOp)
        out = k if out is None else skia.Op(out, k, skia.kUnion_PathOp)
    return out


def _front():
    """a person sitting cross-legged, facing us; ground at y = 0, about 330 tall"""
    head = skia.Path()
    head.moveTo(0, -331)
    head.cubicTo(20, -331, 31, -314, 30, -293)
    head.cubicTo(29, -271, 16, -249, 0, -249)
    head.cubicTo(-16, -249, -29, -271, -30, -293)
    head.cubicTo(-31, -314, -20, -331, 0, -331)
    head.close()
    ears = skia.Path(); ears.addOval(skia.Rect.MakeLTRB(-35, -299, -25, -278)); ears.addOval(skia.Rect.MakeLTRB(25, -299, 35, -278))
    knot = skia.Path(); knot.addOval(skia.Rect.MakeLTRB(-15, -347, 15, -323))
    half = [((-12, -262), None),
            ((-12, -244), None),
            ((-15, -229, -38, -224, -57, -217), 'c'),
            ((-76, -210, -88, -197, -93, -176), 'c'),
            ((-100, -148, -110, -124, -119, -102), 'c'),
            ((-127, -84, -133, -70, -138, -52), 'c'),
            ((-160, -45, -174, -36, -176, -22), 'c'),
            ((-178, -7, -160, 0, -132, 0), 'c')]
    out = skia.Path(); out.moveTo(0, -262)
    for q, k in half:
        out.cubicTo(*q) if k else out.lineTo(*q)
    out.lineTo(0, 0); out.close()
    hole = skia.Path()                                  # the space between the arm and the body
    hole.moveTo(-68, -160)
    hole.cubicTo(-60, -128, -54, -98, -58, -60)
    hole.cubicTo(-80, -60, -100, -57, -118, -52)
    hole.cubicTo(-113, -70, -103, -90, -95, -106)
    hole.cubicTo(-84, -127, -75, -142, -68, -160)
    hole.close()
    body = union(knot, head, ears, out, mirror(out))
    body = skia.Op(skia.Op(body, hole, skia.kDifference_PathOp), mirror(hole), skia.kDifference_PathOp)
    fold = skia.Path()                                  # the crossed shins and the edge of a shawl, as quiet lines
    fold.moveTo(-132, -12); fold.cubicTo(-72, -3, -8, -13, 48, -37)
    fold.moveTo(132, -12); fold.cubicTo(88, -5, 48, -7, 16, -17)
    fold.moveTo(-46, -219); fold.cubicTo(-20, -176, 16, -140, 55, -112)
    return body, fold


def _side(bun):
    """a person sitting cross-legged seen from the side, facing right"""
    p = skia.Path()
    p.moveTo(8, -326)
    p.cubicTo(30, -328, 45, -312, 46, -295)
    p.cubicTo(47, -289, 55, -281, 53, -277)
    p.cubicTo(51, -274, 46, -274, 46, -271)
    p.cubicTo(49, -267, 48, -263, 45, -261)
    p.cubicTo(46, -254, 42, -248, 33, -247)
    p.cubicTo(26, -246, 21, -246, 20, -240)
    p.cubicTo(19, -231, 22, -224, 30, -216)
    p.cubicTo(44, -201, 48, -176, 43, -150)
    p.cubicTo(39, -128, 34, -108, 40, -80)
    p.cubicTo(74, -82, 120, -70, 146, -46)
    p.cubicTo(162, -30, 158, -3, 136, 0)
    p.lineTo(-44, 0)
    p.cubicTo(-72, -2, -78, -30, -68, -58)
    p.cubicTo(-58, -92, -62, -132, -53, -168)
    p.cubicTo(-47, -196, -30, -214, -11, -227)
    p.cubicTo(-5, -235, -8, -245, -13, -255)
    p.cubicTo(-25, -276, -23, -322, 8, -326)
    p.close()
    parts = [p, limb([(8, -112), (50, -99), (102, -78), (118, -70)], [14, 11, 8, 7])]
    if bun:
        b = skia.Path(); b.addOval(skia.Rect.MakeLTRB(-39, -325, -8, -293)); parts.append(b)
    lap = skia.Path(); lap.moveTo(20, -112); lap.lineTo(60, -96); lap.lineTo(112, -70); lap.lineTo(100, -50); lap.lineTo(20, -50); lap.close(); parts.append(lap)
    body = union(*parts)
    fold = skia.Path()
    fold.moveTo(-16, -198); fold.cubicTo(-24, -164, -20, -118, 2, -98)         # the arm resting on the knee
    fold.cubicTo(28, -84, 66, -76, 106, -62)
    fold.moveTo(-40, -14); fold.cubicTo(10, -6, 70, -14, 112, -30)
    return body, fold


FRONT, SIDE_A, SIDE_B = _front(), _side(True), _side(False)


def person(c, who, x, y, k, a=1.0, rim=0.9, flip=False, fill=(SIL_2, SIL), rimc=NIGHT_GOLD, dy=0.0):
    """a silhouette with a thin line of light around it"""
    if a <= 0.003:
        return
    body, fold = who
    c.save(); c.translate(x, y + dy); c.scale(-k if flip else k, k)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -330), skia.Point(0, 0)], [col(fill[0], a), col(fill[1], a)]))
    c.drawPath(body, p)
    st = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.2 / k, StrokeJoin=skia.Paint.kRound_Join)
    st.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -335), skia.Point(0, 10)], [col(rimc, rim * a), col(rimc, 0.45 * rim * a)]))
    c.drawPath(body, st)
    q = paint(rimc, 0.38 * rim * a, True, 1.7 / k); q.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawPath(fold, q)
    c.restore()


# ---------------- the night ----------------
def _gradient(stops):
    """a full-size vertical gradient with a breath of noise, so the dark never shows bands"""
    ys = np.linspace(0, 1, H)[:, None]
    pos = [s for s, _ in stops]; rgb = np.array([[int(h[i:i + 2], 16) for i in (1, 3, 5)] for _, h in stops], float)
    g = np.stack([np.interp(ys[:, 0], pos, rgb[:, k]) for k in range(3)], 1)[:, None, :]
    rs = np.random.default_rng(3)
    x = (np.arange(W) - 540) / 540
    vig = 1 - 0.13 * (x ** 2)[None, :, None]
    im = g * vig + rs.normal(0, 1.5, (H, W, 1))
    out = np.empty((H, W, 4), np.uint8); out[..., :3] = np.clip(im, 0, 255); out[..., 3] = 255
    return skia.Image.fromarray(out, colorType=skia.kRGBA_8888_ColorType)


DEEP = _gradient([(0, '#0A0F27'), (0.35, '#141A3E'), (0.62, '#232953'), (0.80, '#2C2F5C'), (1, '#1A1F45')])
LATE = _gradient([(0, '#0B1029'), (0.28, '#161C42'), (0.46, '#2B2F5E'), (0.555, '#4B4474'), (0.614, '#7A5F80'), (1, '#7A5F80')])
DAWN = _gradient([(0, '#111736'), (0.24, '#232A57'), (0.42, '#4B4A7E'), (0.53, '#8E6E8E'), (0.585, '#CF9A86'), (0.614, '#EDC39A'), (1, '#EDC39A')])

rng = np.random.default_rng(25)
N = 7600
_r = 2050 * np.sqrt(rng.random(N)); _th = rng.random(N) * 2 * np.pi
_mag = rng.random(N) ** 3.2                                   # most are faint
# a band of finer stars, the river across the sky
NB = 5200
_u = rng.uniform(-2050, 2050, NB); _v = rng.normal(0, 150, NB) + 60 * np.sin(_u / 420)
_ang = math.radians(-58)
_bx, _by = _u * math.cos(_ang) - _v * math.sin(_ang), _u * math.sin(_ang) + _v * math.cos(_ang)
SX = np.concatenate([_r * np.cos(_th), _bx]); SY = np.concatenate([_r * np.sin(_th), _by])
SM = np.concatenate([_mag, rng.random(NB) ** 5 * 0.55])
SP = rng.integers(0, 4, len(SX))                              # four twinkle groups
SC = np.digitize(SM, [0.03, 0.10, 0.22, 0.42, 0.68])          # six sizes
SIZE = [1.25, 1.6, 2.1, 2.8, 3.6, 4.6]; LUM = [0.30, 0.42, 0.58, 0.74, 0.88, 1.0]
BRIGHT = np.where(SM > 0.90)[0]


def _glow_sprite(hexc, R=64, power=2.4):
    y, x = np.mgrid[-R:R, -R:R] + 0.5
    d = np.clip(1 - np.hypot(x, y) / R, 0, 1) ** power
    im = np.zeros((2 * R, 2 * R, 4), np.uint8)
    im[..., :3] = [int(hexc[i:i + 2], 16) for i in (1, 3, 5)]; im[..., 3] = (255 * d).astype(np.uint8)
    return skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)


GLOW = _glow_sprite('#FFF3DC'); GLOW_G = _glow_sprite('#F2D79A', 128, 2.0); GLOW_S = _glow_sprite('#FFE7B8', 256, 3.4); GLOW_W = _glow_sprite('#EBA24C', 256, 2.6)


def glow(c, x, y, r, a, img=None):
    if a <= 0.003:
        return
    p = skia.Paint(AntiAlias=True); p.setAlphaf(clamp(a)); p.setBlendMode(skia.BlendMode.kScreen)
    c.drawImageRect(img or GLOW, skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), LIN, p)


def _river():
    """the soft light of the band, drawn once"""
    rs = np.random.default_rng(8)
    R = 1024
    y, x = np.mgrid[-R:R:4, -R:R:4].astype(float)
    a = math.radians(-58)
    u = x * math.cos(a) + y * math.sin(a); v = -x * math.sin(a) + y * math.cos(a) - 60 * np.sin(u / 420)
    n = np.zeros_like(x)
    for k, amp in ((9, 1.0), (18, 0.6), (40, 0.35)):
        g = rs.random((k, k)).astype(np.float32); n += amp * cv2.resize(g, (x.shape[1], x.shape[0]), interpolation=cv2.INTER_CUBIC)
    n = (n - n.min()) / (n.max() - n.min())
    d = np.exp(-(v / 170) ** 2) * (0.35 + 0.95 * n) - 0.55 * np.exp(-((v - 24) / 34) ** 2) * n
    im = np.zeros((*x.shape, 4), np.uint8); im[..., :3] = (196, 184, 214); im[..., 3] = np.clip(255 * 0.30 * d, 0, 255).astype(np.uint8)
    return skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)


RIVER = _river()
POLE = (540.0, 820.0)


def star_xy(idx, t, zoom=1.0, oy=0.0, pole=POLE):
    w = math.radians(0.55 * t + 14)
    cs, sn = math.cos(w), math.sin(w)
    return pole[0] + zoom * (SX[idx] * cs - SY[idx] * sn), pole[1] + oy + zoom * (SX[idx] * sn + SY[idx] * cs)


ALL = np.arange(len(SX))


def stars(c, t, a=1.0, zoom=1.0, oy=0.0, ymax=H + 10, wave=None, fade_y=None, river=1.0, few=1.0, pole=POLE):
    """the whole sky, turning slowly about one point; wave = (x, y, r) lights the stars a ring is passing"""
    if a <= 0.003:
        return
    if river > 0.003:
        p = skia.Paint(AntiAlias=True); p.setAlphaf(clamp(a * river)); p.setBlendMode(skia.BlendMode.kPlus)
        c.save(); c.translate(pole[0], pole[1] + oy); c.scale(zoom, zoom); c.rotate(0.55 * t + 14)
        c.drawImageRect(RIVER, skia.Rect.MakeLTRB(-2048, -2048, 2048, 2048), LIN, p)
        c.restore()
    x, y = star_xy(ALL, t, zoom, oy, pole)
    ok = (x > -6) & (x < W + 6) & (y > -6) & (y < ymax)
    if few < 1:
        ok &= (np.arange(len(SX)) % 100) < few * 100
    boost = np.zeros(len(SX))
    if wave:
        d = np.hypot(x - wave[0], y - wave[1])
        boost = np.exp(-((d - wave[2]) / 90.0) ** 2) * wave[3]
    for k in range(6):
        for ph in range(4):
            m = ok & (SC == k) & (SP == ph)
            if not m.any():
                continue
            tw = 1 + (0.22 if k > 1 else 0.10) * math.sin(1.7 * t + 1.9 * ph + 0.8 * k)
            p = skia.Paint(AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap, StrokeWidth=SIZE[k] * (0.72 + 0.28 * min(zoom, 1.3)))
            p.setColor4f(col('#FFF6E6' if ph != 2 else '#DCE4FF', clamp(LUM[k] * tw * a)))
            pts = [skia.Point(float(u), float(v)) for u, v in zip(x[m], y[m])]
            c.drawPoints(skia.Canvas.PointMode.kPoints_PointMode, pts, p)
    if wave:
        for i in np.where(ok & (boost > 0.25))[0][:900]:
            c.drawCircle(float(x[i]), float(y[i]), 1.2 + 2.2 * float(boost[i]), paint('#FFF3D6', clamp(float(boost[i]) * a)))
    for i in BRIGHT:
        if ok[i]:
            tw = 0.75 + 0.25 * math.sin(1.3 * t + i)
            glow(c, float(x[i]), float(y[i]), 26 * (0.7 + 0.3 * zoom), 0.55 * tw * a)


def scrim(c, a, y1=860, hexc='#0A0F27'):
    """a quiet darker veil behind the words"""
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, y1)], [col(hexc, 0.5 * a), col(hexc, 0.72 * a), col(hexc, 0.66 * a), col(hexc, 0.0)],
                                               [0.0, 0.32, 0.66, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, y1), p)


# ---------------- scene 1 and 2: the measured side ----------------
CC = (540.0, 1112.0); RR = 372.0
SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
SKY = {}       # filled from Swiss Ephemeris in _sky()


def _sky():
    import swisseph as swe
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    F = swe.FLG_MOSEPH | swe.FLG_SIDEREAL
    jd = swe.julday(2026, 12, 25, 23.5)
    for n, b in (('Sun', swe.SUN), ('Moon', swe.MOON), ('Mars', swe.MARS), ('Mercury', swe.MERCURY), ('Jupiter', swe.JUPITER),
                 ('Venus', swe.VENUS), ('Saturn', swe.SATURN), ('Rahu', swe.MEAN_NODE)):
        SKY[n] = swe.calc_ut(jd, b, F)[0][0]
    SKY['Ketu'] = (SKY['Rahu'] + 180) % 360


_sky()


def dial_xy(lon, r, c0=CC):
    """0 Aries at the left, degrees run counter-clockwise, as on a printed chart wheel"""
    a = math.radians(180 + lon)
    return c0[0] + r * math.cos(a), c0[1] - r * math.sin(a)


LABEL_R = {}


def dial(c, a, drawn=1.0, sweep=None, labels=1.0, c0=CC, R=RR, big=True):
    """the chart as a measuring instrument: every degree a tick, twelve signs, nine grahas where they stand"""
    if a <= 0.003:
        return
    ga = paint(GOLD, 0.95 * a, True, 1.8)
    n = int(round(360 * drawn))
    for d in range(n):
        L = 30 if d % 30 == 0 else 18 if d % 10 == 0 else 12 if d % 5 == 0 else 7
        x0, y0 = dial_xy(d, R, c0); x1, y1 = dial_xy(d, R - L, c0)
        c.drawLine(x0, y0, x1, y1, paint(INK if d % 10 == 0 else GOLD_DK, (0.85 if d % 10 == 0 else 0.6) * a, True, 1.9 if d % 30 == 0 else 1.2))
    for r in (R - 36, R - 96):
        c.drawCircle(c0[0], c0[1], r, paint(GOLD, 0.55 * a * ramp(drawn, 0.2, 0.8), True, 1.2))
    for s in range(12):
        if s * 30 < n:
            x0, y0 = dial_xy(s * 30, R - 36, c0); x1, y1 = dial_xy(s * 30, R - 96, c0)
            c.drawLine(x0, y0, x1, y1, paint(GOLD, 0.7 * a, True, 1.3))


GR_R = 236.0
GLYPHS = dict(Sun='\u2609', Moon='\u263d', Mars='\u2642', Mercury='\u263f', Jupiter='\u2643', Venus='\u2640', Saturn='\u2644', Rahu='\u260a', Ketu='\u260b')
GTF = skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
GF = skia.Font(GTF, 46); GF.setEdging(skia.Font.Edging.kAntiAlias)


def _spread(gap=13.0):
    """the angle each sign is written at: its own degree, moved only as far as needed to keep a gap"""
    names = sorted(SKY, key=SKY.get); at = {n: SKY[n] for n in names}
    for _ in range(200):
        for p_, q_ in zip(names, names[1:]):
            d = at[q_] - at[p_]
            if d < gap:
                at[p_] -= (gap - d) / 2; at[q_] += (gap - d) / 2
    return at


AT = _spread()


def grahas(c, a, sweep):
    """each graha is fixed as the measuring hand passes it"""
    for n, lon in sorted(SKY.items(), key=lambda kv: kv[1]):
        u = ease(clamp((sweep - lon) / 14.0)) * a
        if u <= 0.003:
            continue
        gx, gy = dial_xy(AT[n], GR_R - 32)
        p = skia.Path(); p.moveTo(*dial_xy(lon, RR - 8)); p.lineTo(*dial_xy(AT[n], GR_R + 2))
        c.drawPath(p, paint(TERRA, 0.75 * u, True, 1.7))
        c.drawCircle(*dial_xy(lon, RR - 8), 6 + 5 * (1 - u), paint(TERRA, u))
        w = GF.measureText(GLYPHS[n])
        c.drawString(GLYPHS[n], gx - w / 2, gy + 16, GF, paint(INK, u))


def circle_edge(c, a, c0=CC, R=RR):
    c.drawCircle(c0[0], c0[1], R, paint(GOLD, 0.95 * a, True, 2.6))
    c.drawCircle(c0[0], c0[1], R + 13, paint(GOLD, 0.45 * a, True, 1.3))


FIG_Y1, FIG_K1 = 1346.0, 1.36


def measured_half(c, a, drawn, split):
    """the left of the cover: the same person, as a machine draws them"""
    c.save()
    q = skia.Path(); q.addCircle(CC[0], CC[1], RR); c.clipPath(q, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeWH(W, H), paint('#FBF8F1', a))
    c.clipRect(skia.Rect.MakeLTRB(0, 0, split, H))
    g = paint(GOLD, 0.20 * a, True, 1.0)
    for k in range(-14, 15):
        x = CC[0] + k * 32
        c.drawLine(x, CC[1] - RR, x, CC[1] + RR, g)
        y = CC[1] + k * 32
        c.drawLine(CC[0] - RR, y, CC[0] + RR, y, g)
    top = FIG_Y1 - 352 * FIG_K1
    scan = top + (FIG_Y1 + 14 - top) * ease(drawn)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, scan if drawn < 1 else H))
    c.translate(CX, FIG_Y1); c.scale(FIG_K1, FIG_K1)
    body, fold = FRONT
    c.drawPath(body, paint(GOLD, 0.13 * a))
    c.drawPath(fold, paint(INK, 0.35 * a, True, 1.5 / FIG_K1))
    c.drawPath(body, paint(INK, 0.9 * a, True, 2.4 / FIG_K1))
    m = skia.PathMeasure(body, False)
    while True:
        L = m.getLength(); nn = max(6, int(L / 32))
        for i in range(nn):                                # small square points along the line, like a drawing program's
            pos = m.getPosTan(L * i / nn)
            pt = pos[0] if isinstance(pos, tuple) else pos
            r_ = skia.Rect.MakeLTRB(pt.fX - 3.6, pt.fY - 3.6, pt.fX + 3.6, pt.fY + 3.6)
            c.drawRect(r_, paint('#FBF8F1', a)); c.drawRect(r_, paint(TERRA, 0.95 * a, True, 1.6))
        if not m.nextContour():
            break
    c.restore()
    c.save()
    if 0 < drawn < 1:                                       # the measuring line
        q = skia.Paint(AntiAlias=True)
        q.setShader(skia.GradientShader.MakeLinear([skia.Point(0, scan - 60), skia.Point(0, scan)], [col(TERRA, 0.0), col(TERRA, 0.16 * a)]))
        c.drawRect(skia.Rect.MakeLTRB(0, scan - 60, W, scan), q)
        c.drawLine(0, scan, W, scan, paint(TERRA, 0.9 * a, True, 2.4))
    c.restore()
    c.restore()



# ---------------- words ----------------
def say(c, rows, t, t0, t1, y, size=98, step=None, hexc=NIGHT_TXT, key='cg600', gap=0.22, rise=14, last=None, fo=0.45):
    """centred lines that arrive one after another and leave together"""
    step = step or size * 1.06
    out = 1 - ramp(t, t1 - fo, t1)
    for k, s_ in enumerate(rows):
        u = ease(clamp((t - (t0 + gap * k)) / 0.75)) * out
        if u <= 0.003:
            continue
        hx, ky = (last if last and k == len(rows) - 1 else (hexc, key))
        text(c, s_, CX, y + step * k + rise * (1 - ease(clamp((t - (t0 + gap * k)) / 0.75))), fit(ky, size, s_, 930), hx, u)


# ---------------- the night scenes ----------------
GY = 1404.0                                   # the hill the person sits on
PK = 1.12                                     # the person's size
PX, PY = 540.0, GY - 6
HEART = (540.0, GY - 190)                     # where the threads meet: the whole person, hidden behind the figure


def hill(c, a=1.0, oy=0.0):
    p = skia.Path()
    p.moveTo(-20, GY + 74 + oy)
    p.cubicTo(200, GY + 6 + oy, 380, GY - 8 + oy, 540, GY - 8 + oy)
    p.cubicTo(700, GY - 8 + oy, 880, GY + 6 + oy, W + 20, GY + 74 + oy)
    p.lineTo(W + 20, H + 900); p.lineTo(-20, H + 900); p.close()
    q = skia.Paint(AntiAlias=True)
    q.setShader(skia.GradientShader.MakeLinear([skia.Point(0, GY + oy), skia.Point(0, GY + 420 + oy)], [col('#0B1028', a), col('#070A1A', a)]))
    c.drawPath(p, q)
    st = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.8)
    st.setShader(skia.GradientShader.MakeLinear([skia.Point(60, 0), skia.Point(1020, 0)],
                                                [col(NIGHT_GOLD, 0.0), col(NIGHT_GOLD, 0.42 * a), col(NIGHT_GOLD, 0.0)]))
    c.drawPath(p, st)


def _threads():
    """about 120 stars, spread evenly over the sky above the person: each will send one thread"""
    x, y = star_xy(ALL, T5 + 1.5)
    ok = np.where((x > 26) & (x < W - 26) & (y > 170) & (y < GY - 60) & (SM > 0.05) & (np.hypot(x - HEART[0], y - HEART[1]) > 250))[0]
    rs = np.random.default_rng(12); rs.shuffle(ok)
    ok = ok[np.argsort(-SM[ok] - 0.25 * rs.random(len(ok)))]
    keep = []
    for i in ok:
        if all((x[i] - x[j]) ** 2 + (y[i] - y[j]) ** 2 > 82 ** 2 for j in keep):
            keep.append(i)
        if len(keep) >= 124:
            break
    return np.array(keep)


THREADS = _threads()
_rs = np.random.default_rng(4)
TDEL = _rs.random(len(THREADS))
_UU = np.linspace(0, 1, 44)


def thread_curves(t):
    """each thread falls from its star in a soft arc and arrives at the person"""
    x, y = star_xy(THREADS, t)
    cx_ = HEART[0] + (x - HEART[0]) * 0.42
    cy_ = y + (HEART[1] - y) * 0.30
    a, b, d = (1 - _UU) ** 2, 2 * (1 - _UU) * _UU, _UU ** 2
    return (a[None] * x[:, None] + b[None] * cx_[:, None] + d[None] * HEART[0],
            a[None] * y[:, None] + b[None] * cy_[:, None] + d[None] * HEART[1])


def threads(c, t, a, grow, pulse=None, lit=0.0):
    if a <= 0.003:
        return
    X, Y = thread_curves(t)
    for k in range(len(THREADS)):
        g = ease(clamp(grow * 1.7 - 0.7 * TDEL[k]))
        if g <= 0.01:
            continue
        n = max(2, int(round(g * (len(_UU) - 1))) + 1)
        p = skia.Path(); p.moveTo(float(X[k, 0]), float(Y[k, 0]))
        for j in range(1, n):
            p.lineTo(float(X[k, j]), float(Y[k, j]))
        st = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.35 + 0.5 * lit)
        st.setShader(skia.GradientShader.MakeLinear([skia.Point(float(X[k, 0]), float(Y[k, 0])), skia.Point(*HEART)],
                                                    [col(NIGHT_GOLD, (0.16 + 0.22 * lit) * a), col(NIGHT_GOLD, (0.40 + 0.35 * lit) * a)]))
        c.drawPath(p, st)
        glow(c, float(X[k, 0]), float(Y[k, 0]), 17, 0.6 * a * g)
        c.drawCircle(float(X[k, 0]), float(Y[k, 0]), 2.5, paint('#FFF6E4', 0.95 * a * g))
    if pulse is not None and 0 < pulse < 1.0:
        e = pulse ** 1.9                                  # slow at the stars, quick at the end: all arrive together
        for k in range(len(THREADS)):
            for j in range(7):
                u = e - 0.016 * j
                if u <= 0:
                    continue
                f = u * (len(_UU) - 1); i = min(int(f), len(_UU) - 2); w = f - i
                x = X[k, i] * (1 - w) + X[k, i + 1] * w; y = Y[k, i] * (1 - w) + Y[k, i + 1] * w
                c.drawCircle(float(x), float(y), 4.0 * (1 - 0.11 * j), paint('#FFF1CF', 0.95 * a * (1 - j / 7) * ramp(pulse, 0, 0.08)))


def night(c, t):
    """scenes 3 to 5: the person under the sky, the threads, the moment"""
    rise = 760 * ease(ramp(t, T6 - 0.75, T6 + 0.55))            # the eye lifts from the person to the sky
    c.drawImage(DEEP, 0, 0, LIN)
    since = t - FLASH
    wave = None
    if since > 0:
        wave = (HEART[0], HEART[1] + rise, 1500 * ease(clamp(since / 2.6)), 1 - ramp(since, 1.6, 2.6))
    c.save(); c.translate(0, 0)
    stars(c, t, 1.0, oy=rise * 0.55, wave=wave)
    c.restore()
    g = ramp(t, T4 + 0.5, T5 - 0.2)
    lit = ramp(t, FLASH - 0.05, FLASH + 0.12) * (1 - 0.72 * ramp(t, FLASH + 0.3, FLASH + 2.4))
    ta = 1 - ramp(t, T6 - 0.7, T6 - 0.1)
    c.save(); c.translate(0, rise)
    glow(c, *HEART, 430, (0.10 + 0.22 * g) * ta + 0.10, GLOW_G)
    threads(c, t, ta, g, pulse=clamp((t - (T5 + 0.9)) / (FLASH - T5 - 0.9)) if t > T5 + 0.9 else None, lit=lit)
    if since > -0.05:
        k = clamp((since + 0.05) / 0.12)
        f = k * (1 - ease(clamp(since / 2.3)))
        glow(c, *HEART, 1150 + 800 * ease(clamp(since / 1.2)), 0.80 * f, GLOW_W)
        glow(c, *HEART, 700, 0.85 * f, GLOW_S)
    hill(c, 1.0, 0)
    glow(c, *HEART, 330, 0.18 + 0.25 * g + 0.22 * lit, GLOW_G)
    person(c, FRONT, PX, PY, PK, rim=0.75 + 0.25 * max(g, lit), dy=2.0 * math.sin(t * 1.1))
    c.restore()


# ---------------- the small disc inside the sky ----------------
def _dial_image():
    s = skia.Surface(860, 860); c = s.getCanvas(); c.clear(skia.Color4f(0, 0, 0, 0))
    c0 = (430.0, 430.0)
    c.drawCircle(430, 430, RR, paint('#FBF8F1'))
    dial(c, 1.0, 1.0, c0=c0)
    for r in (230, 150):
        c.drawCircle(430, 430, r, paint(GOLD, 0.5, True, 1.4))
    for n, lon in SKY.items():
        x, y = dial_xy(lon, GR_R, c0)
        c.drawLine(430, 430, x, y, paint(TERRA, 0.35, True, 1.4)); c.drawCircle(x, y, 10, paint(TERRA))
    circle_edge(c, 1.0, c0)
    return s.makeImageSnapshot().withDefaultMipmaps()


DIAL_IMG = _dial_image()


def inside(c, t):
    """scene 6: the machine, whole and exact, is one small disc in the sky it sits inside"""
    u = ease(clamp((t - (T6 + 0.55)) / (T7 - T6 - 0.55)))
    zoom = 1.0 * (0.62 ** u)
    c.drawImage(DEEP, 0, 0, LIN)
    stars(c, t, 1.0, zoom=zoom, oy=760 * 0.55 * (1 - 0.35 * u), river=1.0 + 0.5 * u)
    a = ramp(t, T6 + 0.55, T6 + 1.15)
    k = 0.86 * (0.045 ** (u ** 1.05))
    cy = 1090.0
    if a > 0.003:
        glow(c, CX, cy, 520 * k + 30, 0.55 * a, GLOW_G)
        p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
        s = 860 * k
        c.save(); c.translate(CX, cy); c.rotate(-9 * u)
        c.drawImageRect(DIAL_IMG, skia.Rect.MakeLTRB(-s / 2, -s / 2, s / 2, s / 2), LIN, p)
        c.restore()


# ---------------- the still water ----------------
HZ = 1180                                     # the waterline
_yy, _xx = np.mgrid[0:H - HZ:2, 0:W:2].astype(np.float32)
_ln = np.log(_yy + 16.0) * 10.5                # ripples lie close together far away and open out near us
_sx = (_xx - 540) * (0.020 * 90 / (_yy + 90))
_near = np.clip((_yy + 6) / 300.0, 0.02, 1.25)


def reflect(sky, t, rough):
    """the picture above the waterline, turned over and bent by ripples that settle"""
    n = H - HZ
    sy = HZ - 1 - _yy * 0.98
    if rough > 0.002:
        w = (np.sin(_ln + 2.1 * _sx + 2.2 * t) + 0.75 * np.sin(1.62 * _ln - 3.0 * _sx + 2.9 * t + 1.0)
             + 0.50 * np.sin(2.7 * _ln + 4.4 * _sx + 3.7 * t + 2.2) + 0.28 * np.sin(4.4 * _ln - 7.5 * _sx + 4.8 * t))
        v = np.sin(1.3 * _ln - 2.6 * _sx + 2.0 * t + 0.6) + 0.6 * np.sin(2.3 * _ln + 5.0 * _sx + 2.7 * t)
        sy = sy + rough * 40 * _near * w; sx = _xx + rough * 15 * _near * v
        shade = rough * w
    else:
        sx = _xx; shade = None
    mx = cv2.resize(sx, (W, n), interpolation=cv2.INTER_LINEAR); my = cv2.resize(sy, (W, n), interpolation=cv2.INTER_LINEAR)
    out = cv2.remap(sky, mx, np.clip(my, 0, HZ - 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return out, shade


_dk = np.linspace(0.90, 0.50, H - HZ)[:, None]
_tint = np.array([10, 14, 38], float)
_DK = (np.repeat(np.repeat(_dk[..., None], W, 1), 3, 2) * 255).astype(np.uint8)
_ADD = (np.repeat(np.repeat((1 - _dk)[..., None], W, 1), 3, 2) * _tint).astype(np.uint8)
SKYSURF = skia.Surface(W, H)
RELAX = (T7 + 0.4, T7 + 4.4)


def slab(c, x0, x1, a=1.0):
    """the low stone they sit on"""
    p = skia.Path(); y = HZ
    p.moveTo(x0, y); p.cubicTo(x0 + 40, y - 13, x0 + 110, y - 15, (x0 + x1) / 2, y - 15)
    p.cubicTo(x1 - 110, y - 15, x1 - 40, y - 13, x1, y); p.close()
    c.drawPath(p, paint('#0A0E22', a))
    st = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.6)
    st.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x1, 0)],
                                                [col(NIGHT_GOLD, 0), col(NIGHT_GOLD, 0.45 * a), col(NIGHT_GOLD, 0)]))
    c.drawPath(p, st)


def small_chart(c, x, y, s, a, t=0.0):
    """the chart between them, drawn in light"""
    if a <= 0.003:
        return
    h = s / 2
    c.save(); c.translate(x, y + 3 * math.sin(1.2 * t))
    P_ = [skia.Path() for _ in range(3)]
    P_[0].addRect(skia.Rect.MakeLTRB(-h, -h, h, h))
    P_[1].moveTo(-h, -h); P_[1].lineTo(h, h); P_[1].moveTo(h, -h); P_[1].lineTo(-h, h)
    P_[2].moveTo(0, -h); P_[2].lineTo(h, 0); P_[2].lineTo(0, h); P_[2].lineTo(-h, 0); P_[2].close()
    for q in P_:
        c.drawPath(q, paint('#FFDFA6', 0.20 * a, True, 9)); c.drawPath(q, paint('#FFF4DA', 0.98 * a, True, 2.4))
    c.restore()


def water(c, t):
    """scenes 7 and 8: ripples settle until the water holds every star; then two people share the same sky"""
    warm = ramp(t, T7 + 2.0, T9 - 0.6)
    two = ramp(t, T8 - 0.35, T8 + 0.55)
    s = SKYSURF.getCanvas()
    s.drawImage(LATE, 0, 0, LIN)
    if warm > 0.003:
        p = skia.Paint(); p.setAlphaf(warm * 0.92); s.drawImage(DAWN, 0, 0, LIN, p)
    stars(s, t, 1.0 - 0.30 * warm, oy=-60, ymax=HZ - 12, river=0.8 * (1 - 0.5 * warm))
    haze = skia.Paint(AntiAlias=True)                       # the stars thin out near the horizon
    haze.setShader(skia.GradientShader.MakeLinear([skia.Point(0, HZ - 250), skia.Point(0, HZ)],
                                                  [col(mix('#6B567C', '#E3B296', warm), 0.0), col(mix('#6B567C', '#E3B296', warm), 0.55)]))
    s.drawRect(skia.Rect.MakeLTRB(0, HZ - 250, W, HZ), haze)
    if two < 0.997:
        one = 1 - two
        glow(s, CX, HZ - 170, 330, 0.34 * one, GLOW_G)
        slab(s, 250, 830, one)
        person(s, FRONT, CX, HZ - 13, 0.98, one, rim=1.0)
    if two > 0.003:
        link = ease(ramp(t, T8 + 1.1, T8 + 2.3))
        slab(s, 150, 930, two)
        glow(s, CX, HZ - 150, 420, 0.16 * two, GLOW_G)
        if link > 0.003:                                    # one thread, from one to the other, through the sky
            q = skia.Path(); q.moveTo(306, HZ - 306); q.cubicTo(390, HZ - 452, 690, HZ - 452, 774, HZ - 306)
            m = skia.PathMeasure(q, False); L = m.getLength()
            g = skia.Path(); m.getSegment(L * (0.5 - 0.5 * link), L * (0.5 + 0.5 * link), g, True)
            s.drawPath(g, paint(NIGHT_GOLD, 0.22 * two, True, 9)); s.drawPath(g, paint('#FFF1CF', 0.95 * two, True, 2.6))
            for k in range(2):                              # a light going each way along it
                for sgn in (1, -1):
                    for j in range(16):                     # and its short tail
                        v = ((t - T8) * 0.26 + k / 2.0 - 0.0055 * j) % 1.0
                        v = v if sgn > 0 else 1 - v
                        if abs(v - 0.5) < 0.5 * link:
                            r = m.getPosTan(L * v); pt = r[0] if isinstance(r, tuple) else r
                            s.drawCircle(pt.fX, pt.fY, 4.6 * (1 - j / 17), paint('#FFF6E2', two * (1 - j / 16) ** 1.5))
                            if j == 0:
                                glow(s, pt.fX, pt.fY, 26, 0.8 * two)
        person(s, SIDE_A, 294, HZ - 13, 0.90, two, rim=1.0)
        person(s, SIDE_B, 786, HZ - 13, 0.90, two, rim=1.0, flip=True)
        small_chart(s, CX, HZ - 168, 116, two * ramp(t, T8 + 0.6, T8 + 1.4), t)
    arr = SKYSURF.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
    rough = (1 - ease(clamp((t - RELAX[0]) / (RELAX[1] - RELAX[0])))) ** 1.6
    ref, shade = reflect(arr[:HZ, :, :3], t, rough)
    ref = cv2.add(cv2.multiply(ref, _DK, scale=1 / 255.0), _ADD)
    if shade is not None:                                   # the light and dark faces of each ripple
        sh = cv2.resize(np.clip(shade * 11 * np.minimum(_near * 2.2, 1.0), -24, 24).astype(np.float32), (W, H - HZ), interpolation=cv2.INTER_LINEAR)
        ref = np.clip(ref.astype(np.int16) + sh[..., None].astype(np.int16), 0, 255).astype(np.uint8)
    frame = arr.copy(); frame[HZ:, :, :3] = ref; frame[..., 3] = 255
    c.drawImage(skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType), 0, 0)
    ln = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.4)
    ln.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(W, 0)],
                                                [col('#FFE9C4', 0.10), col('#FFE9C4', 0.42), col('#FFE9C4', 0.10)]))
    c.drawLine(0, HZ + 0.5, W, HZ + 0.5, ln)


# ---------------- the page, the words, the frame ----------------
def paper(c, t):
    B.page(c, t, 0.0)


def ring_clip(c, x, y, r):
    q = skia.Path(); q.addCircle(x, y, r); c.clipPath(q, skia.ClipOp.kIntersect, True)


def cover(c, t):
    """scenes 1 and 2: half measured, half sky; then the machine takes the whole circle"""
    a = 1.0
    split = CC[0] + (RR + 4) * ease(ramp(t, T2 - 0.45, T2 + 0.45))
    fig = 1 - ramp(t, T2 + 0.1, T2 + 0.6)
    drawn = clamp((t - 0.1) / 2.1)
    c.save(); ring_clip(c, *CC, RR)
    c.drawRect(skia.Rect.MakeWH(W, H), paint('#FBF8F1', a))
    c.restore()
    if fig > 0.003:
        measured_half(c, a * fig, drawn, split)
    if split < CC[0] + RR:                                    # the sky side
        c.save(); ring_clip(c, *CC, RR); c.clipRect(skia.Rect.MakeLTRB(split, 0, W, H))
        p = skia.Paint(); p.setAlphaf(a); c.drawImage(DEEP, 0, 0, LIN, p)
        stars(c, t, a, oy=230)
        glow(c, CX, FIG_Y1 - 250, 400, 0.55 * a, GLOW_G)
        person(c, FRONT, CX, FIG_Y1, FIG_K1, a, rim=1.0)
        gr = skia.Paint(); gr.setShader(skia.GradientShader.MakeLinear([skia.Point(0, FIG_Y1 - 6), skia.Point(0, FIG_Y1 + 60)], [col('#0B1028', a), col('#080B1D', a)]))
        c.drawRect(skia.Rect.MakeLTRB(split, FIG_Y1 - 2, W, H), gr)
        c.restore()
        c.save(); ring_clip(c, *CC, RR); c.clipRect(skia.Rect.MakeLTRB(0, 0, split, H))
        c.drawLine(0, FIG_Y1 - 2, W, FIG_Y1 - 2, paint(INK, 0.5 * a * fig, True, 1.4)); c.restore()
        hh = math.sqrt(max(0.0, RR ** 2 - (split - CC[0]) ** 2)); c.drawLine(split, CC[1] - hh, split, CC[1] + hh, paint(GOLD, 0.95 * a, True, 2.4))
    d = ramp(t, T2 + 0.25, T2 + 1.3)
    if d > 0:
        dial(c, 1.0, d)
        sw = 360 * ease(clamp((t - (T2 + 0.9)) / 2.5))
        if 0 < sw < 360:
            x, y = dial_xy(sw, RR - 4)
            c.drawLine(CC[0], CC[1], x, y, paint(TERRA, 0.8, True, 2.2))
        if sw > 0:
            grahas(c, ramp(t, T2 + 0.9, T2 + 1.1), sw)
            done = [n for n, l in sorted(SKY.items(), key=lambda kv: kv[1]) if l <= sw + 3]
            c.drawCircle(CC[0], CC[1], 112, paint('#FBF8F1', 1.0)); c.drawCircle(CC[0], CC[1], 112, paint(GOLD, 0.6, True, 1.4))
            v = ramp(t, T2 + 0.9, T2 + 1.2)
            if done and sw < 359.5:
                text(c, done[-1], CC[0], CC[1] - 8, font('dm500', 36), GOLD_DK, v)
                text(c, f'{SKY[done[-1]]:.2f}\u00b0', CC[0], CC[1] + 44, font('dm500', 46), INK, v)
            elif sw >= 359.5:
                text(c, '360\u00b0', CC[0], CC[1] + 22, font('dm500', 62), INK, v)
    circle_edge(c, a)


def words(c, t):
    """everything that is written, once"""
    # 1, on the page
    a = 1 - ramp(t, T2 - 0.5, T2 - 0.05)
    if t < T2:
        spaced(c, 'AI AND ASTROLOGY', CX, 282, font('dm500', 30), GOLD_DK, a, 6.5)
        say(c, ['Why AI can never', 'replace a human', 'astrologer'], t, -1.4, T2, 408, 124, 118, INK, gap=0.12)
        text(c, 'Pratibha: the flash of intuition', CX, 1590, font('cg500i', 54), GOLD_DK, a)
    if T2 - 0.1 < t < T3 + 0.8:
        say(c, ['AI can calculate', 'your chart.'], t, T2 + 0.15, T3 + 0.35, 330, 118, 116, INK, fo=0.4)
        say(c, ['Every degree. Every date.'], t, T2 + 1.0, T3 + 0.35, 574, 66, None, GOLD_DK, 'cg500i', fo=0.4)
        text(c, 'The sky over Toronto, 25 December 2026, 6:30 PM', CX, 1578, font('dm400', 32), INK_SOFT, io(t, T2 + 1.3, T3 + 0.3))


def night_words(c, t):
    say(c, ['A true astrologer', 'works with intuition.'], t, T3 + 1.05, T4 + 0.05, 372, 108)
    say(c, ['Intuition comes from', 'being connected', 'to the whole.'], t, T4 + 0.15, T5 + 0.05, 330, 108, last=(NIGHT_GOLD, 'cg600i'))
    say(c, ['In that moment,', 'the whole universe', 'does the calculation.'], t, T5 + 0.15, FLASH + 0.15, 330, 108, fo=0.3)
    say(c, ['And the answer', 'is given.'], t, FLASH + 0.65, T6 - 0.35, 372, 118, last=(NIGHT_GOLD, 'cg600i'))
    u = io(t, FLASH + 1.05, T6 - 0.35, 0.8, 0.4)
    if u > 0.003:
        draw_deva(c, D1, 1532, u)
        text(c, 'From the flash of intuition, everything is known.', CX, 1600, fit('cg500i', 50, 'From the flash of intuition, everything is known.', 900), NIGHT_GOLD, u)
        text(c, 'Yoga Sutra 3.33', CX, 1654, font('dm400', 28), NIGHT_SOFT, u)
    say(c, ['No machine can hold', 'more than the whole', 'it sits inside.'], t, T6 + 0.35, T7 - 0.05, 330, 108, last=(NIGHT_GOLD, 'cg600i'))
    say(c, ['It takes a spiritual,', 'disciplined,', 'contented life.'], t, T7 + 0.35, T7 + 3.75, 330, 108, fo=0.4)
    say(c, ['Still water shows', 'the whole sky.'], t, T7 + 3.8, T8 + 0.05, 372, 114, last=(NIGHT_GOLD, 'cg600i'))
    say(c, ['When they read for you,', 'you are part of', 'that whole too.'], t, T8 + 0.3, T8 + 3.15, 330, 104, fo=0.4)
    say(c, ['In that moment', 'they know you,', 'and what you need.'], t, T8 + 3.2, T9 + 0.25, 330, 108, last=(NIGHT_GOLD, 'cg600i'))


D1 = deva('\u092a\u094d\u0930\u093e\u0924\u093f\u092d\u093e\u0926\u094d\u0935\u093e \u0938\u0930\u094d\u0935\u092e\u094d', 66, NIGHT_TXT)
LAB_SET = dict(Sun=(0, 0), Mercury=(0, 0))
SURF = skia.Surface(W, H)
CLOSE_C = (540.0, 1060.0); CLOSE_R = 412.0


def end_card(c, t):
    a = ramp(t, T10 - 0.05, T10 + 0.5)
    if a <= 0.003:
        return
    s = 150 / B.MARK.height()
    p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
    c.save(); c.translate(CX, 690); c.scale(s, s)
    c.drawImage(B.MARK, -B.MARK.width() / 2, -B.MARK.height() / 2, LIN, p); c.restore()
    text(c, 'sutram.ca', CX, 930, font('cg600', 128), INK, a)
    B.rule(c, 1002, a, 130)
    text(c, 'Free Sunday Letter', CX, 1112, font('cg600', 84), INK, a)
    text(c, 'Link in bio', CX, 1204, font('cg500i', 66), GOLD_DK, a)


def render(t):
    c = SURF.getCanvas()
    if t < T3 + 3.0 or t > T9 - 0.05:
        paper(c, t)
    if t < T3 + 3.0:
        cover(c, t); words(c, t)
    if t >= T3:                                              # the night opens from the middle of the chart
        r = 2000.0
        if t < T3 + 2.2:
            r = 1560 * ease(clamp((t - T3) / 1.9)) ** 1.35
        cx_, cy_ = CC
        if t > T9:
            k = ease(clamp((t - T9) / 1.35)); r = 1560 + (CLOSE_R - 1560) * k ** 0.62
            cx_, cy_ = CLOSE_C
        if t < T10 + 0.5:
            c.save()
            if r < 1500:
                ring_clip(c, cx_, cy_, r)
            if t < T6 + 0.55:
                night(c, t)
            elif t < T7 - 0.4:
                inside(c, t)
            else:
                water(c, t)
                if t < T7 + 0.5:                              # the sky with the small disc melts into the water scene
                    s2 = _tmp(t); p = skia.Paint(); p.setAlphaf(1 - ease(ramp(t, T7 - 0.4, T7 + 0.5))); c.drawImage(s2, 0, 0, LIN, p)
            scrim(c, 1.0)
            night_words(c, t)
            c.restore()
            if r < 1500:
                ga = 1.0
                c.drawCircle(cx_, cy_, r, paint(GOLD, 0.95 * ga, True, 2.6)); c.drawCircle(cx_, cy_, r + 13, paint(GOLD, 0.45 * ga, True, 1.3))
    if t > T9:
        fade = ramp(t, T10 - 0.35, T10 + 0.15)
        say(c, ['AI reads the chart.'], t, T9 + 0.75, T10 + 0.1, 372, 116, None, INK, fo=0.4)
        say(c, ['A human reads you.'], t, T9 + 1.55, T10 + 0.1, 500, 124, None, TERRA, 'cg600i', fo=0.4)
        if fade > 0:
            q = skia.Paint(); q.setAlphaf(fade); s3 = _page(t); c.drawImage(s3, 0, 0, LIN, q)
        end_card(c, t)
    fo = ramp(t, TOTAL - 0.35, TOTAL)
    if fo > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), paint(IVORY, fo))
    return SURF.makeImageSnapshot()


_T2 = skia.Surface(W, H); _PG = [None]


def _tmp(t):
    c = _T2.getCanvas(); inside(c, t); return _T2.makeImageSnapshot()


def _page(t):
    if _PG[0] is None:
        s = skia.Surface(W, H); paper(s.getCanvas(), 0); _PG[0] = s.makeImageSnapshot()
    return _PG[0]


def stills(times):
    os.makedirs(WORK + '/stills', exist_ok=True)
    for t in times:
        render(float(t)).save(f'{WORK}/stills/t{float(t):05.2f}.png', skia.kPNG)


def sheet(times, out, cols=5, w=360):
    from PIL import Image
    ims = []
    for t in times:
        a = render(float(t)).toarray(colorType=skia.kRGBA_8888_ColorType)
        ims.append(Image.fromarray(a[..., :3]).resize((w, w * H // W), Image.LANCZOS))
    rows = (len(ims) + cols - 1) // cols
    s = Image.new('RGB', (cols * (w + 10), rows * (w * H // W + 10)), '#666')
    for k, im in enumerate(ims):
        s.paste(im, ((k % cols) * (w + 10), (k // cols) * (w * H // W + 10)))
    s.save(out, quality=88)


def encode(a, b, out):
    """frames a to b (seconds) in one file"""
    tmp = out.replace('.mp4', '.tmp.mp4')
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
    for k in range(round(a * FPS), round(b * FPS)):
        pr.stdin.write(render(k / FPS).tobytes() if False else render(k / FPS).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).tobytes())
    pr.stdin.close(); assert pr.wait() == 0
    os.replace(tmp, out)


if __name__ == '__main__':
    k = sys.argv[1] if len(sys.argv) > 1 else ''
    if k == 'people':
        s = skia.Surface(1500, 700); c = s.getCanvas()
        c.drawImageRect(DEEP, skia.Rect.MakeWH(1500, 700), LIN)
        person(c, FRONT, 260, 640, 1.7); person(c, SIDE_A, 700, 640, 1.7); person(c, SIDE_B, 1240, 640, 1.7, flip=True)
        s.makeImageSnapshot().save(WORK + '/people.png', skia.kPNG)
    elif k == 'stills':
        stills(sys.argv[2:])
    elif k == 'sheet':
        sheet(sys.argv[3:], sys.argv[2])
    elif k == 'encode':
        encode(float(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
    elif k == 'total':
        print(TOTAL)
