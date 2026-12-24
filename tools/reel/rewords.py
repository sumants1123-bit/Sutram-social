"""Draw a booked reel again after its words changed. Pictures, timing and soundtrack stay the same:
only the video is drawn, and the finished sound is copied over from the version already in posts/.
  python3 tools/reel/rewords.py <id> [<id> ...]"""
import sys, os, subprocess, importlib, shutil, time
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); REPO=os.path.dirname(os.path.dirname(HERE))
MOD={'are-you-your-thoughts':'are_you_your_thoughts','are-you-your-body':'are_you_your_body','purnam-adah':'bts_purnam','kena':'bts_kena','asato-ma':'bts_asato_ma','pratah-smaranam':'bts_pratah','human-astrologer':'human_astrologer'}
COVER={'human-astrologer':4.8}
def frames(ID):
    m=importlib.import_module(MOD[ID]); t=getattr(m,'TOTAL',None) or getattr(getattr(m,'C',None),'TOTAL',None) or m.A.TOTAL; return m,round(t*30)
def part(ID,a,b,out):
    import skia
    m,_=frames(ID); W,H=1080,1920
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r','30',out],stdin=subprocess.PIPE)
    for k in range(a,b):
        f=m.render(k/30); f=f.toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType) if hasattr(f,'toarray') else f
        if f.shape[2]==3: import numpy as np; f=np.dstack([f,np.full(f.shape[:2],255,np.uint8)])
        p.stdin.write(f.tobytes())
    p.stdin.close(); assert p.wait()==0
def go(ID):
    t0=time.time(); w=f'/tmp/reel/rewords/{ID}'; os.makedirs(w,exist_ok=True); _,n=frames(ID); h=n//2; out=f'{REPO}/posts/{ID}/{ID}'; run=lambda *a: subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
    P=[subprocess.Popen([sys.executable,__file__,'--part',ID,str(a),str(b),f'{w}/{i}.mp4'],stderr=subprocess.DEVNULL) for i,(a,b) in enumerate(((0,h),(h,n)))]; assert all(p.wait()==0 for p in P)
    open(f'{w}/l.txt','w').write("file '0.mp4'\nfile '1.mp4'\n"); run('-f','concat','-safe','0','-i',f'{w}/l.txt','-c','copy',f'{w}/v.mp4')
    run('-i',f'{w}/v.mp4','-i',f'{out}-1.mp4','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',f'{w}/f.mp4')
    run('-i',f'{w}/v.mp4','-i',f'{out}-x.mp4','-map','0:v','-map','1:a','-vf','scale=720:1280:flags=lanczos','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',f'{w}/x.mp4')
    shutil.copy(f'{out}-1.mp4',f'{w}/before.mp4'); shutil.move(f'{w}/f.mp4',f'{out}-1.mp4'); shutil.move(f'{w}/x.mp4',f'{out}-x.mp4'); run('-ss',str(COVER.get(ID,3.4)),'-i',f'{out}-1.mp4','-frames:v','1','-q:v','2',f'{out}-1.jpg'); print(ID,n,'frames',round(time.time()-t0),'s',flush=True)
if __name__=='__main__':
    if sys.argv[1]=='--part': part(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
    else: [go(i) for i in sys.argv[1:]]
