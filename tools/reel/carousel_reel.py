"""Turn one of Muse's carousels into a Reel.

Why: strategy v2 (plan/strategy.md, 14 Dec 2026), point 2: "Test turning one into a reel", because reels had a median
of 227 views against 30 for carousels over 16 Nov to 13 Dec; point 5: every reel's last 2 seconds show
"Free Sunday Letter: link in bio".

Usage: python3 tools/reel/carousel_reel.py <post-id>
Reads posts/<id>/<id>.json (the slides, their words and the look), <id>-1.mp4 (the moving cover) and <id>-2..N.jpg.
Writes posts/<id>/<id>-reel.mp4 (1080x1920), <id>-reel-x.mp4 (720x1280) and <id>-reel.jpg (the cover frame).

Each slide sits whole in the middle of the tall frame, over a blurred, darkened copy of itself, and holds long enough to
read (2.5 s plus words at 4.2 a second, 4.5 to 10 s) with a slow push in and a short dip at each cut. The moving cover
plays first; the end card says the Letter is free and the link is in the bio. The tanpura drone sits under it all.
Nothing in Muse's words changes: the slides are her finished slides.
"""
import json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tools')); sys.path.insert(0, HERE)
import look as L                                  # noqa: E402
from tanpura import drone                         # noqa: E402

W, H, SW, SH, FPS = 1080, 1920, 1080, 1350, 30
Y0 = (H - SH) // 2                                # 285: the slide sits in the middle
COVER_S, END_S, DIP = 5.5, 2.8, 0.35
SWIPE = (868, 1262, 140, 34)                      # x, y, w, h of the cover's "SWIPE ->" in look.footer (found at 880-995, 1271-1285)
ENC = ['-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS)]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(r.stderr[-1500:])


def hold(words):
    return max(4.5, min(10.0, 2.5 + words / 4.2))


def end_card(P, out_jpg):
    """the Letter end card, drawn with the post's own look (one 1080x1350 slide)"""
    from playwright.sync_api import sync_playwright
    inner = ('<div class="t" style="font-size:112px;max-width:900px;text-wrap:balance">Free Sunday Letter</div>'
             '<div class="rule" style="margin-top:34px"><i></i>'
             + L.flame(0, 0, 30, P["flame"]).replace("<g", '<svg width="24" height="30" viewBox="-12 -30 24 30"><g', 1)
             + '</svg><i></i></div>'
             '<div class="sub" style="margin-top:30px;font-size:60px">Link in bio</div>')
    html = L.page(P, 'Every Sunday, a letter about you', inner, seed=3)
    tmp = tempfile.mkdtemp()
    fn = os.path.join(tmp, 'end.html'); open(fn, 'w').write(html)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': SW, 'height': SH}, device_scale_factor=1)
        pg.goto('file://' + fn); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(250)
        pg.screenshot(path=out_jpg, type='jpeg', quality=92); b.close()
    shutil.rmtree(tmp, ignore_errors=True)


def segment(still, dur, out, video=None, fade_out=True):
    """one scene: the slide (or the moving cover) in the middle, over a blurred copy of the still"""
    n = int(round(dur * FPS))
    bg = (f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=28:2,'
          f'eq=brightness=-0.10:saturation=0.85,setsar=1[bg]')
    if video:   # a reel plays by itself, so the cover's "swipe" cue is lifted out (delogo fills it from around it)
        fg = (f'[1:v]trim=duration={dur},setpts=PTS-STARTPTS,scale={SW}:{SH},fps={FPS},'
              f'delogo=x={SWIPE[0]}:y={SWIPE[1]}:w={SWIPE[2]}:h={SWIPE[3]}[fg]')
        ins = ['-loop', '1', '-framerate', str(FPS), '-t', f'{dur}', '-i', still, '-i', video]
    else:   # a slow push in, 1.000 to 1.025 over the scene
        fg = (f'[1:v]scale={SW * 2}:{SH * 2},zoompan=z=\'1+0.025*on/{n}\':x=\'iw/2-(iw/zoom/2)\':y=\'ih/2-(ih/zoom/2)\':'
              f'd={n}:s={SW}x{SH}:fps={FPS}[fg]')
        ins = ['-loop', '1', '-framerate', str(FPS), '-t', f'{dur}', '-i', still, '-i', still]
    fades = f'fade=t=in:st=0:d={DIP}' + (f',fade=t=out:st={dur - DIP:.3f}:d={DIP}' if fade_out else '')
    graph = f'{bg};{fg};[bg][fg]overlay=0:{Y0}:shortest=1,{fades},format=yuv420p[v]'
    tmp = out[:-4] + '.part.mp4'
    run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', graph, '-map', '[v]', '-frames:v', str(n), *ENC, tmp])
    os.replace(tmp, out)


def main(pid):
    d = os.path.join(ROOT, 'posts', pid)
    J = json.load(open(os.path.join(d, f'{pid}.json')))
    P = L.PAL[J.get('look', 'ivory')]
    slides = J['slides']                           # [kind, text]; the first is the cover
    work = tempfile.mkdtemp()
    parts, total = [], 0.0
    # 1. the moving cover
    p = os.path.join(work, 's01.mp4')
    segment(os.path.join(d, f'{pid}-1.jpg'), COVER_S, p, video=os.path.join(d, f'{pid}-1.mp4')); parts.append(p); total += COVER_S
    # 2. her slides, each long enough to read
    for i, (kind, text) in enumerate(slides[1:], start=2):
        dur = round(hold(len((text or '').split())), 2)
        p = os.path.join(work, f's{i:02d}.mp4')
        segment(os.path.join(d, f'{pid}-{i}.jpg'), dur, p); parts.append(p); total += dur
    # 3. the Letter end card (strategy v2, point 5)
    ej = os.path.join(work, 'end.jpg'); end_card(P, ej)
    p = os.path.join(work, 's99.mp4'); segment(ej, END_S, p, fade_out=False); parts.append(p); total += END_S
    # join, then the drone under it
    lst = os.path.join(work, 'list.txt'); open(lst, 'w').write(''.join(f"file '{x}'\n" for x in parts))
    silent = os.path.join(work, 'silent.mp4')
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', silent])
    wav = os.path.join(work, 'drone.wav'); drone(total, wav)
    out = os.path.join(d, f'{pid}-reel.mp4'); tmp = out[:-4] + '.part.mp4'
    run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
         '-c:a', 'aac', '-b:a', '160k', '-af', f'afade=t=out:st={total - 1.2:.2f}:d=1.2', '-shortest', tmp])
    os.replace(tmp, out)
    # the X copy and the cover frame
    ox = os.path.join(d, f'{pid}-reel-x.mp4'); tmp = ox[:-4] + '.part.mp4'
    run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', 'scale=720:1280', *ENC, '-c:a', 'copy', tmp]); os.replace(tmp, ox)
    run(['ffmpeg', '-v', 'error', '-y', '-ss', '2.5', '-i', out, '-frames:v', '1', '-q:v', '3', os.path.join(d, f'{pid}-reel.jpg')])
    shutil.rmtree(work, ignore_errors=True)
    print(f'{pid}-reel.mp4  {total:.1f} s, {len(parts)} scenes')


if __name__ == '__main__':
    main(sys.argv[1])
