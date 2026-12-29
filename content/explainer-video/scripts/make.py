"""Run inside a film folder that holds script.txt and film.js.
  make.py voice [--voice af_heart] [--speed 1.12] [--recording me.wav]
  make.py plan                     scene times and what is said
  make.py stills 1.5,6,12 out.jpg  pictures at those seconds
  make.py all                      sound, frames, finished MP4s"""
import sys,os,json,subprocess,shutil,time
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);C=os.path.expanduser('~/.cache/explainer-video')
FPS=30;W,HT=1080,1920
def page(p):
    b=p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'),args=['--allow-file-access-from-files','--force-color-profile=srgb','--hide-scrollbars']);g=b.new_page(viewport=dict(width=W,height=HT))
    err=[];g.on('pageerror',lambda e:err.append(str(e)));os.makedirs('.build',exist_ok=True);shutil.copytree(C+'/fonts','.build/fonts',dirs_exist_ok=True)
    for f in('kit.css','kit.js'):shutil.copy(f'{H}/{f}','.build/'+f)
    shutil.copy('film.js','.build/film.js')
    if os.path.isdir('media'):shutil.copytree('media','.build/media',dirs_exist_ok=True)
    open('.build/index.html','w').write('<!doctype html><meta charset=utf8><link rel=stylesheet href=kit.css><body><div id=stage></div><script>const TIMING='+open('timing.json').read()+'</script><script src=kit.js></script><script>Promise.all([document.fonts.load("700 40px Head"),document.fonts.load("30px Mono")]).then(()=>{const s=document.createElement("script");s.src="film.js";s.onload=()=>window.READY=1;s.onerror=()=>window.READY=2;document.body.append(s)})</script>')
    g.goto('file://'+os.path.abspath('.build/index.html'));g.wait_for_function('window.READY');g.wait_for_timeout(150)
    if err or not g.evaluate('!!window.renderAt'):sys.exit('film.js: '+('; '.join(err) or 'film({...}) was never called'))
    return b,g,g.context.new_cdp_session(g)
def shot(g,cdp,t):
    import base64;g.evaluate(f'renderAt({t})');return base64.b64decode(cdp.send('Page.captureScreenshot',dict(format='jpeg',quality=93,optimizeForSpeed=True))['data'])
def run(f):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b,g,c=page(p);r=f(g,c);b.close();return r
def events(g,c):json.dump(g.evaluate('EVENTS_'),open('events.json','w'));return g.evaluate('SC_')
def stills(ts,out):
    import cv2,numpy as np
    def f(g,c):return np.hstack([cv2.resize(cv2.imdecode(np.frombuffer(shot(g,c,t),np.uint8),1),(432,768),interpolation=cv2.INTER_AREA) for t in ts])
    cv2.imwrite(out,run(f))
def part(k,n,tot):
    a,b=tot*k//n,tot*(k+1)//n;tmp=f'.build/p{k}.tmp.mp4'
    def f(g,c):
        p=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -framerate {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 17 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 {tmp}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(shot(g,c,i/FPS))
        p.stdin.close()
        if p.wait():sys.exit('encoding failed')
    run(f);os.replace(tmp,f'.build/p{k}.mp4')
def main():
    a=sys.argv[1:] or ['help'];c=a[0]
    if c=='voice':sys.argv=['voice.py']+a[1:];exec(compile(open(H+'/voice.py').read(),'voice.py','exec'),{'__name__':'__main__'})
    elif c=='plan':
        L=json.load(open('timing.json'))['lines']
        for i,(s,e,ch) in enumerate(run(events)):print(f'{i:2d} {s:6.2f} to {e:6.2f}  {ch or "":10s}',' '.join(w['w'] for l in L if s<=l['start']+.01<e for w in l['words']))
    elif c=='stills':stills([float(x) for x in a[1].split(',')],a[2] if len(a)>2 else 'stills.jpg')
    elif c=='part':part(*map(int,a[1:4]))
    elif c=='all':
        import audio;t0=time.time();run(events);audio.main();tot=round(json.load(open('timing.json'))['dur']*FPS);n=max(1,min(4,os.cpu_count() or 1))
        ps=[subprocess.Popen([sys.executable,__file__,'part',str(k),str(n),str(tot)]) for k in range(n)]
        if any([p.wait() for p in ps]):sys.exit('a part failed to render')
        open('.build/l.txt','w').write(''.join(f"file 'p{k}.mp4'\n" for k in range(n)));o=(a[1] if len(a)>1 else os.path.basename(os.getcwd()))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','.build/l.txt','-i','final.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',o+'.mp4'],check=True);print(o+'.mp4',f'{tot/FPS:.1f}s, made in {time.time()-t0:.0f}s')
    else:print(__doc__)
main()
