"""Two still drawings for the self-inquiry post on the mind (1 Dec 2026).

Sumant, Tue 1 Dec 2026 5:53 PM Toronto: a post "in a inquiry discussion question way": how a song gets stuck in your mind
"with the music, with the tone, with the voice, with the rhythm"; the mind "could store the impression as it is and rewind it
and replay it. It's like a storage memory ... You can play a cassette player"; "the same mind gives us the thoughts. Did we ever
wonder where this thought comes from? And we think these are our thoughts." "If you can add some little bit of visuals
explaining the concept, do that. The concept has to land."

groove(P, size)  a sound wave comes in from the left and runs into a ring, where it winds into a groove, like a record: what is
    heard is kept.
steps(P, size)   hear, keep, replay: sound waves, the groove, a play sign, joined by arrows.
Both are stills (no motion: he asked for "a little bit of visuals" the same afternoon he turned down two animations)."""
import math


def _wave(x0, x1, y, amp, n=420, cycles=11.0):
    pts = []
    for i in range(n + 1):
        u = i / n; x = x0 + (x1 - x0) * u
        env = (math.sin(math.pi * min(1, u * 1.15)) ** .8) * (.55 + .45 * math.sin(2 * math.pi * u * 2.3 + .6) ** 2)
        pts.append(f'{x:.1f},{y + amp * env * math.sin(2 * math.pi * cycles * u):.1f}')
    return 'M' + ' L'.join(pts)


def _spiral(cx, cy, r0, r1, turns, start=math.pi, n=900):
    pts = []
    for i in range(n + 1):
        u = i / n; r = r0 + (r1 - r0) * u; a = start + 2 * math.pi * turns * u
        pts.append(f'{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}')
    return 'M' + ' L'.join(pts)


def groove(P, size=900):
    W, H = 900.0, 400.0; cx, cy, R = 690.0, 200.0, 168.0
    o = [f'<defs><radialGradient id="mgl"><stop offset="0" stop-color="{P["brass"]}" stop-opacity=".18"/><stop offset="1" stop-color="{P["brass"]}" stop-opacity="0"/></radialGradient></defs>',
         f'<circle cx="{cx}" cy="{cy}" r="{R + 26}" fill="url(#mgl)"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{P["card"] if P["name"] == "day" else "rgba(255,240,214,.05)"}" stroke="{P["brass"]}" stroke-width="2.2"/>',
         f'<path d="{_wave(30, cx - R + 14, cy, 70)}" fill="none" stroke="{P["terra"]}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>',
         f'<path d="M{cx - R + 14:.1f},{cy} L{cx - R + 22:.1f},{cy}" stroke="{P["terra"]}" stroke-width="3.2" stroke-linecap="round"/>',
         f'<path d="{_spiral(cx, cy, R - 22, 16, 7.5)}" fill="none" stroke="{P["terra"]}" stroke-opacity=".75" stroke-width="2.2" stroke-linecap="round"/>',
         f'<circle cx="{cx}" cy="{cy}" r="9" fill="{P["brass"]}"/>']
    h = size * H / W
    return f'<svg viewBox="0 0 {W} {H}" width="{size:.1f}" height="{h:.1f}" style="display:block;overflow:visible">{"".join(o)}</svg>'


def steps(P, size=900, labels=('hear', 'keep', 'replay')):
    W, H = 900.0, 300.0; xs = (150.0, 450.0, 750.0); cy, R = 118.0, 92.0; ink = P['terra']; o = []
    o.append(f'<defs><marker id="mar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{P["brass"]}"/></marker></defs>')
    for x in xs:
        o.append(f'<circle cx="{x}" cy="{cy}" r="{R}" fill="{P["card"] if P["name"] == "day" else "rgba(255,240,214,.05)"}" stroke="{P["brass"]}" stroke-width="2"/>')
    # hear: a small source and three arcs of sound
    x = xs[0]
    o.append(f'<circle cx="{x - 34}" cy="{cy}" r="9" fill="{ink}"/>')
    for k, r in enumerate((24, 44, 64)):
        a = math.radians(42); dx, dy = r * math.cos(a), r * math.sin(a)
        o.append(f'<path d="M{x - 34 + dx:.1f},{cy - dy:.1f} A{r},{r} 0 0 1 {x - 34 + dx:.1f},{cy + dy:.1f}" fill="none" stroke="{ink}" stroke-opacity="{1 - k * .22:.2f}" stroke-width="3.2" stroke-linecap="round"/>')
    # keep: the groove
    o.append(f'<path d="{_spiral(xs[1], cy, 64, 8, 5.2)}" fill="none" stroke="{ink}" stroke-opacity=".85" stroke-width="2.4" stroke-linecap="round"/>')
    o.append(f'<circle cx="{xs[1]}" cy="{cy}" r="6" fill="{P["brass"]}"/>')
    # replay: a play sign
    x = xs[2]
    o.append(f'<path d="M{x - 22},{cy - 34} L{x + 34},{cy} L{x - 22},{cy + 34} Z" fill="{ink}" stroke="{ink}" stroke-width="4" stroke-linejoin="round"/>')
    for a, b in ((xs[0], xs[1]), (xs[1], xs[2])):
        o.append(f'<line x1="{a + R + 12}" y1="{cy}" x2="{b - R - 14}" y2="{cy}" stroke="{P["brass"]}" stroke-width="2.4" marker-end="url(#mar)"/>')
    for x, t in zip(xs, labels):
        o.append(f'<text x="{x}" y="{cy + R + 58}" text-anchor="middle" font-family="Cormorant Garamond" font-style="italic" font-weight="600" font-size="44" fill="{P["ink"]}">{t}</text>')
    h = size * H / W
    return f'<svg viewBox="0 0 {W} {H}" width="{size:.1f}" height="{h:.1f}" style="display:block;overflow:visible">{"".join(o)}</svg>'
