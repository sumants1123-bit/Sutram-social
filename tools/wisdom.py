#!/usr/bin/env python3
"""Wisdom posts: one quote, one picture (30 Nov 2026).

Sumant, Mon 30 Nov 2026 6:56 PM Toronto: add spiritual posts on jnana to the weekly mix, "just like one or two" a week,
quotes from well-known teachers and the old scriptures and books "which gives knowledge about emotions, thoughts, mind,
breath, spirituality, fear, fearlessness", "in a beautiful, nice design", so the page is one of self-knowledge and
self-growth.

The quotes come only from plan/wisdom_bank.json: every one word for word from a book printed before 1929, opened before
use. The card is the look of tools/look.py (day = cream, night = dark), with a kicker "Wisdom · On <theme>", a large
opening mark, the quote in Cormorant Garamond, the Sutram flame between two hairlines, who said it and where, and the
verse in Devanagari for a scripture when the bank has it.

    python3 tools/wisdom.py <bank-id> <post-id> day|night [--border mandala|arcs|frame|braid]

Writes posts/<post-id>/<post-id>-1.jpg (1080 x 1350) and specs/<post-id>.json (so tools/buffer_assets.py reads it)."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import look as L
from playwright.sync_api import sync_playwright
from PIL import Image

NM = os.path.join(HERE, 'node_modules')
DEVA = ''.join(f"@font-face{{font-family:'Noto Serif Devanagari';font-weight:{w};src:url('file://{NM}/@fontsource/noto-serif-devanagari/files/noto-serif-devanagari-devanagari-{w}-normal.woff2')}}" for w in (400, 500))


def esc(t):
    return str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace("'", '’')


def keep(t):
    """a hyphenated word (mighty-armed, mind-stuff) never breaks at its hyphen"""
    return re.sub(r"(\w+(?:-\w+)+)", r'<span style="white-space:nowrap">\1</span>', t)


def size_for(n):
    for limit, px in ((50, 104), (75, 96), (105, 88), (135, 80), (170, 72), (215, 64), (270, 58)):
        if n <= limit: return px
    return 52


def card(q, P, s=1.0):
    fs = size_for(len(q['text'])) * s
    rule = f'<span style="display:inline-block;width:84px;height:1.5px;background:{P["orn"]};opacity:.7"></span>'
    flame = f'<svg width="30" height="40" viewBox="0 0 30 40" style="overflow:visible">{L.flame(15, 38, 36, P["flame"])}</svg>'
    deva = ''
    if q.get('devanagari'):
        halves = [h.strip() for h in q['devanagari'].replace('॥', '').split('।') if h.strip()]
        deva = (f'<div lang="sa" style="font:400 {29 * s:.0f}px/1.75 \'Noto Serif Devanagari\';color:{P["ink2"]};max-width:900px;margin-top:{40 * s:.0f}px">'
                + '<br>'.join(esc(h) + (' ।' if k < len(halves) - 1 else ' ॥') for k, h in enumerate(halves)) + '</div>')
    kind = q.get('kind', 'quote')
    mark = '' if kind == 'teaching' else f'<div style="font:600 {200 * s:.0f}px/1 \'Cormorant Garamond\';color:{P["brass"]};opacity:.55;height:{96 * s:.0f}px;margin-bottom:{18 * s:.0f}px">“</div>'
    if kind == 'stack':
        body = '<br>'.join(esc(w.strip().rstrip('.')) for w in q['text'].split(','))
        main = f'<div class="t" style="font-size:{84 * s:.0f}px;line-height:1.08;letter-spacing:.01em">{body}</div>'
    else:
        style = 'font-style:italic;font-weight:500;' if kind == 'teaching' else ''
        main = f'<div class="t" style="{style}font-size:{fs:.0f}px;line-height:1.1;max-width:900px;text-wrap:balance">{keep(esc(q["text"]))}</div>'
    return (mark + main +
            f'<div style="display:flex;align-items:center;gap:22px;margin-top:{52 * s:.0f}px">{rule}{flame}{rule}</div>'
            f'<div class="lab" style="margin-top:{30 * s:.0f}px;font-size:{25 * s:.0f}px">{esc(q["who"])}</div>'
            f'<div class="sub" style="margin-top:{12 * s:.0f}px;font-size:{38 * s:.0f}px;color:{P["ink2"]}">{esc(q["where"])}</div>{deva}')


def render(bank_id, pid, look='night', border='mandala'):
    bank = json.load(open(os.path.join(REPO, 'plan', 'wisdom_bank.json')))
    q = bank['quotes'][bank_id]; P = L.PAL[look]
    kicker = f'Wisdom · On {q["theme"]}'
    out = os.path.join(REPO, 'posts', pid); os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
        for s in (1, .96, .92, .88, .84):
            html = L.page(P, esc(kicker), card(q, P, s), 7 + len(pid), border, 'word').replace('<style>', f'<style>{DEVA}', 1)
            fn = os.path.join(out, '_w.html'); open(fn, 'w').write(html); pg.goto('file://' + fn); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
            ov = pg.evaluate("()=>{const b=document.querySelector('.body');return b.scrollHeight-b.clientHeight}")
            if ov <= 0: break
        if s < 1 or ov > 0: print(f'  ! {pid}: scale {s}, overflow {ov}px')
        raw = os.path.join(out, '_raw.png'); pg.screenshot(path=raw); b.close()
    o = os.path.join(out, f'{pid}-1.jpg')
    Image.open(raw).convert('RGB').resize((1080, 1350), Image.LANCZOS).save(o, quality=93, optimize=True, progressive=True)
    os.remove(raw); os.remove(fn)
    spec = {'id': pid, 'look': look, 'kicker': kicker, 'border': border, 'foot': 'word', 'wisdom': bank_id,
            'slides': [{'type': 'quote', 'label': kicker, 'quote': q['text'], 'source': f'{q["who"]}, {q["where"]}'}]}
    json.dump(spec, open(os.path.join(REPO, 'specs', f'{pid}.json'), 'w'), ensure_ascii=False, indent=1)
    print(pid, '->', o)
    return o


if __name__ == '__main__':
    a = sys.argv[1:]
    render(a[0], a[1], a[2] if len(a) > 2 else 'night', a[a.index('--border') + 1] if '--border' in a else 'mandala')
