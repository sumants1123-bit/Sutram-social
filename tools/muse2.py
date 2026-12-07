#!/usr/bin/env python3
"""Muse's posts in the three new looks of tools/look2.py, with a drawing on every slide (tools/muse_art.py).

    python3 tools/muse2.py board            the Sun post's cover and three slides in looks A, B and C, side by side
    python3 tools/muse2.py sun A|B|C        the whole Sun post in one look

Words: only Muse's, laid out by the rules of tools/muse.py (labels, leads, closings, a parenthesis set smaller)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import look2 as LK
import muse_art as A
import muse as M
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

TSCALE = {'A': .86, 'B': .97, 'C': .92}


def art_block(D, svg_html, s):
    return f'<div class="artcard" style="margin-bottom:{30 * s:.0f}px"><div style="zoom:{s}">{svg_html}</div></div>'


def cover(p, D, art, s):
    k = TSCALE[D['key']]; tt = p['title']; size = (108 if len(tt) <= 18 else 98 if len(tt) <= 26 else 86) * k
    o = [f'<div style="margin-bottom:{36 * s:.0f}px;zoom:{s}">{art}</div>']
    if p.get('question'): o.append(f'<div class="lab" style="font-size:{23 * s:.1f}px;margin-bottom:{24 * s:.0f}px">{M.esc(p["question"])}</div>')
    o.append(f'<div class="t" style="font-size:{size * s:.1f}px">{M.esc(tt)}</div>')
    if p.get('subtitle'): o.append(f'<div class="sub" style="margin-top:{24 * s:.0f}px;font-size:{44 * s:.1f}px">{M.esc(p["subtitle"])}</div>')
    return ''.join(o)


def statement(t, D, art, s):
    lab, rest = M.split_label(t); k = TSCALE[D['key']]
    n = len(rest); size = (92 if n <= 24 else 84 if n <= 40 else 74 if n <= 62 else 66 if n <= 90 else 60) * k
    o = [art_block(D, art, s)]
    if lab: o.append(f'<div class="lab" style="font-size:{23 * s:.1f}px;margin-bottom:{20 * s:.0f}px">{M.esc(lab)}</div>')
    o.append(f'<div class="st" style="font-size:{size * s:.1f}px">{M.gloss(rest)}</div>')
    return ''.join(o)


def cta(t, D, art, s):
    body = t[len('Check your own chart:'):].strip(); ss = M.sentences(M.cap(body)); k = TSCALE[D['key']]
    o = [art_block(D, art, s), f'<div class="lab" style="font-size:{23 * s:.1f}px;margin-bottom:{20 * s:.0f}px">Check your own chart</div>',
         f'<div class="lead" style="font-size:{60 * k * s:.1f}px">{M.gloss(ss[0])}</div>']
    if len(ss) > 1: o.append(f'<div class="cl" style="font-size:{44 * s:.1f}px;margin-top:{22 * s:.0f}px">{M.gloss(" ".join(ss[1:]))}</div>')
    if 'sutram.ca' in body: o.append(f'<div class="pill" style="font-size:{40 * s:.1f}px;margin-top:{30 * s:.0f}px">sutram.ca</div>')
    return ''.join(o)


def sun_slides(D):
    """the Sun post (Muse's file, post 3): its cover, six slides and the 'Check your own chart' line of its caption"""
    posts = json.load(open(M.POSTS)); p = posts[3]; S = D['S']
    arts = [A.sun_hero(S, 560), A.sun_king(S, 820), A.sun_three(S, 860), A.sunrise(S, 860), A.sun_strong(S, 560), A.sun_hard(S, 700), A.one_step(S, 560), A.find_sun(S, 430)]
    slides = [('cover', None)] + [('statement', t) for t in p['slides']] + [('cta', [c for c in p['caption'] if c.startswith('Check your own chart:')][-1])]
    return p, list(zip(slides, arts))


def render(D, which, outdir, tag):
    p, sl = sun_slides(D); outs = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
        for i, ((kind, t), art) in enumerate(sl, 1):
            if which and i not in which: continue
            for s in (1, .95, .9, .85, .8, .75):
                inner = cover(p, D, art, s) if kind == 'cover' else statement(t, D, art, s) if kind == 'statement' else cta(t, D, art, s)
                html = LK.page(D, M.esc('The 9 Grahas in Plain Words'), inner, swipe=(i == 1))
                fn = os.path.join(outdir, f'_{tag}{i}.html'); open(fn, 'w').write(html); pg.goto('file://' + fn); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
                ov = pg.evaluate("()=>{const b=document.querySelector('.body');return b.scrollHeight-b.clientHeight}")
                if ov <= 0: break
            if ov > 0 or s < .9: print(f'  ! {tag} slide {i}: scale {s}, overflow {ov}')
            raw = os.path.join(outdir, f'_{tag}{i}.png'); pg.screenshot(path=raw); os.remove(fn)
            o = os.path.join(outdir, f'{tag}-{i}.jpg'); Image.open(raw).convert('RGB').resize((1080, 1350), Image.LANCZOS).save(o, quality=92); os.remove(raw); outs.append(o)
        b.close()
    return outs


def board():
    out = os.path.join(REPO, 'posts', 'muse-looks'); os.makedirs(out, exist_ok=True)
    pick = [1, 2, 4, 6]; rows = []
    for key in 'ABC':
        rows.append((key, render(LK.DIRS[key], pick, out, f'look{key}')))
    W, Hh, pad, lab = 360, 450, 22, 150
    sheet = Image.new('RGB', (lab + len(pick) * (W + pad) + pad, len(rows) * (Hh + pad) + pad), (238, 234, 226))
    d = ImageDraw.Draw(sheet)
    for r, (key, outs) in enumerate(rows):
        y = pad + r * (Hh + pad)
        d.text((44, y + Hh / 2 - 60), key, fill=(40, 40, 50), font=ImageFont.truetype(os.path.join(REPO, 'assets/fonts/Inter-Medium.otf'), 96))
        d.text((24, y + Hh / 2 + 50), LK.DIRS[key]['name'], fill=(90, 90, 100), font=ImageFont.truetype(os.path.join(REPO, 'assets/fonts/Inter-Medium.otf'), 22))
        for c, o in enumerate(outs):
            sheet.paste(Image.open(o).resize((W, Hh), Image.LANCZOS), (lab + pad + c * (W + pad), y))
    fn = os.path.join(out, 'muse-looks-board.jpg'); sheet.save(fn, quality=90); print(fn)
    return fn


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'board': board()
    elif a and a[0] == 'sun':
        out = os.path.join(REPO, 'posts', 'muse-looks'); os.makedirs(out, exist_ok=True)
        print(render(LK.DIRS[a[1]], None, out, f'sun{a[1]}'))
