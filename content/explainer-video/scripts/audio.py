"""Voice first, soft music about 22 dB under it, and a small sound on every movement. Mastered to -14 LUFS."""
import json,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=44100;R=np.random.RandomState(3);T=lambda d:np.arange(int(d*SR))/SR
nz=lambda d:R.randn(int(d*SR));bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);lp=lambda x,f:sosfilt(butter(2,f,fs=SR,output='sos'),x)
env=lambda d,a,k:np.minimum(T(d)/a,1)*np.exp(-T(d)*k);hz=lambda m:440*2**((m-69)/12)
def swp(d,a,b):return np.sin(2*np.pi*np.cumsum(a+(b-a)*T(d)/d)/SR)
def pad(*x):m=max(map(len,x));return sum(np.pad(i,(0,m-len(i))) for i in x)
at=lambda x,s:np.r_[np.zeros(int(s*SR)),x];PEN=[72,74,76,79,81,84,86,88]
def tone(f,d,k,h=((1,1),(2,.25),(3,.08))):return sum(a*np.sin(2*np.pi*f*r*T(d))*np.exp(-T(d)*k*r**.6) for r,a in h)
def fx(n,p=0):
    f=hz(PEN[p%8])
    if n=='pop':return pad(swp(.06,f*.55,f*1.1)*env(.06,.002,40),tone(f,.16,30)*.3,bp(nz(.012),2000,8000)*.2)
    if n=='soft':return bp(nz(.22),500,2600)*np.sin(np.pi*T(.22)/.22)**2+at(tone(hz(67),.15,30)*.25,.08)[:int(.22*SR)]
    if n=='tick':return pad(tone(f*1.0,.05,90),bp(nz(.01),2500,9000)*.5)
    if n=='key':return pad(bp(nz(.022),1800,7000)*env(.022,.001,160),tone(260+R.rand()*80,.03,110)*.4)
    if n in('whoosh','swish'):d=.36 if n=='whoosh' else .28;t=T(d)/d;return pad(bp(nz(d),350,2200)*np.sin(np.pi*t**.7)**2,bp(nz(d),2200,7000)*np.sin(np.pi*t**.9)**4*.35)
    if n=='stamp':return pad(tone(74,.28,17)*1.6,bp(nz(.05),250,3500)*env(.05,.0008,70)*1.4,at(bp(nz(.12),900,4000)*env(.12,.01,30)*.25,.05))
    if n=='thud':return pad(tone(105,.2,24)*1.3,bp(nz(.04),300,3000)*env(.04,.001,80))
    if n=='draw':return bp(nz(.4),1500,5200)*np.sin(np.pi*T(.4)/.4)*(.6+.4*np.sin(T(.4)*70))
    if n=='grow':return swp(.45,180,420)*np.sin(np.pi*T(.45)/.45)*.7+bp(nz(.45),600,2500)*np.sin(np.pi*T(.45)/.45)*.2
    if n=='ring':return pad(tone(hz(64),1.1,3.4)*.8,tone(hz(71),1.1,4)*.5,bp(nz(.7),300,1500)*np.sin(np.pi*T(.7)/.7)**2*.5)
    if n=='ding':return pad(tone(hz(84),1.0,5),at(tone(hz(88),1.0,5)*.9,.09))
    if n=='down':return pad(swp(.3,330,190)*env(.3,.01,9),at(tone(110,.15,25)*.5,.02))
    raise KeyError(n+' is not a sound')
G=dict(pop=.42,soft=.3,tick=.22,key=.16,whoosh=.34,swish=.3,stamp=.75,thud=.55,draw=.18,grow=.3,ring=.4,ding=.42,down=.4)
def bed(n,bpm=98,prog=((57,60,64,67),(53,57,60,64),(48,55,60,64),(55,59,62,67)),lift=()):
    """quiet plucked loop: two bars a chord, light bass, brushed clicks"""
    y=np.zeros((n+SR*3,2));b=60/bpm;k=0;t=0
    def put(s,t,pan,v):i=int(t*SR);y[i:i+len(s),0]+=s*v*(1-pan);y[i:i+len(s),1]+=s*v*pan
    while t*SR<n:
        c=prog[(k//8)%len(prog)];s=k%8
        if s in(0,3,6):put(lp(tone(hz(c[0]-12),.7,4.5,((1,1),(2,.3))),500),t,.5,.55 if s==0 else .34)
        put(tone(hz(c[(s*3)%4]+12),.7,7,((1,1),(2,.18),(4,.05))),t+(.018 if s%2 else 0),.32+.36*((s*5)%8)/8,.26 if s%2==0 else .17)
        if s==0:[put(tone(hz(m),2.4,1.3,((1,1),(2,.12)))*np.minimum(T(2.4)/.12,1),t,.5,.10) for m in c]
        if s%2:put(bp(nz(.05),5000,12000)*env(.05,.002,60),t,.6,.05)
        if s in(2,6):put(bp(nz(.09),1200,5000)*env(.09,.002,34),t,.45,.07)
        t+=b/2;k+=1
    return y[:n]
def main(music=-22,bpm=98):
    Tm=json.load(open('timing.json'));N=int(Tm['dur']*SR);v,sr=sf.read('voice.wav');v=v.mean(1) if v.ndim>1 else v;v=resample_poly(v,SR,sr)[:N];v=np.pad(v,(0,N-len(v)))
    v=sosfilt(butter(2,75,'high',fs=SR,output='sos'),v)+.18*bp(v,3000,7500);rv=np.sqrt((v[np.abs(v)>.02]**2).mean());v*=.14/rv
    # gentle levelling keeps quiet words clear
    e=np.sqrt(np.convolve(v**2,np.ones(2205)/2205,'same'))+1e-5;v*=np.clip((.14/e)**.3,.75,1.45)
    x=np.zeros((N+SR*2,2))
    for q in json.load(open('events.json')):
        s=fx(q['name'],q.get('p',0));s=s/np.abs(s).max()*G[q['name']]*q['v']*.30;i=max(0,int(q['t']*SR));s=s[:len(x)-i];p=np.clip(q['x']/1080,.1,.9)*.6+.2;x[i:i+len(s),0]+=s*np.cos(p*np.pi/2)*1.4;x[i:i+len(s),1]+=s*np.sin(p*np.pi/2)*1.4
    x=x[:N];m=bed(N,bpm);m*=.14*10**(music/20)/np.sqrt((m**2).mean());talk=np.clip(np.convolve(e/.14,np.ones(8820)/8820,'same'),0,1);m*=(1.55-.55*talk)[:,None]
    f=int(1.0*SR);m[-f:]*=np.linspace(1,0,f)[:,None];y=v[:,None]+x+m;sf.write('mix.wav',np.tanh(y*1.1),SR)
    subprocess.run('ffmpeg -v error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=7 -ar 48000 final.wav',shell=True,check=True)
if __name__=='__main__':main()
