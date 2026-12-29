"""Scene base class, text panel, paper-sheet transitions and the Film runner."""
from parts import *
import sys,json,time
class Scene:
    floor=719   # bottom of the picture area in design units (DH when there is no text panel)
    light=dict(l=(-.62,-.78),e=.95);sky='PEACH';sky2=('f3b89c','f0ab8e');wat=None;bloom=.55
    def __init__(s,T0,beats):
        s.T0=T0;s.D=beats*B;s.it=[];s.ev=[];s.rip=[];s.build()
    def sfx(s,t,n,x=360,v=1.,**k):s.ev.append((s.T0+t,n,x,v,k))
    def add(s,g,z,kind=None,t0=0,dur=.5,idle=None,sfx=None,v=1,piv=None,h=None,vis=None):
        gs=g if isinstance(g,list) else [g]
        for i,q in enumerate(gs):
            tt=t0+(i*B/6 if isinstance(g,list) else 0);pv=piv or (q.cx,q.box[3] if kind in('fold','grow') else q.cy)
            s.it.append((q,z,kind,tt,dur,idle,pv,h))
            if sfx and i%2==0:s.sfx(tt,sfx,q.cx,v)
    def fn(s,f):s.it.append(f)
    def draw(s,t):
        L.begin(*map(f,col(s.sky)))
        for it in s.it:
            if callable(it):it(t);continue
            g,z,kind,t0,dur,idle,pv,h=it;u=(t-t0)/dur
            k=dict(piv=pv)
            if idle:k.update(idle(t))
            if kind and u<=0:continue
            if kind=='pop':e=back(u);k['sx']=k.get('sx',1)*e;k['sy']=k.get('sy',1)*e;z=z+22*(1-eo(u))
            elif kind=='grow':k['sy']=k.get('sy',1)*back(u,1.3)
            elif kind=='fold':
                # stands straight up off the page, then settles flat with a little paper bounce
                k['fold']=1.45*(1-eo(u*1.0)) - (.16*math.sin(cl(u-.55,0,.9)/.9*math.pi*2)*(1-cl(u-.55,0,.9)/.9) if u>.55 else 0)
                k['fold']=max(k['fold'],0) if u<.55 else abs(k['fold'])
            elif kind=='drop':e=eo(u);k['dy']=k.get('dy',0)-(h or 260)*(1-e);z=z+60*(1-e)
            elif kind=='left':e=back(u,1.1);k['dx']=k.get('dx',0)-(h or 420)*(1-e)
            elif kind=='right':e=back(u,1.1);k['dx']=k.get('dx',0)+(h or 420)*(1-e)
            elif kind=='up':e=back(u,1.2);k['dy']=k.get('dy',0)+(h or 220)*(1-e)
            draw(g,z,**k)
    # ---- common pieces
    def skybase(s,sun=None,header=True,t0=0,skyl=True):
        if skyl:
            a=Art();a.path(scallop(86,20,6,1),s.sky2[0]);g1=a.bake();a=Art();a.path(scallop(18,16,5,4),s.sky2[1]);g2=a.bake()
        if sun:
            x,y,r=sun;ps=sunparts(x,y,r);s.sun=sun
            for i,p in enumerate(ps):
                s.add(p,-3-4*i,'pop',t0+.05+i*.09,.55,idle=(lambda t,i=i:dict(sx=1+.018*math.sin(t*2*math.pi/(2*B)-i*.8),sy=1+.018*math.sin(t*2*math.pi/(2*B)-i*.8))))
            s.sfx(t0+.08,'shimmer',x,.5)
        if skyl:
            s.add(g1,3,idle=lambda t:dict(dx=6*math.sin(t*.7)));s.add(g2,7,idle=lambda t:dict(dx=-8*math.sin(t*.6+1)))
        if header:s.fn(lambda t:[draw(g,3.4) for g in HEAD])
    def sea(s,y0,y1=None,fish=4,seed=1,beds=True,mask=None,turt=False,sz=1.,fy=None,xr=(-60,780)):
        y1=y1 or s.floor+40;R=random.Random(seed);h=y1-y0;hv=min(y1,s.floor)-y0
        a=Art();a.at(-30).rect(-40,y0,DW+80,h,'2f7fdc')
        if beds:
            def wv(y,amp,ph,c,n=7):
                d=f'M-40 {y}';st=(DW+80)/n
                for i in range(n):sg=1 if(i+ph)%2 else -1;d+=f' Q{-40+st*(i+.5)} {y+amp*sg*1.7} {-40+st*(i+1)} {y}'
                a.path(d+f' L{DW+40} {y1} L-40 {y1} Z',c)
            a.at(-26);wv(y0+hv*.30,8*sz,0,'2a72d2');a.at(-22);wv(y0+hv*.56,10*sz,1,'2464c4',6);a.at(-18);wv(y0+hv*.80,9*sz,0,'1d55b2',5)
            # coral & weed on the bed
            for i in range(5):
                x=R.uniform(10,DW-20);y=y0+hv*(.93+.05*R.random());c=R.choice(['CORAL','PINK','GOLD','GRN'])
                a.at(-15);k=sz*R.uniform(.7,1.15);a.push(x,y,k)
                if c=='GRN':
                    for q in(-10,0,10):a.line(f'M{q} 10 Q{q-9} -12 {q+3} -26 Q{q+10} -38 {q+2} -52','4f9a6a',5)
                else:
                    a.line('M0 12 L0 -14 M0 -6 Q-14 -10 -16 -28 M0 -10 Q12 -14 15 -32 M0 -14 Q-2 -26 2 -40 M-14 -20 L-24 -28 M13 -22 L23 -26',c,6)
                a.pop()
        s.add(a.bake(),0)
        F=[fishp('CORAL','CREAM','GOLD'),fishp('YEL','PLUM','GOLD',2),fishp('PINK','CREAM','MAG'),fishp('CREAM','LBLUE','LBLUE',3)]
        fl=[]
        for i in range(fish):
            q=F[(i+seed)%4];d=1 if i%2 else -1
            fl.append((q,R.uniform(0,DW+120),y0+hv*(.24+.62*((i*.618+.15*seed)%1)),R.uniform(26,52)*d,R.uniform(.8,1.15)*sz,d,R.uniform(0,6),-9+3*(i%3)))
        # a little sardine shoal
        sh=[(R.uniform(-55,55),R.uniform(-17,17)*sz,R.uniform(0,6)) for _ in range(7)] if fish>=4 else []
        tu=turtle() if turt else None
        def df(t):
            for q,x,y,v,k,d,ph,z in fl:
                X=(x+v*t+60)%(DW+120)-60;yy=y+6*math.sin(t*1.7+ph);putfish(q,X,yy,z,t,k,d,ph,rot=.10*math.cos(t*1.7+ph)*d)
            for ax,ay,ph in sh:
                X=(170+70*t+ax*sz)%(DW+120)-60;putfish(F[3],X,y0+hv*.42+ay+5*math.sin(t*2+ax*.05),-11,t*1.3,.42*sz,1,ph)
            if tu:put(tu,(DW-100-34*t)%(DW+140)-70,y0+hv*.62+8*math.sin(t*1.2),-9,sx=-.95,sy=.95*(1+.05*math.sin(t*3)),rot=.12*math.sin(t*1.2))
        s.fn(df)
        s.mask=mask or Art().rect(-40,y0,DW+80,h,'BLUE').bake()
        s.fn(lambda t:(L.water_begin(),draw(s.mask,0,mode=1)))
        s.wat=dict(h=y0,d=30)
    def squig(s,ys,z=1.5,t0=.3,c='LBLUE'):
        for i,(x,y,n) in enumerate(ys):
            d=f'M{x} {y}'
            for j in range(n):d+=f' Q{x+j*28+7} {y-9} {x+j*28+14} {y} Q{x+j*28+21} {y+9} {x+j*28+28} {y}'
            g=Art().line(d,c,5).bake();s.add(g,z,'left' if i%2 else 'right',t0+i*.05,.6,h=90,idle=lambda t,i=i:dict(dx=7*math.sin(t*1.5+i*1.3),dy=2*math.sin(t*2.2+i)))
    def puffs(s,x,y,n=3,k=1,z=14,rise=110):
        g=puff()
        def d(t):
            for i in range(n):
                u=((t/2.8+i/n)%1);put(g,x+18*k*math.sin(u*5+i*2),y-rise*u,z+6*u,sx=k*(.35+.85*u),sy=k*(.35+.85*u),op=.92*(1-u)**.6*cl(u*8))
        s.fn(d)
    def splash(s,x,y,t0,n=9,k=1,col_='LBLUE'):
        g=proto(lambda a:a.path('M0 -9 Q7 2 0 7 Q-7 2 0 -9 Z',col_));w=proto(lambda a:a.circ(0,0,4,'WHITE'));R=random.Random(int(x+t0*100))
        pr=[(R.uniform(-90,90)*k,R.uniform(-230,-120)*k,R.uniform(.7,1.4)*k) for _ in range(n)]
        def d(t):
            u=t-t0
            if 0<u<.8:
                for i,(vx,vy,q) in enumerate(pr):
                    yy=vy*u+330*u*u*k
                    if yy<6:put(w if i%3==0 else g,x+vx*u,y+yy,10+20*math.sin(min(1,u*1.6)*math.pi),sx=q,sy=q,rot=math.atan2(vx,-(vy+660*u))*.8)
        s.fn(d);s.rip.append((x,y,t0,1.6*k))
    def confetti(s,t0,x,y,n=70,seed=3,vy=(-620,-260),vx=(-300,300),z=30):
        R=random.Random(seed);gs=[proto(lambda a,c=c:a.rect(-7,-4,14,8,c)) for c in('CREAM','YEL','RED','PINK','BLUE')]+[proto(lambda a,c=c:a.circ(0,0,5,c)) for c in('RED','GOLD')]
        ps=[(R.choice(gs),R.uniform(*vx),R.uniform(*vy),R.uniform(-7,7),R.uniform(0,6),R.uniform(.8,1.5),R.uniform(0,30)) for _ in range(n)]
        def d(t):
            u=t-t0
            if u<=0:return
            for g,a,b,w,p,k,zz in ps:
                dr=(1-math.exp(-2.2*u))/2.2;X=x+a*1.75*dr+16*math.sin(u*4+p);Y=y+b*dr+95*u*(1-math.exp(-1.6*u))
                if Y<DH+32:put(g,X,Y,z+zz*(.5+.5*math.sin(u*5+p)),rot=w*u,sx=k*math.cos(u*6+p) or .1,sy=k,foldx=0)
        s.fn(d)
HEAD=[]
def header(left,right,cap=24,c='DK'):
    """Optional strip shown at the top of every scene whose skybase(header=True)."""
    HEAD.clear();HEAD.extend([label(left,48,76,cap,c,dz=1.2),label(right,DW-49,76,cap,c,al='r',dz=1.2),Art().at(1).rect(48,88,DW-96,3.6,c).bake()])
def shade(sc,t,extra=None):
    q=sc.light;a=math.atan2(q['l'][1],q['l'][0])+.16*math.sin(t*.4+sc.T0*.1)
    lx,ly=lit(math.cos(a),math.sin(a),q['e'],q.get('sun',(1,.95,.86)),q.get('amb',(.42,.36,.33)),q.get('amb2',(.24,.24,.34)))
    if sc.wat:
        rp=[(x*S,y*S,t-t0,v) for x,y,t0,v in sc.rip if 0<t-t0<2.5][:16];r=fa(*[v for p in rp for v in p]) if rp else fa(0);L.ripples(r,len(rp))
        w=sc.wat;L.water(f(t+3),f(w['h']*S),f(w['d']*S),f(lx),f(ly),f(q['e']),fa(*[s*.74 for s in q.get('sun',(1,.95,.86))]),fa(*w.get('tint',(.012,.15,.62))),f(getattr(sc,'sun',(360,0,0))[0]*S),f(w.get('amp',1)))
    return out(sc.bloom)
def mksheets(cols=('PLUM','PINK','RED','GOLD')):
    V=[];Hh=[]
    for i,c in enumerate(cols):
        def wv(n,amp,ph,hor):
            L_=[];st=(DW+580 if hor else DH+412)/n;b=-240 if hor else -230
            for q in range(n+1):L_.append((b+st*q,amp*(1 if(q+ph)%2 else -1)))
            return L_
        a=Art(.6);w=wv(5+i%2,34,i,True)
        d=f'M{w[0][0]} {-160+w[0][1]}'
        for (x0,y0),(x1,y1) in zip(w,w[1:]):d+=f' C{(x0+x1)/2} {-160+y0} {(x0+x1)/2} {-160+y1} {x1} {-160+y1}'
        r=list(reversed(w));d+=f' L{r[0][0]} {DH+162+r[0][1]}'
        for (x0,y0),(x1,y1) in zip(r,r[1:]):d+=f' C{(x0+x1)/2} {DH+162+y0} {(x0+x1)/2} {DH+162+y1} {x1} {DH+162+y1}'
        a.path(d+' Z',c);V.append(a.bake())
        a=Art(.6);w=wv(6+i%2,30,i,False);d=f'M{-150+w[0][1]} {w[0][0]}'
        for (x0,y0),(x1,y1) in zip(w,w[1:]):d+=f' C{-150+y0} {(x0+x1)/2} {-150+y1} {(x0+x1)/2} {-150+y1} {x1}'
        r=list(reversed(w));d+=f' L{DW+160+r[0][1]} {r[0][0]}'
        for (x0,y0),(x1,y1) in zip(r,r[1:]):d+=f' C{DW+160+y0} {(x0+x1)/2} {DW+160+y1} {(x0+x1)/2} {DW+160+y1} {x1}'
        a.path(d+' Z',c);Hh.append(a.bake())
    return V,Hh
def sheets(SH,d,u):
    """u: seconds relative to the cut"""
    if not -.62<u<.72:return
    for i in range(4):
        if u<0:p=1-eo((u+.62-i*.085)/.40)
        else:p=-cl((u-.0-(3-i)*.085)/.42)**1.9
        if p>=1 or p<=-1:continue
        g=SH[0 if d in('up','down') else 1][i];sg=1 if d in('up','left') else -1
        k=dict(dy=(DH+392)*p*sg) if d in('up','down') else dict(dx=(DW+390)*p*sg)
        draw(g,56+9*i,**k)
class Panel:
    """Text panel under the picture: pill + date, big cut-out title whose letters fold up, subtitle, optional step timeline.
    steps: list of labels; index: current step. The marker rides from the previous step to this one."""
    def __init__(s,title,sub='',pill=None,date=None,steps=None,index=0,y=719,bg='DK',tc='YEL',ink='CREAM',marker=None,first=None):
        s.a=(title,sub,pill,date);s.steps=steps or [];s.i=index;s.y=y;s.c=(bg,tc,ink);s.first=index==0 if first is None else first;s.mk=marker
    def setup(s,T0,T1):
        s.T0=T0;s.D=T1-T0;s.ev=[];title,sub,pill,date=s.a;bg,tc,ink=s.c;y=s.y;R_=DW-48
        E=lambda t,n,x,v,**k:s.ev.append((T0+t,n,x,v,k))
        s.bg=Art().rect(-60,y,DW+120,DH-y+120,bg).bake();cap=88 if pill or date else 112;base=y+(156 if pill or date else 153)
        w=twidth(title,'anton400',capsize('anton400',cap));s.title=letters(title,49,base,cap,tc,min(w,DW-96))
        s.pill=s.date=None;x=48
        if pill:
            pw=twidth(pill,'anton400',capsize('anton400',19))+32
            s.pill=label(pill,47+pw/2,y+41,19,bg,al='c',dz=.8,extra=lambda a:a.rect(47,y+12,pw,40,tc,20));x=47+pw+14
        if date:s.date=label(date,x,y+41,19.4,ink,dz=.5)
        fit=lambda t,f_,c:min(twidth(t,f_,capsize(f_,c)),DW-96)
        s.sub=label(sub,48,y+201,19,ink,'dmsans500',w=fit(sub,'dmsans500',19),dz=.5) if sub else None
        n=len(s.steps);s.n=n
        if n:
            s.X=[90+(DW-180)*i/max(1,n-1) for i in range(n)];a=Art();a.rect(77,y+279,DW-154,28,tc,14);s.bar=a.bake()
            a=Art();a.at(.4);[a.text(str(l),s.X[i],y+357,17,ink,'dmsans500','c') for i,l in enumerate(s.steps)];s.lab=a.bake()
            s.num=[[label(str(i+1),s.X[i],y+330.5,12.4,c,'dmsans700','c',dz=.5) for i in range(n)] for c in(ink,bg)]
            s.dot=proto(lambda a:a.circ(0,0,13.4,tc));s.mk=s.mk or scooter()
            if s.i>0 and not s.first:E(-.05,'scooter',s.X[s.i],.8,d=1.15)
        s.o=o=B/2;m=len(s.title);E(o,'pops',60+12*m,.95,cnt=m,dtt=B/6)
        if sub:E(o*2.6,'slide',250,.45)
        if pill:E(o*.5,'pop',130,.45,p=1)
    def draw(s,t):
        o=s.o;x=99 if getattr(s,"last",False) else s.D-t;ex=lambda k:eio((.30+k-x)/.26) if x<.6 else 0
        draw(s.bg,34)
        if s.pill:u=back((t-o*.5)/.4)*(1-ex(.06));draw(s.pill,37,sx=u,sy=u)
        if s.date:draw(s.date,35,dx=DW*(1-eo((t-o*.8)/.45))+DW*ex(.03))
        for i,g in enumerate(s.title):
            u=(t-o-i*B/6)/.42
            if u<=0:continue
            k=1.5*(1-eo(u))+(.22*math.sin(cl(u-.6,0,1)*math.pi)*(u<1.6));e=eio((.36+.012*i-x)/.24) if x<.7 else 0
            bt=max(0,math.sin((t/B-i*.12)*math.pi))**8 if t>B*5 else 0
            draw(g,38+1.6*bt,piv=(g.cx,g.box[3]),fold=min(1.52,k+1.52*e),dy=-1.5*bt)
        if s.sub:draw(s.sub,35,dx=-DW*(1-eo((t-o*2.6)/.5))-DW*ex(0))
        if s.n:
            r=(1-back((t-o*4)/.6,.9))*200 if s.first else 0;draw(s.bar,36.5,dy=r);draw(s.lab,34.6,dy=r)
            go=not s.first and s.i>0;px=s.X[s.i-1]+(s.X[s.i]-s.X[s.i-1])*eio(t) if go else s.X[s.i]
            put(s.dot,px,s.y+324.5+r,36.5)
            for i in range(s.n):draw(s.num[abs(px-s.X[i])<16][i],37.4 if abs(px-s.X[i])<16 else 34.6,dy=r)
            mv=math.sin(math.pi*cl(t)) if go else 0;put(s.mk,px-3,s.y+274-1.3*abs(math.sin(t*13))*(.35+mv)+r,42,rot=-.16*mv)
def scooter():
    return proto(lambda a:(a.at(-1).rect(-24,-33,12,12,'YEL',2),a.at(0).path('M-20 -6 Q-20 -18 -8 -18 L4 -16 L8 -8 L14 -8 L18 -26 L22 -26 L20 -4 L14 -3 L-20 -3 Z','RED').line('M14 -27 L22 -27','DK',2.6),a.at(1.5).rect(-9,-40,14,21,'PINK',5).line('M2 -34 L15 -26','SKIN',4),a.at(2.4).circ(0,-46,6.5,'SKIN').dome(0,-47,7.6,'YEL'),a.at(1.5).circ(-13,-.5,4.6,'CREAM').circ(16,-.5,4.6,'CREAM')))
class Film:
    """scenes: [(SceneClass, beats, Panel|None, transition_out, full_frame)]
    transition_out: 'up','down','left','right' or None (hard cut); full_frame sheets also cover the panel.
    score(end_beat, seconds) -> samples or None."""
    def __init__(s,scenes,score=None,tail=1.4,fps=30,name='film',music=1.0,header_=None,sheet_cols=('PLUM','PINK','RED','GOLD')):
        s.sc=scenes;s.fps=fps;s.name=name;s.score=score;s.music=music;s.hd=header_;s.cols=sheet_cols;b=0;s.seq=[]
        for x in scenes:s.seq.append((b*B,(b+x[1])*B));b+=x[1]
        s.beats=b;s.total=b*B+tail;s.seq[-1]=(s.seq[-1][0],s.total)
    def build(s,only=None):
        if s.hd and not HEAD:header(*s.hd)
        r=[]
        for i,(cls,bt,pn,tr,full) in enumerate(s.sc):
            if only is not None and i not in only:r.append(None);continue
            a,b=s.seq[i];sc=cls(a,(b-a)/B)
            if pn:pn.last=i==len(s.sc)-1;pn.setup(a,b)   # the final panel stays up
            r.append((sc,pn))
        return r
    def frame(s,SC,SH,i,T):
        sc,pn=SC[i];a,b=s.seq[i];t=T-a;ph=t/(b-a)
        CAM.update(x=.13*math.sin(ph*2.4-1.2+i),y=.05*math.cos(ph*2+i),z=.00022,s=1.0 if pn else 1+.022*eio(ph))
        sc.draw(t);cx=CAM['x']
        def sw(full):
            if i>0 and s.sc[i-1][3] and bool(s.sc[i-1][4])==full:sheets(SH,s.sc[i-1][3],T-a)
            if i<len(s.sc)-1 and s.sc[i][3] and bool(s.sc[i][4])==full:sheets(SH,s.sc[i][3],T-b)
        CAM.update(x=0,y=0,z=0,s=1);sw(False);CAM.update(x=cx*.4,z=.00022)
        if pn:pn.draw(t)
        CAM.update(x=0,z=0);sw(True);return shade(sc,t)
    def events(s):
        ev=[]
        for sc,pn in s.build():ev+=sc.ev+(pn.ev if pn else [])
        for i in range(len(s.sc)-1):
            if s.sc[i][3]:ev.append((s.seq[i][1]-.58,'sweep',DW/2,1.0,dict(d_=s.sc[i][3])))
        return sorted(ev,key=lambda e:e[0])
    def stills(s,ts,out,k=.5):
        SH=mksheets(s.cols);ix=[max(i for i,q in enumerate(s.seq) if q[0]<=t+1e-6) for t in ts];SC=s.build(set(ix))
        im=np.hstack([s.frame(SC,SH,i,t) for i,t in zip(ix,ts)])[...,::-1];cv2.imwrite(out,cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA),[1,91])
    def audio(s):
        from mix import mix_film
        ev=s.events();mix_film(ev,s.score(s.beats,s.total) if s.score else None,s.total,'final.wav',s.music);print(len(ev),'effects placed')
    def render(s,ids):
        SH=mksheets(s.cols)
        for i in ids:
            SC=s.build({i});a,b=s.seq[i];f0,f1=round(a*s.fps),round(b*s.fps);tmp=f'seg{i:02d}.tmp.mp4';t0=time.time()
            p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {s.fps} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {tmp}'.split(),stdin=subprocess.PIPE)
            for q in range(f0,f1):p.stdin.write(s.frame(SC,SH,i,q/s.fps).tobytes())
            p.stdin.close()
            if p.wait():sys.exit(f'scene {i} failed to encode')
            os.rename(tmp,f'seg{i:02d}.mp4');print(f'scene {i} {type(SC[i][0]).__name__}: {f1-f0} frames in {time.time()-t0:.0f}s',flush=True)
    def join(s):
        open('list.txt','w').write(''.join(f"file 'seg{i:02d}.mp4'\n" for i in range(len(s.sc))));o=s.name+'.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-i','final.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart','-shortest',o],check=True)
        subprocess.run(['ffmpeg','-v','error','-y','-i',o,'-vf','scale=trunc(iw/3)*2:-2','-c:v','libx264','-crf','25','-maxrate','2000k','-bufsize','4000k','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',s.name+' small.mp4'],check=True);print(o,'and',s.name+' small.mp4')
    def cli(s):
        c=sys.argv[1] if len(sys.argv)>1 else 'help';me=sys.argv[0]
        if c=='info':
            for i,(x,q) in enumerate(zip(s.sc,s.seq)):print(f'{i:2d} {x[0].__name__:14s} {q[0]:6.2f} to {q[1]:6.2f}s')
        elif c=='stills':s.stills([float(x) for x in sys.argv[2].split(',')],sys.argv[3] if len(sys.argv)>3 else 'stills.jpg',float(sys.argv[4]) if len(sys.argv)>4 else .5)
        elif c=='audio':s.audio()
        elif c=='render':s.render([int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(len(s.sc)))
        elif c=='join':s.join()
        elif c=='all':
            s.audio();n=max(1,min(os.cpu_count() or 1,len(s.sc)));ps=[subprocess.Popen([sys.executable,me,'render',','.join(map(str,range(k,len(s.sc),n)))]) for k in range(n)]
            if any([p.wait() for p in ps]):sys.exit('a scene failed to render')
            s.join()
        else:print('info | stills 1.2,5 out.jpg [scale] | audio | render [0,3] | join | all')
