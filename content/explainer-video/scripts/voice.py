"""script.txt -> voice.wav + timing.json (start and end of every spoken word).
Line format:  id | Caption text with *key* words | pause after, in seconds (optional)
Narrate with a built-in voice, or pass your own recording of the same script."""
import sys,json,re,os,numpy as np,soundfile as sf
from num2words import num2words
C=os.path.expanduser('~/.cache/explainer-video');SR=24000;SAY={}   # say | VWAP | vee wap
def read(p='script.txt'):
    r=[]
    for l in open(p,encoding='utf8'):
        l=l.strip()
        if not l or l[0]=='#':continue
        a=[x.strip() for x in l.split('|')]
        if a[0]=='say':SAY[a[1].lower()]=a[2];continue
        r.append(dict(id=a[0],text=a[1],pause=float(a[2]) if len(a)>2 else .38))
    assert len({x['id'] for x in r})==len(r),'every line needs its own id';return r
clean=lambda t:t.replace('*','')
def spoken(w):
    """a caption word as the plain words a voice says"""
    w=w.replace('*','').replace('’',"'").replace(',','') if re.search(r'\d',w) else w.replace('*','').replace('’',"'")
    o=[]
    for x in re.findall(r"[$£€]?\d+(?:\.\d+)?%?|[A-Za-z']+",w):
        m=re.match(r"([$£€]?)(\d+(?:\.\d+)?)(%?)$",x)
        if m:o+=re.findall(r'[a-z]+',num2words(float(m[2]) if '.' in m[2] else int(m[2])).lower());o+=['dollars'] if m[1]=='$' else ['pounds'] if m[1]=='£' else [];o+=['percent'] if m[3] else []
        else:o+=SAY.get(x.lower(),x.lower().strip("'")).split()
    return o or ['a']
def align(y,sr,words):
    """[(start,end)] per caption word. Uses forced alignment, and falls back to word length."""
    from scipy.signal import resample_poly
    n=len(y)/sr;sp=[spoken(w) for w in words]
    try:
        from pocketsphinx import Decoder,Config
        d=Decoder(Config(samprate=16000,loglevel='FATAL',bestpath=False,beam=1e-200,wbeam=1e-200,pbeam=1e-200));flat=[w for s in sp for w in s]
        if all(d.lookup_word(w) for w in flat):
            g=np.gcd(16000,int(sr));z=resample_poly(y,16000//g,int(sr)//g);r=np.random.RandomState(0);q=r.randn(4800)*.0008;z=np.r_[q,z+r.randn(len(z))*.0008,q]  # a little room tone helps the aligner
            pcm=(np.clip(z,-1,1)*32000).astype(np.int16).tobytes()
            d.set_align_text(' '.join(flat));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
            sg=[s for s in d.seg() if not s.word.startswith('<') and not s.word.startswith('[')]
            if len(sg)==len(flat):
                o=[];i=0
                for s in sp:o.append((max(0,sg[i].start_frame/100-.3),min(n,(sg[i+len(s)-1].end_frame+1)/100-.3)));i+=len(s)
                return o
    except Exception as e:print('note: word times are estimated for',' '.join(words)[:50],'|',e)
    e=np.abs(y)>.02*np.abs(y).max();a,b=np.flatnonzero(e)[[0,-1]]/sr;L=np.array([sum(len(x)+1.5 for x in s)+(2.5 if re.search(r'[,.?!]$',w) else 0) for s,w in zip(sp,words)]);c=np.r_[0,np.cumsum(L)]/L.sum()*(b-a)+a
    return list(zip(c[:-1],c[1:]))
def trim(y):
    e=np.flatnonzero(np.abs(y)>.012*np.abs(y).max());return y[max(0,e[0]-int(.03*SR)):e[-1]+int(.07*SR)]
def main(voice='af_heart',speed=1.12,recording=None,lead=.25,tail=1.6):
    L=read();out=[]
    if recording:
        y,sr=sf.read(recording);y=y.mean(1) if y.ndim>1 else y;y=y/np.abs(y).max()*.9
        ws=[w for l in L for w in clean(l['text']).split()];al=align(y,sr,ws);i=0
        for l in L:
            k=l['text'].split();a=al[i:i+len(k)];i+=len(k);out.append(dict(id=l['id'],start=a[0][0],end=a[-1][1],words=[dict(w=w.replace('*',''),key='*' in w,s=s,e=e) for w,(s,e) in zip(k,a)]))
        sf.write('voice.wav',y,sr);dur=len(y)/sr+tail
    else:
        from kokoro_onnx import Kokoro
        K=Kokoro(C+'/kokoro.onnx',C+'/voices.bin');buf=[np.zeros(int(lead*SR))];t=lead
        for l in L:
            y,sr=K.create(re.sub(r"[A-Za-z']+",lambda m:SAY.get(m[0].lower(),m[0]),clean(l['text'])),voice=voice,speed=speed,lang='en-gb' if voice[0]=='b' else 'en-us');y=trim(np.asarray(y,float).ravel());k=l['text'].split();a=align(y,SR,clean(l['text']).split())
            out.append(dict(id=l['id'],start=t,end=t+len(y)/SR,words=[dict(w=w.replace('*',''),key='*' in w,s=t+s,e=t+e) for w,(s,e) in zip(k,a)]))
            buf+=[y,np.zeros(int(l['pause']*SR))];t+=len(y)/SR+int(l['pause']*SR)/SR
        y=np.concatenate(buf);sf.write('voice.wav',y/np.abs(y).max()*.9,SR);dur=t-L[-1]['pause']+tail
    n=sum(len(l['words']) for l in out);json.dump(dict(dur=round(dur,3),lines=out),open('timing.json','w'),indent=1)
    print(f'{dur:.1f}s, {n} words, {n/(out[-1]["end"]-out[0]["start"])*60:.0f} words a minute')
if __name__=='__main__':
    import argparse;p=argparse.ArgumentParser();p.add_argument('--voice',default='af_heart');p.add_argument('--speed',type=float,default=1.12);p.add_argument('--recording');a=p.parse_args();main(a.voice,a.speed,a.recording)
