"""Sutram Reel: the chariot, put together (vertical, 1080 x 1920, about 70 s, the quiet tanpura).

Sumant, Tue 1 Dec 2026 6:42 PM Toronto: "create a just one post animation of chariot, break it down like how you would make a 3D and put
it together, and tell which one is self, which one is Atman, which one is mind, which one is intellect, and which one is observer, and
which one is ego. So that in one picture, through famous Mahabharata, one picture, it becomes whole psychological structure inside
becomes clear. And that will become a post in itself." He chose Krishna, the driver, for the Atman, the observer who guides; Krishna's
grip on the reins is the intellect; Arjuna is the I. 7:10 PM: "I need a whole video ... do a better job at animation".

The model and its film are in 3d/chariot2.js (three.js r160 from tools/node_modules/three, served to the page through Playwright's
router). This script holds the timeline: what is apart and what is home, the camera, the words, and the sources.

Sources, each opened on 1 Dec 2026:
  Katha Upanishad 1.3.3 and 1.3.4, tr. Swami Paramananda, The Upanishads (1919), Project Gutenberg 3283: "Know the Atman (Self) as the
      lord of the chariot, and the body as the chariot. Know also the intellect to be the driver and mind the reins. The senses are
      called the horses; the sense objects are the roads".
  Bhagavad Gita, tr. Swami Swarupananda (1909): 1.24-25 Hrishikesha drives the chariot between the two hosts; 2.7 "I am Your disciple.
      Instruct me who have taken refuge in You."; 3.27 "With the understanding deluded by egoism, man thinks, 'I am the doer.'";
      13.22 "the Supreme Purusha in this body is also called the Looker-on". Hrishikesha: hrishika, sense; isha, lord (wisdomlib.org).

    python3 tools/reel/chariot_reel.py stills 3 9 20 ...    frames to look at, full size
    python3 tools/reel/chariot_reel.py build                 every frame, then the encode and the drone
"""
import json, math, os, shutil, subprocess, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, os.path.join(REPO, 'tools', 'reel'))
import look as L
ID = 'chariot-inner-world'
OUT = os.path.join(REPO, 'posts', ID)
WORK = f'/tmp/reel/{ID}'
FPS, DUR = 30, 70.0
NM = os.path.join(REPO, 'tools', 'node_modules')
HOST = 'http://sutram.local'

# ---------------- the timeline ----------------
sm = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(min(1.0, max(0.0, (t - a) / (b - a))))
lerp = lambda a, b, u: a + (b - a) * u
PARTS = ['road', 'chariot', 'herd', 'reins', 'arjuna', 'krishna', 'grip']
OUT_AT = {'road': (7.0, 8.2), 'chariot': (7.2, 9.0), 'herd': (7.1, 8.9), 'reins': (7.25, 9.0), 'arjuna': (7.4, 9.2), 'krishna': (7.5, 9.3), 'grip': (7.6, 9.3)}
HOME_AT = {'road': (10.6, 12.4), 'chariot': (16.4, 18.6), 'herd': (22.3, 24.8), 'reins': (28.4, 30.2), 'arjuna': (34.4, 36.4), 'krishna': (40.3, 42.1), 'grip': (41.9, 43.6)}
LIGHT_ON = (46.3, 48.2)
BEATS = [  # start, part, label (where it sits), caption, source
    (10.0, 'road', '1 of 7', '“The sense objects are the roads”', 'Katha Upanishad 1.3.4', 'The road: everything the senses run after.'),
    (16.0, 'chariot', '2 of 7', '“and the body as the chariot”', 'Katha Upanishad 1.3.3', 'The chariot: your body. It carries all the rest.'),
    (22.0, 'herd', '3 of 7', '“The senses are called the horses”', 'Katha Upanishad 1.3.4', 'Five horses: seeing, hearing, smelling, tasting, touching.'),
    (28.0, 'reins', '4 of 7', '“… and mind the reins”', 'Katha Upanishad 1.3.3', 'The reins: the mind. Every pull of the horses runs through it.'),
    (34.0, 'arjuna', '5 of 7', '“man thinks, ‘I am the doer’”', 'Bhagavad Gita 3.27', 'Arjuna: the I, the ego. My chariot, my war, my family.'),
    (40.0, 'grip', '6 of 7', 'The Katha names the intellect the driver', 'Katha Upanishad 1.3.3', 'Here it is Krishna’s grip on the reins: it steers.'),
    (46.0, 'atman', '7 of 7', '“the Supreme Purusha in this body is also called the Looker-on”', 'Bhagavad Gita 13.22',
     'Krishna: the Atman, who sees and guides. As he drives, the Gita calls him Hrishikesha, lord of the senses (1.24).'),
]
LABELS = {  # where each label's words sit, and where its line ends
    'krishna': dict(side='l', x=64, y=470, px=440, py=552, t1='Krishna, the driver', t2='the Atman: sees and guides'),
    'grip': dict(side='l', x=64, y=650, px=380, py=732, t1='His grip on the reins', t2='the intellect: it steers'),
    'arjuna': dict(side='r', x=1016, y=470, px=850, py=552, t1='Arjuna, the rider', t2='the I, the ego'),
    'reins': dict(side='l', x=64, y=1370, px=250, py=1362, t1='The reins', t2='the mind'),
    'herd': dict(side='l', x=64, y=1520, px=250, py=1512, t1='Five horses', t2='the five senses'),
    'chariot': dict(side='r', x=1016, y=1370, px=840, py=1362, t1='The chariot', t2='the body'),
    'road': dict(side='r', x=1016, y=1520, px=840, py=1512, t1='The road', t2='the world of objects'),
}
LABEL_AT = {'road': 12.2, 'chariot': 18.4, 'herd': 24.6, 'reins': 30.0, 'arjuna': 36.2, 'grip': 43.4, 'krishna': 47.6}
RUN = lambda t: 1.0 - sm(5.6, 7.0, t) + sm(53.0, 55.5, t)
SPEED = 3.2


def dist_at(t, _c={}):
    """how far the chariot has run by time t (the road and the wheels follow it)"""
    if not _c:
        d, x = 0.0, [0.0]
        for f in range(1, int(DUR * FPS) + 2):
            d += SPEED * RUN(f / FPS) / FPS; x.append(d)
        _c['x'] = x
    return _c['x'][min(len(_c['x']) - 1, int(round(t * FPS)))]


APARTV = (64, 13, 20.5, -1.7, 2.45)          # the camera while the parts are apart
FINAL = (70, 13, 16.6, -1.6, 1.95)           # and once they are home; it moves only while a part lands, so held frames need no new render
LANDS = [(10.6, 12.4), (16.4, 18.6), (22.3, 25.1), (28.4, 30.2), (34.4, 36.4), (40.3, 43.6), (46.3, 48.2)]
FREEZE = 64.8                                # behind the closing card the picture holds still


def camera(t):
    P = lambda k: tuple(lerp(a, b, k / 7) for a, b in zip(APARTV, FINAL))
    k = [(0.0, (80, 11, 14.6, -1.6, 2.25)), (6.0, (67, 12, 15.0, -1.6, 2.2)), (9.6, APARTV)]
    for n, (a, b) in enumerate(LANDS): k += [(a, P(n)), (b, P(n + 1))]
    k += [(52.5, FINAL), (64.0, (57, 12, 15.6, -1.6, 1.95)), (FREEZE, (56, 12, 15.65, -1.6, 1.95))]
    t = min(t, FREEZE)
    for (t0, a), (t1, b) in zip(k, k[1:]):
        if t <= t1:
            u = sm(t0, t1, t) if t1 > t0 else 1.0
            az, el, d, tx, ty = [lerp(p, q, u) for p, q in zip(a, b)]
            return dict(az=az, el=el, camd=d, target=[tx, ty, 0])
    az, el, d, tx, ty = k[-1][1]
    return dict(az=az, el=el, camd=d, target=[tx, ty, 0])


def state(t):
    t = min(t, FREEZE)
    parts = {}
    for k in PARTS:
        a0, a1 = OUT_AT[k]; b0, b1 = HOME_AT[k]
        parts[k] = sm(a0, a1, t) * (1 - sm(b0, b1, t))
    b0, b1 = HOME_AT['herd']
    horse = [sm(7.1 + 0.08 * i, 8.9, t) * (1 - sm(b0 + 0.35 * i, b0 + 1.3 + 0.35 * i, t)) for i in range(5)]
    light = 0.45 * (1 - sm(6.9, 7.5, t)) + 0.85 * sm(*LIGHT_ON, t)   # a soft glow while it runs; it lights fully when the Atman is named
    glow = math.sin(math.pi * min(1, max(0, (t - 47.0) / 3.0))) if 47.0 < t < 50.0 else 0.0
    S = dict(t=t, parts=parts, horse=horse, run=RUN(t), dist=dist_at(t), light=light, glow=glow)
    S.update(camera(t))
    return S


def overlay(t):
    """the words on screen at time t"""
    O = dict(top=None, bottom=None, labels=[], end=None)
    a = sm(0.6, 1.6, t) * (1 - sm(5.3, 6.1, t))
    if a > 0: O['top'] = dict(a=a, kick='Sutram · The chariot', title='One chariot.<br>Your whole inner world.', sub='Katha Upanishad · Bhagavad Gita')
    a = sm(6.6, 7.4, t) * (1 - sm(9.6, 10.2, t))
    if a > 0: O['top'] = dict(a=a, kick='Sutram · The chariot', title='Take it apart.', sub='Seven parts. Every one of them is inside you.')
    for i, (t0, part, n, q, src, line) in enumerate(BEATS):
        t1 = BEATS[i + 1][0] if i + 1 < len(BEATS) else 52.5
        a = sm(t0 + 0.4, t0 + 1.2, t) * (1 - sm(t1 - 0.6, t1, t))
        if a > 0:
            O['top'] = dict(a=a, kick=f'Put it together · {n}', title='', sub='')
            O['bottom'] = dict(a=a, q=q, src=src, line=line)
    for k, lb in LABELS.items():
        t0 = LABEL_AT[k]
        a = sm(t0, t0 + 0.6, t) * (1 - sm(64.0, 64.8, t))
        if a > 0: O['labels'].append(dict(lb, k=k, a=a, draw=sm(t0, t0 + 0.9, t)))
    a = sm(53.0, 54.0, t) * (1 - sm(63.4, 64.2, t))
    if a > 0: O['top'] = dict(a=a, kick='Sutram · The chariot', title='One picture.<br>Everything inside you.', sub='')
    a = sm(57.0, 58.0, t) * (1 - sm(63.4, 64.2, t))
    if a > 0: O['bottom'] = dict(a=a, q='“Instruct me who have taken refuge in You.”', src='Arjuna to Krishna · Bhagavad Gita 2.7', line='The Gita begins when the I asks the Self to guide it.')
    a = sm(64.4, 65.4, t)
    if a > 0: O['end'] = dict(a=a, a2=sm(66.4, 67.4, t))
    return O


# ---------------- the page ----------------
CSS = (L.FONTS.replace('file://' + NM, HOST + '/nm') + """
body{margin:0;background:#F8F2E7} #stage{position:relative;width:1080px;height:1920px;overflow:hidden} canvas{display:block}
#ov{position:absolute;inset:0;pointer-events:none}
.lb{position:absolute;width:340px} .lb .k{font:600 21px/1.2 Inter;letter-spacing:.2em;text-transform:uppercase;color:#B4643F}
.lb .v{font:italic 600 39px/1.06 'Cormorant Garamond';color:#1E2A44;margin-top:5px}
.top{position:absolute;left:60px;right:60px;top:132px;text-align:center}
.top .kick{font:600 21px/1 Inter;letter-spacing:.36em;text-transform:uppercase;color:#A9813A}
.top .t{font:600 78px/1.04 'Cormorant Garamond';color:#1E2A44;margin-top:30px;text-wrap:balance}
.top .s{font:italic 500 40px/1.2 'Cormorant Garamond';color:#B4643F;margin-top:18px}
.bot{position:absolute;left:70px;right:70px;top:1676px;text-align:center}
.bot .q{font:italic 600 46px/1.12 'Cormorant Garamond';color:#1E2A44;text-wrap:balance}
.bot .src{font:600 19px/1.3 Inter;letter-spacing:.22em;text-transform:uppercase;color:#8B8577;margin-top:14px}
.bot .ln{font:400 29px/1.35 Inter;color:#47536B;margin-top:14px;text-wrap:balance}
.end{position:absolute;left:60px;right:60px;top:600px;text-align:center}
.end .t{font:600 96px/1.04 'Cormorant Garamond';color:#1E2A44}
.end .s{font:italic 600 64px/1.1 'Cormorant Garamond';color:#B4643F;margin-top:34px}
.end .w{font:600 36px/1 'Cormorant Garamond';color:#1E2A44;margin-top:90px} .end .u{font:600 17px/1 Inter;letter-spacing:.34em;color:#8B8577;margin-top:12px}
.veil{position:absolute;inset:0;background:radial-gradient(70% 50% at 50% 45%,rgba(251,247,239,.92),rgba(248,242,231,.97))}
""")
OVERLAY_JS = r"""
window.__overlay = function (O) {
  const W = 1080; let svg = '', html = '';
  for (const l of O.labels) { const [ax, ay] = window.__anchor(l.k); const ex = ax + (l.px - ax) * l.draw, ey = ay + (l.py - ay) * l.draw;
    svg += `<path d="M${ax.toFixed(1)},${ay.toFixed(1)} L${ex.toFixed(1)},${ey.toFixed(1)}" stroke="#A9813A" stroke-width="2.2" fill="none" opacity="${(0.9 * l.a).toFixed(3)}"/>`
         + `<circle cx="${ax.toFixed(1)}" cy="${ay.toFixed(1)}" r="7.5" fill="#FFFDF8" stroke="#A9813A" stroke-width="2.6" opacity="${l.a.toFixed(3)}"/>`
         + (l.draw > 0.98 ? `<circle cx="${l.px}" cy="${l.py}" r="3.6" fill="#A9813A" opacity="${l.a.toFixed(3)}"/>` : '');
    const show = Math.max(0, (l.draw - 0.55) / 0.45);
    html += `<div class="lb" style="${l.side === 'l' ? 'left' : 'right'}:${l.side === 'l' ? l.x : W - l.x}px;top:${l.y + 10 * (1 - show)}px;text-align:${l.side === 'l' ? 'left' : 'right'};opacity:${(l.a * show).toFixed(3)}">`
          + `<div class="k">${l.t1}</div><div class="v">${l.t2}</div></div>`; }
  if (O.top) html += `<div class="top" style="opacity:${O.top.a.toFixed(3)}"><div class="kick">${O.top.kick}</div>` + (O.top.title ? `<div class="t">${O.top.title}</div>` : '') + (O.top.sub ? `<div class="s">${O.top.sub}</div>` : '') + `</div>`;
  if (O.bottom) html += `<div class="bot" style="opacity:${O.bottom.a.toFixed(3)}"><div class="q">${O.bottom.q}</div><div class="src">${O.bottom.src}</div><div class="ln">${O.bottom.line}</div></div>`;
  if (O.end) html += `<div class="veil" style="opacity:${(0.88 * O.end.a).toFixed(3)}"></div><div class="end" style="opacity:${O.end.a.toFixed(3)}"><div class="t">Which one<br>are you?</div>`
          + `<div class="s" style="opacity:${O.end.a2.toFixed(3)}">The one who sees.</div><div class="w" style="opacity:${O.end.a2.toFixed(3)}">Sutram</div><div class="u" style="opacity:${O.end.a2.toFixed(3)}">ASKSUTRAM.COM</div></div>`;
  document.getElementById('ov').innerHTML = `<svg width="1080" height="1920" style="position:absolute;left:0;top:0">${svg}</svg>` + html;
};"""
PAGE = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style>'
        f'<script type="importmap">{{"imports":{{"three":"{HOST}/nm/three/build/three.module.js","three/addons/":"{HOST}/nm/three/examples/jsm/"}}}}</script></head>'
        f'<body><div id="stage"><div id="ov"></div></div><script>{OVERLAY_JS}</script><script type="module" src="{HOST}/3d/chariot2.js"></script></body></html>')

TYPES = {'.js': 'application/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.json': 'application/json'}


def open_page(p, ao=True):
    b = p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)

    def route(r):
        path = r.request.url[len(HOST):].split('?')[0]
        if path in ('/', '/index.html'):
            return r.fulfill(status=200, content_type='text/html', body=PAGE)
        fn = os.path.join(NM, path[4:]) if path.startswith('/nm/') else os.path.join(REPO, path.lstrip('/'))
        if not os.path.isfile(fn):
            return r.fulfill(status=404, body='')
        r.fulfill(status=200, content_type=TYPES.get(os.path.splitext(fn)[1], 'application/octet-stream'), body=open(fn, 'rb').read())
    pg.route(HOST + '/**', route)
    pg.goto(HOST + '/index.html' + ('' if ao else '?ao=0'))
    pg.wait_for_function('window.__ready === true', timeout=180000); pg.evaluate('document.fonts.ready')
    return b, pg, errs


_last = {}


def frame(pg, t, path, q=92):
    S = state(t)
    key = json.dumps({k: v for k, v in S.items() if k != 't' or S['run'] > 0}, sort_keys=True, default=lambda x: round(x, 5))
    key = json.dumps(json.loads(key), sort_keys=True)
    if _last.get(id(pg)) != key:
        pg.evaluate('(S)=>window.__state(S)', S); _last[id(pg)] = key
    pg.evaluate('(O)=>window.__overlay(O)', overlay(t))
    pg.screenshot(path=path, type='jpeg', quality=q)


def stills(times, outdir=WORK + '/stills'):
    from playwright.sync_api import sync_playwright
    os.makedirs(outdir, exist_ok=True)
    with sync_playwright() as p:
        b, pg, errs = open_page(p, os.environ.get('AO', '0') != '0')
        for t in times:
            frame(pg, t, os.path.join(outdir, f't{t:05.1f}.jpg'))
        print('errors:', errs[:5]); b.close()


def build(start=0):
    """every frame from `start` on (frames before it are kept: a stopped render picks up where it was), then the encode"""
    from playwright.sync_api import sync_playwright
    import tanpura
    fr = WORK + '/frames'; os.makedirs(OUT, exist_ok=True)
    if start == 0: shutil.rmtree(fr, ignore_errors=True)
    os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        if int(f[1:6]) >= start: os.remove(os.path.join(fr, f))
    n = int(DUR * FPS)
    with sync_playwright() as p:
        b, pg, errs = open_page(p, False)
        for f in range(start, n):
            frame(pg, f / FPS, f'{fr}/f{f:05d}.jpg')
            if f % 150 == 0: print('frame', f, 'of', n, flush=True)
        print('errors:', errs[:5]); b.close()
    wav = WORK + '/drone.wav'; tanpura.drone(DUR, wav)
    part = os.path.join(OUT, f'_{ID}-1.part.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{fr}/f%05d.jpg', '-i', wav,
                    '-filter_complex', f'[1:a]afade=t=in:d=1.5,afade=t=out:st={DUR - 2.5}:d=2.5[a]', '-map', '0:v', '-map', '[a]',
                    '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-profile:v', 'high', '-level', '4.2',
                    '-r', str(FPS), '-g', str(FPS), '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-shortest', '-movflags', '+faststart', part], check=True)
    os.replace(part, os.path.join(OUT, f'{ID}-1.mp4'))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '58', '-i', os.path.join(OUT, f'{ID}-1.mp4'), '-frames:v', '1', '-q:v', '2', os.path.join(OUT, f'{ID}-1.jpg')], check=True)
    print('built', os.path.join(OUT, f'{ID}-1.mp4'))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'stills': stills([float(x) for x in a[1:]])
    elif a and a[0] == 'build': build(int(a[1]) if len(a) > 1 else 0)
    else: print(__doc__)
