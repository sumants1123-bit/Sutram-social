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
in the footer, which he asked for that day; big sky days in the dark 'night' twin, so the grid mixes cream and dark."""
import json, os, re, sys, html as H
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import look as L
import render_look as RL
from playwright.sync_api import sync_playwright
from PIL import Image

POSTS = os.path.join(REPO, 'muse', 'posts.json')

# Dates the engine (tools in _private/your2027, Swiss Ephemeris, Lahiri) disagrees with. (old, new, why)
FIX = {
    2: [('Wednesday, Dec 10', 'Thursday, Dec 10', 'Dec 10, 2026 is a Thursday; the engine has Saturn turning direct Thu 10 Dec, 7:30 PM Toronto')],
    38: [('Sunday, Mar 1, 2027', 'Monday, Mar 1, 2027', 'Mar 1, 2027 is a Monday; the engine has Jupiter meeting Ketu Mon 1 Mar, 6:04 AM Toronto, both at 25.5 degrees Cancer in Ashlesha')],
}

GRAHAS = ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu']

# How each post is dressed: id, look, kicker (from the file's own words), the cover's drawing, the small mark on short slides
DESIGN = {
    2: dict(id='muse-saturn-forward', look='day', kicker='Saturn · Dec 10', art=[{'kind': 'saturn', 'r': 118}], mark=[{'kind': 'saturn', 'r': 30}]),
    3: dict(id='muse-graha-1-sun', look='day', kicker='The 9 Grahas in Plain Words', art=[{'kind': 'sun', 'r': 84, 'rings': True}], mark=[{'kind': 'sun', 'r': 30, 'rings': True}], cta_from_caption=True),
    33: dict(id='muse-sky-jupiter-backward', look='night', kicker='Big Sky Day · Dec 12', art=[{'kind': 'jupiter', 'r': 120}], mark=[{'kind': 'jupiter', 'r': 34}]),
}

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
.pill{display:inline-block;font:600 44px/1 Inter;color:%(ink)s;padding:24px 50px;border:2.5px solid %(ink)s;border-radius:999px;margin-top:44px}
"""


def esc(t):
    t = H.escape(str(t), quote=False).replace("'", '’')
    t = re.sub(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{1,2})(, (\d{4}))?', lambda m: m.group(1) + '&nbsp;' + m.group(2) + (',&nbsp;' + m.group(4) if m.group(3) else ''), t)
    return re.sub(r'(\d{1,2}:\d{2}) (AM|PM)', r'\1&nbsp;\2', t)   # a date or a time never breaks across lines


def cap(t):
    return t[:1].upper() + t[1:] if t else t


def words(t):
    return len(t.split())


def sentences(t):
    return [s for s in re.split(r'(?<=[.?!])\s+(?=[A-Z(])', t.strip()) if s]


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


def kind_of(t):
    if t.startswith('Check your own chart:'): return 'cta'
    if len(MOON_RX.findall(t)) >= 2: return 'moons'
    if len(sentences(t)) >= 2 or len(t) > 110: return 'prose'
    return 'statement'


def fixed(n, t, log):
    for old, new, why in FIX.get(n, []):
        if old in t:
            t = t.replace(old, new); log.append((old, new, why))
    return t


# ------------------------------------------------------------------ slides
def cover(p, D, P, s):
    o = []
    if D.get('art'): o.append(f'<div style="margin-bottom:{44 * s:.0f}px">{RL.orbs_row(D["art"], P, s, 30)}</div>')
    if p.get('question'): o.append(f'<div class="cv-q" style="font-size:{23 * s:.1f}px">{esc(p["question"])}</div>')
    tt = p['title']; size = 112 if len(tt) <= 18 else 100 if len(tt) <= 26 else 88
    o.append(f'<div class="t" style="font-size:{size * s:.1f}px">{esc(tt)}</div>')
    if p.get('subtitle'): o.append(f'<div class="sub" style="margin-top:{26 * s:.0f}px;font-size:{46 * s:.1f}px;max-width:860px">{esc(p["subtitle"])}</div>')
    return ''.join(o)


def statement(t, D, P, s):
    lab, rest = split_label(t); o = []
    if D.get('mark'): o.append(f'<div style="margin-bottom:{30 * s:.0f}px">{RL.orbs_row(D["mark"], P, s, 10)}</div>')
    if lab: o.append(f'<div class="lab" style="font-size:{23 * s:.1f}px;margin-bottom:{24 * s:.0f}px">{esc(lab)}</div>')
    n = len(rest); size = 112 if n <= 24 else 100 if n <= 40 else 88 if n <= 62 else 78 if n <= 90 else 68
    o.append(f'<div class="st" style="font-size:{size * s:.1f}px">{gloss(rest)}</div>')
    o.append(f'<div class="rule"><i></i>{L.flame(0, 0, 30, P["flame"]).replace("<g", "<svg width=\"24\" height=\"30\" viewBox=\"-12 -30 24 30\"><g", 1)}</svg><i></i></div>')
    return ''.join(o)


def prose(t, D, P, s, label=None):
    lab, rest = (label, t) if label else split_label(t)
    ss = sentences(rest); k = 1
    lead = ss[0]
    if words(lead) <= 6 and len(ss) > 1: lead += ' ' + ss[1]; k = 2
    more = ss[k:]; closing = None
    if more and words(more[-1]) <= 12 and (len(more) >= 2 or words(more[-1]) <= 9): closing = more.pop()
    o = []
    if D.get('mark') and not label: o.append(f'<div style="margin-bottom:{26 * s:.0f}px">{RL.orbs_row(D["mark"], P, s, 10)}</div>')
    if lab: o.append(f'<div class="lab" style="font-size:{23 * s:.1f}px;margin-bottom:{24 * s:.0f}px">{esc(lab)}</div>')
    n = len(lead); size = 80 if n <= 60 else 72 if n <= 100 else 64 if n <= 140 else 58
    o.append(f'<div class="lead" style="font-size:{size * s:.1f}px">{gloss(lead)}</div>')
    if more: o.append(f'<div class="bd" style="font-size:{40 * s:.1f}px;margin-top:{30 * s:.0f}px">{gloss(" ".join(more))}</div>')
    if closing: o.append(f'<div class="cl" style="font-size:{50 * s:.1f}px;margin-top:{30 * s:.0f}px">{gloss(closing)}</div>')
    return ''.join(o)


def cta(t, D, P, s):
    body = t[len('Check your own chart:'):].strip()
    o = [prose(cap(body), D, P, s, label='Check your own chart')]
    if 'sutram.ca' in body: o.append(f'<div class="pill" style="font-size:{44 * s:.1f}px">sutram.ca</div>')
    return ''.join(o)


def moons(t, D, P, s):
    parts = MOON_RX.split(t); head = parts[0].strip().rstrip(':'); rows = ''
    for i in range(1, len(parts), 3):
        sign, house, line = parts[i], parts[i + 1], parts[i + 2].strip()
        rows += (f'<div class="mrow" style="grid-template-columns:{320 * s:.0f}px 1fr;padding:{24 * s:.0f}px 2px"><div><div class="sg" style="font-size:{41 * s:.1f}px">{esc(sign)} Moon</div>'
                 f'<div class="hs" style="font-size:{18 * s:.1f}px">{esc(house)} house</div></div><div class="ad" style="font-size:{33 * s:.1f}px">{esc(cap(line))}</div></div>')
    return (f'<div class="lab" style="font-size:{23 * s:.1f}px;margin-bottom:{28 * s:.0f}px;max-width:900px">{esc(head)}</div>'
            f'<div style="width:930px">{rows}</div>')


def slide_html(kind, t, p, D, P, s):
    if kind == 'cover': return cover(p, D, P, s)
    return {'statement': statement, 'prose': prose, 'cta': cta, 'moons': moons}[kind](t, D, P, s)


def page(P, kicker, inner, seed, swipe=False):
    pal = dict(P); pal['line2'] = P['brass'] if P['name'] == 'day' else 'rgba(217,165,122,.5)'
    h = L.page(P, esc(kicker), inner, seed, 'mandala', 'seal')
    h = h.replace('</style>', (EXTRA_CSS % pal) + '</style>', 1)
    if swipe: h = h.replace('<div class="kick">', '<div class="swipe">Swipe &#8594;</div><div class="kick">', 1)
    return h


def plan(n, p, D, log):
    """the slides of one post: (kind, text)"""
    out = [('cover', None)]
    for t in p['slides']:
        t = fixed(n, t, log); out.append((kind_of(t), t))
    if D.get('cta_from_caption') and not any(k == 'cta' for k, _ in out):
        c = [x for x in p['caption'] if x.startswith('Check your own chart:')]
        if c: out.append(('cta', fixed(n, c[-1], log)))
    return out


def caption(n, p, log):
    paras = [fixed(n, x, log) for x in p['caption']]
    return '\n\n'.join(paras) + '\n\nasksutram.com\nsutram.ca/newsletter'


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
    posts = json.load(open(POSTS)); p = posts[n]; D = DESIGN[n]; pid = D['id']; P = L.PAL[D['look']]
    log = []; sl = plan(n, p, D, log); cap_txt = caption(n, p, log)
    out = os.path.join(REPO, 'posts', pid); os.makedirs(out, exist_ok=True); outs = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
        for i, (kind, t) in enumerate(sl, 1):
            for s in (1, .96, .92, .88, .84, .8):
                html = page(P, D['kicker'], slide_html(kind, t, p, D, P, s), i * 13 + n, swipe=(i == 1))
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
