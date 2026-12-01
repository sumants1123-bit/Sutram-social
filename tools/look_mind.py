"""Drawings for the self-inquiry post on the mind (1 Dec 2026), still and moving.

Sumant, Tue 1 Dec 2026 5:53 PM Toronto: a post "in a inquiry discussion question way": how a song gets stuck in your mind
"with the music, with the tone, with the voice, with the rhythm"; the mind "could store the impression as it is and rewind it
and replay it. It's like a storage memory ... You can play a cassette player"; "the same mind gives us the thoughts. Did we ever
wonder where this thought comes from? And we think these are our thoughts." 6:00 PM, after seeing the stills: "Tell me if
there's any visual as well. The animated visual, that's my signature." and "as per Samkhya layers, there's a universal
intelligence, there is universal consciousness, and there's ego and I, ahamkara, which says I. And you are just a witness,
observer of all."

groove(P, size)  a sound wave flows in from the left and is cut into a groove, like a record: what is heard is kept. Moving:
    the song flows into the ring, a light cuts the groove as it goes in; then the light runs the groove back and the same wave
    comes back out, the same shape in the same place ("rewind it and replay it").
listen(P, size)  Part 2's cover: the record plays, the same song travels to a steady light (the seer) and turns gold there.
steps(P, size)   hear, keep, replay. Moving: one light carries the song: the sound rings out, the light crosses to the groove and
    winds it, crosses to the play sign, and the sound rings out again.
layers(P, size)  Samkhya's layers as a yantra round one light, in the colours of the Reel samkhya-map-of-reality
    (tools/reel/samkhya_map_of_reality.py): intelligence (mahat), the I (ahamkara), the mind (manas), the senses with four
    gates. Moving: the seer's light alone; the layers come out of it, subtlest first (Samkhya Karika 22); then a song comes in
    through a gate (the senses are the gates, 35) and passes inward, each layer doing its one job (hear 28, keep the mind,
    "mine" the I 24, know the intellect 23), presented to the seer (36), who only sees (19). The seer never moves.
Every movement is a step of the process (his rule of 1 Dec: nothing grows or slides for show). The still is the last frame.
MIND_MOTION (appended by tools/render_look.py with --motion; these slides set "secs": 16, two whole loops of the border)."""
import json, math

GOLD, GOLD_LT, BRASS = '#D9A441', '#F6E3B0', '#A9813A'


def _wave_pts(x0, x1, y, amp, n=420, cycles=11.0):
    pts = []
    for i in range(n + 1):
        u = i / n; x = x0 + (x1 - x0) * u
        env = (math.sin(math.pi * min(1, u * 1.15)) ** .8) * (.55 + .45 * math.sin(2 * math.pi * u * 2.3 + .6) ** 2)
        pts.append((x, y + amp * env * math.sin(2 * math.pi * cycles * u)))
    return pts


def _spiral_pts(cx, cy, r0, r1, turns, start=math.pi, n=900):
    pts = []
    for i in range(n + 1):
        u = i / n; r = r0 + (r1 - r0) * u; a = start + 2 * math.pi * turns * u
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def _d(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def _len(pts):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))


def _light_defs(P, k):
    """a small bead of light (gold), and a soft halo for it"""
    return (f'<radialGradient id="{k}c" cx=".4" cy=".38" r=".7"><stop offset="0" stop-color="#FFF8E4"/><stop offset=".55" stop-color="{GOLD_LT}"/><stop offset="1" stop-color="{GOLD}"/></radialGradient>'
            f'<radialGradient id="{k}h"><stop offset="0" stop-color="{GOLD_LT}" stop-opacity=".95"/><stop offset=".45" stop-color="{GOLD_LT}" stop-opacity=".42"/><stop offset="1" stop-color="{GOLD_LT}" stop-opacity="0"/></radialGradient>')


def _disc(P):
    return P['card'] if P['name'] == 'day' else 'rgba(255,240,214,.05)'


def groove(P, size=900):
    W, H = 900.0, 400.0; cx, cy, R = 690.0, 200.0, 168.0
    x0, gate, clip_l = 30.0, cx - R + 22, 20.0            # the wave sits from x0 to the gate, where it goes into the ring
    lw = gate - x0                                        # 514
    wave = _wave_pts(0, lw - 8, cy, 70) + [(lw, cy)]      # local x; placed at x0 in the still
    sp = _spiral_pts(cx, cy, R - 22, 16, 7.5)
    g = json.dumps({'x0': x0, 'lw': lw, 'gate': gate, 'clipL': clip_l, 'cy': cy})
    o = [f'<defs><radialGradient id="mgl"><stop offset="0" stop-color="{P["brass"]}" stop-opacity=".18"/><stop offset="1" stop-color="{P["brass"]}" stop-opacity="0"/></radialGradient>',
         _light_defs(P, 'mgb'),
         # the wave fades in from far away on the left, and fades out as it goes into the ring (no hard edge where it is cut)
         f'<linearGradient id="mgfade" gradientUnits="userSpaceOnUse" x1="{clip_l}" y1="0" x2="{gate + 2}" y2="0">'
         + ''.join(f'<stop offset="{(x - clip_l) / (gate + 2 - clip_l):.4f}" stop-color="#fff" stop-opacity="{op}"/>' for x, op in ((clip_l, 0), (clip_l + 44, 1), (cx - R - 4, 1), (gate + 2, 0)))
         + f'</linearGradient><mask id="mgclip" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect x="0" y="0" width="{W}" height="{H}" fill="url(#mgfade)"/></mask></defs>',
         f'<circle cx="{cx}" cy="{cy}" r="{R + 26}" fill="url(#mgl)"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{_disc(P)}" stroke="{P["brass"]}" stroke-width="2.2"/>',
         f'<g mask="url(#mgclip)"><path class="mgw" transform="translate({x0} 0)" d="{_d(wave)}" fill="none" stroke="{P["terra"]}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></g>',
         f'<path class="mgs" data-len="{_len(sp):.1f}" d="{_d(sp)}" fill="none" stroke="{P["terra"]}" stroke-opacity=".75" stroke-width="2.2" stroke-linecap="round"/>',
         f'<circle cx="{cx}" cy="{cy}" r="9" fill="{P["brass"]}"/>',
         f'<g class="mgl" opacity="0"><circle r="26" fill="url(#mgbh)"/><circle r="9" fill="url(#mgbc)" stroke="#B9822A" stroke-opacity=".7" stroke-width="1.4"/></g>']
    h = size * H / W
    return (f'<svg viewBox="0 0 {W} {H}" width="{size:.1f}" height="{h:.1f}" style="display:block;overflow:visible">'
            f'<g class="mindw" data-kind="groove" data-g=\'{g}\'>{"".join(o)}</g></svg>')


def steps(P, size=900, labels=('hear', 'keep', 'replay')):
    W, H = 900.0, 300.0; xs = (150.0, 450.0, 750.0); cy, R = 118.0, 92.0; ink = P['terra']; o = []
    sp = _spiral_pts(xs[1], cy, 64, 8, 5.2)
    g = json.dumps({'cy': cy, 'src': xs[0] - 34, 'k0': xs[1] - 64, 'a1': [xs[0] + R + 12, xs[1] - R - 14], 'a2': [xs[1] + R + 12, xs[2] - R - 14],
                    'play': xs[2] - 40})
    o.append(f'<defs>{_light_defs(P, "msb")}</defs>')
    for x in xs:
        o.append(f'<circle cx="{x}" cy="{cy}" r="{R}" fill="{_disc(P)}" stroke="{P["brass"]}" stroke-width="2"/>')
    # hear: a small source and three rings of sound going out from it
    x = xs[0]
    o.append(f'<circle cx="{x - 34}" cy="{cy}" r="9" fill="{ink}"/>')
    a = math.radians(42)
    for k, r in enumerate((24, 44, 64)):
        dx, dy = r * math.cos(a), r * math.sin(a); op = 1 - k * .22
        o.append(f'<path class="ha" data-k="{k}" data-o="{op:.2f}" opacity="{op:.2f}" d="M{x - 34 + dx:.1f},{cy - dy:.1f} A{r},{r} 0 0 1 {x - 34 + dx:.1f},{cy + dy:.1f}" fill="none" stroke="{ink}" stroke-width="3.2" stroke-linecap="round"/>')
    # keep: the groove
    o.append(f'<path class="ks" data-len="{_len(sp):.1f}" d="{_d(sp)}" fill="none" stroke="{ink}" stroke-opacity=".85" stroke-width="2.4" stroke-linecap="round"/>')
    o.append(f'<circle class="kd" cx="{xs[1]}" cy="{cy}" r="6" fill="{P["brass"]}"/>')
    # replay: a play sign, and the same rings of sound going out again
    x = xs[2]
    o.append(f'<path class="pp" d="M{x - 40},{cy - 32} L{x + 14},{cy} L{x - 40},{cy + 32} Z" fill="{ink}" stroke="{ink}" stroke-width="4" stroke-linejoin="round"/>')
    for k, r in enumerate((16, 30, 44)):
        dx, dy = r * math.cos(a), r * math.sin(a); op = 1 - k * .22
        o.append(f'<path class="ra" data-k="{k}" data-o="{op:.2f}" opacity="{op:.2f}" d="M{x + 18 + dx:.1f},{cy - dy:.1f} A{r},{r} 0 0 1 {x + 18 + dx:.1f},{cy + dy:.1f}" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>')
    # arrows: the line, and its head drawn apart so the line can be drawn as the light passes
    for i, (p, q) in enumerate(((xs[0], xs[1]), (xs[1], xs[2]))):
        x1, x2 = p + R + 12, q - R - 14
        o.append(f'<line class="al" data-i="{i}" x1="{x1}" y1="{cy}" x2="{x2 - 6}" y2="{cy}" stroke="{P["brass"]}" stroke-width="2.4"/>')
        o.append(f'<path class="ah" data-i="{i}" d="M{x2 - 10},{cy - 7} L{x2 + 2},{cy} L{x2 - 10},{cy + 7} Z" fill="{P["brass"]}"/>')
    for i, (x, t) in enumerate(zip(xs, labels)):
        o.append(f'<text class="sl" data-i="{i}" x="{x}" y="{cy + R + 58}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="44" fill="{P["ink"]}">{t}</text>')
    o.append(f'<g class="sb" opacity="0"><circle r="24" fill="url(#msbh)"/><circle r="8.5" fill="url(#msbc)" stroke="#B9822A" stroke-opacity=".7" stroke-width="1.4"/></g>')
    h = size * H / W
    return (f'<svg viewBox="0 0 {W} {H}" width="{size:.1f}" height="{h:.1f}" style="display:block;overflow:visible">'
            f'<g class="mindw" data-kind="steps" data-g=\'{g}\'>{"".join(o)}</g></svg>')


def listen(P, size=900):
    """Part 2's cover (Sumant, 6:51 PM: split the post in two). The record from Part 1 plays: a light runs the groove, the same
    song comes out of it and travels to a steady light, the seer, and turns gold where it reaches it. The light never changes."""
    W, H = 900.0, 400.0; cx, cy, R = 210.0, 200.0, 168.0
    gate = cx + R - 22                     # 356: the groove starts on the right, where the sound leaves the record
    lx, lr = 792.0, 34.0                   # the seer's light
    end = lx - lr - 8                      # 750: where the song reaches it
    lw = end - gate
    wave = _wave_pts(0, lw, cy, 70)        # local x; placed at the gate in the still
    sp = _spiral_pts(cx, cy, R - 22, 16, 7.5, start=0.0)
    g = json.dumps({'gate': gate, 'lw': lw, 'cy': cy})
    fade = lambda k, pts: (f'<linearGradient id="{k}g" gradientUnits="userSpaceOnUse" x1="{pts[0][0]}" y1="0" x2="{pts[-1][0]}" y2="0">'
                           + ''.join(f'<stop offset="{(x - pts[0][0]) / (pts[-1][0] - pts[0][0]):.4f}" stop-color="#fff" stop-opacity="{op}"/>' for x, op in pts)
                           + f'</linearGradient><mask id="{k}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="url(#{k}g)"/></mask>')
    o = [f'<defs><radialGradient id="mll"><stop offset="0" stop-color="{P["brass"]}" stop-opacity=".18"/><stop offset="1" stop-color="{P["brass"]}" stop-opacity="0"/></radialGradient>',
         _light_defs(P, 'mlt'),
         f'<radialGradient id="mlsh"><stop offset="0" stop-color="{GOLD_LT}" stop-opacity=".95"/><stop offset=".45" stop-color="{GOLD_LT}" stop-opacity=".42"/><stop offset="1" stop-color="{GOLD_LT}" stop-opacity="0"/></radialGradient>'
         f'<radialGradient id="mlsc" cx=".38" cy=".38" r=".75"><stop offset="0" stop-color="#FFF6DC"/><stop offset="1" stop-color="{GOLD}"/></radialGradient>',
         # the song comes out of the ring softly, is terracotta on its way, and gold where the light reaches it
         fade('mlm1', ((gate - 4, 0), (gate + 18, 1), (end - 130, 1), (end - 40, 0))),
         fade('mlm2', ((end - 150, 0), (end - 60, 1), (end + 30, 1))), '</defs>',
         f'<circle cx="{cx}" cy="{cy}" r="{R + 26}" fill="url(#mll)"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{_disc(P)}" stroke="{P["brass"]}" stroke-width="2.2"/>',
         f'<path class="lgs" data-len="{_len(sp):.1f}" d="{_d(sp)}" fill="none" stroke="{P["terra"]}" stroke-opacity=".75" stroke-width="2.2" stroke-linecap="round"/>',
         f'<circle cx="{cx}" cy="{cy}" r="9" fill="{P["brass"]}"/>',
         f'<circle cx="{lx}" cy="{cy}" r="{lr * 3.3:.1f}" fill="url(#mlsh)"/>',
         f'<g mask="url(#mlm1)"><path class="lgw" transform="translate({gate} 0)" d="{_d(wave)}" fill="none" stroke="{P["terra"]}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></g>',
         f'<g mask="url(#mlm2)"><path class="lgw" transform="translate({gate} 0)" d="{_d(wave)}" fill="none" stroke="{GOLD}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></g>',
         f'<circle cx="{lx}" cy="{cy}" r="{lr + 10}" fill="none" stroke="{GOLD}" stroke-opacity=".35" stroke-width="2"/>',
         f'<circle cx="{lx}" cy="{cy}" r="{lr}" fill="url(#mlsc)"/>',
         f'<g class="lgl" opacity="0"><circle r="26" fill="url(#mlth)"/><circle r="9" fill="url(#mltc)" stroke="#B9822A" stroke-opacity=".7" stroke-width="1.4"/></g>']
    h = size * H / W
    return (f'<svg viewBox="0 0 {W} {H}" width="{size:.1f}" height="{h:.1f}" style="display:block;overflow:visible">'
            f'<g class="mindw" data-kind="listen" data-g=\'{g}\'>{"".join(o)}</g></svg>')


# Samkhya's layers, innermost first; fills and walls as in the Reel samkhya-map-of-reality (its "Body and world" layer left out:
# here the world is outside the gates, where the song plays)
LAYERS = [('Intelligence', 'mahat', 'knows it', '#ECE6F6', '#7E72B8'),
          ('The I', 'ahamkara', 'calls it mine', '#FBE6D5', '#C2603E'),
          ('Mind', 'manas', 'keeps it, plays it again', '#E2EAF1', '#6F8FB0'),
          ('Senses', 'indriya', 'hear it', '#E3EADF', '#5E8A6A')]
CORE, STEP = 92.0, 76.0


def _rr(cx, cy, s):
    c = 16 + .1 * s; x0, x1, y0, y1 = cx - s, cx + s, cy - s, cy + s
    return (f'M{x0 + c:.1f},{y0:.1f}H{x1 - c:.1f}A{c:.1f},{c:.1f} 0 0 1 {x1:.1f},{y0 + c:.1f}V{y1 - c:.1f}A{c:.1f},{c:.1f} 0 0 1 {x1 - c:.1f},{y1:.1f}'
            f'H{x0 + c:.1f}A{c:.1f},{c:.1f} 0 0 1 {x0:.1f},{y1 - c:.1f}V{y0 + c:.1f}A{c:.1f},{c:.1f} 0 0 1 {x0 + c:.1f},{y0:.1f}Z')


def layers(P, size=900):
    W, H = 960.0, 880.0; cx, cy = 500.0, 440.0
    half = [CORE + STEP * (k + 1) for k in range(4)]              # 168, 244, 320, 396
    outer = half[-1]
    xs = {'src': 30.0, 'start': 68.0, 'sen': cx - (half[2] + half[3]) / 2, 'mind': cx - (half[1] + half[2]) / 2,
          'i': cx - (half[0] + half[1]) / 2, 'int': cx - (CORE + half[0]) / 2, 'seen': cx - CORE - 12}
    gv = _spiral_pts(xs['mind'], cy, 27, 4, 3.2)
    g = json.dumps({'cx': cx, 'cy': cy, 'core': CORE, 'step': STEP, 'x': xs})
    ink, mute, terra = P['ink'], P['mute'], P['terra']
    o = [f'<defs>{_light_defs(P, "mlb")}'
         f'<radialGradient id="mlh"><stop offset="0" stop-color="{GOLD_LT}" stop-opacity=".95"/><stop offset=".45" stop-color="{GOLD_LT}" stop-opacity=".42"/><stop offset="1" stop-color="{GOLD_LT}" stop-opacity="0"/></radialGradient>'
         f'<radialGradient id="mlc" cx=".38" cy=".38" r=".75"><stop offset="0" stop-color="#FFF6DC"/><stop offset="1" stop-color="{GOLD}"/></radialGradient></defs>']
    # the seer: one steady light; its glow reaches under the first layers
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{34 * 3.4:.1f}" fill="url(#mlh)"/>')
    for k, (name, skt, job, fill, wall) in enumerate(LAYERS):
        s_in, s_out = CORE + STEP * k, half[k]
        o.append(f'<path class="lb" data-k="{k}" d="{_rr(cx, cy, s_out)} {_rr(cx, cy, s_in)}" fill-rule="evenodd" fill="{fill}" fill-opacity=".86"/>')
        o.append(f'<path class="lw" data-k="{k}" d="{_rr(cx, cy, s_out)}" fill="none" stroke="{wall}" stroke-width="2.6"/>')
    for k, (name, skt, job, fill, wall) in enumerate(LAYERS):
        mid = (CORE + STEP * k + half[k]) / 2
        o.append(f'<text class="ln" data-k="{k}" x="{cx}" y="{cy - mid + 11:.1f}" text-anchor="middle">'
                 f'<tspan font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="33" fill="{ink}">{name}</tspan>'
                 f'<tspan dx="11" font-family="Inter" font-weight="400" font-size="22" fill="{mute}">{skt}</tspan></text>')
        o.append(f'<text class="lt" data-k="{k}" x="{cx}" y="{cy + mid + 10:.1f}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="29" fill="{terra}">{job}</text>')
    # four gates on the outer wall: the senses are the gates (Karika 35)
    gp = []
    for ang in (0, 90, 180, 270):
        gp.append(f'<g transform="rotate({ang} {cx} {cy})"><path d="M{cx - 40},{cy - outer} V{cy - outer - 22} M{cx + 40},{cy - outer} V{cy - outer - 22} M{cx - 56},{cy - outer - 22} H{cx + 56}" '
                  f'fill="none" stroke="{BRASS}" stroke-width="3" stroke-linecap="round"/></g>')
    o.append(f'<g class="gt">{"".join(gp)}</g>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="{GOLD}" stroke-opacity=".35" stroke-width="2"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="34" fill="url(#mlc)"/>')
    o.append(f'<text class="cn" x="{cx}" y="{cy - 56}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="29" fill="{ink}">the seer</text>')
    o.append(f'<text class="lt" data-k="4" x="{cx}" y="{cy + 72}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="27" fill="{terra}">sees it all</text>')
    # the song's way in, from outside the gate to the wall of the seer's square
    o.append(f'<line class="pth" x1="{xs["start"]}" y1="{cy}" x2="{xs["seen"]}" y2="{cy}" stroke="{terra}" stroke-opacity=".42" stroke-width="2.4" stroke-dasharray="1 9" stroke-linecap="round"/>')
    # the song playing out in the world
    a = math.radians(40); sa = [f'<circle class="sa" data-k="-1" data-o="1" cx="{xs["src"]}" cy="{cy}" r="7" fill="{terra}"/>']
    for k, r in enumerate((13, 23, 33)):
        dx, dy = r * math.cos(a), r * math.sin(a); op = 1 - k * .24
        sa.append(f'<path class="sa" data-k="{k}" data-o="{op:.2f}" opacity="{op:.2f}" d="M{xs["src"] + dx:.1f},{cy - dy:.1f} A{r},{r} 0 0 1 {xs["src"] + dx:.1f},{cy + dy:.1f}" fill="none" stroke="{terra}" stroke-width="2.6" stroke-linecap="round"/>')
    o.append(''.join(sa))
    # what each layer does to it: the groove the mind keeps, the I's "mine"
    o.append(f'<path class="gv" data-len="{_len(gv):.1f}" d="{_d(gv)}" fill="none" stroke="{terra}" stroke-opacity=".85" stroke-width="2.2" stroke-linecap="round"/>')
    o.append(f'<text class="mn" x="{xs["i"]}" y="{cy - 24}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="25" fill="{terra}">“mine”</text>')
    # the song itself, last seen at the seer's wall: lit by the seer
    o.append(f'<g class="sg" transform="translate({xs["seen"]} {cy})"><circle class="sgg" r="27" fill="url(#mlh)"/>'
             f'<circle class="sgc" r="10" fill="{terra}"/><circle class="sgb" r="10" fill="url(#mlbc)"/></g>')
    h = size * H / W
    return (f'<svg viewBox="0 0 {W} {H}" width="{size:.1f}" height="{h:.1f}" style="display:block;overflow:visible">'
            f'<g class="mindw" data-kind="layers" data-g=\'{g}\'>{"".join(o)}</g></svg>')


MIND_MOTION = r"""(function(){
const sm=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)};
const ln=(a,b,t)=>Math.min(1,Math.max(0,(t-a)/(b-a)));
const set=(e,v)=>{if(e)e.setAttribute('opacity',Math.max(0,Math.min(1,v)).toFixed(3));};
const at=(e,x,y)=>{if(e)e.setAttribute('transform',`translate(${x.toFixed(2)} ${y.toFixed(2)})`);};
const bump=(a,d,t)=>t>a&&t<a+d?Math.sin(Math.PI*(t-a)/d):0;
const dash=(e,s,L)=>{e.setAttribute('stroke-dasharray',s>=L-.01?'none':`${Math.max(0,s).toFixed(1)} ${(L+20).toFixed(1)}`);e.style.visibility=s<=.5?'hidden':'visible';};
const ws=[...document.querySelectorAll('.body .mindw')].map(el=>({el,k:el.dataset.kind,g:JSON.parse(el.dataset.g),q:s=>el.querySelector(s),qa:s=>[...el.querySelectorAll(s)]}));
// rings of sound going out from a source: each ring flashes as the sound passes it, twice, then stays
const rings=(es,t0,t)=>es.forEach(e=>{const k=+e.dataset.k,o=+e.dataset.o;if(k<0){set(e,sm(t0-.3,t0,t));return;}
 set(e,o*Math.max(bump(t0+k*.22,.7,t),bump(t0+.95+k*.22,.7,t),sm(t0+1.9+k*.12,t0+2.2+k*.12,t)));});

function groove(w,t){
 const g=w.g,wave=w.q('.mgw'),sp=w.q('.mgs'),bead=w.q('.mgl'),Ls=+sp.dataset.len,out=sm(.4,.9,t);
 const put=dx=>wave.setAttribute('transform',`translate(${dx.toFixed(2)} 0)`);
 if(t<.95){put(g.x0);set(wave,1-out);set(sp,1-out);dash(sp,Ls,Ls);set(bead,0);return;}
 set(wave,1);set(sp,1);
 const T0=1.0,T1=7.0,R0=8.2,R1=13.4,dxs=g.clipL-g.lw;
 if(t<R0){
  // the song flows in at an even speed; what passes the gate is cut into the groove, outside in
  const dx=dxs+(g.gate-dxs)*ln(T0,T1,t),p=Math.max(0,Math.min(1,(dx+g.lw-g.gate)/g.lw));put(dx);dash(sp,p*Ls,Ls);
  if(p<=0){const x=dx+g.lw;at(bead,x,g.cy);set(bead,x>g.clipL+4?sm(T0,T0+.4,t):0);}
  else{const q=sp.getPointAtLength(p*Ls);at(bead,q.x,q.y);set(bead,1-sm(T1,T1+.5,t));}
 }else{
  // rewind and replay: the light runs the groove back, and the same wave comes back out the way it went in
  const u=ln(R0,R1,t),dx=g.gate-(g.gate-g.x0)*u,p=1-u;put(dx);dash(sp,Ls,Ls);
  const q=sp.getPointAtLength(p*Ls);at(bead,q.x,q.y);set(bead,sm(R0,R0+.4,t)*(1-sm(R1,R1+.6,t)));
 }}

function steps(w,t){
 const g=w.g,out=sm(.4,.9,t),ha=w.qa('.ha'),ra=w.qa('.ra'),al=w.qa('.al'),ah=w.qa('.ah'),ks=w.q('.ks'),kd=w.q('.kd'),pp=w.q('.pp'),sl=w.qa('.sl'),sb=w.q('.sb'),Ls=+ks.dataset.len;
 if(t<.95){[...ha,...ra].forEach(e=>set(e,(+e.dataset.o)*(1-out)));al.forEach(e=>{e.setAttribute('stroke-dasharray','none');set(e,1-out);});ah.forEach(e=>set(e,1-out));
  dash(ks,Ls,Ls);set(ks,1-out);set(kd,1-out);set(pp,1-.75*out);sl.forEach(e=>set(e,1-.62*out));set(sb,0);return;}
 const H0=1.1,A0=3.3,A1=4.6,K1=7.4,B0=8.2,B1=9.8,P0=10.0;
 // 1 hear: the sound rings out from its source
 rings(ha,H0,t);
 // the light carries it across to the groove
 let x=g.src,y=g.cy;
 if(t>=A0&&t<A1){x=g.src+(g.k0-g.src)*sm(A0,A1,t);}
 // 2 keep: it winds the groove, outside in
 const s=Ls*ln(A1,K1,t);dash(ks,s,Ls);set(ks,t>=A1?1:0);set(kd,sm(K1-.2,K1+.2,t));
 if(t>=A1&&t<B0){const q=ks.getPointAtLength(s);x=q.x;y=q.y;}
 // it crosses to the play sign
 if(t>=B0){const e=ks.getPointAtLength(Ls),u=sm(B0,B1,t);x=e.x+(g.play-e.x)*u;y=e.y+(g.cy-e.y)*u;}
 at(sb,x,y);set(sb,t<A0?0:sm(A0-.15,A0+.15,t)*(1-sm(B1,B1+.3,t)));
 al.forEach(e=>{const i=+e.dataset.i,a=i?g.a2:g.a1,L=a[1]-6-a[0],r=Math.max(0,Math.min(L,x-a[0]));
  const done=i?t>=B1:t>=A1;e.setAttribute('stroke-dasharray',done?'none':`${r.toFixed(1)} ${L+20}`);set(e,done||r>0?1:0);});
 ah.forEach(e=>{const i=+e.dataset.i;set(e,i?sm(B1-.5,B1-.3,t):sm(A1-.45,A1-.25,t));});
 // 3 replay: the play sign lights and the sound rings out again
 set(pp,.25+.75*sm(B1-.1,B1+.3,t));rings(ra,P0,t);
 sl.forEach(e=>{const i=+e.dataset.i,on=[H0-.1,A1,B1-.1][i];set(e,.38+.62*sm(on,on+.4,t));});}

function listen(w,t){
 const g=w.g,waves=w.qa('.lgw'),sp=w.q('.lgs'),bead=w.q('.lgl'),Ls=+sp.dataset.len,out=sm(.4,.9,t);
 const put=dx=>waves.forEach(e=>e.setAttribute('transform',`translate(${dx.toFixed(2)} 0)`));
 if(t<.95){put(g.gate);waves.forEach(e=>set(e,1-out));set(bead,0);return;}
 waves.forEach(e=>set(e,1));
 // the record plays: a light runs the groove from the outside in, and the song comes out at an even speed toward the light
 const P0=2.0,P1=10.0,u=ln(P0,P1,t);put(g.gate-g.lw*(1-u));
 const q=sp.getPointAtLength(u*Ls);at(bead,q.x,q.y);set(bead,sm(P0-.3,P0,t)*(1-sm(P1,P1+.5,t)));}

function layers(w,t){
 const g=w.g,cx=g.cx,cy=g.cy,X=g.x,out=sm(.4,.9,t);
 const lb=w.qa('.lb'),lw=w.qa('.lw'),lnm=w.qa('.ln'),lt=w.qa('.lt'),gt=w.q('.gt'),pth=w.q('.pth'),sa=w.qa('.sa'),sg=w.q('.sg'),sgg=w.q('.sgg'),sgb=w.q('.sgb'),sgc=w.q('.sgc'),gv=w.q('.gv'),mn=w.q('.mn'),Lg=+gv.dataset.len;
 const rr=s=>{const c=16+.1*s,x0=cx-s,x1=cx+s,y0=cy-s,y1=cy+s;return `M${x0+c},${y0}H${x1-c}A${c},${c} 0 0 1 ${x1},${y0+c}V${y1-c}A${c},${c} 0 0 1 ${x1-c},${y1}H${x0+c}A${c},${c} 0 0 1 ${x0},${y1-c}V${y0+c}A${c},${c} 0 0 1 ${x0+c},${y0}Z`;};
 const full=k=>g.core+g.step*(k+1);
 if(t<.95){lb.forEach((e,k)=>e.setAttribute('d',rr(full(k))+' '+rr(full(k)-g.step)));lw.forEach((e,k)=>e.setAttribute('d',rr(full(k))));
  [...lb,...lw,...lnm,...lt,gt,gv,mn,sg].forEach(e=>set(e,1-out));sa.forEach(e=>set(e,(+e.dataset.o)*(1-out)));set(pth,1-out);dash(gv,Lg,Lg);
  at(sg,X.seen,cy);set(sgg,1);set(sgb,1);return;}
 // the seer alone; then the layers come out of it, subtlest first, each out of the wall of the one inside it
 const U0=2.0,US=1.0;
 lb.forEach((e,k)=>{const t0=U0+k*US,u=sm(t0,t0+.9,t),si=g.core+g.step*k,so=si+2+(g.step-2)*u;
  e.setAttribute('d',rr(so)+' '+rr(si));lw[k].setAttribute('d',rr(so));set(e,sm(t0,t0+.2,t));set(lw[k],sm(t0,t0+.2,t));set(lnm[k],sm(t0+.6,t0+1.0,t));});
 set(gt,sm(U0+3*US+.7,U0+3*US+1.1,t));set(pth,sm(6.0,6.4,t));
 // a song plays outside the gates
 rings(sa,6.7,t);
 // it comes in: each layer does its one thing as it passes; the seer only sees
 const K=[[7.5,X.start],[8.3,X.sen],[8.7,X.mind-27]],J=[[10.0,X.mind],[10.6,X.i],[11.4,X.i],[12.0,X.int],[12.8,X.int],[13.4,X.seen]];
 let x=X.start,y=cy;
 const walk=(L,t)=>{let v=L[0][1];for(let k=0;k<L.length-1;k++)if(t>=L[k][0])v=L[k][1]+(L[k+1][1]-L[k][1])*sm(L[k][0],L[k+1][0],t);return v;};
 if(t<8.7)x=walk(K,t);
 else if(t<10.0){const q=gv.getPointAtLength(Lg*ln(8.7,9.9,t));x=q.x;y=q.y;}
 else{const e=gv.getPointAtLength(Lg),u=sm(10.0,10.6,t);x=walk(J,t);y=e.y+(cy-e.y)*u;}
 dash(gv,Lg*ln(8.7,9.9,t),Lg);set(gv,t>=8.7?1:0);
 at(sg,x,y);set(sg,sm(7.4,7.7,t));set(sgc,1);
 set(lt[3],sm(8.0,8.4,t));set(lt[2],sm(9.5,9.9,t));
 set(mn,sm(10.7,11.1,t));set(lt[1],sm(10.9,11.3,t));
 set(sgb,sm(12.1,12.5,t));set(lt[0],sm(12.3,12.7,t));
 set(sgg,sm(13.4,14.0,t));set(lt[4],sm(13.8,14.2,t));}

const prev=window.__fab;window.__fab=function(t){if(prev)prev(t);ws.forEach(w=>{if(w.k==='groove')groove(w,t);if(w.k==='steps')steps(w,t);if(w.k==='layers')layers(w,t);if(w.k==='listen')listen(w,t);});};
window.__fab(0);})();"""
