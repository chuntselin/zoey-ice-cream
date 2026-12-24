# picture-book painter: turns the game's flat shapes into shaded, furred, pencil-lined pictures
import numpy as np,cv2,ctypes,math,json,re
import cairocffi as cairo
L=ctypes.CDLL('/tmp/art/lib/libstrokes.so');fp=ctypes.POINTER(ctypes.c_float)
P=lambda a:None if a is None else a.ctypes.data_as(fp)
L.strokes.argtypes=[fp,ctypes.c_int,ctypes.c_int,fp,ctypes.c_int,fp,ctypes.c_float,fp];L.line.argtypes=[fp,ctypes.c_int,ctypes.c_int,fp,ctypes.c_int,ctypes.c_float,ctypes.c_float,ctypes.c_float,fp]
rng=np.random.default_rng(7)
A=lambda *a:np.array(a,np.float32)
def col(c):
    if isinstance(c,(tuple,list,np.ndarray)):return np.array(c,np.float32)[:3],(float(c[3]) if len(c)>3 else 1.)
    if c[0]=='#':
        h=c[1:];h=''.join(x*2 for x in h) if len(h)==3 else h;return A(*(int(h[i:i+2],16)/255 for i in(0,2,4))),1.
    m=[float(x) for x in re.findall(r'[\d.]+',c)];return A(*(x/255 for x in m[:3])),(m[3] if len(m)>3 else 1.)
def mask(polys,W,H,s=1,ox=0,oy=0,clip=(),line=0):
    su=cairo.ImageSurface(cairo.FORMAT_A8,W,H);c=cairo.Context(su);c.set_antialias(cairo.ANTIALIAS_BEST)
    def path(pp):
        for q in pp:
            for i,(x,y) in enumerate(q):(c.line_to if i else c.move_to)(x*s+ox,y*s+oy)
    for k in clip:path(k);c.clip()
    path(polys)
    if line:c.set_line_width(line*s);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND);c.stroke()
    else:c.fill()
    su.flush();return np.frombuffer(su.get_data(),np.uint8).reshape(H,su.get_stride())[:,:W].astype(np.float32)/255
blur=lambda a,s:cv2.GaussianBlur(a,(0,0),max(.3,s)) if s>0 else a
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def noise(W,H,sc,seed=0,oct=3):
    r=np.random.default_rng(seed);o=np.zeros((H,W),np.float32);a=1;t=0
    for k in range(oct):
        n=r.standard_normal((max(2,int(H/sc)+3),max(2,int(W/sc)+3))).astype(np.float32);o+=a*cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC);t+=a;a*=.5;sc=max(1.5,sc/2)
    return o/t
LIGHT=A(-.42,-.66,.62);LIGHT=LIGHT/np.linalg.norm(LIGHT)
def puff(m,R=None,soft=.16):
    d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5);R=min(float(d.max()),R or 1e9)+1e-3;t=np.clip(d/R,0,1);h=R*np.sqrt(np.maximum(0,1-(1-t)**2));return blur(h.astype(np.float32),R*soft),R
def normals(h,k=1.):
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*k;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*k;n=np.sqrt(gx*gx+gy*gy+1);return -gx/n,-gy/n,1/n
def shade(h,k=1.):
    x,y,z=normals(h,k);return np.clip((x*LIGHT[0]+y*LIGHT[1]+z*LIGHT[2])*.5+.5,0,1)
SH=A(.50,.38,.56);HI=A(1.,.95,.84)
def ramp(c,w,sh=.62,hi=.42):
    # shadows go cool and richer, lights go warm: the same rule for every colour, so that all things sit in one light
    c=np.asarray(c,np.float32);w=np.asarray(w,np.float32)[...,None];lum=(c*A(.3,.59,.11)).sum(-1,keepdims=True)
    dark=c*(1-sh)+c*SH*1.25*sh;dark=dark+(dark-(dark*A(.3,.59,.11)).sum(-1,keepdims=True))*.22;lite=c+(HI-c)*hi*(.35+.65*lum)
    a=sst(.30,.66,w);b=sst(.66,1.,w);return np.clip((dark*(1-a)+c*a)*(1-b)+lite*b,0,1)
class Sprite:
    def __init__(s,W,H,sc,ox,oy):
        s.W,s.H,s.sc,s.ox,s.oy=W,H,sc,ox,oy;s.b=np.zeros((H,W,4),np.float32);s.w=np.full((H,W),.7,np.float32);s.f=np.zeros((H,W,2),np.float32);s.f[...,1]=1;s.lo=noise(W,H,90,3)
    def m(s,p,clip=(),line=0):return mask(p,s.W,s.H,s.sc,s.ox,s.oy,clip,line)
    def over(s,rgb,a):a=a[...,None];s.b[...,:3]=s.b[...,:3]*(1-a)+rgb*a;s.b[...,3:]=s.b[...,3:]*(1-a)+a
    def contact(s,m,d=(5,9),sg=9,k=.42):
        # soft shadow that a new part throws on what lies under it
        q=blur(m,sg);q=cv2.warpAffine(q,np.float32([[1,0,d[0]],[0,1,d[1]]]),(s.W,s.H));q=q*k*(1-m);s.b[...,:3]*=1-(1-A(.42,.26,.40))*q[...,None]
    def stroke(s,S,follow=.5,M=None):
        S=np.ascontiguousarray(S,np.float32)
        if len(S):L.strokes(P(s.b),s.W,s.H,P(S),len(S),P(s.f),follow,P(M))
    def line(s,pts,c,w=2.,a=.85,taper=.25,wob=.0,M=None):
        q=np.array(pts,np.float32);q=q*s.sc+A(s.ox,s.oy)
        if len(q)<2:return
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];n=max(3,int(d[-1]/3));t=np.linspace(0,d[-1],n);x=np.interp(t,d,q[:,0]);y=np.interp(t,d,q[:,1]);u=t/max(1e-3,d[-1])
        v=np.interp(np.linspace(0,1,n),np.linspace(0,1,max(3,n//10)),rng.normal(0,1,max(3,n//10)));e=np.minimum(1,np.minimum(u,1-u)/max(1e-3,.18))*(1-taper)+taper
        k=np.ascontiguousarray(np.stack([x+wob*v,y+wob*v[::-1],w*s.sc*e*(1+.16*v),a*(1+.10*v[::-1])],1),np.float32);r,g,b=col(c)[0];L.line(P(s.b),s.W,s.H,P(k),n,float(r),float(g),float(b),P(M))
    def pts(s,m,n,pw=None):
        ys,xs=np.nonzero(m>.35)
        if not len(xs):return np.zeros((0,2),np.float32)
        if pw is None:i=rng.integers(0,len(xs),n)
        else:q=pw[ys,xs].astype(np.float64);q/=q.sum();i=rng.choice(len(xs),n,p=q)
        return np.stack([xs[i]+rng.random(n),ys[i]+rng.random(n)],1).astype(np.float32)
    def rows(s,p,c,len_,wd,al,jit=.5,cj=.07,curl=.02,dirs=None,t0=.7,lift=0):
        n=len(p);ix=np.clip(p.astype(int),0,[s.W-1,s.H-1]);d=s.f[ix[:,1],ix[:,0]] if dirs is None else dirs;an=np.arctan2(d[:,1],d[:,0])+rng.normal(0,jit,n)
        w=s.w[ix[:,1],ix[:,0]]+rng.normal(0,.05,n)+lift;cc=np.asarray(c,np.float32);cc=np.broadcast_to(cc,(n,3)) if cc.ndim==1 else cc;q=ramp(cc,np.clip(w,0,1))*(1+rng.normal(0,cj,(n,1)))+rng.normal(0,cj*.25,(n,3))
        return np.c_[p,np.cos(an),np.sin(an),rng.uniform(*len_,n)*s.sc,rng.uniform(*wd,n)*s.sc,np.clip(q,0,1),rng.uniform(*al,n),rng.normal(0,curl,n),np.full(n,t0)].astype(np.float32)
    def flow(s,m,c0,grav=.45,rad=1.):
        yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32);R=math.sqrt(m.sum()/math.pi)+1;fx=(xx-c0[0])/R*rad;fy=(yy-c0[1])/R*rad+grav;n=np.sqrt(fx*fx+fy*fy)+1e-3;q=m>.02;s.f[q]=np.stack([fx/n,fy/n],-1)[q]
    def fur(s,m,c,grav=.45,L_=(5.5,10),dens=1.35,edge=1.15,fuzz=.85,R=None,c0=None,k=1.,line=.5):
        """one furry body part"""
        c=np.asarray(c,np.float32);area=float(m.sum())/(s.sc**2)
        if area<4:return
        ys,xs=np.nonzero(m>.5)
        if not len(xs):return
        s.contact(m,(3*s.sc,6*s.sc),6*s.sc);cx,cy=xs.mean(),ys.mean();hh=ys.max()-ys.min();h,R=puff(m,R);w=shade(h,k);w=np.clip(w+.05*s.lo,0,1)
        # a little light bounces into the lower right edge
        x,y,z=normals(h,k);w=np.clip(w+.10*np.clip(x*.6+y*.5,0,1)*(1-z),0,1);q=m>.01;s.w[q]=w[q]
        s.flow(m,c0 or (cx,cy-.18*hh),grav);s.over(ramp(c*(1+.05*s.lo[...,None]),w-.04),m)
        a=area*dens;s.stroke(s.rows(s.pts(m,int(a/10)),c*.90,(L_[0]*1.1,L_[1]*1.3),(1.3,2.1),(.30,.52),.28,.06,lift=-.05),.35,None)
        s.stroke(s.rows(s.pts(m,int(a/3.2)),c,L_,(.65,1.2),(.40,.72),.25,.06),.35,None)
        s.stroke(s.rows(s.pts(m,int(a/7),np.clip(w-.45,.02,1)**1.5),np.clip(c*1.10+.05,0,1),(L_[0]*.7,L_[1]*.9),(.45,.85),(.40,.78),.28,.05,lift=.11),.35,None)
        s.rim(m,c,L_,edge,fuzz,line)
    def smooth(s,m,c,gl=.35,R=None,k=1.,out=.7,cast=True):
        c=np.asarray(c,np.float32)
        if m.sum()<3:return
        if cast:s.contact(m,(2*s.sc,3.5*s.sc),3.5*s.sc)
        h,R=puff(m,R);w=np.clip(shade(h,k)+.04*s.lo,0,1);x,y,z=normals(h,k);w=np.clip(w+.12*np.clip(x*.6+y*.5,0,1)*(1-z),0,1);q=m>.01;s.w[q]=w[q];s.over(ramp(c,w),m);H_=A(-.30,-.52,.80);H_=H_/np.linalg.norm(H_);sp=np.clip(x*H_[0]+y*H_[1]+z*H_[2],0,1)**26;s.over(np.ones((s.H,s.W,3),np.float32),sp*gl*m)
        if out:e=np.clip(blur(m,.9*s.sc)*(1-blur(m,.9*s.sc))*4,0,1)*np.clip(m+.35,0,1);s.over(np.broadcast_to(np.clip(c*A(.42,.30,.32),0,1),(s.H,s.W,3)),e*out*.8)
    def rim(s,m,c,L_,edge=1.,fuzz=1.,line=.5):
        d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5);band=((d>0)&(d<3.2*s.sc)).astype(np.float32);n=int(band.sum()/(s.sc**2)*.62*edge)
        if n<3:return
        p=s.pts(band,n);sm=blur(m,2.5*s.sc);gx=-cv2.Sobel(sm,cv2.CV_32F,1,0,ksize=3);gy=-cv2.Sobel(sm,cv2.CV_32F,0,1,ksize=3);ix=np.clip(p.astype(int),0,[s.W-1,s.H-1]);v=np.stack([gx[ix[:,1],ix[:,0]],gy[ix[:,1],ix[:,0]]],1);v/=np.linalg.norm(v,axis=1,keepdims=True)+1e-6
        f=s.f[ix[:,1],ix[:,0]];t=v*.75*fuzz+f*.95;t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-6
        if line:s.stroke(s.rows(p[:int(n*.6)],np.asarray(c)*A(.50,.40,.40),(L_[0]*.55,L_[1]*.75),(.7,1.2),(.35*line*1.4,.75*line*1.4),.3,.1,dirs=t[:int(n*.6)],lift=-.1),.1,None)
        s.stroke(s.rows(p,c,(L_[0]*.55,L_[1]*.85),(.7,1.3),(.6,.95),.33,.10,dirs=t),.1,None)
    def mark(s,m,c,a=1.,L_=(5,10),dens=1.):
        """a patch of another colour in the same fur: soft, ragged edge, same light"""
        c=np.asarray(c,np.float32);area=float(m.sum())/(s.sc**2)
        if area<.8:return
        s.over(ramp(c*(1+.04*s.lo[...,None]),s.w),np.minimum(blur(m,1.6*s.sc)*.95*a*np.sqrt(np.clip(m+.25,0,1)),1)*(s.b[...,3]>.5))
        q=(s.b[...,3]>.6).astype(np.float32);s.stroke(s.rows(s.pts(m,int(area/2.6*dens)+4),c,L_,(.8,1.5),(.5*a,.9*a),.35,.07),.35,None);s.stroke(s.rows(s.pts(m,int(area/9*dens)+2),np.clip(c*1.08+.04,0,1),L_,(.5,1.),(.5*a,.85*a),.35,.06,lift=.12),.35,None)
    def blush(s,m,c,a):s.over(np.broadcast_to(np.asarray(c,np.float32),(s.H,s.W,3)),blur(m,3.2*s.sc)*a*(s.b[...,3]>.6))
    def eye(s,x,y,r,happy=False,iris='#5a3420',lash=False,look=(0.,0.)):
        r=r*(1. if happy else 1.10)
        X,Y,R=x*s.sc+s.ox,y*s.sc+s.oy,r*s.sc
        if happy:
            t=np.linspace(math.pi*1.10,math.pi*1.90,30);p=np.stack([x+np.cos(t)*r*.98,y+r*.42+np.sin(t)*r*1.05],1);s.line(p,'#2c1812',r*.42,.95,.35);return
        yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32);dx=xx-X;dy=(yy-Y)/1.10;d=np.sqrt(dx*dx+dy*dy);sock=np.clip((R*1.42-d)/(R*.5),0,1);s.over(np.broadcast_to(A(.24,.13,.10),(s.H,s.W,3)),sock*.34*(s.b[...,3]>.5))
        m=np.clip(R*1.04-d+.5,0,1);v=np.clip(1.02-.42*np.clip((-dy/R+.15),0,1)-.10*(d/R)**3,0,1)[...,None];s.over(np.clip(A(1.,.975,.945)*v+(1-v)*A(.55,.42,.50)*.6,0,1),m)
        ix,iy=X+look[0]*R*.13,Y+look[1]*R*.13+R*.02;ex=xx-ix;ey=(yy-iy)/1.06;e=np.sqrt(ex*ex+ey*ey);I=R*.985;mi=np.clip(I-e+.5,0,1)*m;an=np.arctan2(ey,ex);fib=.5+.5*np.sin(an*34+3*np.sin(an*7))
        c0=col(iris)[0];g=np.clip(ey/I*.5+.5,0,1)[...,None];ic=c0*(.55+1.05*g*g)+A(.50,.26,.06)*np.clip(g-.45,0,1)*.9;ic=ic*(1-.14*fib[...,None]*(e/I)[...,None]);ic=ic*(1-.55*sst(.74,1.,e/I)[...,None]);s.over(np.clip(ic,0,1),mi)
        mp=np.clip(I*.60-e+.8,0,1);s.over(np.broadcast_to(A(.07,.035,.03),(s.H,s.W,3)),mp*m)
        def dot(u,v,q,a,sx=1.,sf=.8):
            k=np.sqrt(((xx-(ix+u*I))/sx)**2+(yy-(iy+v*I))**2);s.over(np.ones((s.H,s.W,3),np.float32),np.clip((q*I-k)/sf+.5,0,1)*a*m)
        dot(-.33,-.40,.33,.98);dot(.38,.40,.15,.88);dot(-.02,-.62,.10,.7);dot(.10,.62,.42,.20,1.5,I*.35)
        t=np.linspace(math.pi*1.02,math.pi*1.98,34);s.line(np.stack([x+np.cos(t)*r*1.08,y+np.sin(t)*r*1.17],1),'#24130e',r*.24,.95,.35);t=np.linspace(math.pi*.15,math.pi*.85,24);s.line(np.stack([x+np.cos(t)*r*1.05,y+np.sin(t)*r*1.13],1),'#6b4030',r*.09,.55,.3)
        if lash:
            k=1 if lash>0 else -1
            for a0 in(.10,.30,.50):s.line([(x+k*math.cos(a0)*r*1.02,y-math.sin(a0+.35)*r*1.08),(x+k*(math.cos(a0)*r*1.02+r*.42),y-math.sin(a0+.35)*r*1.08-r*.30)],'#24130e',r*.13,.9,.2)
    def gloss(s,x,y,rx,ry,a=.75,soft=1.2):
        yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32);k=np.sqrt(((xx-(x*s.sc+s.ox))/(rx*s.sc))**2+((yy-(y*s.sc+s.oy))/(ry*s.sc))**2);s.over(np.ones((s.H,s.W,3),np.float32),np.clip((1-k)*soft,0,1)*a*(s.b[...,3]>.5))
    def img(s):
        a=np.clip(s.b[...,3:],0,1);return np.dstack([np.clip(s.b[...,:3]/np.maximum(a,1e-4),0,1),a])
def save(path,rgba,bg=None):
    x=rgba
    if bg is not None:x=np.dstack([x[...,:3]*x[...,3:]+np.asarray(bg,np.float32)*(1-x[...,3:]),np.ones(x.shape[:2],np.float32)])
    q=(np.clip(x,0,1)*255+.5).astype(np.uint8);cv2.imwrite(path,cv2.cvtColor(q,cv2.COLOR_RGBA2BGRA) if q.shape[2]==4 else cv2.cvtColor(q,cv2.COLOR_RGB2BGR))
