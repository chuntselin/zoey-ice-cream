# paints the model of Zoey the way the picture book does: warm washes, coloured pencil along the hair, thin brown lines
from zmodel import *
import paint as PT
def hx(h):return np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],np.float32)
gb=lambda a,s:cv2.GaussianBlur(a,(0,0),s) if s>.2 else a
def ss(a,b,x):t=np.clip((np.asarray(x,np.float32)-a)/(b-a),0,1);return t*t*(3-2*t)
def noise(H,W,sc,seed,oct=4,fall=.55):
    r=np.random.default_rng(seed);a=np.zeros((H,W),np.float32);k=1.;t=0
    for j in range(oct):a+=k*cv2.resize(r.standard_normal((int(H/sc)+3,int(W/sc)+3)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);t+=k*k;k*=fall;sc=max(1.4,sc/2)
    return a/math.sqrt(t)
RP=dict(skin=[(0,'#cf7842'),(.22,'#e8965c'),(.42,'#f8b680'),(.60,'#fdcd9f'),(.80,'#fed8b2'),(1.,'#ffe8cf')],hair=[(0,'#24140d'),(.22,'#3a2418'),(.45,'#5b3828'),(.66,'#8a583f'),(.84,'#bb825f'),(1.,'#e6b993')],
 knit=[(0,'#bb8a5c'),(.25,'#dfb486'),(.50,'#f6dbb4'),(.72,'#fdedd2'),(1.,'#fffaf0')],pink=[(0,'#a94b4b'),(.25,'#d5726f'),(.50,'#f09a94'),(.72,'#fab8b0'),(1.,'#ffdcd4')],white=[(0,'#9c8c8c'),(.25,'#c9bab6'),(.50,'#ebe0d9'),(.75,'#fbf6ef'),(1.,'#fffefb')],pack=[(0,'#983a62'),(.25,'#c95a8a'),(.50,'#ec7fab'),(.72,'#f7a2c2'),(1.,'#ffd2e2')],tie=[(0,'#8e2a1c'),(.3,'#c9452f'),(.6,'#ee6a4e'),(.85,'#ff9d80'),(1.,'#ffd9c6')],wafer=[(0,'#9a5f2a'),(.3,'#c98a45'),(.6,'#ecb76e'),(.85,'#fbd79a'),(1.,'#fff0cf')],berry=[(0,'#b04a62'),(.3,'#dd7a90'),(.6,'#f9a9b6'),(.82,'#ffc9cf'),(1.,'#ffeceb')],cherry=[(0,'#7a1216'),(.35,'#b8242a'),(.65,'#e5463f'),(1.,'#ff9a88')],sole=[(0,'#7e6250'),(.3,'#a88a72'),(.6,'#d2b79c'),(1.,'#efdcc6')])
def ramp(n,w):
    t=[z[0] for z in RP[n]];c=np.array([hx(z[1]) for z in RP[n]]);w=np.clip(w,0,1);return np.stack([np.interp(w,t,c[:,z]) for z in range(3)],-1).astype(np.float32)
LN=hx('#6b3418');LH=hx('#24130c')      # the brown of her outlines, the dark of her hair lines
class Pic:
    def __init__(s,z,spp=10,seed=5,lw=1.):
        s.z=z;s.H,s.W=z.H,z.W;s.u=z.S/1000.;s.lw=max(s.u,.30)*lw;s.rg=np.random.default_rng(seed);s.C=np.zeros((s.H,s.W,4),np.float32);s.o=z.g(spp);s.i=s.o[...,0].astype(np.int32);s.dep=s.o[...,1]
        s.tooth=np.clip(.66+.42*noise(s.H,s.W,max(1.6,2.6*s.u),1,3),0,1).astype(np.float32);s.gran=noise(s.H,s.W,max(1.6,5*s.u),2,3);s.mid=noise(s.H,s.W,70*s.u+3,4,4);s.big=noise(s.H,s.W,260*s.u+4,3,3)
        K,R_,U_,Am,Fl=[s.o[...,8+k] for k in range(5)];s.K,s.U=K,U_;m=(s.i>0).astype(np.float32);s.V=s.soft(.06+.50*K+.40*U_+.08*Fl+.14*R_,9*s.u+.6);s.yy,s.xx=np.mgrid[0:s.H,0:s.W].astype(np.float32)
    def soft(s,v,k):
        """blur inside the same part only, so that light does not leak over an edge"""
        out=np.zeros((s.H,s.W),np.float32);v=v.astype(np.float32)
        for id_ in np.unique(s.i):
            if id_==0:continue
            m=(s.i==id_);ys,xs=np.nonzero(m);p=int(k*3)+3;sl=np.s_[max(0,ys.min()-p):ys.max()+p+1,max(0,xs.min()-p):xs.max()+p+1];w=m[sl].astype(np.float32);b=gb(v[sl]*w,k)/np.maximum(gb(w,k),1e-4);out[sl]=np.where(m[sl],b,out[sl])
        return out
    # ---- laying colour
    def over(s,c,a):a=np.clip(a,0,1)[...,None];s.C[...,:3]=s.C[...,:3]*(1-a)+np.asarray(c,np.float32)*a;s.C[...,3:]=s.C[...,3:]*(1-a)+a
    def mul(s,c,a):a=np.clip(a,0,1)[...,None];s.C[...,:3]*=1-(1-np.asarray(c,np.float32))*a
    def add(s,c,a):a=np.clip(a,0,1)[...,None];s.C[...,:3]+=(np.asarray(c,np.float32)*s.C[...,3:]-s.C[...,:3])*a       # lightens without leaving the shape
    def m(s,*ids):return gb(np.isin(s.i,ids).astype(np.float32),.55)
    def poly(s,p):
        p=[np.asarray(q)[:,:2] for q in p if len(q)>2];return PT.mask([[tuple(a) for a in q] for q in p],s.W,s.H) if p else np.zeros((s.H,s.W),np.float32)
    def fill(s,mk,rp,V,edge=.45,tint=0.,seed=0):
        w=mk;c=ramp(rp,V+.022*s.mid+.014*s.gran);s.over(np.clip(c+tint,0,1),w)
        if edge:e=np.clip((gb(w,1.4*s.u+.3)-gb(w,8*s.u+.8))*2.6,0,1)*w;s.mul(hx('#c98f6e'),e*edge)
    def strokes(s,mk,n,rp,dv,L_,w,a,fl=None,jit=.12,follow=1.,curl=.0,t0=.35,c=None,cj=.03,order='y',pw=None,V=None):
        """n pencil strokes inside a mask; tone = light at the root + dv"""
        ys,xs=np.nonzero(mk>.4)
        if not len(xs) or n<1:return
        n=int(n)
        if pw is None:j=s.rg.integers(0,len(xs),n)
        else:p=pw[ys,xs].astype(np.float64)+1e-9;j=s.rg.choice(len(xs),n,p=p/p.sum())
        X,Y=xs[j],ys[j];an=(np.arctan2(fl[Y,X,1],fl[Y,X,0]) if fl is not None else np.full(n,1.9))+s.rg.normal(0,jit,n);V_=s.V if V is None else V;cc=ramp(rp,V_[Y,X]+s.rg.uniform(*dv,n)) if c is None else np.broadcast_to(np.asarray(c,np.float32),(n,3));cc=np.clip(cc*(1+s.rg.normal(0,cj,(n,1))),0,1);l=s.rg.uniform(*L_,n)*s.u;k=s.rg.permutation(n) if order!='y' else np.argsort(Y+s.rg.normal(0,60*s.u,n))
        Q=np.ascontiguousarray(np.c_[X-np.cos(an)*l*.45,Y-np.sin(an)*l*.45,np.cos(an),np.sin(an),l,s.rg.uniform(*w,n)*s.u,cc,s.rg.uniform(*a,n),s.rg.normal(0,curl,n)/max(s.u,.2),np.full(n,t0)].astype(np.float32)[k]);M=np.ascontiguousarray((s.tooth*mk).astype(np.float32));PT.L.strokes(PT.P(s.C),s.W,s.H,PT.P(Q),n,PT.P(np.ascontiguousarray(fl.astype(np.float32))) if fl is not None else None,float(follow if fl is not None else 0),PT.P(M))
    def line(s,p,c,w=6.,a=.9,taper=(.25,.25),press=.18,mk=None,keep=None,k=1.):
        """a pencil line through pixel points; w in book pixels, thinner at the ends"""
        p=np.asarray(p,np.float32)[:,:2]
        if len(p)<2:return
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
        if d[-1]<1.5:return
        n=max(4,int(d[-1]/max(1.2,2.5*s.u)));t=np.linspace(0,d[-1],n);x=np.interp(t,d,p[:,0]);y=np.interp(t,d,p[:,1]);v=t/d[-1];g=max(3,n//14);pr=np.interp(v,np.linspace(0,1,g),s.rg.normal(0,1,g));e=np.minimum(1,v/.22)*(1-taper[0])+taper[0];f=np.minimum(1,(1-v)/.28)*(1-taper[1])+taper[1];al=np.full(n,a)*(1+.10*pr)
        if keep is not None:al=al*np.interp(t,d,np.asarray(keep,np.float32))
        Q=np.ascontiguousarray(np.c_[x,y,w*s.lw*e*f*(1+press*pr),np.clip(al,0,1)].astype(np.float32));c=np.asarray(c,np.float32);M=s.tooth*.5+.5
        if mk is not None:M=M*mk
        PT.L.line(PT.P(s.C),s.W,s.H,PT.P(Q),n,float(c[0]),float(c[1]),float(c[2]),PT.P(np.ascontiguousarray(M.astype(np.float32))))
    def outline(s,mk,c,w=6.,a=.9,vis=None,sm=5.,minlen=30,press=.22):
        """pencil line around a mask, only where vis allows it"""
        cs,_=cv2.findContours((mk>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        for z in cs:
            z=z[:,0,:].astype(np.float32)+.5;n=len(z)
            if n<minlen*s.u:continue
            a_=min(n-1,int(sm*4*s.u)+3);z=np.stack([gb(np.r_[z[-a_:,j],z[:,j],z[:a_,j]].reshape(-1,1),max(.8,sm*s.u)).ravel()[a_:-a_] for j in(0,1)],1);X=np.clip(z[:,0].astype(int),0,s.W-1);Y=np.clip(z[:,1].astype(int),0,s.H-1);ok=(X>2)&(Y>2)&(X<s.W-3)&(Y<s.H-3)
            if vis is not None:ok&=vis[Y,X]>0
            if ok.all():s.line(np.r_[z,z[:6]],c,w,a,(.9,.9),press);continue
            st=np.nonzero(ok&~np.roll(ok,1))[0]
            for b in st:
                e=b
                while ok[e%n] and e-b<n:e+=1
                if e-b>14*s.u:s.line(z[np.arange(b,e)%n],c,w,a,(.35,.35),press)
    def seen(s,p,eps=.035):X=np.clip(p[:,0].astype(int),0,s.W-1);Y=np.clip(p[:,1].astype(int),0,s.H-1);return (p[:,2]>=s.dep[Y,X]-eps)|(s.i[Y,X]==0)
    # ---- the face: every feature is drawn in face coordinates and put on the model
    def fp(s,xy,lift=.004):
        """the drawn face is flatter than a real one: the features lie between the model's face and a plane before it"""
        q=np.array(xy,np.float32).reshape(-1,2);q[:,0]+=s.z.dx;q=s.z.front(q,0,lift);c=max(0.,s.z.MH[2,2]);q[:,2]+=(.79-q[:,2])*.62*c*c;return s.z.at(q)
    def poly_f(s,ps,c,a,mk):s.over(c,s.poly([s.fp(q) for q in ps])*mk*a)
    def area(s,ids):return float(np.isin(s.i,ids).sum())/(1000*s.u)**2/2.2      # 1 = about a whole head
    def lineW(s,q,c,w,a,mk):
        """line with a given width at every point"""
        n=len(q);Q=np.ascontiguousarray(np.c_[np.asarray(q)[:,:2],np.asarray(w)*s.lw,np.full(n,a)].astype(np.float32));PT.L.line(PT.P(s.C),s.W,s.H,PT.P(Q),n,float(c[0]),float(c[1]),float(c[2]),PT.P(np.ascontiguousarray((mk*1.).astype(np.float32))))
