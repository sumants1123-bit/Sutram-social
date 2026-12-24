#!/usr/bin/env python3
"""Muse's carousels (muse/posts.json, read from her PDF by tools/muse_parse.py) in Sutram's looks.

    python3 tools/muse.py <n> [<n> ...]        n = the post's index in muse/posts.json

Sumant, Mon 7 Dec 2026: Muse writes the content, "only your job will be to design and put this content nicely".
Muse's file: "Every word on the image and in the caption comes from this file. Do not rewrite, shorten, or improve the
wording." So this only lays her words out. A slide's words may become a label (the words before its first colon), a lead,
a body and a closing line; a parenthesis is set smaller; the first letter after a label becomes a capital. Nothing is
added but the frame (the mark, Sutram, asksutram.com) and the swipe cue on the cover. A graha post gets one more slide,
the 'Check your own chart' line of its own caption. A date the engine disagrees with changes only through FIX below,
and every FIX is told to Sumant before the post goes out.

The look: the cream 'day' of tools/look.py (the gemstone post he loved, 18 Nov) with the mandala corners and his mark
in the footer, which he asked for that day; big sky days in the dark 'night' twin, so the grid mixes cream and dark.

Sumant, 7 Dec 9:23 AM: "Design do better again, remove sun from every post", the sun being the graha ball on each slide.
So no inner slide carries a graha ball any more (nor the Moon over the Moon-sign tables, nor a ball in the chart or the
graha list); only the cover keeps its one drawing. Inner slides carry their number at the foot instead.
Muse's text file of 7 Dec 9:31 AM (muse/muse-posts-7dec-text.txt) is word for word the PDF's, but for a new first post,
The Whole Sky, Not One Planet, which replaces both Saturn posts. Her house rule, call the planets grahas, is applied
by house() below (a gloss that explains the word stays), and told to Sumant like a FIX."""
import json, os, re, sys, html as H
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'reel'))
from noperiods import tidy, found, caption as no_periods
import look as L
import render_look as RL
from playwright.sync_api import sync_playwright
from PIL import Image

POSTS = os.path.join(REPO, 'muse', 'posts.json')

# Dates the engine (tools in _private/your2027, Swiss Ephemeris, Lahiri) disagrees with. (old, new, why)
FIX = {
    2: [('Jupiter turns backward on Dec 13', 'Jupiter turns backward on Dec 12', 'the engine has Jupiter turning backward Sat 12 Dec, 7:31 PM Toronto (13 Dec is the date in UTC); her own Big Sky post says Dec 12, 7:30 PM'),
        ('Three days later Jupiter', 'Two days later Jupiter', 'Saturn turns forward Thu 10 Dec 7:30 PM and Jupiter backward Sat 12 Dec 7:31 PM: two days apart'),
        ('72 hours apart', '48 hours apart', 'Thu 10 Dec 7:30 PM to Sat 12 Dec 7:31 PM is 48 hours')],
    5: [('It rules your energy, your blood, your muscles, your land and property, and your younger siblings.', 'It rules your energy, your land and property, and your younger siblings.', 'brief, 9 Dec: never link grahas to body parts')],
    6: [('It rules your words, your numbers, your hands, and how you pick up a new skill.', 'It rules your words, your numbers, and how you pick up a new skill.', 'brief, 9 Dec: never link grahas to body parts')],
    8: [(' Venus does not need money, it needs attention.', '', 'brief, 9 Dec: no "not this, but that" sentences')],
    37: [(' It is not actually going backward.', '', 'brief, 9 Dec: no "not this, but that" sentences'),
         ('Retrograde does not mean weak. The old books say the opposite: a backward-moving', 'The old books say a backward-moving', 'brief, 9 Dec: no "not this, but that" sentences'),
         (' It has more power, not less.', '', 'brief, 9 Dec: no "not this, but that" sentences'),
         ('That is not the sky working against you. ', '', 'brief, 9 Dec: no "not this, but that" sentences'),
         ('Backward is not broken. It is review.', 'Review, fix, finish, return.', 'brief, 9 Dec: no "not this, but that" sentences'),
         ('A graha turns retrograde when', 'A graha, one of the nine in your chart, turns retrograde when', 'brief, 9 Dec: each Sanskrit term explained where it first appears')],
    38: [('Sunday, Mar 1, 2027', 'Monday, Mar 1, 2027', 'Mar 1, 2027 is a Monday; the engine has Jupiter meeting Ketu Mon 1 Mar, 6:04 AM Toronto, both at 25.5 degrees Cancer in Ashlesha')],
}

# Short versions. Sumant, Wed 9 Dec 2026 1:55 PM, on the Jupiter post once the course brief covered Muse's posts
# ("no predictions"): "post a short version". The dates and the one question stay, in her words. The Moon-sign lines,
# the lines that say how the four months will go, and the 'not this, but that' sentences are left out. The closing line
# is the 'Check your own chart' line of her own Jupiter post (7), because hers pointed at the Moon-sign slides.
SHORT = {
    33: dict(
        subtitle='Dec 12, 7:30 PM, to Apr 12, 2027. A season of review.',
        slides=['Jupiter, the teacher graha (graha is the Sanskrit word for a planet), turns backward in Leo on Saturday, Dec 12, at 7:30 PM. It moves forward again on Monday, Apr 12, 2027.',
                'When a graha moves backward, its work turns inward. Jupiter is about growth, wisdom, and big plans. Backward, Jupiter asks: what did you start, and is it still worth growing?',
                'Check your own chart: open your free chart on sutram.ca, find Jupiter, and see which sign and house it sits in.'],
        caption=['Jupiter, the teacher graha (graha is the Sanskrit word for a planet), turns backward in Leo on Saturday, Dec 12, at 7:30 PM, and it moves forward again on Monday, Apr 12, 2027. When a graha moves backward, its work turns inward, and Jupiter is about growth, wisdom, teachers, and big plans. So the question for these four months is simple: what did you start earlier this year, and is it still worth growing?',
                 'Check your own chart: open your free chart on sutram.ca, find Jupiter, and see which sign and house it sits in.']),
}

# The opening rule. Sumant, Wed 9 Dec 2026 9:50 AM: every video and post opens with the topic in plain words, no astrology
# or philosophy words, and at the bottom what you learn about your chart. Her subtitle is already the plain words, so on
# the cover it becomes the title and the graha moves to the foot, as on the Reels ('What you will learn'); the caption
# opens with the same line. Venus onward (built 12 Dec); Jupiter added 19 Dec, before it goes out Mon 21 Dec (its subtitle is not plain
# enough for a cover, so its title is given). Sun to Mercury went out with her first covers.
OPEN = {7: dict(title='Wisdom, growth, and good teachers', learn='Jupiter in your chart'),
        8: dict(learn='Venus in your chart'), 9: dict(learn='Saturn in your chart'),
        10: dict(learn='Rahu in your chart'), 11: dict(learn='Ketu in your chart'),
        # a sky post: her title says 'Retrograde', so the plain words are her own from slide 2, and the label says what kind of post it is
        37: dict(title='Review, fix, finish, return', learn='Retrograde grahas in your chart', kick='Current sky · In plain words')}
OPEN_KICK = 'Know yourself · In plain words'

GRAHAS = ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu']

# How each post is dressed: id, look, kicker (from the file's own words), the cover's drawing,
# and the chart on the 'Check your own chart' slide. Cream for the series, the dark twin for big sky days and the two sky extras.
G_KIND = {'Sun': 'sun', 'Moon': 'moon', 'Mars': 'mars', 'Mercury': 'mercury', 'Jupiter': 'jupiter', 'Venus': 'venus', 'Saturn': 'saturn', 'Rahu': 'rahu', 'Ketu': 'ketu'}
BIG_R = {'sun': 84, 'moon': 128, 'mars': 92, 'mercury': 84, 'jupiter': 110, 'venus': 92, 'saturn': 100, 'rahu': 96, 'ketu': 96}
ORDINAL = ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th', '11th', '12th']
SIGN_RULER = {'Aries': 'Mars', 'Taurus': 'Venus', 'Gemini': 'Mercury', 'Cancer': 'Moon', 'Leo': 'Sun'}


def orb(kind, r):
    return {'kind': kind, 'r': r, **({'rings': True} if kind == 'sun' and r > 40 else {'rings': False} if kind == 'sun' else {})}


def design(n, p):
    """the look of post n, from its section and header in Muse's file"""
    if n == 2:
        return dict(id='muse-whole-sky', look='night', kicker='The Whole Sky', art=[orb('saturn', 96), orb('jupiter', 108), orb('mars', 80)], orbgap=40, chart={'lit': None})
    sec, head = p['section'], p['header']; moon_chart = {'lit': 1}
    if sec.startswith('The 9 Grahas'):
        g = next(x for x in G_KIND if f': {x} in' in head or f'The {x} in' in head); k = G_KIND[g]; i = list(G_KIND).index(g) + 1
        return dict(id=f'muse-graha-{i}-{k}', look='day', kicker='The 9 Grahas in Plain Words', art=[orb(k, BIG_R[k])], cta_from_caption=True, chart={'lit': 1})
    if sec.startswith('The 12 Houses'):
        h = int(re.search(r'The (\d+)(st|nd|rd|th) house', head).group(1))
        return dict(id=f'muse-house-{h}', look='day', kicker='The 12 Houses in Plain Words', art_chart=h, cta_from_caption=True, chart={'lit': h})
    if sec.startswith('The 5 Signs'):
        m = re.search(r': (\w+) in plain words', head)
        if m and m.group(1) in SIGN_RULER:
            sign = m.group(1); k = G_KIND[SIGN_RULER[sign]]
            return dict(id=f'muse-sign-{sign.lower()}', look='day', kicker='The 5 Signs in Plain Words', art=[orb(k, BIG_R[k])], cta_from_caption=True, chart=moon_chart)
        if 'Sade Sati' in head:
            return dict(id='muse-extra-sade-sati', look='day', kicker='In Plain Words', art=[orb('saturn', 92), orb('moon', 70)], cta_from_caption=True, chart=moon_chart)
        if 'Atmakaraka' in head:
            return dict(id='muse-extra-atmakaraka', look='day', kicker='In Plain Words', art=[orb(G_KIND[g], 30) for g in GRAHAS[:7]], orbgap=14, cta_from_caption=True, chart={'lit': 1})
        if 'Kaal Sarp' in head:
            return dict(id='muse-extra-kaal-sarp', look='day', kicker='Myth vs Classics', art=[orb('rahu', 84), orb('ketu', 84)], cta_from_caption=True, chart={'lit': 1})
        if 'How to read 2027' in head:
            return dict(id='muse-extra-read-2027', look='day', kicker='How to Read 2027', art=[orb('saturn', 70), orb('jupiter', 84), orb('moon', 62)], cta_from_caption=True, chart=moon_chart)
    if sec.startswith('Big Sky Days'):
        if 'Mars Turns Backward' in head:
            return dict(id='muse-sky-mars-backward', look='night', kicker='Big Sky Day · Jan 10', art=[orb('mars', 110)], chart=moon_chart)
        if 'Jupiter Moves Back Into Cancer' in head:
            return dict(id='muse-sky-jupiter-cancer', look='night', kicker='Big Sky Day · Jan 24', art=[orb('jupiter', 120)], chart=moon_chart)
        if 'Eclipse' in head:
            return dict(id='muse-sky-eclipse', look='night', kicker='Big Sky Day · Feb 6', art_html='eclipse', chart=moon_chart)
        return dict(id='muse-sky-jupiter-backward', look='night', kicker='Big Sky Day · Dec 12', art=[orb('jupiter', 120)], chart=moon_chart)
    if sec.startswith('Deep Extras'):
        if 'Retrograde' in head:
            return dict(id='muse-extra-retrograde', look='night', kicker='What Retrograde Really Means', art=[orb('saturn', 70), orb('jupiter', 92), orb('mars', 70)], chart={'lit': 1})
        if 'Ketu' in head:
            return dict(id='muse-extra-jupiter-ketu', look='night', kicker='Mar 1, 2027', art=[orb('jupiter', 104), orb('ketu', 84)], chart=moon_chart)
        if 'Dasha' in head:
            return dict(id='muse-extra-dasha', look='day', kicker='How a Dasha Works', art=[orb(G_KIND[g], 24) for g in ('Ketu', 'Venus', 'Sun', 'Moon', 'Mars', 'Rahu', 'Jupiter', 'Saturn', 'Mercury')], orbgap=10, chart=moon_chart)
    raise ValueError(f'no design for post {n}: {head}')


EXTRA_CSS = """
.cv-q{font:600 23px/1.3 Inter;letter-spacing:.24em;text-transform:uppercase;color:%(terra)s;margin-bottom:26px}
.swipe{position:absolute;right:74px;bottom:62px;font:600 19px/1 Inter;letter-spacing:.32em;text-transform:uppercase;color:%(brass)s}
.st{font-family:'Cormorant Garamond';font-weight:600;font-variant-numeric:lining-nums;color:%(ink)s;line-height:1.06;letter-spacing:-.005em;text-wrap:balance;max-width:900px}
.lead{font-family:'Cormorant Garamond';font-weight:600;font-variant-numeric:lining-nums;color:%(ink)s;line-height:1.1;text-wrap:balance;max-width:910px}
.gl{font:italic 500 .74em/1.2 'Cormorant Garamond';font-variant-numeric:lining-nums;color:%(ink2)s;letter-spacing:0}
.bd{font:400 38px/1.45 Inter;color:%(ink2)s;max-width:860px;text-wrap:balance}
.cl{font:italic 500 48px/1.2 'Cormorant Garamond';font-variant-numeric:lining-nums;color:%(terra)s;max-width:880px;text-wrap:balance}
.rule{display:flex;align-items:center;justify-content:center;gap:16px;margin-top:40px}
.rule i{display:block;width:92px;height:1.5px;background:%(line2)s}
.mrow{display:grid;grid-template-columns:320px 1fr;gap:22px;align-items:start;text-align:left;padding:22px 2px;border-top:1.5px solid %(line)s}
.mrow:last-child{border-bottom:1.5px solid %(line)s}
.mrow .sg{font:600 41px/1.05 'Cormorant Garamond';font-variant-numeric:lining-nums;color:%(ink)s}
.mrow .hs{font:600 18px/1.2 Inter;letter-spacing:.22em;text-transform:uppercase;color:%(terra)s;margin-top:10px}
.mrow .ad{font:400 33px/1.38 Inter;color:%(ink2)s;text-wrap:pretty}
.num{position:absolute;right:74px;bottom:62px;font:600 19px/1 Inter;letter-spacing:.32em;color:%(brass)s;font-variant-numeric:lining-nums tabular-nums}
.pill{display:inline-block;font:600 44px/1 Inter;color:%(ink)s;padding:24px 50px;border:2.5px solid %(ink)s;border-radius:999px;margin-top:44px}
"""


def esc(t):
    t = H.escape(str(t), quote=False).replace("'", '’')
    t = re.sub(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{1,2})(, (\d{4}))?', lambda m: m.group(1) + '&nbsp;' + m.group(2) + (',&nbsp;' + m.group(4) if m.group(3) else ''), t)
    t = re.sub(r'(\d{1,2}:\d{2}) (AM|PM)', r'\1&nbsp;\2', t)   # a date or a time never breaks across lines
    return re.sub(r'\b([A-Za-z]+(?:-[A-Za-z]+)+)\b', r'<span style="white-space:nowrap">\1</span>', t)   # nor does a hyphenated word


def cap(t):
    return t[:1].upper() + t[1:] if t else t


def words(t):
    return len(t.split())


def sentences(t):
    return [s for s in re.split(r'(?<=[.?!])\s+(?=[A-Z(])', t.strip()) if s]


def nd(t):
    """no periods on a slide (Sumant, 24 Dec 2026): each sentence on its own line instead"""
    return '<br>'.join(gloss(tidy(x)) for x in sentences(t)) if found(t) else gloss(t)


def gloss(t):
    """a parenthesis inside a lead is set smaller, as a gloss"""
    return re.sub(r'\(([^)]*)\)', lambda m: f'<span class="gl">({m.group(1)})</span>', esc(t))


def split_label(t):
    """'Strong Sun: calm confidence' -> ('Strong Sun', 'Calm confidence'); only a short label before the first colon"""
    m = re.match(r'^([A-Z][^:.?!]{1,44}):\s+(.+)$', t)
    if not m or words(m.group(1)) > 7: return None, t
    rest = m.group(2)
    if re.search(r'(^|\. )[A-Z][a-z]+: ', rest): return None, t       # a list of 'X: y.' pairs stays whole
    return m.group(1), cap(rest)


MOON_RX = re.compile(r'(Aries|Taurus|Gemini|Cancer|Leo|Virgo|Libra|Scorpio|Sagittarius|Capricorn|Aquarius|Pisces) Moon, (\d+(?:st|nd|rd|th)) house: ')


PAIR_RX = re.compile(r'(Sun|Moon|Mars|Mercury|Jupiter|Venus|Saturn|Rahu|Ketu): ([^.]+)\.')


def kind_of(t):
    if t.startswith('Check your own chart:'): return 'cta'
    if len(PAIR_RX.findall(t)) >= 4 and not PAIR_RX.sub('', t).strip(): return 'pairs'
    if len(MOON_RX.findall(t)) >= 2: return 'moons'
    if (len(sentences(t)) >= 2 and (words(t) > 12 or len(t) > 70)) or len(t) > 110: return 'prose'
    return 'statement'


def house(t, log):
    """The brief's rule (Sumant, 9 Dec 2026: it covers Muse's posts too): say graha, never planet. Her glosses of the word are
    kept as glosses but say it without the word planet, so the Sanskrit term is still explained the first time it appears."""
    for old, new in (('a graha, a shadow planet', 'a graha, one of the two shadow grahas'),
                     ('a graha, a planet', 'a graha, one of the nine in your chart'),
                     ('graha is the Sanskrit word for a planet', 'a graha is one of the nine that move through your chart')):
        if old in t:
            t = t.replace(old, new); log.append((old, new, 'brief: graha, never planet'))
    def sub(m):
        w = m.group(0); g = 'grahas' if w.lower().endswith('s') else 'graha'; g = g.capitalize() if w[0].isupper() else g
        log.append((w, g, 'house rule: grahas, never planets')); return g
    return re.sub(r'\b[Pp]lanets?\b', sub, t)


def clean(n, p, log):
    """the post with the house rule and the engine's FIXes applied to every word that is shown or posted"""
    q = dict(p); f = lambda t: fixed(n, house(t, log), log) if t else t
    for k in ('title', 'subtitle', 'question', 'check'): q[k] = f(p.get(k))
    q['slides'] = [f(t) for t in p['slides']]; q['caption'] = [f(t) for t in p['caption']]
    return q


def fixed(n, t, log):
    for old, new, why in FIX.get(n, []):
        if old in t:
            t = t.replace(old, new); log.append((old, new, why))
    return t


# ------------------------------------------------------------------ slides
def rule(P, s=1.0, mt=40):
    """two hairlines and the flame between them (the wisdom cards' rule)"""
    f = L.flame(0, 0, 30, P["flame"]).replace("<g", "<svg width=\"24\" height=\"30\" viewBox=\"-12 -30 24 30\"><g", 1) + '</svg>'
    return f'<div class="rule" style="margin-top:{mt * s:.0f}px"><i></i>{f}<i></i></div>'


def houses(sz):
    T, R, B, Lf, C = (sz / 2, 0), (sz, sz / 2), (sz / 2, sz), (0, sz / 2), (sz / 2, sz / 2)
    TL, TR, BR, BL = (0, 0), (sz, 0), (sz, sz), (0, sz)
    a, b, c, d = (sz / 4, sz / 4), (3 * sz / 4, sz / 4), (3 * sz / 4, 3 * sz / 4), (sz / 4, 3 * sz / 4)
    return {1: [T, b, C, a], 2: [TL, T, a], 3: [TL, a, Lf], 4: [Lf, a, C, d], 5: [Lf, d, BL], 6: [BL, d, B], 7: [B, d, C, c],
            8: [B, c, BR], 9: [BR, c, R], 10: [R, c, C, b], 11: [R, b, TR], 12: [TR, b, T]}


def chart_html(P, size, lit=None, orb=None, orb_house=1, s=1.0):
    """the North Indian chart in fine brass lines; lit: one house warmed; orb: a graha drawn in a house"""
    day = P['name'] == 'day'; line = P['brass'] if day else 'rgba(217,165,122,.75)'
    base = 'rgba(255,255,255,.72)' if day else 'rgba(255,240,214,.05)'; warm = '#FFEFCB' if day else 'rgba(217,165,122,.24)'
    Hs = houses(size); o = [f'<rect x="0" y="0" width="{size:.1f}" height="{size:.1f}" fill="{base}"/>']
    if lit: o.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in Hs[lit])}" fill="{warm}"/>')
    o.append(f'<g fill="none" stroke="{line}" stroke-width="2" stroke-linejoin="round"><rect x="0" y="0" width="{size:.1f}" height="{size:.1f}"/>'
             f'<line x1="0" y1="0" x2="{size:.1f}" y2="{size:.1f}"/><line x1="{size:.1f}" y1="0" x2="0" y2="{size:.1f}"/>'
             f'<polygon points="{size / 2:.1f},0 {size:.1f},{size / 2:.1f} {size / 2:.1f},{size:.1f} 0,{size / 2:.1f}"/></g>')
    ob = ''
    if orb:
        pts = Hs[orb_house]; cx = sum(x for x, _ in pts) / len(pts); cy = sum(y for _, y in pts) / len(pts)
        ob = f'<div style="position:absolute;left:{cx:.1f}px;top:{cy:.1f}px;transform:translate(-50%,-50%)">{RL.orb_box(orb, P, s)}</div>'
    return (f'<div style="position:relative;width:{size:.1f}px;height:{size:.1f}px;margin-bottom:{30 * s:.0f}px">'
            f'<svg width="{size:.1f}" height="{size:.1f}" style="display:block;overflow:visible">{"".join(o)}</svg>{ob}</div>')


def eclipse(P, size):
    """an annular eclipse: the Moon's dark disc inside the Sun, a ring of fire left round it"""
    r = size / 2; R = r * .62
    return (f'<svg width="{size:.0f}" height="{size:.0f}" viewBox="{-r:.1f} {-r:.1f} {size:.1f} {size:.1f}" style="display:block;overflow:visible">'
            f'<defs><radialGradient id="ecg"><stop offset=".55" stop-color="#FFB45A" stop-opacity=".55"/><stop offset="1" stop-color="#FFB45A" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="ecs" cx="45%" cy="40%"><stop offset="0" stop-color="#FFF4D6"/><stop offset=".6" stop-color="#FFC15A"/><stop offset="1" stop-color="#E8822E"/></radialGradient>'
            f'<radialGradient id="ecm" cx="40%" cy="35%"><stop offset="0" stop-color="#2A221C"/><stop offset="1" stop-color="#0B0806"/></radialGradient></defs>'
            f'<circle r="{r:.1f}" fill="url(#ecg)"/><circle r="{R:.1f}" fill="url(#ecs)"/><circle r="{R * .86:.1f}" fill="url(#ecm)"/></svg>')


def cover(p, D, P, s):
    o = []
    if D.get('art'): o.append(f'<div style="margin-bottom:{44 * s:.0f}px">{RL.orbs_row(D["art"], P, s, D.get("orbgap", 30))}</div>')
    if D.get('art_chart'): o.append(chart_html(P, 380 * s, D['art_chart'], None, 1, s))
    if D.get('art_html') == 'eclipse': o.append(f'<div style="margin-bottom:{36 * s:.0f}px">{eclipse(P, 340 * s)}</div>')
    if D.get('open'):   # the opening rule: the topic in plain words, and at the foot what you learn about your chart
        tt = D['open'].get('title') or p['subtitle']; size = 104 if len(tt) <= 28 else 94 if len(tt) <= 34 else 86
        o.append(f'<div class="t" style="font-size:{size * s:.1f}px;max-width:900px;text-wrap:balance">{esc(tt)}</div>')
        o.append(rule(P, s, 34))
        o.append(f'<div class="lab" style="font-size:{23 * s:.1f}px;margin-top:{44 * s:.0f}px">What you will learn</div>'
                 f'<div class="sub" style="margin-top:{14 * s:.0f}px;font-size:{52 * s:.1f}px">{nd(D["open"]["learn"])}</div>')
        return ''.join(o)
    if p.get('question'): o.append(f'<div class="cv-q" style="font-size:{23 * s:.1f}px">{esc(p["question"])}</div>')
    tt = p['title']; size = 112 if len(tt) <= 18 else 100 if len(tt) <= 26 else 88
    o.append(f'<div class="t" style="font-size:{size * s:.1f}px">{esc(tt)}</div>')
    if p.get('subtitle'): o.append(rule(P, s, 30) + f'<div class="sub" style="margin-top:{22 * s:.0f}px;font-size:{46 * s:.1f}px;max-width:860px">{nd(p["subtitle"])}</div>')
    return ''.join(o)


def statement(t, D, P, s):
    lab, rest = split_label(t); o = []
    if lab: o.append(f'<div class="lab" style="font-size:{23 * s:.1f}px;margin-bottom:{24 * s:.0f}px">{esc(lab)}</div>')
    n = len(rest); size = 124 if n <= 24 else 112 if n <= 40 else 98 if n <= 62 else 86 if n <= 90 else 76
    o.append(f'<div class="st" style="font-size:{size * s:.1f}px">{nd(rest)}</div>')
    o.append(rule(P, s, 40))
    return ''.join(o)


def prose(t, D, P, s, label=None):
    lab, rest = (label, t) if label else split_label(t)
    ss = sentences(rest); k = 1
    lead = ss[0]
    if words(lead) <= 6 and len(ss) > 1: lead += ' ' + ss[1]; k = 2
    more = ss[k:]; closing = None
    if more and words(more[-1]) <= 12 and (len(more) >= 2 or words(more[-1]) <= 9): closing = more.pop()
    o = []
    if lab: o.append(f'<div class="lab" style="font-size:{23 * s:.1f}px;margin-bottom:{24 * s:.0f}px">{esc(lab)}</div>')
    n = len(lead); size = 80 if n <= 60 else 72 if n <= 100 else 64 if n <= 140 else 58
    o.append(f'<div class="lead" style="font-size:{size * s:.1f}px">{nd(lead)}</div>')
    if more: o.append(f'<div class="bd" style="font-size:{40 * s:.1f}px;margin-top:{30 * s:.0f}px">{nd(" ".join(more))}</div>')
    if closing: o.append(f'<div class="cl" style="font-size:{50 * s:.1f}px;margin-top:{30 * s:.0f}px">{nd(closing)}</div>')
    return ''.join(o)


def cta(t, D, P, s):
    body = t[len('Check your own chart:'):].strip(); o = []
    if D.get('chart'): o.append(chart_html(P, 300 * s, D['chart'].get('lit'), D['chart'].get('orb'), D['chart'].get('house', 1), s))
    o.append(prose(cap(body), D, P, s, label='Check your own chart'))
    if 'sutram.ca' in body: o.append(f'<div class="pill" style="font-size:{44 * s:.1f}px">sutram.ca</div>')
    return ''.join(o)


def moons(t, D, P, s):
    parts = MOON_RX.split(t); head = parts[0].strip().rstrip(':'); rows = ''
    for i in range(1, len(parts), 3):
        sign, house, line = parts[i], parts[i + 1], parts[i + 2].strip()
        rows += (f'<div class="mrow" style="grid-template-columns:{320 * s:.0f}px 1fr;padding:{24 * s:.0f}px 2px"><div><div class="sg" style="font-size:{41 * s:.1f}px">{esc(sign)} Moon</div>'
                 f'<div class="hs" style="font-size:{18 * s:.1f}px">{esc(house)} house</div></div><div class="ad" style="font-size:{33 * s:.1f}px">{nd(cap(line))}</div></div>')
    return (f'<div class="lab" style="font-size:{23 * s:.1f}px;margin-bottom:{28 * s:.0f}px;max-width:900px">{esc(head)}</div>'
            f'<div style="width:930px">{rows}</div>')


def pairs(t, D, P, s):
    """'Sun: identity. Moon: feelings. ...': one centred row a graha, its name in ink and its word in terra italic"""
    rows = ''
    for g, w in PAIR_RX.findall(t):
        rows += (f'<div style="display:grid;grid-template-columns:1fr {44 * s:.0f}px 1fr;align-items:baseline;padding:{15 * s:.0f}px 0 {13 * s:.0f}px;border-top:1.5px solid {P["line"]}">'
                 f'<div class="st" style="font-size:{60 * s:.1f}px;text-align:right">{esc(g)}</div><div></div>'
                 f'<div class="cl" style="font-size:{56 * s:.1f}px;text-align:left">{esc(w)}</div></div>')
    return f'<div style="width:{760 * s:.0f}px;border-bottom:1.5px solid {P["line"]}">{rows}</div>'


def slide_html(kind, t, p, D, P, s):
    if kind == 'cover': return cover(p, D, P, s)
    return {'statement': statement, 'prose': prose, 'cta': cta, 'moons': moons, 'pairs': pairs}[kind](t, D, P, s)


def page(P, kicker, inner, seed, swipe=False, num=None):
    pal = dict(P); pal['line2'] = P['brass'] if P['name'] == 'day' else 'rgba(217,165,122,.5)'
    h = L.page(P, esc(kicker), inner, seed, 'mandala', 'seal')
    h = h.replace('</style>', (EXTRA_CSS % pal) + '</style>', 1)
    if swipe: h = h.replace('<div class="kick">', '<div class="swipe">Swipe &#8594;</div><div class="kick">', 1)
    elif num: h = h.replace('<div class="kick">', f'<div class="num">{num[0]}&#8202;/&#8202;{num[1]}</div><div class="kick">', 1)
    return h


def plan(n, p, D, log):
    """the slides of one post: (kind, text)"""
    out = [('cover', None)]
    norm = lambda x: re.sub(r'[^a-z0-9]+', ' ', x.lower()).strip()
    for k, t in enumerate(p['slides']):
        if k == 0 and norm(t) == norm(p['title']): continue   # Muse's first slide is the title itself: it is the cover, not a second slide
        out.append((kind_of(t), t))
    if D.get('cta_from_caption') and not any(k == 'cta' for k, _ in out):
        c = [x for x in p['caption'] if x.startswith('Check your own chart:')]
        if c: out.append(('cta', c[-1]))
    return out


def caption(n, p, log):
    first = (OPEN[n].get('title') or p.get('subtitle')) if n in OPEN else None
    paras = ([first] if first else []) + p['caption']   # the opening rule: plain words first
    return no_periods('\n\n'.join(paras)) + '\n\nsutram.ca\nsutram.ca/newsletter'       # Sumant, 9 Dec 2026: sutram.ca first now, asksutram.com goes private


def film(pg, html, fn, out, pid, i):
    """the cover as an 8 s loop (the gemstone post's moving cover): the graha breathes, the dust and the mandala's beads drift"""
    import shutil, subprocess
    open(fn, 'w').write(html.replace('</body>', f'<script>{RL.MOTION.replace("%MODE%", json.dumps("breathe"))}</script></body>')); pg.goto('file://' + fn); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(250)
    tmp = os.path.join(out, '_frames') + '/'; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    for f in range(240):
        pg.evaluate('(t)=>window.__fab(t)', f / 30); pg.screenshot(path=tmp + f'f{f:04d}.jpg', type='jpeg', quality=92)
    part = os.path.join(out, f'_{pid}-{i}.part.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', tmp + 'f%04d.jpg', '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=48000', '-shortest',
                    '-vf', 'scale=1080:1350:flags=lanczos,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-profile:v', 'high', '-level', '4.1', '-g', '30', '-keyint_min', '30',
                    '-sc_threshold', '0', '-bf', '2', '-flags', '+cgop', '-r', '30', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '96k', '-ar', '48000',
                    '-movflags', '+faststart', part], check=True)
    os.replace(part, os.path.join(out, f'{pid}-{i}.mp4')); shutil.rmtree(tmp, ignore_errors=True)


def render(n, motion=False):
    posts = json.load(open(POSTS)); D = design(n, posts[n]); pid = D['id']; P = L.PAL[D['look']]
    if n in OPEN: D = {**D, 'open': OPEN[n]}
    log = []; raw = {**posts[n], **SHORT[n]} if n in SHORT else posts[n]
    if n in SHORT: log.append(('the long post', 'the short version', 'Sumant, 9 Dec: post a short version'))
    p = clean(n, raw, log); sl = plan(n, p, D, log); cap_txt = caption(n, p, log)
    out = os.path.join(REPO, 'posts', pid); os.makedirs(out, exist_ok=True); outs = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
        for i, (kind, t) in enumerate(sl, 1):
            for s in (1, .96, .92, .88, .84, .8):
                if i == 1 and D.get('open'): kick = D['open'].get('kick', OPEN_KICK)                                        # the opening says no astrology word up top
                else: kick = '' if i == 1 and D['kicker'].lower() in p['title'].lower() else D['kicker']   # the cover does not say its title twice
                html = page(P, kick, slide_html(kind, t, p, D, P, s), i * 13 + n, swipe=(i == 1), num=(i, len(sl)))
                fn = os.path.join(out, f'_s{i}.html'); open(fn, 'w').write(html); pg.goto('file://' + fn); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
                ov = pg.evaluate("()=>{const b=document.querySelector('.body');return b.scrollHeight-b.clientHeight}")
                if ov <= 0: break
            if s < .92 or ov > 0: print(f'  ! {pid} slide {i} ({kind}): scale {s}, overflow {ov}px')
            raw = os.path.join(out, f'_raw{i}.png'); pg.screenshot(path=raw)
            if motion and i == 1: film(pg, html, fn, out, pid, i)
            os.remove(fn)
            o = os.path.join(out, f'{pid}-{i}.jpg'); Image.open(raw).convert('RGB').resize((1080, 1350), Image.LANCZOS).save(o, quality=93, optimize=True, progressive=True); os.remove(raw); outs.append(o)
        b.close()
    n_ = len(outs); cols = min(4, n_); rows = (n_ + cols - 1) // cols
    sheet = Image.new('RGB', (24 + cols * 384, 24 + rows * 474), (236, 230, 218) if P['name'] == 'day' else (5, 4, 3))
    for k, o in enumerate(outs):
        r, c = divmod(k, cols); sheet.paste(Image.open(o).resize((360, 450), Image.LANCZOS), (24 + c * 384, 24 + r * 474))
    sheet.save(os.path.join(out, f'{pid}-overview.jpg'), quality=88)
    open(os.path.join(REPO, 'captions', f'{pid}.txt'), 'w').write(cap_txt)
    json.dump(dict(id=pid, muse_index=n, header=p['header'], date=p.get('date'), slides=[[k, t] for k, t in sl], caption=cap_txt,
                   fixes=sorted(set(log)), look=D['look']), open(os.path.join(out, f'{pid}.json'), 'w'), indent=1, ensure_ascii=False)
    print(pid, '->', n_, 'slides', '| caption', len(cap_txt), 'chars', '| fixes:', sorted(set(x[:2] for x in log)))
    return outs


if __name__ == '__main__':
    for a in sys.argv[1:]:
        if a.isdigit(): render(int(a), '--motion' in sys.argv)
