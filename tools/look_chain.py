"""The chain: one thing passes from graha to graha, changes at each, and lands as the object itself (1 Dec 2026).

Sumant turned down two animations of a combination on 1 Dec 2026 (tools/look_blend.py at 11:56 AM: "It really doesn't show
the process from subtle to gross. It just like increases it"; tools/look_flow.py at 12:06 PM: "No, again, really bad
animation"). Asked at 12:10 PM what was missing, he picked two answers:
  "One thing transforming": a chain in order, not three things meeting: Saturn's profession passes into Mercury and changes,
      then into Rahu and becomes software. Source, medium, result.
  "Real orbs and light": the 3D grahas, big on screen, their light pouring together and forming the object itself. Almost no
      words or boxes.
So: light comes down to the first graha and leaves it as a thing with a body; the thing travels on a ray to the next graha,
passes behind it and comes out changed; and so on, each graha adding its own strand of light to the ray, until the thing lands
and stands as the object. Nothing grows or slides for show: the thing keeps one size from start to end.

chain(P, size, story)  story 'software': Saturn (profession) gives a blank slate, Mercury (knowledge) writes on it,
    Rahu (illusion) lights it up as a screen; it lands as a laptop running code.
The still is the finished picture: the three orbs with one word each, the ray with its strands, two small prints of the
earlier stages on the ray, and the object with its name and the book's page.
CHAIN_MOTION (appended by tools/render_look.py with --motion; the slide sets "secs": 16) plays it once and holds:
  1.4 s light comes down to the first graha; 2.7 s the slate comes out of it; 3.5 s it travels; 5.3 s it passes behind the
  second graha and comes out as a page, the writing appears; 7.3 s it travels; 9.1 s it passes behind the third and comes
  out as a dark screen that lights up; 11.0 s it travels; 12.4 s it lands, the base and shadow form, the name appears."""
import json, math
import render_thread as R

W, H = 920.0, 690.0
TW, TH = 136.0, 92.0
# each graha's strand of light takes the colour of its orb (Saturn pale gold, Mercury green, Rahu the blue of its rim)
STRAND = {'Sun': '#E8943C', 'Moon': '#A9B6C9', 'Mars': '#D9744C', 'Mercury': '#4FA57A', 'Jupiter': '#E3B93C', 'Venus': '#C9A2CC',
          'Saturn': '#C9A24E', 'Rahu': '#7F8FD0', 'Ketu': '#D98A55'}
ORB = {'Saturn': ('saturn', 66), 'Mercury': ('mercury', 58), 'Rahu': ('rahu', 60), 'Ketu': ('ketu', 60), 'Moon': ('moon', 60),
       'Mars': ('mars', 58), 'Jupiter': ('jupiter', 64), 'Venus': ('venus', 58), 'Sun': ('sun', 60)}
STORIES = {
    'software': dict(grahas=[('Saturn', 'profession'), ('Mercury', 'knowledge'), ('Rahu', 'illusion')], result='software'),
}


def _orb(graha, x, y):
    kind, r = ORB[graha]; q = {'kind': kind, 'r': r}
    if kind == 'sun': q['rings'] = False
    s = R.orb_size(q)
    return f'<g transform="translate({x - s / 2:.1f} {y - s / 2:.1f})">{R.orb(q)}</g>', r


def _words(rows, x0, colors=None, cls='tw1', sw=4.2, op=1.0):
    """rows of short strokes that read as written words; rows: [(y, indent, [word lengths])]"""
    o = []; i = 0
    for y, ind, ws in rows:
        x = x0 + ind
        for w in ws:
            col = colors[i % len(colors)] if colors else '#26324F'
            o.append(f'<line class="{cls}" data-i="{i}" x1="{x:.1f}" y1="{y:.1f}" x2="{x + w:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" opacity="{op}"/>')
            x += w + 9; i += 1
    return ''.join(o)


ROWS = [(-24, 0, [22, 34, 16]), (-8, 0, [30, 14, 26]), (8, 0, [16, 38]), (24, 0, [26, 18, 12])]
CODE = [(-24, 0, [22, 34]), (-8, 14, [30, 14, 22]), (8, 14, [16, 38]), (24, 0, [14])]
CODE_COL = ['#F0B865', '#8ED6B0', '#8FC1F0', '#F4EAD3', '#F0A6B8', '#8ED6B0', '#F0B865', '#8FC1F0']


def _tile(state, uid, k=1.0, cls=''):
    """the thing at one stage, centred on 0, 0: 0 a blank slate, 1 a written page, 2 a lit screen"""
    w, h = TW, TH; x, y = -w / 2, -h / 2; o = [f'<g class="{cls}" transform="scale({k})">']
    if state == 0:
        o.append(f'<defs><linearGradient id="t0{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6EEDB"/><stop offset=".5" stop-color="#E6D5A9"/><stop offset="1" stop-color="#C9AE72"/></linearGradient></defs>')
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="11" fill="url(#t0{uid})" stroke="#A38646" stroke-width="1.8"/>')
        o.append(f'<path d="M{x + 12},{y + 7} H{x + w - 34}" stroke="#FFFFFF" stroke-opacity=".75" stroke-width="3" stroke-linecap="round"/>')
        o.append(f'<path d="M{x + 7},{y + 14} V{y + h - 30}" stroke="#FFFFFF" stroke-opacity=".5" stroke-width="2.4" stroke-linecap="round"/>')
    elif state == 1:
        o.append(f'<defs><linearGradient id="t1{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#EFE9DA"/></linearGradient></defs>')
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="11" fill="url(#t1{uid})" stroke="#4E8A5E" stroke-width="2"/>')
        o.append(_words(ROWS, x + 20))
    else:
        o.append(f'<defs><linearGradient id="t2{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#27456E"/><stop offset="1" stop-color="#15233D"/></linearGradient></defs>')
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="11" fill="#141C33" stroke="#0C1226" stroke-width="1.6"/>')
        o.append(f'<rect x="{x + 7}" y="{y + 7}" width="{w - 14}" height="{h - 14}" rx="6" fill="url(#t2{uid})"/>')
        o.append(_words(CODE, x + 20, CODE_COL, 'tw2'))
        o.append(f'<rect class="tcur" x="{x + 20 + 14 + 9}" y="{24 - 7}" width="9" height="14" rx="2" fill="#F4EAD3"/>')
        o.append(f'<path d="M{x + 12},{y + 11} L{x + 46},{y + 11} L{x + 12},{y + 34} Z" fill="#FFFFFF" opacity=".07"/>')
    o.append('</g>')
    return ''.join(o)


def chain(P, size=880, story='software', credit=''):
    st = STORIES[story]; gs = st['grahas']; night = P['name'] == 'night'
    C = [(200.0, 92.0), (724.0, 280.0), (200.0, 468.0)]; LT = (492.0, 574.0); P0 = (-70.0, 92.0)
    pts = C + [LT]; o = []; defs = []
    defs.append('<filter id="cgl" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="5"/></filter>'
                '<filter id="cgs" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="9"/></filter>'
                '<filter id="csh" x="-60%" y="-300%" width="220%" height="700%"><feGaussianBlur stdDeviation="6"/></filter>')
    # ---- the ray: light comes down to the first graha; every graha adds its own strand
    def strand(a, b, col, off, seg, width=3.6):
        dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy); nx, ny = -dy / d, dx / d
        x1, y1, x2, y2 = a[0] + nx * off, a[1] + ny * off, b[0] + nx * off, b[1] + ny * off
        return (f'<g class="cs" data-seg="{seg}" data-len="{d:.1f}"><line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-opacity=".5" stroke-width="{width * 3.2:.1f}" stroke-linecap="round" filter="url(#cgl)" stroke-dasharray="{d:.1f}"/>'
                f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{width}" stroke-linecap="round" stroke-dasharray="{d:.1f}"/></g>')
    o.append(strand(P0, C[0], '#F1D58A', 0, 0, 5.4))   # the light that comes in: pale gold, like the beam of the gemstone post
    cols = [STRAND[g] for g, _ in gs]
    for i in range(3):
        n = i + 1
        for j in range(n):
            o.append(strand(pts[i], pts[i + 1], cols[j], (j - (n - 1) / 2) * 8.5, i + 1))
    # ---- two small prints of the earlier stages, left on the ray
    mids = [((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2) for i in range(2)]
    for i, (mx, my) in enumerate(mids):
        o.append(f'<g class="cp" data-i="{i}" transform="translate({mx:.1f} {my:.1f})"><ellipse cx="0" cy="{TH * .27 + 8:.1f}" rx="{TW * .3:.1f}" ry="5" fill="#1E2A44" opacity=".14" filter="url(#csh)"/>{_tile(i, f"p{i}", .5)}</g>')
    # ---- the thing itself: one size from start to end; its three states lie on top of one another
    tile = [f'<g class="ctile" transform="translate({LT[0]} {LT[1]})">']
    tile.append(f'<ellipse class="tsh" cx="0" cy="{TH / 2 + 30:.1f}" rx="{TW * .78:.1f}" ry="9" fill="#1E2A44" opacity=".2" filter="url(#csh)"/>')
    tile.append(f'<rect class="tgl" x="{-TW / 2 - 6}" y="{-TH / 2 - 6}" width="{TW + 12}" height="{TH + 12}" rx="16" fill="#8FA6F0" opacity=".55" filter="url(#cgs)"/>')
    bx = TW / 2
    tile.append(f'<g class="tbase"><defs><linearGradient id="tbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F1ECE1"/><stop offset="1" stop-color="#C9C1B0"/></linearGradient></defs>'
                f'<path d="M{-bx - 4},{TH / 2 + 3} H{bx + 4} L{bx + 30},{TH / 2 + 20} Q{bx + 32},{TH / 2 + 27} {bx + 24},{TH / 2 + 27} H{-bx - 24} Q{-bx - 32},{TH / 2 + 27} {-bx - 30},{TH / 2 + 20} Z" fill="url(#tbg)" stroke="#9C927E" stroke-width="1.6" stroke-linejoin="round"/>'
                f'<path d="M-22,{TH / 2 + 21} H22" stroke="#9C927E" stroke-width="2.4" stroke-linecap="round"/></g>')
    tile.append(f'<g class="ts0" opacity="0">{_tile(0, "a")}</g><g class="ts1" opacity="0">{_tile(1, "a")}</g><g class="ts2">{_tile(2, "a")}</g></g>')
    o.append(''.join(tile))
    # ---- the grahas, their light when they act, and one word each
    geo = {'C': C, 'LT': LT, 'A': [], 'B': [], 'r': []}
    for k, (g, word) in enumerate(gs):
        x, y = C[k]; orb, r = _orb(g, x, y); geo['r'].append(r)
        defs.append(f'<radialGradient id="cf{k}"><stop offset="0" stop-color="{cols[k]}" stop-opacity=".75"/><stop offset=".55" stop-color="{cols[k]}" stop-opacity=".3"/><stop offset="1" stop-color="{cols[k]}" stop-opacity="0"/></radialGradient>')
        o.append(f'<circle class="cg" data-k="{k}" cx="{x}" cy="{y}" r="{r * 2.5:.1f}" fill="url(#cf{k})" opacity="0"/>')
        o.append(orb)
        ny = y + r + (44 if g == 'Saturn' else 40)
        o.append(f'<g class="cc" data-k="{k}"><text x="{x}" y="{ny:.1f}" text-anchor="middle" font-family="Inter" font-weight="650" font-size="19" letter-spacing="4.5" fill="{P["terra"]}">{g.upper()}</text>'
                 f'<text x="{x}" y="{ny + 42:.1f}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="42" fill="{P["ink"]}">{word}</text></g>')
        a, b = pts[k], pts[k + 1]; d = math.hypot(b[0] - a[0], b[1] - a[1]); ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
        out = r + 108
        geo['A'].append([a[0] + ux * out, a[1] + uy * out])
        if k < 2:
            rn = ORB[gs[k + 1][0]][1]; geo['B'].append([b[0] - ux * (rn + 104), b[1] - uy * (rn + 104)])
    # ---- the object's name, beside it
    lx = LT[0] + TW / 2 + 52; res = st['result']; fs = min(64.0, (W - lx - 6) / max(1, len(res)) / .46)
    o.append(f'<g class="cr"><text x="{lx:.1f}" y="{LT[1] + 12:.1f}" font-family="Cormorant Garamond" font-weight="700" font-size="{fs:.1f}" fill="{P["ink"]}">{res}</text>'
             + (f'<text class="crc" x="{lx + 3:.1f}" y="{LT[1] + 48:.1f}" font-family="Inter" font-weight="650" font-size="17" letter-spacing="2.8" fill="{P["mute"]}">{credit.upper()}</text>' if credit else '') + '</g>')
    h = size * H / W
    return (f"<div class=\"chainw\" data-g='{json.dumps(geo)}' style=\"position:relative;flex:0 0 auto;width:{size:.1f}px;height:{h:.1f}px\">"
            f'<svg viewBox="0 0 {W} {H}" width="{size:.1f}" height="{h:.1f}" style="display:block;overflow:visible"><defs>{"".join(defs)}</defs>{"".join(o)}</svg></div>')


CHAIN_MOTION = r"""(function(){
const sm=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)};
const ws=[...document.querySelectorAll('.body .chainw')].map(W=>{const g=JSON.parse(W.dataset.g), q=s=>[...W.querySelectorAll(s)];
 return {g,tile:W.querySelector('.ctile'),st:[0,1,2].map(k=>W.querySelector('.ts'+k)),w1:q('.ts1 .tw1'),w2:q('.ts2 .tw2'),cur:W.querySelector('.ts2 .tcur'),gl:W.querySelector('.tgl'),
  base:W.querySelector('.tbase'),sh:W.querySelector('.tsh'),cs:q('.cs'),cg:q('.cg'),cc:q('.cc'),cp:q('.cp'),cr:W.querySelector('.cr'),crc:W.querySelector('.crc')};});
const set=(e,v)=>{if(e)e.setAttribute('opacity',Math.max(0,Math.min(1,v)).toFixed(3));};
function cw(W,t){
 const g=W.g, C=g.C, A=g.A, B=g.B, LT=g.LT, out=sm(.5,1.1,t), rs=t<1.2, keep=v=>rs?1-out:v;
 // where the thing is
 const K=[[2.7,C[0]],[3.5,A[0]],[5.3,B[0]],[5.8,C[1]],[6.3,A[1]],[7.3,A[1]],[9.1,B[1]],[9.6,C[2]],[10.1,A[2]],[11.0,A[2]],[12.4,LT]];
 let p=LT; if(!rs){p=K[0][1]; for(let k=0;k<K.length-1;k++){if(t>=K[k][0]){const u=sm(K[k][0],K[k+1][0],t);p=[K[k][1][0]+(K[k+1][1][0]-K[k][1][0])*u,K[k][1][1]+(K[k+1][1][1]-K[k][1][1])*u];}}}
 W.tile.setAttribute('transform',`translate(${p[0].toFixed(2)} ${p[1].toFixed(2)})`);
 // its three states
 set(W.st[0],rs?0:sm(2.7,3.2,t)-sm(5.6,6.1,t)); set(W.st[1],rs?0:sm(5.6,6.1,t)-sm(9.4,9.9,t)); set(W.st[2],rs?1-out:sm(9.4,9.9,t));
 W.w1.forEach(e=>{const i=+e.dataset.i;set(e,rs?1:sm(6.3+i*.08,6.5+i*.08,t));});
 W.w2.forEach(e=>{const i=+e.dataset.i;set(e,rs?1:.22+.78*sm(10.1+i*.09,10.4+i*.09,t));});
 if(W.cur)set(W.cur,rs?1:(t>11.0?(Math.floor((t-11.0)*2.2)%2?0.15:1):0));
 set(W.gl,rs?.55*(1-out):.55*sm(10.0,11.0,t));
 set(W.base,keep(sm(12.4,13.0,t))); set(W.sh,rs?.2*(1-out):.2*sm(12.5,13.3,t));
 // the ray follows the thing; every graha adds a strand
 const seg=(a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],d2=dx*dx+dy*dy;return Math.max(0,Math.min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/d2));};
 const prog=[rs?1:sm(1.4,2.4,t), rs?1:(t<2.7?0:t>=5.8?1:seg(C[0],C[1])), rs?1:(t<5.8?0:t>=9.6?1:seg(C[1],C[2])), rs?1:(t<9.6?0:t>=12.4?1:seg(C[2],LT))];
 W.cs.forEach(e=>{const s=+e.dataset.seg,L=+e.dataset.len,pp=prog[s];e.setAttribute('opacity',rs?(1-out).toFixed(3):(pp>0?1:0));
  [...e.children].forEach(l=>l.setAttribute('stroke-dashoffset',(L*(1-pp)).toFixed(2)));});
 // each graha lights up as it acts, and says its one word
 const F=[[2.2,3.6],[5.4,6.8],[9.2,10.6]], CAP=[[2.5,3.0],[5.8,6.3],[9.6,10.1]];
 W.cg.forEach((e,k)=>set(e,rs?0:Math.sin(Math.PI*sm(F[k][0],F[k][1],t))*.95));
 W.cc.forEach((e,k)=>set(e,keep(sm(CAP[k][0],CAP[k][1],t))));
 W.cp.forEach((e,i)=>set(e,keep(sm(i?8.3:4.5,i?8.8:5.0,t))));
 set(W.cr,keep(sm(13.1,13.7,t))); if(W.crc)set(W.crc,rs?1:sm(13.5,14.0,t));}
const prev=window.__fab; window.__fab=function(t){if(prev)prev(t); ws.forEach(W=>cw(W,t));};
window.__fab(0);})();"""
