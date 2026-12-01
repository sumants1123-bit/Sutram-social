"""The chariot: one picture of the whole inner world (Sutram Reel, asked for by Sumant on Tue 1 Dec 2026).

Sumant, 6:42 PM Toronto: "create a just one post animation of chariot, break it down like how you would make a 3D and put it
together, and tell which one is self, which one is Atman, which one is mind, which one is intellect, and which one is observer, and
which one is ego. So that in one picture, through famous Mahabharata, one picture, it becomes whole psychological structure inside
becomes clear. And that will become a post in itself." Asked who Krishna stands for, he picked "The Atman": Krishna, the driver,
is the Atman, the observer who guides; his grip on the reins is the intellect; Arjuna is the I (ego).

What each part is, and where it comes from (all opened on 1 Dec 2026):
  chariot = body, reins = mind, horses = senses, roads = sense objects: Katha Upanishad 1.3.3 and 1.3.4, tr. Swami Paramananda
      (The Upanishads, 1919; Project Gutenberg 3283). The Katha names the intellect the driver (1.3.3, and 1.3.9 "a discriminative
      intellect for the driver"); in this picture the intellect is the driver's grip, because Sumant chose Krishna for the Atman.
  Krishna = the Atman: Gita 13.22 "the Supreme Purusha in this body is also called the Looker-on"; 18.61 "The Lord, O Arjuna,
      dwells in the hearts of all beings"; 1.24-25 he drives as Hrishikesha, lord of the senses (hrishika, sense; isha, lord:
      Shabda-Sagara, via wisdomlib.org). Gita tr. Swami Swarupananda (1909).
  Arjuna = the I: Gita 3.27 "With the understanding deluded by egoism, man thinks, 'I am the doer.'"; 2.9 "I shall not fight";
      2.7 "I am Your disciple. Instruct me who have taken refuge in You."

PARTS, subtlest first (the order Samkhya and Katha 1.3.10-11 give): Krishna, his grip, Arjuna, the reins, the horses, the chariot,
the road. scene(P, show) draws the picture with each part placed by show[part] = (u, a): u 0 = in place, 1 = pulled apart (the
exploded view), a = how visible."""
import math

W, H = 1080.0, 1920.0
GROUND = 1352.0
INK, TERRA, BRASS, GOLD, GOLD_LT = '#1E2A44', '#B4643F', '#A9813A', '#D9A441', '#F6E3B0'
SAGE, SAGE_D, BLUE, APRICOT, LAV = '#E3EADF', '#5E8A6A', '#E2EAF1', '#FBE6D5', '#ECE6F6'
KRISHNA_SKIN, KRISHNA_DK = '#7D9CCB', '#4F6E9F'
ARJUNA_SKIN, ARJUNA_DK = '#E4B892', '#B98560'
YELLOW, YELLOW_DK = '#EBC660', '#B8902F'
HORSE, HORSE_DK = '#FFFDF8', '#3A4660'

PARTS = ['krishna', 'grip', 'arjuna', 'reins', 'horses', 'chariot', 'road']
# where each part goes in the exploded view (dx, dy, scale): apart along the picture's depth, nothing overlapping
APART = {'krishna': (-40, -470, 1.0), 'grip': (-150, -250, 1.0), 'arjuna': (150, -430, 1.0), 'reins': (-60, -40, 1.0),
         'horses': (-40, 170, 1.0), 'chariot': (110, 210, 1.0), 'road': (0, 330, 1.0)}


def _horse(x, y, k=1.0, lift=0.0):
    """one white horse galloping left; (x, y) is the front of its chest; lift raises the forelegs a little"""
    s = lambda v: v * k
    p = []
    # tail, hind legs (behind the body)
    p.append(f'<path d="M{x + s(212)},{y - s(6)} C{x + s(262)},{y + s(4)} {x + s(276)},{y + s(52)} {x + s(258)},{y + s(98)}" fill="none" stroke="{HORSE_DK}" stroke-width="{s(9):.1f}" stroke-linecap="round" opacity=".85"/>')
    for dx, a1, a2 in ((168, 38, 18), (188, 22, -8)):
        kx, ky = x + s(dx) + s(26) * math.sin(math.radians(a1)), y + s(48) + s(70) * math.cos(math.radians(a1))
        fx, fy = kx + s(70) * math.sin(math.radians(a2)), ky + s(78) * math.cos(math.radians(a2))
        p.append(f'<path d="M{x + s(dx)},{y + s(40)} L{kx:.1f},{ky:.1f} L{fx:.1f},{fy:.1f}" fill="none" stroke="{HORSE_DK}" stroke-width="{s(14):.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
        p.append(f'<path d="M{x + s(dx)},{y + s(40)} L{kx:.1f},{ky:.1f} L{fx:.1f},{fy:.1f}" fill="none" stroke="{HORSE}" stroke-width="{s(9):.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
    # body
    p.append(f'<path d="M{x},{y + s(6)} C{x + s(10)},{y - s(30)} {x + s(70)},{y - s(42)} {x + s(130)},{y - s(36)} C{x + s(190)},{y - s(32)} {x + s(226)},{y - s(14)} {x + s(222)},{y + s(22)} '
             f'C{x + s(218)},{y + s(58)} {x + s(170)},{y + s(66)} {x + s(110)},{y + s(62)} C{x + s(56)},{y + s(60)} {x + s(6)},{y + s(52)} {x},{y + s(6)} Z" '
             f'fill="{HORSE}" stroke="{HORSE_DK}" stroke-width="{s(2.6):.1f}"/>')
    # forelegs, raised in the gallop
    for dx, a1, a2 in ((18, -58 - lift, 40), (44, -30 - lift * .6, 64)):
        kx, ky = x + s(dx) - s(62) * math.sin(math.radians(-a1)), y + s(44) + s(62) * math.cos(math.radians(-a1))
        fx, fy = kx + s(60) * math.sin(math.radians(a2)) * -.25, ky + s(60) * math.cos(math.radians(a2))
        p.append(f'<path d="M{x + s(dx)},{y + s(36)} L{kx:.1f},{ky:.1f} L{fx:.1f},{fy:.1f}" fill="none" stroke="{HORSE_DK}" stroke-width="{s(14):.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
        p.append(f'<path d="M{x + s(dx)},{y + s(36)} L{kx:.1f},{ky:.1f} L{fx:.1f},{fy:.1f}" fill="none" stroke="{HORSE}" stroke-width="{s(9):.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
    # neck and head
    p.append(f'<path d="M{x + s(8)},{y + s(4)} C{x - s(6)},{y - s(40)} {x - s(10)},{y - s(78)} {x - s(30)},{y - s(108)} '
             f'L{x - s(44)},{y - s(124)} C{x - s(58)},{y - s(118)} {x - s(78)},{y - s(96)} {x - s(92)},{y - s(78)} '
             f'C{x - s(98)},{y - s(70)} {x - s(92)},{y - s(60)} {x - s(80)},{y - s(62)} C{x - s(66)},{y - s(66)} {x - s(52)},{y - s(76)} {x - s(38)},{y - s(80)} '
             f'C{x - s(26)},{y - s(56)} {x + s(10)},{y - s(36)} {x + s(52)},{y - s(30)} Z" fill="{HORSE}" stroke="{HORSE_DK}" stroke-width="{s(2.6):.1f}" stroke-linejoin="round"/>')
    # ear, eye, mane
    p.append(f'<path d="M{x - s(40)},{y - s(120)} L{x - s(36)},{y - s(144)} L{x - s(26)},{y - s(118)}" fill="{HORSE}" stroke="{HORSE_DK}" stroke-width="{s(2.2):.1f}" stroke-linejoin="round"/>')
    p.append(f'<circle cx="{x - s(56)}" cy="{y - s(98)}" r="{s(3.4):.1f}" fill="{HORSE_DK}"/>')
    for i in range(5):
        u = i / 4.0
        mx, my = x - s(30) + s(38) * u, y - s(110) + s(78) * u
        p.append(f'<path d="M{mx:.1f},{my:.1f} q{s(18):.1f},{s(-2):.1f} {s(24):.1f},{s(10):.1f}" fill="none" stroke="{HORSE_DK}" stroke-width="{s(3.4):.1f}" stroke-linecap="round" opacity=".7"/>')
    return ''.join(p)


HORSES = [(250, 1080, .9, 0), (222, 1096, .94, 4), (194, 1112, .97, 0), (166, 1128, 1.0, 6), (138, 1144, 1.03, 2)]   # back to front
MOUTHS = [(x - 86 * k, y - 66 * k) for x, y, k, _ in HORSES]
HANDS = (538.0, 1004.0)


def part_svg(name, P=None):
    o = []
    if name == 'road':
        o.append(f'<path d="M30,{GROUND} H1050" stroke="{SAGE_D}" stroke-width="3" stroke-linecap="round" opacity=".7"/>')
        o.append(f'<path d="M30,{GROUND + 18} L1050,{GROUND + 18} L1050,{GROUND + 96} L30,{GROUND + 96} Z" fill="{SAGE}" opacity=".8"/>')
        for x in range(60, 1050, 92):
            o.append(f'<path d="M{x},{GROUND + 56} h44" stroke="{SAGE_D}" stroke-width="3" stroke-linecap="round" opacity=".45"/>')
    if name == 'chariot':
        # the pole to the yoke, the body, the flag, the wheel
        o.append(f'<path d="M566,1178 C470,1170 400,1146 318,1078" fill="none" stroke="{BRASS}" stroke-width="10" stroke-linecap="round"/>')
        o.append(f'<path d="M300,1040 L332,1116" stroke="{BRASS}" stroke-width="9" stroke-linecap="round"/>')
        o.append(f'<path d="M872,1074 V744" stroke="{BRASS}" stroke-width="6" stroke-linecap="round"/>')
        o.append(f'<path d="M872,748 L760,786 L872,826 Z" fill="{TERRA}" opacity=".9"/>')
        o.append(f'<path d="M548,1066 C540,1100 548,1150 568,1188 L888,1188 L894,1070 Z" fill="{APRICOT}" stroke="{TERRA}" stroke-width="3" stroke-linejoin="round"/>')
        o.append(f'<path d="M536,1066 H904" stroke="{TERRA}" stroke-width="7" stroke-linecap="round"/>')
        for x in range(600, 890, 48):
            o.append(f'<path d="M{x},1080 V1176" stroke="{TERRA}" stroke-width="2" opacity=".35"/>')
        cx, cy, R = 778.0, GROUND - 122, 122.0
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{TERRA}" stroke-width="10"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{R - 16}" fill="none" stroke="{TERRA}" stroke-width="2.4" opacity=".6"/>')
        for i in range(12):
            a = math.pi * 2 * i / 12
            o.append(f'<path d="M{cx + 24 * math.cos(a):.1f},{cy + 24 * math.sin(a):.1f} L{cx + (R - 16) * math.cos(a):.1f},{cy + (R - 16) * math.sin(a):.1f}" stroke="{TERRA}" stroke-width="4" stroke-linecap="round"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="22" fill="{APRICOT}" stroke="{TERRA}" stroke-width="5"/>')
    if name == 'horses':
        for x, y, k, lift in HORSES:
            o.append(_horse(x, y, k, lift))
    if name == 'reins':
        for mx, my in MOUTHS:
            o.append(f'<path d="M{HANDS[0]},{HANDS[1]} Q{(HANDS[0] + mx) / 2:.1f},{max(HANDS[1], my) + 26:.1f} {mx:.1f},{my:.1f}" fill="none" stroke="{TERRA}" stroke-width="3" stroke-linecap="round"/>')
    if name == 'arjuna':
        # standing behind Krishna, above the rail; his bow lowered
        o.append(f'<path d="M760,1066 C752,1010 760,968 790,948 C820,968 830,1010 822,1066 Z" fill="#F4EEE2" stroke="{ARJUNA_DK}" stroke-width="2.4"/>')
        o.append(f'<path d="M782,948 C766,964 758,1000 742,1030" fill="none" stroke="{ARJUNA_SKIN}" stroke-width="15" stroke-linecap="round"/>')
        o.append(f'<path d="M800,950 C820,980 836,1000 846,1030" fill="none" stroke="{ARJUNA_SKIN}" stroke-width="15" stroke-linecap="round"/>')
        o.append(f'<circle cx="791" cy="914" r="28" fill="{ARJUNA_SKIN}" stroke="{ARJUNA_DK}" stroke-width="2.2"/>')
        o.append(f'<path d="M764,898 L770,862 L780,882 L791,852 L802,882 L812,862 L818,898 Z" fill="{YELLOW}" stroke="{YELLOW_DK}" stroke-width="2"/>')
        o.append(f'<path d="M858,862 C900,930 900,1010 852,1080" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
        o.append(f'<path d="M858,862 L852,1080" stroke="{INK}" stroke-width="1.4" opacity=".7"/>')
    if name == 'krishna':
        # seated at the front, facing the horses; a light at his heart
        o.append(f'<path d="M574,1066 C566,1020 574,986 600,970 C628,986 638,1020 632,1066 Z" fill="{YELLOW}" stroke="{YELLOW_DK}" stroke-width="2.4"/>')
        o.append(f'<circle cx="602" cy="934" r="27" fill="{KRISHNA_SKIN}" stroke="{KRISHNA_DK}" stroke-width="2.2"/>')
        o.append(f'<path d="M577,918 L582,884 L592,900 L602,872 L612,900 L622,884 L627,918 Z" fill="{YELLOW}" stroke="{YELLOW_DK}" stroke-width="2"/>')
        o.append(f'<path d="M616,878 C640,846 668,846 676,866 C660,862 642,868 628,886" fill="#3E8E7E" stroke="#2E6E62" stroke-width="1.6"/>')
        o.append(f'<circle cx="664" cy="862" r="5" fill="#2A4E8C"/>')
    if name == 'grip':
        # his arms reach forward to the reins; the hands hold them
        o.append(f'<path d="M592,972 C574,984 556,994 {HANDS[0] + 6},{HANDS[1]}" fill="none" stroke="{KRISHNA_SKIN}" stroke-width="15" stroke-linecap="round"/>')
        o.append(f'<path d="M612,976 C596,996 568,1004 {HANDS[0] + 10},{HANDS[1] + 6}" fill="none" stroke="{KRISHNA_SKIN}" stroke-width="15" stroke-linecap="round"/>')
        o.append(f'<circle cx="{HANDS[0] + 4}" cy="{HANDS[1] + 3}" r="11" fill="{KRISHNA_SKIN}" stroke="{KRISHNA_DK}" stroke-width="2"/>')
    return ''.join(o)


def light(cx, cy, r, P=None, k='cl'):
    return (f'<defs><radialGradient id="{k}h"><stop offset="0" stop-color="{GOLD_LT}" stop-opacity=".95"/><stop offset=".45" stop-color="{GOLD_LT}" stop-opacity=".4"/>'
            f'<stop offset="1" stop-color="{GOLD_LT}" stop-opacity="0"/></radialGradient><radialGradient id="{k}c" cx=".38" cy=".38" r=".75"><stop offset="0" stop-color="#FFF6DC"/>'
            f'<stop offset="1" stop-color="{GOLD}"/></radialGradient></defs><circle cx="{cx}" cy="{cy}" r="{r * 3.2:.1f}" fill="url(#{k}h)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{k}c)"/>')


ORDER_DRAW = ['road', 'chariot', 'horses', 'reins', 'arjuna', 'krishna', 'grip']    # painter's order (back to front)


def scene(P=None, show=None):
    """the picture; show[part] = (u, a): 0 in place, 1 pulled apart; a how visible"""
    show = show or {}
    o = []
    for name in ORDER_DRAW:
        u, a = show.get(name, (0.0, 1.0))
        if a <= 0.003:
            continue
        dx, dy, sc = APART[name]
        tx, ty = dx * u, dy * u
        o.append(f'<g class="pt pt-{name}" opacity="{a:.3f}" transform="translate({tx:.1f} {ty:.1f})">{part_svg(name, P)}'
                 + (light(603, 1012, 13, P, 'kh') if name == 'krishna' else '') + '</g>')
    return ''.join(o)
