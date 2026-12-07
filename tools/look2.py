"""Three new looks for Muse's posts (7 Dec 2026), to choose from.

Sumant, after the cream examples of 7 Dec (the Sun, Jupiter backward): change the look, with "More drawings per slide",
"Different logo or border" and "Different colours or fonts". These three keep his taste (ivory and warm grounds, an
Indian touch, a serif title with a clean sans body, generous space) and differ in everything he asked to change:

  A  Sandalwood   manuscript paper, maroon ink, saffron and gold; Rozha One and Mukta; a double rule with lotus corners;
                  a lamp in a lotus ring as the mark
  B  Pastel       ivory with soft pastel cards; navy and terracotta; Fraunces and DM Sans; kolam corners; the kolam mark
  C  Ink and gold warm white, ink navy and gold; Playfair Display and Manrope; a toran garland along the top; a sun and
                  moon mark

Fonts come from tools/node_modules (npm install @fontsource/rozha-one @fontsource/mukta @fontsource/fraunces
@fontsource/dm-sans @fontsource/playfair-display @fontsource/manrope)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import look as L
import muse_art as A

NM = os.path.join(HERE, 'node_modules', '@fontsource')


def face(fam, pkg, w, style='normal'):
    return f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{style};src:url('file://{NM}/{pkg}/files/{pkg}-latin-{w}-{style}.woff2')}}"


GRAHAS_WARM = {'Moon': ('#FFFFFF', '#D9D2C4'), 'Mars': ('#EE8466', '#A8341F'), 'Mercury': ('#A6D08F', '#4E8A4A'), 'Jupiter': ('#FFDB8A', '#D49A2A'),
               'Venus': ('#FFF8F0', '#E6D2C2'), 'Saturn': ('#93A3C2', '#3E4D6E'), 'Rahu': ('#77717E', '#2E2B33'), 'Ketu': ('#D2A47C', '#7A5038')}
GRAHAS_SOFT = {'Moon': ('#FFFFFF', '#E3E1EA'), 'Mars': ('#F4A08A', '#DD6E55'), 'Mercury': ('#BFE0B0', '#86BF7A'), 'Jupiter': ('#FFE3A3', '#F2BE5C'),
               'Venus': ('#FFFFFF', '#F1DDE3'), 'Saturn': ('#B9C7E2', '#7F92BC'), 'Rahu': ('#A7A3B2', '#6E6A7C'), 'Ketu': ('#EBC6A6', '#C99272')}

DIRS = {
 'A': dict(key='A', name='Sandalwood',
           fonts=face('Rozha One', 'rozha-one', 400) + ''.join(face('Mukta', 'mukta', w) for w in (400, 500, 600, 700)),
           title="'Rozha One',Georgia,serif", tw=400, body="Mukta,system-ui,sans-serif", sub_italic=False,
           bg='radial-gradient(120% 90% at 50% 28%,#FCF5E8 0%,#F4E7CF 55%,#EAD6B4 100%)', grain=.09,
           ink='#3B2118', ink2='#5C3B2C', mute='#8A6A55', lab='#B8561C', sub='#A8461C', line='#D9BF98', gold='#B68A3A', maroon='#7A2E1F',
           pill='#3B2118', card=None,
           S=dict(lineart=True, line='#4A2A1E', sw=3.2, sun0='#FFEAB8', sun1='#F2A646', sun2='#C8641E', ray='#EDBD62', ray2='#C8641E', sunring='#8A3B1C',
                  gold='#E0AC48', gold2='#B8862F', jewel='#A8402B', hot='#B8402B', figure='#5A2D1E', figure2='#8E5D40', tint1='#F2D9AE', tint2='#ECD3AA',
                  tint3='#E6CBA2', hill1='#E6C9A0', hill2='#DDBE92', ground='#EAD3AE', clay='#B5562F', clay2='#7A3A22', flame0='#FFE7A8', flame1='#F0902D',
                  paper='#FBF1DF', chartline='#6E4029', ringcol='#9C8A6A', grahas=GRAHAS_WARM)),
 'B': dict(key='B', name='Pastel',
           fonts=''.join(face('Fraunces', 'fraunces', w) for w in (500, 600, 700)) + face('Fraunces', 'fraunces', 500, 'italic') + ''.join(face('DM Sans', 'dm-sans', w) for w in (400, 500, 600, 700)),
           title="Fraunces,Georgia,serif", tw=600, body="'DM Sans',system-ui,sans-serif", sub_italic=True,
           bg='radial-gradient(90% 60% at 50% 20%,#FFFDF9 0%,#FBF6EE 60%,#F6EFE3 100%)', grain=0,
           ink='#1F2A44', ink2='#4F5975', mute='#8C93A6', lab='#C26A45', sub='#C26A45', line='#E6DCCB', gold='#C26A45', maroon='#1F2A44',
           pill='#1F2A44', card='#F9E5D3',
           S=dict(lineart=False, line='#2B3550', sw=3, sun0='#FFEFD8', sun1='#F7B88E', sun2='#EC8F5E', ray='#F8C9A4', ray2='#F2A57A', sunring='#FFFFFF',
                  gold='#F2C86B', gold2='#E4B04E', jewel='#E78B6A', hot='#E36F55', figure='#2B3550', figure2='#6A7898', tint1='#FCEFE3', tint2='#E2ECDB',
                  tint3='#E2EAF4', hill1='#F1D9C3', hill2='#DCE7D3', ground='#F4E8D8', clay='#D98D6A', clay2='#B5694A', flame0='#FFF2C4', flame1='#F6A85E',
                  paper='#FFFDF8', chartline='#2B3550', ringcol='#9FB0CF', grahas=GRAHAS_SOFT)),
 'C': dict(key='C', name='Ink and gold',
           fonts=''.join(face('Playfair Display', 'playfair-display', w) for w in (500, 600, 700)) + face('Playfair Display', 'playfair-display', 500, 'italic') + ''.join(face('Manrope', 'manrope', w) for w in (400, 500, 600, 700)),
           title="'Playfair Display',Georgia,serif", tw=600, body="Manrope,system-ui,sans-serif", sub_italic=True,
           bg='linear-gradient(180deg,#FFFDF8 0%,#FBF7EF 60%,#F4EDE1 100%)', grain=0,
           ink='#141A2E', ink2='#3D4560', mute='#8B8FA0', lab='#2B3A6B', sub='#9A7428', line='#E5DCC8', gold='#B88A30', maroon='#141A2E',
           pill='#141A2E', card=None,
           S=dict(lineart=True, line='#1B2138', sw=2.2, sun0='#FFF3CC', sun1='#E9C66A', sun2='#B88A30', ray='#F1D892', ray2='#B88A30', sunring='#8A6420',
                  gold='#E2BF62', gold2='#B88A30', jewel='#2B3A6B', hot='#9E2F2A', figure='#1B2138', figure2='#4A5370', tint1='#F5EEDC', tint2='#ECEFF4',
                  tint3='#F4EEDF', hill1='#EFE6D2', hill2='#E6E9EF', ground='#F4EEE2', clay='#C9A35A', clay2='#8A6A2E', flame0='#FFF4CC', flame1='#E8A33A',
                  paper='#FFFDF8', chartline='#1B2138', ringcol='#B88A30', grahas=GRAHAS_WARM)),
}


# ------------------------------------------------------------------ borders
def lotus(x, y, s, col, rot=0, op=1.0):
    """a small lotus of five petals, its base on (x, y)"""
    o = []
    for a, k in ((0, 1.0), (-34, .82), (34, .82), (-64, .6), (64, .6)):
        r = 34 * s * k; w = 11 * s * k
        o.append(f'<path d="M0,0 C{w:.1f},{-r * .35:.1f} {w * .8:.1f},{-r * .8:.1f} 0,{-r:.1f} C{-w * .8:.1f},{-r * .8:.1f} {-w:.1f},{-r * .35:.1f} 0,0 Z" transform="rotate({a})" fill="none" stroke="{col}" stroke-width="1.6"/>')
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot})" opacity="{op}">{"".join(o)}<circle cx="0" cy="3" r="3" fill="{col}"/></g>'


def border(D):
    if D['key'] == 'A':   # a double rule like a manuscript page, a lotus in each corner, three dots at the top
        g, m = D['gold'], D['maroon']; o = []
        o.append(f'<rect x="30" y="30" width="1020" height="1290" rx="6" fill="none" stroke="{g}" stroke-width="2.6" opacity=".9"/>')
        o.append(f'<rect x="44" y="44" width="992" height="1262" rx="4" fill="none" stroke="{m}" stroke-width="1.2" opacity=".55"/>')
        for x, y, r in ((44, 44, 135), (1036, 44, 225), (1036, 1306, 315), (44, 1306, 45)):
            o.append(f'<circle cx="{x}" cy="{y}" r="22" fill="#F7EBD5" stroke="{g}" stroke-width="2"/>')
            o.append(lotus(x, y, .62, m, r + 180, .85))
        for dx in (-22, 0, 22):
            o.append(f'<circle cx="{540 + dx}" cy="30" r="{5 if dx == 0 else 3.5}" fill="{g if dx else m}"/>')
        return ''.join(o)
    if D['key'] == 'B':   # a soft rounded frame, like the cards, with a small kolam knot (four dots, one thread) at the top
        c = D['lab']; o = [f'<rect x="34" y="34" width="1012" height="1282" rx="48" fill="none" stroke="#E8D3BF" stroke-width="2.2"/>']
        cx, cy, d = 540, 34, 13
        o.append(f'<rect x="{cx - 46}" y="{cy - 4}" width="92" height="8" fill="#FBF6EE"/>')
        for dx, dy in ((0, -d), (d, 0), (0, d), (-d, 0)):
            o.append(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="3.4" fill="{c}"/>')
        lobe = lambda a: f'<path d="M0,-4 C10,-14 22,-14 22,0 C22,14 10,14 0,4" fill="none" stroke="{c}" stroke-width="2" transform="translate({cx} {cy}) rotate({a})"/>'
        o += [lobe(a) for a in (0, 90, 180, 270)]
        return ''.join(o)
    # C: a toran along the top, a garland of scallops with a leaf hanging from each, and one fine rule at the foot
    g = D['gold']; o = [f'<line x1="0" y1="22" x2="1080" y2="22" stroke="{g}" stroke-width="2"/>']
    n = 12; w = 1080 / n
    for k in range(n):
        x0 = k * w; o.append(f'<path d="M{x0:.1f},22 Q{x0 + w / 2:.1f},68 {x0 + w:.1f},22" fill="none" stroke="{g}" stroke-width="1.8"/>')
        cx = x0 + w / 2; o.append(f'<path d="M{cx:.1f},45 C{cx + 9:.1f},58 {cx + 7:.1f},74 {cx:.1f},86 C{cx - 7:.1f},74 {cx - 9:.1f},58 {cx:.1f},45 Z" fill="{g}" opacity=".85"/>')
        o.append(f'<circle cx="{x0:.1f}" cy="24" r="3.2" fill="{g}"/>')
    o.append(f'<line x1="300" y1="1318" x2="780" y2="1318" stroke="{g}" stroke-width="1.4" opacity=".7"/>')
    return ''.join(o)


# ------------------------------------------------------------------ marks
def mark(D, size=72):
    if D['key'] == 'A':   # a lamp in a lotus ring
        S = D['S']; g = D['gold']
        ring = ''.join(f'<path d="M0,-34 C5,-40 5,-46 0,-52 C-5,-46 -5,-40 0,-34 Z" transform="rotate({k * 30})" fill="{g}" opacity=".9"/>' for k in range(12))
        inner = A.diya(-6, 10, 44, dict(S, lineart=False))
        return f'<svg viewBox="-60 -60 120 120" width="{size}" height="{size}" style="overflow:visible"><circle r="31" fill="none" stroke="{g}" stroke-width="2.2"/>{ring}{inner}</svg>'
    if D['key'] == 'B':
        P = dict(dot=D['ink'], orn=D['lab'], flame='#E9894F')
        return L.mark_kolam(size, P, sw=8)
    g = D['gold']   # C: the Sun's ring with twelve rays and the Moon inside it
    rays = ''.join(f'<line x1="0" y1="-38" x2="0" y2="-50" transform="rotate({k * 30})" stroke="{g}" stroke-width="3" stroke-linecap="round"/>' for k in range(12))
    return (f'<svg viewBox="-60 -60 120 120" width="{size}" height="{size}" style="overflow:visible"><circle r="31" fill="none" stroke="{g}" stroke-width="3"/>{rays}'
            f'<path d="M6,-20 A21,21 0 1 0 6,20 A16,16 0 1 1 6,-20 Z" fill="{D["ink"]}"/></svg>')


def footer(D):
    return (f'<div class="foot"><div style="display:flex;align-items:center;gap:18px">{mark(D, 78)}<div style="text-align:left">'
            f'<div class="fs">Sutram</div><div class="fu">ASKSUTRAM.COM</div></div></div></div>')


def css(D):
    it = 'italic' if D['sub_italic'] else 'normal'
    grain = (f".slide:after{{content:'';position:absolute;inset:0;opacity:{D['grain']};mix-blend-mode:multiply;pointer-events:none;"
             f"background-image:url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .45  0 0 0 0 .32  0 0 0 0 .2  0 0 0 .9 0'/></filter><rect width='240' height='240' filter='url(%23n)'/></svg>\")}}") if D['grain'] else ''
    return f"""{D['fonts']}
*{{box-sizing:border-box}} body{{margin:0}}
.slide{{position:relative;width:1080px;height:1350px;overflow:hidden;color:{D['ink']};background:{D['bg']}}}
{grain}
.kick{{position:absolute;top:{98 if D['key'] == 'C' else 76}px;left:0;right:0;text-align:center;font:600 21px/1 {D['body']};letter-spacing:.34em;text-transform:uppercase;color:{D['lab']}}}
.body{{position:absolute;top:{150 if D['key'] == 'C' else 128}px;bottom:178px;left:76px;right:76px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}}
.foot{{position:absolute;bottom:54px;left:0;right:0;display:flex;justify-content:center}}
.fs{{font:{D['tw']} 42px/1 {D['title']};color:{D['ink']}}} .fu{{font:600 15px/1 {D['body']};letter-spacing:.32em;color:{D['mute']};margin-top:9px}}
.t{{font-family:{D['title']};font-weight:{D['tw']};color:{D['ink']};line-height:1.04;text-wrap:balance;font-variant-numeric:lining-nums}}
.sub{{font:{it} 500 46px/1.2 {D['title'] if D['sub_italic'] else D['body']};color:{D['sub']};text-wrap:balance;max-width:880px;font-variant-numeric:lining-nums}}
.lab{{font:600 23px/1.25 {D['body']};letter-spacing:.24em;text-transform:uppercase;color:{D['lab']}}}
.st{{font-family:{D['title']};font-weight:{D['tw']};color:{D['ink']};line-height:1.08;text-wrap:balance;max-width:900px;font-variant-numeric:lining-nums}}
.lead{{font-family:{D['title']};font-weight:{D['tw']};color:{D['ink']};line-height:1.12;text-wrap:balance;max-width:910px;font-variant-numeric:lining-nums}}
.gl{{font:{it} 500 .7em/1.2 {D['title'] if D['sub_italic'] else D['body']};color:{D['ink2']}}}
.bd{{font:400 38px/1.45 {D['body']};color:{D['ink2']};max-width:860px;text-wrap:balance}}
.cl{{font:{it} 500 46px/1.22 {D['title'] if D['sub_italic'] else D['body']};color:{D['sub']};max-width:880px;text-wrap:balance}}
.pill{{display:inline-block;font:600 42px/1 {D['body']};color:{D['pill']};padding:22px 48px;border:2.5px solid {D['pill']};border-radius:999px;margin-top:40px}}
.swipe{{position:absolute;right:{86 if D['key'] == 'A' else 74}px;bottom:{80 if D['key'] == 'A' else 64}px;font:600 19px/1 {D['body']};letter-spacing:.3em;text-transform:uppercase;color:{D['lab']}}}
.artcard{{background:{D['card'] or 'transparent'};border-radius:44px;padding:{'34px 30px' if D['card'] else '0'};display:flex;justify-content:center;width:{'930px' if D['card'] else 'auto'}}}
"""


def page(D, kicker, inner, swipe=False):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css(D)}</style></head><body><div class="slide">'
            f'<svg width="1080" height="1350" style="position:absolute;inset:0">{border(D)}</svg>'
            f'<div class="kick">{kicker}</div><div class="body">{inner}</div>{footer(D)}'
            + ('<div class="swipe">Swipe &#8594;</div>' if swipe else '') + '</div></body></html>')
