"""Two drawings for the Nadi reading rules (1 Dec 2026).

Sumant, Tue 1 Dec 2026 11:30 AM Toronto: "other rules ... how 5, 9 support him, 2, 1[2] are whatever the function they
perform, and how 3, 11 are opposition, energetically, visually explain ... so that makes sense. That's why it's an
opposition. Secondly, there's a Nadi concept like the lower degree becomes a source, middle degree becomes a medium, and
higher degree becomes a result ... make some post on these two ... make some animations ... so that it becomes a
prediction hub."

dirwheel(P, size, focus, mode, ...)  the twelve signs as the four Nadi directions (R. G. Rao, Fundamentals, ch. 8, p. 16:
    East Aries, Leo, Sagittarius; South Taurus, Virgo, Capricorn; West Gemini, Libra, Aquarius; North Cancer, Scorpio,
    Pisces), each a pastel of Sumant's palette (fire apricot, earth sage, air powder blue, water lavender), the three signs
    of a direction joined as a triangle. Modes (each still is the finished picture; RULES_MOTION moves it in 8 s):
      'directions'  all four; moving: the directions light one by one, East, South, West, North
      'trine'       a graha's own direction: its sign, the 5th and the 9th, the triangle drawn and a light running round it
      'face'        its direction and the one across: lines to the 3rd, 7th and 11th, light running both ways on them
      'next'        the sign ahead (2nd) and the sign behind (12th), the graha stepping forward and looking back
      'all'         everything at once from one graha, for a summary
degbar(P, size, grahas, mode)  one sign laid flat as 0 to 30 degrees, grahas standing at their degrees, the order of the
    degrees drawn as arcs from the lowest to the highest. Mode 'flow': a light runs from the lowest up, each graha lights
    as it arrives, the last one glows."""
import math
import look_zodiac as Z

DIRS = ['East', 'South', 'West', 'North']
ELEM = ['fire', 'earth', 'air', 'water']
TINT = {'day': ['#F6D5B8', '#C9D8C5', '#CFE0EE', '#DCD3EC'],
        'night': ['rgba(226,138,98,.30)', 'rgba(141,179,137,.28)', 'rgba(140,175,210,.28)', 'rgba(170,150,210,.28)']}
STRONG = {'day': ['#C26A4A', '#5E8A5B', '#5F86AD', '#7E6BAA'], 'night': ['#E7A070', '#9DC29A', '#9DBEDF', '#B9A8E0']}
ORD = {1: '1st', 2: '2nd', 3: '3rd', 5: '5th', 7: '7th', 9: '9th', 11: '11th', 12: '12th'}


def _arc_path(r, a0, a1):
    x0, y0 = Z._xy(r, a0); x1, y1 = Z._xy(r, a1); sweep = 1 if a1 > a0 else 0
    return f'M{x0:.2f},{y0:.2f} A{r},{r} 0 0 {sweep} {x1:.2f},{y1:.2f}'


def dirwheel(P, size=640, focus=None, mode='directions', graha='Saturn', name_size=10.4, tag_size=12.5, legend=True):
    """focus: the sign index (Aries 0) the graha stands in; graha: the disc's graha (its colour and letters)"""
    pal = P['name']; tint = TINT[pal]; strong = STRONG[pal]; R1, R0, RT = 100.0, 72.0, 64.0; gap = 1.1
    base = 'rgba(255,240,214,.05)' if pal == 'night' else '#FFFFFF'
    o, defs = [], []; uid = f'dw{int(size)}{mode}{focus}'
    f = focus if focus is not None else 0; fd = f % 4; od = (fd + 2) % 4
    rel = lambda k: (k - f) % 12 + 1                 # the count from the focus sign, 1 to 12
    if mode == 'directions': shown = set(range(12)); tris = [0, 1, 2, 3]
    elif mode == 'trine': shown = {k for k in range(12) if k % 4 == fd}; tris = [fd]
    elif mode == 'face': shown = {k for k in range(12) if k % 4 in (fd, od)}; tris = [fd, od]
    elif mode == 'next': shown = {f}; tris = []
    else: shown = {k for k in range(12) if k % 4 in (fd, od)}; tris = [fd, od]       # 'all'
    near = {(f + 1) % 12, (f - 1) % 12} if mode in ('next', 'all') else set()
    for k, s in enumerate(Z.SIGNS):
        a0 = k * 30 - 15 + gap / 2; a1 = k * 30 + 15 - gap / 2; d = k % 4
        o.append(f'<path d="{Z._wedge(R0, R1, a0, a1)}" fill="{base}" stroke="{P["line"]}" stroke-width="1.1"/>')
        op = 1 if k in shown else 0
        fill = '#FFF1D2' if (k in near and pal == 'day') else ('rgba(217,165,122,.2)' if k in near else tint[d])
        o.append(f'<path class="dwt" data-k="{k}" data-d="{d}" data-r="{rel(k)}" data-near="{1 if k in near else 0}" d="{Z._wedge(R0, R1, a0, a1)}" '
                 f'data-on="{1 if (k in shown or k in near) else 0}" fill="{fill}" stroke="{strong[d] if k not in near else P["brass"]}" stroke-opacity=".55" stroke-width="1.3" opacity="{1 if (k in shown or k in near) else 0}"/>')
        c = k * 30; bottom = 90 < c < 270; fs = name_size * (.84 if len(s) > 9 else .9 if len(s) > 7 else 1)
        rr = (R0 + R1) / 2 + (fs * .32 if bottom else -fs * .32)
        if bottom:
            x0, y0 = Z._xy(rr, c + 14.6); x1, y1 = Z._xy(rr, c - 14.6); dd = f'M{x0:.2f},{y0:.2f} A{rr:.2f},{rr:.2f} 0 0 0 {x1:.2f},{y1:.2f}'
        else:
            x0, y0 = Z._xy(rr, c - 14.6); x1, y1 = Z._xy(rr, c + 14.6); dd = f'M{x0:.2f},{y0:.2f} A{rr:.2f},{rr:.2f} 0 0 1 {x1:.2f},{y1:.2f}'
        pid = f'{uid}p{k}'; defs.append(f'<path id="{pid}" d="{dd}" fill="none"/>')
        o.append(f'<text font-family="Cormorant Garamond" font-weight="600" font-size="{fs:.2f}" fill="{P["ink"]}"><textPath href="#{pid}" startOffset="50%" text-anchor="middle">{s}</textPath></text>')
    # the four triangles (the three signs of one direction are 1st, 5th and 9th from one another)
    per = 3 * 2 * RT * math.sin(math.radians(60))
    for d in range(4):
        pts = [Z._xy(RT, (d + 4 * j) * 30) for j in range(3)]
        dpath = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts) + ' Z'
        o.append(f'<path class="dtr" data-d="{d}" d="{dpath}" fill="{tint[d]}" fill-opacity=".35" stroke="{strong[d]}" stroke-width="1.7" stroke-linejoin="round" '
                 f'stroke-dasharray="{per:.1f}" stroke-dashoffset="0" data-per="{per:.1f}" data-on="{1 if d in tris else 0}" opacity="{1 if d in tris else 0}"/>')
    words = []
    if mode in ('trine', 'all'): words += [((f + 4) % 12, '5th'), ((f + 8) % 12, '9th')]
    if mode in ('face', 'all'):
        for n in (3, 7, 11):
            k = (f + n - 1) % 12; x1, y1 = Z._xy(RT, f * 30); x2, y2 = Z._xy(RT, k * 30)
            o.append(f'<line class="dln" data-n="{n}" x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{P["terra"]}" stroke-opacity=".85" stroke-width="1.6" '
                     f'stroke-linecap="round" stroke-dasharray="{math.hypot(x2 - x1, y2 - y1):.1f}" stroke-dashoffset="0" data-len="{math.hypot(x2 - x1, y2 - y1):.1f}"/>')
            o.append(f'<circle class="dbd" data-x1="{x1:.2f}" data-y1="{y1:.2f}" data-x2="{x2:.2f}" data-y2="{y2:.2f}" cx="{x2:.2f}" cy="{y2:.2f}" r="2.6" fill="{P["terra"]}" opacity="0"/>')
            words.append((k, ORD[n]))
    if mode in ('next', 'all'):
        for k, w, a0, a1 in (((f + 1) % 12, '2nd · ahead', f * 30 + 4, f * 30 + 26), ((f - 1) % 12, '12th · behind', f * 30 - 4, f * 30 - 26)):
            o.append(f'<path class="dnx" d="{_arc_path(108, a0, a1)}" fill="none" stroke="{P["brass"]}" stroke-width="1.6" stroke-linecap="round" marker-end="url(#{uid}ah)"/>')
            words.append((k, w))
        defs.append(f'<marker id="{uid}ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{P["brass"]}"/></marker>')
    if mode == 'trine':
        tri = [Z._xy(RT, ((f + 4 * j) % 12) * 30) for j in range(3)]
        o.append(f'<circle class="dbt" data-pts="{";".join(f"{x:.2f},{y:.2f}" for x, y in tri)}" cx="{tri[0][0]:.2f}" cy="{tri[0][1]:.2f}" r="3.2" fill="{strong[fd]}" opacity="0"/>')
    box = [-118.0, -118.0, 118.0, 118.0]
    for k, w in words:
        x, y, anchor, bb = Z._outer(w, k * 30, tag_size, R=106 if mode in ('next', 'all') and 'ahead' not in w and 'behind' not in w else (112 if ('ahead' in w or 'behind' in w) else 100))
        o.append(f'<text class="dwd" data-k="{k}" x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="{tag_size}" fill="{P["terra"]}">{w}</text>')
        box = [min(box[0], bb[0] - 2), min(box[1], bb[1] - 2), max(box[2], bb[2] + 2), max(box[3], bb[3] + 2)]
    if focus is not None:
        ab, day, ngt = Z.GRAHA[graha]; col = ngt if pal == 'night' else day; x, y = Z._xy(50, f * 30)
        o.append(f'<g class="dgr" data-a="{f * 30}" transform="translate({x:.2f} {y:.2f})"><circle r="11.5" fill="none" stroke="{P["brass"]}" stroke-width="1.6"/><circle r="8.6" fill="{col}"/>'
                 f'<text y="{8.6 * .36:.2f}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="{8.6 * 1.04:.2f}" fill="{Z._ink_on(col)}">{ab}</text></g>')
    ppu = size / 236.0; w_px = (box[2] - box[0]) * ppu; h_px = (box[3] - box[1]) * ppu
    leg = ''
    if legend:
        chips = ''.join(f'<div style="display:flex;align-items:center;gap:10px"><span style="width:20px;height:20px;border-radius:50%;background:{tint[d]};border:2px solid {strong[d]}"></span>'
                        f'<span style="font:600 21px/1.2 Inter;letter-spacing:.12em;text-transform:uppercase;color:{P["ink2"]}">{DIRS[d]} · {ELEM[d]}</span></div>'
                        for d in range(4) if mode in ('directions', 'all') or d in tris or (mode == 'next' and d == fd))
        leg = f'<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:12px 30px;margin-top:14px;max-width:900px">{chips}</div>'
    return (f'<div style="display:flex;flex-direction:column;align-items:center"><div class="dirw" data-mode="{mode}" data-f="{f}" data-fd="{fd}" data-od="{od}" '
            f'style="position:relative;flex:0 0 auto;width:{w_px:.1f}px;height:{h_px:.1f}px">'
            f'<svg viewBox="{box[0]:.2f} {box[1]:.2f} {box[2] - box[0]:.2f} {box[3] - box[1]:.2f}" width="{w_px:.1f}" height="{h_px:.1f}" style="display:block;overflow:visible">'
            f'<defs>{"".join(defs)}</defs>{"".join(o)}</svg></div>{leg}</div>')


def degbar(P, size=900, grahas=(), mode='flow', label='One sign · 30 degrees'):
    """grahas: [{'graha', 'deg', 'role'?, 'word'?}], in any order; they are drawn by degree and the arcs run from low to high"""
    pal = P['name']; W, H = 900.0, 372.0; x0, x1 = 50.0, 850.0; X = lambda d: x0 + (x1 - x0) * d / 30.0
    gs = sorted(grahas, key=lambda g: g['deg']); o = []; RD = 34.0; CY = 162.0; BY = 214.0
    o.append(f'<defs><radialGradient id="dgl"><stop offset="0" stop-color="{P["brass"]}" stop-opacity=".9"/><stop offset="1" stop-color="{P["brass"]}" stop-opacity="0"/></radialGradient>'
             f'<marker id="dah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{P["terra"]}"/></marker>'
             f'<marker id="dfw" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{P["ink2"]}"/></marker></defs>')
    o.append(f'<rect x="{x0}" y="{BY}" width="{x1 - x0}" height="46" rx="23" fill="{P["card"] if pal == "day" else "rgba(255,240,214,.06)"}" stroke="{P["line"]}" stroke-width="2"/>')
    for d in range(0, 31, 5):
        x = X(d); big = d % 10 == 0
        o.append(f'<line x1="{x:.1f}" y1="{BY + 46}" x2="{x:.1f}" y2="{BY + (62 if big else 54)}" stroke="{P["ink2"]}" stroke-opacity=".5" stroke-width="{2.2 if big else 1.5}"/>')
        if big: o.append(f'<text x="{x:.1f}" y="{BY + 90}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="24" fill="{P["ink2"]}">{d}°</text>')
    o.append(f'<line x1="{x0 + 230}" y1="{BY + 118}" x2="{x1 - 230}" y2="{BY + 118}" stroke="{P["ink2"]}" stroke-opacity=".6" stroke-width="2.2" marker-end="url(#dfw)"/>'
             f'<text x="{W / 2}" y="{BY + 150}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="27" fill="{P["ink2"]}">a graha moving forward climbs the degrees</text>')
    for i in range(len(gs) - 1):
        xa, xb = X(gs[i]['deg']) + RD + 4, X(gs[i + 1]['deg']) - RD - 4; mid = (xa + xb) / 2; hgt = 60
        path = f'M{xa:.1f},{CY} Q{mid:.1f},{CY - hgt} {xb:.1f},{CY}'
        L = math.hypot(xb - xa, hgt) * 1.15
        o.append(f'<path class="dga" data-i="{i}" d="{path}" fill="none" stroke="{P["terra"]}" stroke-width="3" stroke-linecap="round" marker-end="url(#dah)" '
                 f'stroke-dasharray="{L:.1f}" stroke-dashoffset="0" data-len="{L:.1f}"/>')
        o.append(f'<circle class="dgb" data-i="{i}" data-p="{xa:.1f},{CY};{mid:.1f},{CY - hgt};{xb:.1f},{CY}" r="8" fill="{P["terra"]}" opacity="0"/>')
    for i, g in enumerate(gs):
        ab, day, ngt = Z.GRAHA[g['graha']]; col = ngt if pal == 'night' else day; x = X(g['deg'])
        o.append(f'<circle class="dgh" data-i="{i}" cx="{x:.1f}" cy="{CY}" r="74" fill="url(#dgl)" opacity="{.42 if i == len(gs) - 1 else 0}"/>')
        o.append(f'<line x1="{x:.1f}" y1="{CY + RD}" x2="{x:.1f}" y2="{BY}" stroke="{col}" stroke-width="3.4"/>')
        o.append(f'<g class="dgd" data-i="{i}" transform="translate({x:.1f} {CY})"><circle r="{RD}" fill="{col}"/>'
                 f'<text y="{RD * .36:.1f}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="{RD * 1.0:.1f}" fill="{Z._ink_on(col)}">{ab}</text></g>')
        o.append(f'<text x="{x:.1f}" y="{BY + 31}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="22" fill="{P["ink"]}">{g["deg"]:g}°</text>')
        if g.get('role'):
            o.append(f'<text class="dgr2" data-i="{i}" x="{x:.1f}" y="{62 if g.get("word") else 96}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-weight="700" font-size="44" fill="{P["terra"]}">{g["role"]}</text>')
        if g.get('word'):
            o.append(f'<text class="dgw" data-i="{i}" x="{x:.1f}" y="{CY - RD - 16}" text-anchor="middle" font-family="Inter" font-weight="650" font-size="22" letter-spacing="1.2" fill="{P["ink2"]}">{g["graha"].upper()} · {g["word"]}</text>')
    if label: o.append(f'<text x="{x0}" y="14" font-family="Inter" font-weight="650" font-size="20" letter-spacing="3" fill="{P["mute"]}">{label.upper()}</text>')
    h = size * H / W
    return (f'<div class="degw" data-mode="{mode}" data-n="{len(gs)}" style="position:relative;flex:0 0 auto;width:{size:.1f}px;height:{h:.1f}px">'
            f'<svg viewBox="0 -8 {W} {H}" width="{size:.1f}" height="{h:.1f}" style="display:block;overflow:visible">{"".join(o)}</svg></div>')


RULES_MOTION = r"""(function(){
const sm=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)}, bump=(a,d,t)=>t>a&&t<a+d?Math.sin(Math.PI*(t-a)/d):0;
const ws=[...document.querySelectorAll('.body .dirw')].map(W=>({mode:W.dataset.mode,f:+W.dataset.f,fd:+W.dataset.fd,od:+W.dataset.od,
  t:[...W.querySelectorAll('.dwt')],tr:[...W.querySelectorAll('.dtr')],ln:[...W.querySelectorAll('.dln')],bd:[...W.querySelectorAll('.dbd')],
  wd:[...W.querySelectorAll('.dwd')],nx:[...W.querySelectorAll('.dnx')],g:W.querySelector('.dgr'),bt:W.querySelector('.dbt')}));
const show=(e,v)=>e.setAttribute('opacity',(e.dataset.on==='0'?0:Math.max(0,Math.min(1,v))).toFixed(3));
function draw(e,p){const L=+(e.dataset.per||e.dataset.len);e.setAttribute('stroke-dashoffset',(L*(1-p)).toFixed(2));}
function dw(W,t){
 const out=sm(.4,.9,t), back=sm(6.9,7.5,t), keep=v=>1-out+Math.min(out,v);
 if(W.mode==='directions'){
  const on=d=>Math.max(sm(1.2+d*1.25,1.8+d*1.25,t),back);
  W.t.forEach(e=>show(e,keep(on(+e.dataset.d))));
  W.tr.forEach(e=>{const d=+e.dataset.d;show(e,keep(on(d)));draw(e,t<.9?1:Math.max(sm(1.3+d*1.25,2.3+d*1.25,t),back));});}
 if(W.mode==='trine'){
  W.t.forEach(e=>{const r=+e.dataset.r;const v=r===1?sm(1.0,1.4,t):(r===5?sm(2.0,2.4,t):sm(3.0,3.4,t));show(e,keep(Math.max(v,back)));});
  W.tr.forEach(e=>{show(e,keep(Math.max(sm(1.4,1.6,t),back)));draw(e,t<.9?1:Math.max(sm(1.5,3.9,t),back));});
  if(W.bt){const P=W.bt.dataset.pts.split(';').map(q=>q.split(',').map(Number));const u=sm(4.0,6.6,t)*3;const i=Math.min(2,Math.floor(u)),f=u-i,a=P[i],b=P[(i+1)%3];
   W.bt.setAttribute('cx',(a[0]+(b[0]-a[0])*f).toFixed(2));W.bt.setAttribute('cy',(a[1]+(b[1]-a[1])*f).toFixed(2));show(W.bt,t>4.0&&t<6.7?1:0);}
  W.wd.forEach(e=>{const r=(+e.dataset.k-W.f+12)%12+1;show(e,keep(Math.max(r===5?sm(2.0,2.4,t):sm(3.0,3.4,t),back)));});}
 if(W.mode==='face'||W.mode==='all'){
  const T={3:1.8,7:2.6,11:3.4};
  W.t.forEach(e=>{const d=+e.dataset.d,r=+e.dataset.r;let v;if(+e.dataset.near)v=sm(5.0,5.4,t);else if(d===W.fd)v=sm(1.0,1.5,t);else v=sm(T[r]||1.8,(T[r]||1.8)+.4,t);show(e,keep(Math.max(v,back)));});
  W.tr.forEach(e=>{const d=+e.dataset.d;const v=d===W.fd?sm(1.0,1.5,t):sm(4.1,4.6,t);show(e,keep(Math.max(v,back)));draw(e,t<.9?1:Math.max(d===W.fd?sm(1.0,1.8,t):sm(4.1,5.0,t),back));});
  W.ln.forEach(e=>{const n=+e.dataset.n;show(e,keep(Math.max(sm(T[n],T[n]+.3,t),back)));draw(e,t<.9?1:Math.max(sm(T[n],T[n]+.7,t),back));});
  W.bd.forEach((e,i)=>{const ph=((t-5.0)/1.0+i*.33)%2, u=ph<1?ph:2-ph, x1=+e.dataset.x1,y1=+e.dataset.y1,x2=+e.dataset.x2,y2=+e.dataset.y2;
   e.setAttribute('cx',(x1+(x2-x1)*u).toFixed(2));e.setAttribute('cy',(y1+(y2-y1)*u).toFixed(2));show(e,t>5.0&&t<6.9?1:0);});
  W.wd.forEach(e=>{const r=(+e.dataset.k-W.f+12)%12+1;const v=T[r]?sm(T[r],T[r]+.4,t):(r===5||r===9?sm(1.4,1.8,t):sm(5.0,5.4,t));show(e,keep(Math.max(v,back)));});
  W.nx.forEach(e=>show(e,keep(Math.max(sm(5.0,5.4,t),back))));}
 if(W.mode==='next'){
  W.t.forEach(e=>{const r=+e.dataset.r;const v=r===1?1:(r===2?sm(1.6,2.2,t):sm(4.4,5.0,t));show(e,keep(Math.max(v,back)));});
  W.nx.forEach((e,i)=>show(e,keep(Math.max(i===0?sm(1.4,2.0,t):sm(4.2,4.8,t),back))));
  W.wd.forEach(e=>{const r=(+e.dataset.k-W.f+12)%12+1;show(e,keep(Math.max(r===2?sm(1.6,2.2,t):sm(4.4,5.0,t),back)));});
  if(W.g){const a0=+W.g.dataset.a, a=a0+18*bump(1.4,2.4,t)-10*bump(4.2,2.0,t), r=50, x=r*Math.sin(a*Math.PI/180), y=-r*Math.cos(a*Math.PI/180);W.g.setAttribute('transform',`translate(${x.toFixed(2)} ${y.toFixed(2)})`);}}
}
const bs=[...document.querySelectorAll('.body .degw')].map(W=>({n:+W.dataset.n,a:[...W.querySelectorAll('.dga')],b:[...W.querySelectorAll('.dgb')],h:[...W.querySelectorAll('.dgh')],
  d:[...W.querySelectorAll('.dgd')],r:[...W.querySelectorAll('.dgr2')],w:[...W.querySelectorAll('.dgw')]}));
function qb(p,u){const [a,c,b]=p;return [(1-u)*(1-u)*a[0]+2*(1-u)*u*c[0]+u*u*b[0],(1-u)*(1-u)*a[1]+2*(1-u)*u*c[1]+u*u*b[1]];}
function dg(W,t){   // still: all there. 0.4-0.9 s the order goes; from 1.2 s the first lights, a light runs to the next, each lights in turn; the last glows
 const out=sm(.4,.9,t), back=sm(6.9,7.5,t), keep=v=>1-out+Math.min(out,v), n=W.n, D=(5.0-1.2)/Math.max(1,n-1), at=i=>1.2+i*D;
 W.d.forEach(e=>{const i=+e.dataset.i;const v=Math.max(sm(at(i),at(i)+.4,t),back);e.setAttribute('opacity',(1-.6*(out-Math.min(out,v))).toFixed(3));
  const s=1+.12*bump(at(i),.8,t);const tr=e.getAttribute('transform').replace(/ scale\([^)]*\)/,'');e.setAttribute('transform',tr+` scale(${s.toFixed(3)})`);});
 W.r.forEach(e=>{const i=+e.dataset.i;show(e,keep(Math.max(sm(at(i)+.2,at(i)+.6,t),back)));});
 W.w.forEach(e=>{const i=+e.dataset.i;show(e,keep(Math.max(sm(at(i),at(i)+.4,t),back)));});
 W.a.forEach(e=>{const i=+e.dataset.i;show(e,keep(Math.max(sm(at(i)+.3,at(i)+.5,t),back)));draw(e,t<.9?1:Math.max(sm(at(i)+.3,at(i+1)-.1,t),back));});
 W.b.forEach(e=>{const i=+e.dataset.i;const p=e.dataset.p.split(';').map(q=>q.split(',').map(Number));const u=sm(at(i)+.3,at(i+1)-.1,t);const [x,y]=qb(p,u);
  e.setAttribute('cx',x.toFixed(1));e.setAttribute('cy',y.toFixed(1));show(e,t>at(i)+.3&&t<at(i+1)?1:0);});
 W.h.forEach(e=>{const i=+e.dataset.i;if(i!==n-1){show(e,0);return;}const v=.42*(1-out+Math.min(out,back))+(t>at(i)?.5*Math.sin(Math.PI*sm(at(i),at(i)+1.8,t))+.42*sm(at(i),at(i)+1.8,t)*(1-back):0);show(e,Math.min(1,v));});}
const prev=window.__fab; window.__fab=function(t){if(prev)prev(t); ws.forEach(W=>dw(W,t)); bs.forEach(W=>dg(W,t));};
window.__fab(0);})();"""
