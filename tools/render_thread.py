"""THE THREAD LOOK (restored 16 Nov 2026). Sumant, 16 Nov, after seeing "Five layers of you" and "Jupiter in Leo" again:
"Loved post and content in this format, wording etc." and "You can bring format back for regular posts ... it shouldn't look
cluttered or clumsy." This is the renderer as it stood on 6 Nov (commit b82ab1f), before the plate frame, pill and swipe of v6.
The series kicker sits on every slide (spec "kicker", e.g. "The Thread · Episode 5", "Week ahead · 23 to 29 November").
Moving cover: python3 tools/thread_motion.py specs/<id>.json.

Render a Sutram Instagram post from a JSON spec into 1080x1350 JPEGs.

Usage: python3 tools/render.py specs/<post-id>.json
Writes posts/<post-id>/<post-id>-<n>.jpg and posts/<post-id>/<post-id>-overview.jpg.
Design: matched to the @sutramthread feed (centred, all serif, warm glow, thin gold orbit,
pearl Moon and orange Sun from asksutram.com). No periods on a slide.
"""
import json, os, sys, math, random, re
from playwright.sync_api import sync_playwright
from PIL import Image

HERE=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(HERE)
NM='file://'+os.path.join(HERE,'node_modules','@fontsource')+'/'
FONTS=''.join(f'<link rel="stylesheet" href="{NM}{f}">' for f in [
 'cormorant-garamond/500.css','cormorant-garamond/600.css','cormorant-garamond/500-italic.css',
 'eb-garamond/400.css','eb-garamond/500.css','eb-garamond/400-italic.css'])
CREAM='#F2E6CC'; AMBER='#E09460'; GOLD='#D9A57A'; BG='#0B0806'

TXT=1.4   # v5 (2 Nov): Sumant, again: text too small. Body and labels about 22% larger; never smaller than this

def css(s):
    f=lambda px: f'{px*s:.1f}px'
    return f'''*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;background:{BG}}}
.slide{{position:relative;width:1080px;height:1350px;overflow:hidden;color:{CREAM};text-align:center;
background:radial-gradient(52% 34% at 50% 44%,rgba(150,88,44,.20) 0%,rgba(150,88,44,0) 100%),
radial-gradient(70% 14% at 50% 100%,rgba(224,148,96,.10) 0%,rgba(224,148,96,0) 100%),
radial-gradient(125% 95% at 50% 38%,#17110C 0%,#0B0806 55%,#050403 100%);}}
.decor{{position:absolute;inset:0;pointer-events:none}}
.grain{{position:absolute;inset:0;pointer-events:none;opacity:.055;mix-blend-mode:screen}}
.kick{{position:absolute;top:86px;left:0;right:0;font:500 27px/1 'EB Garamond';letter-spacing:.30em;text-transform:uppercase;color:{GOLD}}}
.foot{{position:absolute;bottom:66px;left:0;right:0;display:flex;flex-direction:column;align-items:center;gap:10px}}
.foot .w{{font:500 38px/1 'Cormorant Garamond';color:rgba(242,230,204,.66)}}
.foot .u{{font:500 19px/1 'EB Garamond';letter-spacing:.32em;text-transform:uppercase;color:rgba(242,230,204,.48)}}
.body{{position:absolute;left:84px;right:84px;top:160px;bottom:196px;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.t{{font-family:'Cormorant Garamond';font-weight:500;color:{CREAM};letter-spacing:-.01em}}
.ti{{font-family:'Cormorant Garamond';font-style:italic;font-weight:500;color:{AMBER}}}
.p{{font:400 {f(46)}/1.4 'EB Garamond';color:rgba(242,230,204,.88)}}
.pi{{font:400 italic {f(44)}/1.38 'EB Garamond';color:rgba(242,230,204,.86)}}
.src{{font:500 {f(30)}/1.3 'EB Garamond';letter-spacing:.16em;text-transform:uppercase;color:rgba(242,230,204,.64)}}
.lab{{font:500 {f(30)}/1 'EB Garamond';letter-spacing:.26em;text-transform:uppercase;color:{GOLD}}}
.rule{{height:1px;width:110px;background:rgba(217,165,122,.55);margin:{f(32)} auto}}
.h1{{font-size:{f(132)};line-height:.98}} .h2{{font-size:{f(106)};line-height:1}} .h3{{font-size:{f(80)};line-height:1.05}}
.sub{{font-size:{f(62)};line-height:1.22}}
.row{{display:flex;justify-content:space-between;align-items:baseline;padding:{f(12)} 0;border-bottom:1px solid rgba(217,165,122,.2);text-align:left;gap:16px}}
.grid2{{display:grid;grid-template-columns:1fr 1fr;column-gap:56px;width:100%}}
'''
GRAIN='<svg class="grain" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="1080" height="1350" filter="url(#g)"/></svg>'

def clean(t):
    """No periods anywhere on a slide (Sumant, 24 Dec 2026: none in any video or post): a new line instead. Web addresses and decimals keep their dots."""
    if not isinstance(t,str): return t
    import sys, os
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'reel'))
    from noperiods import caption as _np, found as _f
    t=t.strip()
    return _np(t) if _f(t) else t
def esc(t): return clean(t).replace("'",'’').replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('\n','<br>')
def rich(t):
    """*word* makes amber italic."""
    return re.sub(r'\*(.+?)\*', r'<span class="ti">\1</span>', esc(t))

def stars(seed=7,n=120,ymax=900):
    r=random.Random(seed); out=[]
    for _ in range(n):
        x=r.uniform(0,1080); y=r.uniform(0,ymax); rad=r.choice([.6,.8,1,1.2,1.5])
        op=r.uniform(.12,.6)*(1-y/ymax*.55)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad}" fill="#FFF1D6" opacity="{op:.2f}"/>')
    return f'<svg style="position:absolute;inset:0" width="1080" height="1350">{"".join(out)}</svg>'
_n=[0]
def uid(p): _n[0]+=1; return f'{p}{_n[0]}'
def moon(R=140, illum=1.0, waxing=True):
    g,b,h=uid('mg'),uid('mb'),uid('mh'); s=2*R+160; c=s/2; k=1-2*illum; rx=abs(k)*R; sh=''
    if illum<0.999:
        if waxing: d=f'M{c},{c-R} A{R},{R} 0 0 0 {c},{c+R} A{rx},{R} 0 0 {1 if illum>0.5 else 0} {c},{c-R} Z'
        else:      d=f'M{c},{c-R} A{R},{R} 0 0 1 {c},{c+R} A{rx},{R} 0 0 {0 if illum>0.5 else 1} {c},{c-R} Z'
        sh=f'<path d="{d}" fill="#0B0806" opacity=".93" filter="url(#{b})"/>'
    cr=''.join(f'<circle cx="{c+dx*R}" cy="{c+dy*R}" r="{rr*R}" fill="#8F888D" opacity="{op}" filter="url(#{b})"/>' for dx,dy,rr,op in [(-.18,-.12,.16,.16),(.22,.05,.12,.14),(.05,.32,.10,.12),(-.32,.22,.08,.12),(.30,-.30,.07,.10)])
    return f'''<svg width="{s}" height="{s}" viewBox="0 0 {s} {s}" style="display:block;margin:-60px auto -40px"><defs><radialGradient id="{g}" cx="40%" cy="36%" r="72%"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".3" stop-color="#F3EFEB"/><stop offset=".66" stop-color="#D6D0CF"/><stop offset="1" stop-color="#A39DA2"/></radialGradient><filter id="{b}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{max(2,R/40)}"/></filter><filter id="{h}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{R/5}"/></filter></defs><circle cx="{c}" cy="{c}" r="{R*1.04}" fill="#FFF4E6" opacity=".28" filter="url(#{h})"/><circle cx="{c}" cy="{c}" r="{R}" fill="url(#{g})"/>{cr}{sh}</svg>'''
def sun(R=100, rings=True):
    g,h=uid('sg'),uid('sh'); s=int(R*5.2) if rings else 2*R+160; c=s/2
    rg=''.join(f'<circle cx="{c}" cy="{c}" r="{R*f}" fill="none" stroke="#E09460" stroke-opacity="{o}" stroke-width="1.2"/>' for f,o in [(1.55,.16),(2.05,.11),(2.55,.07)]) if rings else ''
    return f'''<svg width="{s}" height="{s}" viewBox="0 0 {s} {s}" style="display:block;margin:{-R*0.9:.0f}px auto {-R*0.9:.0f}px"><defs><radialGradient id="{g}" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#FFE8CF"/><stop offset=".22" stop-color="#FBB37C"/><stop offset=".58" stop-color="#EE7838"/><stop offset=".88" stop-color="#C9521F"/><stop offset="1" stop-color="#A8401A"/></radialGradient><filter id="{h}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{R/3.2}"/></filter></defs>{rg}<circle cx="{c}" cy="{c}" r="{R*1.08}" fill="#EF7A3C" opacity=".45" filter="url(#{h})"/><circle cx="{c}" cy="{c}" r="{R}" fill="url(#{g})"/></svg>'''
def orbit(w=720,h=160,beads=5,tilt=-7,lit=None):
    pad=40; W=w+2*pad; H=h+2*pad+40; cx,cy=W/2,H/2; bs=''
    for i in range(beads):
        a=math.pi*(0.15+0.7*i/max(1,beads-1)); x=cx-(w/2)*math.cos(a); y=cy+(h/2)*math.sin(a)
        bs+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{11 if lit==i else 9}" fill="{AMBER if lit==i else CREAM}" opacity="{1 if lit==i else .85}"/>'
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="display:block;margin:0 auto"><g transform="rotate({tilt} {cx} {cy})"><ellipse cx="{cx}" cy="{cy}" rx="{w/2}" ry="{h/2}" fill="none" stroke="{GOLD}" stroke-opacity=".55" stroke-width="1.6"/>{bs}</g></svg>'
def north(s=320, nums=False):
    h=s/2;q=s/4;x0=y0=4
    lab=''
    if nums:
        pos={1:(h,q*.9),2:(q,q*.45),3:(q*.45,q),4:(q,h),5:(q*.45,3*q),6:(q,3.55*q),7:(h,3.1*q),8:(3*q,3.55*q),9:(3.55*q,3*q),10:(3*q,h),11:(3.55*q,q),12:(3*q,q*.45)}
        lab=''.join(f'<text x="{x0+x}" y="{y0+y+9}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-size="{s/11:.0f}" fill="{AMBER}">{n}</text>' for n,(x,y) in pos.items())
    return f'''<svg width="{s+8}" height="{s+8}" style="display:block;margin:0 auto"><polygon points="{x0+h},{y0} {x0+3*q},{y0+q} {x0+h},{y0+h} {x0+q},{y0+q}" fill="{AMBER}" fill-opacity=".18"/><g stroke="{GOLD}" stroke-opacity=".85" stroke-width="2" fill="none"><rect x="{x0}" y="{y0}" width="{s}" height="{s}"/><line x1="{x0}" y1="{y0}" x2="{x0+s}" y2="{y0+s}"/><line x1="{x0+s}" y1="{y0}" x2="{x0}" y2="{y0+s}"/><polygon points="{x0+h},{y0} {x0+s},{y0+h} {x0+h},{y0+s} {x0},{y0+h}"/></g>{lab}</svg>'''
SIGNS=['Pisces','Aries','Taurus','Gemini','Aquarius',None,None,'Cancer','Capricorn',None,None,'Leo','Sagittarius','Scorpio','Libra','Virgo']
def south(s=320, labels=True, asc=None):
    c=s/4;x0=y0=4;out=''
    for i in range(16):
        r,k=divmod(i,4)
        if SIGNS[i] is None: continue
        x=x0+k*c;y=y0+r*c
        fill=f' fill="{AMBER}" fill-opacity=".18"' if asc==SIGNS[i] else ' fill="none"'
        out+=f'<rect x="{x}" y="{y}" width="{c}" height="{c}"{fill} stroke="{GOLD}" stroke-opacity=".85" stroke-width="2"/>'
        if labels: out+=f'<text x="{x+c/2}" y="{y+c/2+6}" text-anchor="middle" font-family="EB Garamond" font-size="{s/17:.0f}" fill="{CREAM}" fill-opacity=".75">{SIGNS[i][:3]}</text>'
    return f'<svg width="{s+8}" height="{s+8}" style="display:block;margin:0 auto">{out}</svg>'
def icon(kind, s=64):
    c=s/2
    if kind=='moon':
        g=uid('im'); return f'<svg width="{s}" height="{s}"><defs><radialGradient id="{g}" cx="40%" cy="36%" r="72%"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#D6D0CF"/><stop offset="1" stop-color="#A39DA2"/></radialGradient></defs><circle cx="{c}" cy="{c}" r="{s*0.36}" fill="url(#{g})"/></svg>'
    if kind=='sun':
        g=uid('is'); return f'<svg width="{s}" height="{s}"><defs><radialGradient id="{g}" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#FFE8CF"/><stop offset=".3" stop-color="#FBB37C"/><stop offset=".7" stop-color="#EE7838"/><stop offset="1" stop-color="#A8401A"/></radialGradient></defs><circle cx="{c}" cy="{c}" r="{s*0.36}" fill="url(#{g})"/></svg>'
    # asc: the Sun's disc rising on the horizon line
    return f'<svg width="{s}" height="{s}"><path d="M{s*0.2},{s*0.62} A{s*0.3},{s*0.3} 0 0 1 {s*0.8},{s*0.62}" fill="none" stroke="{GOLD}" stroke-width="2.4"/><line x1="{s*0.06}" y1="{s*0.62}" x2="{s*0.94}" y2="{s*0.62}" stroke="{GOLD}" stroke-width="2.4"/></svg>'
def venus_orb(R=80):
    g,h=uid('vg'),uid('vh'); s=2*R+160; c=s/2
    return f'<svg width="{s}" height="{s}" viewBox="0 0 {s} {s}" style="display:block;margin:-60px auto -50px"><defs><radialGradient id="{g}" cx="38%" cy="34%" r="74%"><stop offset="0" stop-color="#FFFBF2"/><stop offset=".35" stop-color="#F6E7C8"/><stop offset=".75" stop-color="#E2C48F"/><stop offset="1" stop-color="#B8925A"/></radialGradient><filter id="{h}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{R/3.4}"/></filter></defs><circle cx="{c}" cy="{c}" r="{R*1.1}" fill="#F3DDB0" opacity=".38" filter="url(#{h})"/><circle cx="{c}" cy="{c}" r="{R}" fill="url(#{g})"/></svg>'
def jupiter_orb(R=95):
    g,h,cl=uid('jg'),uid('jh'),uid('jc'); s=2*R+160; c=s/2
    bands=''.join(f'<rect x="{c-R}" y="{c+R*y:.1f}" width="{2*R}" height="{R*hh:.1f}" fill="{col}" opacity="{op}"/>' for y,hh,col,op in [(-.62,.10,'#B9875A',.35),(-.38,.14,'#A86F45',.42),(-.12,.08,'#E9D3B0',.35),(.06,.16,'#9C6440',.45),(.30,.08,'#C99A6B',.35),(.48,.12,'#A87450',.35),(.70,.08,'#C9A27A',.3)])
    return f'<svg width="{s}" height="{s}" viewBox="0 0 {s} {s}" style="display:block;margin:-60px auto -50px"><defs><radialGradient id="{g}" cx="38%" cy="32%" r="78%"><stop offset="0" stop-color="#F7E9D2"/><stop offset=".45" stop-color="#E2C49C"/><stop offset=".85" stop-color="#A57850"/><stop offset="1" stop-color="#6E4A2E"/></radialGradient><clipPath id="{cl}"><circle cx="{c}" cy="{c}" r="{R}"/></clipPath><filter id="{h}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{R/3.4}"/></filter></defs><circle cx="{c}" cy="{c}" r="{R*1.08}" fill="#E0B98A" opacity=".30" filter="url(#{h})"/><circle cx="{c}" cy="{c}" r="{R}" fill="url(#{g})"/><g clip-path="url(#{cl})">{bands}<circle cx="{c}" cy="{c}" r="{R}" fill="url(#{g})" opacity=".35"/><ellipse cx="{c+R*.28}" cy="{c+R*.16}" rx="{R*.13}" ry="{R*.07}" fill="#A0563A" opacity=".55"/></g><circle cx="{c}" cy="{c}" r="{R}" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="{R*.08}" style="filter:blur(4px)"/></svg>'
def asc_orb(s=230):
    h=uid('ah'); w=int(s*1.8); ht=int(s*1.0); cy=int(ht*0.66); cx=w/2; R=s*0.36
    return f'<svg width="{w}" height="{ht}" viewBox="0 0 {w} {ht}" style="display:block;margin:-46px auto -40px"><defs><filter id="{h}" filterUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{ht}"><feGaussianBlur stdDeviation="{s*0.08:.1f}"/></filter></defs><ellipse cx="{cx}" cy="{cy-R*0.3:.1f}" rx="{R*1.1:.1f}" ry="{R*0.7:.1f}" fill="#E09460" opacity=".40" filter="url(#{h})"/><circle cx="{cx-R:.1f}" cy="{cy}" r="18" fill="#E09460" opacity=".55" filter="url(#{h})"/><path d="M{cx-R:.1f},{cy} A{R:.1f},{R:.1f} 0 0 1 {cx+R:.1f},{cy}" fill="none" stroke="#D9A57A" stroke-width="3"/><line x1="{cx-s*0.62:.1f}" y1="{cy}" x2="{cx+s*0.62:.1f}" y2="{cy}" stroke="#D9A57A" stroke-width="3"/><circle cx="{cx-R:.1f}" cy="{cy}" r="9" fill="#E09460"/></svg>'
def _blob(c, R, pts, rot=0):
    """A smooth closed shape through points given on the unit disc (Catmull-Rom curve), placed at centre c, radius R."""
    a=math.radians(rot); P=[(c+R*(x*math.cos(a)-y*math.sin(a)), c+R*(x*math.sin(a)+y*math.cos(a))) for x,y in pts]; n=len(P)
    d=f'M{P[0][0]:.1f},{P[0][1]:.1f}'
    for k in range(n):
        p0,p1,p2,p3=P[k-1],P[k],P[(k+1)%n],P[(k+2)%n]
        d+=f' C{p1[0]+(p2[0]-p0[0])/6:.1f},{p1[1]+(p2[1]-p0[1])/6:.1f} {p2[0]-(p3[0]-p1[0])/6:.1f},{p2[1]-(p3[1]-p1[1])/6:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return d+' Z'
def mars_orb(R=80, dim=False):
    """Mars as a small world: rust body, soft dark lands across it, a white polar cap and a shaded limb."""
    g,h,cl,sh,bl,cb=uid('mg'),uid('mh'),uid('mc'),uid('ms'),uid('mb'),uid('mp'); s=2*R+120; c=s/2
    stops=('#F6B58C','#D8703F','#A9451F','#5E2210') if not dim else ('#B8826A','#8A5440','#5E3324','#2E170E')
    glow='' if dim else f'<circle cx="{c}" cy="{c}" r="{R*1.1}" fill="#E0703C" opacity=".32" filter="url(#{h})"/>'
    band=_blob(c,R,[(-1.1,.02),(-.7,-.12),(-.38,-.02),(-.08,-.16),(.25,-.06),(.6,.05),(1.1,.02),(1.1,.3),(.62,.26),(.3,.34),(.02,.24),(-.3,.38),(-.7,.3),(-1.1,.36)],rot=-16)
    spot=_blob(c,R,[(.22,.58),(.46,.5),(.62,.6),(.5,.74),(.28,.72)],rot=0)
    patch=_blob(c,R,[(-.62,-.5),(-.38,-.58),(-.2,-.46),(-.42,-.38)],rot=0)
    lands=f'<path d="{band}" fill="#5A220F" opacity=".38" filter="url(#{bl})"/><path d="{spot}" fill="#5A220F" opacity=".26" filter="url(#{bl})"/><path d="{patch}" fill="#5A220F" opacity=".2" filter="url(#{bl})"/>'
    cap=f'<ellipse cx="{c-R*.08:.1f}" cy="{c-R*.9:.1f}" rx="{R*.36:.1f}" ry="{R*.15:.1f}" fill="#FFF3EA" opacity="{.55 if dim else .8}" filter="url(#{cb})"/>'
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 {s} {s}" style="display:block;margin:-40px auto -40px"><defs>'
            f'<radialGradient id="{g}" cx="38%" cy="32%" r="76%"><stop offset="0" stop-color="{stops[0]}"/><stop offset=".45" stop-color="{stops[1]}"/><stop offset=".85" stop-color="{stops[2]}"/><stop offset="1" stop-color="{stops[3]}"/></radialGradient>'
            f'<radialGradient id="{sh}" cx="36%" cy="30%" r="82%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>'
            f'<clipPath id="{cl}"><circle cx="{c}" cy="{c}" r="{R}"/></clipPath>'
            f'<filter id="{h}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{R/3.2:.1f}"/></filter>'
            f'<filter id="{bl}" filterUnits="userSpaceOnUse" x="0" y="0" width="{s}" height="{s}"><feGaussianBlur stdDeviation="{R*.07:.1f}"/></filter>'
            f'<filter id="{cb}" filterUnits="userSpaceOnUse" x="0" y="0" width="{s}" height="{s}"><feGaussianBlur stdDeviation="{R*.035:.1f}"/></filter></defs>'
            f'{glow}<circle cx="{c}" cy="{c}" r="{R}" fill="url(#{g})"/><g clip-path="url(#{cl})">{lands}{cap}<circle cx="{c}" cy="{c}" r="{R}" fill="url(#{sh})"/></g>'
            f'<circle cx="{c}" cy="{c}" r="{R-.8:.1f}" fill="none" stroke="#FFD9BE" stroke-opacity="{.10 if dim else .18}" stroke-width="1.6"/></svg>')
def mercury_orb(R=70, dim=False):
    """Mercury: small, quick and cratered, in the grey-green of durva grass that Parashara gives it."""
    g,h,cl,sh,bl=uid('qg'),uid('qh'),uid('qc'),uid('qs'),uid('qb'); s=2*R+120; c=s/2
    stops=('#E4F0D6','#A3C08C','#5E8456','#24361F') if not dim else ('#B4BBA8','#87927C','#59644F','#272D22')
    glow='' if dim else f'<circle cx="{c}" cy="{c}" r="{R*1.1}" fill="#9CC283" opacity=".30" filter="url(#{h})"/>'
    craters=''.join(f'<circle cx="{c+dx*R:.1f}" cy="{c+dy*R:.1f}" r="{rr*R:.1f}" fill="#3E4D3E" opacity="{op}" filter="url(#{bl})"/><circle cx="{c+dx*R-rr*R*.25:.1f}" cy="{c+dy*R-rr*R*.25:.1f}" r="{rr*R*.7:.1f}" fill="#FFFFFF" opacity="{op*.22:.2f}" filter="url(#{bl})"/>'
                    for dx,dy,rr,op in [(-.30,-.18,.15,.30),(.24,.10,.11,.26),(.02,.42,.09,.24),(-.42,.30,.07,.22),(.38,-.36,.08,.22),(-.05,-.48,.06,.2),(.55,.32,.06,.2)])
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 {s} {s}" style="display:block;margin:-40px auto -40px"><defs>'
            f'<radialGradient id="{g}" cx="38%" cy="32%" r="76%"><stop offset="0" stop-color="{stops[0]}"/><stop offset=".45" stop-color="{stops[1]}"/><stop offset=".85" stop-color="{stops[2]}"/><stop offset="1" stop-color="{stops[3]}"/></radialGradient>'
            f'<radialGradient id="{sh}" cx="36%" cy="30%" r="82%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>'
            f'<clipPath id="{cl}"><circle cx="{c}" cy="{c}" r="{R}"/></clipPath>'
            f'<filter id="{h}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{R/3.2:.1f}"/></filter>'
            f'<filter id="{bl}" filterUnits="userSpaceOnUse" x="0" y="0" width="{s}" height="{s}"><feGaussianBlur stdDeviation="{max(1.2,R*.025):.1f}"/></filter></defs>'
            f'{glow}<circle cx="{c}" cy="{c}" r="{R}" fill="url(#{g})"/><g clip-path="url(#{cl})">{craters}<circle cx="{c}" cy="{c}" r="{R}" fill="url(#{sh})"/></g>'
            f'<circle cx="{c}" cy="{c}" r="{R-.8:.1f}" fill="none" stroke="#E8F0DE" stroke-opacity="{.08 if dim else .16}" stroke-width="1.4"/></svg>')
def node_orb(R=80, kind='ketu'):
    """Rahu and Ketu are shadow points: a dark disc with a glowing rim, like an eclipse."""
    g,h=uid('ng'),uid('nh'); s=int(2*R+160); c=s/2
    rim='#E09460' if kind=='ketu' else '#A9B9D6'
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 {s} {s}" style="display:block;margin:-60px auto -50px"><defs>'
            f'<radialGradient id="{g}" cx="50%" cy="50%" r="50%"><stop offset=".55" stop-color="{rim}" stop-opacity="0"/><stop offset=".74" stop-color="{rim}" stop-opacity=".55"/><stop offset="1" stop-color="{rim}" stop-opacity="0"/></radialGradient>'
            f'<filter id="{h}" filterUnits="userSpaceOnUse" x="0" y="0" width="{s}" height="{s}"><feGaussianBlur stdDeviation="{R/6:.1f}"/></filter></defs>'
            f'<circle cx="{c}" cy="{c}" r="{R*1.42:.1f}" fill="url(#{g})" filter="url(#{h})"/>'
            f'<circle cx="{c}" cy="{c}" r="{R}" fill="#070504"/>'
            f'<circle cx="{c}" cy="{c}" r="{R}" fill="none" stroke="{rim}" stroke-opacity=".9" stroke-width="2.2"/>'
            f'<circle cx="{c}" cy="{c}" r="{R-7}" fill="none" stroke="{rim}" stroke-opacity=".18" stroke-width="1"/></svg>')
def saturn_orb(R=70):
    """Saturn, the auditor: pale gold with soft bands and a tilted ring; the back of the ring passes behind the disc."""
    g,h,cl,sh,bk,fr=uid('tg'),uid('th'),uid('tc'),uid('ts'),uid('tb'),uid('tf'); s=int(2*R+160); c=s/2
    tilt=-18; rx=R*1.62; ry=R*0.40; sw=R*0.13
    bands=''.join(f'<rect x="{c-R:.1f}" y="{c+R*y:.1f}" width="{2*R:.1f}" height="{R*hh:.1f}" fill="{col}" opacity="{op}"/>' for y,hh,col,op in [(-.55,.12,'#B89B68',.30),(-.25,.10,'#CDB487',.30),(.05,.14,'#A88A5A',.34),(.38,.10,'#BFA374',.28)])
    ring=lambda clip,op: (f'<g transform="rotate({tilt} {c} {c})"><g clip-path="url(#{clip})">'
                          f'<ellipse cx="{c}" cy="{c}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="#E6D3A8" stroke-opacity="{op}" stroke-width="{sw:.1f}"/>'
                          f'<ellipse cx="{c}" cy="{c}" rx="{rx*0.83:.1f}" ry="{ry*0.83:.1f}" fill="none" stroke="#C9B080" stroke-opacity="{op*0.7:.2f}" stroke-width="{sw*0.55:.1f}"/></g></g>')
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 {s} {s}" style="display:block;margin:-60px auto -50px"><defs>'
            f'<radialGradient id="{g}" cx="38%" cy="32%" r="78%"><stop offset="0" stop-color="#F8EDD3"/><stop offset=".45" stop-color="#E3CD9C"/><stop offset=".85" stop-color="#A88A58"/><stop offset="1" stop-color="#6B5434"/></radialGradient>'
            f'<radialGradient id="{sh}" cx="36%" cy="30%" r="82%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient>'
            f'<clipPath id="{cl}"><circle cx="{c}" cy="{c}" r="{R}"/></clipPath>'
            f'<clipPath id="{bk}"><rect x="0" y="0" width="{s}" height="{c}"/></clipPath>'
            f'<clipPath id="{fr}"><rect x="0" y="{c}" width="{s}" height="{c}"/></clipPath>'
            f'<filter id="{h}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{R/3.4:.1f}"/></filter></defs>'
            f'<circle cx="{c}" cy="{c}" r="{R*1.1:.1f}" fill="#E8D09A" opacity=".28" filter="url(#{h})"/>'
            f'{ring(bk,.55)}<circle cx="{c}" cy="{c}" r="{R}" fill="url(#{g})"/><g clip-path="url(#{cl})">{bands}<circle cx="{c}" cy="{c}" r="{R}" fill="url(#{sh})"/></g>{ring(fr,.9)}</svg>')
def top_orb(s=300):
    """The spinning top, a dreamer's test of what is real, inside thin orbits with grahas riding them (Inception post, 6 Nov)."""
    g=uid('tp'); W=s*1.7; H=s*1.12; cx=W/2; cy=H*0.47
    o=[f'<defs><linearGradient id="{g}m" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5A4129"/><stop offset=".32" stop-color="#F1DDB2"/><stop offset=".55" stop-color="#C39A62"/><stop offset="1" stop-color="#3E2D1C"/></linearGradient>'
       f'<radialGradient id="{g}f" cx="45%" cy="40%" r="70%"><stop offset="0" stop-color="#FFF6E4"/><stop offset="1" stop-color="#D9B983"/></radialGradient>'
       f'<radialGradient id="{g}g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{AMBER}" stop-opacity=".30"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient></defs>']
    o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{s*.62:.1f}" ry="{s*.5:.1f}" fill="url(#{g}g)"/>')
    rings=[(s*.80,s*.17,-10),(s*.66,s*.14,7),(s*.52,s*.11,-3)]
    for rx,ry,rot in rings:
        o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{GOLD}" stroke-opacity=".34" stroke-width="1.6" transform="rotate({rot} {cx:.1f} {cy:.1f})"/>')
    tx,ty=cx,cy+s*.36
    body=(f'M{cx-s*.30:.1f},{cy-s*.20:.1f} C{cx-s*.30:.1f},{cy+s*.02:.1f} {cx-s*.09:.1f},{cy+s*.18:.1f} {tx:.1f},{ty:.1f} '
          f'C{cx+s*.09:.1f},{cy+s*.18:.1f} {cx+s*.30:.1f},{cy+s*.02:.1f} {cx+s*.30:.1f},{cy-s*.20:.1f} Z')
    o.append(f'<ellipse cx="{cx:.1f}" cy="{cy+s*.385:.1f}" rx="{s*.17:.1f}" ry="{s*.026:.1f}" fill="#000" opacity=".55"/>')
    o.append(f'<g transform="rotate(8 {tx:.1f} {ty:.1f})"><path d="{body}" fill="url(#{g}m)"/>'
             f'<path d="M{cx-s*.27:.1f},{cy-s*.08:.1f} Q{cx:.1f},{cy:.1f} {cx+s*.27:.1f},{cy-s*.08:.1f}" fill="none" stroke="{AMBER}" stroke-opacity=".8" stroke-width="2.2"/>'
             f'<path d="M{cx-s*.19:.1f},{cy+s*.09:.1f} Q{cx:.1f},{cy+s*.15:.1f} {cx+s*.19:.1f},{cy+s*.09:.1f}" fill="none" stroke="{AMBER}" stroke-opacity=".55" stroke-width="1.8"/>'
             f'<ellipse cx="{cx:.1f}" cy="{cy-s*.20:.1f}" rx="{s*.30:.1f}" ry="{s*.065:.1f}" fill="url(#{g}f)"/>'
             f'<rect x="{cx-s*.03:.1f}" y="{cy-s*.42:.1f}" width="{s*.06:.1f}" height="{s*.22:.1f}" rx="{s*.02:.1f}" fill="url(#{g}m)"/>'
             f'<ellipse cx="{cx:.1f}" cy="{cy-s*.42:.1f}" rx="{s*.03:.1f}" ry="{s*.012:.1f}" fill="#FFF6E4"/></g>')
    o.append(f'<path d="M{cx-s*.42:.1f},{cy-s*.13:.1f} A{s*.42:.1f},{s*.10:.1f} 0 0 0 {cx+s*.20:.1f},{cy-s*.04:.1f}" fill="none" stroke="{CREAM}" stroke-opacity=".5" stroke-width="2" stroke-linecap="round"/>')
    for rx,ry,rot in rings:   # the front half of each orbit passes in front of the top
        o.append(f'<path d="M{cx-rx:.1f},{cy:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {cx+rx:.1f},{cy:.1f}" fill="none" stroke="{GOLD}" stroke-opacity=".5" stroke-width="1.6" transform="rotate({rot} {cx:.1f} {cy:.1f})"/>')
    for (rx,ry,rot),kind,a0 in zip(rings+[rings[0]],['sun','moon','mars','venus'],[198,342,64,128]):
        a=math.radians(a0); x=cx+rx*math.cos(a); y=cy+ry*math.sin(a); c=math.cos(math.radians(rot)); s_=math.sin(math.radians(rot))
        X=cx+(x-cx)*c-(y-cy)*s_; Y=cy+(x-cx)*s_+(y-cy)*c
        col,rad={'sun':('#F08A4C',s*.055),'moon':('#F5EEDF',s*.045),'mars':('#B9573C',s*.036),'venus':('#EBD9A8',s*.04)}[kind]
        o.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{rad*2.4:.1f}" fill="{col}" opacity=".16"/><circle cx="{X:.1f}" cy="{Y:.1f}" r="{rad:.1f}" fill="{col}"/>')
    return f'<svg width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}">{"".join(o)}</svg>'
def orb_size(o):
    """Width of an orb's drawing canvas (the glow needs room), so a row can space grahas by their centres."""
    k=o.get('kind'); r=o.get('r',80)
    if k=='top': return o.get('s',300)*1.7
    if k in ('mars','mercury'): return 2*r+120
    if k=='sun': return r*5.2 if o.get('rings',True) else 2*r+160
    return 2*r+160
def orbrow(orbs, spacing=None, gap=18):
    """Grahas side by side. spacing = distance between centres (an orb's own dx overrides it); otherwise a plain gap."""
    out=''; prev=None
    for o in orbs:
        w=orb_size(o); d=o.get('dx',spacing)
        ml=0 if prev is None else ((d-(prev+w)/2) if d is not None else gap)
        out+=f'<div style="flex:0 0 auto;margin-left:{ml:.1f}px">{orb(o)}</div>'
        prev=w
    return f'<div style="display:flex;align-items:center;justify-content:center">{out}</div>'
def orb(o):
    if not o: return ''
    if o.get('kind')=='saturn': return saturn_orb(o.get('r',70))
    if o.get('kind') in ('ketu','rahu'): return node_orb(o.get('r',80), o['kind'])
    k=o.get('kind');
    if k=='mercury': return mercury_orb(o.get('r',70),o.get('dim',False))
    if k=='moon': return moon(o.get('r',140),o.get('illum',1.0),o.get('waxing',True))
    if k=='sun': return sun(o.get('r',95),o.get('rings',True))
    if k=='orbit': return orbit(o.get('w',720),o.get('h',160),o.get('beads',5),o.get('tilt',-7),o.get('lit'))
    if k=='mars': return mars_orb(o.get('r',80),o.get('dim',False))
    if k=='asc': return asc_orb(o.get('s',230))
    if k=='venus': return venus_orb(o.get('r',80))
    if k=='jupiter': return jupiter_orb(o.get('r',95))
    if k=='north': return north(o.get('s',320),o.get('nums',False))
    if k=='south': return south(o.get('s',320),o.get('labels',True),o.get('asc'))
    if k=='top': return top_orb(o.get('s',300))
    return ''

def slide_html(sp, s=1.0):
    F=lambda px: f'{px*s:.1f}px'
    T=lambda px: F(px*TXT)
    t=sp['type']; H=[]
    if sp.get('orb'): H.append(f'<div style="margin-bottom:24px">{orb(sp["orb"])}</div>')
    # a row of grahas on one slide (the characters on stage); a negative orbgap lets them crowd together
    if sp.get('orbs'):
        row=orbrow(sp["orbs"], sp.get("orbspacing"), sp.get("orbgap",18))
        if sp.get('mirror'):
            # as above, so below: the grahas over a thin horizon, with a faint reflection fading downward
            H.append(f'<div style="margin-bottom:0">{row}</div><div style="width:{F(560)};height:1px;background:rgba(217,165,122,.55);margin:{F(4)} auto {F(2)}"></div>'
                     f'<div style="transform:scaleY(-1);opacity:.30;filter:blur(1.2px);-webkit-mask-image:linear-gradient(to top,#000 0%,rgba(0,0,0,0) 80%);mask-image:linear-gradient(to top,#000 0%,rgba(0,0,0,0) 80%);margin-bottom:{F(22)}">{row}</div>')
        else:
            H.append(f'<div style="margin-bottom:22px">{row}</div>')
    bs=f'font-size:{T(sp["bodysize"])};' if sp.get('bodysize') else ''
    if sp.get('label'): H.append(f'<div class="lab" style="margin-bottom:22px;{"font-size:"+T(sp["labelsize"]) if sp.get("labelsize") else ""}">{esc(sp["label"])}</div>')
    if t in ('cover','cta','text','list','grid','quote','quotes','steps','sentence','sky','rows','stack','icons','svg','compare','cast'):
        if sp.get('title'):
            cls=sp.get('titleclass') or {'cover':'h1','cta':'h1'}.get(t,'h2' if len(clean(sp['title']))<26 else 'h3')
            ts=f' style="font-size:{F(sp["titlesize"])}"' if sp.get('titlesize') else ''
            H.append(f'<div class="t {cls}"{ts}>{rich(sp["title"])}</div>')
        if sp.get('subtitle'): H.append(f'<div class="ti sub" style="margin-top:22px">{esc(sp["subtitle"])}</div>')
    if t=='quote':
        H.append('<div class="rule"></div>')
        qs=f'font-size:{F(sp["quotesize"])};line-height:1.12;' if sp.get('quotesize') else ''
        H.append(f'<div class="ti h3" style="color:{CREAM};{qs}">“{esc(sp["quote"])}”</div>')
        if sp.get('source'): H.append(f'<div class="src" style="margin-top:24px;font-size:{F(27)}">{esc(sp["source"])}</div>')
    if t=='quotes':
        for i,(lab,qt,src) in enumerate(sp['items']):
            if i: H.append('<div class="rule" style="margin:8px auto"></div>')
            H.append(f'<div style="padding:24px 0"><div class="lab">{esc(lab)}</div><div class="ti" style="font-size:{F(58)};line-height:1.15;margin-top:16px;color:{CREAM}">“{esc(qt)}”</div><div class="src" style="margin-top:14px">{esc(src)}</div></div>')
    if t=='list':
        items=sp['items']; half=(len(items)+1)//2 if sp.get('columns',2)==2 else len(items)
        cols=[items[:half],items[half:]] if sp.get('columns',2)==2 else [items]
        body=''.join('<div>'+''.join(f'<div class="row"><span class="t" style="font-size:{F(52)}">{esc(a)}</span><span class="pi" style="text-align:right;font-size:{F(38)}">{esc(b)}</span></div>' for a,b in col)+'</div>' for col in cols)
        H.append(f'<div class="{"grid2" if len(cols)==2 else ""}" style="margin-top:34px;width:100%">{body}</div>')
    if t=='rows':
        H.append('<div style="margin-top:30px;width:100%">'+''.join(f'<div class="row"><span class="t" style="font-size:{F(52)};white-space:nowrap">{esc(a)}</span><span class="p" style="text-align:right;font-size:{T(sp.get("bodysize",34))}">{esc(b)}</span></div>' for a,b in sp['items'])+'</div>')
    if t=='grid':
        # a 4th value set to true lights that cell's middle line in amber (e.g. Jupiter's best houses)
        H.append('<div class="grid2" style="margin-top:22px">'+''.join(f'<div style="padding:{F(sp.get("cellpad",20))} 0"><div class="lab">{esc(cell[0])}</div><div class="t" style="font-size:{F(sp.get("cellsize",50))};line-height:1.1;margin-top:12px;{"color:"+AMBER+";" if len(cell)>3 and cell[3] else ""}">{esc(cell[1])}</div><div class="pi" style="margin-top:4px;{bs}">{esc(cell[2])}</div></div>' for cell in sp['cells'])+'</div>')
    if t=='steps':
        roman=['i','ii','iii','iv','v','vi']
        for i,(a,b) in enumerate(sp['steps']):
            H.append(f'<div style="padding:20px 0"><div class="ti" style="font-size:{F(60)};line-height:1">{roman[i]}</div><div class="t" style="font-size:{F(62)};line-height:1.05;margin-top:4px">{esc(a)}</div><div class="p" style="margin-top:6px">{esc(b)}</div></div>')
    if t=='stack':
        H.append('<div class="rule"></div>')
        for a,b in sp['items']:
            H.append(f'<div style="padding:18px 0"><div class="t" style="font-size:{F(64)};line-height:1.05">{esc(a)}</div><div class="p" style="margin-top:8px;{bs}">{esc(b)}</div></div>')
    if t=='icons':
        H.append('<div style="margin-top:34px;display:inline-block;text-align:left">'+''.join(f'<div style="display:flex;align-items:center;gap:30px;padding:16px 0">{icon(k,80)}<div><div class="t" style="font-size:{F(64)};line-height:1">{esc(a)}</div><div class="p" style="margin-top:6px;{bs}">{esc(b)}</div></div></div>' for k,a,b in sp['items'])+'</div>')
    if t=='svg':
        svg=open(os.path.join(REPO,sp['svgfile'])).read(); w=sp.get('svgwidth',760)
        vb=re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)"',svg); hgt=round(w*float(vb.group(4))/float(vb.group(3))) if vb else w
        svg=re.sub(r'width="\d+" height="\d+"',f'width="{w}" height="{hgt}"',svg,count=1)
        H.append(f'<div style="margin:{sp.get("svgmargin","8px auto 0")};line-height:0">{svg}</div>')
        if sp.get('footnote'): H.append(f'<div class="ti" style="font-size:{F(sp.get("footsize",44))};line-height:1.2;margin-top:4px">{esc(sp["footnote"])}</div>')
    if t=='compare':
        cells=''
        for k,col in enumerate(sp['columns']):
            ic=orb(col['orb']) if col.get('orb') else ''
            lines=''.join(f'<div class="p" style="margin-top:6px;{bs}">{esc(l)}</div>' for l in col['lines'])
            cl=(f'font-size:{T(sp["collabsize"])};' if sp.get('collabsize') else '')+(f'letter-spacing:{sp["collabls"]};' if sp.get('collabls') else '')
            cells+=f'<div style="padding:10px 8px;{"border-left:1px solid rgba(217,165,122,.3);" if k else ""}"><div style="height:{F(sp.get("orbbox",150))};display:flex;align-items:center;justify-content:center">{ic}</div><div class="lab" style="margin-top:8px;{cl}">{esc(col.get("label",""))}</div><div class="t" style="font-size:{F(sp.get("headsize",54))};line-height:1.05;margin-top:10px">{esc(col["head"])}</div><div style="margin-top:12px">{lines}</div></div>'
        n_=len(sp['columns'])
        H.append(f'<div style="display:grid;grid-template-columns:repeat({n_},1fr);column-gap:0;width:100%;margin-top:30px">{cells}</div>')
    if t=='cast':
        # the characters on stage: grahas on the left, who they are and what they're doing on the right
        rows=''
        for it in sp['items']:
            ob=orbrow(it.get('orbs',[]), it.get('spacing',sp.get('castspacing',70)))
            ls=f'font-size:{T(sp["castlabsize"])};' if sp.get('castlabsize') else ''
            rows+=(f'<div style="display:flex;align-items:center;gap:{F(26)};width:100%;text-align:left;padding:{F(16)} 0;{"border-top:1px solid rgba(217,165,122,.2);" if rows else ""}">'
                   f'<div style="flex:0 0 {F(sp.get("castorbw",210))};min-width:0;height:{F(sp.get("castorbh",118))};display:flex;align-items:center;justify-content:center">{ob}</div>'
                   f'<div style="flex:1;min-width:0"><div class="lab" style="{ls}">{esc(it.get("label",""))}</div>'
                   f'<div class="t" style="font-size:{F(sp.get("headsize",50))};line-height:1.05;margin-top:{F(8)}">{esc(it["head"])}</div>'
                   f'<div class="p" style="margin-top:{F(6)};line-height:1.3;{bs}">{esc(it["line"])}</div></div></div>')
        H.append(f'<div style="width:100%;margin-top:{F(24)}">{rows}</div>')
    if t=='sentence':
        H.append('<div class="rule"></div>')
        H.append(f'<div class="t h3">{esc(sp["example"])}</div>')
        H.append('<div style="margin-top:28px">'+''.join(f'<div class="p" style="margin-top:10px;{bs}"><span class="lab" style="margin-right:20px">{esc(a)}</span>{esc(b)}</div>' for a,b in sp['rows'])+'</div>')
        if sp.get('conclusion'): H.append(f'<div class="ti sub" style="margin-top:36px">{esc(sp["conclusion"])}</div>')
    if t=='sky':
        H.append('<div class="grid2" style="margin-top:26px;border-top:1px solid rgba(217,165,122,.28);border-bottom:1px solid rgba(217,165,122,.28);padding:6px 0">'+''.join(f'<div style="padding:12px 0"><div class="lab">{esc(a)}</div><div class="p" style="margin-top:10px;font-size:{F(44)};line-height:1.15">{esc(b)}</div></div>' for a,b in sp['cells'])+'</div>')
        H.append(f'<div class="grid2" style="grid-template-columns:1fr 1fr;margin-top:22px"><div><span class="lab">Good for</span><div class="p" style="margin-top:8px;font-size:{F(40)};line-height:1.2">{esc(sp["good"])}</div></div><div><span class="lab">Go slow on</span><div class="p" style="margin-top:8px;font-size:{F(40)};line-height:1.2">{esc(sp["slow"])}</div></div></div>')
    if sp.get('body'):
        bg=sp.get('bodygap',0)
        H.append('<div style="margin-top:30px">'+''.join(f'<div class="p" style="{bs}{"margin-top:"+F(bg)+";" if (k and bg) else ""}">{esc(l)}</div>' for k,l in enumerate(sp['body']))+'</div>')
    if sp.get('note'): H.append(f'<div class="src" style="margin-top:28px;letter-spacing:.1em">{esc(sp["note"])}</div>')
    if t=='cta':
        H.append('<div class="rule"></div>'+''.join(f'<div class="p" style="margin-top:6px;{bs}">{esc(l)}</div>' for l in sp.get('lines',[])))
        if sp.get('next'): H.append(f'<div class="src" style="margin-top:28px">{esc(sp["next"])}</div>')
    if sp.get('closing'): H.append(f'<div class="ti sub" style="margin-top:34px;{"font-size:"+F(sp["closingsize"])+";" if sp.get("closingsize") else ""}">{esc(sp["closing"])}</div>')
    # a small second link under the closing line (the newsletter, after asksutram.com)
    if sp.get('after'): H.append(f'<div class="src" style="margin-top:22px;letter-spacing:.12em">{esc(sp["after"])}</div>')
    return ''.join(H)

def _bead(x,y,kind,uidp):
    """Small background planets: pearl moon, banded Jupiter, pale Venus, red Mars."""
    g=uid(uidp)
    if kind=='moon':
        return f'<defs><radialGradient id="{g}" cx="38%" cy="34%" r="75%"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#D8D2D0"/><stop offset="1" stop-color="#8E888C"/></radialGradient></defs><circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="#FFF4E6" opacity=".10"/><circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="url(#{g})"/>'
    if kind=='jupiter':
        return (f'<defs><radialGradient id="{g}" cx="38%" cy="32%" r="78%"><stop offset="0" stop-color="#F4E3C6"/><stop offset=".55" stop-color="#D5B285"/><stop offset="1" stop-color="#7A5536"/></radialGradient>'
                f'<clipPath id="{g}c"><circle cx="{x:.1f}" cy="{y:.1f}" r="15"/></clipPath></defs><circle cx="{x:.1f}" cy="{y:.1f}" r="30" fill="#E0B98A" opacity=".08"/>'
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="url(#{g})"/><g clip-path="url(#{g}c)" opacity=".45"><rect x="{x-15:.1f}" y="{y-6:.1f}" width="30" height="3" fill="#9C6440"/><rect x="{x-15:.1f}" y="{y+2:.1f}" width="30" height="4" fill="#A8744F"/></g>')
    if kind=='mars':
        return f'<defs><radialGradient id="{g}" cx="38%" cy="34%" r="75%"><stop offset="0" stop-color="#F3B08A"/><stop offset=".6" stop-color="#C2643A"/><stop offset="1" stop-color="#6E2E17"/></radialGradient></defs><circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="url(#{g})"/>'
    if kind=='mercury':
        return f'<defs><radialGradient id="{g}" cx="38%" cy="34%" r="75%"><stop offset="0" stop-color="#EEF2E6"/><stop offset=".6" stop-color="#A9BA9E"/><stop offset="1" stop-color="#4E5E4C"/></radialGradient></defs><circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#DCE8D0" opacity=".08"/><circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="url(#{g})"/>'
    return f'<defs><radialGradient id="{g}" cx="38%" cy="34%" r="75%"><stop offset="0" stop-color="#FFFBF2"/><stop offset=".6" stop-color="#EBD3A4"/><stop offset="1" stop-color="#A88152"/></radialGradient></defs><circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="#F3DDB0" opacity=".10"/><circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="url(#{g})"/>'

def _stars(rr, n=46):
    o=[]
    for _ in range(n):
        x=rr.uniform(0,1080); y=rr.uniform(0,1350); rad=rr.choice([.6,.8,1,1.2])
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad}" fill="#FFF1D6" opacity="{rr.uniform(.08,.30):.2f}"/>')
    for _ in range(4):
        x=rr.uniform(40,1040); y=rr.uniform(40,1310)
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#FFF1D6" opacity=".07"/><circle cx="{x:.1f}" cy="{y:.1f}" r="1.7" fill="#FFF1D6" opacity=".62"/>')
    return o

def _phase(x,y,R,illum,waxing=True,op=.9):
    """A small Moon in a given phase (illum 0..1)."""
    k=1-2*illum; rx=abs(k)*R; g=uid('ph')
    base=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R}" fill="#D8D2D0" opacity="{op}"/>'
    if illum>0.98: return base
    if waxing: d=f'M{x:.1f},{y-R:.1f} A{R},{R} 0 0 0 {x:.1f},{y+R:.1f} A{rx:.1f},{R} 0 0 {1 if illum>0.5 else 0} {x:.1f},{y-R:.1f} Z'
    else:      d=f'M{x:.1f},{y-R:.1f} A{R},{R} 0 0 1 {x:.1f},{y+R:.1f} A{rx:.1f},{R} 0 0 {0 if illum>0.5 else 1} {x:.1f},{y-R:.1f} Z'
    return base+f'<path d="{d}" fill="#0B0806" opacity=".92"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{R}" fill="none" stroke="#D8D2D0" stroke-opacity=".35" stroke-width="1"/>'

def _crescent(x,y,R,op=.5):
    m=uid('cm'); g=uid('cg')
    return (f'<defs><mask id="{m}"><circle cx="{x}" cy="{y}" r="{R}" fill="#fff"/><circle cx="{x+R*0.42:.1f}" cy="{y-R*0.12:.1f}" r="{R*0.96:.1f}" fill="#000"/></mask>'
            f'<radialGradient id="{g}" cx="30%" cy="45%" r="80%"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".7" stop-color="#DCD6D3"/><stop offset="1" stop-color="#9C969A"/></radialGradient></defs>'
            f'<circle cx="{x}" cy="{y}" r="{R*1.5:.1f}" fill="#FFF4E6" opacity=".05"/><circle cx="{x}" cy="{y}" r="{R}" fill="url(#{g})" mask="url(#{m})" opacity="{op}"/>')

THEMES=['solar','lunar','zodiac','jupiter','thread']
PHASES=[(.15,True),(.4,True),(.7,True),(1.0,True),(.7,False),(.4,False),(.15,False)]
def phase_index(illum, waxing):
    """Which of the seven phases on the lunar strip is nearest to the real Moon."""
    return min(range(7), key=lambda k: abs(PHASES[k][0]-illum)+(0 if (PHASES[k][1]==waxing or k==3) else 9))
def decor(i, seed, dense=False, theme='solar', hi_phase=None):
    """Quiet moving sky behind every slide. Five themes rotate across posts:
    solar (Sun at the top right, Venus and Mars, Jupiter and the Moon at the bottom left),
    lunar (the Moon's phases down the left edge, a crescent at the top right),
    zodiac (a slowly turning zodiac wheel at the top left, Saturn at the bottom right),
    jupiter (Jupiter and its four moons at the bottom left, a crescent at the top right),
    thread (Sutram's thread with five pearls sweeping through two corners).
    Planets and pearls move a few degrees on each slide, so they seem to turn as you swipe."""
    r=random.Random(seed*131+7); rr=random.Random(seed*977+i*31)
    o=_stars(rr, 0 if dense else 46)
    if theme=='solar':
        sx,sy=1110,-34
        o.append(f'<circle cx="{sx}" cy="{sy}" r="120" fill="#EF7A3C" opacity=".07"/><circle cx="{sx}" cy="{sy}" r="74" fill="#EF7A3C" opacity=".10"/><circle cx="{sx}" cy="{sy}" r="44" fill="#F08A4C" opacity=".30"/>')
        for R,kind,a0,step in [(112,'mercury',124,4),(190,'venus',152,-3.5),(318,'mars',108,-1.6)]:
            o.append(f'<circle cx="{sx}" cy="{sy}" r="{R}" fill="none" stroke="{GOLD}" stroke-opacity=".15" stroke-width="1.2"/>')
            a=math.radians(a0+r.uniform(-3,3)+(i-1)*step); o.append(_bead(sx+R*math.cos(a), sy+R*math.sin(a), kind, 'db'))
        cx,cy=-90,1460
        for R,kind,a0,step in [(330,'moon',-60,4.5),(520,'jupiter',-40,3.2)]:
            o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{R}" ry="{R*0.86:.0f}" fill="none" stroke="{GOLD}" stroke-opacity=".14" stroke-width="1.2"/>')
            a=math.radians(a0+r.uniform(0,4)+(i-1)*step); o.append(_bead(cx+R*math.cos(a), cy+R*0.86*math.sin(a), kind, 'db'))
    elif theme=='lunar':
        # phases down the left edge; the brightest one moves down as you swipe
        n=7
        for k in range(n):
            y=360+k*92; ill,wax=PHASES[k]
            hi=(k==hi_phase) if hi_phase is not None else (k==((i-1)%n))
            if hi: o.append(f'<circle cx="46" cy="{y}" r="22" fill="#FFF4E6" opacity=".10"/>')
            o.append(_phase(46,y,10 if hi else 8,ill,wax,.95 if hi else .55))
        o.append(f'<line x1="46" y1="330" x2="46" y2="{360+6*92+30}" stroke="{GOLD}" stroke-opacity=".12" stroke-width="1"/>')
        # a large faint crescent peeking in at the top right
        o.append(_crescent(1000,92,70,.55))
    elif theme=='zodiac':
        cx,cy,R=-110,-110,430; rot=(i-1)*4+r.uniform(0,30)
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{GOLD}" stroke-opacity=".26" stroke-width="1.3"/><circle cx="{cx}" cy="{cy}" r="{R-46}" fill="none" stroke="{GOLD}" stroke-opacity=".16" stroke-width="1"/>')
        ab=['ARI','TAU','GEM','CAN','LEO','VIR','LIB','SCO','SAG','CAP','AQU','PIS']
        for k in range(12):
            a=math.radians(k*30+rot); x1,y1=cx+R*math.cos(a),cy+R*math.sin(a); x2,y2=cx+(R-46)*math.cos(a),cy+(R-46)*math.sin(a)
            o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{GOLD}" stroke-opacity=".28" stroke-width="1.2"/>')
            am=math.radians(k*30+15+rot); lx,ly=cx+(R-23)*math.cos(am),cy+(R-23)*math.sin(am)
            if 0<lx<1080 and 0<ly<1350: o.append(f'<text x="{lx:.1f}" y="{ly+5:.1f}" text-anchor="middle" font-family="EB Garamond" font-size="15" letter-spacing="2" fill="{GOLD}" fill-opacity=".55" transform="rotate({k*30+15+rot+90:.1f} {lx:.1f} {ly:.1f})">{ab[k]}</text>')
        # Saturn with its ring at the bottom right
        sx,sy=1000+(i-1)*-6,1236
        g=uid('sat')
        o.append(f'<defs><radialGradient id="{g}" cx="38%" cy="34%" r="75%"><stop offset="0" stop-color="#F3E3C0"/><stop offset=".6" stop-color="#CDB07E"/><stop offset="1" stop-color="#7E6640"/></radialGradient></defs><circle cx="{sx}" cy="{sy}" r="34" fill="#E8D3A8" opacity=".07"/><ellipse cx="{sx}" cy="{sy}" rx="30" ry="8" fill="none" stroke="#D9C49A" stroke-opacity=".55" stroke-width="2" transform="rotate(-18 {sx} {sy})"/><circle cx="{sx}" cy="{sy}" r="13" fill="url(#{g})"/><path d="M{sx-29},{sy+9} A30,8 0 0 0 {sx+29},{sy-9}" fill="none" stroke="#D9C49A" stroke-opacity=".75" stroke-width="2" transform="rotate(-18 {sx} {sy})"/>')
    elif theme=='jupiter':
        jx,jy=118,1236
        o.append(f'<line x1="20" y1="{jy}" x2="380" y2="{jy}" stroke="{GOLD}" stroke-opacity=".12" stroke-width="1"/>')
        g=uid('jj')
        o.append(f'<defs><radialGradient id="{g}" cx="38%" cy="32%" r="78%"><stop offset="0" stop-color="#F4E3C6"/><stop offset=".55" stop-color="#D5B285"/><stop offset="1" stop-color="#7A5536"/></radialGradient><clipPath id="{g}c"><circle cx="{jx}" cy="{jy}" r="24"/></clipPath></defs>'
                 f'<circle cx="{jx}" cy="{jy}" r="46" fill="#E0B98A" opacity=".08"/><circle cx="{jx}" cy="{jy}" r="24" fill="url(#{g})"/><g clip-path="url(#{g}c)" opacity=".5"><rect x="{jx-24}" y="{jy-10}" width="48" height="4" fill="#9C6440"/><rect x="{jx-24}" y="{jy+3}" width="48" height="6" fill="#A8744F"/><ellipse cx="{jx+8}" cy="{jy+7}" rx="5" ry="3" fill="#A0563A"/></g>')
        # the four moons shift along their line on each slide, as they really do
        for k,(base,amp,per) in enumerate([(52,40,1.0),(96,60,1.8),(150,70,3.4),(230,80,6.9)]):
            ph=(i-1)/per*math.pi*0.9+k
            mx=jx+(base*math.sin(ph) if k%2 else -base*math.sin(ph)) ; mx=jx+base*math.cos(ph)
            o.append(f'<circle cx="{mx:.1f}" cy="{jy}" r="{3.6 if k<3 else 4.2}" fill="#F2E6CC" opacity=".8"/>')
        o.append(_crescent(1000,92,60,.5))
    elif theme=='thread':
        # two sweeps of the thread, top right and bottom left, with five pearls; one pearl is lit
        arcs=[(1120,-40,520,250,24,[92,106]),(-60,1420,560,270,-14,[-72,-52,-34])]
        lit=(i-1)%5; kidx=0
        for cx,cy,rx,ry,rot,angs in arcs:
            o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{GOLD}" stroke-opacity=".20" stroke-width="1.4" transform="rotate({rot} {cx} {cy})"/>')
            for a0 in angs:
                a=math.radians(a0+(i-1)*2.5); px,py=cx+rx*math.cos(a),cy+ry*math.sin(a)
                c=math.cos(math.radians(rot)); s_=math.sin(math.radians(rot)); x=cx+(px-cx)*c-(py-cy)*s_; y=cy+(px-cx)*s_+(py-cy)*c
                on=(kidx==lit); kidx+=1
                if on: o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="20" fill="{AMBER}" opacity=".16"/>')
                o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{8 if on else 6.5}" fill="{AMBER if on else CREAM}" opacity="{.95 if on else .7}"/>')
    elif theme=='dream':
        # Inception's folding city in Sutram's colours (6 Nov): a cool dream haze above, the city hanging upside down
        # from the top edge and curling a little more on each slide, the same city upright along the bottom,
        # and two faint frames, dream inside dream, turning as you swipe
        gid=uid('dh')
        o.insert(0,f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7C9BB2" stop-opacity=".22"/><stop offset=".5" stop-color="#7C9BB2" stop-opacity="0"/></linearGradient></defs><rect width="1080" height="1350" fill="url(#{gid})"/>')
        for k,(w,h,a0,st) in enumerate([(1250,1580,-3,1.5),(960,1230,2.5,-1.1)]):
            o.append(f'<rect x="{540-w/2}" y="{675-h/2}" width="{w}" height="{h}" rx="22" fill="none" stroke="{GOLD}" stroke-opacity="{.11 if k==0 else .075}" stroke-width="1.2" transform="rotate({a0+(i-1)*st:.2f} 540 675)"/>')
        rb=random.Random(seed*53+1); blds=[]; x=-760.0
        while x<760:
            w=rb.uniform(28,74); h=rb.uniform(60,190); blds.append((x+w/2,w,h,rb.randrange(10**6))); x+=w+rb.uniform(3,12)
        R=1700-(i-1)*120; cx,cy=540,R
        for sx,w,h,ws in blds:
            if abs(sx)<250: continue   # an open street in the middle keeps the kicker clear
            a=sx/R; bx=cx+R*math.sin(a); by=cy-R*math.cos(a)
            if not (-120<bx<1200): continue
            wr=random.Random(ws)
            win=''.join(f'<rect x="{-w/2+6+c*10:.1f}" y="{10+q*16:.1f}" width="3.4" height="6" fill="#BFD3E0" opacity="{wr.uniform(.25,.6):.2f}"/>' for c in range(int((w-10)//10)) for q in range(int((h-18)//16)) if wr.random()<.2)
            o.append(f'<g transform="translate({bx:.1f} {by:.1f}) rotate({math.degrees(a):.2f})"><rect x="{-w/2:.1f}" y="-8" width="{w:.1f}" height="{h+8:.1f}" fill="#0C0A0B" stroke="#9FB8C9" stroke-opacity=".26" stroke-width="1.1"/>{win}</g>')
        for sx,w,h,ws in blds:
            x0=540+sx-w/2
            if x0>1080 or x0+w<0: continue
            hh=h*.75*(0.4 if abs(sx)<260 else 1)   # lower in the middle so the footer stays clear
            wr=random.Random(ws+1)
            win=''.join(f'<rect x="{x0+6+c*10:.1f}" y="{1350-hh+10+q*16:.1f}" width="3.4" height="6" fill="{AMBER}" opacity="{wr.uniform(.25,.6):.2f}"/>' for c in range(int((w-10)//10)) for q in range(int((hh-18)//16)) if wr.random()<.2)
            o.append(f'<rect x="{x0:.1f}" y="{1350-hh:.1f}" width="{w:.1f}" height="{hh+4:.1f}" fill="#0E0A08" stroke="{GOLD}" stroke-opacity=".32" stroke-width="1.1"/>{win}')
    return f'<svg class="decor" width="1080" height="1350">{"".join(o)}</svg>'

def theme_for(spec):
    """Pick the background theme: the spec's own choice, or one that suits the post type, so the feed keeps changing."""
    if spec.get('decor_theme') in THEMES+['dream']: return spec['decor_theme']
    k=(spec.get('kicker') or '').lower(); pid=spec['id']
    if k.startswith("today's sky"): return 'lunar'
    if 'thread' in k or 'scripture' in k: return 'thread'
    if 'sky patterns' in k: return 'solar'
    return THEMES[sum(map(ord,pid))%len(THEMES)]

def real_phase(spec):
    """On a Today's Sky post the lunar strip lights the Moon's real phase; elsewhere the lit phase moves as you swipe."""
    if isinstance(spec.get('decor_phase'),int): return spec['decor_phase']
    o=(spec['slides'][0].get('orb') or {})
    if (spec.get('kicker') or '').lower().startswith("today's sky") and o.get('kind')=='moon':
        return phase_index(o.get('illum',1.0), o.get('waxing',True))
    return None

# Sumant, 29 Oct: every post promotes asksutram.com first, then sutram.ca/newsletter, and nothing else
FOOT_URL='asksutram.com'
def page(inner,kicker,s,starfield=None,url=FOOT_URL,dec=''):
    return f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{css(s)}</style></head><body><div class="slide">{dec}{starfield or ''}{GRAIN}<div class="kick">{esc(kicker)}</div><div class="body">{inner}</div><div class="foot"><div class="w">Sutram</div><div class="u">{url}</div></div></div></body></html>'''

def render(spec_path):
    spec=json.load(open(spec_path)); pid=spec['id']; out=os.path.join(REPO,'posts',pid); os.makedirs(out,exist_ok=True)
    outs=[]
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        for i,sp in enumerate(spec['slides'],1):
            kicker=sp.get('kicker',spec.get('kicker','Sutram'))
            sf=stars(seed=i*7+len(pid)) if sp.get('stars') else ''
            dec='' if spec.get('decor') is False else decor(i, sum(map(ord,pid)), dense=bool(sp.get('stars')), theme=theme_for(spec), hi_phase=real_phase(spec))
            for s in (1,.96,.92,.88,.84,.8,.76,.72,.68):
                html=page(slide_html(sp,s),kicker,s,sf,dec=dec); fn=os.path.join(out,f'_s{i}.html'); open(fn,'w').write(html)
                pg.goto('file://'+fn); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(250)
                ov=pg.evaluate("()=>{const b=document.querySelector('.body');return b.scrollHeight-b.clientHeight}")
                if ov<=0: break
            if ov>0: print(f'  ! {pid} slide {i} still overflows by {ov}px at scale {s}')
            raw=os.path.join(out,f'_raw{i}.png'); pg.screenshot(path=raw)
            im=Image.open(raw).convert('RGB').resize((1080,1350),Image.LANCZOS)
            o=os.path.join(out,f'{pid}-{i}.jpg'); im.save(o,quality=93,optimize=True,progressive=True); outs.append(o)
            os.remove(raw); os.remove(fn)
        b.close()
    n=len(outs); cols=min(4,n); rows=(n+cols-1)//cols
    sheet=Image.new('RGB',(24+cols*384,24+rows*474),(5,4,3))
    for k,o in enumerate(outs):
        r,c=divmod(k,cols); sheet.paste(Image.open(o).resize((360,450),Image.LANCZOS),(24+c*384,24+r*474))
    sheet.save(os.path.join(out,f'{pid}-overview.jpg'),quality=88)
    print(pid,'->',n,'slides')
    return outs

if __name__=='__main__':
    for a in sys.argv[1:]: render(a)
