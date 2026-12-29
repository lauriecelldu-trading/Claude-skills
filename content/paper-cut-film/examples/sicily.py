"""Worked example: a Sicily travel film. Made-up wording, so change TEXT and the panels; copy scenes or techniques from here.
Run from an empty working folder:  python3 /path/to/examples/sicily.py info"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','scripts'))
from stage import *
TEXT=dict(a='YOU’RE',b='INVITED',seal='S',title='YOU’RE INVITED',line1='Come and spend a week',line2='with us in Sicily',date='THIS SUMMER',place='Beaches, old towns and a volcano',sign='See you there',number='25')
# ================= Envelope that opens into a card
class Envelope(Scene):
    sky='PINK';wat=None;light=dict(l=(-.6,-.8),e=.9)
    def build(s):
        for i,(y,c) in enumerate(((820,'de6c90'),(930,'d25d84'))):
            s.add(Art().path(scallop(y,-26,5,i+2,False),c).bake(),3+4*i,idle=lambda t,i=i:dict(dx=8*math.sin(t*.8+i)))
        s.add(Art().path(scallop(60,22,6,3),'ef91ad').bake(),4,idle=lambda t:dict(dx=-7*math.sin(t*.7)))
        lm=lemon();s.lm=lm
        def lem(t):
            for i,(x,y,r,k) in enumerate(((80,96,0,1),(640,120,.12,1),(72,970,.05,1),(360,1024,0,.86),(648,992,-.1,1))):
                u=back((t+.25-i*.07)/.5);put(lm,x,y,16,rot=r+.09*math.sin(t*2*math.pi/(4*B)+i),sx=k*u*(-1 if i in(1,) else 1),sy=k*u)
        s.fn(lem)
        T1=letters(TEXT['a'],360,286,98,'CREAM',al='c');T2=letters(TEXT['b'],360,401,98,'YEL',al='c')
        s.sfx(.02,'pops',360,.8,cnt=7)
        def tit(t):
            out_=eio((t-3.6*B)/.45)
            if out_>=1:return
            for i,g in enumerate(T1+T2):
                u=back((t+.18-i*.035)/.4);wv=3*math.sin(t*5-i*.5)
                draw(g,10+20*out_,dy=wv-420*out_,sx=u,sy=u,rot=.02*math.sin(t*4+i))
        s.fn(tit)
        # envelope
        bk=Art().rect(78,484,564,374,'d9912f',9).bake()
        fr_=Art();fr_.at(0).poly([(78,492),(360,700),(642,492),(642,850),(634,858),(86,858),(78,850)],'YEL');fr_.at(2.5).poly([(80,856),(330,650),(360,636),(390,650),(640,856)],'fadb85');fr_=fr_.bake()
        flA=Art().path('M80 484 L640 484 L380 686 Q360 700 340 686 Z','GOLD').bake();flB=Art();flB.path('M80 484 L640 484 L380 686 Q360 700 340 686 Z','GOLD');flB.at(1).path('M104 490 L616 490 L374 676 Q360 686 346 676 Z','RED');flB=flB.bake()
        seal=Art();seal.at(0);seal.poly([(360+(66+3*math.sin(i*2.4))*math.cos(i*math.pi/16),704+(66+3*math.cos(i*1.7))*math.sin(i*math.pi/16)) for i in range(32)],'RED');seal.at(-1.5).circ(360,704,54,'FBefd8'.lower()).circ(360,704,51,'dc4522');seal.at(1.5).text(TEXT['seal'],360,732,capsize('anton400',60),'CREAM',al='c');seal=seal.bake()
        t1,t2,t3,t4=3*B,4*B,5*B,6*B
        env=lambda t:9*abs(math.sin(cl((t-1.6*B)/(1.4*B))*math.pi*4))*(t<3*B)*-1
        ea=lambda t:eio((t-6.2*B)/.6)*960
        s.card=s.mkcard()
        def back_(t):
            d=env(t)+ea(t);draw(bk,8,dy=d)
            ph=math.pi*.985*eio((t-t2)/.5)
            if ph>math.pi/2:draw(flB,10,dy=d,piv=(360,484),fold=-ph)
            s.ph=ph
        s.fn(back_)
        def card(t,front):
            r=eio((t-t3+.1)/(.95*B));g=back((t-t4)/.62,1.0);infront=t>=t4
            if front!=infront or t<t2:return
            k=.40+.10*r if not infront else .5+.5*g;y=672+(212-672)*r if not infront else 212+(544-212)*eo((t-t4)/.55)
            z=12 if not infront else 30+34*math.sin(cl((t-t4)/.62)*math.pi)
            rot=.05*math.sin(r*math.pi) if not infront else -.05*math.sin(cl((t-t4)/.62)*math.pi)
            q=t-t4
            s.drawcard(t,k,y,z,rot,q)
        s.fn(lambda t:card(t,False))
        def front(t):
            d=env(t)+ea(t);draw(fr_,20,dy=d)
            if s.ph<=math.pi/2:draw(flA,25,dy=d,piv=(360,484),fold=-s.ph)
            u=t-t1;w=.10*math.sin(t*26)*cl((t-2*B)/B)*(u<0)
            if u<0:draw(seal,29,dy=d,rot=w,sx=1+.05*abs(w)*8,sy=1+.05*abs(w)*8)
            else:draw(seal,29+60*math.sin(cl(u/.5)*math.pi/2),dy=d-330*u+1500*u*u,dx=150*u,rot=u*5,sx=1+.25*cl(u*4),sy=1+.25*cl(u*4))
        s.fn(front);s.fn(lambda t:card(t,True))
        s.sfx(1.6*B,'rattle',360,.8);s.sfx(t1,'snap',360,1);s.sfx(t2+.02,'unfold',360,1);s.sfx(t3-.1,'slide',360,1);s.sfx(t4,'whoosh',360,.9);s.sfx(t4+.5,'thud',360,.7);s.sfx(6.3*B,'slide',360,.5)
        for i in range(5):s.sfx(t4+.62+i*B/2,'pop',[360,360,360,360,360][i],.35,p=i)
        s.sfx(9*B,'lap',360,.5);s.sfx(12*B,'gull',500,.35)
    def mkcard(s):
        a=Art();a.at(0).rect(48,73,624,942,'CREAM',22);a.at(1);q=a.c
        def rr(x,y,w,h,r,c,lw):
            q.new_sub_path();q.arc(x+w-r,y+r,r,-math.pi/2,0);q.arc(x+w-r,y+h-r,r,0,math.pi/2);q.arc(x+r,y+h-r,r,math.pi/2,math.pi);q.arc(x+r,y+r,r,math.pi,1.5*math.pi);q.close_path();q.set_source_rgb(*col(c));q.set_line_width(lw);q.stroke()
        rr(68,93,584,902,12,'RED',4);a.at(-1.2)
        for x in np.linspace(82,638,42):a.circ(x,106,4,'RED').circ(x,982,4,'RED')
        for y in np.linspace(120,968,64):a.circ(82,y,4,'RED').circ(638,y,4,'RED')
        # picture window cut through the card
        a.at(-8).rect(138,653,444,199,'PEACH',14);base=a.bake()
        tx=[label(TEXT['title'],360,386,76,'RED',al='c',dz=5),label(TEXT['line1'],360,443,20.5,'DK','dmsans500','c',dz=.5),label(TEXT['line2'],360,482,20.5,'DK','dmsans500','c',dz=.5),label(TEXT['date'],360,579,64,'DK',al='c',dz=5),label(TEXT['place'],360,624,20.5,'MAG','dmsans700','c',dz=.8),label(TEXT['sign'],360,931,39,'RED','crimson600','c',dz=3)]
        sun=sunparts(360,209,74)
        v=Art();volcano(v,349,682,804,205);v.clear(lambda q:0);v=v.bake()
        tw=town(804,162,.80,[(0,46,48,'CREAM',None,0),(46,38,76,'YEL','RED',0),(84,48,42,'PINK',None,0),(132,42,62,'CREAM',None,0),(174,34,88,'RED','CREAM',0),(208,46,44,'CREAM',None,0),(254,40,70,'YEL','RED',0),(294,44,42,'PINK',None,0),(338,42,80,'CREAM','RED',0),(380,46,48,'YEL',None,0),(426,38,64,'RED',None,0)])
        def bedf(a):
            a.path('M138 804 L582 804 L582 838 Q582 852 568 852 L152 852 Q138 852 138 838 Z','BLUE')
        bed=Art();bedf(bed.at(-18));bed=bed.bake();mk=Art();bedf(mk);mk=mk.bake()
        frm=Art();frm.path('M138 667 Q138 653 152 653 L568 653 Q582 653 582 667 L582 838 Q582 852 568 852 L152 852 Q138 852 138 838 Z','CREAM');frm=None
        return dict(base=base,tx=tx,sun=sun,v=v,tw=tw,bed=bed,mk=mk,sail=sail(),fish=[fishp('CORAL','CREAM','GOLD'),fishp('YEL','PLUM','GOLD',2)])
    def drawcard(s,t,k,y,z,rot,q):
        c=s.card
        def D(g,dz=0,lx=0,ly=0,p=None,sc=1,r=0,fold=0,mode=0,op=1,sy=None):
            # nested transform: local pivot p scaled by sc, inside card transform
            p=p or (360,544);cr_,sr=math.cos(rot),math.sin(rot);ux,uy=(p[0]+lx-360)*k,(p[1]+ly-544)*k
            X=360+ux*cr_-uy*sr;Y=y+ux*sr+uy*cr_;draw(g,z+dz,dx=X-p[0],dy=Y-p[1],piv=p,sx=k*sc,sy=k*(sy if sy is not None else sc),rot=rot+r,mode=mode,fold=fold,op=op,flat=max(k,.5))
        D(c['base'])
        def pu(i):return back((q-.45-i*.10)/.45) if q>-.0 else 1
        full=q<0
        for i,g in enumerate(c['sun']):D(g,-3-3*i,p=(360,209),sc=1+.025*math.sin(t*2*math.pi/(2*B)-i*.8))
        for i,g in enumerate(c['tx']):
            hop=0 if full else math.exp(-(max(q-.62-i*B/2,0))*7)*math.sin(cl((q-.62-i*B/2)*7,0,math.pi))*.10
            D(g,1+hop*60,p=(g.cx,g.cy),sc=1+hop)
        D(c['v'],-6,p=(349,804),fold=0)
        D(c['bed'],0)
        if k>.98:
            for i in range(3):
                X=160+((40*t+i*150)%400);kk=.34;F=c['fish'][i%2];putfish(F,X,y+(822+8*(i%2)-544),z-10,t,kk,1,i*2)
            L.water_begin();D(c['mk'],0,mode=1);s.wat=dict(h=(804+y-544),d=14,amp=.55)
        else:s.wat=None
        for i,g in enumerate(c['tw']):D(g,2,p=(g.cx,804))
        bx=360+(q if q>0 else 0)*0+470-360+ -14*math.sin(t*.9)
        g=c['sail'];ux,uy=(bx-360)*k,(826+1.5*math.sin(t*3)-544)*k;put(g,360+ux*math.cos(rot)-uy*math.sin(rot),y+uy+ux*math.sin(rot),z+6,sx=.55*k,sy=.55*k,rot=rot+.05*math.sin(t*2))
        for x,yy,r,fx in((134,178,0,1),(582,190,.1,-1)):
            ux,uy=(x-360)*k,(yy-544)*k;put(s.lm,360+ux*math.cos(rot)-uy*math.sin(rot),y+uy*math.cos(rot)+ux*math.sin(rot),z+9,sx=fx*k*.95,sy=k*.95,rot=rot+r+.08*math.sin(t*2*math.pi/(4*B)+x))
def hill(a,d,c):a.path(d,c)
def tree(x,y,r,k=1,n=6,seed=1):
    R=random.Random(seed);a=Art();a.at(0).rect(x-4*k,y-r*.3,8*k,r*1.1+8,'BROWN');a.at(3).circ(x-r*.42,y-r*.2,r*.72,'DGRN').circ(x+r*.42,y-r*.25,r*.72,'DGRN').circ(x,y-r*.7,r*.8,'DGRN');a.at(6).circ(x-r*.1,y-r*.55,r*.62,'GRN');a.at(8)
    for i in range(n):an=i*2.4;a.circ(x+math.cos(an)*r*.72,y-r*.4+math.sin(an)*r*.62,r*.15+1,'YEL')
    return a.bake()
def _goat(a):
    a.at(-1).rect(-24,8,6,22,'e6d6bc',3).rect(12,8,6,22,'e6d6bc',3);a.at(0).path('M-34 -14 Q-10 -20 18 -12 Q26 0 20 14 L-26 14 Q-38 4 -34 -14 Z','CREAM').rect(-16,8,6,24,'CREAM',3).rect(4,8,6,24,'CREAM',3).path('M-34 -12 Q-46 -22 -46 -12 Q-40 -6 -32 -6 Z','CREAM')
    a.at(2.5).path('M10 -12 Q12 -34 26 -36 L44 -24 Q46 -16 36 -16 L30 -8 Q20 0 10 -4 Z','CREAM').path('M22 -34 Q14 -44 18 -52 Q24 -44 28 -36 Z','GOLD').path('M30 -34 Q34 -46 42 -48 Q40 -40 34 -32 Z','GOLD').path('M20 -30 Q8 -32 6 -24 Q14 -22 22 -26 Z','PINK').path('M34 -16 L38 -4 L30 -12 Z','SAND');a.at(4).circ(31,-27,2.4,'DK')
goat=lambda:proto(_goat)
def dolph(s,x,y,t0,k=1,span=120):
    g=dolphin()
    def d(t):
        u=(t-t0)/.95
        if 0<=u<=1:
            put(g,x+span*k*(u*2-1),y-150*k*4*u*(1-u)+16*k,16+26*math.sin(u*math.pi),sx=k,sy=k,rot=(u-.5)*1.7-.0,op=cl(min(u,1-u)*9))
    s.fn(d);s.splash(x-span*k,y+6,t0,8,k);s.splash(x+span*k,y+6,t0+.88,12,k*1.15);s.sfx(t0,'splash',x-50,.6);s.sfx(t0+.15,'dolphin',x,.4);s.sfx(t0+.9,'splash',x+60,.9)
class Sicily(Scene):
    def build(s):
        o=B*.5;s.skybase((562,204,86))
        v=Art();volcano(v,310,276,517,410);s.add(v.bake(),4,'fold',o*.6,.7);s.sfx(o*.6,'unfold',310,.9);s.puffs(310,262,4,.8)
        s.sea(516,760,fish=7,seed=2,turt=True)
        # Temple of Concordia headland
        hd=Art();hd.at(0).path('M560 522 Q600 488 690 482 L760 478 L760 530 L556 530 Z','DGRN');hd.at(4).path('M600 526 Q660 498 760 496 L760 530 L596 530 Z','GRN');s.add(hd.bake(),9,'right',o*1.4,.5,h=300)
        s.add(temple(640,492,.62),14,'fold',o*3,.6);s.sfx(o*3,'unfold',650,.8)
        s.add(town(518,45,1),10,'fold',o*2,.55,sfx='flip',v=.8)
        s.squig([(44,564,6),(266,592,6),(96,632,8),(466,646,4),(50,682,4),(254,688,8)])
        b=sail();s.fn(lambda t:put(b,545+eo((o*2-t)/-.7)*0+260*(1-back((t-o*2)/.8,1)),606+4*math.sin(t*2.3),14,rot=.06*math.sin(t*1.9)));s.sfx(o*2,'sail',560,.7)
        dolph(s,270,648,o*6,1);s.sfx(o*4,'gull',420,.5);s.sfx(.3,'lap',360,.7);s.sfx(o*11,'bubbles',300,.6)
def temple(x,base,k):
    a=Art();a.push(x,base,k);a.at(0).rect(-84,-10,168,10,'DSAND').rect(-78,-18,156,8,'SAND');a.at(-4).rect(-70,-84,140,68,'c98f4e');a.at(3)
    for i in range(6):a.path(f'M{-72+i*26.5} -18 L{-70+i*26.5} -82 L{-60+i*26.5} -82 L{-58+i*26.5} -18 Z','CREAM')
    a.at(5).rect(-80,-98,160,16,'SAND');a.at(8).poly([(-86,-98),(0,-132),(86,-98)],'CREAM');a.at(5).poly([(-54,-102),(0,-124),(54,-102)],'GOLD');a.pop();return a.bake()
def liotru(x,base,k=1):
    """Catania's elephant fountain, u Liotru"""
    a=Art();a.push(x,base,k)
    a.at(0).ell(0,-6,78,13,'DSAND').rect(-78,-20,156,14,'SAND',4);a.at(-3).ell(0,-20,68,8,'LBLUE');a.at(4).rect(-30,-62,60,44,'CREAM',2).rect(-38,-68,76,9,'SAND',2).rect(-38,-24,76,8,'SAND',2);a.at(1.5).arch(0,-28,26,26,'GOLD')
    # obelisk
    a.at(6).poly([(-9,-136),(9,-136),(5,-226),(0,-236),(-5,-226)],'CREAM');a.at(5)
    for i in range(6):a.rect(-3.4,-216+i*13,6.8,4,'DSAND')
    a.at(8).circ(0,-240,7,'GOLD').rect(-1.6,-262,3.2,18,'DK').rect(-6,-256,12,3,'DK')
    # elephant, lava stone
    a.at(8).path('M-34 -68 L-34 -104 Q-34 -134 0 -134 Q26 -136 38 -122 Q56 -120 58 -104 Q60 -92 56 -84 Q54 -74 64 -78 L68 -72 Q52 -60 46 -76 Q42 -88 40 -94 L34 -92 L34 -68 L20 -68 L20 -86 L-16 -86 L-16 -68 Z','GREY')
    a.at(11).path('M18 -128 Q4 -120 10 -100 Q22 -90 30 -104 Q32 -122 18 -128 Z','857f8a').path('M44 -92 Q54 -84 66 -92 Q56 -96 48 -98 Z','WHITE');a.at(10).circ(42,-110,2.6,'DK').path('M-14 -134 L14 -134 L18 -112 L-18 -112 Z','RED').rect(-18,-114,36,4,'GOLD').line('M-34 -112 Q-44 -104 -40 -92','GREY',4)
    a.pop();return a.bake()
def _van(a):# origin ground centre
    a.at(0).path('M-82 -58 Q-82 -72 -66 -72 L52 -72 Q72 -70 80 -40 L82 -14 Q82 -6 74 -6 L-74 -6 Q-82 -6 -82 -14 Z','CREAM');a.at(2).path('M-82 -44 L-82 -58 Q-82 -72 -66 -72 L52 -72 Q70 -70 78 -44 Z','RED')
    a.at(-3).rect(-64,-62,32,24,'DK',4).rect(-25,-62,32,24,'DK',4).rect(14,-62,30,24,'DK',4).path('M50 -62 Q62 -60 68 -38 L50 -38 Z','DK')
    a.at(-1)
    for x,c in((-48,'YEL'),(-9,'PINK'),(29,'LBLUE')):a.circ(x,-47,8.5,'SKIN').dome(x,-48,9.5,c)
    a.at(4).circ(76,-26,5,'YEL').rect(-76,-10,152,3,'DSAND')
def _bags(a):a.at(0).rect(-58,-92,36,20,'YEL',4).rect(12,-88,40,16,'PINK',4);a.at(3).rect(-20,-100,30,28,'BLUE',4);a.at(4).line('M-10 -100 Q-5 -108 0 -100','DK',3)
def _wheel(a):a.at(0).circ(0,0,13.5,'DK');a.at(2).circ(0,0,6.5,'CREAM').rect(-1.2,-6,2.4,12,'GREY')
class Catania(Scene):
    def build(s):
        o=B*.5;s.skybase((126,217,76))
        v=Art();volcano(v,498,324,516,335);s.add(v.bake(),4,'fold',o*.4,.7);s.sfx(o*.4,'unfold',500,.8);s.puffs(498,312,4,.7)
        c=cloud();s.fn(lambda t:put(c,328+9*t-10,172,12,sx=.95,sy=.95,op=1 if t>0 else 0))
        g=Art().rect(-40,515,800,60,'GRN').bake();s.add(g,8)
        dm=Art();dm.at(0).rect(20,452,62,64,'SAND').rect(6,470,90,46,'DSAND');dm.at(3).dome(51,452,25,'GREY',30).rect(46,410,10,14,'CREAM');dm.at(5).line('M51 408 L51 392 M45 398 L57 398','DK',2.6);dm.at(-2).arch(51,516,18,34,'DK').circ(51,476,7,'BLUE');s.add(dm.bake(),9,'fold',o*1,.5)
        tw=Art();tw.at(0).poly([(122,402),(142,402),(146,520),(118,520)],'SAND');tw.at(3).poly([(103,368),(161,368),(152,402),(112,402)],'DK');tw.at(5).rect(100,361,64,10,'RED',3).line('M132 360 L132 340','DK',3);tw.at(7).circ(132,334,5,'RED');s.add(tw.bake(),12,'grow',o*1.5,.5);s.sfx(o*1.5,'flip',132,.8)
        T=Art();T.at(0).rect(198,428,282,92,'CREAM');T.at(-3).rect(214,455,42,36,'BLUE',5).rect(264,455,42,36,'BLUE',5).rect(374,455,42,36,'BLUE',5).rect(424,455,42,36,'BLUE',5).arch(340,520,36,60,'DK');T.at(6).poly([(200,408),(478,408),(492,433),(186,433)],'RED');T.at(9).rect(234,370,210,37,'DK',6);T.at(11).text('CATANIA',339,399,capsize('anton400',22),'YEL',al='c')
        s.add(T.bake(),14,'fold',o*2,.6);s.sfx(o*2,'unfold',340,1)
        pT,pF=palmT(),palmF()
        def palms(t):
            for i,(x,y,k) in enumerate(((104,530,.62),(505,528,.8),(688,528,1.0))):
                u=back((t-o*3-i*B/3)/.45);put(pT,x,y,20,sx=k,sy=k*u);put(pF,x,y-0,21,sx=k*u,sy=k*u,rot=.05*math.sin(t*1.9+i))
        s.fn(palms);s.sfx(o*3,'leaf',60,.7);s.sfx(o*3+B/3,'leaf',500,.6)
        s.add(liotru(598,556,.98),22,'fold',o*4,.65);s.sfx(o*4,'unfold',600,1);s.sfx(o*5+.15,'elephant',600,.55)
        r=Art();r.at(0).rect(-40,562,800,91,'DK');
        s.add(r.bake(),17);
        ds=[Art().at(0).rect(-40+i*78,604,42,6,'CREAM').bake() for i in range(11)]
        s.fn(lambda t:[draw(d,18.5) for d in ds])
        s.add(Art().rect(-40,653,800,70,'GOLD').bake(),23)
        sg=Art();sg.at(-2).rect(602,650,7,66,'DK',2);sg.at(0).poly([(516,581),(672,581),(694,604),(672,628),(516,628)],'CREAM');sg.at(2).text('ORTIGIA',597,616,capsize('anton400',22),'DK',al='c');s.add(sg.bake(),28,'drop',o*7,.4,h=300);s.sfx(o*7+.3,'thud',600,.6)
        van,bg,wh=proto(_van),proto(_bags),proto(_wheel)
        def dv(t):
            u=t-o*4.5;x=-120+ (365*eo(u/2.0)) + max(0,u-.9)*42 if u>0 else -200;bob=1.8*abs(math.sin(t*11))
            put(bg,x-3*math.sin(t*5),629-bob*2.4-3,27,rot=.03*math.sin(t*9));put(van,x,629-bob,30,rot=-.03*(1-cl(u/2))+.008*math.sin(t*13))
            for q in(-46,44):put(wh,x+q,623,35,rot=x/13.5)
        s.fn(dv);s.sfx(o*4.5,'engine',200,.8,d=2.6);s.sfx(o*8,'horn',250,.7)
        p=plane()
        def dp(t):
            u=t/5.6;x=790-560*u;y=140+128*u**1.1;put(p,x,y,44,sx=-.95,sy=.95,rot=.02+.03*math.sin(t*2))
        s.fn(dp);s.sfx(0.05,'jet',560,.8,d=4.5,dirn=-1)
def bldg(x,w,top,c,roof=None,base=508,rows=2,cols=2,dz=0):
    a=Art();a.at(dz).rect(x,top,w,base-top,c)
    if roof:a.at(dz+3).poly([(x-8,top+2),(x+w/2,top-26),(x+w+8,top+2)],roof)
    a.at(dz-3)
    pw=w/cols
    for r in range(rows):
        for q in range(cols):a.rect(x+pw*(q+.5)-6,top+18+r*44,12,24,'DK',1)
    a.arch(x+w/2,base,20,36,'DK');a.at(dz+2)
    for r in range(rows):
        for q in range(cols):
            for m in(-1,1):a.rect(x+pw*(q+.5)-2.5+m*9.5,top+17+r*44,5,26,'BLUE')
    return a.bake()
def _gate(a):pass
class Ortigia(Scene):
    def build(s):
        o=B*.5;s.skybase((591,208,83))
        bs=[bldg(0,78,356,'PINK','BROWN'),bldg(78,71,308,'YEL',rows=3,dz=4),bldg(149,78,369,'CREAM','BROWN'),bldg(492,72,345,'CREAM',dz=2),bldg(642,90,362,'YEL'),bldg(564,78,296,'RED','BROWN',rows=3,dz=5)]
        s.add(bs,5,'fold',o*.6,.55,sfx='flip',v=.8)
        s.sea(560,760,fish=6,seed=3,sz=.85)
        # Duomo di Siracusa
        a=Art();a.at(0).rect(238,330,244,178,'CREAM').path('M282 330 Q290 300 306 262 L414 262 Q430 300 438 330 Z','CREAM')
        a.at(4)
        for x in(252,302,398,448):a.rect(x,346,20,146,'SAND').rect(x-4,346,28,8,'GOLD').rect(x-4,486,28,8,'GOLD')
        a.rect(312,262,14,68,'SAND').rect(394,262,14,68,'SAND');a.at(6).rect(230,328,260,14,'SAND').rect(286,248,148,12,'SAND');a.at(9).poly([(292,250),(360,202),(428,250)],'CREAM');a.at(6).poly([(318,240),(360,212),(402,240)],'GOLD');a.at(8).circ(264,317,8,'GOLD').circ(456,317,8,'GOLD').line('M264 308 L264 298 M456 308 L456 298','GOLD',4)
        a.at(-6).arch(360,492,58,102,'DK').arch(360,322,42,58,'BLUE');a.at(9).line('M360 200 L360 170 M349 182 L371 182','DK',5);a.at(7).rect(230,492,260,18,'SAND').rect(222,500,276,10,'CREAM')
        s.add(a.bake(),12,'fold',o*2,.75);s.sfx(o*2,'unfold',360,1.1);s.sfx(o*3.4,'bell',360,.55)
        # wall, Temple of Apollo columns
        w=Art();w.at(0).rect(-40,507,800,53,'SAND');w.at(3).rect(-40,505,800,8,'CREAM');w.at(-4)
        for i in range(11):w.arch(-46+i*73.2+20 -0,560,32,33,'GOLD')
        s.add(w.bake(),17)
        tp=Art();tp.at(0).rect(18,497,196,11,'DSAND').rect(24,488,184,10,'SAND');tp.at(3)
        for i,h in enumerate((88,88,62,30,72)):
            x=34+i*37;tp.rect(x,488-h,17,h,'DSAND').rect(x+4,488-h,3,h,'c59f66').rect(x+10,488-h,3,h,'c59f66')
            if h>60:tp.rect(x-4,488-h-8,25,9,'CREAM',2)
        tp.at(6).rect(28,382,66,12,'SAND',1);s.add(tp.bake(),21,'fold',o*4,.6);s.sfx(o*4,'unfold',110,.9)
        pT,pF=palmT(),palmF()
        def palms(t):
            for i,(x,y,k) in enumerate(((212+10,508,.92),(520,508,1.0))):
                u=back((t-o*3.5-i*B/3)/.45);put(pT,x,y,26,sx=k,sy=k*u);put(pF,x,y,27,sx=k*u,sy=k*u,rot=.05*math.sin(t*1.9+i))
        s.fn(palms);s.sfx(o*3.5,'leaf',210,.6)
        bd=bird();s.fn(lambda t:[put(bd,x+14*t,y+5*math.sin(t*2+i),14,sx=1.1,sy=1.1*(.7+.5*math.sin(t*9+i*2))) for i,(x,y) in enumerate(((90,200),(140,175),(400,160)))]);s.sfx(o*5,'gull',300,.5)
        s.squig([(22,590,4),(246,584,5),(84,641,3),(46,692,3),(300,696,5)])
        cv=Art();cv.at(0).path('M578 750 Q568 640 610 598 Q650 572 760 556 L760 760 L578 760 Z','GOLD');cv.at(5).path('M600 750 Q596 640 622 600 Q660 574 760 562 L760 760 L600 760 Z','SAND');cv.at(-8).arch(656,740,76,108,'DK');s.add(cv.bake(),24,'right',o*2.4,.55,h=260);s.sfx(o*2.4,'slide',640,.8)
        # kayak
        ky=proto(lambda a:(a.at(-1),person(a,-38,-4,'MAG','PINK','SKIN2',False),person(a,40,-4,'CREAM','LBLUE','SKIN',False),a.at(4).path('M-108 -10 Q-60 4 0 4 Q60 4 106 -20 Q80 18 10 20 Q-60 20 -108 -10 Z','RED'),a.at(5.5).line('M-78 2 Q0 14 78 -2','CREAM',3)))
        pd=proto(lambda a:(a.at(0).line('M-42 0 L42 0','DK',4.5),a.at(1).ell(-50,0,14,7,'YEL').ell(50,0,14,7,'YEL')))
        def dk(t):
            u=t-o*4;x=760-  (330*eo(u/1.6)+max(0,u-.6)*26) if u>0 else 900;y=652+3*math.sin(t*2.5);r=.04*math.sin(t*2.5+1)
            put(ky,x,y,16,sx=-1,rot=r)
            for i,q in enumerate((-40,38)):put(pd,x+q,y-28,24,rot=.75*math.sin(t*2*math.pi/(2*B)+i*.5)+.1)
        s.fn(dk)
        for i in range(4):s.rip.append((470-i*24,668,o*4+.5+i*B,1.1));s.sfx(o*4+.5+i*B,'paddle',480-i*30,.6)
        rg=proto(lambda a:(a.at(0).circ(0,6,38,'CREAM'),[a.at(1) and a._f and a.c.move_to(0,6) or (a.c.arc(0,6,38,i*math.pi/2,i*math.pi/2+.8),a.c.close_path(),a._f('RED')) for i in range(4)],a.at(-4).circ(0,6,19,'SKIN2'),a.at(4).line('M-26 -4 L-42 -30','SKIN',7).line('M26 -4 L42 -30','SKIN',7),a.at(6).circ(0,-6,16,'SKIN'),a.at(8).dome(0,-8,17,'DK').rect(-13,-8,11,7,'DK',3).rect(2,-8,11,7,'DK',3)))
        s.fn(lambda t:put(rg,190+8*math.sin(t*.9),660+4*math.sin(t*2.1)-(1-eo((t-o*3)/.5))*300,12+60*(1-eo((t-o*3)/.5)),sx=.95,sy=.95,rot=.12*math.sin(t*1.6),op=1 if t>o*3 else 0));s.splash(190,668,o*3+.45,12,.9);s.sfx(o*3+.42,'splash',190,.9);s.sfx(.3,'lap',360,.6);s.sfx(o*12,'bubbles',250,.6)
class Noto(Scene):
    sky='MINT';sky2=('aed6d4','9bcaca');light=dict(l=(-.7,-.7),e=.9,amb=(.38,.37,.36))
    def build(s):
        o=B*.5;s.skybase((108,211,69))
        c=cloud();s.fn(lambda t:put(c,556-7*t,170,12,sx=1.2,sy=1.2))
        bd=bird();s.fn(lambda t:[put(bd,x+12*t,y+4*math.sin(t*2+i),14,sx=1.1,sy=1.1*(.7+.5*math.sin(t*9+i*2))) for i,(x,y) in enumerate(((250,164),(299,148)))])
        # side palazzi + cathedral of San Nicolo
        for x0,fx in((0,0),(604,1)):
            p=Art();p.at(0).rect(x0-20 if not fx else x0,430,136,170,'e2b56a');p.at(3).rect(x0-24 if not fx else x0-4,424,144,10,'SAND');p.at(-4)
            for i in range(3):
                for j in(0,1):p.arch((x0+16+i*36) if not fx else x0+24+i*36,500+j*70,18,36,'c4853a')
            s.add(p.bake(),4,'fold',o*(1+fx*.5),.5)
        a=Art();a.at(0).rect(144,304,432,222,'GOLD').rect(293,280,134,40,'GOLD')
        a.at(5)
        for x in(249,289,411,451):a.rect(x,318,19,208,'CREAM')
        for x in(152,219,489,556):a.rect(x,411,13,115,'SAND')
        a.at(8).rect(138,294,107,13,'CREAM').rect(476,294,106,13,'CREAM').rect(233,306,254,12,'SAND').rect(233,405,254,12,'SAND').path('M147 296 Q152 262 192 260 Q232 262 237 296 Z','CREAM').path('M485 296 Q490 262 530 260 Q568 262 575 296 Z','CREAM')
        a.at(10).circ(192,256,5.6,'DK').circ(528,256,5.6,'DK');a.at(6).dome(360,283,60,'RED');a.at(9).path('M352 224 Q340 250 340 283 L350 283 Q350 250 360 224 Z','f47a52').path('M368 224 Q380 250 380 283 L370 283 Q370 250 360 224 Z','f47a52')
        a.at(11).line('M360 224 L360 192 M349 204 L371 204','DK',5)
        a.at(-6).arch(192,387,40,63,'DK').arch(528,387,40,63,'DK').arch(192,526,38,73,'DK').arch(528,526,38,73,'DK').arch(360,526,77,97,'DK').arch(360,401,62,72,'BLUE')
        for x in(313,338,363,388):a.arch(x+10,305,13,14,'DK')
        a.at(-3,.2).circ(192,362,8,'YEL').circ(528,362,8,'YEL')
        s.add(a.bake(),14,'fold',o*2,.8);s.sfx(o*2,'unfold',360,1.2);s.sfx(o*3.6,'bell',360,.6)
        for i in range(7):
            q=Art().rect(114-14.5*i,526+17.5*i,492+29*i,24,'SAND' if i%2==0 else 'CREAM').bake();s.add(q,14+2.6*i,'up',o*(1+.22*i),.45,h=90)
            s.sfx(o*(1+.22*i),'flip',200+50*i,.45)
        s.add(Art().at(0).rect(-40,650,800,90,'RED').at(2).rect(-40,646,800,9,'GOLD').bake(),33)
        pT,pF=palmT(),palmF()
        def palms(t):
            for i,(x,y,k) in enumerate(((22,656,.86),(692,656,.92))):
                u=back((t-o*3-i*B/3)/.45);put(pT,x,y,36,sx=k,sy=k*u);put(pF,x,y,37,sx=k*u,sy=k*u,rot=.05*math.sin(t*1.9+i))
        s.fn(palms);s.sfx(o*3,'leaf',60,.6)
        pg=proto(lambda a:(a.at(-1).line('M-2 12 L-3 22 M6 12 L6 22','RED',3),a.at(0).path('M-26 6 Q-14 -14 4 -12 L8 -20 Q16 -26 20 -18 L26 -16 L19 -13 Q18 10 0 14 Q-12 12 -26 6 Z','PLUM'),a.at(2).path('M-18 4 Q-6 -8 6 0 Q0 10 -18 4 Z','7c3a78').circ(15,-19,1.8,'CREAM')))
        s.fn(lambda t:[put(pg,x+16*((t*.5+i*.3)//1%2)*0+9*math.sin(t*1.1+i),y-7*abs(math.sin(t*2*math.pi/B/2+i)) ,36,rot=.14*math.sin(t*2*math.pi/B+i),sx=k*back((t-o*4-i*B/3)/.4),sy=abs(k)*back((t-o*4-i*B/3)/.4)) for i,(x,y,k) in enumerate(((330,596,1),(378,628,1),(424,580,1)))]);s.sfx(o*4.2,'coo',380,.6)
        # gelato cart
        ct_=proto(lambda a:(a.at(-1).rect(-62,-150,5,96,'CREAM').rect(58,-150,5,96,'CREAM'),a.at(0).rect(-72,-62,144,48,'PINK',8),a.at(3).rect(-78,-70,156,13,'CREAM',4),a.at(2).path('M-20 -48 L20 -48 L0 -18 Z','GOLD').circ(-9,-50,11,'CREAM').circ(10,-50,11,'MINT'),
            [a.at(6+(i%2)*3) and a.path(f'M{-84+i*24} -166 L{-60+i*24} -166 L{-60+i*24} -138 Q{-72+i*24} -124 {-84+i*24} -138 Z','RED' if i%2==0 else 'CREAM') for i in range(7)],a.at(8).path('M-84 -164 L-66 -184 L66 -184 L84 -164 Z','RED')))
        wh=proto(lambda a:(a.at(0).circ(0,0,20,'DK'),a.at(-2).circ(0,0,15,'GOLD'),a.at(1),[a.line(f'M{-14*math.cos(i*math.pi/4)} {-14*math.sin(i*math.pi/4)} L{14*math.cos(i*math.pi/4)} {14*math.sin(i*math.pi/4)}','DK',2.4) for i in range(4)],a.circ(0,0,4,'RED')))
        tubs=proto(lambda a:[(a.at(0+i%2).path(f'M{-60+i*30} -68 Q{-60+i*30} -92 {-45+i*30} -90 Q{-30+i*30} -92 {-30+i*30} -68 Z',c)) for i,c in enumerate(('MINT','CREAM','CORAL','LGRN'))])
        def cart(t):
            u=(t-o*5)/.8;x=150-330*(1-back(u,.9))
            put(tubs,x,700,37);put(ct_,x,700,39);[put(wh,x+q,697,44,rot=x/20) for q in(-46,46)]
        s.fn(cart);s.sfx(o*5,'roll',120,.8);s.sfx(o*6.4,'ting',150,.8)
        for i,(x,cs,k,r) in enumerate(((548,('YEL','PINK','CREAM'),1.06,0),(640,('LGRN','CORAL','MINT'),.74,.13),(464,('PINK','SAND','c9805a'),.74,-.13))):
            g=cone(cs);s.fn(lambda t,g=g,x=x,k=k,r=r,i=i:put(g,x,712,46-5*(i>0)+50*(1-eo((t-o*(6+i))/.4)),sx=k,sy=k*(1+.10*math.exp(-max(0,t-o*(6+i)-.3)*6)*math.sin(max(0,t-o*(6+i)-.3)*22)),dx_=0) if 0 else (put(g,x,712-420*(1-eo((t-o*(6+i))/.4)),46-5*(i>0)+40*(1-eo((t-o*(6+i))/.4)),sx=k*(1-.1*sq(t,o*(6+i)+.32)),sy=k*(1+.14*sq(t,o*(6+i)+.32)),rot=r+.03*math.sin(t*2.2+i)) if t>o*(6+i) else None))
            s.sfx(o*(6+i)+.3,'plop',x,.9 if i==0 else .7,p=i)
def sq(t,t0):
    u=t-t0;return 0 if u<0 else -math.exp(-u*6)*math.cos(u*24)
class Taormina(Scene):
    sky='SALMON';sky2=('ee9d92','e88d86');bloom=.8;light=dict(l=(.35,-.94),e=.72,sun=(1.04,.90,.78),amb=(.44,.33,.30),amb2=(.26,.22,.36))
    def build(s):
        o=B*.5;s.skybase((366,353,83))
        v=Art();volcano(v,216,288,460,222);s.add(v.bake(),4,'fold',o*.6,.7);s.sfx(o*.6,'unfold',220,.8);s.puffs(200,276,4,.7)
        s.sea(436,560,fish=3,seed=5,sz=.5)
        # Isola Bella in the bay
        ib=Art();ib.at(0).path('M372 462 Q392 436 418 432 Q446 434 464 462 Z','DGRN');ib.at(3).path('M392 462 Q410 444 428 446 Q444 448 452 462 Z','GRN');ib.at(4).rect(413,428,13,14,'CREAM').poly([(410,430),(419.5,420),(429,430)],'RED');ib.at(1).path('M366 462 Q420 456 472 462 L472 466 L366 466 Z','SAND');s.add(ib.bake(),7,'grow',o*2.4,.45)
        s.squig([(372,482,2),(400,502,3),(300,494,2)])
        def wall(xs,flip):
            a=Art();a.at(0)
            for x,w,top in xs:a.rect(x,top,w,540-top,'BROWN')
            a.at(4)
            for x,w,top in xs:a.rect(x-2,top-6,w+4,9,'RED')
            a.at(1.5);R=random.Random(4)
            for i in range(26):
                x,w,top=R.choice(xs);a.rect(x+R.uniform(4,w-20),R.uniform(top+10,530),14,5,'b5613a',1)
            return a
        a=wall([(-20,98,399),(78,78,423),(156,70,447)],0);a.at(-6)
        for x in(39,117,195):a.arch(x,540,40,68,'BLUE')
        s.add(a.bake(),12,'left',o*1.4,.6,h=300);s.sfx(o*1.4,'slide',80,.9)
        a=wall([(642,100,387),(564,78,411),(488,76,447)],1);a.at(-6)
        for x in(525,603,681):a.arch(x,540,40,68,'BLUE')
        s.add(a.bake(),12,'right',o*1.8,.6,h=300);s.sfx(o*1.8,'slide',640,.9)
        for i,(x,top) in enumerate(((237,398),(273,428),(444,412),(477,392))):
            c=Art();c.at(0).rect(x-9,top,19,542-top,'CREAM');c.at(1.5).rect(x-4,top+6,3,530-top,'DSAND').rect(x+3,top+6,3,530-top,'DSAND');c.at(3).rect(x-14,top-6,29,11,'SAND',1);s.add(c.bake(),18,'grow',o*(3+i*.5),.4);s.sfx(o*(3+i*.5),'pop',x,.6,p=i)
        cols=['SAND','GOLD','CREAM','GOLD','CREAM','GOLD','YEL'];rad=[(470,218),(404,176),(352,150),(300,126),(246,100),(190,72),(132,44)]
        for i,(c,(rx,ry)) in enumerate(zip(cols,rad)):
            q=Art();q.c.rectangle(-60,540,840,260);q.c.clip();q.ell(360,540,rx,ry,c);
            if i==0:q.rect(-60,540,840,260,c)
            s.add(q.bake(),26-3.2*i,'pop' if 0 else 'up',o*(.8+.18*i),.4,h=60)
        def bulbs(t):pass
        st=Art();st.line('M-20 122 Q180 220 366 122 M366 122 Q550 220 740 122','DK',2.6);st=st.bake();s.add(st,16)
        cs=['PINK','YEL','MAG','CREAM','RED','GOLD'];bl=[(proto(lambda a,c=c:(a.at(0).rect(-2.5,-9,5,5,'DK'),a.at(1,1.0).circ(0,0,7.4,c)))) for c in cs];
        def lights(t):
            for i in range(18):
                u=(i%9+.5)/9;x0,x1=(-20,366) if i<9 else (366,740);m=(x0+x1)/2-3;x=(1-u)**2*x0+2*u*(1-u)*m+u*u*x1;y=122+2*u*(1-u)*98
                on=cl((t-o*2-i*B/6)*8);tw=.35+.65*(.5+.5*math.sin(t*2*math.pi/(2*B)+i*2.1))
                put(bl[i%6],x,y+9,22,em=on*tw*.9,rot=.1*math.sin(t*2+i))
        s.fn(lights);s.sfx(o*2,'twinkle',360,.8)
        sp=spritz()
        def dr(t):
            for i,(x,fx) in enumerate(((286,1),(444,-1))):
                u=t-o*(4+i);cn=math.exp(-abs(t-o*8)*7)*.5
                if u>0:put(sp,x+(-1 if fx<0 else 1)*26*cn*2*0+fx*30*cn,706-460*(1-eo(u/.42)),36+40*(1-eo(u/.42)),sx=.93*fx,sy=.93*(1+.05*sq(t,o*(4+i)+.36)),rot=fx*.16*cn)
        s.fn(dr);s.sfx(o*4+.36,'glass',286,.8);s.sfx(o*5+.36,'glass',444,.8);s.sfx(o*8,'clink',360,1.1)
        bw=proto(lambda a:(a.at(0).path('M-56 0 Q-50 38 0 40 Q46 38 52 0 Z','CREAM'),a.at(1.5).line('M-44 12 Q-34 4 -24 12 Q-14 20 -4 12 Q6 4 16 12 Q26 20 36 12','BLUE',4)));ol=proto(lambda a:[a.at(i%3*2).circ(x,y,14,c).circ(x-4,y-4,3,'LGRN') for i,(x,y,c) in enumerate(((-38,-4,'GRN'),(-24,-20,'DGRN'),(-8,-6,'GRN'),(4,-24,'DGRN'),(18,-8,'GRN'),(36,-2,'DGRN')))])
        s.fn(lambda t:(put(ol,132,658,33,sx=back((t-o*6)/.4),sy=back((t-o*6)/.4)),put(bw,132,660,37,sx=back((t-o*6)/.4),sy=back((t-o*6)/.4))));s.sfx(o*6,'pop',130,.7,p=3)
        # wine carafe & glass + lemons
        bt,wg,lm=bottle(),wglass(),lemon()
        s.fn(lambda t:(put(bt,560,700,34,sx=.98,sy=.98*back((t-o*6.5)/.45)),put(wg,618,704,38,sx=.95*back((t-o*7)/.4),sy=.95*back((t-o*7)/.4)),put(lm,680,694,36,rot=1.2,sx=.62*back((t-o*7.4)/.4),sy=.62*back((t-o*7.4)/.4))));s.sfx(o*6.5,'cork',560,.8);s.sfx(o*7+.1,'pour',618,.7)
class BoatParty(Scene):
    def build(s):
        o=B*.5;s.skybase((591,221,76))
        c=cloud();s.fn(lambda t:put(c,238+7*t,176,12,sx=.95,sy=.95))
        bd=bird();s.fn(lambda t:[put(bd,x+13*t,y+4*math.sin(t*2+i),14,sx=1.1,sy=1.1*(.7+.5*math.sin(t*9+i*2))) for i,(x,y) in enumerate(((108,183),(162,156)))])
        s.sea(538,760,fish=7,seed=7,turt=False)
        # Isola Bella with its sandbar
        a=Art();a.at(0).path('M-20 540 Q20 480 100 480 Q190 484 236 540 Z','SAND');a.at(4).path('M28 488 Q40 432 90 420 Q160 404 198 460 Q206 480 200 492 Q110 478 28 488 Z','DGRN');a.at(7).path('M52 484 Q70 446 110 440 Q150 440 168 484 Q110 474 52 484 Z','GRN')
        a.at(9).rect(102,402,42,40,'CREAM');a.at(12).poly([(94,407),(123,384),(151,407)],'RED');a.at(6).arch(122,442,14,22,'DK');a.at(8).poly([(58,448),(73,400),(87,448)],'DK').poly([(162,448),(176,393),(190,448)],'DK').poly([(36,470),(46,436),(56,470)],'DK')
        s.add(a.bake(),7,'fold',o*1.2,.6);s.sfx(o*1.2,'unfold',110,.8)
        h=Art();h.at(0).path('M486 540 Q500 440 580 408 Q650 384 760 340 L760 540 Z','DGRN');h.at(5).path('M560 540 Q580 460 660 430 Q710 414 760 408 L760 540 Z','GRN');s.add(h.bake(),7,'right',o*1.5,.6,h=280);s.sfx(o*1.5,'slide',640,.8)
        s.add([house(564,410,32,46,'CREAM'),house(594,402,28,62,'YEL'),house(622,396,32,46,'PINK'),house(652,388,29,66,'RED'),house(681,382,44,48,'CREAM')],13,'fold',o*2.4,.5,sfx='flip',v=.6)
        s.squig([(34,566,4),(592,566,4),(12,628,3),(578,634,3),(152,692,5),(382,702,4)])
        y0=596
        hull=proto(lambda a:(a.at(-2).line('M-226 -62 Q-214 -120 -160 -152','DK',3).line('M196 -60 L198 -108','DK',5),a.at(0).path('M-228 -58 Q-60 -46 60 -46 Q160 -48 232 -56 Q226 0 190 30 Q176 36 100 36 L-130 32 Q-190 30 -228 -58 Z','CREAM'),a.at(4).path('M-230 -64 Q-60 -52 60 -52 Q160 -54 234 -62 L230 -36 Q160 -28 60 -28 Q-80 -30 -220 -40 Z','RED'),a.at(-3),[a.circ(-118+i*48,2,9.5,'BLUE') for i in range(5)],a.at(1).poly([(200,-108),(236,-104),(202,-84)],'PINK')))
        cake=proto(lambda a:(a.at(0).rect(-45,-92,90,38,'PINK',5),a.at(3).path('M-45 -92 L45 -92 L45 -78 Q36 -66 28 -78 Q18 -66 8 -78 Q-2 -66 -12 -78 Q-22 -66 -32 -78 Q-40 -70 -45 -78 Z','CREAM'),a.at(1).rect(-29,-122,58,32,'CREAM',4),a.at(4),[a.rect(-19+i*16,-146,7,26,'BLUE') for i in range(3)]))
        fl=proto(lambda a:a.at(0,1.4).path('M0 -14 Q8 -2 0 5 Q-8 -2 0 -14 Z','ff9a3c'))
        ps=[proto(lambda a,c=c:person(a,0,0,*c)) for c in(('DK','PINK','SKIN'),('BROWN','YEL','SKIN2'),('RED','LBLUE','SKIN'))]
        f4=proto(lambda a:a.text(TEXT['number'][0],-86,75,capsize('anton400',150),'RED'));f0=proto(lambda a:a.text(TEXT['number'][1],4,75,capsize('anton400',150),'RED'))
        ch=proto(lambda a:(a.at(0).path('M-13 0 L-13 -46 Q-13 -60 -6 -68 L-6 -88 L6 -88 L6 -68 Q13 -60 13 -46 L13 0 Z','LGRN'),a.at(2).rect(-7,-92,14,28,'GOLD',2).rect(-13,-38,26,20,'CREAM')))
        ck=proto(lambda a:a.rect(-5,-7,10,14,'SAND',3))
        def boat(t):
            u=back((t-o*1.6)/1.0,.8);X=360-560*(1-u);bob=3.5*math.sin(t*2.1);r=.035*math.sin(t*2.1+.8);cs,sn=math.cos(r),math.sin(r)
            def at(g,x,y,z,rot=0,**k):put(g,X+x*cs-y*sn,y0+bob+x*sn+y*cs,z,rot=rot+r,**k)
            bx,by=X-38+6*math.sin(t*1.1),318-10*abs(math.sin(t*math.pi/(2*B)))+400*(1-eo((t-o*3.6)/.7))
            if t>o*3.6:
                for x1,x2 in((-48,-36),(46,-30)):
                    g=s.ln;draw(g,17,dx=0) if 0 else None
                    p0=(X+x2*1.,y0+bob-88);p1=(bx+x1*1.0,by+72);n=11
                    for i in range(n):q=i/(n-1);put(s.dot,p0[0]+(p1[0]-p0[0])*q+10*math.sin(q*math.pi)*math.sin(t*2),p0[1]+(p1[1]-p0[1])*q,16)
                w=1+.03*math.sin(t*2*math.pi/(2*B));put(f4,bx,by,30,rot=.05*math.sin(t*1.7),sx=w,sy=w);put(f0,bx,by,32,rot=.05*math.sin(t*1.7+.3),sx=w,sy=w)
            j=lambda i:-13*abs(math.sin(t*math.pi/B+i*.5))*(t>o*4)
            for i,x in enumerate((-146,62,122)):at(ps[i],x,-56+j(i),13,rot=.06*math.sin(t*6+i),sx=1.05,sy=1.05)
            at(cake,-32,-0,16);
            for i in range(3):
                k=(.9+.25*math.sin(t*17+i*2))*cl((t-o*(5+i*.33))*9)
                at(fl,-32-15.5+i*16,-150,22,sx=.95*k+.001,sy=1.05*k+.001,rot=.12*math.sin(t*11+i))
            at(ch,172,-56+j(1),14,rot=-.18);at(hull,0,0,20)
            q=t-o*8
            if 0<q<1.4:put(ck,X+155-150*q,y0-140-430*q+430*q*q,40,rot=q*14)
        s.dot=proto(lambda a:a.ell(0,0,1.7,9.5,'CREAM'));s.ln=None
        s.fn(boat);s.sfx(o*1.6,'sail',250,.8);s.sfx(o*3.6,'whoosh',330,.7)
        for i in range(3):s.sfx(o*(5+i*.33),'spark',330+15*i,.6)
        s.sfx(o*4,'cheer',360,.7);s.sfx(o*8,'cork',520,1.1);s.sfx(o*8+.05,'fizz',520,.8);s.sfx(o*8,'popper',360,1);s.sfx(o*8.2,'cheer',360,1)
        for i in range(8):s.rip.append((150+i*55,640,o*1.8+i*.13,.9))
        s.confetti(o*8,360,430,100,seed=11,vy=(-820,-250),vx=(-520,520));s.confetti(o*16,500,480,50,seed=12,vy=(-700,-250));s.sfx(o*16,'popper',500,.6)
        sw=lambda c:proto(lambda a:(a.at(0).circ(0,0,15,'SKIN'),a.at(2).dome(0,-1,16,c),a.at(-1)))
        arm=proto(lambda a:a.line('M0 0 L12 -30','SKIN',8.5));s1,s2=sw('RED'),sw('YEL')
        def swm(t):
            for g,x,y,k in((s1,72+9*t,664,0),(s2,640-9*t,672,2)):
                d=1 if k==0 else -1;ph=t*2*math.pi/(2*B)+k;put(arm,x+15*d,y+4,8,sx=d,rot=.7*math.sin(ph)*d,sy=.7+.3*math.cos(ph));put(g,x,y+2*math.sin(ph),9,rot=.1*math.sin(ph))
        s.fn(swm)
        for i in range(5):s.rip.append((90+i*9,676,o*4+i*2*B,.7));s.rip.append((620-i*9,684,o*5+i*2*B,.7));s.sfx(o*5+i*2*B,'paddle',620,.35)
        s.sfx(.2,'lap',360,.6)
class Etna(Scene):
    sky='YEL';sky2=('f3c558','eeb749');light=dict(l=(-.72,-.7),e=.85,amb=(.44,.37,.28));bloom=.7
    def build(s):
        o=B*.5;s.skybase((126,223,69))
        c=cloud();s.fn(lambda t:put(c,598-8*t,192,12,sx=1.05,sy=1.05))
        s.add(Art().path('M-60 560 Q80 440 220 470 Q380 420 520 460 Q640 430 780 500 L780 760 L-60 760 Z','f0b04e').bake(),2.5,'up',o*.3,.5,h=100)
        v=Art();volcano(v,361,270,590,400);v.at(0).rect(-60,588,840,70,'PLUM');s.add(v.bake(),7,'fold',o*.6,.9);s.sfx(o*.6,'unfold',360,1.2);s.sfx(o*2,'rumble',360,1.0,d=3.4);s.puffs(360,256,6,1.25,rise=165)
        # lava runs down
        pts=[(359,412),(360,450),(372,490),(377,520),(368,556),(352,592)]
        lv=proto(lambda a:a.at(0,.35).circ(0,0,8.5,'RED'));lh=proto(lambda a:a.at(0,1.1).ell(0,0,3,8,'ffc247'))
        def pt(u):
            u=cl(u)*(len(pts)-1);i=min(int(u),len(pts)-2);q=u-i;return pts[i][0]+(pts[i+1][0]-pts[i][0])*q,pts[i][1]+(pts[i+1][1]-pts[i][1])*q
        def lava(t):
            e=eo((t-o*2.4)/1.6);n=int(44*e)
            for i in range(n):x,y=pt(i/43);put(lv,x+3*math.sin(y*.05),y,15)
            for i in range(7):
                q=((i/7+t*.16)%1)
                if q<e:x,y=pt(q);put(lh,x+3*math.sin(y*.05),y,17)
        s.fn(lava)
        # eruption sparks
        sp=proto(lambda a:a.at(0,1.3).circ(0,0,4.5,'ff8a2c'));R=random.Random(8);em=[(R.uniform(-75,75),R.uniform(-260,-130),R.uniform(0,2),R.uniform(.6,1.3)) for _ in range(26)]
        def er(t):
            for a,b,p,k in em:
                u=(t-o*2.4-p)
                if u<0:continue
                u%=1.9
                if u<1.25:put(sp,361+a*u,282+b*u+190*u*u,20,sx=k*(1-u/1.3),sy=k*(1-u/1.3))
        s.fn(er)
        # Funivia dell'Etna cable car
        s.add(Art().line('M470 760 L470 594','DK',.01).bake() if 0 else Art().line('M768 418 L486 372','DK',2.2).bake(),14,'pop',o*3,.4)
        py=Art();py.at(0).poly([(640,398),(648,398),(658,560),(630,560)],'BROWN').rect(628,394,32,6,'DK',2);s.add(py.bake(),13,'grow',o*2.8,.4)
        gd=proto(lambda a:(a.at(0).line('M0 -22 L0 0','DK',3),a.rect(-20,0,40,28,'RED',7),a.at(-2).rect(-14,5,12,11,'MINT',2).rect(2,5,12,11,'MINT',2)))
        s.fn(lambda t:[put(gd,x,372+(x-486)*46/282+22,19,rot=.05*math.sin(t*2.4+i)) for i,q in enumerate((0,.5)) for x in[ (760-(t*34+q*270)%270) ] if t>o*3.2 and x>492]);s.sfx(o*3.2,'whirr',620,.4,d=3.2)
        r=Art();r.at(0).path('M-60 600 Q60 530 200 552 Q400 624 540 604 Q660 580 780 540 L780 760 L-60 760 Z','DPLUM');s.add(r.bake(),20,'up',o*.8,.55,h=240)
        gr=Art();gr.at(0).path('M-60 660 Q160 592 330 618 Q520 668 600 656 Q680 646 780 590 L780 760 L-60 760 Z','DGRN');gr.at(5).path('M-60 700 Q200 650 380 684 Q560 720 780 670 L780 760 L-60 760 Z','357a54');s.add(gr.bake(),25,'up',o*1.1,.55,h=240);s.sfx(o*1,'slide',360,.7)
        # vineyard rows
        vy=Art();
        for i in range(6):
            x=30+i*46;y=690-abs(i-2)*3;vy.at(0).rect(x-2,y-22,4,28,'BROWN');vy.at(3).ell(x,y-22,17,9,'GRN');vy.at(4).circ(x-6,y-14,4,'PLUM').circ(x+1,y-11,4,'PLUM').circ(x+7,y-15,4,'PLUM')
        s.add(vy.bake(),32,'fold',o*3.4,.5);s.sfx(o*3.4,'leaf',150,.7)
        hk=[]
        for bag,shirt,cap in(('YEL','RED','YEL'),('CREAM','PINK','CREAM'),('RED','YEL','RED'),('MAG','LBLUE','MAG')):
            hk.append((proto(lambda a,b=bag,c=shirt,d=cap:(a.at(-1).rect(-24,-52,20,28,b,6),a.at(0).rect(-12,-50,24,34,c,8),a.at(2).circ(1,-61,12.5,'SKIN'),a.at(3.5).path(f'M-13 -62 Q-12 -76 1 -76 Q14 -76 15 -62 L25 -60 L24 -57 L-13 -58 Z',d),a.at(3).line('M4 -40 L18 -30','SKIN',5))),))
        lg=proto(lambda a:a.line('M0 0 L0 18','DK',6));st=proto(lambda a:a.line('M0 0 L3 38','DK',3.4))
        def hill_(x):return 632-26*math.exp(-((x-250)/170)**2)+ (x-250)*.02
        def walk(t):
            for i,(g,) in enumerate(hk):
                x=40+74*i+22*t-60*(1-eo(t/1.2));y=hill_(x);ph=t*2*math.pi/(2*B)+i*.8;bob=-2.5*abs(math.sin(ph))
                for d in(0,math.pi):put(lg,x,y-20+bob,29,rot=.5*math.sin(ph+d))
                put(st,x+19,y-32+bob,33,rot=.25*math.sin(ph));put(g,x,y+bob,31,rot=.03*math.sin(ph))
        s.fn(walk)
        for i in range(10):s.sfx(o*2+i*B,'step',150+i*20,.35)
        fw=proto(lambda a:(a.at(-1).path('M-18 4 Q-10 18 0 18 Q12 18 18 4 Z','GRN'),a.at(0),[a.circ(9*math.cos(i*math.pi/3),9*math.sin(i*math.pi/3)-2,6.5,'YEL') for i in range(6)],a.at(3).circ(0,-2,5.5,'RED')))
        s.fn(lambda t:[put(fw,x,y,35,sx=back((t-o*(3+i*.3))/.4),sy=back((t-o*(3+i*.3))/.4),rot=.15*math.sin(t*1.7+i)) for i,(x,y) in enumerate(((318,690),(360,704),(402,692)))])
        bt,wg,gp=bottle(),wglass(),grapes()
        def wine(t):
            u=t-o*6;
            if u>0:put(bt,582,712-430*(1-eo(u/.42)),40+30*(1-eo(u/.42)),sx=1.12,sy=1.12*(1+.05*sq(t,o*6+.36)))
            cn=math.exp(-abs(t-o*10)*7)
            for i,(x,d) in enumerate(((492,1),(660,-1))):
                k=1.12*back((t-o*(6.7+i*.5))/.4);w=t-o*9;tx=x
                m=eio((t-o*9)/.4)*(1-eio((t-o*11.2)/.5));tx=x+(577-d*29-x)*m;put(wg,tx-d*4*cn,714-30*m,42+14*m+i*1.5,sx=k,sy=k,rot=d*(.16*m+.07*cn))
            put(gp,536,694,46,sx=.8*back((t-o*7.6)/.4),sy=.8*back((t-o*7.6)/.4),rot=-.1)
        s.fn(wine);s.sfx(o*6+.34,'thud',582,.7);s.sfx(o*6.7,'cork',560,.7);s.sfx(o*7,'pour',500,.8);s.sfx(o*7.6,'pop',536,.5,p=2);s.sfx(o*10,'clink',577,1.2)
class Arrivederci(Scene):
    sky='SALMON';sky2=('ee9d92','e88d86');light=dict(l=(-.66,-.75),e=.82,sun=(1.03,.93,.82));bloom=.65
    def build(s):
        o=B*.5;s.skybase((150,236,86))
        c=cloud();s.fn(lambda t:put(c,322+7*t,172,12,sx=1.08,sy=1.08))
        v=Art();volcano(v,528,312,424,190);s.add(v.bake(),4,'fold',o*.6,.7);s.sfx(o*.6,'unfold',530,.8);s.puffs(520,300,4,.7)
        p=plane();s.fn(lambda t:put(p,420+70*t,240-24*t-3*t*t*.6,40,sx=.72,sy=.72,rot=-.30-.02*t) );s.sfx(o*2,'jet',500,.7,d=3.6,dirn=1)
        s.sea(417,570,fish=5,seed=6,sz=.6)
        s.wat['amp']=.75
        # Faraglioni of Aci Trezza
        fa1=Art();fa1.at(0).path('M196 446 Q206 398 226 372 Q238 352 250 378 Q268 404 274 446 Z','DPLUM');fa1.at(3).path('M210 446 Q220 404 234 382 Q240 404 246 446 Z','6b3568');fa1.at(0).path('M284 446 Q292 412 304 402 Q318 410 324 446 Z','DPLUM').path('M334 446 Q340 428 348 422 Q356 430 360 446 Z','DPLUM');fa1.at(5).path('M224 380 Q238 352 252 380 Q238 388 224 380 Z','GRN').path('M296 410 Q304 398 314 410 Q304 414 296 410 Z','GRN')
        s.add(fa1.bake(),8,'grow',o*1.6,.5);s.sfx(o*1.6,'pop',250,.7,p=1);s.sfx(o*1.8,'splash',250,.4)
        s.rip+=[(240,446,o*1.7,1.),(304,446,o*1.9,.8)]
        s.squig([(116,452,2),(320,462,4),(152,484,4),(530,446,3),(446,494,5)])
        bl=Art();bl.at(0).rect(-40,505,800,16,'CREAM').rect(-40,561,800,14,'SAND');bl.at(-2)
        for i in range(25):
            x=-14+i*31;bl.path(f'M{x-6} 520 Q{x-3} 532 {x-10} 546 Q{x-11} 556 {x-6} 562 L{x+6} 562 Q{x+11} 556 {x+10} 546 Q{x+3} 532 {x+6} 520 Z','CREAM')
        s.add(bl.bake(),16,'up',o*.8,.5,h=200);s.sfx(o*.8,'slide',360,.7)
        s.add(Art().rect(-40,571,800,170,'GOLD').bake(),18)
        for i,(x) in enumerate((65,655)):
            a=Art();a.at(0).rect(x-4,490,9,64,'BROWN');a.at(6).circ(x,447,48,'DGRN');a.at(9).circ(x-12,440,34,'GRN');a.at(12)
            for dx,dy in((-14,-20),(16,-20),(-26,8),(30,12),(-4,24)):a.circ(x+dx,447+dy,8.4,'YEL')
            s.add(a.bake(),22,'pop',o*(2+i*.5),.5,piv=(x,554),idle=lambda t,i=i:dict(rot=.02*math.sin(t*1.6+i)));b=Art();b.at(0).poly([(x-28,552),(x+28,552),(x+21,606),(x-21,606)],'RED');b.at(3).rect(x-34,544,68,12,'BROWN',2);s.add(b.bake(),25,'drop',o*(1.6+i*.5),.4,h=200);s.sfx(o*(2+i*.5),'leaf',x,.7)
        tb=Art();tb.at(0).path('M104 612 Q360 596 618 612 L638 740 L82 740 Z','CREAM');tb.at(1.6)
        for i in range(8):x=144+i*61.5;xb=360+(x-360)*1.09;tb.poly([(x-3,613),(x+25,613),(xb+27,740),(xb-9,740)],'RED')
        s.add(tb.bake(),28,'up',o*2.2,.5,h=190);s.sfx(o*2.2,'cloth',360,.9)
        cp=proto(lambda a:(a.at(0).ell(0,2,40,8,'LBLUE').ell(0,0,26,4,'5aa9cf'),a.at(4).path('M-24 -36 L20 -36 Q20 -4 6 -2 L-10 -2 Q-24 -4 -24 -36 Z','BLUE'),a.at(3).line('M19 -30 Q36 -32 32 -18 Q28 -10 16 -12','BLUE',5),a.at(5).ell(-2,-36,22,5,'BROWN')))
        stm=proto(lambda a:a.line('M0 0 Q-8 -10 0 -20 Q8 -30 0 -42','WHITE',4))
        pl=proto(lambda a:(a.at(0).ell(0,4,68,13,'LBLUE'),a.at(1.5).ell(0,1,58,9,'CREAM'),a.at(4).path('M-58 -2 Q-58 -26 -34 -40 Q0 -66 34 -40 Q58 -26 58 -2 Q36 -12 26 -4 Q0 -14 -26 -4 Q-38 -12 -58 -2 Z','GOLD'),a.at(6).path('M-14 -6 Q-22 -34 -10 -53 L12 -53 Q22 -34 14 -6 Q0 -12 -14 -6 Z','f5bd5c'),a.at(5).line('M-30 -12 Q-34 -28 -26 -42 M-44 -8 Q-50 -20 -42 -32 M30 -12 Q34 -28 26 -42 M44 -8 Q50 -20 42 -32','BROWN',2.6)))
        jg=proto(lambda a:(a.at(0).path('M-14 0 L-14 -54 L-9 -66 L-9 -74 L9 -74 L9 -66 L14 -54 L14 0 Z','YEL'),a.at(2).rect(-10,-82,20,12,'CREAM',3).rect(-14,-40,28,18,'CREAM')))
        co=proto(lambda a:(a.at(0).ell(0,-2,20,5,'e9f3f0').rect(-2.5,-26,5,24,'e9f3f0'),a.at(3).circ(-11,-54,14,'PINK').circ(12,-54,14,'LGRN'),a.at(5).circ(0,-68,15,'CREAM'),a.at(7).path('M-28 -50 Q-26 -24 0 -22 Q26 -24 28 -50 Z','dff0ee'),a.at(8).circ(3,-84,5.5,'RED')))
        lm,wg=lemon(),wglass()
        its=[(cp,215,612,1,3.4),(jg,276,628,1,4),(pl,356,626,1.02,4.6),(lm,446,612,.62,5.2),(cp,514,612,1,5.6),(co,162,660,1.1,6.4),(wg,568,682,.9,7),(wg,612,674,.9,7.4)]
        def br(t):
            for i,(g,x,y,k,b0) in enumerate(its):
                u=t-o*b0
                if u>0:put(g,x,y-300*(1-eo(u/.36)),36+i+34*(1-eo(u/.36)),sx=k,sy=k*(1+.08*sq(t,o*b0+.3)))
            for x,b0 in((210,3.4),(510,5.6)):
                for j in range(2):
                    q=(t*.6+j*.5)%1
                    if t>o*b0+.4:put(stm,x+j*13-6,y_-0-14*q,48,sy=.7+.4*q,sx=.9,op=.75*math.sin(q*math.pi))
        y_=570;s.fn(br)
        for n,(g,x,y,k,b0) in zip(('cup','glass','plate','pop','cup','ting','glass','glass'),its):s.sfx(o*b0+.3,n,x,.75)
        s.sfx(o*9,'clink',590,.8);s.sfx(o*5,'gull',300,.4)
STEPS=['Arrive','Kayak','Noto','Taormina','Party','Etna','Brunch']
P=lambda t,s,i,d,p='SICILY':Panel(t,s,p,d,STEPS,i)
film=Film([(Envelope,16,None,'up',True),(Sicily,8,Panel('SICILY','A week by the sea'),'left',False),
 (Catania,12,P('CATANIA','Fly in, then dinner by the sea',0,'DAY ONE'),'right',False),(Ortigia,12,P('ORTIGIA','Sea kayaking, caves and lunch',1,'DAY TWO'),'up',False),
 (Noto,12,P('NOTO','Baroque streets and gelato',2,'DAY THREE'),'left',False),(Taormina,12,P('TAORMINA','Greek theatre and sunset drinks',3,'DAY FOUR'),'down',False),
 (BoatParty,12,P('PARTY','Boat trip, champagne and dinner',4,'DAY FIVE'),'right',False),(Etna,12,P('MOUNT ETNA','Volcano trip and wine',5,'DAY SIX'),'up',False),
 (Arrivederci,12,P('ARRIVEDERCI','A long brunch, then home',6,'DAY SEVEN'),None,False)],name='sicily',header_=('SAVE THE DATE','THIS SUMMER'),
 score=lambda end,sec:__import__('score').compose([(8,'Am E Am E','','c b a g',.75,'full'),(16,'D A E A',1,'i b f g',.95,'full'),(24,'Am Dm Am E Am E','','a h b f c d',1,'full'),(36,'C G Am F G C','','i h a c d g',.92,'light'),(48,'F C G Am E E','','c b h a f d',.95,'pizz'),(60,'Dm G C F E Am','','e e i j b g',.98,'soft'),(72,'A E A D E A',1,'a f h a d f',1.08,'party'),(84,'Am G F E Am E','','c b a h a d',1,'drive'),(96,'F G Em Am E A','','i e i j e g',1.02,'soft')],end,sec,
  intro=[(0,81),(.667,84),(1,88),(1.667,84),(2,83),(2.667,80),(3,76),(4,81),(4.333,83),(4.667,84),(5,86),(5.333,88),(5.667,89),(6,93)]))
if __name__=='__main__':film.cli()
