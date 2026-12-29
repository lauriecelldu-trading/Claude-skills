"""Place every effect at its movement, duck the music under it, master to -15 LUFS."""
from sfx import *
import soundfile as sf,subprocess
from core import DW
def mix_film(events,mus,seconds,out="final.wav",music=1.0):
    N=int((seconds+1)*SR)
    fxm=np.zeros((N,2));log=[]
    for t,nm,x,v,k in events:
        s=fx(nm,k);pk=np.abs(s).max()+1e-9;s=s/pk*G.get(nm,.55)*v*.52
        i=int(t*SR);j=max(0,-i);i=max(0,i);m=min(len(s)-j,N-i);s=s[j:j+m];q=np.linspace(0,1,m)
        if nm=='jet':pan=np.clip((.9-.65*q) if k.get('dirn')==-1 else (.55+.4*q),0,1)
        elif nm=='sweep' and k.get('d_') in('left','right'):pan=(.85-.7*q) if k.get('d_')=='left' else (.15+.7*q)
        elif nm=='scooter':pan=np.full(m,np.clip(x/DW,.1,.9))
        else:pan=np.full(m,.5+(np.clip(x/DW,0,1)-.5)*.75)
        fxm[i:i+m,0]+=s*np.cos(pan*np.pi/2)*1.3;fxm[i:i+m,1]+=s*np.sin(pan*np.pi/2)*1.3
    # small paper-theatre room
    ir=np.stack([R.randn(int(.5*SR))*np.exp(-T(.5)*13) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
    wet=np.stack([fftconvolve(fxm[:,c],ir[:,c])[:N] for c in(0,1)],1);fxm+=.16*wet
    mus=np.zeros((N,2)) if mus is None else mus/np.sqrt((mus**2).mean())*.10*music
    e=np.sqrt(np.convolve((fxm**2).sum(1),np.ones(2205)/2205,'same'));e=np.convolve(e,np.ones(4410)/4410,'same');duck=1-.32*np.clip(e/.12,0,1)
    mix=mus*duck[:,None]+fxm;mix=mix[:int(seconds*SR)];fo=int(.5*SR);mix[-fo:]*=np.linspace(1,0,fo)[:,None]
    pass
    sf.write('mix.wav',np.tanh(mix*1.15)/1.0,SR)
    subprocess.run('ffmpeg -v error -y -i mix.wav -af loudnorm=I=-15:TP=-1.5:LRA=9 -ar 48000 '+out,shell=True,check=True)
