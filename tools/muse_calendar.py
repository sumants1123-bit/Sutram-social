#!/usr/bin/env python3
"""Muse's posts on a week-by-week calendar, each day with its cover and time (muse/schedule.json), for Sumant to check.

    python3 tools/muse_calendar.py      writes posts/muse-calendar.jpg"""
import json, os, datetime as dt
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
NM = os.path.join(HERE, 'node_modules')
CG = NM + '/@fontsource/cormorant-garamond/files/cormorant-garamond-latin-'
FONTS = ''.join(f"@font-face{{font-family:'Cormorant Garamond';font-weight:{w};font-style:normal;src:url('file://{CG}{w}-normal.woff2')}}" for w in (500, 600))
FONTS += f"@font-face{{font-family:Inter;font-weight:100 900;src:url('file://{NM}/@fontsource-variable/inter/files/inter-latin-wght-normal.woff2')}}"


def main():
    sch = json.load(open(os.path.join(REPO, 'muse', 'schedule.json')))['posts']
    by_day = {}
    for s in sch:
        t = dt.datetime.fromisoformat(s['at']); by_day.setdefault(t.date(), []).append((t, s))
    start = dt.date(2026, 12, 7); end = dt.date(2027, 2, 28)
    rows = []; d = start
    while d <= end:
        cells = []
        for k in range(7):
            day = d + dt.timedelta(days=k); items = sorted(by_day.get(day, []), key=lambda x: x[0])
            thumbs = ''
            for t, s in items:
                img = os.path.join(REPO, 'posts', s['id'], f"{s['id']}-1.jpg")
                tm = t.strftime('%-I:%M %p').replace(':00', '')
                thumbs += (f'<div class="it{" pr" if s.get("proposed") else ""}"><img src="file://{img}"><div class="tm">{tm}'
                           + (' · proposed' if s.get('proposed') else '') + '</div></div>')
            first = day.day == 1 or day == start
            cells.append(f'<div class="c{" has" if items else ""}"><div class="dn">{day.strftime("%b ") if first else ""}{day.day}</div><div class="th">{thumbs}</div></div>')
        n = sum(len(by_day.get(d + dt.timedelta(days=k), [])) for k in range(7))
        rows.append(f'<div class="wk"><div class="wl">Week of<br><b>{d.strftime("%b %-d")}</b><br><span>{n} post{"s" if n != 1 else ""}</span></div>{"".join(cells)}</div>')
        d += dt.timedelta(days=7)
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
*{{box-sizing:border-box}} body{{margin:0;background:#F6F1E7;font:400 13px Inter;color:#1E2A44}}
.wrap{{padding:34px 30px 30px;width:1240px}}
h1{{font:600 46px/1 'Cormorant Garamond';margin:0 0 6px}} .sub{{color:#6F6A5E;font-size:15px;margin-bottom:22px}}
.hd,.wk{{display:grid;grid-template-columns:110px repeat(7,1fr);gap:8px}} .hd div{{font:600 12px Inter;letter-spacing:.2em;text-transform:uppercase;color:#A9813A;padding:0 4px 8px}}
.wk{{margin-bottom:8px}} .wl{{font-size:12px;color:#6F6A5E;padding-top:8px;line-height:1.35}} .wl b{{color:#1E2A44;font-size:15px}} .wl span{{color:#B4643F;font-weight:600}}
.c{{background:#FBF8F2;border:1px solid #E6DCCB;border-radius:12px;min-height:84px;padding:6px}} .c.has{{background:#FFFFFF}}
.dn{{font:600 13px Inter;color:#8B8577;margin-bottom:4px}} .th{{display:flex;flex-direction:column;gap:6px}}
.it img{{width:100%;display:block;border-radius:6px;border:1px solid #E4DCCB}} .it.pr img{{outline:3px dashed #B4643F;outline-offset:2px}}
.tm{{font:600 11px Inter;color:#1E2A44;margin-top:3px}} .it.pr .tm{{color:#B4643F}}
</style></head><body><div class="wrap"><h1>Muse's posts on the calendar</h1>
<div class="sub">Instagram, Toronto time, from Wed Dec 9. Dashed: Muse gave no date, so the day is my proposal. The Whole Sky, her new first post, goes out first, on your yes.</div>
<div class="hd"><div></div>{''.join(f'<div>{w}</div>' for w in ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'))}</div>{''.join(rows)}</div></body></html>"""
    fn = os.path.join(REPO, 'posts', '_calendar.html'); open(fn, 'w').write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1240, 'height': 900}, device_scale_factor=1.5)
        pg.goto('file://' + fn); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
        out = os.path.join(REPO, 'posts', 'muse-calendar.jpg'); pg.screenshot(path=out, full_page=True, type='jpeg', quality=86); b.close()
    os.remove(fn); print(out)


if __name__ == '__main__':
    main()
