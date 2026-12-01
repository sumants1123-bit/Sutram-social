"""TURNED DOWN, do not use: Sumant, Tue 1 Dec 2026 11:56 AM Toronto, on this clip: "This is stupid animation ... It really
doesn't show the process from subtle to gross. It just like increases it. No, I don't like it." Use tools/look_flow.py.

The blend: two or three grahas as circles that slide together, mix their colours, and make one result (1 Dec 2026).

Sumant, 1 Dec 2026, on the first Chart signs post: "when you combine 3 of them, show it in a nice animated visual way.
Like for example, if you're showing Saturn plus Mercury plus Rahu, show in a nice visual way how significators of Saturn,
maybe pick one, his profession, but like Mercury, pick one, and Rahu, pick one, how they can come together and create a one
specific profession ... how they blend and make one, it can be clearly shown."

blend(P, size, items, result)  items: [{'graha': 'Saturn', 'word': 'work'}, ...] (2 or 3); result: the book's word.
    The still is the finished blend: the circles overlap, each graha's name and word in its own part, the result in a
    small pill where they all meet. BLEND_MOTION (appended by tools/render_look.py with --motion) moves it in 8 s and
    comes back to the still: the circles draw apart and show each word alone (0.4 to 2.6 s), glide together and mix
    (2.6 to 4.8 s), the meeting point glows and the result appears (4.5 to 5.4 s), then it holds."""
import json
import look_zodiac as Z

GEOM = {3: dict(box=(-262, -228, 524, 506), R=150, d=93, Rs=108, df=136, dirs=[(-.866, -.5), (.866, -.5), (0, 1)]),
        2: dict(box=(-286, -172, 572, 344), R=142, d=86, Rs=110, df=124, dirs=[(-1, 0), (1, 0)])}


def blend(P, size=560, items=(), result='', name_size=17, word_size=38, result_size=40):
    n = len(items); g = GEOM[n]; R, d = g['R'], g['d']; lo = d + (.5 if n == 3 else .47) * R
    night = P['name'] == 'night'; mixm = 'screen' if night else 'multiply'; op = .30 if night else .34
    x0, y0, w, h = g['box']; o = []
    o.append(f'<defs><radialGradient id="bglow"><stop offset="0" stop-color="{P["brass"]}" stop-opacity=".9"/><stop offset="1" stop-color="{P["brass"]}" stop-opacity="0"/></radialGradient></defs>')
    o.append('<circle class="bgl" cx="0" cy="0" r="118" fill="url(#bglow)" opacity=".22"/>')
    circles, labels = [], []
    for k, it in enumerate(items):
        ab, day, ngt = Z.GRAHA[it['graha']]; col = ngt if night else day; dx, dy = g['dirs'][k]
        cx, cy = dx * d, dy * d
        circles.append(f'<circle class="bc" data-dx="{dx}" data-dy="{dy}" cx="{cx:.2f}" cy="{cy:.2f}" r="{R}" fill="{col}" fill-opacity="{op}" '
                       f'stroke="{col}" stroke-opacity=".6" stroke-width="1.6" style="mix-blend-mode:{mixm}"/>')
        lx, ly = dx * lo, dy * lo; ws = min(word_size, 330 / max(1, len(it['word'])))   # a long word is set a little smaller
        labels.append(f'<g class="bl" data-dx="{dx}" data-dy="{dy}" transform="translate({lx:.2f} {ly:.2f})">'
                      f'<text y="-14" text-anchor="middle" font-family="Inter" font-weight="650" font-size="{name_size}" letter-spacing="2.6" fill="{P["terra"]}">{it["graha"].upper()}</text>'
                      f'<text y="{ws * .78:.1f}" text-anchor="middle" font-family="Cormorant Garamond" font-weight="600" font-size="{ws:.1f}" fill="{P["ink"]}">{it["word"]}</text></g>')
    o.append('<g style="isolation:isolate">' + ''.join(circles) + '</g>')
    o += labels
    pw = len(result) * result_size * .5 + 44; ph = result_size * 1.42
    o.append(f'<g class="br" transform="translate(0 0)"><rect x="{-pw / 2:.1f}" y="{-ph / 2:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="{ph / 2:.1f}" '
             f'fill="{P["paper"]}" fill-opacity=".96" stroke="{P["brass"]}" stroke-width="1.8"/>'
             f'<text y="{result_size * .33:.1f}" text-anchor="middle" font-family="Cormorant Garamond" font-weight="700" font-size="{result_size}" fill="{P["ink"]}">{result}</text></g>')
    meta = json.dumps({'R': R, 'd': d, 'Rs': g['Rs'], 'df': g['df'], 'lo': lo})
    hpx = size * h / w
    return (f"<div class=\"blendw\" data-g='{meta}' style=\"position:relative;flex:0 0 auto;width:{size:.1f}px;height:{hpx:.1f}px\">"
            f'<svg viewBox="{x0} {y0} {w} {h}" width="{size:.1f}" height="{hpx:.1f}" style="display:block;overflow:visible">{"".join(o)}</svg></div>')


BLEND_MOTION = r"""(function(){
const sm=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)}, L=(a,b,p)=>a+(b-a)*p;
const bs=[...document.querySelectorAll('.body .blendw')].map(W=>({g:JSON.parse(W.dataset.g),c:[...W.querySelectorAll('.bc')],l:[...W.querySelectorAll('.bl')],r:W.querySelector('.br'),gl:W.querySelector('.bgl')}));
function bw(W,t){   // still: blended. 0.4-1.4 s apart, hold to 2.6 s, 2.6-4.8 s together, 4.5-5.4 s the result, then hold
 const g=W.g, p=1-sm(.4,1.4,t)+sm(2.6,4.8,t);
 W.c.forEach(c=>{const dx=+c.dataset.dx,dy=+c.dataset.dy,dd=L(g.df,g.d,p);c.setAttribute('cx',(dx*dd).toFixed(2));c.setAttribute('cy',(dy*dd).toFixed(2));c.setAttribute('r',L(g.Rs,g.R,p).toFixed(2));});
 W.l.forEach(l=>{const dx=+l.dataset.dx,dy=+l.dataset.dy,dd=L(g.df,g.lo,p);l.setAttribute('transform',`translate(${(dx*dd).toFixed(2)} ${(dy*dd).toFixed(2)})`);});
 const show=1-sm(.3,.8,t)+sm(4.5,5.4,t), sc=.72+.28*show;
 if(W.r){W.r.setAttribute('opacity',show.toFixed(3));W.r.setAttribute('transform',`scale(${sc.toFixed(4)})`);}
 if(W.gl){const v=.22*(1-sm(.3,.8,t))+(.45*Math.sin(Math.PI*sm(4.4,6.2,t))+.22*sm(4.4,6.2,t))*(t>4.4?1:0);W.gl.setAttribute('opacity',Math.max(0,v).toFixed(3));}}
const prev=window.__fab; window.__fab=function(t){if(prev)prev(t); bs.forEach(W=>bw(W,t));};
window.__fab(0);})();"""
