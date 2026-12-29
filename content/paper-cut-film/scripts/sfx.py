"""Synthesised effects. fx(name, options) returns a mono signal; NAMES lists them all."""
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from core import B
SR=44100;R=np.random.RandomState(2)
# ---------- effects
T=lambda d:np.arange(int(d*SR))/SR
def nz(d):return R.randn(int(d*SR))
def bp(x,lo,hi):return sosfilt(butter(2,[lo,min(hi,20000)],'band',fs=SR,output='sos'),x)
def lp(x,f):return sosfilt(butter(2,f,fs=SR,output='sos'),x)
def env(d,a,k):t=T(d);return np.minimum(t/a,1)*np.exp(-t*k)
def swp(d,f0,f1,k=1):t=T(d);f=f0+(f1-f0)*(t/d)**k;return np.sin(2*np.pi*np.cumsum(f)/SR)
def pad(*xs):
    m=max(map(len,xs));return sum(np.pad(x,(0,m-len(x))) for x in xs)
def at(x,s):return np.concatenate([np.zeros(int(s*SR)),x])
def crackle(d,rate,k=0):
    x=np.zeros(int(d*SR))
    for _ in range(int(rate*d)):
        i=R.randint(0,len(x)-300);x[i:i+300]+=R.randn(300)*np.exp(-np.arange(300)/R.uniform(12,70))*R.uniform(.2,1)
    return bp(x,900,9000)
def paper(d,lo=1200,hi=8000,rate=90,shape=.5):
    t=T(d)/d;e=np.sin(np.pi*np.clip(t,0,1)**shape)**1.5;return (bp(nz(d),lo,hi)*.5+crackle(d,rate)*1.0)*e
def tone(f,d,k,parts=((1,1),)):t=T(d);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k*(1+.4*i)) for i,(r,a) in enumerate(parts))
def bub(f=500,d=.09):t=T(d);return np.sin(2*np.pi*np.cumsum(f*(1+1.6*t/d))/SR)*np.sin(np.pi*t/d)
PEN=[69,72,76,79,81,84,88,91,93]
hz=lambda m:440*2**((m-69)/12)
def pop(p=0):f=hz(PEN[p%9]+0);return pad(swp(.07,f*.6,f*1.25)*env(.07,.002,38)*1.0,bp(nz(.02),1500,7000)*env(.02,.001,200)*.5,tone(f,.22,22)*.35)
def tap():return pad(bp(nz(.035),1400,9000)*env(.035,.001,130)*1.3,tone(230,.05,70)*.7)
def engine(d,f0=62,buzz=1.):
    t=T(d);f=f0*(1+.35*np.minimum(t/.8,1)+.02*np.sin(t*9));ph=np.cumsum(f)/SR;x=np.sign(np.sin(2*np.pi*ph))*.5+((ph*2)%1-.5);x*=.6+.4*np.sin(2*np.pi*ph*.5);return lp(x+nz(d)*.15,620*buzz)*np.sin(np.pi*np.clip(t/d,0,1))**.6
def splash(d=.75):return pad(bp(nz(d),500,7000)*env(d,.012,7),at(bp(nz(.4),1800,9000)*env(.4,.03,9)*.5,.12),*[at(bub(R.uniform(500,1300),.06)*.4,R.uniform(.12,.6)) for _ in range(7)])
def bell(f,d=2.6,k=1.5):return tone(f,d,k,((.5,.5),(1,1),(1.19,.55),(1.5,.4),(2,.5),(2.74,.25),(3.76,.15)))
def glass(f=2100,d=.7):return tone(f,d,7,((1,1),(2.32,.5),(4.25,.25),(6.6,.12)))
def cheer(d=1.5):
    t=T(d);o=np.zeros(len(t))
    for i in range(16):
        f=R.uniform(230,620)*(1+.35*np.sin(np.pi*t/d*R.uniform(.6,1.2)));ph=2*np.pi*np.cumsum(f)/SR;x=((ph/(2*np.pi))%1-.5);o+=bp(x,700,1500)+.6*bp(x,2200,3200)
    return o/5*np.sin(np.pi*np.clip(t/d,0,1))**.7+bp(nz(d),900,3500)*.08*np.sin(np.pi*t/d)
def pour(d=1.2):
    x=np.zeros(int(d*SR))
    for _ in range(70):
        s=R.uniform(0,d-.1);b=bub(R.uniform(320,520)*(1+.9*s/d),R.uniform(.03,.07));i=int(s*SR);x[i:i+len(b)]+=b*R.uniform(.2,.7)
    return x*.7+bp(nz(d),1500,5000)*.10*np.sin(np.pi*T(d)/d)
def gull():
    o=[]
    for s,d in((0,.28),(.34,.2),(.56,.2),(.78,.17)):
        t=T(d);f=1150+900*np.sin(np.pi*(t/d)**.6);ph=2*np.pi*np.cumsum(f)/SR;o.append(at((np.sin(ph)+.5*np.sin(2*ph)+.25*np.sin(3*ph))*np.sin(np.pi*t/d),s))
    return pad(*o)*.4
def fx(nm,k):
    p=k.get('p',0);d=k.get('d',1.)
    if nm=='pops':return pad(*[at(pad(tap(),pop(i)*.55),i*k.get('dtt',.035)) for i in range(k['cnt'])])
    if nm=='pop':return pop(p)
    if nm=='flip':return pad(paper(.11,1500,9000,200),at(tap()*.8,.08))
    if nm=='unfold':return pad(paper(.42,700,7000,150,.8)*1.2,at(pad(tap(),tone(130,.12,30)*.8),.36),at(tap()*.4,.47))
    if nm=='slide':return pad(paper(.36,1000,6500,50,.6),at(tap()*.45,.33))
    if nm=='sweep':
        return pad(*[at(paper(.38,500+250*i,5500+900*i,70,.6)*.9,i*.085) for i in range(4)],lp(nz(1.),420)*np.sin(np.pi*T(1.))*1.4,*[at(paper(.34,900,8000,50,1.3)*.6,.60+i*.085) for i in range(4)])
    if nm=='rattle':return pad(*[at(paper(.09,900,7000,220)*.9,i*.115) for i in range(6)])
    if nm=='snap':return pad(bp(nz(.05),900,9000)*env(.05,.0008,90)*2,tone(180,.12,34)*1.2,at(crackle(.25,120)*.7,.03))
    if nm=='whoosh':t=T(.6);return bp(nz(.6),300,2600)*np.sin(np.pi*(t/.6)**.8)**2*1.6+paper(.6,1500,8000,40)*.5
    if nm=='thud':return pad(tone(88,.25,18)*1.8,bp(nz(.06),300,2500)*env(.06,.001,60)*1.2)
    if nm=='lap':t=T(4.6);return bp(nz(4.6),250,1700)*(.5+.5*np.sin(t*2.1-1.4))**2*.55*np.sin(np.pi*t/4.6)**.5
    if nm=='gull':return gull()
    if nm=='shimmer':return pad(*[at(tone(hz(m),.8,6)*.22,i*.05) for i,m in enumerate((81,85 if 0 else 84,88,93,96))])
    if nm=='twinkle':return pad(*[at(tone(hz(PEN[(i*3)%9]+12),.5,9)*.28,i*B/6) for i in range(18)])
    if nm=='leaf':return pad(paper(.2,2500,11000,160)*.8,at(paper(.14,3000,12000,120)*.5,.1))
    if nm=='goat':
        t=T(.55);f=430*(1+.05*np.sign(np.sin(2*np.pi*13*t)))*(1-.12*t);ph=np.cumsum(f)/SR;return bp((ph%1-.5),500,2600)*(.65+.35*np.sin(2*np.pi*13*t))*np.sin(np.pi*t/.55)**.5*1.6
    if nm=='popper':return pad(bp(nz(.09),300,8000)*env(.09,.0006,50)*2.6,tone(120,.15,28)*1.6,at(crackle(1.1,70)*.55*np.linspace(1,0,int(1.1*SR)),.06),at(bp(nz(.8),3000,11000)*env(.8,.05,5)*.3,.04))
    if nm=='splash':return splash()
    if nm=='dolphin':return pad(*[at(swp(.07,2600+300*i,4200+200*i)*np.sin(np.pi*T(.07)/.07)*.35,i*.085) for i in range(5)])
    if nm=='sail':t=T(.9);return bp(nz(.9),200,1400)*np.sin(np.pi*t/.9)**2*1.2
    if nm=='bubbles':return pad(*[at(bub(R.uniform(350,1100),R.uniform(.04,.09))*R.uniform(.3,.8),R.uniform(0,1.3)) for _ in range(16)])
    if nm=='bell':return pad(bell(392)*.55,at(bell(523)*.45,B),at(bell(440)*.45,2*B))
    if nm=='engine':return engine(d)*1.0
    if nm=='scooter':return engine(d,118,2.2)*.8
    if nm=='horn':x=lambda d:sum(((T(d)*f)%1-.5) for f in(415,523))*np.minimum(1,(d-T(d))/.02).clip(0,1);return pad(lp(x(.11),2600),at(lp(x(.2),2600),.17))*.6
    if nm=='jet':t=T(d);e=np.sin(np.pi*t/d)**1.4;return (bp(nz(d),180,1300)*1.0+bp(nz(d),2400,5200)*.22)*e
    if nm=='elephant':t=T(.75);f=(330+430*np.sin(np.pi*np.minimum(t/.55,1))**.7)*(1+.025*np.sin(2*np.pi*31*t));ph=np.cumsum(f)/SR;return bp(np.tanh(3*np.sin(2*np.pi*ph)+1.5*np.sin(4*np.pi*ph)),450,3300)*np.sin(np.pi*t/.75)**.6*.75
    if nm=='paddle':return pad(bp(nz(.32),350,3800)*np.sin(np.pi*(T(.32)/.32)**.6)**2,at(bub(700,.05)*.4,.2))
    if nm=='coo':
        t=T(.32);x=np.sin(2*np.pi*np.cumsum(430+50*np.sin(np.pi*t/.32))/SR)*np.sin(np.pi*t/.32)*(.7+.3*np.sin(2*np.pi*24*t));return pad(x,at(x*.8,.36))*.6
    if nm=='roll':t=T(.9);return (lp(nz(.9),500)*1.3+crackle(.9,45)*.5)*np.sin(np.pi*t/.9)**.7
    if nm=='ting':return pad(glass(2637)*.5,at(glass(2637)*.45,.17))
    if nm=='plop':f=hz(PEN[2+p]);return pad(swp(.13,f*.9,f*.42)*env(.13,.003,16)*1.1,lp(nz(.09),900)*env(.09,.003,30)*1.6)
    if nm in('glass','cup'):return pad(glass(1950 if nm=='glass' else 1320,.4)*.5,tone(210,.07,45)*.8,tap()*.5)
    if nm=='plate':return pad(glass(980,.6)*.5,at(glass(1010,.4)*.3,.06),tone(150,.1,35))
    if nm=='clink':return pad(glass(2480,1.3)*.75,at(glass(2790,1.3)*.7,.012),glass(5200,.5)*.2)
    if nm=='cork':return pad(swp(.055,320,980)*env(.055,.001,30)*2.2,bp(nz(.05),600,5000)*env(.05,.001,70)*1.2,lp(nz(.12),350)*env(.12,.002,25))
    if nm=='pour':return pour()
    if nm=='fizz':return bp(nz(1.6),4500,15000)*env(1.6,.03,2.4)*.6+crackle(1.6,160)*.25*np.linspace(1,0,int(1.6*SR))
    if nm=='cheer':return cheer()*.8
    if nm=='spark':return pad(bp(nz(.22),2500,10000)*env(.22,.004,16)*.7,pop(4+0)*.3)
    if nm=='rumble':t=T(d);return (lp(lp(nz(d),95),95)*9+bp(nz(d),150,420)*.35)*np.sin(np.pi*t/d)**.6*(.7+.3*np.sin(t*21+3*np.sin(t*5)))
    if nm=='whirr':t=T(d);return lp(((t*96)%1-.5),500)*np.sin(np.pi*t/d)*(.7+.3*np.sin(2*np.pi*6*t))
    if nm=='step':return pad(bp(nz(.06),500,4000)*env(.06,.003,50),at(crackle(.08,150)*.6,.01))
    if nm=='cloth':return bp(nz(.45),300,2600)*np.sin(np.pi*(T(.45)/.45)**.7)**1.5*1.3
    raise KeyError(nm)
G=dict(sweep=.62,unfold=.75,pops=.55,pop=.55,flip=.5,slide=.5,lap=.42,jet=.38,engine=.42,scooter=.24,rumble=.55,cheer=.42,shimmer=.4,twinkle=.42,clink=.6,bell=.5,gull=.34,splash=.62,popper=.75,elephant=.42,horn=.35,goat=.4,whirr=.25,pour=.6,step=.42,thud=.7,glass=.55,cup=.55,plate=.55)
NAMES=sorted(set(__import__('re').findall(r"'([a-z]+)'",''.join(l.split(':')[0] for l in open(__file__).read().split('def fx(nm,k):')[1].splitlines() if 'nm==' in l or 'nm in(' in l))))
