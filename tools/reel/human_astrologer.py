"""Reel: Why AI can never replace a human astrologer. Second version, longer and fully explained.

Sumant, Wed 23 Dec 2026 10:32 AM: "make a video, beautiful video ... why AI can never replace human astrologer ... a true
astrologer works on intuition. Intuition comes from the connection of the whole ... a calculation, an analysis done by the
whole universe, and then that's given ... AI can never have the same computation power as whole ... somebody highly
spiritual, disciplined, content ... connected to you as part of the whole ... he knows you and what you need, and is more
than any AI can know from your questions."
2:38 PM, on the first version: "far too quick, far too short, doesn't really clearly explain. You can make it longer, but
make sure it's all explained properly, nicely. I didn't like the animation of this like purplish or whatever color ...
Improve the quality of the color."

  Look:    watercolour on ivory paper; the sky in deep peacock teal with gold; no purple anywhere.
  Order:   what AI does well; one house has many meanings; two babies with one chart; how your mother knows; intuition and
           the whole; the machine inside the sky; still water; two people; the last line.
  Sources: Yoga Sutra 3.33 (pratibhad va sarvam). Brihat Parashara Hora Shastra 27.39 (skilled in calculation, master of
           the senses). Graha positions: Swiss Ephemeris, sidereal (Lahiri), 25 Dec 2026, 6:30 PM Toronto.
  Sound:   tools/reel/rescore.py, recipe 'human-astrologer' (Bhimpalasi in C).
"""
import math, os, subprocess, sys
import numpy as np
import cv2
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import beyond_self as B
from beyond_self import (W, H, FPS, paint, col, clamp, ease, ramp, font, fit, text, spaced, deva, draw_deva, IVORY)

ID = 'human-astrologer'
WORK = f'/tmp/reel/{ID}'
os.makedirs(WORK, exist_ok=True)
CX = 540
LIN = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)

# ---------------- the clock ----------------
T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12 = 0.0, 5.6, 12.6, 25.8, 40.6, 55.4, 67.6, 79.8, 88.8, 105.4, 119.4, 125.2
FLASH = T7 + 4.9
TOTAL = T12 + 3.8

# ---------------- the colours ----------------
INK, INK_SOFT = '#1F2E2E', '#5A6A66'
GOLD, GOLD_LT, GOLD_DK = '#B8893A', '#E9C77B', '#8A6526'
TERRA, TERRA_DK, APRICOT, SAGE, SAGE_DK = '#B4552F', '#7E3820', '#F2B980', '#A3BC9B', '#5C7F68'
BLUE, TEAL, TEAL_DK = '#A9CBD0', '#1E6467', '#0C3238'
SKIN, SKIN_DK, HAIR = '#B97E57', '#8D5A3C', '#2A2320'
NIGHT_TXT, NIGHT_GOLD, NIGHT_SOFT = '#FBF3DF', '#F3CF85', '#CFE0DA'


def mix(a, b, u):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(round(x + (y - x) * u) for x, y in zip(a, b))


def io(t, a, b, fi=0.6, fo=0.5):
    """0 to 1 and back: in over fi from a, out over fo before b"""
    return ramp(t, a, a + fi) * (1 - ramp(t, b - fo, b))


def pop(t, a, d=0.7):
    """0 to 1 with a small soft overshoot"""
    u = clamp((t - a) / d)
    return 0.0 if u <= 0 else 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2


# ---------------- paint: watercolour washes ----------------
def noise(h, w, cells, seed):
    rs = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); amp = 1.0
    for k in cells:
        out += amp * cv2.resize(rs.random((k, k)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); amp *= 0.55
    return (out - out.min()) / (out.max() - out.min())


def sprite(rgb, al):
    im = np.dstack([np.clip(rgb, 0, 255), np.clip(al, 0, 1) * 255]).astype(np.uint8)
    return skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)


def rgb_of(hexc):
    return np.array([int(hexc[i:i + 2], 16) for i in (1, 3, 5)], np.float32)


def wash(w, h, hexc, seed, depth=0.62, edge=0.55, wob=0.12):
    """a pool of watercolour: soft and uneven inside, a darker line where it dried"""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    x = (x - w / 2) / (w / 2); y = (y - h / 2) / (h / 2)
    r = np.sqrt(x * x + y * y) + wob * (noise(h, w, (5, 11, 23), seed) - 0.5) + 0.03 * (noise(h, w, (70,), seed + 1) - 0.5)
    a = np.clip((0.93 - r) / 0.03, 0, 1)
    m = noise(h, w, (4, 9, 19), seed + 2); g = noise(h, w, (160,), seed + 3)
    e = np.exp(-((r - 0.888) / 0.03) ** 2)
    al = a * (depth * (0.66 + 0.46 * m) + edge * 0.42 * e + 0.05 * (g - 0.5))
    c0 = rgb_of(hexc); rgb = c0[None, None] * (1 - 0.16 * e[..., None] * edge) * (0.97 + 0.06 * m[..., None])
    return sprite(rgb, al)


_W = {}


def put_wash(c, key, x, y, w, h, a=1.0, seed=1, depth=0.62, k=1.0):
    kk = (key, int(w), int(h), seed, depth)
    if kk not in _W:
        _W[kk] = wash(int(w), int(h), key, seed, depth)
    if a <= 0.003:
        return
    p = skia.Paint(AntiAlias=True); p.setAlphaf(clamp(a))
    c.drawImageRect(_W[kk], skia.Rect.MakeLTRB(x - w / 2 * k, y - h / 2 * k, x + w / 2 * k, y + h / 2 * k), LIN, p)


def _paper():
    """the page: warm ivory with a breath of colour in the corners, and a fine grain"""
    s = skia.Surface(W, H); c = s.getCanvas(); B.page(c, 0, 0.0)
    a = s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.float32)
    n1 = noise(H, W, (3, 5, 9), 41)[..., None]; n2 = noise(H, W, (3, 5, 9), 57)[..., None]
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    f1 = np.clip(1.15 - np.hypot(x - 60, y - 1860) / 1050, 0, 1)[..., None]; f2 = np.clip(1.1 - np.hypot(x - 1040, y - 40) / 950, 0, 1)[..., None]
    a = a * (1 - 0.34 * f1 * n1) + rgb_of('#F1D3AE')[None, None] * 0.34 * f1 * n1
    a = a * (1 - 0.32 * f2 * n2) + rgb_of('#CFDFD2')[None, None] * 0.32 * f2 * n2
    a += np.random.default_rng(2).normal(0, 1.1, (H, W, 1))
    out = np.dstack([np.clip(a, 0, 255), np.full((H, W), 255.0)]).astype(np.uint8)
    return skia.Image.fromarray(out, colorType=skia.kRGBA_8888_ColorType)


PAPER = _paper()


def _gradient(stops, seed=3, brush=5.0):
    """a painted sky: a full-size gradient with soft brush marks, so it never looks like plastic"""
    ys = np.linspace(0, 1, H)
    pos = [s for s, _ in stops]; rgb = np.array([rgb_of(h) for _, h in stops])
    g = np.stack([np.interp(ys, pos, rgb[:, k]) for k in range(3)], 1)[:, None, :]
    n = cv2.resize(noise(H // 4, W // 4, (3, 6, 12, 25), seed), (W, H), interpolation=cv2.INTER_CUBIC)[..., None] - 0.5
    st = cv2.resize(np.random.default_rng(seed).random((220, 9)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)[..., None] - 0.5
    x = (np.arange(W) - 540) / 540
    im = g * (1 - 0.10 * (x ** 2)[None, :, None]) + brush * 2.6 * n + brush * 0.5 * st + np.random.default_rng(1).normal(0, 1.3, (H, W, 1))
    out = np.dstack([np.clip(im, 0, 255), np.full((H, W), 255.0)]).astype(np.uint8)
    return skia.Image.fromarray(out, colorType=skia.kRGBA_8888_ColorType)


DEEP = _gradient([(0, '#062226'), (0.30, '#0B363B'), (0.58, '#145355'), (0.76, '#1F6A68'), (1, '#0C3A3E')])
LATE = _gradient([(0, '#07262B'), (0.24, '#0E4045'), (0.44, '#1D6263'), (0.55, '#4B8C82'), (0.5834, '#8DB19A'), (1, '#8DB19A')], 5)
DAWN = _gradient([(0, '#0F454B'), (0.22, '#2A7272'), (0.38, '#78A99B'), (0.485, '#C9CDA6'), (0.55, '#F0CF98'), (0.5834, '#F6BE84'), (1, '#F6BE84')], 6)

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


def curve(*seg, close=True):
    """a path from ('M', x, y), ('L', x, y), ('C', x1, y1, x2, y2, x, y)"""
    p = skia.Path()
    for s in seg:
        {'M': p.moveTo, 'L': p.lineTo, 'C': p.cubicTo, 'Q': p.quadTo}[s[0]](*s[1:])
    if close:
        p.close()
    return p


def oval(l, t, r, b):
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(l, t, r, b)); return p


def _front():
    """a person sitting cross-legged, facing us; ground at y = 0, about 340 tall"""
    head = curve(('M', 0, -331), ('C', 20, -331, 31, -314, 30, -293), ('C', 29, -271, 16, -249, 0, -249), ('C', -16, -249, -29, -271, -30, -293), ('C', -31, -314, -20, -331, 0, -331))
    ears = union(oval(-35, -299, -25, -278), oval(25, -299, 35, -278))
    neck = curve(('M', -12, -268), ('L', 12, -268), ('L', 12, -238), ('C', 6, -226, -6, -226, -12, -238))
    hair = union(oval(-15, -348, 15, -323), curve(('M', -31, -291), ('C', -34, -318, -21, -335, 0, -335), ('C', 21, -335, 34, -318, 31, -291), ('C', 25, -308, 12, -315, 0, -315), ('C', -12, -315, -25, -308, -31, -291)))
    out = curve(('M', 0, -262), ('L', -12, -262), ('L', -12, -244), ('C', -15, -229, -38, -224, -57, -217), ('C', -76, -210, -88, -197, -93, -176),
                ('C', -100, -148, -110, -124, -119, -102), ('C', -127, -84, -133, -70, -138, -52), ('C', -160, -45, -174, -36, -176, -22), ('C', -178, -7, -160, 0, -132, 0), ('L', 0, 0))
    hole = curve(('M', -68, -160), ('C', -60, -128, -54, -98, -58, -60), ('C', -80, -60, -100, -57, -118, -52), ('C', -113, -70, -103, -90, -95, -106), ('C', -84, -127, -75, -142, -68, -160))
    cloth = union(out, mirror(out))
    cloth = skia.Op(skia.Op(cloth, hole, skia.kDifference_PathOp), mirror(hole), skia.kDifference_PathOp)
    lower = curve(('M', -200, -64), ('C', -120, -50, -64, -66, 0, -66), ('C', 64, -66, 120, -50, 200, -64), ('L', 200, 10), ('L', -200, 10))
    shawl = curve(('M', -80, -214), ('C', -60, -226, -36, -230, -14, -240), ('C', -2, -196, 30, -150, 62, -118), ('L', 60, -58), ('C', 36, -62, 14, -66, 2, -66), ('C', -20, -118, -56, -160, -90, -178))
    fold = curve(('M', -132, -12), ('C', -72, -3, -8, -13, 48, -37), ('M', 132, -12), ('C', 88, -5, 48, -7, 16, -17), close=False)
    line = curve(('M', -14, -238), ('C', -2, -196, 30, -150, 62, -118), ('M', -88, -180), ('C', -56, -160, -20, -118, 2, -66), close=False)
    hands = union(oval(-146, -66, -122, -44), oval(122, -66, 146, -44))
    return dict(all=union(hair, head, ears, cloth), cloth=cloth, skin=union(head, ears, neck), hair=hair, lower=lower, shawl=shawl, fold=fold, line=line, hands=hands, arm=None)


FACE = (('M', 8, -326), ('C', 30, -328, 45, -312, 46, -295), ('C', 47, -289, 55, -281, 53, -277), ('C', 51, -274, 46, -274, 46, -271), ('C', 49, -267, 48, -263, 45, -261),
        ('C', 46, -254, 42, -248, 33, -247), ('C', 26, -246, 21, -246, 20, -240))
NAPE = (('C', -5, -235, -8, -245, -13, -255), ('C', -25, -276, -23, -322, 8, -326))


def _side(woman):
    """a person sitting cross-legged seen from the side, facing right"""
    body = curve(*FACE, ('C', 19, -231, 22, -224, 30, -216), ('C', 44, -201, 48, -176, 43, -150), ('C', 39, -128, 34, -108, 40, -80), ('C', 74, -82, 120, -70, 146, -46),
                 ('C', 162, -30, 158, -3, 136, 0), ('L', -44, 0), ('C', -72, -2, -78, -30, -68, -58), ('C', -58, -92, -62, -132, -53, -168), ('C', -47, -196, -30, -214, -11, -227), *NAPE)
    arm = limb([(-6, -186), (2, -108), (50, -97), (104, -76)], [19, 15, 11, 8])
    lap = curve(('M', 20, -112), ('L', 60, -96), ('L', 112, -70), ('L', 100, -50), ('L', 20, -50))
    skin = curve(*FACE, ('C', 19, -231, 22, -224, 28, -218), ('L', -10, -214), ('L', -11, -227), *NAPE)
    if woman:
        hair = union(oval(-41, -302, -9, -268), curve(('M', 43, -304), ('C', 40, -330, 14, -340, -6, -330), ('C', -30, -318, -32, -284, -14, -256), ('C', -8, -262, -2, -272, 6, -280), ('C', 12, -296, 26, -303, 43, -304)))
    else:
        hair = curve(('M', 44, -303), ('C', 42, -331, 14, -340, -6, -330), ('C', -28, -320, -32, -286, -17, -258), ('C', -11, -256, -5, -260, -3, -266), ('C', 0, -276, 8, -274, 9, -284), ('C', 12, -297, 26, -302, 44, -303))
    lower = curve(('M', -90, -62), ('C', -50, -66, 0, -74, 34, -84), ('L', 180, -100), ('L', 180, 10), ('L', -90, 10))
    shawl = curve(('M', -14, -226), ('C', 0, -222, 14, -222, 26, -216), ('C', 24, -180, -2, -128, -14, -72), ('L', -72, -62), ('C', -60, -96, -64, -136, -54, -170), ('C', -46, -198, -30, -214, -14, -226))
    fold = curve(('M', -40, -14), ('C', 10, -6, 70, -14, 112, -30), close=False)
    line = curve(('M', 26, -216), ('C', 24, -180, -2, -128, -14, -72), close=False)
    return dict(all=union(body, arm, lap, hair), cloth=union(body, arm, lap), skin=skin, hair=hair, lower=lower, shawl=shawl, fold=fold, line=line, hands=oval(94, -88, 118, -66), arm=arm)


FRONT, SIDE_A, SIDE_B = _front(), _side(True), _side(False)


def person(c, who, x, y, k, a=1.0, light=0.74, cloth=TERRA, lower='#E9D3A4', shawl=SAGE, rim=0.9, flip=False, rimc=NIGHT_GOLD, dark='#101A17', dy=0.0):
    """a painted person: quiet flat colours, a thin line of light around the edge"""
    if a <= 0.003:
        return
    sh = lambda h_, f=1.0: mix(dark, h_, light * f)
    if a < 0.999:
        c.saveLayerAlpha(skia.Rect.MakeLTRB(x - 220 * k, y - 380 * k, x + 220 * k, y + 30 * k), int(255 * clamp(a)))
    else:
        c.save()
    c.translate(x, y + dy); c.scale(-k if flip else k, k)

    def grad(h_, top=-330, bot=0, f0=1.12, f1=0.72):
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, bot)], [col(sh(h_, min(f0, 1 / max(light, 0.01)))), col(sh(h_, f1))]))
        return p
    c.drawPath(who['cloth'], grad(cloth))
    c.save(); c.clipPath(who['cloth'], skia.ClipOp.kIntersect, True)
    c.drawPath(who['lower'], grad(lower, -80, 0, 1.0, 0.74))
    c.drawPath(who['shawl'], grad(shawl, -230, -60, 1.0, 0.8))
    c.restore()
    if who['arm'] is not None:
        c.drawPath(who['arm'], grad(cloth, -200, -60, 1.1, 0.86))
    c.drawPath(who['hands'], grad(SKIN, -90, -40, 1.0, 0.9))
    c.drawPath(who['skin'], grad(SKIN, -330, -220, 1.05, 0.86))
    c.drawPath(who['hair'], grad(HAIR, -340, -250, 1.0, 1.0))
    q = paint(rimc, 0.55 * rim, True, 1.5 / k); q.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawPath(who['line'], q); c.drawPath(who['fold'], paint(rimc, 0.32 * rim, True, 1.4 / k))
    if rim > 0.01:
        st = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.2 / k, StrokeJoin=skia.Paint.kRound_Join)
        st.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -345), skia.Point(0, 10)], [col(rimc, rim), col(rimc, 0.4 * rim)]))
        c.drawPath(who['all'], st)
    c.restore()


# a head and shoulders, for the phone call: the same face, closer
_BSKIN = curve(*FACE, ('C', 19, -230, 24, -222, 34, -214), ('L', -20, -206), ('L', -11, -227), *NAPE)
_BCLOTH = curve(('M', 30, -222), ('C', 54, -208, 70, -184, 76, -130), ('L', 80, -60), ('L', -96, -60), ('C', -98, -130, -76, -196, -14, -230), ('C', -2, -214, 16, -212, 30, -222))
_BHAIR = SIDE_B['hair']
_BVEIL = curve(('M', 34, -318), ('C', 18, -344, -14, -348, -34, -326), ('C', -58, -298, -52, -262, -58, -226), ('C', -66, -196, -100, -170, -106, -60), ('L', -22, -60), ('C', -26, -120, -10, -176, -2, -214),
               ('C', 4, -236, 2, -252, -2, -266), ('C', 2, -290, 16, -308, 34, -318))
_BVEDGE = curve(('M', 34, -318), ('C', 16, -308, 2, -290, -2, -266), ('C', 2, -252, 4, -236, -2, -214), ('C', -10, -176, -26, -120, -22, -60), close=False)
_BMHAIR = curve(('M', 42, -303), ('C', 38, -326, 20, -334, 4, -330), ('C', -14, -320, -16, -290, -8, -262), ('C', -2, -272, 4, -278, 8, -284), ('C', 14, -298, 26, -302, 42, -303))
_BARM = limb([(2, -96), (44, -150), (22, -236)], [25, 19, 13])
_BHAND = oval(0, -270, 32, -234)


def bust(c, mother, x, y, k, a=1.0, flip=False, phone=True):
    if a <= 0.003:
        return
    c.save(); c.translate(x, y); c.scale(-k if flip else k, k)
    cl, sl = (TERRA, '#9C4426') if mother else ('#2B7275', '#1E5B5E')
    c.drawPath(_BCLOTH, paint(cl, a)); c.drawPath(_BSKIN, paint(SKIN, a))
    c.drawPath(_BMHAIR if mother else _BHAIR, paint(HAIR, a))
    if mother:
        c.drawPath(_BVEIL, paint('#D9853F', a)); c.drawPath(_BVEDGE, paint('#F6DDA2', a, True, 5.0)); c.drawPath(_BVEDGE, paint(TERRA_DK, 0.5 * a, True, 1.2))
        c.drawCircle(41, -297, 2.6, paint('#A3261C', a))
    e = skia.Path(); e.moveTo(30, -288); e.quadTo(35, -284.5, 40, -288)
    c.drawPath(e, paint(HAIR, 0.9 * a, True, 2.0))
    if phone:
        c.save(); c.rotate(-9, 8, -276)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(2, -304, 17, -248), 4, 4), paint('#22302F', a)); c.restore()
        c.drawPath(_BARM, paint(sl, a)); c.drawPath(_BHAND, paint(SKIN_DK if not mother else SKIN, a))
        for j in range(3):
            c.drawLine(8, -262 + 8 * j, 27, -264 + 8 * j, paint(SKIN_DK, 0.55 * a, True, 1.3))
    c.restore()



# ---------------- the sky ----------------
rng = np.random.default_rng(25)
N = 7600
_r = 2050 * np.sqrt(rng.random(N)); _th = rng.random(N) * 2 * np.pi
_mag = rng.random(N) ** 3.2                                   # most are faint
NB = 5200                                                     # a band of finer stars, the river across the sky
_u = rng.uniform(-2050, 2050, NB); _v = rng.normal(0, 150, NB) + 60 * np.sin(_u / 420)
_ang = math.radians(-58)
_bx, _by = _u * math.cos(_ang) - _v * math.sin(_ang), _u * math.sin(_ang) + _v * math.cos(_ang)
SX = np.concatenate([_r * np.cos(_th), _bx]); SY = np.concatenate([_r * np.sin(_th), _by])
SM = np.concatenate([_mag, rng.random(NB) ** 5 * 0.55])
SP = rng.integers(0, 4, len(SX))                              # four twinkle groups
SC = np.digitize(SM, [0.03, 0.10, 0.22, 0.42, 0.68])          # six sizes
SIZE = [1.25, 1.6, 2.1, 2.8, 3.6, 4.6]; LUM = [0.34, 0.46, 0.62, 0.78, 0.92, 1.0]
BRIGHT = np.where(SM > 0.90)[0]
ALL = np.arange(len(SX))
POLE = (540.0, 820.0)


def _glow_sprite(hexc, R=64, power=2.4):
    y, x = np.mgrid[-R:R, -R:R] + 0.5
    d = np.clip(1 - np.hypot(x, y) / R, 0, 1) ** power
    return sprite(np.broadcast_to(rgb_of(hexc), (2 * R, 2 * R, 3)), d)


GLOW = _glow_sprite('#FFF1CF'); GLOW_G = _glow_sprite('#F0C26A', 128, 2.0); GLOW_S = _glow_sprite('#FFE9BE', 256, 3.2); GLOW_W = _glow_sprite('#EFA848', 256, 2.4)


def glow(c, x, y, r, a, img=None):
    if a <= 0.003:
        return
    p = skia.Paint(AntiAlias=True); p.setAlphaf(clamp(a)); p.setBlendMode(skia.BlendMode.kScreen)
    c.drawImageRect(img or GLOW, skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), LIN, p)


def _river():
    """the soft light of the band, drawn once"""
    R = 1024
    y, x = np.mgrid[-R:R:4, -R:R:4].astype(np.float32)
    a = math.radians(-58)
    u = x * math.cos(a) + y * math.sin(a); v = -x * math.sin(a) + y * math.cos(a) - 60 * np.sin(u / 420)
    n = noise(x.shape[0], x.shape[1], (9, 18, 40), 8)
    d = np.exp(-(v / 170) ** 2) * (0.30 + 0.95 * n) - 0.55 * np.exp(-((v - 24) / 34) ** 2) * n
    return sprite(np.broadcast_to(np.array([206, 222, 178], np.float32), (*x.shape, 3)), np.clip(0.27 * d, 0, 1))


RIVER = _river()


def star_xy(idx, t, zoom=1.0, oy=0.0, pole=POLE):
    w = math.radians(0.40 * t + 14)
    cs, sn = math.cos(w), math.sin(w)
    return pole[0] + zoom * (SX[idx] * cs - SY[idx] * sn), pole[1] + oy + zoom * (SX[idx] * sn + SY[idx] * cs)


def stars(c, t, a=1.0, zoom=1.0, oy=0.0, ymax=H + 10, wave=None, river=1.0, pole=POLE, halo=1.0):
    """the whole sky, turning slowly about one point; wave = (x, y, r, a) lights the stars a ring is passing"""
    if a <= 0.003:
        return
    if river > 0.003:
        p = skia.Paint(AntiAlias=True); p.setAlphaf(clamp(a * river)); p.setBlendMode(skia.BlendMode.kScreen)
        c.save(); c.translate(pole[0], pole[1] + oy); c.scale(zoom, zoom); c.rotate(0.40 * t + 14)
        c.drawImageRect(RIVER, skia.Rect.MakeLTRB(-2048, -2048, 2048, 2048), LIN, p); c.restore()
    x, y = star_xy(ALL, t, zoom, oy, pole)
    ok = (x > -6) & (x < W + 6) & (y > -6) & (y < ymax)
    for k in range(6):
        for ph in range(4):
            m = ok & (SC == k) & (SP == ph)
            if not m.any():
                continue
            tw = 1 + (0.22 if k > 1 else 0.10) * math.sin(1.7 * t + 1.9 * ph + 0.8 * k)
            p = skia.Paint(AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap, StrokeWidth=SIZE[k] * (0.72 + 0.28 * min(zoom, 1.3)))
            p.setColor4f(col('#FFF4DA' if ph in (0, 1) else '#F8D78E' if ph == 2 else '#E8F4EA', clamp(LUM[k] * tw * a)))
            c.drawPoints(skia.Canvas.PointMode.kPoints_PointMode, [skia.Point(float(u), float(v)) for u, v in zip(x[m], y[m])], p)
    if wave:
        d = np.hypot(x - wave[0], y - wave[1])
        boost = np.exp(-((d - wave[2]) / 90.0) ** 2) * wave[3]
        for i in np.where(ok & (boost > 0.25))[0][:900]:
            c.drawCircle(float(x[i]), float(y[i]), 1.2 + 2.2 * float(boost[i]), paint('#FFF3D6', clamp(float(boost[i]) * a)))
    for i in BRIGHT:
        if ok[i]:
            glow(c, float(x[i]), float(y[i]), 26 * (0.7 + 0.3 * zoom), 0.6 * halo * (0.75 + 0.25 * math.sin(1.3 * t + i)) * a)


def scrim(c, a, y1=860, hexc='#062226'):
    """a quiet darker veil behind the words"""
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, y1)], [col(hexc, 0.46 * a), col(hexc, 0.66 * a), col(hexc, 0.60 * a), col(hexc, 0.0)], [0.0, 0.32, 0.66, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, y1), p)


# ---------------- the wheel ----------------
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
    c.drawCircle(c0[0], c0[1], R, paint(GOLD, 0.95 * a, True, 2.6)); c.drawCircle(c0[0], c0[1], R + 13, paint(GOLD, 0.45 * a, True, 1.3))


FIG_Y1, FIG_K1 = 1346.0, 1.36


def measured_half(c, a, drawn, split):
    """the left of the cover: the same person, as a machine draws them"""
    c.save()
    q = skia.Path(); q.addCircle(CC[0], CC[1], RR); c.clipPath(q, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeWH(W, H), paint('#FDFAF3', a))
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
    body, fold = FRONT['all'], FRONT['fold']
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
            c.drawRect(r_, paint('#FDFAF3', a)); c.drawRect(r_, paint(TERRA, 0.95 * a, True, 1.6))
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



# ---------------- the pictures on paper ----------------
def nichart(c, x, y, s, a, drawn=1.0, lit=0.0, w=3.0, hexc=GOLD_DK, tag=None):
    """a North Indian birth chart; lit = how strongly the 4th house is coloured"""
    if a <= 0.003:
        return
    h = s / 2
    c.save(); c.translate(x, y)
    if lit > 0.003:
        q = curve(('M', -h, 0), ('L', -h / 2, -h / 2), ('L', 0, 0), ('L', -h / 2, h / 2))
        c.drawPath(q, paint(APRICOT, 0.95 * lit * a)); c.drawPath(q, paint(TERRA, 0.9 * lit * a, True, w * 1.1))
        if tag:
            text(c, tag, -h / 2, 0.055 * s, font('cg600', 0.17 * s), TERRA_DK, lit * a)
    for q in (curve(('M', -h, -h), ('L', h, -h), ('L', h, h), ('L', -h, h)), curve(('M', -h, -h), ('L', h, h), close=False), curve(('M', h, -h), ('L', -h, h), close=False),
              curve(('M', 0, -h), ('L', h, 0), ('L', 0, h), ('L', -h, 0))):
        m = skia.PathMeasure(q, False); g = skia.Path(); m.getSegment(0, m.getLength() * clamp(drawn), g, True)
        c.drawPath(g if drawn < 1 else q, paint(hexc, a, True, w))
    c.restore()


def ln(c, d, hexc=INK, w=3.4, a=1.0):
    p = paint(hexc, a, True, w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(d, p)


def ic_mother(c, t):
    bust(c, True, 6, 116, 0.56, flip=True, phone=False)


def ic_home(c, t):
    c.drawRect(skia.Rect.MakeLTRB(-40, -8, 40, 48), paint('#FBEBD0'))
    c.drawPath(curve(('M', -56, -4), ('L', 0, -54), ('L', 56, -4)), paint(TERRA))
    c.drawRect(skia.Rect.MakeLTRB(-11, 14, 11, 48), paint(TEAL)); c.drawRect(skia.Rect.MakeLTRB(20, 6, 34, 22), paint(GOLD_LT)); c.drawRect(skia.Rect.MakeLTRB(-34, 6, -20, 22), paint(GOLD_LT))


def ic_car(c, t):
    c.drawPath(curve(('M', -64, 26), ('L', -64, 6), ('Q', -62, -8, -44, -10), ('L', -28, -34), ('Q', -24, -40, -14, -40), ('L', 18, -40), ('Q', 28, -40, 34, -32), ('L', 48, -10), ('Q', 65, -8, 65, 10), ('L', 65, 26)), paint(TEAL))
    c.drawPath(curve(('M', -33, -10), ('L', -20, -31), ('L', -2, -31), ('L', -2, -10)), paint('#E6F1EC')); c.drawPath(curve(('M', 5, -10), ('L', 5, -31), ('L', 21, -31), ('L', 35, -10)), paint('#E6F1EC'))
    for x in (-34, 36):
        c.drawCircle(x, 27, 14, paint(INK)); c.drawCircle(x, 27, 6, paint(GOLD_LT))


def ic_land(c, t):
    c.drawCircle(26, -36, 14, paint('#EDB04E'))
    c.drawPath(curve(('M', -76, 14), ('C', -40, -14, 30, -18, 78, 6), ('L', 78, 80), ('L', -76, 80)), paint(SAGE_DK))
    for k in range(4):
        ln(c, curve(('M', -62 + 36 * k, 74), ('C', -44 + 28 * k, 40, -22 + 18 * k, 14, -8 + 10 * k, -4), close=False), '#CFE0B8', 3.2)
    for x, y in ((-40, 16), (44, 20)):
        ln(c, curve(('M', x, y), ('L', x, y - 20), ('M', x, y - 10), ('L', x - 9, y - 19), ('M', x, y - 10), ('L', x + 9, y - 19), close=False), '#2F5442', 4)


def ic_school(c, t):
    c.drawPath(curve(('M', 0, -26), ('C', -18, -42, -46, -42, -62, -32), ('L', -62, 34), ('C', -46, 24, -18, 24, 0, 40), ('C', 18, 24, 46, 24, 62, 34), ('L', 62, -32), ('C', 46, -42, 18, -42, 0, -26)), paint('#FFF9EC'))
    ln(c, curve(('M', 0, -26), ('C', -18, -42, -46, -42, -62, -32), ('L', -62, 34), ('C', -46, 24, -18, 24, 0, 40), ('C', 18, 24, 46, 24, 62, 34), ('L', 62, -32), ('C', 46, -42, 18, -42, 0, -26)), TERRA_DK, 4)
    ln(c, curve(('M', 0, -26), ('L', 0, 40), close=False), TERRA_DK, 3)
    for s in (-1, 1):
        for k in range(3):
            ln(c, curve(('M', s * 12, -10 + 14 * k), ('C', s * 24, -18 + 14 * k, s * 40, -19 + 14 * k, s * 50, -15 + 14 * k), close=False), GOLD, 2.6)


def ic_peace(c, t):
    c.drawCircle(0, -34, 44, paint('#F6D491', 0.9))
    person(c, FRONT, 0, 62, 0.37, light=1.0, rim=0.0, cloth='#FFF6E4', shawl=TERRA, lower=TEAL)


HOUSE4 = [('Mother', ic_mother, APRICOT, (196, 806)), ('Home', ic_home, SAGE, (196, 1072)), ('Car', ic_car, '#F0D9A0', (196, 1338)),
          ('Land', ic_land, BLUE, (884, 806)), ('School', ic_school, '#EDBFA0', (884, 1072)), ('Peace of mind', ic_peace, '#CFE0C6', (884, 1338))]


def medal(c, k, x, y, r, a, t, label=True, ring=GOLD, back=False):
    """one meaning of the 4th house, in a round painted frame"""
    if a <= 0.003 or r < 2:
        return
    nm, ic, hx, _ = HOUSE4[k]
    c.saveLayerAlpha(skia.Rect.MakeLTRB(x - 300, y - r * 1.3, x + 300, y + r * 1.3 + 90), int(255 * clamp(a)))
    if back:
        c.drawCircle(x, y, r, paint('#FFF9EC'))
    put_wash(c, hx, x, y, 226, 226, 1.0, 10 + k, 0.80, r / 104)
    c.save(); ring_clip(c, x, y, r * 0.94); c.translate(x, y); c.scale(r / 92, r / 92); ic(c, t); c.restore()
    c.drawCircle(x, y, r * 0.99, paint(ring, 0.95, True, 3.2))
    if label:
        text(c, nm, x, y + r + 44, font('cg600', 48), INK, 1.0)
    c.restore()


def ring_clip(c, x, y, r):
    q = skia.Path(); q.addCircle(x, y, r); c.clipPath(q, skia.ClipOp.kIntersect, True)


def baby(c, x, y, k, a, t, hexc):
    """a small wrapped baby, asleep"""
    if a <= 0.003:
        return
    c.saveLayerAlpha(skia.Rect.MakeLTRB(x - 170 * k, y - 170 * k, x + 170 * k, y + 170 * k), int(255 * clamp(a)))
    put_wash(c, hexc, x, y, 330, 330, 1.0, 31, 0.72, k)
    c.translate(x, y + 2 * math.sin(1.6 * t)); c.scale(k, k)
    c.drawPath(curve(('M', -36, -40), ('C', -76, -24, -72, 40, -34, 92), ('C', -18, 112, 18, 112, 34, 92), ('C', 72, 40, 76, -24, 36, -40)), paint('#FFF7E8'))
    c.drawPath(curve(('M', -58, -16), ('C', -30, 26, 12, 46, 52, 48), ('C', 44, 74, 36, 90, 30, 97), ('C', -10, 80, -52, 40, -63, 8)), paint('#F3DDB4'))
    ln(c, curve(('M', 57, -14), ('C', 30, 22, -6, 40, -46, 60), close=False), '#D9B98A', 2.6)
    c.drawCircle(0, -66, 41, paint('#D9A07A'))
    c.drawPath(curve(('M', -40, -72), ('C', -40, -118, 40, -118, 40, -72), ('C', 24, -92, 4, -96, -4, -84), ('C', -14, -96, -32, -90, -40, -72)), paint(HAIR))
    for s in (-1, 1):
        ln(c, curve(('M', s * 9, -62), ('Q', s * 16, -56, s * 23, -62), close=False), HAIR, 2.6)
        c.drawCircle(s * 24, -50, 6.5, paint('#E8876A', 0.45))
    ln(c, curve(('M', -5, -44), ('Q', 0, -40, 5, -44), close=False), '#8A4A36', 2.4)
    c.restore()


def life(c, kind, x, y, r, a, t):
    """where each of the two went: one to the mountains, one to the sea"""
    if a <= 0.003:
        return
    c.saveLayerAlpha(skia.Rect.MakeLTRB(x - r - 8, y - r - 8, x + r + 8, y + r + 8), int(255 * clamp(a)))
    c.save(); ring_clip(c, x, y, r); c.translate(x, y); c.scale(r / 150, r / 150)
    if kind == 0:
        c.drawRect(skia.Rect.MakeLTRB(-150, -150, 150, 150), paint('#D9E8E0')); c.drawCircle(-70, -84, 24, paint('#F4C577'))
        c.drawPath(curve(('M', -170, 60), ('L', -92, -44), ('L', -40, 14), ('L', 42, -100), ('L', 170, 60), ('L', 170, 150), ('L', -170, 150)), paint('#8DB0A6'))
        c.drawPath(curve(('M', 42, -100), ('L', 12, -58), ('L', 34, -66), ('L', 48, -52), ('L', 70, -64)), paint('#FFFDF6'))
        c.drawPath(curve(('M', -170, 84), ('C', -90, 30, -20, 60, 40, 44), ('C', 90, 32, 130, 50, 170, 40), ('L', 170, 150), ('L', -170, 150)), paint(SAGE_DK))
        ln(c, curve(('M', -40, 150), ('C', -60, 110, 30, 100, 6, 70), ('C', -4, 54, 34, 40, 40, 20), close=False), '#F1E3BE', 7)
        c.drawCircle(4, 38, 8, paint(SKIN)); ln(c, curve(('M', 4, 50), ('L', 4, 72), ('M', 4, 72), ('L', -5, 88), ('M', 4, 72), ('L', 12, 88), ('M', 4, 54), ('L', 18, 62), ('M', 19, 50), ('L', 19, 88), close=False), TERRA, 5.5)
    else:
        c.drawRect(skia.Rect.MakeLTRB(-150, -150, 150, 150), paint('#F8DDB4')); c.drawCircle(56, -34, 40, paint('#EE9F4E'))
        for j, (yy, hx) in enumerate(((-6, '#4E9A97'), (34, '#2E7E80'), (78, '#1B6165'))):
            p = skia.Path(); p.moveTo(-170, 160); p.lineTo(-170, yy)
            for q in range(9):
                p.quadTo(-170 + 40 * q + 20 + 6 * math.sin(t + j), yy - 13 if q % 2 == 0 else yy + 13, -170 + 40 * (q + 1), yy)
            p.lineTo(190, 160); p.close(); c.drawPath(p, paint(hx))
        c.save(); c.translate(-30, 40 + 4 * math.sin(1.5 * t)); c.rotate(2.5 * math.sin(1.2 * t))
        c.drawPath(curve(('M', -58, 0), ('L', 58, 0), ('C', 44, 28, -40, 28, -58, 0)), paint(TERRA_DK))
        ln(c, curve(('M', 0, 0), ('L', 0, -104), close=False), INK, 4)
        c.drawPath(curve(('M', 6, -100), ('C', 50, -66, 54, -30, 50, -10), ('L', 6, -10)), paint('#FFF8E8')); c.drawPath(curve(('M', -6, -84), ('C', -30, -54, -36, -30, -36, -10), ('L', -6, -10)), paint('#F2C98B'))
        c.restore()
    c.restore()
    c.drawCircle(x, y, r, paint(GOLD, 0.95, True, 3.2)); c.drawCircle(x, y, r + 7, paint(GOLD, 0.4, True, 1.3))
    c.restore()


def slip(c, x, y, k, a):
    """the same words for both"""
    if a <= 0.003:
        return
    c.save(); c.translate(x, y); c.scale(k, k)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-86, -52, 86, 52), 8, 8)
    c.drawRRect(r, paint('#FFFDF7', a)); c.drawRRect(r, paint(TERRA, 0.85 * a, True, 2.6))
    for j, w in enumerate((126, 104, 118, 66)):
        ln(c, curve(('M', -63, -29 + 19 * j), ('L', -63 + w, -29 + 19 * j), close=False), INK, 4.2, 0.72 * a)
    c.restore()


def along(p, u):
    m = skia.PathMeasure(p, False); r = m.getPosTan(m.getLength() * clamp(u)); q = r[0] if isinstance(r, tuple) else r
    return q.fX, q.fY


def part(p, u0, u1):
    m = skia.PathMeasure(p, False); g = skia.Path(); L = m.getLength(); m.getSegment(L * clamp(u0), L * clamp(u1), g, True); return g


# ---------------- scenes on paper ----------------
def cover(c, t):
    """1 and 2: half measured, half alive; then the machine takes the whole circle"""
    split = CC[0] + (RR + 4) * ease(ramp(t, T2 - 0.5, T2 + 0.5))
    fig = 1 - ramp(t, T2 + 0.15, T2 + 0.7)
    drawn = clamp((t - 0.3) / 2.9)
    out = 1 - ramp(t, T3 - 0.35, T3 + 0.25)
    if out <= 0.003:
        return
    if out < 1:
        c.saveLayerAlpha(skia.Rect.MakeWH(W, H), int(255 * out))
        k = 1 - 0.55 * ease(1 - out); c.translate(CC[0] * (1 - k), 1078 * (1 - k)); c.scale(k, k)
    c.save(); ring_clip(c, *CC, RR); c.drawRect(skia.Rect.MakeWH(W, H), paint('#FDFAF3')); c.restore()
    if fig > 0.003:
        measured_half(c, fig, drawn, split)
    if split < CC[0] + RR:                                    # the living side
        c.save(); ring_clip(c, *CC, RR); c.clipRect(skia.Rect.MakeLTRB(split, 0, W, H))
        c.drawImage(DEEP, 0, 0, LIN); stars(c, t, 1.0, oy=230)
        glow(c, CX, FIG_Y1 - 250, 430, 0.75, GLOW_G)
        gr = skia.Paint(); gr.setShader(skia.GradientShader.MakeLinear([skia.Point(0, FIG_Y1 - 6), skia.Point(0, FIG_Y1 + 80)], [col('#0A2B2E'), col('#061A1D')]))
        c.drawRect(skia.Rect.MakeLTRB(split, FIG_Y1 - 2, W, H), gr)
        person(c, FRONT, CX, FIG_Y1, FIG_K1, 1.0, light=0.86, rim=1.0)
        c.restore()
        c.save(); ring_clip(c, *CC, RR); c.clipRect(skia.Rect.MakeLTRB(0, 0, split, H))
        c.drawLine(0, FIG_Y1 - 2, W, FIG_Y1 - 2, paint(INK, 0.5 * fig, True, 1.4)); c.restore()
        hh = math.sqrt(max(0.0, RR ** 2 - (split - CC[0]) ** 2)); c.drawLine(split, CC[1] - hh, split, CC[1] + hh, paint(GOLD, 0.95, True, 2.6))
    d = ramp(t, T2 + 0.3, T2 + 1.7)
    if d > 0:
        dial(c, 1.0, d)
        sw = 360 * ease(clamp((t - (T2 + 1.5)) / 4.0))
        if 0 < sw < 360:
            x, y = dial_xy(sw, RR - 4); c.drawLine(CC[0], CC[1], x, y, paint(TERRA, 0.85, True, 2.4))
        if sw > 0:
            grahas(c, ramp(t, T2 + 1.5, T2 + 1.7), sw)
            done = [n for n, l in sorted(SKY.items(), key=lambda kv: kv[1]) if l <= sw + 3]
            c.drawCircle(CC[0], CC[1], 116, paint('#FDFAF3')); c.drawCircle(CC[0], CC[1], 116, paint(GOLD, 0.6, True, 1.4))
            v = ramp(t, T2 + 1.5, T2 + 1.8)
            if done and sw < 359.5:
                text(c, done[-1], CC[0], CC[1] - 8, font('dm500', 40), GOLD_DK, v); text(c, f'{SKY[done[-1]]:.2f}\u00b0', CC[0], CC[1] + 46, font('dm500', 50), INK, v)
            elif sw >= 359.5:
                text(c, '360\u00b0', CC[0], CC[1] + 23, font('dm500', 66), INK, v)
    circle_edge(c, 1.0)
    if out < 1:
        c.restore()


HC = (540.0, 1072.0)


def meanings(c, t):
    """3: one house of the chart, and the many things it can be"""
    a = io(t, T3 - 0.05, T4 + 0.25, 0.5, 0.6)
    if a <= 0.003:
        return
    draw = ease(clamp((t - T3) / 1.9)); lit = ramp(t, T3 + 3.7, T3 + 4.4)
    size = 540 - 196 * ease(ramp(t, T3 + 3.3, T3 + 4.5))
    q = ramp(t, T3 + 9.2, T3 + 9.8)
    r = 104
    for k in range(6):
        t0 = T3 + 4.6 + 0.62 * k
        if t < t0 - 0.3:
            continue
        x, y = HOUSE4[k][3]; sx = HC[0] - size / 4; ex = x + (r if x < 540 else -r)
        l_ = skia.Path(); l_.moveTo(sx, HC[1]); l_.cubicTo((sx + ex) / 2, HC[1], (sx + ex) / 2, y, ex, y)
        ln(c, part(l_, 0, ease(clamp((t - t0 + 0.3) / 0.6))), GOLD, 3.2, 0.8 * a)
    put_wash(c, '#FFFDF6', HC[0], HC[1], 460, 460, 0.95 * a * draw, 5, 0.97, size / 356)
    nichart(c, HC[0], HC[1], size, a, draw, lit, 3.6, tag='4')
    for k in range(6):
        t0 = T3 + 4.6 + 0.62 * k
        x, y = HOUSE4[k][3]
        medal(c, k, x, y, r * pop(t, t0) * (1 + 0.035 * q * math.sin(4.2 * t + 1.05 * k)), a * clamp((t - t0) / 0.25), t)


def twins(c, t):
    """4: two babies, one chart, two lives"""
    a = io(t, T4 + 0.15, T5 + 0.2, 0.6, 0.6)
    if a <= 0.003:
        return
    L, Rr = 292.0, 788.0
    ch = ramp(t, T4 + 4.3, T4 + 4.6); dr = ease(clamp((t - (T4 + 4.3)) / 1.6))
    grow = ramp(t, T4 + 7.4, T4 + 8.3)
    say_ = ramp(t, T4 + 11.0, T4 + 11.7)
    up = ease(ch)
    for k, x in enumerate((L, Rr)):
        yb = 1050 + 116 * up
        baby(c, x, yb, 1.42 - 0.22 * up, a * (1 - grow) * ramp(t, T4 + 0.3 + 0.5 * k, T4 + 1.0 + 0.5 * k), t + k, '#F3CE9C' if k == 0 else '#BFD8CB')
        if ch > 0:
            put_wash(c, '#FFFDF6', x, 812, 330, 330, 0.9 * a * ch, 6, 0.95)
            nichart(c, x, 812, 256, a * ch, dr, 0.0, 3.4)
        if grow > 0:
            life(c, k, x, yb, 176 * (0.86 + 0.14 * ease(grow)), a * grow, t)
    if ch > 0:                                                # the same, to the last degree
        for dy in (-13, 13):
            ln(c, curve(('M', 508, 812 + dy), ('L', 572, 812 + dy), close=False), TERRA, 7, a * ramp(t, T4 + 5.8, T4 + 6.3))
    if say_ > 0:                                              # the machine reads the chart, so it says one thing twice
        mx, my = 540.0, 1470.0
        for sgn, x in ((-1, L), (1, Rr)):
            q = skia.Path(); q.moveTo(mx + sgn * 96, my); q.cubicTo(mx + sgn * 150, my, x, my + 6, x, my - 6)
            u = ease(clamp((t - (T4 + 11.4)) / 0.8))
            ln(c, part(q, 0, u), TERRA, 3.0, 0.8 * a)
            slip(c, x, my - 4, 0.6 + 0.4 * ease(clamp((t - (T4 + 11.9)) / 0.5)), a * ramp(t, T4 + 11.9, T4 + 12.3))
        machine(c, mx, my, 214 * (0.8 + 0.2 * ease(say_)), 14 * (t - T4), a * say_)


PY_ = 1104.0
_BOND = skia.Path(); _BOND.moveTo(300, PY_ + 226); _BOND.cubicTo(360, PY_ + 402, 720, PY_ + 402, 780, PY_ + 226)
_WIRE = skia.Path(); _WIRE.moveTo(352, PY_ - 196); _WIRE.cubicTo(430, PY_ - 262, 650, PY_ - 262, 728, PY_ - 196)


def call(c, t):
    """5: one hello on the phone, and she knows"""
    a = io(t, T5 + 3.2, T6 + 2.0, 0.7, 0.3)
    if a <= 0.003:
        return
    w = ramp(t, T5 + 6.8, T5 + 7.6) * (1 - ramp(t, T5 + 11.2, T5 + 12.0))
    if w > 0:                                                 # the phone line, thin
        for j in range(25):
            if j % 2 == 0:
                ln(c, part(_WIRE, j / 25, (j + 0.8) / 25), INK_SOFT, 2.6, 0.6 * a * w)
        for t0, back in ((T5 + 7.3, False), (T5 + 9.0, True)):
            u = clamp((t - t0) / 0.9)
            if 0 < u < 1:
                x, y = along(_WIRE, 1 - u if back else u); c.drawCircle(x, y, 9, paint(TERRA, a))
    for k, (x, hx, sd) in enumerate(((284.0, APRICOT, 3), (796.0, BLUE, 8))):
        u = a * ramp(t, T5 + 3.2 + 0.4 * k, T5 + 3.9 + 0.4 * k)
        if u <= 0.003:
            continue
        c.saveLayerAlpha(skia.Rect.MakeLTRB(x - 262, PY_ - 262, x + 262, PY_ + 262), int(255 * clamp(u)))
        put_wash(c, hx, x, PY_, 484, 484, 1.0, sd, 0.74)
        c.save(); q = skia.Path(); q.addCircle(x, PY_, 214); q.addRect(skia.Rect.MakeLTRB(x - 214, PY_ - 260, x + 214, PY_)); c.clipPath(q, skia.ClipOp.kIntersect, True)
        bust(c, k == 1, x + (-8 if k == 0 else 8), PY_ + 298 + 1.6 * math.sin(1.3 * t + k), 1.47, flip=k == 1); c.restore()
        c.restore()
    b = ease(ramp(t, T5 + 11.2, T5 + 12.6))
    if b > 0:                                                 # what really joins them
        g = part(_BOND, 0.5 - 0.5 * b, 0.5 + 0.5 * b)
        ln(c, g, GOLD_LT, 15, 0.38 * a); ln(c, g, GOLD, 5.0, a)
        for k in range(3):
            v = ((t - T5) * 0.22 + k / 3) % 1.0
            for vv in (v, 1 - v):
                if abs(vv - 0.5) < 0.5 * b:
                    x, y = along(_BOND, vv); c.drawCircle(x, y, 8, paint('#FFF3CF', a)); c.drawCircle(x, y, 8, paint(TERRA, 0.8 * a, True, 2.0))
    h1 = io(t, T5 + 7.0, T5 + 11.3, 0.4, 0.5); h2 = io(t, T5 + 9.6, T5 + 11.3, 0.4, 0.5)
    text(c, '\u201cHello.\u201d', 270, PY_ - 288, font('cg600i', 76), INK, h1 * a)
    text(c, '\u201cWhat happened?\u201d', 770, PY_ - 288, font('cg600i', 72), TERRA, h2 * a)


# ---------------- words ----------------
def say(c, rows, t, t0, t1, y, size=104, step=None, hexc=NIGHT_TXT, key='cg600', gap=0.28, rise=14, last=None, fo=0.4):
    """centred lines that arrive one after another and leave together"""
    step = step or size * 1.07
    out = 1 - ramp(t, t1 - fo, t1)
    for k, s_ in enumerate(rows):
        v = ease(clamp((t - (t0 + gap * k)) / 0.75)); u = v * out
        if u <= 0.003:
            continue
        hx, ky = (last if last and k == len(rows) - 1 else (hexc, key))
        text(c, s_, CX, y + step * k + rise * (1 - v), fit(ky, size, s_, 940), hx, u)


# ---------------- the night scenes ----------------
GY = 1404.0                                   # the hill the person sits on
PK = 1.12                                     # the person's size
PX, PY = 540.0, GY - 6
HEART = (540.0, GY - 190)                     # where the threads meet: the whole person, hidden behind the figure


def hill(c):
    p = curve(('M', -20, GY + 74), ('C', 200, GY + 6, 380, GY - 8, 540, GY - 8), ('C', 700, GY - 8, 880, GY + 6, W + 20, GY + 74), ('L', W + 20, H + 900), ('L', -20, H + 900))
    q = skia.Paint(AntiAlias=True)
    q.setShader(skia.GradientShader.MakeLinear([skia.Point(0, GY), skia.Point(0, GY + 420)], [col('#0C3033'), col('#05181B')]))
    c.drawPath(p, q)
    st = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.0)
    st.setShader(skia.GradientShader.MakeLinear([skia.Point(60, 0), skia.Point(1020, 0)], [col(NIGHT_GOLD, 0.0), col(NIGHT_GOLD, 0.55), col(NIGHT_GOLD, 0.0)]))
    c.drawPath(p, st)


def _threads():
    """about 120 stars, spread evenly over the sky above the person: each will send one thread"""
    x, y = star_xy(ALL, T6 + 6.0)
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
    """6 and 7: the person under the sky, the threads, one whole, the moment"""
    rise = 760 * ease(ramp(t, T8 - 0.75, T8 + 0.6))            # the eye lifts from the person to the sky
    c.drawImage(DEEP, 0, 0, LIN)
    since = t - FLASH
    wave = (HEART[0], HEART[1] + rise, 1500 * ease(clamp(since / 2.8)), 1 - ramp(since, 1.8, 2.8)) if since > 0 else None
    stars(c, t, 1.0, oy=rise * 0.55, wave=wave)
    g = ramp(t, T6 + 4.0, T7 - 1.5)
    lit = ramp(t, FLASH - 0.05, FLASH + 0.12) * (1 - 0.72 * ramp(t, FLASH + 0.3, FLASH + 2.6))
    ta = 1 - ramp(t, T8 - 0.7, T8 - 0.1)
    c.save(); c.translate(0, rise)
    glow(c, *HEART, 460, (0.16 + 0.24 * g) * ta + 0.14, GLOW_G)
    threads(c, t, ta, g, pulse=clamp((t - (T7 + 1.0)) / (FLASH - T7 - 1.0)) if t > T7 + 1.0 else None, lit=lit)
    if since > -0.05:
        k = clamp((since + 0.05) / 0.12); f = k * (1 - ease(clamp(since / 2.6)))
        glow(c, *HEART, 1150 + 800 * ease(clamp(since / 1.2)), 0.85 * f, GLOW_W); glow(c, *HEART, 700, 0.9 * f, GLOW_S)
    ring = ramp(t, T6 + 7.9, T6 + 10.6) * (1 - ramp(t, T7 + 0.4, T7 + 1.4))
    if ring > 0:                                               # you, the astrologer, the grahas, this moment
        sw = 360 * ease(clamp((t - (T6 + 7.9)) / 2.6)); fa = 1 - ramp(t, T7 + 0.4, T7 + 1.4)
        for r_, w_, al in ((478, 3.4, 0.95), (494, 1.5, 0.5)):
            c.drawArc(skia.Rect.MakeLTRB(540 - r_, 1078 - r_, 540 + r_, 1078 + r_), -90, sw, False, paint(NIGHT_GOLD, al * fa, True, w_))
        for k, n in enumerate(sorted(SKY, key=SKY.get)):       # the nine grahas on that circle
            an = math.radians(-90 + SKY[n])
            if SKY[n] <= sw:
                x, y = 540 + 478 * math.cos(an), 1078 + 478 * math.sin(an)
                glow(c, x, y, 44, 0.9 * fa); c.drawCircle(x, y, 9, paint('#FFF0C8', fa))
    hill(c)
    glow(c, *HEART, 340, 0.20 + 0.26 * g + 0.22 * lit, GLOW_G)
    person(c, FRONT, PX, PY, PK, light=0.70 + 0.16 * g + 0.14 * lit, rim=0.8 + 0.2 * max(g, lit), dy=2.0 * math.sin(t * 1.1))
    c.restore()


# ---------------- the small disc inside the sky ----------------
def machine(c, x, y, s, turn, a, name=1.0):
    """the machine: an exact disc that turns, with its name in the middle"""
    if a <= 0.003:
        return
    p = skia.Paint(AntiAlias=True); p.setAlphaf(clamp(a))
    c.save(); c.translate(x, y); c.rotate(turn); c.drawImageRect(DIAL_IMG, skia.Rect.MakeLTRB(-s / 2, -s / 2, s / 2, s / 2), LIN, p); c.restore()
    if name > 0.003:
        k = s / 860
        c.drawCircle(x, y, 132 * k, paint('#FDFAF3', a * name)); c.drawCircle(x, y, 132 * k, paint(TERRA, a * name, True, max(1.0, 5 * k)))
        f = font('dm500', 128 * k); text(c, 'AI', x, y + 45 * k, f, INK, a * name)


def _dial_image():
    s = skia.Surface(860, 860); c = s.getCanvas(); c.clear(skia.Color4f(0, 0, 0, 0))
    c0 = (430.0, 430.0)
    c.drawCircle(430, 430, RR, paint('#FDFAF3')); dial(c, 1.0, 1.0, c0=c0)
    for r in (230, 150):
        c.drawCircle(430, 430, r, paint(GOLD, 0.6, True, 1.8))
    for n, lon in SKY.items():
        x, y = dial_xy(lon, GR_R, c0)
        c.drawLine(430, 430, x, y, paint(TERRA, 0.45, True, 2.0)); c.drawCircle(x, y, 13, paint(TERRA))
    circle_edge(c, 1.0, c0)
    return s.makeImageSnapshot().withDefaultMipmaps()


DIAL_IMG = _dial_image()


def inside(c, t):
    """8: the machine, whole and exact, is one small disc in the sky it sits inside"""
    u = ease(clamp((t - (T8 + 1.6)) / (T9 - T8 - 2.2)))
    c.drawImage(DEEP, 0, 0, LIN)
    stars(c, t, 1.0, zoom=0.60 ** u, oy=760 * 0.55 * (1 - 0.35 * u), river=1.0 + 0.6 * u)
    a = ramp(t, T8 + 0.6, T8 + 1.3)
    if a > 0.003:
        k = 0.92 * (0.042 ** (u ** 1.05)); cy = 1090.0
        glow(c, CX, cy, 520 * k + 30, 0.6 * a, GLOW_G)
        machine(c, CX, cy, 860 * k, -5 * (t - T8), a)


# ---------------- the still water ----------------
HZ = 1120                                     # the waterline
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
_tint = np.array([6, 34, 38], float)
_DK = (np.repeat(np.repeat(_dk[..., None], W, 1), 3, 2) * 255).astype(np.uint8)
_ADD = (np.repeat(np.repeat((1 - _dk)[..., None], W, 1), 3, 2) * _tint).astype(np.uint8)
SKYSURF = skia.Surface(W, H)


def rough_at(t):
    """how stirred the water is: a little, then a lot, then not at all"""
    r = 0.16 + 0.84 * ease(ramp(t, T9 + 4.2, T9 + 5.2))
    return r * (1 - ease(clamp((t - (T9 + 7.8)) / 2.6))) ** 1.5


def slab(c, x0, x1, a=1.0):
    """the low stone they sit on"""
    y = HZ
    p = curve(('M', x0, y), ('C', x0 + 40, y - 13, x0 + 110, y - 15, (x0 + x1) / 2, y - 15), ('C', x1 - 110, y - 15, x1 - 40, y - 13, x1, y))
    c.drawPath(p, paint('#0B2B2E', a))
    st = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.8)
    st.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x1, 0)], [col(NIGHT_GOLD, 0), col(NIGHT_GOLD, 0.6 * a), col(NIGHT_GOLD, 0)]))
    c.drawPath(p, st)


def _moon():
    n = 440
    y, x = np.mgrid[0:n, 0:n].astype(np.float32); x = (x - n / 2) / (n / 2); y = (y - n / 2) / (n / 2)
    r = np.sqrt(x * x + y * y)
    m = noise(n, n, (4, 8, 16, 34), 77)
    rgb = rgb_of('#FBE3AC')[None, None] * (1 - 0.13 * (m[..., None] > 0.56) * np.clip((m[..., None] - 0.56) * 6, 0, 1)) * (1.03 - 0.10 * r[..., None] ** 2)
    return sprite(rgb, np.clip((0.985 - r) / 0.012, 0, 1))


MOON = _moon(); MR = 176.0; MC = (540.0, HZ - 214.0)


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
        c.drawPath(q, paint('#FFE3A8', 0.20 * a, True, 9)); c.drawPath(q, paint('#FFF4DA', 0.98 * a, True, 2.4))
    c.restore()


_ARC = skia.Path(); _ARC.moveTo(264, HZ - 318); _ARC.cubicTo(350, HZ - 474, 730, HZ - 474, 816, HZ - 318)
PICK = 5                                      # the meaning that is yours, in this film: peace of mind


def water(c, t):
    """9 and 10: stirred water, still water; then two people under the same sky"""
    warm = ramp(t, T10 - 1.4, T10 + 3.4)
    two = ramp(t, T10 - 0.4, T10 + 0.6)
    s = SKYSURF.getCanvas()
    s.drawImage(LATE, 0, 0, LIN)
    if warm > 0.003:
        p = skia.Paint(); p.setAlphaf(warm); s.drawImage(DAWN, 0, 0, LIN, p)
    stars(s, t, 1.0 - 0.45 * warm, oy=-60, ymax=HZ - 12, river=0.8 * (1 - 0.7 * warm), halo=1 - 0.8 * warm)
    if two < 0.997:
        one = 1 - two
        glow(s, *MC, 470, 0.62 * one, GLOW_G)
        p = skia.Paint(AntiAlias=True); p.setAlphaf(one); s.drawImageRect(MOON, skia.Rect.MakeLTRB(MC[0] - MR, MC[1] - MR, MC[0] + MR, MC[1] + MR), LIN, p)
        slab(s, 250, 830, one)
        person(s, FRONT, CX, HZ - 13, 0.94, one, light=0.80, rim=1.0)
    if two > 0.003:
        link = ease(ramp(t, T10 + 1.4, T10 + 3.0))
        glow(s, CX, HZ - 40, 520, 0.42 * two * (0.4 + 0.6 * warm), GLOW_G)
        slab(s, 104, 976, two)
        far = ramp(t, T11 - 0.5, T11 + 0.1)
        if link > 0.003:                                    # one thread, from one to the other, through the sky
            g = part(_ARC, 0.5 - 0.5 * link, 0.5 + 0.5 * link)
            s.drawPath(g, paint('#FFE7B0', 0.26 * two, True, 11)); s.drawPath(g, paint('#FFF6DD', 0.98 * two, True, 3.0))
            for k in range(2):                              # a light going each way along it, with a short tail
                for sgn in (1, -1):
                    for j in range(16):
                        v = ((t - T10) * 0.20 + k / 2.0 - 0.0055 * j) % 1.0
                        v = v if sgn > 0 else 1 - v
                        if abs(v - 0.5) < 0.5 * link:
                            x, y = along(_ARC, v); s.drawCircle(x, y, 5.0 * (1 - j / 17), paint('#FFFBEF', two * (1 - j / 16) ** 1.5))
                            if j == 0:
                                glow(s, x, y, 24, 0.45 * two)
        person(s, SIDE_A, 246, HZ - 13, 0.90, two, light=0.88, rim=1.0)
        person(s, SIDE_B, 834, HZ - 13, 0.90, two, light=0.88, rim=1.0, flip=True, cloth='#2B7275', shawl=APRICOT)
        ch = ease(ramp(t, T10 + 6.2, T10 + 7.3))
        ca = two * ramp(t, T10 + 0.7, T10 + 1.6) * (1 - ch * (1 - far))
        small_chart(s, CX, HZ - 118, 112, ca, t)
        for k in range(6):                                  # every meaning is there; one of them is yours
            u = pop(t, T10 + 4.4 + 0.13 * k, 0.6)
            if u <= 0 or far >= 1:
                continue
            x, y = along(_ARC, 0.07 + 0.172 * k)
            if k == PICK:
                x += (540 - x) * ch; y += (HZ - 214 - y) * ch
                glow(s, x, y, 230, 0.8 * ch * (1 - far), GLOW_S)
                medal(s, k, x, y, (52 + 56 * ch) * u, 1 - far, t, label=False, ring='#FFF1C9', back=True)
                text(s, 'Peace of mind', CX, HZ - 50, font('cg600', 52), '#1F3A38', ch * (1 - far))
            else:
                medal(s, k, x, y, 52 * u * (1 - 0.35 * ch), (1 - ch) * (1 - far), t, label=False, ring='#FFF1C9', back=True)
    arr = SKYSURF.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
    ref, shade = reflect(arr[:HZ, :, :3], t, rough_at(t))
    ref = cv2.add(cv2.multiply(ref, _DK, scale=1 / 255.0), _ADD)
    if shade is not None:                                   # the light and dark faces of each ripple
        sh = cv2.resize(np.clip(shade * 12 * np.minimum(_near * 2.2, 1.0), -26, 26).astype(np.float32), (W, H - HZ), interpolation=cv2.INTER_LINEAR)
        ref = np.clip(ref.astype(np.int16) + sh[..., None].astype(np.int16), 0, 255).astype(np.uint8)
    frame = arr.copy(); frame[HZ:, :, :3] = ref; frame[..., 3] = 255
    c.drawImage(skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType), 0, 0)
    lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.5)
    lp.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(W, 0)], [col('#FFF0CC', 0.12), col('#FFF0CC', 0.5), col('#FFF0CC', 0.12)]))
    c.drawLine(0, HZ + 0.5, W, HZ + 0.5, lp)


# ---------------- everything that is written ----------------
D1 = deva('\u092a\u094d\u0930\u093e\u0924\u093f\u092d\u093e\u0926\u094d\u0935\u093e \u0938\u0930\u094d\u0935\u092e\u094d', 70, NIGHT_TXT)
G = (NIGHT_GOLD, 'cg600i'); R_ = (TERRA, 'cg600i')


def words(c, t):
    a = 1 - ramp(t, T2 - 0.5, T2 - 0.05)
    if t < T2:
        spaced(c, 'AI AND ASTROLOGY', CX, 282, font('dm500', 30), GOLD_DK, a, 6.5)
        say(c, ['Why AI can never', 'replace a human', 'astrologer'], t, -1.6, T2, 408, 124, 118, INK, gap=0.12)
        text(c, 'Pratibha: the flash of intuition', CX, 1592, font('cg500i', 56), GOLD_DK, a)
    say(c, ['AI is very good', 'at one part.'], t, T2 + 0.3, T2 + 3.3, 372, 116, 118, INK)
    say(c, ['It works out your chart', 'to the exact degree.'], t, T2 + 3.4, T3 + 0.1, 372, 108, 114, INK, last=R_)
    text(c, 'The sky over Toronto, 25 December 2026, 6:30 PM', CX, 1580, font('dm400', 33), INK_SOFT, io(t, T2 + 2.4, T3 - 0.1))
    say(c, ['Each part of a chart', 'has many meanings.'], t, T3 + 0.4, T3 + 3.5, 332, 112, 116, INK)
    say(c, ['The 4th house', 'can be any of these.'], t, T3 + 3.6, T3 + 9.0, 332, 112, 116, INK)
    say(c, ['Which one is it', 'for you, today?'], t, T3 + 9.1, T4 + 0.1, 332, 118, 122, INK, last=R_)
    say(c, ['Two babies, born in', 'the same minute, in', 'the same hospital.'], t, T4 + 0.4, T4 + 4.1, 330, 106, None, INK)
    say(c, ['They have the', 'same birth chart.'], t, T4 + 4.2, T4 + 7.2, 372, 116, None, INK, last=R_)
    say(c, ['They will live two', 'very different lives.'], t, T4 + 7.3, T4 + 10.6, 372, 114, None, INK)
    say(c, ['From the chart alone,', 'AI has to tell them', 'the same thing.'], t, T4 + 10.7, T5 + 0.1, 330, 106, None, INK, last=R_)
    say(c, ['So how does a true', 'astrologer know?'], t, T5 + 0.3, T5 + 3.2, 372, 116, None, INK)
    say(c, ['The way your', 'mother knows.'], t, T5 + 3.4, T5 + 6.6, 372, 120, None, INK, last=R_)
    say(c, ['You say one word.', 'She hears all of it.'], t, T5 + 6.7, T5 + 11.0, 372, 114, None, INK)
    say(c, ['She knows, because', 'she is connected to you.'], t, T5 + 11.1, T6 + 1.2, 372, 110, None, INK, last=R_)


def night_words(c, t):
    say(c, ['That is intuition.'], t, T6 + 1.0, T6 + 3.9, 430, 126, None, last=G)
    text(c, 'In Sanskrit, pratibha: a flash of knowing', CX, 520, fit('cg500i', 54, 'In Sanskrit, pratibha: a flash of knowing', 900), NIGHT_TXT, io(t, T6 + 1.7, T6 + 3.9, 0.6, 0.4))
    say(c, ['It comes from being', 'connected', 'to the whole.'], t, T6 + 4.0, T6 + 7.7, 330, 110, last=G)
    say(c, ['You, the astrologer,', 'the grahas, this moment:', 'all one whole.'], t, T6 + 7.8, T7 + 0.1, 322, 104, last=G)
    say(c, ['In that moment,', 'the whole universe', 'does the calculation.'], t, T7 + 0.3, FLASH + 0.2, 330, 110, fo=0.3)
    say(c, ['And the answer', 'is given.'], t, FLASH + 0.7, T8 - 0.25, 372, 122, last=G)
    u = io(t, FLASH + 1.5, T8 - 0.25, 0.8, 0.4)
    if u > 0.003:
        draw_deva(c, D1, 1540, u)
        text(c, 'From the flash of intuition, everything is known.', CX, 1612, fit('cg500i', 52, 'From the flash of intuition, everything is known.', 920), NIGHT_GOLD, u)
        text(c, 'Yoga Sutra 3.33', CX, 1668, font('dm400', 31), NIGHT_SOFT, u)
    say(c, ['AI is one small machine', 'inside that universe.'], t, T8 + 0.5, T8 + 4.6, 372, 108)
    say(c, ['A part can never', 'out-calculate', 'the whole.'], t, T8 + 4.7, T9 - 0.1, 330, 112, last=G)
    say(c, ['This gift asks for a', 'spiritual, disciplined,', 'contented life.'], t, T9 + 0.4, T9 + 4.3, 330, 108)
    say(c, ['In a restless mind,', 'the moon breaks', 'into pieces.'], t, T9 + 4.4, T9 + 8.0, 330, 108)
    say(c, ['A still mind shows', 'the whole moon.'], t, T9 + 8.1, T9 + 11.7, 372, 114, last=G)
    say(c, ['Parashara asks for both:', 'skill in calculation, and', 'mastery over the senses.'], t, T9 + 11.8, T10 + 0.1, 322, 100, last=G)
    text(c, 'Brihat Parashara Hora Shastra 27.39', CX, 610, font('dm400', 32), NIGHT_SOFT, io(t, T9 + 12.6, T10 + 0.1, 0.6, 0.4))
    say(c, ['When they read for you,', 'you are part of', 'that whole too.'], t, T10 + 0.5, T10 + 4.2, 322, 106, last=G)
    say(c, ['They feel which', 'meaning is yours.'], t, T10 + 4.3, T10 + 8.2, 372, 116, last=G)
    say(c, ['AI answers what you type.'], t, T10 + 8.4, T11 + 0.1, 330, 98)
    say(c, ['A human hears', 'what you could not say.'], t, T10 + 10.4, T11 + 0.1, 452, 106, last=G)


SURF = skia.Surface(W, H)
CLOSE_C = (540.0, 1074.0); CLOSE_R = 418.0
OPEN_C = (540.0, PY_ + 358)


def end_card(c, t):
    a = ramp(t, T12 - 0.05, T12 + 0.5)
    if a <= 0.003:
        return
    s = 156 / B.MARK.height(); p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
    c.save(); c.translate(CX, 690); c.scale(s, s); c.drawImage(B.MARK, -B.MARK.width() / 2, -B.MARK.height() / 2, LIN, p); c.restore()
    text(c, 'sutram.ca', CX, 932, font('cg600', 132), INK, a); B.rule(c, 1004, a, 130)
    text(c, 'Free Sunday Letter', CX, 1116, font('cg600', 88), INK, a); text(c, 'Link in bio', CX, 1208, font('cg500i', 68), GOLD_DK, a)


def asker(c, t):
    """the question itself: a true astrologer, sitting quietly on the page"""
    a = io(t, T5 + 0.3, T5 + 3.5, 0.7, 0.5)
    if a > 0.003:
        put_wash(c, APRICOT, CX, 1080, 700, 700, a * 0.9, 21, 0.60); person(c, FRONT, CX, 1330, 1.42, a, light=1.0, rim=0.0, dy=2 * math.sin(1.2 * t))


def render(t):
    c = SURF.getCanvas()
    if t < T6 + 2.2 or t > T11 - 0.05:
        c.drawImage(PAPER, 0, 0)
    if t < T6 + 2.2:
        if t < T3 + 0.3:
            cover(c, t)
        meanings(c, t); twins(c, t); asker(c, t); call(c, t); words(c, t)
    if t >= T6 and t < T12 + 0.5:
        r = 2000.0; cx_, cy_ = OPEN_C
        if t < T6 + 2.4:
            r = 1900 * ease(clamp((t - T6) / 2.1)) ** 1.35
        if t > T11:
            k = ease(clamp((t - T11) / 1.6)); r = 1560 + (CLOSE_R - 1560) * k ** 0.62; cx_, cy_ = CLOSE_C
        c.save()
        if r < 1890:
            ring_clip(c, cx_, cy_, r)
        if t < T8 + 0.6:
            night(c, t)
        elif t < T9 - 0.5:
            inside(c, t)
        else:
            water(c, t)
            if t < T9 + 0.4:                                  # the sky with the small disc melts into the water scene
                p = skia.Paint(); p.setAlphaf(1 - ease(ramp(t, T9 - 0.5, T9 + 0.4))); c.drawImage(_tmp(t), 0, 0, LIN, p)
        scrim(c, 1.0); night_words(c, t)
        c.restore()
        if r < 1890:
            c.drawCircle(cx_, cy_, r, paint(GOLD, 0.95, True, 3.0)); c.drawCircle(cx_, cy_, r + 14, paint(GOLD, 0.45, True, 1.4))
    if t > T11:
        say(c, ['AI reads the chart.'], t, T11 + 0.9, T12 + 0.1, 372, 120, None, INK, fo=0.4)
        say(c, ['A human reads you.'], t, T11 + 2.0, T12 + 0.1, 504, 128, None, TERRA, 'cg600i', fo=0.4)
        f = ramp(t, T12 - 0.35, T12 + 0.15)
        if f > 0:
            q = skia.Paint(); q.setAlphaf(f); c.drawImage(PAPER, 0, 0, LIN, q)
        end_card(c, t)
    fo = ramp(t, TOTAL - 0.35, TOTAL)
    if fo > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), paint(IVORY, fo))
    return SURF.makeImageSnapshot()


_T2 = skia.Surface(W, H)


def _tmp(t):
    c = _T2.getCanvas(); inside(c, t); return _T2.makeImageSnapshot()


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
    if k == 'stills':
        stills(sys.argv[2:])
    elif k == 'sheet':
        sheet(sys.argv[3:], sys.argv[2])
    elif k == 'encode':
        encode(float(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
    elif k == 'total':
        print(TOTAL)
