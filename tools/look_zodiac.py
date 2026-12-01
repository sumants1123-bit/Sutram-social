"""Two drawings for the day and night look (tools/look.py), made 24 Nov 2026 for the first post under rules_23nov
(Rahu and Ketu change signs, Sun 29 Nov): a wheel of the twelve signs, and the sky laid flat with the two paths.

zodiac(P, size, ...)  the twelve signs as a ring, Aries in the middle at the top, going clockwise.
    Rahu and Ketu can stand inside it (given by sidereal longitude) with the line between them through the middle,
    their old place can show as a dashed ghost with an arrow, houses can be counted from a Moon sign, some houses ringed.
    mode 'shift': the two fade back to the old place and walk backward to the new one.
    mode 'count': the houses are counted one by one from the Moon sign, then the rings, then Rahu and Ketu.
strip(P, size, ...)  the sky around Earth laid flat: the Sun's path as a straight line, the Moon's path as a wave that
    crosses it twice, at Rahu (going up) and at Ketu (going down). The Sun waits at Rahu.
    mode 'orbit': the Moon runs once along its path; at Rahu it hides the Sun, at Ketu, full and across from the Sun, it darkens.

skywheel(P, size, grahas, ...)  (28 Nov 2026, for the Nadi lesson "Which graha answers your question?") the same ring with the
    nine grahas standing in their signs, as coloured discs with two letters. A graha within 1.5 degrees of a sign edge sits
    on the line between the two signs. One or more grahas can be ringed and named outside the ring (the question they answer),
    or one graha can be ringed with the signs around it lit: its own, one ahead, one behind, the one across.
    mode 'asks': the questions light one after the other. mode 'around': the signs around the graha light one after the other.
loop(P, size, graha, ...)  (28 Nov 2026, for the week ahead of 7 to 13 Dec) a graha's backward loop laid flat in three lanes:
    forward, backward, forward again over the same stretch of a sign. mode 'turn': the graha runs the path once.

Every drawing is made in its finished state, which is the still; MOTION (appended to the page by tools/render_look.py)
moves it and comes back to that state at the end of the 8 s loop."""
import math

SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
NODE = {'rahu': {'day': '#7D90C4', 'night': '#A9B9D6'}, 'ketu': {'day': '#D9824F', 'night': '#E09460'}}
SUN = '#F29A5C'; SUN_LINE = '#E9874A'


def _xy(r, th):
    """clock angle th in degrees (0 = top, clockwise) to SVG x, y"""
    a = math.radians(th); return r * math.sin(a), -r * math.cos(a)


def _clock(lon):
    """sidereal longitude to clock angle: Aries 0 to 30 is centred on the top"""
    return (lon - 15) % 360


def _wedge(r0, r1, a0, a1):
    x0, y0 = _xy(r1, a0); x1, y1 = _xy(r1, a1); x2, y2 = _xy(r0, a1); x3, y3 = _xy(r0, a0)
    return f'M{x0:.2f},{y0:.2f} A{r1},{r1} 0 0 1 {x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f} A{r0},{r0} 0 0 0 {x3:.2f},{y3:.2f} Z'


def node_marker(kind, x, y, P, r=8.0, cls='', op=1.0, ghost=False, extra=''):
    """Rahu or Ketu as a shadow point: a dark disc with a coloured rim, like the node orbs of the Thread renderer"""
    rim = NODE[kind][P['name']]; disc = '#14110E' if P['name'] == 'day' else '#070504'
    if ghost:
        return (f'<g class="{cls}" transform="translate({x:.2f} {y:.2f})" opacity="{op}" {extra}>'
                f'<circle r="{r}" fill="none" stroke="{rim}" stroke-width="1.4" stroke-dasharray="2.4 2.2"/></g>')
    return (f'<g class="{cls}" transform="translate({x:.2f} {y:.2f})" opacity="{op}" {extra}>'
            f'<circle r="{r * 1.7:.2f}" fill="{rim}" opacity=".17"/><circle r="{r}" fill="{disc}"/>'
            f'<circle r="{r}" fill="none" stroke="{rim}" stroke-width="1.7"/><circle r="{r - 2.6:.2f}" fill="none" stroke="{rim}" stroke-opacity=".28" stroke-width=".7"/></g>')


def _tag(name, x, y, P, size, cls='zt', extra=''):
    return (f'<text class="{cls}" {extra} x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" '
            f'font-weight="600" font-size="{size}" fill="{P["ink"]}">{name}</text>')


def zodiac(P, size=760, rahu=None, ketu=None, rahu_from=None, ketu_from=None, count_from=None, good=(), lit=(), mode='',
           labels=True, name_size=10.6, num_size=15.0, node_r=8.0, node_at=None, moon=False, tags=True, tag_size=10.5, inner='', rising=False):
    """size in px. rahu, ketu, rahu_from, ketu_from: sidereal longitudes. count_from: index of the Moon sign (Aries 0).
    good: house numbers to ring. lit: sign indices drawn warm. node_at: radius where Rahu and Ketu stand."""
    R1, R0 = 100.0, 72.0; gap = 1.1; o = []; uid = f'{int(size)}{len(lit)}{count_from}{mode}'
    warm = '#FFF1D2' if P['name'] == 'day' else 'rgba(217,165,122,.18)'
    base = '#FFFFFF' if P['name'] == 'day' else 'rgba(255,240,214,.05)'
    for k, s in enumerate(SIGNS):
        a0 = k * 30 - 15 + gap / 2; a1 = k * 30 + 15 - gap / 2
        o.append(f'<path class="zs" data-k="{k}" d="{_wedge(R0, R1, a0, a1)}" fill="{base}" stroke="{P["line"]}" stroke-width="1.1"/>')
        o.append(f'<path class="zh" data-k="{k}" d="{_wedge(R0, R1, a0, a1)}" fill="{warm}" stroke="{P["brass"]}" stroke-opacity=".75" stroke-width="1.4" opacity="{1 if k in lit else 0}"/>')
    if labels:
        defs = []
        for k, s in enumerate(SIGNS):
            c = k * 30; bottom = 90 < c < 270; fs = name_size * (.84 if len(s) > 9 else .9 if len(s) > 7 else 1)
            rr = (R0 + R1) / 2 + (fs * .32 if bottom else -fs * .32)
            if bottom:
                x0, y0 = _xy(rr, c + 14.6); x1, y1 = _xy(rr, c - 14.6); d = f'M{x0:.2f},{y0:.2f} A{rr:.2f},{rr:.2f} 0 0 0 {x1:.2f},{y1:.2f}'
            else:
                x0, y0 = _xy(rr, c - 14.6); x1, y1 = _xy(rr, c + 14.6); d = f'M{x0:.2f},{y0:.2f} A{rr:.2f},{rr:.2f} 0 0 1 {x1:.2f},{y1:.2f}'
            pid = f'zp{k}_{uid}'; defs.append(f'<path id="{pid}" d="{d}" fill="none"/>')
            col = P['ink'] if k in lit else P['ink2']; wt = 700 if k in lit else 600
            o.append(f'<text class="zn" data-k="{k}" font-family="Cormorant Garamond" font-weight="{wt}" font-size="{fs:.2f}" fill="{col}">'
                     f'<textPath href="#{pid}" startOffset="50%" text-anchor="middle">{s}</textPath></text>')
        o.insert(0, '<defs>' + ''.join(defs) + '</defs>')
    if count_from is not None:
        rn = 57.5
        for h in range(1, 13):
            k = (count_from + h - 1) % 12; x, y = _xy(rn, k * 30)
            if h in good:
                o.append(f'<circle class="zg" data-h="{h}" cx="{x:.2f}" cy="{y:.2f}" r="{num_size * .74:.2f}" fill="{"#FFF6DA" if P["name"] == "day" else "rgba(217,165,122,.16)"}" '
                         f'stroke="{P["brass"]}" stroke-width="1.5"/>')
            o.append(f'<text class="zc" data-h="{h}" x="{x:.2f}" y="{y + num_size * .34:.2f}" text-anchor="middle" font-family="Cormorant Garamond" font-weight="600" '
                     f'font-size="{num_size}" fill="{P["terra"] if h in good else P["ink"]}">{h}</text>')
    rn_node = node_at or (34.0 if count_from is not None else 50.0)
    if rahu is not None:
        ketu = rahu + 180 if ketu is None else ketu
        ar, ak = _clock(rahu), _clock(ketu)
        fr = _clock(rahu_from) if rahu_from is not None else ar
        fk = _clock(rahu_from + 180 if ketu_from is None else ketu_from) if rahu_from is not None else ak
        if rahu_from is not None:
            for kind, a_from, a_to in (('rahu', fr, ar), ('ketu', fk, ak)):
                gx, gy = _xy(rn_node, a_from); o.append(node_marker(kind, gx, gy, P, node_r, cls='zgh', op=.8, ghost=True))
                ra = rn_node + node_r * 1.9; da = (a_to - a_from + 540) % 360 - 180; sg = 1 if da > 0 else -1
                s0 = a_from + 6 * sg; s1 = a_to - 8 * sg
                x0, y0 = _xy(ra, s0); x1, y1 = _xy(ra, s1); tx, ty = _xy(ra, s1 - 2.5 * sg)
                hx, hy = x1 - tx, y1 - ty; L = math.hypot(hx, hy) or 1; hx, hy = hx / L, hy / L; px, py = -hy, hx; hs = 3.3
                o.append(f'<g class="zar"><path d="M{x0:.2f},{y0:.2f} A{ra:.2f},{ra:.2f} 0 0 {1 if sg > 0 else 0} {x1:.2f},{y1:.2f}" fill="none" stroke="{P["terra"]}" stroke-width="1.6" stroke-linecap="round"/>'
                         f'<path d="M{x1 + hx * hs:.2f},{y1 + hy * hs:.2f} L{x1 - hx * hs + px * hs:.2f},{y1 - hy * hs + py * hs:.2f} L{x1 - hx * hs - px * hs:.2f},{y1 - hy * hs - py * hs:.2f} Z" fill="{P["terra"]}"/></g>')
        rx_, ry_ = _xy(rn_node, ar); kx, ky = _xy(rn_node, ak)
        o.append(f'<line class="zax" x1="{rx_:.2f}" y1="{ry_:.2f}" x2="{kx:.2f}" y2="{ky:.2f}" stroke="{P["brass"]}" stroke-width="1.3" stroke-dasharray="1 3.2" stroke-linecap="round"/>')
        o.append(f'<circle cx="0" cy="0" r="2.3" fill="{P["brass"]}"/>')
        for kind, x, y, a, f in (('rahu', rx_, ry_, ar, fr), ('ketu', kx, ky, ak, fk)):
            gy = _xy(rn_node, f)[1]   # the name goes on the side away from the ghost, so the arrow stays clear
            dy = -(node_r + tag_size * .55) if (rahu_from is not None and gy > y + 1) else node_r + tag_size * 1.05
            meta = f'data-a="{a:.3f}" data-f="{f:.3f}" data-r="{rn_node}" data-dy="{dy:.2f}"'
            o.append(node_marker(kind, x, y, P, node_r, cls='zm', extra=meta))
            if tags: o.append(_tag(kind.capitalize(), x, y + dy, P, tag_size, extra=f'data-k="{kind}"'))
    if moon and count_from is not None:
        mx, my = _xy(rn_node, count_from * 30)
        o.append(f'<g class="zmoon" transform="translate({mx:.2f} {my:.2f})"><circle r="{node_r + 1:.1f}" fill="#FBF3E2" stroke="{P["brass"]}" stroke-width="1.2"/>'
                 f'<path d="M-2.4,-6 A6.4,6.4 0 1 0 -2.4,6 A5,5 0 1 1 -2.4,-6 Z" fill="{P["brass"]}" opacity=".6"/></g>')
        if tags: o.append(_tag('your Moon', mx, my + node_r + tag_size * 1.05, P, tag_size * .9))
    if rising and count_from is not None:   # 28 Nov 2026: houses counted from the rising sign (the 10th house Sutra)
        mx, my = _xy(rn_node, count_from * 30)
        o.append(f'<g class="zmoon" transform="translate({mx:.2f} {my:.2f})"><circle r="{node_r + 1:.1f}" fill="{"#FBF3E2" if P["name"] == "day" else "#1C1611"}" stroke="{P["brass"]}" stroke-width="1.2"/>'
                 f'<path d="M0,{-node_r * .55:.2f} L{node_r * .52:.2f},{node_r * .36:.2f} L{-node_r * .52:.2f},{node_r * .36:.2f} Z" fill="{P["terra"]}"/></g>')
        if tags: o.append(_tag('rising sign', mx, my + node_r + tag_size * 1.05, P, tag_size * .9))
    V = 106
    mid = f'<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);line-height:0">{inner}</div>' if inner else ''
    return (f'<div class="zodw" data-mode="{mode}" style="position:relative;flex:0 0 auto;width:{size:.1f}px;height:{size:.1f}px">'
            f'<svg viewBox="{-V} {-V} {2 * V} {2 * V}" width="{size:.1f}" height="{size:.1f}" style="display:block;overflow:visible;font-variant-numeric:lining-nums">{"".join(o)}</svg>{mid}</div>')


def strip(P, size=920, mode='', amp=32.0, labels=True, tag_size=9.5):
    """the sky laid flat, 220 units wide: Rahu a quarter of the way along, Ketu three quarters"""
    W = 220.0; xR, xK = -W / 4, W / 4; y = lambda x: -amp * math.sin(2 * math.pi * (x - xR) / W)
    mc = '#7686A8' if P['name'] == 'day' else '#C9D3E6'; o = []
    o.append(f'<line x1="{-W / 2}" y1="0" x2="{W / 2}" y2="0" stroke="{SUN_LINE}" stroke-width="2.6" stroke-linecap="round"/>')
    pts = ' '.join(f'{x:.2f},{y(x):.2f}' for x in (-W / 2 + W * k / 240 for k in range(241)))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{mc}" stroke-width="2.6" stroke-linecap="round"/>')
    for x in (-W / 2, W / 2):   # the two ends are the same place in the sky
        o.append(f'<circle cx="{x}" cy="0" r="1.6" fill="{SUN_LINE}"/>')
    o.append(node_marker('rahu', xR, 0, P, 5.6, cls='pn')); o.append(node_marker('ketu', xK, 0, P, 5.6, cls='pn'))
    if labels:
        o.append(_tag('Rahu', xR, -15.5, P, tag_size + 2))
        o.append(_tag('Ketu', xK - 4, 15, P, tag_size + 2).replace('text-anchor="middle"', 'text-anchor="end"'))
        small = lambda x, yy, t, col: (f'<text x="{x:.2f}" y="{yy:.2f}" text-anchor="middle" font-family="Inter" font-weight="600" '
                                       f'font-size="{tag_size * .72:.2f}" letter-spacing=".9" fill="{col}">{t}</text>')
        pill = lambda x, yy, t, col: (f'<rect x="{x - len(t) * tag_size * .27:.2f}" y="{yy - tag_size * .62:.2f}" width="{len(t) * tag_size * .54:.2f}" height="{tag_size * 1.24:.2f}" rx="{tag_size * .62:.2f}" '
                                      f'fill="{P["paper"]}" stroke="{col}" stroke-opacity=".55" stroke-width=".8"/>' + small(x, yy + tag_size * .25, t, col))
        o.append(pill(0, 0, 'THE SUN’S PATH', '#C9652E'))
        o.append(small(0, -amp - 7, 'THE MOON’S PATH', '#5E6E91' if P['name'] == 'day' else mc))
        o.append(small(0, amp + 13, 'THE SKY ALL AROUND US, LAID FLAT', P['mute']))
        o.append(f'<text class="pe1" x="{xR + 5:.2f}" y="15" text-anchor="start" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="{tag_size + 1}" fill="{P["terra"]}" opacity=".8">eclipse of the Sun</text>')
        o.append(f'<text class="pe2" x="{xK - 4:.2f}" y="{26:.2f}" text-anchor="end" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="{tag_size + 1}" fill="{P["terra"]}" opacity="0">eclipse of the Moon</text>')
    xs = xR; x0 = xR - 6.0; u0 = (x0 + W / 2) / W   # the still: the dark new Moon half over the Sun at Rahu
    lit0 = (1 - math.cos(2 * math.pi * (x0 - xs) / W)) / 2; c0 = [round(a + (b - a) * lit0) for a, b in zip((52, 47, 42), (244, 239, 230))]
    o.append(f'<g class="psun" transform="translate({xs:.2f} 0)"><circle r="12" fill="{SUN}" opacity=".2"/><circle r="7.6" fill="{SUN}"/>'
             f'<circle r="7.6" fill="none" stroke="#C9521F" stroke-opacity=".5" stroke-width=".8"/></g>')
    o.append(f'<g class="pmoon" data-u0="{u0:.4f}" data-w="{W}" data-amp="{amp}" data-xr="{xR}" data-xk="{xK}" data-xs="{xs}" transform="translate({x0:.2f} {y(x0):.2f})">'
             f'<circle class="pmd" r="7.2" fill="rgb({c0[0]},{c0[1]},{c0[2]})" stroke="{P["ink2"]}" stroke-opacity=".45" stroke-width=".8"/></g>')
    VX, VY = 118, amp + 18
    h = size * 2 * VY / (2 * VX)
    return (f'<div class="pathw" data-mode="{mode}" style="position:relative;flex:0 0 auto;width:{size:.1f}px;height:{h:.1f}px">'
            f'<svg viewBox="{-VX} {-VY} {2 * VX} {2 * VY}" width="{size:.1f}" height="{h:.1f}" style="display:block;overflow:visible;font-variant-numeric:lining-nums">{"".join(o)}</svg></div>')


# ------------------------------------------------------------------ the nine grahas in the twelve signs (28 Nov 2026)
GRAHA = {'Sun': ('Su', '#D49A3C', '#E0A94A'), 'Moon': ('Mo', '#8B97A8', '#EFE9DD'), 'Mars': ('Ma', '#C2643A', '#E07B4F'),
         'Mercury': ('Me', '#6C8F6A', '#8DB389'), 'Jupiter': ('Ju', '#D8B25A', '#E3C26A'), 'Venus': ('Ve', '#C79AB4', '#D9AFC6'),
         'Saturn': ('Sa', '#4B5C8C', '#97A5D4'), 'Rahu': ('Ra', '#77706A', '#B0A89E'), 'Ketu': ('Ke', '#8A6A4A', '#C29A72')}
# where n grahas stand inside one sign: (degrees from the middle of the sign, distance from the centre). They show the sign, not the degree.
_SLOTS = {1: [(0, 56)], 2: [(-8, 60), (8, 42)], 3: [(-9, 60), (0, 40), (9, 60)], 4: [(-9.5, 61), (-4, 42), (5, 40), (9.5, 61)]}


def _ink_on(hexcol):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return '#16110D' if (.299 * r + .587 * g + .114 * b) > 135 else '#FFFDF8'


def sky_places(grahas):
    """{graha: (clock angle, radius, on_the_line)} for skywheel; a graha within 1.5 degrees of a sign edge goes on the line"""
    pos = {}; by = {}
    for g, lon in grahas.items():
        d = lon % 30
        if d < 1.5 or d > 28.5: pos[g] = ((round(lon / 30) % 12 * 30 - 15) % 360, 20.0, True)
        else: by.setdefault(int(lon // 30) % 12, []).append((d, g))
    for k, lst in by.items():
        lst.sort()
        for (d, g), (da, rr) in zip(lst, _SLOTS[len(lst)]): pos[g] = ((k * 30 + da) % 360, float(rr), False)
    return pos


def _outer(word, ang, size, R=100.0):
    """a word just outside the ring at clock angle ang: (x, y, anchor, bbox)"""
    x, y = _xy(R + 6, ang); a = math.radians(ang); sn, cs = math.sin(a), math.cos(a)
    anchor = 'middle' if abs(sn) < .26 else ('start' if sn > 0 else 'end')
    by = y + size * (.34 - .46 * cs); w = len(word) * size * .46
    x0 = x - w / 2 if anchor == 'middle' else (x if anchor == 'start' else x - w)
    return x, by, anchor, (x0, by - size * .78, x0 + w, by + size * .26)


def skywheel(P, size=700, grahas=None, asks=(), focus=None, around=(), mode='', tag_size=13.5, disc_r=8.0, name_size=10.6, marks=()):
    """size: the width in px of the ring itself. grahas: {name: sidereal longitude}.
    asks: [[graha, word]]: each is ringed, its sign lit, and the word written outside the ring.
    focus, around: the focus graha is ringed; around is [[signs ahead of it (0, 1, 11, 6), word]]: each of those signs is lit and named,
    and the grahas standing in it are ringed."""
    R1, R0 = 100.0, 72.0; gap = 1.1; o = []; defs = []; uid = f'sw{int(size)}{mode}{len(asks)}{focus or ""}'
    night = P['name'] == 'night'
    warm = 'rgba(217,165,122,.2)' if night else '#FFF1D2'; base = 'rgba(255,240,214,.05)' if night else '#FFFFFF'
    pos = sky_places(grahas); sign_of = {g: int(l // 30) % 12 for g, l in grahas.items()}
    steps = []          # (sign index, word, [grahas ringed]) one per step
    if marks: steps = [(k, w, list(gs)) for k, w, gs in marks]   # [[sign index, word or '', [grahas to ring]]]: full control
    elif asks: steps = [(sign_of[g], w, [g]) for g, w in asks]
    elif focus:
        for off, w in around:
            k = (sign_of[focus] + off) % 12
            steps.append((k, w, [g for g in grahas if sign_of[g] == k and g != focus and not pos[g][2]]))
    lit = {}
    for i, (k, _w, _g) in enumerate(steps): lit.setdefault(k, i)
    for k, s in enumerate(SIGNS):
        a0 = k * 30 - 15 + gap / 2; a1 = k * 30 + 15 - gap / 2
        o.append(f'<path d="{_wedge(R0, R1, a0, a1)}" fill="{base}" stroke="{P["line"]}" stroke-width="1.1"/>')
        if k in lit: o.append(f'<path data-step="{lit[k]}" d="{_wedge(R0, R1, a0, a1)}" fill="{warm}" stroke="{P["brass"]}" stroke-opacity=".8" stroke-width="1.5"/>')
        c = k * 30; bottom = 90 < c < 270; fs = name_size * (.84 if len(s) > 9 else .9 if len(s) > 7 else 1)
        rr = (R0 + R1) / 2 + (fs * .32 if bottom else -fs * .32)
        if bottom:
            x0, y0 = _xy(rr, c + 14.6); x1, y1 = _xy(rr, c - 14.6); d = f'M{x0:.2f},{y0:.2f} A{rr:.2f},{rr:.2f} 0 0 0 {x1:.2f},{y1:.2f}'
        else:
            x0, y0 = _xy(rr, c - 14.6); x1, y1 = _xy(rr, c + 14.6); d = f'M{x0:.2f},{y0:.2f} A{rr:.2f},{rr:.2f} 0 0 1 {x1:.2f},{y1:.2f}'
        pid = f'{uid}p{k}'; defs.append(f'<path id="{pid}" d="{d}" fill="none"/>')
        o.append(f'<text font-family="Cormorant Garamond" font-weight="{700 if k in lit else 600}" font-size="{fs:.2f}" fill="{P["ink"] if k in lit else P["ink2"]}">'
                 f'<textPath href="#{pid}" startOffset="50%" text-anchor="middle">{s}</textPath></text>')
    if 'Rahu' in pos and 'Ketu' in pos:
        (ar, rr_, _a), (ak, rk, _b) = pos['Rahu'], pos['Ketu']; x0, y0 = _xy(rr_, ar); x1, y1 = _xy(rk, ak)
        o.append(f'<line x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}" stroke="{P["brass"]}" stroke-opacity=".7" stroke-width="1.2" stroke-dasharray="1 3.2" stroke-linecap="round"/>')
    ringed = {}                                  # graha -> the step at which its ring shows (-1: always)
    if focus: ringed[focus] = -1
    for i, (_k, _w, gs) in enumerate(steps):
        for g in gs: ringed.setdefault(g, i)
    for g, (ang, rr, edge) in pos.items():
        ab, day, ngt = GRAHA[g]; col = ngt if night else day; x, y = _xy(rr, ang)
        st = ringed.get(g, 99)
        rim = f'<circle r="{disc_r + 1.6:.2f}" fill="none" stroke="{col}" stroke-width="1" stroke-dasharray="2 2"/>' if edge else ''
        o.append(f'<g class="gd" data-s="{st}" transform="translate({x:.2f} {y:.2f})">{rim}<circle r="{disc_r}" fill="{col}"/>'
                 f'<text y="{disc_r * .36:.2f}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="{disc_r * 1.04:.2f}" fill="{_ink_on(col)}">{ab}</text></g>')
        if g in ringed:
            o.append(f'<circle data-step="{st}" cx="{x:.2f}" cy="{y:.2f}" r="{disc_r + (3.6 if g == focus else 3.0):.2f}" fill="none" stroke="{P["terra"] if g == focus else P["brass"]}" stroke-width="{2.2 if g == focus else 1.7}"/>')
    box = [-106.0, -106.0, 106.0, 106.0]
    for i, (k, w, _g) in enumerate(steps):
        if not w: continue
        x, y, anchor, bb = _outer(w, k * 30, tag_size)
        o.append(f'<text data-step="{i}" x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="{tag_size}" fill="{P["terra"]}">{w}</text>')
        box = [min(box[0], bb[0] - 2), min(box[1], bb[1] - 2), max(box[2], bb[2] + 2), max(box[3], bb[3] + 2)]
    ppu = size / 212.0; w_px = (box[2] - box[0]) * ppu; h_px = (box[3] - box[1]) * ppu
    return (f'<div class="skyw" data-mode="{mode}" data-n="{len(steps)}" style="position:relative;flex:0 0 auto;width:{w_px:.1f}px;height:{h_px:.1f}px">'
            f'<svg viewBox="{box[0]:.2f} {box[1]:.2f} {box[2] - box[0]:.2f} {box[3] - box[1]:.2f}" width="{w_px:.1f}" height="{h_px:.1f}" style="display:block;overflow:visible;font-variant-numeric:lining-nums">'
            f'<defs>{"".join(defs)}</defs>{"".join(o)}</svg></div>')


# ------------------------------------------------------------------ the North Indian chart (1 Dec 2026)
# Sumant, 1 Dec 2026: "add the chart. I like it kind of in Western, but it has to be in the North Indian diamond shape as
# well. So that both Western and North Indian can see." The houses of the North Indian chart, house 1 at the top, going
# round to the left (counterclockwise); each house shows its sign number (Aries 1 ... Pisces 12) and the grahas in it.
# It takes the same grahas and marks as skywheel and lights its houses in the same steps, so the two can stand side by side.
_NI = {   # house: (polygon, sign-number spot, graha spot) on a 200 x 200 square
    1: ([(100, 0), (150, 50), (100, 100), (50, 50)], (100, 88), (100, 42)),
    2: ([(0, 0), (100, 0), (50, 50)], (50, 42), (50, 15)),
    3: ([(0, 0), (50, 50), (0, 100)], (40, 54), (15, 45)),
    4: ([(0, 100), (50, 50), (100, 100), (50, 150)], (86, 103), (46, 94)),
    5: ([(0, 100), (50, 150), (0, 200)], (40, 154), (15, 145)),
    6: ([(0, 200), (50, 150), (100, 200)], (50, 159), (50, 175)),
    7: ([(100, 200), (50, 150), (100, 100), (150, 150)], (100, 116), (100, 152)),
    8: ([(100, 200), (150, 150), (200, 200)], (150, 159), (150, 175)),
    9: ([(200, 200), (150, 150), (200, 100)], (160, 154), (185, 145)),
    10: ([(200, 100), (150, 150), (100, 100), (150, 50)], (114, 103), (154, 94)),
    11: ([(200, 100), (150, 50), (200, 0)], (160, 54), (185, 45)),
    12: ([(200, 0), (150, 50), (100, 0)], (150, 42), (150, 15)),
}


def diamond(P, size=480, grahas=None, first=0, marks=(), mode='', disc_r=7.6, num_size=8.6, tag_size=8.4):
    """size: the width in px of the square. grahas: {name: sidereal longitude}. first: the sign index (Aries 0) in house 1.
    marks: [[sign index, word or '', [grahas to ring]]], as skywheel: each lights its house in turn, writes the word under
    the grahas and rings them. mode 'asks' moves it with skywheel's motion (the class skyw)."""
    night = P['name'] == 'night'
    warm = 'rgba(217,165,122,.2)' if night else '#FFF1D2'; base = 'rgba(255,240,214,.05)' if night else '#FFFFFF'
    grahas = grahas or {}; o = []
    house_of = lambda k: (k - first) % 12 + 1
    lit = {}; words = {}; ringed = {}
    for i, (k, w, gs) in enumerate(marks):
        h = house_of(k); lit.setdefault(h, i); words.setdefault(h, (w, i))
        for g in gs: ringed.setdefault(g, i)
    for h, (poly, _n, _g) in _NI.items():
        pts = ' '.join(f'{x},{y}' for x, y in poly)
        o.append(f'<polygon points="{pts}" fill="{base}" stroke="{P["line"]}" stroke-width="1.1" stroke-linejoin="round"/>')
        if h in lit: o.append(f'<polygon data-step="{lit[h]}" points="{pts}" fill="{warm}" stroke="{P["brass"]}" stroke-opacity=".8" stroke-width="1.5" stroke-linejoin="round"/>')
    o.append(f'<rect x="0" y="0" width="200" height="200" fill="none" stroke="{P["ink2"]}" stroke-opacity=".5" stroke-width="1.2"/>')
    for h, (_p, (nx, ny), _g) in _NI.items():
        sign = (first + h - 1) % 12
        o.append(f'<text x="{nx}" y="{ny + num_size * .34:.2f}" text-anchor="middle" font-family="Inter" font-weight="{700 if h in lit else 500}" font-size="{num_size}" '
                 f'fill="{P["ink"] if h in lit else P["ink2"]}" fill-opacity="{1 if h in lit else .75}">{sign + 1}</text>')
    by = {}
    for g, lon in grahas.items(): by.setdefault(house_of(int(lon // 30) % 12), []).append(g)
    for h, gs in by.items():
        gx, gy = _NI[h][2]; n = len(gs); step = disc_r * 2.3
        for j, g in enumerate(gs):
            ab, day, ngt = GRAHA[g]; col = ngt if night else day; x = gx + (j - (n - 1) / 2) * step
            st = ringed.get(g, 99)
            o.append(f'<g class="gd" data-s="{st}" transform="translate({x:.2f} {gy:.2f})"><circle r="{disc_r}" fill="{col}"/>'
                     f'<text y="{disc_r * .36:.2f}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="{disc_r * 1.04:.2f}" fill="{_ink_on(col)}">{ab}</text></g>')
            if g in ringed: o.append(f'<circle data-step="{st}" cx="{x:.2f}" cy="{gy:.2f}" r="{disc_r + 3.0:.2f}" fill="none" stroke="{P["brass"]}" stroke-width="1.6"/>')
    for h, (w, i) in words.items():
        if not w: continue
        gx, gy = _NI[h][2]
        o.append(f'<text data-step="{i}" x="{gx}" y="{gy + disc_r + tag_size + 2.5:.2f}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" '
                 f'font-weight="600" font-size="{tag_size}" fill="{P["terra"]}">{w}</text>')
    return (f'<div class="skyw" data-mode="{mode}" data-n="{len(marks)}" style="position:relative;flex:0 0 auto;width:{size:.1f}px;height:{size:.1f}px">'
            f'<svg viewBox="-2 -2 204 204" width="{size:.1f}" height="{size:.1f}" style="display:block;overflow:visible;font-variant-numeric:lining-nums">{"".join(o)}</svg></div>')


# ------------------------------------------------------------------ a graha's backward loop, laid flat (28 Nov 2026)
def loop(P, size=900, graha='Saturn', back='26 July, at 20.5°: it turned back', turn='Thursday 10 December, at 13.7°: it turns forward',
         lanes=('April to July · forward', 'July to December · backward', 'December to March · forward again'), mode=''):
    """the same stretch of one sign crossed three times: forward (top lane), backward (middle), forward again (bottom).
    The still has the graha standing at the second turn. mode 'turn': it runs the whole path once, slows into each turn
    and waits at the second one."""
    night = P['name'] == 'night'; ab, day, ngt = GRAHA[graha]; col = ngt if night else day
    X0, X1, Y = -75.0, 75.0, 24.0; o = []
    faint = P['mute']; ink = P['ink']
    o.append(f'<path d="M-104,{-Y} L{X1},{-Y} A12,12 0 0 1 {X1},0" fill="none" stroke="{faint}" stroke-width="2.2" stroke-linecap="round"/>')
    o.append(f'<path d="M{X1},0 L{X0},0 A12,12 0 0 0 {X0},{Y}" fill="none" stroke="{P["terra"]}" stroke-width="2.6" stroke-linecap="round"/>')
    o.append(f'<path d="M{X0},{Y} L104,{Y}" fill="none" stroke="{P["brass"]}" stroke-width="2.6" stroke-linecap="round"/>')
    head = lambda x, y, d, c: f'<path d="M{x + 5 * d:.1f},{y} L{x - 3 * d:.1f},{y - 4.4} L{x - 3 * d:.1f},{y + 4.4} Z" fill="{c}"/>'
    o += [head(-10, -Y, 1, faint), head(0, 0, -1, P['terra']), head(22, Y, 1, P['brass']), head(104, Y, 1, P['brass'])]
    small = lambda x, y, t, c, anchor='middle': (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Inter" font-weight="600" font-size="6.1" '
                                                 f'letter-spacing="1" fill="{c}">{t.upper()}</text>')
    o += [small(-14, -Y - 6, lanes[0], faint), small(0, -6, lanes[1], P['terra']), small(30, Y - 6, lanes[2], P['brass'])]
    tag = lambda x, y, t, anchor: (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Cormorant Garamond" font-style="italic" font-weight="600" '
                                   f'font-size="10.5" fill="{ink}">{t}</text>')
    o += [tag(104, -Y - 16, back, 'end'), tag(-104, Y + 19, turn, 'start')]
    for x, y in ((X1 + 12, -Y / 2), (X0 - 12, Y / 2)): o.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{P["paper"]}" stroke="{ink}" stroke-width="1.2"/>')
    # the path the graha runs, as points: top lane, right turn, middle lane, left turn (to the tip, where it waits), bottom lane
    pts = [(-104 + (X1 + 104) * k / 29, -Y) for k in range(30)]
    pts += [(X1 + 12 * math.sin(math.pi * k / 10), -Y + 12 * (1 - math.cos(math.pi * k / 10))) for k in range(1, 10)]
    pts += [(X1 - (X1 - X0) * k / 29, 0.0) for k in range(30)]
    pts += [(X0 - 12 * math.sin(math.pi * k / 12), 12 * (1 - math.cos(math.pi * k / 12))) for k in range(1, 12)]
    tip = 30 + 9 + 30 + 5          # the point furthest left: the turn itself
    pts += [(X0 + (60 - X0) * k / 19, Y) for k in range(20)]
    sx, sy = pts[tip]
    o.append(f'<g class="lpg" data-tip="{tip}" data-pts="{";".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" transform="translate({sx:.2f} {sy:.2f})">'
             f'<circle r="13" fill="{col}" opacity=".2"/><circle r="8" fill="{col}"/>'
             f'<text y="2.9" text-anchor="middle" font-family="Inter" font-weight="700" font-size="8.3" fill="{_ink_on(col)}">{ab}</text></g>')
    VX, VY0, VY1 = 112, -Y - 30, Y + 26; h = size * (VY1 - VY0) / (2 * VX)
    return (f'<div class="loopw" data-mode="{mode}" style="position:relative;flex:0 0 auto;width:{size:.1f}px;height:{h:.1f}px">'
            f'<svg viewBox="{-VX} {VY0} {2 * VX} {VY1 - VY0}" width="{size:.1f}" height="{h:.1f}" style="display:block;overflow:visible;font-variant-numeric:lining-nums">{"".join(o)}</svg></div>')


MOTION = r"""(function(){
const sm=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)};
const pt=(r,a)=>{a=a*Math.PI/180;return [r*Math.sin(a),-r*Math.cos(a)]};
const lerpA=(a,b,p)=>{let d=((b-a+540)%360)-180;return a+d*p};
const zods=[...document.querySelectorAll('.body .zodw')].map(Z=>({mode:Z.dataset.mode,m:[...Z.querySelectorAll('.zm')],tg:[...Z.querySelectorAll('.zt')],ax:Z.querySelector('.zax'),
  gh:[...Z.querySelectorAll('.zgh')],ar:[...Z.querySelectorAll('.zar')],h:[...Z.querySelectorAll('.zh')],n:[...Z.querySelectorAll('.zc')],g:[...Z.querySelectorAll('.zg')],
  lit0:[...Z.querySelectorAll('.zh')].filter(e=>+e.getAttribute('opacity')>0).map(e=>+e.dataset.k)}));
function place(Z,at,op){   // put Rahu and Ketu (and their names and the line) at clock angles at[0], at[1]
  const xy=Z.m.map((e,i)=>{const r=+e.dataset.r;const [x,y]=pt(r,at[i]);e.setAttribute('transform',`translate(${x.toFixed(2)} ${y.toFixed(2)})`);e.setAttribute('opacity',op.toFixed(3));
   const tg=Z.tg.find(g=>g.dataset.k===(i?'ketu':'rahu'));if(tg){tg.setAttribute('x',x.toFixed(2));tg.setAttribute('y',(y+ +e.dataset.dy).toFixed(2));tg.setAttribute('opacity',op.toFixed(3));}return [x,y];});
  if(Z.ax&&xy.length===2){Z.ax.setAttribute('x1',xy[0][0].toFixed(2));Z.ax.setAttribute('y1',xy[0][1].toFixed(2));Z.ax.setAttribute('x2',xy[1][0].toFixed(2));Z.ax.setAttribute('y2',xy[1][1].toFixed(2));Z.ax.setAttribute('opacity',op.toFixed(3));}}
function zod(Z,t){
 if(Z.mode==='shift'){   // still: the new places. 1.2-1.7 s fade out, 1.9-2.4 s fade in at the old places, 2.4-6.2 s walk backward, 6.2-6.9 s ghosts and arrows return
  const out=sm(1.2,1.7,t)-sm(1.9,2.4,t), p=sm(2.4,6.2,t);
  place(Z,Z.m.map(e=>t<1.9?+e.dataset.a:lerpA(+e.dataset.f,+e.dataset.a,p)),1-out);
  const marks=t<1.9?1-sm(1.2,1.7,t):sm(6.2,6.9,t); Z.ar.forEach(e=>e.setAttribute('opacity',marks.toFixed(3))); Z.gh.forEach(e=>e.setAttribute('opacity',(.8*marks).toFixed(3)));
  const lit=t<1.9?1-sm(1.2,1.7,t):p; Z.h.forEach(e=>{if(Z.lit0.includes(+e.dataset.k))e.setAttribute('opacity',lit.toFixed(3));});}
 if(Z.mode==='count'){   // still: all there. 0.5-1.0 s it clears; from 1.3 s it counts 1 to 12 from the Moon; 4.9 s the rings; 5.7 s Rahu and Ketu
  const clear=sm(.5,1.0,t), keep=v=>(1-clear+Math.min(clear,v)).toFixed(3);
  Z.n.forEach(e=>{const h=+e.dataset.h;e.setAttribute('opacity',keep(sm(1.3+(h-1)*.28,1.5+(h-1)*.28,t)));});
  Z.g.forEach(e=>e.setAttribute('opacity',keep(sm(4.9,5.4,t))));
  const nodes=sm(5.7,6.3,t); Z.m.concat(Z.tg.filter(g=>g.dataset.k)).forEach(e=>e.setAttribute('opacity',keep(nodes))); if(Z.ax)Z.ax.setAttribute('opacity',keep(nodes));
  Z.h.forEach(e=>{if(Z.lit0.includes(+e.dataset.k))e.setAttribute('opacity',keep(nodes));});}
}
const mix=(c0,c1,p)=>`rgb(${c0.map((v,i)=>Math.round(v+(c1[i]-v)*p)).join(',')})`;
const pws=[...document.querySelectorAll('.body .pathw')].map(W=>{const m=W.querySelector('.pmoon');return m?{mode:W.dataset.mode,m,d:m.querySelector('.pmd'),u0:+m.dataset.u0,w:+m.dataset.w,amp:+m.dataset.amp,
  xr:+m.dataset.xr,xk:+m.dataset.xk,xs:+m.dataset.xs,s:W.querySelector('.psun'),e1:[...W.querySelectorAll('.pe1')],e2:[...W.querySelectorAll('.pe2')]}:null}).filter(Boolean);
function pw(W,t){   // the Moon runs once along its path in 8 s, left to right, starting from the still
 if(W.mode!=='orbit')return;
 const u=(W.u0+t/8)%1, x=-W.w/2+W.w*u, y=-W.amp*Math.sin(2*Math.PI*(x-W.xr)/W.w);
 W.m.setAttribute('transform',`translate(${x.toFixed(2)} ${y.toFixed(2)})`);
 const lit=(1-Math.cos(2*Math.PI*(x-W.xs)/W.w))/2, red=Math.max(0,1-Math.abs(x-W.xk)/11), cover=Math.max(0,1-Math.abs(x-W.xs)/12);
 W.d.setAttribute('fill',red>0?mix([244,239,230],[150,62,44],red):mix([52,47,42],[244,239,230],lit));
 if(W.s)W.s.setAttribute('opacity',(1-.25*cover).toFixed(3));
 W.e1.forEach(e=>e.setAttribute('opacity',Math.min(1,cover*1.6).toFixed(3))); W.e2.forEach(e=>e.setAttribute('opacity',Math.min(1,red*1.6).toFixed(3)));}
const sks=[...document.querySelectorAll('.body .skyw')].map(W=>({mode:W.dataset.mode,n:Math.max(1,+W.dataset.n),d:[...W.querySelectorAll('.gd')],st:[...W.querySelectorAll('[data-step]')]}));
function skw(W,t){   // still: all there. 0.5-1.0 s the marks go and the grahas dim; from 1.4 s each step lights in turn (its sign, its word, its grahas); 6.9-7.5 s the rest come back
 if(!W.mode)return;
 const out=sm(.5,1.0,t), back=sm(6.9,7.5,t), T0=1.4, D=(6.2-T0)/W.n, on=k=>k<0?1:sm(T0+k*D,T0+k*D+.5,t);
 W.st.forEach(e=>e.setAttribute('opacity',(1-out+Math.min(out,on(+e.dataset.step))).toFixed(3)));
 W.d.forEach(e=>{const k=+e.dataset.s, v=k>=99?back:Math.max(on(k),back); e.setAttribute('opacity',(1-.74*(out-Math.min(out,v))).toFixed(3));});}
const lps=[...document.querySelectorAll('.body .loopw')].map(W=>{const g=W.querySelector('.lpg');return {mode:W.dataset.mode,g,tip:+g.dataset.tip,p:g.dataset.pts.split(';').map(q=>q.split(',').map(Number))}});
function lpw(W,t){   // still: standing at the second turn. 0.5-0.9 s it goes; 1.0 s it starts on the top lane, turns back at 2.6 s, reaches the second turn at 5.0 s, waits to 5.9 s, walks on to 7.0 s; 7.5-8 s back to the still
 if(W.mode!=='turn')return;
 const K=[[1.0,0],[2.3,29],[2.9,39],[4.6,69],[5.0,W.tip],[5.9,W.tip],[7.0,W.p.length-1]];
 let i=W.tip; if(t>=1.0&&t<7.4){i=W.p.length-1; for(let k=0;k<K.length-1;k++){if(t>=K[k][0]&&t<K[k+1][0]){const u=sm(K[k][0],K[k+1][0],t);i=K[k][1]+(K[k+1][1]-K[k][1])*u;break;}}}
 const a=Math.floor(i),b=Math.min(W.p.length-1,a+1),f=i-a,x=W.p[a][0]+(W.p[b][0]-W.p[a][0])*f,y=W.p[a][1]+(W.p[b][1]-W.p[a][1])*f;
 W.g.setAttribute('transform',`translate(${x.toFixed(2)} ${y.toFixed(2)})`);
 W.g.setAttribute('opacity',(1-(sm(.5,.9,t)-sm(1.0,1.3,t))-(sm(7.0,7.4,t)-sm(7.5,7.9,t))).toFixed(3));}
const prev=window.__fab; window.__fab=function(t){if(prev)prev(t); zods.forEach(Z=>zod(Z,t)); pws.forEach(W=>pw(W,t)); sks.forEach(W=>skw(W,t)); lps.forEach(W=>lpw(W,t));};
window.__fab(0);})();"""
