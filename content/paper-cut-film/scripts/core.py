"""Paper-cut engine: draw sheets with cairo, stack them at heights, ray trace the light.
Set PAPER_SIZE (e.g. 1080x1920) and PAPER_BPM in the environment BEFORE importing."""
import cairocffi as cr, numpy as np, ctypes as ct, math, re, cv2, random, os, subprocess
W,H=map(int,os.environ.get('PAPER_SIZE','1080x1632').split('x'));S=1.5
assert W%6==0 and H%6==0,'PAPER_SIZE sides must divide by 6'
DW,DH=W/S,H/S;DW=int(DW) if DW==int(DW) else DW;DH=int(DH) if DH==int(DH) else DH   # design units
B=60/float(os.environ.get('PAPER_BPM','128'))   # one beat (a dotted quarter in 6/8), in seconds
def _lib():
    here=os.path.dirname(os.path.abspath(__file__));d=os.path.expanduser('~/.cache/paper-cut-film');os.makedirs(d,exist_ok=True)
    so=f'{d}/paper_{W}x{H}.so';c=here+'/paper.c'
    if not os.path.exists(so) or os.path.getmtime(so)<os.path.getmtime(c):
        tmp=f'{so}.{os.getpid()}';subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC',f'-DW={W}',f'-DH={H}','-o',tmp,c,'-lm'],check=True);os.replace(tmp,so)
    return so
L=ct.CDLL(_lib());fp=ct.POINTER(ct.c_float)
L.outp.restype=fp;L.emp.restype=fp
f=ct.c_float
def fa(*a):return (f*len(a))(*a)
P=dict(PINK='e87c9c',YEL='f8d46f',GOLD='eeac45',RED='ec542f',DK='173f38',CREAM='fbefd8',PEACH='f8cab1',SALMON='f4b2a4',BLUE='1d52b0',LBLUE='7cc4e4',PLUM='5a2a5a',DPLUM='3d1c44',GRN='5f9345',DGRN='2c6848',BROWN='a04d2c',MINT='c0e2df',MAG='b53a74',SAND='f1d9ad',SKIN='e8a678',SKIN2='a9623c',CORAL='f27a5a',NAVY='173c86',MBLUE='2f6fc8',WINE='8a1f3d',GREY='6b6470',DSAND='dcbb84',LGRN='8fb85a',WHITE='fffaf0')
def col(c):
    c=P.get(c,c);return tuple(int(c[i:i+2],16)/255 for i in(0,2,4))
rs=np.random.RandomState(5)
def _tex(n=1024):
    a=rs.randn(n,n).astype(np.float32);g=lambda s,sy=None:cv2.GaussianBlur(a,(0,0),s,sigmaY=sy or s,borderType=cv2.BORDER_WRAP if 0 else cv2.BORDER_REFLECT)
    k=lambda x:x/x.std()
    fib=k(g(5,.8))*.5+k(cv2.GaussianBlur(np.rot90(a).copy(),(0,0),.8,sigmaY=4))*.5
    h=k(g(1.1))+fib+k(g(3))*.8
    e=h-np.roll(np.roll(h,1,0),1,1)
    return np.clip(k(e)*.020+k(g(14))*.008,-.09,.09)
TEX=_tex();GRAIN=(rs.randn(H*W)*9).clip(-30,30).astype(np.int8)
M=240 # margin
def path(c,s):
    t=re.findall(r'[MLCQZ]|-?[\d.]+(?:e-?\d+)?',s);i=0;cmd=None
    def n():
        nonlocal i;v=float(t[i]);i+=1;return v
    while i<len(t):
        if t[i] in'MLCQZ':
            cmd=t[i];i+=1
            if cmd=='Z':c.close_path();continue
        if cmd=='M':c.move_to(n(),n());cmd='L'
        elif cmd=='L':c.line_to(n(),n())
        elif cmd=='C':c.curve_to(n(),n(),n(),n(),n(),n())
        elif cmd=='Q':
            x0,y0=c.get_current_point();a,b,x,y=n(),n(),n(),n()
            c.curve_to(x0+2/3*(a-x0),y0+2/3*(b-y0),x+2/3*(a-x),y+2/3*(b-y),x,y)
class Spr:pass
class Art:
    """cut-paper artwork authored in 720x1088 design px; .at(dz) starts a new sheet"""
    def __init__(s,hi=1.0):
        s.k=S*hi;s.layers=[];s.dz=0;s.c=None;s.em=0;s.T=[]
        s.at(0)
    def at(s,dz,em=0):
        sf=cr.ImageSurface(cr.FORMAT_ARGB32,int((DW+2*M)*s.k),int((DH+2*M)*s.k));c=cr.Context(sf);c.scale(s.k,s.k);c.translate(M,M)
        c.set_line_cap(cr.LINE_CAP_ROUND);c.set_line_join(cr.LINE_JOIN_ROUND)
        for m in s.T:c.transform(m)
        s.c=c;s.layers.append((dz,em,sf));s.used=False;return s
    def push(s,x=0,y=0,k=1,r=0,fx=1):
        m=cr.Matrix();m.translate(x,y);m.rotate(r);m.scale(k*fx,k);s.T.append(m);s.c.transform(m);return s
    def pop(s):
        m=s.T.pop();q=cr.Matrix(*m.as_tuple());q.invert();s.c.transform(q);return s
    def _f(s,c,a=1):s.c.set_source_rgba(*col(c),a);s.c.fill();return s
    def rect(s,x,y,w,h,c,r=0,a=1):
        q=s.c
        if r:
            q.new_sub_path();q.arc(x+w-r,y+r,r,-math.pi/2,0);q.arc(x+w-r,y+h-r,r,0,math.pi/2);q.arc(x+r,y+h-r,r,math.pi/2,math.pi);q.arc(x+r,y+r,r,math.pi,1.5*math.pi);q.close_path()
        else:q.rectangle(x,y,w,h)
        return s._f(c,a)
    def circ(s,x,y,r,c,a=1):s.c.new_sub_path();s.c.arc(x,y,r,0,2*math.pi);return s._f(c,a)
    def ell(s,x,y,rx,ry,c,rot=0,a=1):
        q=s.c;q.save();q.translate(x,y);q.rotate(rot);q.scale(rx,ry);q.new_sub_path();q.arc(0,0,1,0,2*math.pi);q.restore();return s._f(c,a)
    def poly(s,pts,c):
        s.c.move_to(*pts[0]);[s.c.line_to(*p) for p in pts[1:]];s.c.close_path();return s._f(c)
    def path(s,d,c,a=1):path(s.c,d);return s._f(c,a)
    def line(s,d,c,w,a=1):path(s.c,d);s.c.set_source_rgba(*col(c),a);s.c.set_line_width(w);s.c.stroke();return s
    def arch(s,x,y,w,h,c):# x centre, y base
        q=s.c;q.new_sub_path();q.move_to(x-w/2,y);q.line_to(x-w/2,y-h+w/2);q.arc(x,y-h+w/2,w/2,math.pi,0);q.line_to(x+w/2,y);q.close_path();return s._f(c)
    def dome(s,x,y,r,c,ry=None):
        q=s.c;q.save();q.translate(x,y);q.scale(r,ry or r);q.new_sub_path();q.arc(0,0,1,math.pi,0);q.close_path();q.restore();return s._f(c)
    def clear(s,fn):
        s.c.set_operator(cr.OPERATOR_DEST_OUT);fn(s);s.c.set_operator(cr.OPERATOR_OVER);return s
    def text(s,t,x,y,size,c,font='anton400',al='l',ls=0,sx=1):
        q=s.c;q.select_font_face(font);q.set_font_size(size)
        w=(q.text_extents(t)[4]+ls*(len(t)-1))*sx
        X=x-(w if al=='r' else w/2 if al=='c' else 0);q.save();q.translate(X,y);q.scale(sx,1);q.set_source_rgb(*col(c));cx=0
        if ls:
            for ch in t:q.move_to(cx,0);q.show_text(ch);cx+=q.text_extents(ch)[4]+ls
        else:q.move_to(0,0);q.show_text(t)
        q.restore();return w
    def bake(s,grain=1.0):
        g=Group();g.k=s.k
        for dz,em,sf in s.layers:
            a=np.frombuffer(sf.get_data(),np.uint8).reshape(sf.get_height(),sf.get_width(),4)
            al=a[...,3];ys=np.flatnonzero(al.max(1));
            if not len(ys):continue
            xs=np.flatnonzero(al.max(0));y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1
            b=a[y0:y1,x0:x1].astype(np.float32);h,w=b.shape[:2]
            oy,ox=rs.randint(0,1024,2);t=np.take(np.take(TEX,(np.arange(h)+oy)%1024,0),(np.arange(w)+ox)%1024,1)
            rgb=b[...,:3][...,::-1]*(1+t[...,None]*grain);out=np.empty((h,w,4),np.uint8);out[...,:3]=np.minimum(rgb,b[...,3:]).clip(0,255);out[...,3]=b[...,3]
            p=Spr();p.d=np.ascontiguousarray(out);p.w,p.h=w,h;p.x,p.y=x0/s.k-M,y0/s.k-M;p.dz=dz;p.em=em;p.k=s.k;g.s.append(p)
        x=[p.x for p in g.s];y=[p.y for p in g.s];g.box=(min(x),min(y),max(p.x+p.w/p.k for p in g.s),max(p.y+p.h/p.k for p in g.s))
        s.layers=None;return g
class Group:
    def __init__(s):s.s=[]
    @property
    def cx(s):return (s.box[0]+s.box[2])/2
    @property
    def cy(s):return (s.box[1]+s.box[3])/2
CAM=dict(x=0,y=0,z=0,s=1)
def draw(g,z=0,dx=0,dy=0,rot=0,sx=1,sy=1,piv=None,fold=0,foldx=0,op=1,shade=1,mode=0,flat=1,em=None):
    """fold: radians the sheet stands up about its bottom hinge; foldx: about its left hinge"""
    if op<=.004 or abs(sx)<1e-3 or abs(sy)<1e-3:return
    px,py=piv or (g.cx,g.cy)
    cf,sf=math.cos(fold),math.sin(fold);cx,sf2=math.cos(foldx),math.sin(foldx)
    if abs(cf)<.02 or abs(cx)<.02:return
    SX,SY=sx*cx,sy*cf;c,s_=math.cos(rot),math.sin(rot)
    a,b,cc,d=c*SX,-s_*SY,s_*SX,c*SY # design->design
    det=a*d-b*cc
    sh=shade*(1-.30*abs(sf)-.30*abs(sf2))
    for p in g.s:
        Z=z+p.dz*flat;zz=(Z-10)
        k=CAM['s']*(1+zz*CAM['z']);ox=px+dx+zz*CAM['x'];oy=py+dy+zz*CAM['y']
        ox=DW/2+(ox-DW/2)*k;oy=DH/2+(oy-DH/2)*k
        # corners
        xs=[];ys=[]
        for u in(p.x,p.x+p.w/p.k):
            for v in(p.y,p.y+p.h/p.k):
                xs.append((ox+k*(a*(u-px)+b*(v-py)))*S);ys.append((oy+k*(cc*(u-px)+d*(v-py)))*S)
        if max(xs)<0 or min(xs)>W or max(ys)<0 or min(ys)>H:continue
        i=1/(det*k*S);ia,ib,ic,id_=d*i,-b*i,-cc*i,a*i
        m=fa(ia*p.k,ib*p.k,(px-p.x-ia*ox*S-ib*oy*S)*p.k,ic*p.k,id_*p.k,(py-p.y-ic*ox*S-id_*oy*S)*p.k)
        ky=-sf*S*.95/p.k*abs(sy);kx=sf2*S*.8/p.k*abs(sx)
        L.draw(p.d.ctypes.data_as(ct.c_void_p),p.w,p.h,m,f(min(xs)),f(min(ys)),f(max(xs)),f(max(ys)),f(Z*S*1.35),f(kx),f(ky),f((px-p.x)*p.k),f((py-p.y)*p.k),f(op),f(sh),f(p.em if em is None else em*(p.em>0)),mode)
def lit(lx,ly,elev,sun=(1,.95,.86),amb=(.42,.36,.33),amb2=(.24,.24,.34),bleed=1.25,soft=.13):
    n=math.hypot(lx,ly);lx/=n;ly/=n
    L.light(f(lx),f(ly),f(elev),f(soft),fa(*[s*.74 for s in sun]),fa(*amb),fa(*amb2),f(bleed));return lx,ly
def out(bloom=.5,vig=.16):
    o=np.ctypeslib.as_array(L.outp(),(H,W,3));e=np.ctypeslib.as_array(L.emp(),(H,W))
    q=cv2.resize(o,(W//6,H//6),interpolation=cv2.INTER_AREA);eq=cv2.resize(e,(W//6,H//6),interpolation=cv2.INTER_AREA)
    b=np.maximum(q-.92,0)*.8+q*eq[...,None]*1.0
    b=cv2.GaussianBlur(b,(0,0),5)*.5+cv2.GaussianBlur(b,(0,0),20)*.8;b=np.ascontiguousarray(b.astype(np.float32))
    r=np.empty((H,W,3),np.uint8)
    L.finish(r.ctypes.data_as(ct.c_void_p),b.ctypes.data_as(fp),W//6,H//6,f(bloom),GRAIN.ctypes.data_as(ct.c_void_p),f(vig));return r
# easing
cl=lambda x,a=0,b=1:a if x<a else b if x>b else x
def eo(t):t=cl(t);return 1-(1-t)**3
def eio(t):t=cl(t);return t*t*(3-2*t)
def back(t,s=1.9):t=cl(t);return 1+(s+1)*(t-1)**3+s*(t-1)**2
def spring(t,w=9,d=5):return 1-math.exp(-d*t)*math.cos(w*t) if t>0 else 0
