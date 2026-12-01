"""The flow: a combination of grahas shown as a process, from subtle to gross (1 Dec 2026).

Sumant, Tue 1 Dec 2026 11:30 AM Toronto: "show in a nice visual way how significators of Saturn, maybe pick one, his
profession, but like Mercury, pick one, and Rahu, pick one, how they can come together and create a one specific profession
... how they blend and make one, it can be clearly shown." The first try (tools/look_blend.py: circles sliding together) he
turned down at 11:56 AM: "This is stupid animation ... It really doesn't show the process from subtle to gross. It just like
increases it. No, I don't like it." So nothing here grows or slides for show; every movement is a step of the process.

flow(P, size, cols, result, icon, credit)  top to bottom:
    the grahas (subtle), each with what it stands for as chips, the picked one last and coloured;
    a thread from each picked chip runs down, the threads twist into one;
    the result forms at the bottom as a solid card with a small line drawing of the thing itself (gross).
    A thin line on the left says subtle at the top and gross at the bottom, with a dot at the level reached.
    cols: [{'graha': 'Saturn', 'words': ['slowness', 'elder brother', 'work']}] (2 or 3; the LAST word is the picked one).
    icon: 'laptop', 'film', 'chip', 'ledger', 'broadcast'.
The still is the finished picture. FLOW_MOTION (appended by tools/render_look.py with --motion) plays it in 8 s and ends on
the still: 1.0 s each graha opens its meanings; 2.7 s one is picked in each, the others dim; 3.4 s the threads run down;
4.9 s they twist into one; 5.6 s the card draws and turns solid; 6.4 s the thing is drawn and named.
Nothing is scaled: chips appear, threads and outlines are drawn along their length, the card fills."""
import math
import look_zodiac as Z

CHIP_W, CHIP_H = 224.0, 52.0
ROWS_Y = (168.0, 230.0, 292.0)
KNOT = (480.0, 446.0)
BRAID_END = 522.0
CARD = (240.0, 526.0, 480.0, 152.0)   # x, y, w, h


def _icon(kind, P, x, y):
    """a small line drawing of the result, about 110 x 80, centred on x, y; every stroke has class fi so it is drawn in turn"""
    ink, acc = P['ink'], P['terra']
    S = lambda d, col=ink, w=2.9, fill='none': (f'<path class="fi" d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" '
                                                 f'stroke-linecap="round" stroke-linejoin="round"/>')
    o = []
    if kind == 'laptop':
        o.append(S(f'M{x - 40},{y - 36} h80 a6,6 0 0 1 6,6 v44 h-92 v-44 a6,6 0 0 1 6,-6 z'))
        o.append(S(f'M{x - 58},{y + 20} h116 l-9,14 h-98 z'))
        for k, (dx, w_) in enumerate(((-32, 24), (-24, 44), (-24, 30), (-32, 18))):
            o.append(S(f'M{x + dx},{y - 24 + k * 10} h{w_}', acc, 2.7))
    elif kind == 'film':
        o.append(S(f'M{x - 44},{y - 34} h88 a8,8 0 0 1 8,8 v52 a8,8 0 0 1 -8,8 h-88 a8,8 0 0 1 -8,-8 v-52 a8,8 0 0 1 8,-8 z'))
        for i in range(5):
            o.append(S(f'M{x - 40 + i * 18},{y - 27} h8', ink, 4.2)); o.append(S(f'M{x - 40 + i * 18},{y + 27} h8', ink, 4.2))
        o.append(S(f'M{x - 9},{y - 13} L{x + 13},{y} L{x - 9},{y + 13} z', acc, 2.9))
    elif kind == 'chip':
        o.append(S(f'M{x - 20},{y - 26} h40 a6,6 0 0 1 6,6 v40 a6,6 0 0 1 -6,6 h-40 a6,6 0 0 1 -6,-6 v-40 a6,6 0 0 1 6,-6 z'))
        for d in (-14, 0, 14):
            o.append(S(f'M{x - 26},{y + d} h-14')); o.append(S(f'M{x + 26},{y + d} h14'))
            o.append(S(f'M{x + d},{y - 26} v-12')); o.append(S(f'M{x + d},{y + 26} v12'))
        o.append(S(f'M{x + 3},{y - 15} l-9,16 h11 l-8,15', acc, 2.9))
    elif kind == 'ledger':
        o.append(S(f'M{x - 34},{y - 38} h68 a6,6 0 0 1 6,6 v64 a6,6 0 0 1 -6,6 h-68 a6,6 0 0 1 -6,-6 v-64 a6,6 0 0 1 6,-6 z'))
        o.append(S(f'M{x - 40},{y - 16} h80')); o.append(S(f'M{x},{y - 38} v76'))
        o.append(S(f'M{x - 26},{y - 27} h12 M{x - 20},{y - 33} v12', acc, 2.7)); o.append(S(f'M{x + 14},{y - 27} h12', acc, 2.7))
        for k in range(3):
            o.append(S(f'M{x - 30},{y - 4 + k * 13} h{(22, 16, 20)[k]}', acc, 2.6)); o.append(S(f'M{x + 10},{y - 4 + k * 13} h{(16, 22, 12)[k]}', acc, 2.6))
    elif kind == 'broadcast':
        o.append(S(f'M{x - 46},{y} m-7,0 a7,7 0 1 0 14,0 a7,7 0 1 0 -14,0', acc, 2.9))
        for r in (22, 40, 58):
            a = math.radians(38); dx, dy = r * math.cos(a), r * math.sin(a)
            o.append(S(f'M{x - 46 + dx:.1f},{y - dy:.1f} A{r},{r} 0 0 1 {x - 46 + dx:.1f},{y + dy:.1f}'))
        for dy in (-26, 0, 26):
            o.append(S(f'M{x + 40},{y + dy} m-5,0 a5,5 0 1 0 10,0 a5,5 0 1 0 -10,0', ink, 2.6))
    return ''.join(o)


def flow(P, size=900, cols=(), result='', icon='laptop', credit=''):
    pal = P['name']; night = pal == 'night'; n = len(cols)
    xs = {3: (210.0, 480.0, 750.0), 2: (300.0, 660.0)}[n]
    W, H = 920.0, 700.0; o = []; defs = []
    card_fill = '#FFFFFF' if not night else '#1E1712'
    # the axis on the left: subtle at the top, gross at the bottom
    o.append(f'<text x="46" y="30" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="27" fill="{P["terra"]}">subtle</text>')
    o.append(f'<line x1="46" y1="44" x2="46" y2="652" stroke="{P["ink2"]}" stroke-opacity=".38" stroke-width="1.6" stroke-dasharray="1.5 7" stroke-linecap="round"/>')
    o.append(f'<path d="M40,648 L46,660 L52,648" fill="none" stroke="{P["ink2"]}" stroke-opacity=".55" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(f'<text x="46" y="690" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="27" fill="{P["terra"]}">gross</text>')
    o.append(f'<circle class="fax" cx="46" cy="{CARD[1] + CARD[3] / 2:.1f}" r="6.5" fill="{P["terra"]}"/>')
    A = 13.0; per = BRAID_END - KNOT[1]
    for k, c in enumerate(cols):
        ab, day, ngt = Z.GRAHA[c['graha']]; col = ngt if night else day; x = xs[k]
        # the graha: a soft light, the subtle end
        defs.append(f'<radialGradient id="fhg{k}"><stop offset="0" stop-color="{col}" stop-opacity=".55"/><stop offset=".45" stop-color="{col}" stop-opacity=".22"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')
        o.append(f'<circle class="fh" cx="{x}" cy="58" r="74" fill="url(#fhg{k})" opacity=".8"/>')
        o.append(f'<circle cx="{x}" cy="58" r="31" fill="{col}"/>')
        o.append(f'<text x="{x}" y="{58 + 31 * .34:.1f}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="29" fill="{Z._ink_on(col)}">{ab}</text>')
        o.append(f'<text x="{x}" y="120" text-anchor="middle" font-family="Inter" font-weight="650" font-size="19" letter-spacing="4" fill="{P["terra"]}">{c["graha"].upper()}</text>')
        words = c['words']
        for r, w in enumerate(words):
            pick = r == len(words) - 1; y = ROWS_Y[r + (3 - len(words))]
            fs = min(26.0, (CHIP_W - 36) / max(1, len(w)) / .56)
            o.append(f'<g class="fc" data-col="{k}" data-row="{r}" data-pick="{1 if pick else 0}" opacity="{1 if pick else .5}">'
                     f'<rect x="{x - CHIP_W / 2}" y="{y - CHIP_H / 2}" width="{CHIP_W}" height="{CHIP_H}" rx="{CHIP_H / 2}" fill="{card_fill}" stroke="{P["line"]}" stroke-width="1.6"/>'
                     + (f'<rect class="fcp" x="{x - CHIP_W / 2}" y="{y - CHIP_H / 2}" width="{CHIP_W}" height="{CHIP_H}" rx="{CHIP_H / 2}" fill="{col}" fill-opacity="{.3 if night else .2}" stroke="{col}" stroke-width="2.4"/>' if pick else '')
                     + f'<text x="{x}" y="{y + fs * .35:.1f}" text-anchor="middle" font-family="Inter" font-weight="{650 if pick else 500}" font-size="{fs:.1f}" fill="{P["ink"]}">{w}</text></g>')
        # its thread: from the picked chip down to the knot, then one strand of the braid
        ph = 2 * math.pi * k / n; xe = KNOT[0] + A * math.sin(ph); y0 = ROWS_Y[2] + CHIP_H / 2 + 3
        gid = f'fg{k}'
        defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{KNOT[1]}"><stop offset="0" stop-color="{col}" stop-opacity=".5"/><stop offset="1" stop-color="{col}"/></linearGradient>')
        d = f'M{x:.1f},{y0:.1f} C{x:.1f},{y0 + 78:.1f} {xe + (x - xe) * .1:.1f},{KNOT[1] - 74:.1f} {xe:.1f},{KNOT[1]:.1f}'
        o.append(f'<path class="ft" data-col="{k}" d="{d}" fill="none" stroke="url(#{gid})" stroke-width="4.2" stroke-linecap="round"/>')
        o.append(f'<circle class="fbd" data-col="{k}" r="6.5" fill="{col}" opacity="0"/>')
        pts = []
        for i in range(0, 25):
            yy = KNOT[1] + per * i / 24; amp = A * (1 - .8 * (i / 24) ** 2)
            pts.append(f'{KNOT[0] + amp * math.sin(ph + 2 * math.pi * 1.25 * i / 24):.2f},{yy:.2f}')
        o.append(f'<path class="fb" data-col="{k}" d="M{" L".join(pts)}" fill="none" stroke="{col}" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round"/>')
    # the result: a solid card, the gross end
    cx, cy, cw, ch = CARD
    sh = '' if night else 'filter:drop-shadow(0 16px 26px rgba(30,42,68,.14))'
    o.append(f'<g class="fkf" style="{sh}"><rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="26" fill="{card_fill}"/></g>')
    o.append(f'<rect class="fk" x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="26" fill="none" stroke="{P["brass"]}" stroke-width="2.4"/>')
    o.append(_icon(icon, P, cx + 92, cy + ch / 2))
    tx = cx + 176; room = cw - 176 - 26
    fs = min(64.0, room / max(1, len(result)) / .47)
    o.append(f'<text class="fw" x="{tx}" y="{cy + ch / 2 + (8 if credit else fs * .3):.1f}" font-family="Cormorant Garamond" font-weight="700" font-size="{fs:.1f}" fill="{P["ink"]}">{result}</text>')
    if credit:
        o.append(f'<text class="fs" x="{tx + 2}" y="{cy + ch / 2 + 44:.1f}" font-family="Inter" font-weight="650" font-size="16.5" letter-spacing="2.6" fill="{P["mute"]}">{credit.upper()}</text>')
    h = size * H / W
    return (f'<div class="floww" style="position:relative;flex:0 0 auto;width:{size:.1f}px;height:{h:.1f}px">'
            f'<svg viewBox="0 0 {W} {H}" width="{size:.1f}" height="{h:.1f}" style="display:block;overflow:visible"><defs>{"".join(defs)}</defs>{"".join(o)}</svg></div>')


FLOW_MOTION = r"""(function(){
const sm=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)};
const fl=[...document.querySelectorAll('.body .floww')].map(W=>{const q=s=>[...W.querySelectorAll(s)];
 const o={chips:q('.fc'),th:q('.ft'),bd:q('.fbd'),br:q('.fb'),card:W.querySelector('.fk'),fill:q('.fkf'),ic:q('.fi'),word:W.querySelector('.fw'),src:W.querySelector('.fs'),halo:q('.fh'),ax:W.querySelector('.fax')};
 [...o.th,...o.br,...o.ic,o.card].forEach(e=>{if(!e)return;const L=e.getTotalLength();e.dataset.len=L;e.style.strokeDasharray=(L+1).toFixed(1);});
 o.wy=o.word?+o.word.getAttribute('y'):0; o.ay=o.ax?+o.ax.getAttribute('cy'):0; return o;});
const draw=(e,p)=>{e.style.strokeDashoffset=((+e.dataset.len+1)*(1-p)).toFixed(2);e.setAttribute('opacity',p>0?1:0);};
function fw(W,t){
 const out=sm(.4,.9,t), rs=t<.9;                       // rs: still showing (and fading) the finished picture
 const keep=v=>rs?1-out:v;
 W.chips.forEach(e=>{const c=+e.dataset.col,r=+e.dataset.row,pick=e.dataset.pick==='1';
  const ap=sm(1.0+r*.36+c*.14,1.45+r*.36+c*.14,t), dim=rs?1:sm(2.7,3.3,t);
  e.setAttribute('opacity',(keep(ap)*(pick?1:1-.5*dim)).toFixed(3));
  const f=e.querySelector('.fcp'); if(f)f.setAttribute('opacity',keep(sm(2.7+c*.18,3.25+c*.18,t)).toFixed(3));});
 W.halo.forEach((e,i)=>e.setAttribute('opacity',(.8+.2*Math.sin(Math.PI*sm(.95+i*.14,2.3+i*.14,t))-.35*(rs?out:1-sm(.95+i*.14,1.3+i*.14,t))).toFixed(3)));
 W.th.forEach((e,i)=>{const p=rs?1:sm(3.4+i*.14,4.9+i*.05,t);draw(e,p);e.setAttribute('opacity',rs?(1-out).toFixed(3):(p>0?1:0));
  const b=W.bd[i]; if(b){const on=!rs&&p>.02&&p<.985; if(on){const pt=e.getPointAtLength(+e.dataset.len*p);b.setAttribute('cx',pt.x.toFixed(2));b.setAttribute('cy',pt.y.toFixed(2));} b.setAttribute('opacity',on?1:0);}});
 W.br.forEach(e=>{const p=rs?1:sm(4.9,5.7,t);draw(e,p);e.setAttribute('opacity',rs?(1-out).toFixed(3):(p>0?1:0));});
 if(W.card){const p=rs?1:sm(5.6,6.3,t);draw(W.card,p);W.card.setAttribute('opacity',rs?(1-out).toFixed(3):(p>0?1:0));}
 W.fill.forEach(e=>e.setAttribute('opacity',keep(sm(6.1,6.6,t)).toFixed(3)));
 W.ic.forEach((e,i)=>{const p=rs?1:sm(6.4+i*.07,6.85+i*.07,t);draw(e,p);e.setAttribute('opacity',rs?(1-out).toFixed(3):(p>0?1:0));});
 if(W.word){const v=keep(sm(6.7,7.2,t));W.word.setAttribute('opacity',v.toFixed(3));W.word.setAttribute('y',(W.wy+(rs?0:7*(1-sm(6.7,7.2,t)))).toFixed(2));}
 if(W.src)W.src.setAttribute('opacity',keep(sm(7.1,7.5,t)).toFixed(3));
 if(W.ax){const K=[[.9,58],[1.0,58],[2.4,230],[3.3,292],[4.9,446],[5.7,526],[6.6,W.ay]];let y=W.ay;
  if(!rs){y=58;for(let k=0;k<K.length-1;k++){if(t>=K[k][0]){const u=sm(K[k][0],K[k+1][0],t);y=K[k][1]+(K[k+1][1]-K[k][1])*u;}}}
  W.ax.setAttribute('cy',y.toFixed(2));W.ax.setAttribute('opacity',rs?(1-out).toFixed(3):sm(.95,1.2,t).toFixed(3));}}
const prev=window.__fab; window.__fab=function(t){if(prev)prev(t); fl.forEach(W=>fw(W,t));};
window.__fab(0);})();"""
