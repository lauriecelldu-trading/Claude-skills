"""Ready-made paper props. proto(fn) authors a prop around the origin; put(prop,x,y,z,...) places it."""
from core import *
def capsize(font,cap):
    q=cr.Context(cr.ImageSurface(cr.FORMAT_A8,4,4));q.select_font_face(font);q.set_font_size(100);h=-q.text_extents('H')[1];return cap/h*100
def twidth(t,font,size):
    q=cr.Context(cr.ImageSurface(cr.FORMAT_A8,4,4));q.select_font_face(font);q.set_font_size(size);return q.text_extents(t)[4]
def label(t,x,y,cap,c,font='anton400',al='l',w=None,dz=2,extra=None):
    a=Art();
    if extra:extra(a);a.at(dz)
    sz=capsize(font,cap);sx=w/twidth(t,font,sz) if w else 1
    a.text(t,x,y,sz,c,font,al,sx=sx);return a.bake(.6)
def letters(t,x,y,cap,c,w=None,font='anton400',dz=0,al='l'):
    sz=capsize(font,cap);W0=twidth(t,font,sz);sx=w/W0 if w else 1;tw=W0*sx;x0=x-(tw/2 if al=='c' else 0);r=[]
    for i,ch in enumerate(t):
        if ch==' ':continue
        a=Art().at(dz);a.text(ch,x0+twidth(t[:i],font,sz)*sx,y,sz,c,font,sx=sx);r.append(a.bake())
    return r
def proto(fn,hi=1):
    a=Art(hi);a.push(360,544);fn(a);a.pop();g=a.bake();g.o=(360,544);return g
def put(g,x,y,z,**k):draw(g,z,dx=x-g.o[0],dy=y-g.o[1],piv=g.o,**k)
# ---------- props authored around origin
def _lemon(a):
    a.at(-3).path('M-4 -26 Q-40 -34 -68 -6 Q-34 8 -4 -22 Z','GRN').line('M-6 -24 Q-34 -22 -62 -7','LGRN',1.6)
    a.at(0).path('M4 -28 Q10 -64 58 -74 Q56 -36 8 -24 Z','DGRN').line('M8 -28 Q26 -54 52 -70','GRN',1.6)
    a.at(4).path('M2 -34 C26 -34 36 -10 30 12 C28 24 20 32 16 44 C6 38 -6 36 -16 28 C-34 12 -32 -30 2 -34 Z','YEL')
    a.at(5).path('M-14 -18 Q-22 -4 -16 8 Q-10 -4 -14 -18 Z','fce9a6')
lemon=lambda:proto(_lemon)
def _cloud(a):
    a.at(0).path('M-46 20 C-62 20 -62 -4 -42 -4 C-40 -26 -12 -32 -4 -16 C8 -28 30 -18 28 -2 C50 -6 56 20 38 20 Z','CREAM')
    a.at(4).path('M-34 20 C-46 20 -44 4 -30 6 C-26 -8 -6 -10 0 2 C10 -6 26 2 24 10 C34 10 36 20 28 20 Z','WHITE')
cloud=lambda:proto(_cloud,1.4)
bird=lambda:proto(lambda a:a.line('M-13 -3 Q-6 -8 0 2 Q6 -8 13 -3','DK',3.6))
puff=lambda:proto(lambda a:(a.circ(0,0,22,'fde6d2'),a.at(3).circ(-3,-3,14,'fff3e4')))
def _plane(a):# facing right
    a.at(-4).poly([(-8,-6),(-40,-46),(-24,-48),(16,-8)],'RED')
    a.at(0).path('M-74 -2 C-60 -14 40 -22 62 -12 C82 -2 72 12 52 14 C10 20 -50 14 -74 -2 Z','CREAM')
    a.at(4).poly([(-70,0),(-92,-40),(-74,-42),(-42,-8)],'RED').poly([(-4,6),(-48,52),(-28,54),(26,8)],'RED')
    a.at(-1)
    for x in(-18,0,18,36):a.circ(x,-4,5,'BLUE')
plane=lambda:proto(_plane)
def _sail(a):
    a.at(-2).path('M-2 -112 Q-20 -60 -46 -30 L-2 -30 Z','YEL');a.at(1).path('M5 -96 Q30 -60 38 -30 L5 -30 Z','RED')
    a.at(0).rect(-1,-116,4,92,'BROWN');a.at(4).path('M-50 -24 L48 -24 Q40 4 24 8 L-28 8 Q-44 2 -50 -24 Z','CREAM');a.at(5.5).path('M-49 -24 L48 -24 L46 -17 L-47 -17 Z','RED')
sail=lambda:proto(_sail)
def fishp(body,strip,fin,n=0):
    def b(a):
        a.at(-1).path('M-6 -14 Q4 -30 20 -20 L16 -10 Z' if n!=2 else 'M-14 -18 Q0 -44 22 -20 Z',fin).path('M-2 12 Q2 26 14 20 L12 8 Z' if n!=2 else 'M-14 18 Q0 40 18 20 Z',fin)
        a.at(0)
        if n==3:a.path('M-34 0 Q0 -18 40 0 Q0 16 -34 0 Z',body)
        elif n==2:a.path('M-26 0 C-14 -30 24 -30 38 0 C24 30 -14 30 -26 0 Z',body)
        else:a.path('M-32 0 C-14 -24 24 -24 38 0 C24 22 -14 22 -32 0 Z',body)
        if n==3:a.at(1).path('M-30 0 Q0 -7 34 0 Q0 5 -30 0 Z',strip)
        elif n==2:a.at(1).path('M-6 -22 Q4 0 -6 22 L4 23 Q14 0 4 -23 Z',strip)
        else:a.at(1).path('M-8 -16 Q0 0 -8 15 L0 16 Q8 0 0 -17 Z',strip).path('M10 -16 Q16 0 10 15 L16 12 Q22 0 16 -14 Z',strip)
        a.at(2).path('M2 2 Q-10 4 -12 14 Q0 14 6 6 Z',fin).circ(26,-4,4.4,'WHITE').circ(27,-4,2.3,'DK')
    def t(a):a.at(0).path('M4 0 Q-12 -6 -24 -20 Q-20 0 -24 20 Q-12 6 4 0 Z',fin)
    return proto(b,1.1),proto(t,1.1)
def putfish(F,x,y,z,t,k=1,d=1,ph=0,rot=0):
    w=math.sin(t*9+ph);r=rot+w*.05*d
    c,s=math.cos(r),math.sin(r);jx=-30*k*d
    put(F[1],x+jx*c,y+jx*s,z-1,rot=r+w*.12,sx=d*k*(.75+.25*math.cos(t*9+ph)),sy=k)
    put(F[0],x,y,z,rot=r,sx=d*k*(1-.04*w),sy=k)
def _turtle(a):
    a.at(-2).path('M14 -16 Q30 -46 52 -44 Q44 -22 26 -8 Z','GRN').path('M14 16 Q28 44 48 42 Q42 22 26 8 Z','GRN').path('M-26 -14 Q-40 -26 -48 -22 Q-44 -8 -30 -6 Z','GRN').path('M-26 14 Q-40 26 -48 22 Q-44 8 -30 6 Z','GRN').ell(48,0,15,10,'LGRN')
    a.at(1).ell(0,0,38,28,'DGRN');a.at(3)
    for x,y in((0,0),(-18,-10),(-18,10),(18,-10),(18,10)):a.poly([(x+9*math.cos(i*math.pi/3),y+7*math.sin(i*math.pi/3)) for i in range(6)],'GOLD')
    a.at(0).circ(54,-3,2,'DK')
turtle=lambda:proto(_turtle)
def _dolphin(a):
    a.at(-1).path('M-6 -18 Q-16 -42 -34 -44 Q-28 -26 -22 -12 Z','4f9fcb')
    a.at(0).path('M-78 14 Q-50 -26 6 -22 Q44 -18 58 -2 Q74 0 76 6 Q60 10 48 10 Q0 20 -40 12 Q-62 12 -78 14 Z','LBLUE').path('M-72 14 Q-100 2 -106 12 Q-94 16 -90 20 Q-98 30 -90 38 Q-78 30 -70 16 Z','4f9fcb')
    a.at(1.5).path('M54 8 Q10 18 -36 11 Q6 8 40 4 Z','CREAM').path('M10 6 Q2 24 -12 30 Q-10 14 -4 4 Z','4f9fcb').circ(48,-3,2.6,'DK')
dolphin=lambda:proto(_dolphin)
def _palm(a):# base at origin, 130 tall
    a.at(0).path('M-7 2 Q0 -60 -4 -118 L6 -118 Q12 -60 8 2 Z','BROWN');a.at(1)
    for y in range(-108,-6,12):a.line(f'M-3 {y} L6 {y-2}','c0683f',1.6)
fr=['M0 -118 Q-30 -150 -56 -110 Q-28 -128 0 -112 Z','M0 -118 Q30 -150 56 -110 Q28 -128 0 -112 Z','M0 -120 Q-34 -140 -46 -84 Q-24 -118 2 -114 Z','M0 -120 Q34 -140 46 -84 Q24 -118 -2 -114 Z','M-2 -116 Q-18 -164 -42 -148 Q-18 -146 2 -114 Z','M-2 -116 Q14 -166 40 -150 Q16 -146 2 -114 Z']
palmT=lambda:proto(_palm)
def _fr(a):
    for i,d in enumerate(fr):a.at(2+i*1.2).path(d,'DGRN' if i%2 else '357a54')
    a.at(9).circ(0,-114,5,'GOLD').circ(7,-110,4,'GOLD')
palmF=lambda:proto(_fr)
def _grapes(a,c='PLUM',c2='7c3a78'):
    a.at(0).path('M-4 -30 Q-34 -44 -44 -22 Q-24 -10 -2 -24 Z','GRN').line('M0 -20 Q4 -34 12 -40','BROWN',4)
    k=0
    for r,(n,y) in enumerate(((4,-14),(3,0),(2,13),(1,25))):
        for i in range(n):a.at(2+((i+r)%3)*1.6).circ((i-(n-1)/2)*17,y,10,c if(i+r)%2 else c2).circ((i-(n-1)/2)*17-3,y-3,2.6,'b06aa8');k+=1
grapes=lambda:proto(_grapes)
def _bottle(a):# base at 0
    a.at(0).path('M-22 0 L-22 -86 Q-22 -104 -9 -114 L-9 -150 L9 -150 L9 -114 Q22 -104 22 -86 L22 0 Z','1f4a35');a.at(2).rect(-10,-156,20,34,'RED',3).rect(-22,-74,44,48,'CREAM')
    a.at(3).path('M-18 -34 L-4 -62 L4 -62 L18 -34 Z','PLUM').path('M-8 -54 L-4 -62 L4 -62 L8 -54 L3 -50 L0 -55 L-3 -50 Z','RED');a.at(1).path('M-17 -2 L-17 -86 Q-16 -98 -8 -106 L-10 -92 L-11 -2 Z','3b7a5a')
bottle=lambda:proto(_bottle)
def _wglass(a):# base at 0, 100 tall
    a.at(0).ell(0,-2,22,5,'e9f3f0').rect(-2.2,-44,4.4,42,'e9f3f0');a.at(1).path('M-24 -100 Q-32 -46 0 -42 Q32 -46 24 -100 Z','e4f0ee')
    a.at(2.5).path('M-26 -76 Q-26 -48 0 -46 Q26 -48 26 -76 Q0 -70 -26 -76 Z','WINE');a.at(3.5).ell(0,-75.5,25.5,4.4,'b53358').path('M-19 -96 Q-24 -80 -21 -70 L-17 -72 Q-19 -82 -15 -95 Z','WHITE')
wglass=lambda:proto(_wglass)
def cone(cols):
    def fn(a):# tip at 0
        a.at(0).poly([(-34,-100),(34,-100),(0,0)],'GOLD');a.at(1)
        for k in range(4):
            u=k*.26;a.line(f'M{-34+68*u} -100 L{ -34+68*u+ (34-(-34+68*u))*.5*(1-u*.2)} {-100+100*(1-u)*.72}','BROWN',2)
            a.line(f'M{34-68*u} -100 L{34-68*u-(68-68*u)*.5*(1-u*.2)} {-100+100*(1-u)*.72}','BROWN',2)
        def sc(x,y,r,c,z):a.at(z).path(f'M{x-r} {y} C{x-r} {y-r*1.35} {x+r} {y-r*1.35} {x+r} {y} Q{x+r} {y+r*.55} {x+r*.6} {y+r*.4} Q{x+r*.35} {y+r*.8} {x} {y+r*.45} Q{x-r*.35} {y+r*.85} {x-r*.62} {y+r*.4} Q{x-r} {y+r*.55} {x-r} {y} Z',c)
        sc(-22,-112,30,cols[0],3);sc(24,-112,30,cols[1],6);sc(0,-146,33,cols[2],10)
        a.at(12).circ(-10,-160,5,'WHITE');a.at(14).circ(2,-184,8.5,'RED').line('M3 -191 Q8 -204 16 -206','DGRN',2.6)
    return proto(fn,1.2)
def _spritz(a):# base 0, 190 tall
    a.at(0).ell(0,-3,36,6,'fff6e6').rect(-3,-58,6,56,'fff6e6');a.at(1).path('M-50 -186 C-50 -96 -30 -58 0 -58 C30 -58 50 -96 50 -186 Z','fdeedd')
    a.at(3).path('M-46 -158 C-44 -98 -28 -64 0 -64 C28 -64 44 -98 46 -158 Z','RED');a.at(4.5).path('M-46 -158 L46 -158 L45 -148 Q0 -140 -45 -148 Z','f98a3c')
    a.at(6).rect(-26,-142,24,24,'f6a94a',5).rect(4,-116,24,24,'f6a94a',5).rect(-22,-108,20,20,'f28a3a',5)
    a.at(-2).push(0,0).line('M8 -130 L34 -216','DK',6).pop();a.at(8).circ(-46,-182,24,'GOLD').circ(-46,-182,19,'fbd98a').circ(-46,-182,15,'f3a63c')
    a.at(9)
    for i in range(6):a.line(f'M-46 -182 L{-46+14*math.cos(i*math.pi/3)} {-182+14*math.sin(i*math.pi/3)}','fbd98a',1.8)
spritz=lambda:proto(_spritz)
def volcano(a,cx,top,base,hw,snow=1,dz=0):
    k=hw
    a.at(dz).path(f'M{cx-k} {base} Q{cx-k*.42} {base-(base-top)*.22} {cx-k*.16} {top} L{cx+k*.16} {top} Q{cx+k*.42} {base-(base-top)*.22} {cx+k} {base} Z','PLUM')
    h=base-top
    a.at(dz+3).path(f'M{cx-k*.60} {base} Q{cx-k*.30} {base-h*.3} {cx-k*.2} {base-h*.62} L{cx-k*.06} {base-h*.30} L{cx+k*.03} {base-h*.5} L{cx+k*.16} {base-h*.2} L{cx+k*.24} {base-h*.42} Q{cx+k*.3} {base-h*.16} {cx+k*.55} {base} Z','6b3568')
    a.at(dz+6,.10).poly([(cx-k*.16,top),(cx-k*.07,top+h*.05),(cx,top-h*.02),(cx+k*.08,top+h*.045),(cx+k*.16,top),(cx+k*.285,top+h*.27),(cx+k*.2,top+h*.24),(cx+k*.14,top+h*.46),(cx+k*.05,top+h*.24),(cx-k*.03,top+h*.44),(cx-k*.12,top+h*.25),(cx-k*.17,top+h*.36),(cx-k*.285,top+h*.27)],'RED')
    a.at(dz+8,.22).poly([(cx-k*.12,top+h*.03),(cx-k*.05,top+h*.09),(cx,top+h*.03),(cx+k*.07,top+h*.09),(cx+k*.12,top+h*.03),(cx+k*.15,top+h*.12),(cx+k*.05,top+h*.17),(cx,top+h*.13),(cx-k*.06,top+h*.19),(cx-k*.15,top+h*.12)],'f98a3c')
def house(x,base,w,h,c,dome=None,win=False,door=True,dz=0):
    a=Art();a.at(dz).rect(x,base-h,w,h,c)
    if dome:a.at(dz+2).dome(x+w/2,base-h+1,w/2+1,dome)
    a.at(dz-3.5)
    if door:a.arch(x+w/2,base,w*.36,w*.62,'DK')
    if win:a.rect(x+w*.38,base-h+w*.36,w*.24,w*.34,'DK')
    return a.bake()
def town(base,x,k,spec=None):
    sp=[(0,64,67,'CREAM',None,0),(64,48,104,'YEL','RED',1),(112,70,58,'PINK',None,0),(182,56,86,'CREAM',None,1),(238,46,128,'RED','CREAM',1),(284,72,70,'CREAM',None,0),(356,54,95,'YEL',None,1),(410,66,57,'CREAM',None,0)]
    return [house(x+a*k,base,w*k,h*k,c,d,wn,dz=(i%3)*3) for i,(a,w,h,c,d,wn) in enumerate(spec or sp)]
def sunparts(x,y,r):
    return [Art().at(0,.06).circ(x,y,r,'RED').bake(),Art().at(0,.16).circ(x,y,r*.655,'GOLD').bake(),Art().at(0,.42).circ(x,y,r*.37,'YEL').bake()]
def scallop(y,amp,n,ph,up=True,x0=-40,x1=None):
    x1=x1 or DW+40
    st=(x1-x0)/n;d=f'M{x0} {y}';
    for i in range(n):
        w=amp*(.7+.6*((i*37+ph*13)%10)/10);d+=f' Q{x0+st*(i+.5):.1f} {y+w*2:.1f} {x0+st*(i+1):.1f} {y+((i*53+ph*7)%9-4)*1.6:.1f}'
    return d+(f' L{x1} -220 L{x0} -220 Z' if up else f' L{x1} {DH+232} L{x0} {DH+232} Z')
def person(a,x,y,cap,shirt,skin,arms=True,k=1):
    a.push(x,y,k)
    if arms:a.at(1).line('M-10 -28 L-20 -56','SKIN' if skin is None else skin,6).line('M10 -28 L20 -56',skin,6)
    a.at(2).rect(-15,-34,30,36,shirt,8);a.at(3.5).circ(0,-46,14.5,skin);a.at(4.5).dome(0,-47,15.5,cap);a.pop()
