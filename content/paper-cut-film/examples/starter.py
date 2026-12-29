"""Smallest complete film: copy this file into a working folder, then replace the scenes. 9:16, two scenes.
SCRIPTS must point at the skill's scripts folder (or set PAPER_CUT_SCRIPTS)."""
import os,sys
os.environ.setdefault('PAPER_SIZE','1080x1920');os.environ.setdefault('PAPER_BPM','128')   # before the import
SCRIPTS=os.environ.get('PAPER_CUT_SCRIPTS') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','scripts')
sys.path.insert(0,SCRIPTS)
from stage import *
import score
Y=850   # where the picture ends and the text panel begins (design units: 720 wide, 1280 tall)
def mountain(cx,top,base,hw,c,snow=True):
    a=Art();a.poly([(cx-hw,base),(cx,top),(cx+hw,base)],c)
    if snow:k=.30;a.at(4).poly([(cx-hw*k,top+(base-top)*k),(cx,top),(cx+hw*k,top+(base-top)*k),(cx+hw*.12,top+(base-top)*.24),(cx,top+(base-top)*.36),(cx-hw*.13,top+(base-top)*.24)],'WHITE')
    return a.bake()
class Lake(Scene):
    floor=Y;sky='MINT';sky2=('aed6d4','9bcaca')
    def build(s):
        o=B/2;s.skybase((540,250,86))                                   # sky, scalloped cloud sheets, layered sun
        s.add([mountain(170,330,620,260,'PLUM'),mountain(430,270,620,300,'6b3568')],5,'fold',o*.8,.7,sfx='unfold')
        s.sea(620,fish=6,seed=3)                                        # everything added after this sits above the water
        for i,x in enumerate((70,130,620)):
            t=Art();t.rect(x-5,590,10,40,'BROWN');[t.at(3+3*j).poly([(x-46+j*9,600-j*42),(x,520-j*42),(x+46-j*9,600-j*42)],'DGRN' if j%2==0 else 'GRN') for j in range(3)]
            s.add(t.bake(),14,'grow',o*(2+i*.5),.45);s.sfx(o*(2+i*.5),'leaf',x,.7)
        b=sail();s.fn(lambda t:put(b,430-300*(1-eo((t-o*2)/.9)),720+4*math.sin(t*2.2),14,rot=.06*math.sin(t*1.9)));s.sfx(o*2,'sail',360,.7)
        s.squig([(60,690,5),(420,800,6)]);s.sfx(.3,'lap',360,.6);s.sfx(o*5,'gull',500,.4)
        c=cloud();s.fn(lambda t:put(c,190+9*t,190,12,sx=1.3,sy=1.3))
class Night(Scene):
    floor=Y;sky='NAVY';sky2=('123072','0e275e');bloom=.9
    light=dict(l=(-.5,-.86),e=.75,sun=(.62,.70,.95),amb=(.26,.28,.42),amb2=(.16,.17,.32))
    def build(s):
        o=B/2;s.skybase()
        moon=proto(lambda a:a.at(0,.5).circ(0,0,62,'CREAM'));s.fn(lambda t:put(moon,540,230+60*(1-eo(t/1.2)),-4))
        R=random.Random(1);star=proto(lambda a:a.at(0,1.2).poly([(7*(1 if i%2 else .4)*math.cos(i*math.pi/4),7*(1 if i%2 else .4)*math.sin(i*math.pi/4)) for i in range(8)],'YEL'))
        P_=[(R.uniform(20,700),R.uniform(130,480),R.uniform(.7,1.6)) for _ in range(26)];P_=[p for p in P_ if math.hypot(p[0]-540,p[1]-230)>90]
        s.fn(lambda t:[put(star,x,y,8,sx=k*back((t-i*.03)/.4),sy=k*back((t-i*.03)/.4),em=.8+.5*math.sin(t*4+i)) for i,(x,y,k) in enumerate(P_)]);s.sfx(.2,'twinkle',360,.7)
        s.add(mountain(360,360,760,420,'DPLUM'),5,'fold',o,.7,sfx='unfold')
        s.add(Art().path('M-60 720 Q180 640 380 700 Q560 750 780 670 L780 900 L-60 900 Z','e9eef6').bake(),12,'up',o*1.5,.5,h=240);s.sfx(o*1.5,'slide',360,.8)
        h=Art();h.rect(210,610,170,120,'BROWN');h.at(5).poly([(185,622),(295,530),(405,622)],'WHITE');h.at(-3,1.3).rect(235,645,40,40,'YEL',3).rect(315,645,40,40,'YEL',3);s.add(h.bake(),18,'fold',o*3,.6,sfx='unfold')
        w=wglass();s.fn(lambda t:[put(w,x,830-400*(1-eo((t-o*(5+i))/.42)),40,sx=1.3,sy=1.3) if t>o*(5+i) else None for i,x in enumerate((480,590))]);[s.sfx(o*(5+i)+.36,'glass',x,.8) for i,x in enumerate((480,590))]
STEPS=['Lake','Cabin']
film=Film([(Lake,12,Panel('THE LAKE','A slow morning on the water','DAY ONE','SATURDAY',STEPS,0,y=Y),'up',False),
           (Night,12,Panel('THE CABIN','Red wine under the stars','DAY ONE','SATURDAY NIGHT',STEPS,1,y=Y),None,False)],
 name='starter',score=lambda end,sec:score.compose([(0,'D A E A D A','1','i b f a h g',.95,'full'),(12,'Am G F E Am E','','e i j c b g',.95,'soft')],end,sec))
if __name__=='__main__':film.cli()
