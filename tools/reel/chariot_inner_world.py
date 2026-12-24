"""Sutram Reel: "Who is driving you?" Arjuna's chariot taken apart, one piece at a time, and put back together.

Asked by Sumant, Tue 1 Dec 2026 6:42 PM: "create a just one post animation of chariot, break it down like how you would
make a 3D and put it together, and tell which one is self, which one is Atman, which one is mind, which one is
intellect, and which one is observer, and which one is ego. So that in one picture, through famous Mahabharata ... the
whole psychological structure inside becomes clear." He picked the reading the same evening: Krishna is the Atman, the
observer who guides; his grip on the reins is the intellect; Arjuna is the I; the chariot is the body, the horses the
senses, the reins the mind, the road the world.

Two 3D builds were stopped on 1 Dec ("very mediocre animation"; "the text at the bottom is really small, quick";
"When you take it apart, show one by one"; the order, apart and then back together with the light last, "is nice").
On Sun 6 Dec 2026 11:18 AM he asked for it again: "Sankhya video got really good response ... make sure that, like how
Sankhya video was made. The chariot video that was pending ... Make it as per the latest instructions."

So this one is drawn flat, in the Samkhya Reel's look (tools/reel/samkhya_map_of_reality.py): cream, one idea a scene,
large words held long. The picture is cut paper: flat shapes with a cream edge between them. Each piece wears the colour
its layer had in that Reel: body tan, senses green, mind blue, the I terracotta, intellect lavender, the seer gold. The
pieces come one at a time, then the picture is put together from the ground up, the light last.

Version 2, Sun 6 Dec 2026 1:04 PM, from his notes on the first cut ("excellent job. Everything is perfect. Couple of
changes though"): the cover says what the picture is, the psychological structure of a human being; the mind and the
intellect are told apart (the mind gathers, feels and asks, the intellect knows, weighs and decides); the I now comes
after the intellect, and the scene shows how it comes to own the chariot (it puts I and my on what the others do); the
Self scene says what it is, how it guides (by its light, through the intellect) and whom (the I that stops and asks);
the closing line is his: "Understand your psychological pattern."

Twelve scenes, 97 seconds. Sources, opened before use (the 1 Dec list in plan/state.json chariot.sources):
- Katha Upanishad 1.3.3-4 (the Self the lord of the chariot, the body the chariot, the intellect the driver, the mind
  the reins, the senses the horses, their objects the roads), 1.3.5-6 (unruly and good horses), 1.3.10-11 (the ladder);
  Paramananda 1919.
- Bhagavad Gita 1.21 ("Place my chariot"), 1.24 (Krishna drives the chariot between the armies), 2.7 (Arjuna asks to
  be taught), 3.27 ("I am the doer"), 10.10 to 11 (He gives the yoga of understanding; the lamp of wisdom in the heart),
  13.22 (the looker-on), 18.61 (the Lord dwells in the hearts); Swarupananda 1909.
- Samkhya Karika 22 to 27 for the names manas, ahamkara and buddhi (as in the Samkhya Reel): 22 the I comes from the
  intellect, 23 the intellect is what determines, 24 the I, 27 the mind.
- Brihat Jataka 2.1 (the Sun the soul, the Moon the mind). The intellect as Mercury and Jupiter and the body as the
  rising sign are Sutram's teaching map (The Thread plan, 26 Oct) and are labelled so.
The Katha has the intellect drive and the Self ride. The Mahabharata seats Krishna in the driver's place. This picture
joins the two, as Sumant picked: the witness sits in front and his hands on the reins are the intellect. The caption
says so. Five horses, one for each sense; paintings of the scene usually show four. No chart of any person and no engine value.

    python3 tools/reel/chariot_inner_world.py stills 3 9 16 ...   look at every still at full size first
    python3 tools/reel/chariot_inner_world.py build              scenes, concat, drone, mux into posts/<ID>/
"""
import math, os, shutil, subprocess, sys
import skia

W, H, FPS = 1080, 1920, 30
MX, TW = 96, 888

BG = (246, 240, 228)
BGH = '#F6F0E4'
NAVY, SLATE, WARM = '#1E2A44', '#4E586C', '#756E61'
TERRA, TERRA_DK, ORANGE_DK = '#C2603E', '#8E3F22', '#C8552A'
GOLD, GOLD_LT, BRASS = '#D9A441', '#F6E3B0', '#A9813A'
TEAL, PEACOCK = '#3E7C7A', '#2F5F8A'


def mixhex(h1, h2, u):
    a = [int(h1.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    b = [int(h2.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    return '#' + ''.join(f'{int(round(x + (y - x) * u)):02X}' for x, y in zip(a, b))


# each layer in three tones; pale and mid are the fill and border it had in the Samkhya Reel
L_BODY = dict(pale='#EDE3D0', mid='#A08A64', dark=mixhex('#A08A64', NAVY, 0.34))
L_SENSE = dict(pale='#E3EADF', mid='#5E8A6A', dark=mixhex('#5E8A6A', NAVY, 0.42))
L_MIND = dict(pale='#E2EAF1', mid='#6F8FB0', dark=mixhex('#6F8FB0', NAVY, 0.4))
L_I = dict(pale='#FBE6D5', mid='#C2603E', dark='#8E3F22')
L_INT = dict(pale='#ECE6F6', mid='#7E72B8', dark=mixhex('#7E72B8', NAVY, 0.4))
L_SELF = dict(pale='#FBF1D6', mid='#D6A848', dark='#9C7730')

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ID = 'chariot-inner-world'
FD = os.path.join(REPO, 'assets', 'fonts') + '/'
WORK = f'/tmp/reel/{ID}-flat'
TF = {
    'fr600': skia.Typeface.MakeFromFile(FD + 'fraunces-latin-600-normal.ttf'),
    'fr500i': skia.Typeface.MakeFromFile(FD + 'fraunces-latin-500-italic.ttf'),
    'fr400i': skia.Typeface.MakeFromFile(FD + 'fraunces-latin-400-italic.ttf'),
    'in400': skia.Typeface.MakeFromFile(FD + 'Inter-Regular.otf'),
    'in500': skia.Typeface.MakeFromFile(FD + 'Inter-Medium.otf'),
}
assert all(TF.values())
_fonts = {}


def font(key, size):
    k = (key, size)
    if k not in _fonts:
        f = skia.Font(TF[key], size)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        f.setSubpixel(True)
        _fonts[k] = f
    return _fonts[k]


def col(hexc, a=1.0):
    h = hexc.lstrip('#')
    return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(round(255 * max(0.0, min(1.0, a)))))


def paint(hexc, a=1.0, stroke=False, width=0.0, dash=None, phase=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setColor(col(hexc, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(width)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    if dash:
        p.setPathEffect(skia.DashPathEffect.Make(dash, phase))
    return p


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ramp(t, t0, t1):
    if t1 <= t0:
        return 1.0 if t >= t1 else 0.0
    return ease((t - t0) / (t1 - t0))


def lerp(a, b, u):
    return a + (b - a) * u


from noperiods import tidy


def text(c, s, x, y, f, hexc, a=1.0, align='left'):
    s = tidy(s)      # Sumant, 24 Dec 2026: no periods in any video or post
    if a <= 0.003:
        return
    w = f.measureText(s)
    if align == 'center':
        x -= w / 2
    elif align == 'right':
        x -= w
    c.drawString(s, x, y, f, paint(hexc, a))


def wrap(s, f, maxw):
    lines, cur = [], ''
    for w_ in s.split():
        t_ = (cur + ' ' + w_).strip()
        if not cur or f.measureText(t_) <= maxw:
            cur = t_
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def block(c, s, x, y, f, hexc, a, lh, maxw=TW, align='left'):
    ls = list(s) if isinstance(s, (list, tuple)) else wrap(s, f, maxw)      # a list is already broken into lines
    for i, ln in enumerate(ls):
        text(c, ln, x, y + i * lh, f, hexc, a, align)
    return y + (len(ls) - 1) * lh


# ---------------- scene timing: one idea a scene, words held long ----------------
S = [(0, 5), (5, 11.5), (11.5, 17.5), (17.5, 23.5), (23.5, 31.5), (31.5, 42), (42, 52.5), (52.5, 65), (65, 75), (75, 84), (84, 91.5), (91.5, 97)]
TOTAL = 97.0
SOLO = {2: 'car', 3: 'horses', 4: 'reins', 5: 'grip', 6: 'arjuna', 7: 'self'}
NAMES = {'car': ('Body', 'sharira'), 'horses': ('Senses', 'indriya'), 'reins': ('Mind', 'manas'),
         'arjuna': ('The I', 'ahamkara'), 'grip': ('Intellect', 'buddhi'), 'self': ('The Self', 'Atman')}


def sa(t, i, delay=0.0, out=None):
    s0, s1 = S[i]
    if out is not None:
        s1 = out
    if t < s0 or t >= s1:
        return 0.0
    a = ramp(t, s0 + 0.15 + delay, s0 + 1.0 + delay) if i else 1.0      # the cover is whole from the first frame
    if i < len(S) - 1 or out is not None:
        a *= 1 - ramp(t, s1 - 0.6, s1)
    return a


def slide(t, i, delay=0.0):
    s0, _ = S[i]
    if i == 0:
        return 0.0
    return 24 * (1 - ramp(t, s0 + 0.15 + delay, s0 + 1.1 + delay))


def head(c, t, i, s, y=330, delay=0.0):
    return block(c, s, MX, y + slide(t, i, delay), font('fr500i', 76), NAVY, sa(t, i, delay), 88)


def body(c, t, i, s, y, delay=0.0, hexc=SLATE, out=None):
    return block(c, s, MX, y + slide(t, i, delay), font('in400', 44), hexc, sa(t, i, delay, out), 60)


def source(c, t, i, s, delay=2.0, right=False):
    text(c, s, W - MX if right else MX, 1508, font('in400', 28), WARM, sa(t, i, delay) * 0.95, 'right' if right else 'left')


# ---------------- cut paper ----------------
def tone(hexc, ghost=False):
    """a colour as it is, or as a faint warm grey when the piece is only a ghost of itself"""
    if not ghost:
        return hexc
    h = hexc.lstrip('#')
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255
    return mixhex(BGH, WARM, 0.07 + 0.25 * (1 - lum))


def rot_pt(p, deg, piv):
    a = math.radians(deg)
    ca, sn = math.cos(a), math.sin(a)
    x, y = p[0] - piv[0], p[1] - piv[1]
    return (piv[0] + x * ca - y * sn, piv[1] + x * sn + y * ca)


def cubic_pt(P, u):
    v = 1 - u
    return tuple(v * v * v * P[0][i] + 3 * v * v * u * P[1][i] + 3 * v * u * u * P[2][i] + u * u * u * P[3][i] for i in (0, 1))


class Cut:
    """one piece of cut paper: shapes filled in one colour, with a cream edge that parts it from what lies behind"""

    def __init__(self):
        self.ps = []

    def add(self, p):
        self.ps.append(p)
        return self

    def circle(self, x, y, r):
        p = skia.Path()
        p.addCircle(x, y, r)
        return self.add(p)

    def rrect(self, l, t, r, b, rad):
        p = skia.Path()
        p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, t, r, b), rad, rad))
        return self.add(p)

    def cap(self, p0, p1, r0, r1):
        """a limb: two circles and the straight sides between them"""
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        d = math.hypot(dx, dy) or 1e-6
        nx, ny = -dy / d, dx / d
        q = skia.Path()
        q.moveTo(p0[0] + nx * r0, p0[1] + ny * r0)
        q.lineTo(p1[0] + nx * r1, p1[1] + ny * r1)
        q.lineTo(p1[0] - nx * r1, p1[1] - ny * r1)
        q.lineTo(p0[0] - nx * r0, p0[1] - ny * r0)
        q.close()
        self.circle(p0[0], p0[1], r0)
        self.circle(p1[0], p1[1], r1)
        return self.add(q)

    def draw(self, c, hexc, edge=4.0):
        if edge > 0:
            hp = paint(BGH, 1.0, True, edge * 2)
            for p in self.ps:
                c.drawPath(p, hp)
        fp = paint(hexc)
        for p in self.ps:
            c.drawPath(p, fp)


def with_alpha(c, a, fn):
    """draw a whole piece at one opacity, so its overlapping shapes do not show through each other"""
    if a <= 0.003:
        return
    if a < 0.999:
        c.saveLayerAlpha(None, int(round(255 * clamp(a))))
        fn()
        c.restore()
    else:
        fn()


def ik(A, F, l1, l2, bend):
    """a two-bone leg from A to F; bend +1 puts the joint forward, -1 behind"""
    dx, dy = F[0] - A[0], F[1] - A[1]
    d = math.hypot(dx, dy) or 1e-6
    dm = min(d, l1 + l2 - 0.6)
    ux, uy = dx / d, dy / d
    F = (A[0] + ux * dm, A[1] + uy * dm)
    ca = clamp((l1 * l1 + dm * dm - l2 * l2) / (2 * l1 * dm), -1, 1)
    th = math.atan2(uy, ux) - bend * math.acos(ca)
    return (A[0] + l1 * math.cos(th), A[1] + l1 * math.sin(th)), F


# ---------------- the pieces, drawn where they sit in the whole picture ----------------
GY = 1360                                  # the ground
WX, WY, WR = 292, 1250, 110                # the wheel
ARJ = (236, 1204)                          # Arjuna's feet
KRI = (426, 1148)                          # Krishna's seat
FS = 1.1                                   # the two riders' size
KLEAN = 4.0                                # the driver leans to his work
HX, HS = 690, 0.9                          # the nearest horse
HSTEP = (28, -9)                           # each horse beyond it stands ahead and a little higher
DEPTH = (0.0, 0.2, 0.36, 0.5, 0.62)        # and is cut from paler paper
HPIV = (-80, -150)
BIT = (163, -247)


def kpt(p, at=KRI, s=FS):
    """a point on Krishna, in the picture"""
    x, y = rot_pt(p, KLEAN, (0, 0))
    return (at[0] + s * x, at[1] + s * y)


def hand_pt(wob=0.0):
    p = kpt((79, -85))
    return rot_pt(p, wob, (WX, GY)) if wob else p


def light(c, x, y, r, a, t, glow=1.0):
    """the seer: a steady light with a soft, slow breathing halo (as in the Samkhya Reel)"""
    if a <= 0.003:
        return
    br = 1 + 0.05 * math.sin(t * 1.6)
    R = r * 3.6 * glow * br
    sh = skia.GradientShader.MakeRadial((x, y), R, [col('#FFF4D2', 0.95 * a), col(GOLD_LT, 0.45 * a), col(GOLD_LT, 0.0)], [0.0, 0.45, 1.0])
    p = skia.Paint(AntiAlias=True)
    p.setShader(sh)
    c.drawCircle(x, y, R, p)
    c.drawCircle(x, y, r * 1.34, paint('#FFFFFF', 0.55 * a, True, 2))
    core = skia.GradientShader.MakeRadial((x - r * 0.25, y - r * 0.25), r * 1.2, [col('#FFFFFF', a), col('#FFE9A8', a)], [0.0, 1.0])
    p2 = skia.Paint(AntiAlias=True)
    p2.setShader(core)
    c.drawCircle(x, y, r, p2)


def road(c, t, ghost=False, dist=0.0, grow=1.0, x0=40, x1=1040, dots=True):
    """the road: the world of things the senses run toward"""
    xe = lerp(x0, x1, grow)
    ln = tone(L_BODY['mid'], ghost)
    c.drawLine(x0, GY, xe, GY, paint(ln, 1, True, 3.5))
    ph = dist % 118
    x = x0 + 118 - ph
    while x < xe:
        c.drawLine(max(x0, x), GY + 24, min(xe, x + 46), GY + 24, paint(ln, 0.5, True, 3))
        x += 118
    if not dots:
        return
    ph2 = dist % 236
    x = x0 + 236 - ph2
    while x < xe:
        if x > x0 + 6:
            c.drawCircle(x, GY + 50, 4, paint(ln, 0.4))
        x += 236


def wheel(c, t, ghost, spin):
    dk, md, br = tone(L_BODY['dark'], ghost), tone(L_BODY['mid'], ghost), tone(BRASS, ghost)
    c.drawCircle(WX, WY, WR + 4, paint(BGH))
    c.drawCircle(WX, WY, WR, paint(tone('#FBF6EA', ghost)))
    for k in range(12):
        th = spin + k * math.pi / 6
        c.drawLine(WX + 20 * math.cos(th), WY + 20 * math.sin(th), WX + (WR - 12) * math.cos(th), WY + (WR - 12) * math.sin(th),
                   paint(md, 1, True, 5))
    c.drawCircle(WX, WY, WR - 7, paint(dk, 1, True, 14))
    c.drawCircle(WX, WY, WR - 25, paint(md, 1, True, 2.5))
    c.drawCircle(WX, WY, 27, paint(BGH))
    c.drawCircle(WX, WY, 23, paint(br))
    c.drawCircle(WX, WY, 14, paint(BGH, 0.9, True, 2.5))
    c.drawCircle(WX, WY, 5.5, paint(dk))


def car_panel():
    p = skia.Path()
    p.moveTo(-132, -46)
    p.lineTo(-140, -150)
    p.cubicTo(-142, -168, -128, -176, -116, -168)      # the back rail
    p.cubicTo(-60, -132, 20, -96, 96, -96)             # the side, sweeping down and forward
    p.cubicTo(140, -96, 160, -120, 168, -146)          # up to the prow
    p.cubicTo(172, -162, 184, -178, 200, -176)
    p.cubicTo(220, -172, 222, -148, 204, -142)         # its bud
    p.cubicTo(196, -120, 192, -84, 188, -46)
    p.close()
    return p


CAR = car_panel()


def car_back(c, t, ghost=False):
    """what stands behind the riders: the pole to the horses and the flag"""
    br, md = tone(BRASS, ghost), tone(L_BODY['mid'], ghost)
    c.drawLine(WX + 184, WY - 54, HX + 30, GY - 220, paint(BGH, 1, True, 15))
    c.drawLine(WX + 184, WY - 54, HX + 30, GY - 220, paint(br, 1, True, 7))
    c.save()
    c.translate(WX, WY)
    c.drawLine(-132, -150, -140, -450, paint(BGH, 1, True, 13))
    c.drawLine(-132, -150, -140, -450, paint(br, 1, True, 5.5))
    c.drawCircle(-140, -454, 7, paint(br))
    wv = 7 * math.sin(t * 2.3)
    fp = skia.Path()
    fp.moveTo(-141, -446)
    fp.cubicTo(-172, -452 + wv, -206, -428 - wv, -246, -424 + wv)
    fp.cubicTo(-206, -412 - wv * 0.5, -172, -408 + wv * 0.5, -140, -396)
    fp.close()
    Cut().add(fp).draw(c, md)
    c.drawCircle(-166, -424 + wv * 0.2, 7, paint(BGH, 0.9, True, 2.4))
    c.restore()


def car(c, t, ghost=False, spin=0.0):
    """the chariot: the body"""
    md, dk = tone(L_BODY['mid'], ghost), tone(L_BODY['dark'], ghost)
    c.save()
    c.translate(WX, WY)
    Cut().add(CAR).draw(c, md)
    il = skia.Path()                                   # an inlaid line along the rail
    il.moveTo(-126, -146)
    il.cubicTo(-60, -116, 20, -82, 96, -82)
    il.cubicTo(146, -82, 168, -110, 180, -146)
    c.drawPath(il, paint(BGH, 0.85, True, 2.6))
    for k in range(9):                                 # and a row of petals under it
        x = -112 + k * 34
        pt = skia.Path()
        pt.moveTo(x - 9, -58)
        pt.quadTo(x, -78, x + 9, -58)
        c.drawPath(pt, paint(BGH, 0.7, True, 2.2))
    Cut().rrect(-148, -52, 200, -32, 10).draw(c, dk)
    c.restore()
    wheel(c, t, ghost, spin)


# ---- the horses
def horse_body():
    p = skia.Path()
    p.moveTo(34, -238)                                 # withers
    p.cubicTo(44, -278, 74, -328, 104, -338)           # the crest of the neck, up to the poll
    p.quadTo(100, -362, 113, -380)                     # an ear that curls in, like a Marwari's
    p.quadTo(125, -362, 120, -340)
    p.cubicTo(138, -330, 160, -290, 170, -262)         # the face, down to the nose
    p.cubicTo(180, -252, 176, -234, 160, -236)         # muzzle and chin
    p.cubicTo(150, -238, 138, -244, 130, -256)         # jaw
    p.cubicTo(124, -264, 116, -270, 112, -276)         # throat
    p.cubicTo(104, -256, 90, -226, 88, -204)           # the underside of the neck
    p.cubicTo(86, -190, 98, -182, 100, -166)           # breast
    p.cubicTo(102, -150, 96, -130, 84, -122)           # down between the forelegs
    p.cubicTo(40, -108, -20, -108, -58, -126)          # belly
    p.cubicTo(-86, -118, -118, -140, -120, -176)       # stifle and buttock
    p.cubicTo(-124, -200, -112, -226, -92, -232)       # croup
    p.cubicTo(-62, -240, 4, -216, 34, -238)            # back
    p.close()
    return p


HBODY = horse_body()
CREST = ((34, -238), (44, -278), (74, -328), (104, -338))


def hpose(t, k, gait, loose, ph):
    """where horse k stands and how its legs are: origin, leg phase, bob, rear"""
    ox = HX + HSTEP[0] * k + loose * 17 * math.sin(1.5 * t + 1.9 * k)
    oy = GY + HSTEP[1] * k
    ph = ph + loose * 1.3 * k
    bob = -4.0 * gait * abs(math.sin(ph))
    rot = -loose * (3.0 + 3.0 * math.sin(2.3 * t + 2.3 * k))
    return ox, oy, ph, bob, rot


def bit(t, k, gait=0.0, loose=0.0, ph=0.0):
    ox, oy, ph, bob, rot = hpose(t, k, gait, loose, ph)
    x, y = rot_pt(BIT, rot, HPIV)
    return ox + HS * x, oy + HS * (y + bob)


def leg(front, far, ph, gait, bob, rot):
    if front:
        A, hx, l1, l2, bend = (72 + (15 if far else 0), -134), 74 + (19 if far else 0), 64, 57, 1
    else:
        A, hx, l1, l2, bend = (-78 + (13 if far else 0), -132), -94 + (17 if far else 0), 66, 62, -1
    A = rot_pt(A, rot, HPIV)
    A = (A[0], A[1] + bob)
    p = (ph + (0.0 if front != far else math.pi)) / (2 * math.pi) % 1.0   # a trot: the diagonal pairs move together
    if p < 0.5:                                        # on the ground, pushing back as fast as the road goes by
        F = (hx + 30 * gait * (1 - 4 * p), -15.0)
    else:                                              # in the air, reaching forward
        u = (p - 0.5) * 2
        F = (hx + 30 * gait * (2 * ease(u) - 1), -15.0 - 34 * gait * math.sin(math.pi * u))
    K, F = ik(A, F, l1, l2, bend)
    return A, K, F


def horse(c, t, k, ghost=False, gait=0.3, loose=0.0, ph=0.0, tack=True):
    """one horse of the five; k = 0 is the nearest"""
    ox, oy, ph, bob, rot = hpose(t, k, gait, loose, ph)
    d = DEPTH[k]

    def cl(h):
        return mixhex(tone(h, ghost), BGH, d)

    mid, dark = cl(L_SENSE['mid']), cl(L_SENSE['dark'])
    farc = mixhex(mid, dark, 0.5)
    run = clamp(gait * 1.3)
    c.save()
    c.translate(ox, oy)
    c.scale(HS, HS)
    M = skia.Matrix()
    M.setRotate(rot, HPIV[0], HPIV[1])
    M.postTranslate(0, bob)

    def X(p):
        q = skia.Path(p)
        q.transform(M)
        return q

    L = {(f, r): leg(f, r, ph, gait, bob, rot) for f in (True, False) for r in (True, False)}

    def legcut(cut, f, r):
        A, K, F = L[(f, r)]
        if f:
            cut.cap(A, K, 15, 8).circle(K[0], K[1], 8.5).cap(K, F, 6.5, 5.5).circle(F[0], F[1], 6.5)
        else:
            cut.cap(A, K, 21, 9).circle(K[0], K[1], 9.5).cap(K, F, 7, 5.5).circle(F[0], F[1], 6.5)

    def hoof(f, r, hexc):
        A, K, F = L[(f, r)]
        ang = math.degrees(math.atan2(-(F[0] - K[0]), F[1] - K[1]))
        c.save()
        c.translate(F[0], F[1])
        c.rotate(ang * 0.8)
        p = skia.Path()
        p.moveTo(-7, 2)
        p.lineTo(7, 2)
        p.lineTo(12, 15)
        p.lineTo(-8, 15)
        p.close()
        c.drawPath(p, paint(BGH, 1, True, 5))
        c.drawPath(p, paint(hexc))
        c.restore()

    # the far legs
    cut = Cut()
    legcut(cut, True, True)
    legcut(cut, False, True)
    cut.draw(c, farc)
    hoof(True, True, dark)
    hoof(False, True, dark)
    # the tail: it hangs when the horse stands and streams when it runs
    sw = 7 * math.sin(2.0 * t + 1.1 * k) * (0.4 + run)
    tx, ty = -46 * run, -44 * run
    tl = skia.Path()
    tl.moveTo(-104, -222)
    tl.cubicTo(-136, -236, -160 + tx * 0.5, -214 + ty * 0.3, -162 + tx * 0.7, -170 + ty * 0.6)
    tl.cubicTo(-162 + tx * 0.9, -120 + ty * 0.9, -154 + tx + sw * 0.6, -80 + ty, -148 + tx + sw, -36 + ty)
    tl.cubicTo(-142 + tx * 0.9 + sw * 0.5, -84 + ty * 0.8, -136 + tx * 0.5, -132 + ty * 0.4, -132, -162)
    tl.cubicTo(-128, -180, -122, -192, -114, -198)
    tl.close()
    Cut().add(X(tl)).draw(c, dark)
    # the body with the near legs
    cut = Cut().add(X(HBODY))
    legcut(cut, True, False)
    legcut(cut, False, False)
    cut.draw(c, mid)
    hoof(True, False, dark)
    hoof(False, False, dark)
    # mane, face and harness ride with the body
    c.save()
    c.concat(M)
    for i in range(7):
        u = 0.1 + i * 0.125
        r0, r1 = cubic_pt(CREST, u), cubic_pt(CREST, min(1.0, u + 0.15))
        fl = 5 * math.sin(3.0 * t + 0.9 * i + k) * run
        tip = (r0[0] + lerp(-10, -44, run), r0[1] + lerp(40, 4, run) + fl)
        mp = skia.Path()
        mp.moveTo(r0[0], r0[1])
        mp.quadTo(r0[0] + lerp(-16, -20, run), r0[1] + lerp(8, -12, run), tip[0], tip[1])
        mp.quadTo(lerp(r1[0], tip[0], 0.3) + 4, lerp(r1[1], tip[1], 0.45) + 6, r1[0], r1[1])
        mp.close()
        c.drawPath(mp, paint(dark))
    fk = skia.Path()                                   # forelock
    fk.moveTo(106, -340)
    fk.quadTo(124, -338, 132, -316)
    fk.quadTo(118, -326, 108, -326)
    fk.close()
    c.drawPath(fk, paint(dark))
    if not ghost:
        ey = skia.Path()
        ey.moveTo(126, -309)
        ey.quadTo(133, -315, 140, -308)
        ey.quadTo(133, -305, 126, -309)
        c.drawPath(ey, paint(BGH, 0.95))
        c.drawCircle(133.5, -309, 2.0, paint(dark))
        c.drawCircle(166, -251, 2.4, paint(BGH, 0.8))                       # nostril
        jw = skia.Path()
        jw.moveTo(118, -300)
        jw.quadTo(114, -272, 134, -260)
        c.drawPath(jw, paint(BGH, 0.5, True, 2))
    # the collar and girth, in brass
    br = cl(BRASS)
    hc = skia.Path()
    hc.moveTo(30, -238)
    hc.cubicTo(58, -224, 84, -200, 98, -172)
    c.drawPath(hc, paint(BGH, 1, True, 11))
    c.drawPath(hc, paint(br, 1, True, 6))
    gr = skia.Path()
    gr.moveTo(26, -234)
    gr.quadTo(34, -170, 28, -112)
    c.drawPath(gr, paint(br, 0.9, True, 4))
    # the bridle: where the reins take hold
    bc = cl(L_MIND['mid']) if tack else dark
    hs = skia.Path()
    hs.moveTo(110, -336)
    hs.quadTo(132, -296, BIT[0], BIT[1])
    c.drawPath(hs, paint(bc, 1, True, 3))
    nb = skia.Path()
    nb.moveTo(150, -292)
    nb.quadTo(152, -272, 144, -252)
    c.drawPath(nb, paint(bc, 1, True, 3))
    c.drawCircle(BIT[0], BIT[1], 5.5, paint(BGH))
    c.drawCircle(BIT[0], BIT[1], 5.5, paint(bc, 1, True, 3))
    c.restore()
    c.restore()


def horses(c, t, ghost=False, gait=0.3, loose=0.0, ph=0.0, tack=True):
    """the five horses: the senses"""
    for k in (4, 3, 2, 1, 0):
        horse(c, t, k, ghost, gait, loose, ph, tack)


def reins(c, t, ghost=False, slack=0.0, gait=0.0, loose=0.0, ph=0.0, gold=0.0, wob=0.0):
    """the reins: the mind"""
    hx, hy = hand_pt(wob)
    for k in (4, 3, 2, 1, 0):
        bx, by = bit(t, k, gait, loose, ph)
        sag = 8 + 3 * k + slack * (60 + 16 * math.sin(3.1 * t + 1.7 * k))
        p = skia.Path()
        p.moveTo(hx, hy)
        p.cubicTo(lerp(hx, bx, 0.33), lerp(hy, by, 0.33) + sag, lerp(hx, bx, 0.66), lerp(hy, by, 0.66) + sag, bx, by)
        c.drawPath(p, paint(BGH, 1, True, 6.5))
        c.drawPath(p, paint(mixhex(tone(L_MIND['mid'], ghost), BGH, DEPTH[k] * 0.45), 1, True, 3.6))
        if gold > 0.003 and not ghost:
            pm = skia.PathMeasure(p, False)
            for q in range(2):
                u = (t * 0.55 + 0.5 * q + 0.09 * k) % 1.0
                pos = pm.getPosTan(pm.getLength() * u)[0]
                ga = gold * clamp(1.5 - abs(u - 0.5) * 3.0)
                c.drawCircle(pos.x(), pos.y(), 8, paint(BGH, ga))
                c.drawCircle(pos.x(), pos.y(), 5.5, paint(GOLD, ga))


# ---- the two riders
def head_profile(cut, cx, cy, r=22):
    """a head in profile, looking right"""
    cut.circle(cx, cy, r)
    q = skia.Path()
    q.moveTo(cx + 8, cy - 21)
    q.cubicTo(cx + 19, cy - 16, cx + 24, cy - 9, cx + 24, cy - 3)
    q.lineTo(cx + 31, cy + 5)                          # nose
    q.lineTo(cx + 24, cy + 8)
    q.lineTo(cx + 25.5, cy + 12.5)                     # lips
    q.lineTo(cx + 22.5, cy + 15.5)
    q.cubicTo(cx + 22.5, cy + 22, cx + 17, cy + 27, cx + 9, cy + 27)   # chin
    q.lineTo(cx - 6, cy + 24)
    q.close()
    return cut.add(q)


def eye(c, cx, cy):
    e = skia.Path()
    e.moveTo(cx + 7, cy - 3)
    e.quadTo(cx + 13, cy - 8.5, cx + 20, cy - 3)
    e.quadTo(cx + 13, cy + 0.5, cx + 7, cy - 3)
    c.drawPath(e, paint(BGH))


def arjuna(c, t, ghost=False, at=ARJ, solo=False, ask=False):
    """Arjuna with his bow: the I. ask: the bow is put down and his hands are joined."""
    mid, dark, pale = tone(L_I['mid'], ghost), tone(L_I['dark'], ghost), tone(L_I['pale'], ghost)
    cloth = mixhex(mid, pale, 0.48)
    gold, brass = tone(GOLD, ghost), tone(BRASS, ghost)
    tan, tand, ink = tone(L_BODY['mid'], ghost), tone(L_BODY['dark'], ghost), tone(NAVY, ghost)
    sw = math.sin(1.9 * t)
    c.save()
    c.translate(*at)
    c.scale(FS, FS)
    # the quiver on his back
    c.save()
    c.rotate(-13, -40, -200)
    for x in (-49, -42, -35):
        c.drawLine(x, -250, x, -274, paint(tand, 1, True, 2.6))
        f = skia.Path()
        f.moveTo(x, -284)
        f.lineTo(x - 4.5, -268)
        f.lineTo(x + 4.5, -268)
        f.close()
        c.drawPath(f, paint(tan))
    Cut().rrect(-54, -252, -30, -164, 10).draw(c, tand)
    c.drawLine(-52, -236, -32, -236, paint(BGH, 0.8, True, 2.2))
    c.restore()
    # the sash: two ribbons flying back
    for y0, ln, ph in ((-160, 1.0, 0.0), (-150, 0.72, 1.4)):
        w1, w2 = 7 * math.sin(2.6 * t + ph), 7 * math.sin(2.6 * t + ph + 1.9)
        sp = skia.Path()
        sp.moveTo(-14, y0)
        sp.cubicTo(-34 * ln - 4, y0 - 10 + w1, -52 * ln - 4, y0 + 12 - w1, -72 * ln - 6, y0 + 4 + w2)
        sp.cubicTo(-84 * ln - 6, y0 - 2 + w2, -92 * ln - 6, y0 + 10 - w2, -106 * ln - 6, y0 + 8 + w1)
        pb, pf = paint(BGH, 1, True, 19), paint(dark, 1, True, 11)
        pb.setStrokeCap(skia.Paint.kButt_Cap)
        pf.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawPath(sp, pb)
        c.drawPath(sp, pf)
    if ask:                                            # the far arm, raised to meet the near one
        Cut().cap((27, -224), (50, -191), 10.5, 8.5).cap((50, -191), (67, -217), 8.5, 6.5).draw(c, mixhex(mid, dark, 0.4))
    else:                                              # the arm at his side
        Cut().cap((-37, -222), (-49, -180), 11, 9).cap((-49, -180), (-35, -148), 9, 7.5).circle(-35, -148, 8.5).draw(c, mixhex(mid, dark, 0.4))
    # hair to the shoulders
    hx, hy = 3, -270
    hr = skia.Path()
    hr.moveTo(-10, -290)
    hr.cubicTo(-28, -292, -32, -262, -23, -244)
    hr.cubicTo(-31, -236, -37, -226, -34, -212)
    hr.cubicTo(-26, -220, -18, -230, -13, -240)
    hr.cubicTo(-9, -254, -7, -272, -10, -290)
    hr.close()
    Cut().add(hr).draw(c, dark)
    # legs and feet, then the cloth over them
    Cut().cap((-10, -30), (-10, -9), 6.5, 6).cap((-14, -7), (4, -6), 6.5, 5.5).cap((12, -30), (12, -9), 6.5, 6).cap((8, -7), (27, -6), 6.5, 5.5).draw(c, mid)
    dh = skia.Path()
    dh.moveTo(-21, -166)
    dh.lineTo(21, -166)
    dh.cubicTo(30, -122, 35, -72, 37, -24)
    dh.quadTo(28, -15, 19, -24)
    dh.quadTo(9, -15, 0, -24)
    dh.quadTo(-9, -15, -19, -24)
    dh.quadTo(-28, -15, -37, -24)
    dh.cubicTo(-35, -72, -30, -122, -21, -166)
    dh.close()
    Cut().add(dh).draw(c, cloth)
    for x0, x1 in ((0, 0), (-7, -15), (7, 15)):
        c.drawLine(x0, -158, x1, -30, paint(BGH, 0.55, True, 1.8))
    # torso, neck and head
    tp = skia.Path()
    tp.moveTo(-40, -226)
    tp.cubicTo(-40, -237, -24, -240, -9, -238)
    tp.lineTo(9, -238)
    tp.cubicTo(24, -240, 40, -237, 40, -226)
    tp.cubicTo(40, -204, 25, -184, 20, -162)
    tp.lineTo(-20, -162)
    tp.cubicTo(-25, -184, -40, -204, -40, -226)
    tp.close()
    cut = Cut().add(tp).rrect(-8, -254, 8, -232, 3)
    head_profile(cut, hx, hy).draw(c, mid)
    eye(c, hx, hy)
    # belt, necklace and the thread across the chest
    c.drawLine(-20, -164, 20, -164, paint(BGH, 0.95, True, 3.4))
    c.drawCircle(0, -164, 5, paint(gold))
    nk = skia.Path()
    nk.moveTo(-17, -234)
    nk.quadTo(0, -206, 17, -234)
    c.drawPath(nk, paint(BGH, 0.9, True, 2.4))
    c.drawCircle(0, -219, 3.6, paint(gold))
    th = skia.Path()
    th.moveTo(-24, -236)
    th.cubicTo(-8, -210, 10, -188, 17, -168)
    c.drawPath(th, paint(BGH, 0.6, True, 1.8))
    c.drawCircle(hx - 5, hy + 13, 4.6, paint(BGH))
    c.drawCircle(hx - 5, hy + 13, 3.2, paint(gold))
    # the crown
    dm = skia.Path()
    dm.moveTo(hx - 17, hy - 22)
    dm.cubicTo(hx - 17, hy - 50, hx - 6, hy - 66, hx + 1, hy - 76)
    dm.cubicTo(hx + 8, hy - 66, hx + 19, hy - 50, hx + 19, hy - 22)
    dm.close()
    Cut().add(dm).circle(hx + 1, hy - 79, 4.6).draw(c, gold, 3.0)
    Cut().rrect(hx - 21, hy - 27, hx + 23, hy - 16, 4).draw(c, brass, 2.5)
    cr = skia.Path()
    cr.moveTo(hx - 13, hy - 42)
    cr.quadTo(hx + 1, hy - 50, hx + 15, hy - 42)
    c.drawPath(cr, paint(BGH, 0.85, True, 2))
    c.drawCircle(hx + 1, hy - 33, 2.8, paint(BGH, 0.9))
    if ask:                                            # both hands joined before the chest
        Cut().cap((36, -222), (47, -185), 11, 9).cap((47, -185), (63, -212), 9, 7).draw(c, mid)
        Cut().cap((63, -209), (71, -239), 7.5, 3.4).draw(c, mid, 3.0)
        c.drawLine(64.5, -213, 70, -235, paint(BGH, 0.7, True, 1.6))
        c.drawLine(40, -205, 52, -199, paint(BGH, 0.9, True, 2.4))
    else:                                              # the bow, and the arm that holds it
        bw = skia.Path()
        bw.moveTo(80, -336)
        bw.quadTo(72, -318, 94, -294)
        bw.cubicTo(122, -264, 104, -228, 88, -205)
        bw.cubicTo(104, -182, 122, -146, 94, -116)
        bw.quadTo(72, -92, 80, -74)
        c.drawPath(bw, paint(BGH, 1, True, 13))
        c.drawLine(80, -336, 80, -74, paint(ink, 0.55, True, 1.6))
        c.drawPath(bw, paint(brass, 1, True, 6))
        Cut().cap((37, -222), (58, -190), 11, 9).cap((58, -190), (86, -205), 9, 7.5).circle(86, -205, 8.8).draw(c, mid)
        c.drawLine(40, -204, 55, -214, paint(BGH, 0.9, True, 2.4))
    c.restore()


def krishna(c, t, ghost=False, at=KRI, solo=False):
    """Krishna in the driver's place. The light in him is the Self; his hands (drawn by hands) are the intellect."""
    mid, dark, pale = tone(L_SELF['mid'], ghost), tone(L_SELF['dark'], ghost), tone(L_SELF['pale'], ghost)
    cloth = mixhex(mid, pale, 0.55)
    tan, tand = tone(L_BODY['mid'], ghost), tone(L_BODY['dark'], ghost)
    c.save()
    c.translate(*at)
    c.scale(FS, FS)
    if solo:                                           # a low seat, drawn only when he sits alone
        Cut().rrect(-76, 27, 70, 42, 7.5).draw(c, tan)
    # he sits cross-legged on the chariot floor; the side of the car hides this when the picture is whole
    lg = skia.Path()
    lg.moveTo(-44, 0)
    lg.cubicTo(-64, 8, -60, 27, -38, 28)
    lg.lineTo(30, 28)
    lg.cubicTo(52, 27, 54, 6, 38, 0)
    lg.cubicTo(20, -9, -24, -9, -44, 0)
    lg.close()
    Cut().add(lg).draw(c, cloth)
    fold = skia.Path()
    fold.moveTo(-40, 14)
    fold.quadTo(-2, 2, 38, 15)
    c.drawPath(fold, paint(BGH, 0.75, True, 2.2))
    Cut().cap((18, 22), (38, 23), 6.5, 5.5).draw(c, mid, 2.5)
    c.rotate(KLEAN)
    hx, hy = 3, -144
    # curls at the nape
    hr = skia.Path()
    hr.moveTo(-10, -164)
    hr.cubicTo(-27, -164, -30, -138, -21, -124)
    hr.cubicTo(-29, -118, -31, -108, -26, -100)
    hr.cubicTo(-19, -106, -13, -114, -10, -124)
    hr.close()
    Cut().add(hr).draw(c, dark)
    # the far arm
    Cut().cap((30, -102), (50, -72), 10, 8.5).cap((50, -72), (75, -90), 8.5, 7).draw(c, mixhex(mid, dark, 0.4))
    # torso, neck and head
    tp = skia.Path()
    tp.moveTo(-36, -102)
    tp.cubicTo(-36, -112, -22, -115, -8, -114)
    tp.lineTo(8, -114)
    tp.cubicTo(22, -115, 36, -112, 36, -102)
    tp.cubicTo(36, -80, 22, -58, 19, -32)
    tp.lineTo(23, 2)
    tp.lineTo(-23, 2)
    tp.lineTo(-19, -32)
    tp.cubicTo(-22, -58, -36, -80, -36, -102)
    tp.close()
    cut = Cut().add(tp).rrect(-7, -128, 7, -108, 3)
    head_profile(cut, hx, hy, 21).draw(c, mid)
    eye(c, hx, hy)
    # the yellow cloth at his waist, with the flute tucked in
    wp = skia.Path()
    wp.moveTo(-19.5, -32)
    wp.lineTo(19.5, -32)
    wp.lineTo(23, 2)
    wp.lineTo(-23, 2)
    wp.close()
    c.drawPath(wp, paint(cloth))
    c.drawLine(-19, -32, 19, -32, paint(BGH, 0.95, True, 3))
    c.drawLine(-24, -18, 24, -46, paint(BGH, 1, True, 9))
    c.drawLine(-24, -18, 24, -46, paint(tand, 1, True, 4.5))
    for u in (0.3, 0.45, 0.6):
        c.drawCircle(lerp(-24, 24, u), lerp(-18, -46, u), 1.3, paint(BGH))
    # garland and necklace
    gl = skia.Path()
    gl.moveTo(-21, -108)
    gl.cubicTo(-17, -58, 17, -58, 21, -108)
    c.drawPath(gl, paint(BGH, 0.9, True, 2.6))
    nk = skia.Path()
    nk.moveTo(-13, -111)
    nk.quadTo(0, -94, 13, -111)
    c.drawPath(nk, paint(BGH, 0.7, True, 2))
    c.drawCircle(hx - 5, hy + 12, 4.2, paint(BGH))
    # the crown and the peacock feather
    cb = skia.Path()
    cb.moveTo(hx - 19, hy - 13)
    cb.lineTo(hx + 21, hy - 19)
    cb.lineTo(hx + 19, hy - 29)
    cb.cubicTo(hx + 8, hy - 37, hx - 9, hy - 36, hx - 19, hy - 26)
    cb.close()
    st = skia.Path()
    st.moveTo(hx - 1, hy - 30)
    st.quadTo(hx - 4, hy - 52, hx - 12, hy - 66)
    c.drawPath(st, paint(BGH, 1, True, 7))
    c.drawPath(st, paint(tone(TEAL, ghost), 1, True, 3.4))
    c.save()
    c.translate(hx - 14, hy - 74)
    c.rotate(-16)
    c.drawOval(skia.Rect.MakeLTRB(-15, -24, 15, 20), paint(BGH))
    c.drawOval(skia.Rect.MakeLTRB(-12, -21, 12, 17), paint(tone(TEAL, ghost)))
    c.drawOval(skia.Rect.MakeLTRB(-7.5, -11, 7.5, 12), paint(tone('#9CC7B5', ghost)))
    c.drawOval(skia.Rect.MakeLTRB(-5, -5, 5, 9), paint(tone(PEACOCK, ghost)))
    c.drawCircle(0, 3, 2.2, paint(tone(GOLD, ghost)))
    c.restore()
    Cut().add(cb).draw(c, dark, 2.5)
    c.drawCircle(hx + 2, hy - 24, 2.6, paint(BGH, 0.9))
    # the near arm
    Cut().cap((34, -98), (55, -64), 10.5, 8.5).cap((55, -64), (79, -80), 8.5, 7).draw(c, mid)
    c.drawLine(37, -78, 52, -88, paint(BGH, 0.9, True, 2.4))
    c.restore()


def hands(c, t, ghost=False, at=KRI, ring=0.0, s=FS):
    """his two hands closed on the reins: the intellect"""
    md = tone(L_INT['mid'], ghost)
    for p in ((75, -91), (79, -80)):
        x, y = kpt(p, at, s)
        c.save()
        c.translate(x, y)
        c.rotate(-26)
        c.scale(s, s)
        r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-9, -8.5, 11, 8.5), 6.5, 6.5)
        c.drawRRect(r, paint(BGH, 1, True, 6))
        c.drawRRect(r, paint(md))
        for yy in (-3, 2.5):
            c.drawLine(1, yy, 9.5, yy, paint(BGH, 0.8, True, 1.5))
        c.restore()
    if ring > 0.003 and not ghost:
        x, y = kpt((78, -85), at, s)
        c.drawCircle(x, y, (27 + 5 * math.sin(t * 3)) * s, paint(L_INT['mid'], 0.85 * ring, True, 3))


def heart(at=KRI, s=FS):
    return kpt((2, -66), at, s)


# ---------------- the whole picture ----------------
PARTS = ['road', 'car', 'horses', 'reins', 'krishna', 'arjuna', 'light']        # the order they are taught in
APART = {'road': (0, 52), 'car': (-40, 22), 'horses': (72, 26), 'reins': (34, -78), 'arjuna': (-38, -128), 'krishna': (22, -122), 'light': (22, -122)}
FROM = {'road': (0, 0), 'car': (-110, 0), 'horses': (130, 0), 'reins': (0, -46), 'arjuna': (0, -80), 'krishna': (0, -80), 'light': (0, 0)}
T_IN = {p: S[8][0] + 0.5 + 0.65 * i for i, p in enumerate(PARTS)}     # one piece about every two thirds of a second


def whole_state(t):
    """for each piece of the whole picture: alpha, offset, and for the road how far it is drawn"""
    st = {}
    s2, s8, s11 = S[2][0], S[8][0], S[11][0]
    for i, p in enumerate(PARTS):
        if t < s2:
            a = 1.0
            u = ramp(t, s2 - 3.4, s2 - 1.9)            # the pieces come apart, and hang there to be seen
            a *= 1 - ramp(t, s2 - 0.6, s2)
            dx, dy, grow = APART[p][0] * u, APART[p][1] * u, 1.0
        elif t < s8:
            a, dx, dy, grow = 0.0, 0.0, 0.0, 1.0
        else:
            ti = T_IN[p]
            u = ramp(t, ti, ti + 0.8)
            a = u * (1 - ramp(t, s11 - 0.5, s11 + 0.2))
            dx, dy = FROM[p][0] * (1 - u), FROM[p][1] * (1 - u)
            grow = ramp(t, ti, ti + 0.9) if p == 'road' else 1.0
        st[p] = (a, dx, dy, grow)
    return st


def motion(t):
    """how the whole chariot moves: the horses' gait, how slack the reins are, how firmly the seer holds them"""
    s, e = S[9]
    slack = ramp(t, s + 0.6, s + 1.4) * (1 - ramp(t, s + 4.0, s + 5.0))
    held = ramp(t, s + 4.4, s + 5.8) * (1 - ramp(t, e - 0.5, e + 0.5))
    if t < S[2][0]:
        gait = 0.32
    elif t < s:
        gait = 0.0
    else:
        gait = 0.95 * ramp(t, s + 0.2, s + 1.2) * (1 - ramp(t, e - 0.6, e + 0.9))
    return gait, slack, held


_N = int(TOTAL * FPS) + 3
DIST, PHASE = [0.0] * _N, [0.0] * _N                   # road gone by and the legs' phase, summed frame by frame
for _f in range(1, _N):
    _g, _sl, _hd = motion((_f - 1) / FPS)
    _w = 5.6 + 1.6 * _sl
    PHASE[_f] = PHASE[_f - 1] + _w / FPS
    DIST[_f] = DIST[_f - 1] + 96.0 * _g * (_w / 5.6) / FPS


def travelled(t):
    f = clamp(t * FPS, 0, _N - 2)
    i = int(f)
    return lerp(DIST[i], DIST[i + 1], f - i), lerp(PHASE[i], PHASE[i + 1], f - i)


def whole(c, t, st, ghost=False, hl=None, gait=0.0, loose=0.0, slack=0.0, dist=0.0, ph=0.0, glow=1.0, gold=0.0, ring=0.0, wob=0.0):
    """the chariot put together. st: per piece (alpha, dx, dy, grow). hl: the one piece kept in colour among ghosts."""
    def g(p):
        return ghost and p != hl

    def piece(p, fn, tilt=False):
        a, dx, dy, grow = st[p]
        if a <= 0.003:
            return
        c.save()
        c.translate(dx, dy)
        if tilt and wob:
            c.rotate(wob, WX, GY)                      # the chariot and the two in it lurch together
        with_alpha(c, a, fn)
        c.restore()

    kg = ghost and hl not in ('krishna', 'light')
    hg = ghost and hl not in ('krishna', 'grip', 'light')
    piece('road', lambda: road(c, t, g('road'), dist, st['road'][3]))
    piece('car', lambda: car_back(c, t, g('car')), True)
    piece('arjuna', lambda: arjuna(c, t, g('arjuna')), True)
    piece('krishna', lambda: krishna(c, t, kg), True)
    piece('car', lambda: car(c, t, g('car'), dist / WR), True)
    piece('horses', lambda: horses(c, t, g('horses'), gait, loose, ph))
    piece('reins', lambda: reins(c, t, g('reins'), slack, gait, loose, ph, gold, wob))
    piece('krishna', lambda: hands(c, t, hg, ring=ring), True)
    a, dx, dy, _ = st['light']
    if a > 0.003 and (not ghost or hl == 'light'):
        c.save()
        c.translate(dx, dy)
        if wob:
            c.rotate(wob, WX, GY)
        hx, hy = heart()
        light(c, hx, hy, 13, a, t, glow)
        c.restore()


def tag(c, name, sub, x, y, a):
    """the name of a piece shown alone, with its Sanskrit name"""
    if a <= 0.003:
        return
    f1, f2 = font('fr500i', 52), font('in400', 32)
    w1, w2 = f1.measureText(name), f2.measureText(sub)
    tw = w1 + 16 + w2
    text(c, name, x - tw / 2, y, f1, NAVY, a)
    text(c, sub, x - tw / 2 + w1 + 16, y - 1, f2, WARM, a)


def label(c, name, sub, x, y, a, to=None, dot=None):
    """a name over what it is in the picture, with a thin line to the piece"""
    if a <= 0.003:
        return
    if to is not None:
        y0 = y + 50 if to[1] > y else y - 46
        c.drawLine(x, y0, to[0], to[1], paint(WARM, 0.55 * a, True, 2))
        c.drawCircle(to[0], to[1], 5, paint(dot or WARM, 0.9 * a))
    text(c, name, x, y, font('fr500i', 42), NAVY, a, 'center')
    text(c, sub, x, y + 37, font('in400', 30), WARM, a, 'center')


LABELS = [  # piece, name, what it is in the picture, where the words sit, where the line points, its colour
    ('road', 'The world', 'the road', (566, 1452), (566, 1372), L_BODY['mid']),
    ('car', 'Body', 'the chariot', (292, 1452), (292, 1372), L_BODY['mid']),
    ('horses', 'Senses', 'the horses', (846, 1452), (846, 1372), L_SENSE['mid']),
    ('reins', 'Mind', 'the reins', (830, 712), (640, 1076), L_MIND['mid']),
    ('arjuna', 'The I', 'Arjuna', (236, 712), (240, 806), L_I['mid']),
    ('krishna', 'Intellect', 'his grip', (626, 712), (522, 1038), L_INT['mid']),
    ('light', 'The Self', 'Krishna', (426, 712), (428, 872), L_SELF['mid']),
]
CHART = [  # in your chart, gross to subtle: the point or graha, what it is, where the words sit, where the line points, its colour
    ('Rising sign', 'the body', (292, 1452), (292, 1372), L_BODY['mid']),
    ('Moon', 'the mind', (880, 712), (640, 1076), L_MIND['mid']),
    ('Mercury and Jupiter', 'the intellect', (640, 804), (522, 1038), L_INT['mid']),
    ('Sun', 'the Self', (380, 712), (428, 872), L_SELF['mid']),
]


def bump(t, t0, up, hold, down):
    return ramp(t, t0, t0 + up) * (1 - ramp(t, t0 + up + hold, t0 + up + hold + down))


def draw_whole(c, t):
    if S[2][0] <= t < S[8][0]:
        return
    st = whole_state(t)
    gait, slack, held = motion(t)
    dist, ph = travelled(t)
    s9, tl, tk = S[9][0], T_IN['light'], T_IN['krishna']
    # on the cover the chariot sits smaller and lower under the title, then eases into place
    u = ramp(t, S[0][1] - 0.8, S[0][1] + 0.8) if t < S[2][0] else 1.0
    c.save()
    c.translate(540, 1084 + lerp(110, 0, u))
    c.scale(lerp(0.86, 1.0, u), lerp(0.86, 1.0, u))
    c.translate(-540, -1084)
    whole(c, t, st, gait=gait, loose=slack, slack=slack, dist=dist, ph=ph,
          glow=1.0 + 1.3 * bump(t, tl, 0.7, 0.2, 1.4) + 0.4 * held, gold=held,
          ring=bump(t, tk + 0.3, 0.5, 0.9, 0.8) + bump(t, s9 + 4.2, 0.6, 1.6, 0.8), wob=1.6 * slack * math.sin(5.3 * t))
    c.restore()
    # the names, each with its piece, as the picture comes together; then they stay to be read
    if t >= S[8][0]:
        e8 = S[8][1]
        for p, name, sub, pos, to, dc in LABELS:
            a = ramp(t, T_IN[p] + 0.45, T_IN[p] + 1.1) * (1 - ramp(t, e8 - 0.8, e8 - 0.2))
            label(c, name, sub, pos[0], pos[1], a, to, dc)
    # in your chart
    s10, e10 = S[10]
    for k, (name, sub, pos, to, dc) in enumerate(CHART):
        a = ramp(t, s10 + 0.8 + 0.8 * k, s10 + 1.6 + 0.8 * k) * (1 - ramp(t, e10 - 0.9, e10 - 0.3))
        label(c, name, sub, pos[0], pos[1], a, to, dc)


# ---------------- one piece at a time ----------------
def minimap(c, t, part, a):
    """the whole chariot, small and faint, with the piece on show in colour"""
    if a <= 0.003:
        return
    st = {p: (1.0, 0, 0, 1.0) for p in PARTS}
    hl = {'self': 'light'}.get(part, part)
    if hl != 'light':
        st['light'] = (0, 0, 0, 1.0)

    def fn():
        c.save()
        c.translate(540, 1392)
        c.scale(0.27, 0.27)
        c.translate(-540, -1100)
        whole(c, t, st, ghost=True, hl=hl, glow=1.6)
        c.restore()

    with_alpha(c, a, fn)


def fist_paths():
    b = skia.Path()
    b.moveTo(-72, -40)
    b.cubicTo(-50, -58, -10, -64, 24, -60)             # the back of the hand
    b.cubicTo(52, -58, 72, -46, 74, -28)               # first finger
    b.cubicTo(80, -22, 80, -8, 74, -3)
    b.cubicTo(82, 4, 82, 18, 74, 23)                   # second
    b.cubicTo(80, 29, 80, 42, 70, 46)                  # third
    b.cubicTo(74, 54, 66, 68, 52, 66)                  # little
    b.cubicTo(28, 72, -32, 66, -72, 44)                # the heel of the palm
    b.close()
    th = skia.Path()
    th.moveTo(-24, -64)
    th.cubicTo(-2, -84, 44, -84, 60, -62)
    th.cubicTo(67, -51, 57, -41, 44, -45)
    th.cubicTo(24, -51, 0, -49, -24, -49)
    th.close()
    return b, th


FIST, THUMB = fist_paths()


def fist(c, x, y, s, squeeze=0.0, dashed=False):
    """one hand closed on the reins, seen from the side, thumb on top"""
    md, dk = L_INT['mid'], L_INT['dark']
    c.save()
    c.translate(x, y)
    c.scale(s * (1 - 0.05 * squeeze), s)
    if dashed:
        c.drawPath(FIST, paint(BGH))
        c.drawPath(THUMB, paint(BGH))
        c.drawPath(FIST, paint(WARM, 0.6, True, 2.6, [11, 10]))
        c.restore()
        return
    # the forearm comes in from the lower left, with a bangle at the wrist
    ux, uy = 0.957, -0.291
    Cut().cap((-420, 106), (-84, 4), 50, 43).draw(c, L_SELF['mid'], 5)
    for d in (26, 46):
        bx, by = -84 - ux * d, 4 - uy * d
        c.drawLine(bx - uy * 46, by + ux * 46, bx + uy * 46, by - ux * 46, paint(BGH, 0.9, True, 4.5))
    Cut().add(FIST).draw(c, md, 5)
    for x0, y0, x1, y1 in ((73, -3, 26, -7), (73, 23, 24, 21), (69, 46, 26, 43)):      # the fingers
        c.drawLine(x0, y0, x1, y1, paint(BGH, 0.85, True, 3))
    Cut().add(THUMB).draw(c, mixhex(md, dk, 0.35), 4.5)
    c.restore()


SENSES = ['see', 'hear', 'smell', 'taste', 'touch']
RH = (262, 946)                                        # where the hand sits in the two close scenes
RE = [(806, 722 + 112 * k) for k in range(5)]          # where the five reins come from


def rein_path(k, t, taut=0.0):
    ex, ey = RE[k]
    hx, hy = RH[0] + 70, RH[1] + (k - 2) * 10
    wv = 11 * math.sin(2.4 * t + 1.3 * k) * (1 - taut)
    p = skia.Path()
    p.moveTo(ex, ey)
    p.cubicTo(lerp(ex, hx, 0.35), lerp(ey + wv, lerp(ey, hy, 0.35), taut),
              lerp(ex, hx, 0.7), lerp(hy + (ey - hy) * 0.18 - wv, lerp(ey, hy, 0.7), taut), hx, hy)
    return p


def sense_ring(c, k, a):
    ex, ey = RE[k]
    c.drawCircle(ex, ey, 21, paint(BGH))
    c.drawCircle(ex, ey, 17, paint(L_SENSE['mid']))
    c.drawCircle(ex, ey, 6, paint(BGH, 0.9))
    text(c, SENSES[k], ex + 38, ey + 13, font('in400', 38), SLATE, a)


def asking(c, t, a, settled=0.0):
    """the mind's question, on either side of the reins; when the hand closes, one answer stays"""
    if a <= 0.003:
        return
    f = font('fr500i', 58)
    w = 0.5 + 0.5 * math.sin(2.6 * t)
    x = 486 - f.measureText('this?') / 2
    text(c, 'this?', x, 792, f, L_MIND['dark'], a * lerp(0.2 + 0.8 * w, 1.0, settled) * (1 - settled))
    text(c, 'this.', x, 792, f, L_INT['dark'], a * settled)
    text(c, 'that?', 486, 1136, f, L_MIND['dark'], a * (0.2 + 0.8 * (1 - w)) * (1 - settled), 'center')


def solo_reins(c, t, s0):
    """five reins into one hand: the mind gathers what the senses bring, and keeps asking"""
    for k in range(5):
        p = rein_path(k, t)
        c.drawPath(p, paint(L_MIND['mid'], 1, True, 6))
        pm = skia.PathMeasure(p, False)
        L = pm.getLength()
        for q in range(2):                             # what a sense brings travels along its rein to the hand
            u = ((t - s0) * 0.3 + 0.5 * q + 0.13 * k) % 1.0
            pos = pm.getPosTan(L * u)[0]
            c.drawCircle(pos.x(), pos.y(), 9, paint(GOLD, clamp(1.2 - abs(u - 0.5) * 2.0)))
        sense_ring(c, k, ramp(t, s0 + 1.2 + 0.25 * k, s0 + 1.9 + 0.25 * k))
    fist(c, RH[0], RH[1], 1.04, dashed=True)           # the hand is only an outline here: it belongs to the next scene
    asking(c, t, ramp(t, s0 + 3.4, s0 + 4.2))


def solo_grip(c, t, s0):
    """the same reins, and now the hand that holds them: the intellect weighs, then closes on one answer"""
    sq = ramp(t, s0 + 4.4, s0 + 5.4)
    out = ramp(t, s0 + 5.8, s0 + 6.4)
    for k in range(5):
        p = rein_path(k, t, sq)
        c.drawPath(p, paint(L_MIND['mid'], 1, True, 6))
        if out > 0:                                    # once it holds, its choice travels out along every rein
            pm = skia.PathMeasure(p, False)
            u = 1.0 - ((t - s0 - 5.8) * 0.42 + 0.06 * k) % 1.0
            pos = pm.getPosTan(pm.getLength() * u)[0]
            pa = out * clamp(1.4 - abs(u - 0.5) * 2.4)
            c.drawCircle(pos.x(), pos.y(), 14, paint(BGH, pa))
            c.drawCircle(pos.x(), pos.y(), 10, paint(L_INT['mid'], pa))
        sense_ring(c, k, 0.55)
    fist(c, RH[0], RH[1], 1.04 + 0.06 * sq, sq)
    rg = bump(t, s0 + 4.6, 0.5, 0.3, 1.2)
    if rg > 0.01:
        c.drawCircle(RH[0], RH[1], 118 + 46 * ramp(t, s0 + 4.6, s0 + 6.6), paint(L_INT['mid'], 0.6 * rg, True, 3))
    asking(c, t, 1.0, sq)


# ---- the I, and what it puts its name on
CLAIMS = [  # what the I says, whose work it was, that layer's colours
    ('I decided.', 'the intellect', L_INT),
    ('I want.', 'the mind', L_MIND),
    ('I see.', 'the senses', L_SENSE),
    ('My body.', 'the chariot', L_BODY),
]
IAT, IS = (286, 1200), 1.42                            # where Arjuna stands when he is shown alone, and his size
CX, CY, CDY = 612, 742, 112                            # the column of what he claims


def claim_time(k, s0):
    """the first claim comes with the first words; the other three with the second"""
    return s0 + 2.4 if k == 0 else s0 + 5.4 + 0.7 * (k - 1)


def claim_lines(c, t, s0):
    """a dotted line from the I to each thing it calls its own"""
    hx, hy = IAT[0] + IS * FS * 18, IAT[1] - IS * FS * 232
    for k in range(4):
        d0 = claim_time(k, s0)
        u = ramp(t, d0 - 0.55, d0 + 0.05)
        if u > 0.003:
            c.drawLine(hx, hy, lerp(hx, CX - 10, u), lerp(hy, CY + CDY * k, u), paint(L_I['mid'], 0.6, True, 2.6, [2, 10]))


def claims(c, t, s0, a):
    for k, (say, whose, L) in enumerate(CLAIMS):
        d0 = claim_time(k, s0)
        u = ramp(t, d0, d0 + 0.5)
        if u <= 0.003:
            continue
        y = CY + CDY * k
        c.drawCircle(CX + 12, y, 20, paint(BGH, a * u))
        c.drawCircle(CX + 12, y, 15.5, paint(L['mid'], a * u))
        text(c, say, CX + 50, y + 17 + 9 * (1 - u), font('fr500i', 54), TERRA_DK, a * u)
        text(c, whose, CX + 52, y + 55 + 9 * (1 - u), font('in400', 30), L['dark'], a * u)


# ---- the Self
KS, KAT = 1.8, (492, 1108)                             # Krishna when he sits alone
KS2, KAT2 = 1.42, (704, 1104)                          # and when he makes room for the one who asks
AAT = (428, 1184)                                      # Arjuna stands behind him, as he does in the chariot


def self_pose(t, s0):
    pb = ramp(t, s0 + 8.2, s0 + 9.4)
    return pb, lerp(KS, KS2, pb), (lerp(KAT[0], KAT2[0], pb), lerp(KAT[1], KAT2[1], pb))


def ksolo(p, ks, at):
    """a point on Krishna when he is drawn at size ks with his seat at at"""
    x, y = kpt(p, (0, 0), FS)
    return (at[0] + ks * x, at[1] + ks * y)


def beads(c, pts, t0, t, a, period=1.5, n=2, r=8.0, hexc=GOLD, trail=0.0):
    """small lights travelling along a line of points, over a dotted trail if asked"""
    if a <= 0.003 or t < t0:
        return
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if trail > 0:
        c.drawPath(p, paint(hexc, trail * a, True, 2.6, [2, 10]))
    pm = skia.PathMeasure(p, False)
    L = pm.getLength()
    for j in range(n):
        v = (t - t0) / period - j / n
        if v < 0:
            continue
        u = v % 1.0
        pos = pm.getPosTan(L * u)[0]
        ba = a * clamp(1.7 - abs(u - 0.5) * 3.4)
        c.drawCircle(pos.x(), pos.y(), r + 3.5, paint(BGH, ba))
        c.drawCircle(pos.x(), pos.y(), r, paint(hexc, ba))
        c.drawCircle(pos.x(), pos.y(), r * 0.46, paint('#FFF8E2', ba))


def arc(p0, p1, lift, n=18):
    mx, my = (p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift
    out = []
    for k in range(n + 1):
        u = k / n
        v = 1 - u
        out.append((v * v * p0[0] + 2 * v * u * mx + u * u * p1[0], v * v * p0[1] + 2 * v * u * my + u * u * p1[1]))
    return out


def draw_solo(c, t):
    for i, part in SOLO.items():
        s0, s1 = S[i]
        if not (s0 <= t < s1):
            continue
        a = ramp(t, s0 + 0.2, s0 + 1.1) * (1 - ramp(t, s1 - 0.6, s1))
        z = lerp(0.965, 1.0, ramp(t, s0 + 0.2, s0 + 1.6))
        if part == 'self':                             # slow rays behind him
            pb, ks, kat = self_pose(t, s0)
            kr = ks / KS
            hx, hy = ksolo((2, -66), ks, kat)
            ra = a * ramp(t, s0 + 1.8, s0 + 3.2)
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(0, 590, W, 1190))
            for j in range(12):
                ang = math.radians(30 * j + 6 * t)
                c.drawLine(hx + 150 * kr * math.cos(ang), hy + 150 * kr * math.sin(ang), hx + 300 * kr * math.cos(ang), hy + 300 * kr * math.sin(ang),
                           paint(GOLD, 0.34 * ra, True, 3))
            c.restore()

        def stage():
            c.save()
            c.translate(540, 930)
            c.scale(z, z)
            c.translate(-540, -930)
            if part == 'car':
                c.save()
                c.translate(258, -150)
                c.drawLine(96, GY, 560, GY, paint(L_BODY['mid'], 0.45, True, 3))
                c.drawLine(WX + 184, WY - 54, WX + 330, WY - 90, paint(BRASS, 1, True, 7))
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(-300, -300, WX + 40, H))    # the flag, without the long pole to the horses
                car_back(c, t)
                c.restore()
                car(c, t, spin=t * 0.7)
                c.restore()
            elif part == 'horses':
                c.save()
                c.translate(540, 920)
                c.scale(1.22, 1.22)
                c.translate(-760, -1172)
                road(c, t, dist=96 * 0.6 * t, x0=500, x1=1020, dots=False)
                horses(c, t, gait=0.6, ph=5.6 * t, tack=False)
                c.restore()
            elif part == 'reins':
                solo_reins(c, t, s0)
            elif part == 'grip':
                solo_grip(c, t, s0)
            elif part == 'arjuna':
                claim_lines(c, t, s0)
                c.save()
                c.translate(*IAT)
                c.scale(IS, IS)
                arjuna(c, t, at=(0, 0), solo=True)
                c.restore()
            elif part == 'self':
                x0, y0 = ksolo((79, -85), ks, kat)
                for k in range(5):                     # the reins leave his hands and fade: this scene is about him
                    x1, y1 = x0 + 250 * kr, y0 + (34 + (k - 2) * 15) * kr
                    pp = paint(L_MIND['mid'], 1, True, 5)
                    pp.setShader(skia.GradientShader.MakeLinear([(x0 + 40 * kr, y0), (x1, y1)], [col(L_MIND['mid'], 0.9), col(L_MIND['mid'], 0.0)]))
                    c.drawLine(x0, y0, x1, y1, pp)
                if pb > 0.003:                         # the I with joined hands: the one who asks

                    def asker():
                        c.save()
                        c.translate(*AAT)
                        c.scale(KS2, KS2)
                        arjuna(c, t, at=(0, 0), solo=True, ask=True)
                        c.restore()

                    with_alpha(c, ramp(t, s0 + 8.8, s0 + 9.8), asker)
                c.save()
                c.translate(*kat)
                c.scale(ks, ks)
                krishna(c, t, at=(0, 0), solo=True)
                hands(c, t, at=(0, 0), ring=bump(t, s0 + 5.4, 0.5, 2.0, 0.7))
                c.restore()
            c.restore()

        with_alpha(c, a, stage)
        if part == 'arjuna':
            claims(c, t, s0, a)
        if part == 'self':
            light(c, hx, hy, 24 * kr, a, t, 1.0 + 0.9 * ramp(t, s0 + 1.6, s0 + 3.6))
            # its light runs down the arm into the hands: this is how it guides the intellect
            ga = a * ramp(t, s0 + 4.6, s0 + 5.2) * (1 - ramp(t, s0 + 7.9, s0 + 8.5))
            beads(c, [ksolo(q, ks, kat) for q in ((2, -66), (30, -95), (55, -64), (78, -84))], s0 + 4.6, t, ga, 1.5, 2, 7.5 * kr)
            # and it reaches the one who asks
            gb = a * ramp(t, s0 + 9.7, s0 + 10.3)
            ax, ay = AAT[0] + 2, AAT[1] - KS2 * FS * 198
            beads(c, arc((hx, hy), (ax, ay), 64), s0 + 9.7, t, gb, 2.2, 4, 7.0, trail=0.55)
            light(c, ax, ay, 8, gb * ramp(t, s0 + 10.6, s0 + 11.6), t, 0.75)
        name, skt = NAMES[part]
        tag(c, name, skt, 540, 1268, a * ramp(t, s0 + 1.3, s0 + 2.0))
        minimap(c, t, part, a * ramp(t, s0 + 0.6, s0 + 1.4))


# ---------------- the words ----------------
def scene_text(c, t):
    acc = font('fr500i', 46)
    # 1 cover
    i = 0
    text(c, "Know yourself · Arjuna's chariot", MX, 300 + slide(t, i, 0.0), font('in500', 32), TERRA, sa(t, i, 0.0))
    for k, ln in enumerate(['Who is', 'driving you?']):
        text(c, ln, MX, 430 + k * 108 + slide(t, i, 0.25), font('fr600', 100), NAVY, sa(t, i, 0.25))
    block(c, ['The psychological structure', 'of a human being, in one picture'], MX, 652 + slide(t, i, 0.6), font('fr400i', 50), SLATE, sa(t, i, 0.6), 62)
    # 2 the picture
    i = 1
    yh = head(c, t, i, 'One picture of you')
    body(c, t, i, 'Arjuna rides. Krishna drives. The Katha Upanishad reads a chariot as a person.', yh + 100, 0.4)
    text(c, 'Take it apart, one piece at a time.', MX, yh + 232 + slide(t, i, 3.2), acc, TERRA_DK, sa(t, i, 3.2))
    source(c, t, i, 'Katha Upanishad 1.3.3 to 4 · Bhagavad Gita 1.24')
    # 3 body
    i = 2
    yh = head(c, t, i, 'The chariot is the body')
    body(c, t, i, 'It carries everyone else, and goes where it is taken.', yh + 100, 0.4)
    source(c, t, i, 'Katha Upanishad 1.3.3')
    # 4 senses
    i = 3
    yh = head(c, t, i, 'The horses are the senses')
    body(c, t, i, 'Five of them. They pull toward the road, the world of things.', yh + 100, 0.4)
    source(c, t, i, 'Katha Upanishad 1.3.4')
    # 5 mind: it gathers, feels and asks
    i = 4
    yh = head(c, t, i, 'The reins are the mind')
    body(c, t, i, 'Manas gathers what the five senses bring, and feels every pull.', yh + 100, 0.4)
    text(c, 'It keeps asking: this or that?', MX, yh + 232 + slide(t, i, 3.4), acc, TERRA_DK, sa(t, i, 3.4))
    source(c, t, i, 'Katha Upanishad 1.3.3 · Samkhya Karika 27')
    # 6 intellect: it knows, weighs and decides
    i = 5
    s0 = S[i][0]
    yh = head(c, t, i, 'The grip is the intellect')
    body(c, t, i, ['Buddhi knows what is what.', 'It weighs, and it decides.'], yh + 100, 0.4, out=s0 + 4.6)
    for k, (w0, w1, hexc) in enumerate((('mind', ' asks: this or that?', L_MIND), ('intellect', ' answers: this.', L_INT))):
        d = 4.5 + 0.9 * k                              # the two names wear their layers' colours
        x, y, al = MX, yh + 100 + 60 * k + slide(t, i, d), sa(t, i, d)
        for s_, f_, h_ in (('The ', font('in400', 44), SLATE), (w0, font('in500', 44), mixhex(hexc['mid'], NAVY, 0.22)), (w1, font('in400', 44), SLATE)):
            text(c, s_, x, y, f_, h_, al)
            x += f_.measureText(s_)
    text(c, 'A steady grip makes a steady mind.', MX, yh + 232 + slide(t, i, 7.6), acc, TERRA_DK, sa(t, i, 7.6))
    source(c, t, i, 'Katha Upanishad 1.3.3 and 1.3.6 · Samkhya Karika 23')
    # 7 the I: it comes in behind the intellect and puts its name on the work
    i = 6
    s0 = S[i][0]
    yh = head(c, t, i, 'Arjuna is the I')
    body(c, t, i, ['Ahamkara, the I-maker.', 'The intellect decides. The I claims it.'], yh + 100, 0.4, out=s0 + 4.9)
    body(c, t, i, ['It pulls nothing and steers nothing.', 'It puts I and my on all of it.'], yh + 100, 4.8)
    text(c, 'So the chariot becomes my chariot.', MX, yh + 232 + slide(t, i, 7.8), acc, TERRA_DK, sa(t, i, 7.8))
    source(c, t, i, 'Bhagavad Gita 1.21 and 3.27 · Samkhya Karika 22 and 24')
    # 8 the Self: what it is, how it guides, and whom
    i = 7
    s0 = S[i][0]
    yh = head(c, t, i, 'Krishna is the Self')
    body(c, t, i, ['The seer, seated in every heart.', 'It watches all of it, and never fights.'], yh + 100, 0.4, out=s0 + 4.5)
    body(c, t, i, ['It guides by its light.', 'In that light the intellect sees the way.'], yh + 100, 4.4, out=s0 + 8.6)
    body(c, t, i, 'And when the I stops and asks, it answers.', yh + 100, 8.5)
    source(c, t, i, 'Bhagavad Gita 13.22 · 18.61 · 10.10 to 11 · 2.7')
    # 9 together
    i = 8
    yh = head(c, t, i, 'Now put it together')
    body(c, t, i, 'From the ground up. The light goes in last.', yh + 100, 0.4)
    # 10 who holds the reins
    i = 9
    yh = head(c, t, i, 'Who holds the reins?')
    s0, s1 = S[i]
    body(c, t, i, 'Loose reins: the horses run where they like.', yh + 100, 0.4, out=s0 + 4.2)
    a2 = ramp(t, s0 + 4.4, s0 + 5.2) * (1 - ramp(t, s1 - 0.6, s1))
    block(c, 'Held reins: they go where the seer points.', MX, yh + 100, font('in400', 44), SLATE, a2, 60)
    text(c, 'The seer never left the chariot.', MX, yh + 232, acc, TERRA_DK, ramp(t, s0 + 5.8, s0 + 6.6) * (1 - ramp(t, s1 - 0.6, s1)))
    source(c, t, i, 'Katha Upanishad 1.3.5 to 6')
    # 11 in your chart
    i = 10
    yh = head(c, t, i, 'In your chart')
    body(c, t, i, 'Four of these have a place there.', yh + 100, 0.4)
    source(c, t, i, "Brihat Jataka 2.1 · Sutram's teaching map", 4.0, right=True)
    # 12 end
    i = 11
    a = sa(t, i, 0.5)
    if a > 0:
        dy = slide(t, i, 0.5)
        for k, ln in enumerate(['Understand your', 'psychological pattern.']):
            text(c, ln, W / 2, 884 + k * 84 + dy, font('fr500i', 66), NAVY, a, 'center')
    a = sa(t, i, 1.4)
    if a > 0:
        dy = slide(t, i, 1.4)
        text(c, 'Sutram', W / 2, 1196 + dy, font('fr600', 128), NAVY, a, 'center')
        text(c, 'sutram.ca', W / 2, 1276 + dy, font('in500', 46), ORANGE_DK, a, 'center')
        text(c, 'Know yourself · Know your time', W / 2, 1344 + dy, font('in400', 36), SLATE, a, 'center')


LEGEND = [('Body', L_BODY), ('Senses', L_SENSE), ('Mind', L_MIND), ('Intellect', L_INT), ('The I', L_I), ('The Self', L_SELF)]


def draw_end(c, t):
    """the closing card keeps the whole picture, small, with the six names in their colours under it"""
    s0 = S[11][0]
    a = ramp(t, s0 + 0.3, s0 + 1.2)
    if a <= 0.003:
        return
    st = {p: (1.0, 0, 0, 1.0) for p in PARTS}

    def fn():
        c.save()
        c.translate(540, 500)
        c.scale(0.52, 0.52)
        c.translate(-540, -1105)
        whole(c, t, st, gait=0.3, dist=96 * 0.3 * (t - s0), ph=5.6 * t)
        c.restore()

    with_alpha(c, a, fn)
    f = font('in500', 29)
    dot, gap = 27, 26
    ws = [dot + f.measureText(n) for n, _ in LEGEND]
    x = (W - sum(ws) - gap * (len(ws) - 1)) / 2
    la = a * ramp(t, s0 + 0.7, s0 + 1.5)
    for (n, L), w in zip(LEGEND, ws):
        c.drawCircle(x + 9, 735, 9, paint(L['mid'], la))
        text(c, n, x + dot, 745, f, SLATE, la)
        x += w + gap


SURF = skia.Surface(W, H)


def render(t):
    c = SURF.getCanvas()
    c.clear(skia.Color(*BG))
    draw_whole(c, t)
    draw_solo(c, t)
    draw_end(c, t)
    scene_text(c, t)
    return SURF.makeImageSnapshot()


def stills(times, outdir=WORK + '/stills'):
    os.makedirs(outdir, exist_ok=True)
    for t in times:
        img = render(float(t))
        p = f'{outdir}/t{float(t):05.1f}.png'
        img.save(p, skia.kPNG)
        print(p)


def scenes(outdir=WORK + '/scenes'):
    if os.path.isdir(outdir):
        shutil.rmtree(outdir)
    os.makedirs(outdir, exist_ok=True)
    names = []
    for n, (s0, s1) in enumerate(S):
        f0, f1 = round(s0 * FPS), round(s1 * FPS)
        final = f'{outdir}/scene{n + 1:02d}.mp4'
        tmp = f'{outdir}/scene{n + 1:02d}.tmp.mp4'
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
               '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for k in range(f0, f1):
            arr = render(k / FPS).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
            pr.stdin.write(arr.tobytes())
        pr.stdin.close()
        if pr.wait() == 0:
            os.replace(tmp, final)
            names.append(final)
            print('scene', n + 1, f1 - f0, 'frames', flush=True)
        else:
            sys.exit(f'scene {n + 1} failed')
    with open(f'{outdir}/list.txt', 'w') as fh:
        for p in names:
            fh.write(f"file '{p}'\n")


def build():
    """scenes, then join, drone and mux into posts/<ID>/<ID>-1.mp4, an X copy at 720x1280 and the cover still"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from tanpura import drone
    scenes()
    out = os.path.join(REPO, 'posts', ID)
    os.makedirs(out, exist_ok=True)
    run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
    run('-f', 'concat', '-safe', '0', '-i', WORK + '/scenes/list.txt', '-c', 'copy', WORK + '/video.tmp.mp4')
    os.replace(WORK + '/video.tmp.mp4', WORK + '/video.mp4')
    drone(TOTAL, WORK + '/drone.wav')
    run('-i', WORK + '/video.mp4', '-i', WORK + '/drone.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
        '-shortest', '-movflags', '+faststart', WORK + '/final.tmp.mp4')
    shutil.move(WORK + '/final.tmp.mp4', f'{out}/{ID}-1.mp4')
    run('-i', f'{out}/{ID}-1.mp4', '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', WORK + '/x.tmp.mp4')
    shutil.move(WORK + '/x.tmp.mp4', f'{out}/{ID}-x.mp4')
    run('-ss', '3.0', '-i', f'{out}/{ID}-1.mp4', '-frames:v', '1', '-q:v', '2', f'{out}/{ID}-1.jpg')
    print('built', out)


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        stills(sys.argv[2:])
    elif sys.argv[1] == 'build':
        build()
    else:
        scenes()
