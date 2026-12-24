# satin, lace, tulle, pearls, gold, blossoms
from paint import *
LK=LIGHT;HV=LK+A(0,0,1);HV=HV/np.linalg.norm(HV)
def grad4(w,stops):
    """colour along light 0..1 through given stops [(t,colour)...]"""
    t=np.array([q[0] for q in stops],np.float32);c=np.array([col(q[1])[0] for q in stops],np.float32);w=np.clip(w,0,1);return np.stack([np.interp(w,t,c[:,k]) for k in range(3)],-1).astype(np.float32)
def light(h,k=1.,L_=LK):
    x,y,z=normals(h,k);d=np.clip(x*L_[0]+y*L_[1]+z*L_[2],-1,1);s=np.clip(x*HV[0]+y*HV[1]+z*HV[2],0,1);return d,s,(x,y,z)
PINK=[(0,'#8e2f63'),(.22,'#c2527f'),(.45,'#ee86ab'),(.68,'#f9abc6'),(.86,'#ffcfe0'),(1,'#fff0f5')]
MINT=[(0,'#2f6f64'),(.25,'#4f9e8c'),(.48,'#7fc9b2'),(.70,'#a6e0cb'),(.88,'#cff3e4'),(1,'#f4fffa')]
IVORY=[(0,'#b58aa0'),(.25,'#dcb9c4'),(.5,'#f6e2df'),(.72,'#fff3ea'),(1,'#ffffff')]
LACE=[(0,'#a99ac0'),(.3,'#cfc3dc'),(.55,'#efe8f2'),(.8,'#fffaf8'),(1,'#ffffff')]
GOLD=[(0,'#5a2c0c'),(.20,'#8e4d14'),(.40,'#cf8a22'),(.58,'#f2bd45'),(.74,'#ffdf7e'),(.88,'#fff3c0'),(1,'#ffffff')]
class Sheet:
    """a picture in 'gown units' that takes cloth layers"""
    def __init__(s,x0,y0,x1,y1,sc):
        s.x0,s.y0,s.sc=x0,y0,sc;s.W,s.H=int((x1-x0)*sc),int((y1-y0)*sc);s.b=np.zeros((s.H,s.W,4),np.float32);yy,xx=np.mgrid[0:s.H,0:s.W].astype(np.float32);s.X=xx/sc+x0;s.Y=yy/sc+y0
    def m(s,p,line=0,clip=()):return mask(p,s.W,s.H,s.sc,-s.x0*s.sc,-s.y0*s.sc,clip,line)
    def over(s,rgb,a):a=a[...,None];s.b[...,:3]=s.b[...,:3]*(1-a)+rgb*a;s.b[...,3:]=s.b[...,3:]*(1-a)+a
    def cast(s,m,dx,dy,sg,k,c=(.36,.14,.30)):
        q=cv2.warpAffine(blur(m,sg*s.sc),np.float32([[1,0,dx*s.sc],[0,1,dy*s.sc]]),(s.W,s.H))*k*(1-m);s.b[...,:3]*=1-(1-A(*c))*q[...,None]
    def satin(s,m,h,st,k=1.,sp=.55,gl=22,ao=None,tex=.02,alpha=1.,seed=1,base=.5,amp=.62,out='#8a3a5c',outw=1.1,outa=.7,bounce=.12):
        d,q,(x,y,z)=light(h*s.sc,k);w=base+amp*(d-LK[2]*.86);w=w+bounce*np.clip(x*.55+y*.6,0,1)
        if ao is not None:w=w-ao
        if tex:w=w+tex*noise(s.W,s.H,2.2*s.sc,seed,2)
        c=grad4(w,st);r=(q**gl*sp+q**(gl*4)*sp*.6)[...,None];c=np.clip(c+(1-c)*r,0,1);s.over(c,m*alpha)
        if outa:
            e=np.clip(blur(m,.55*outw*s.sc)*(1-blur(m,.55*outw*s.sc))*4,0,1)*np.clip(m*1.6,0,1);s.over(np.broadcast_to(col(out)[0],c.shape),e*outa*alpha)
        return w
    def put(s,spr,x,y,sc=1.,rot=0.,sh=(1.2,2.6,2.2,.42),shc=(.34,.12,.26),a=1.):
        """a small sprite (premultiplied, 1 unit = spr.sc px) with its own soft shadow"""
        im,ps=spr;h,w=im.shape[:2];k=sc*s.sc/ps;R=int(math.hypot(w,h)*k/2+ (sh[2]*3+4 if sh else 2)*s.sc);px,py=(x-s.x0)*s.sc,(y-s.y0)*s.sc;ax,ay=int(px)-R,int(py)-R;n=2*R+1
        c_,s_=math.cos(rot)*k,math.sin(rot)*k;M=np.float32([[c_,-s_,px-ax-c_*w/2+s_*h/2],[s_,c_,py-ay-s_*w/2-c_*h/2]])
        q=cv2.warpAffine(im,M,(n,n),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_LINEAR);x0,y0,x1,y1=max(0,ax),max(0,ay),min(s.W,ax+n),min(s.H,ay+n)
        if x1<=x0 or y1<=y0:return
        B=s.b[y0:y1,x0:x1];
        if sh:
            t=blur(cv2.warpAffine(q[...,3],np.float32([[1,0,sh[0]*s.sc*sc],[0,1,sh[1]*s.sc*sc]]),(n,n)),sh[2]*s.sc*sc)[y0-ay:y1-ay,x0-ax:x1-ax]*sh[3];B[...,:3]*=1-(1-A(*shc))*t[...,None]
        q=q[y0-ay:y1-ay,x0-ax:x1-ax]*a;B[...]=B*(1-q[...,3:])+q
def small(R,ps):n=int(2*R*ps);yy,xx=np.mgrid[0:n,0:n].astype(np.float32);return (xx+.5)/ps-R,(yy+.5)/ps-R,n
def layer(im,rgb,a):a=a[...,None];im[...,:3]=im[...,:3]*(1-a)+rgb*a;im[...,3:]=im[...,3:]*(1-a)+a
def pearl(r=4.,ps=8,tint=(1.,.97,.95)):
    x,y,n=small(r+1,ps);d=np.sqrt(x*x+y*y)/r;im=np.zeros((n,n,4),np.float32);z=np.sqrt(np.clip(1-d*d,0,1));l=np.clip(x/r*LK[0]+y/r*LK[1]+z*LK[2],0,1);c=grad4(.18+.85*l,[(0,'#9a86a8'),(.35,'#d8c8d4'),(.62,'#f8eeea'),(1,'#ffffff')])*A(*tint);h=np.clip(1-np.sqrt((x/r+.34)**2+(y/r+.40)**2)/.30,0,1);c=c+(1-c)*h[...,None];b=np.clip(1-np.sqrt((x/r-.36)**2+(y/r-.46)**2)/.42,0,1)*.30;c=c+(A(1,.86,.88)-c)*b[...,None];layer(im,np.clip(c,0,1),np.clip((1-d)*r*ps*.8+.5,0,1));return im,ps
def gem(r=6.,c=((.86,.10,.26),(1.,.55,.66),(.42,.02,.12)),ps=8,sides=8,sy=1.):
    x,y,n=small(r+1.5,ps);y=y/sy;d=np.sqrt(x*x+y*y)/r;an=np.arctan2(y,x);im=np.zeros((n,n,4),np.float32);f=np.floor((an/(2*math.pi)+.5)*sides*2);v=np.random.default_rng(5).random(sides*2+2)[f.astype(int)%(sides*2)]
    lit=np.clip(.5+.5*(np.cos(an-math.atan2(LK[1],LK[0]))),0,1);w=np.where(d<.52,.55+.35*np.clip(-(x*.7+y)/r,-1,1),.25+.55*lit+.35*(v-.5));q=A(*c[2])*(1-np.clip(w*2,0,1)[...,None])+A(*c[0])*np.clip(w*2,0,1)[...,None];q=q*(1-np.clip(w*2-1,0,1)[...,None])+A(*c[1])*np.clip(w*2-1,0,1)[...,None]
    h=np.clip(1-np.sqrt((x/r+.30)**2+(y/r+.34)**2)/.20,0,1);q=q+(1-q)*h[...,None];layer(im,np.clip(q,0,1),np.clip((1-d)*r*ps*.8+.5,0,1));return im,ps
def blossom(R=20.,ps=5,seed=0,leaf=True,petal=((1.,1.,1.),(1.,.90,.90),(.86,.74,.86)),heart=((.93,.24,.30),(1.,.80,.30))):
    """a five-petalled tung blossom, two leaves behind it"""
    r=np.random.default_rng(seed);x,y,n=small(R*1.55,ps);im=np.zeros((n,n,4),np.float32);d=np.sqrt(x*x+y*y);an=np.arctan2(y,x)
    if leaf:
        for a0 in(.42+r.normal(0,.1),math.pi-.42+r.normal(0,.1)):
            u=(x*math.cos(a0)+y*math.sin(a0))/(R*1.42);v=(-x*math.sin(a0)+y*math.cos(a0))/(R*.42);w=np.maximum(0,np.sin(np.clip(u,0,1)*math.pi))**.75;m=np.clip((w-abs(v))*R*.42*ps*.6+.5,0,1)*(u>0)*(u<1);vein=np.exp(-(v*9)**2)*.25+.10*np.cos((u*16-abs(v)*3))*(abs(v)>.12);c=grad4(np.clip(.58-.30*v*(1 if math.sin(a0)<.9 else 1)+vein,0,1),[(0,'#2c6b55'),(.35,'#4f9f7d'),(.65,'#86c9a4'),(1,'#d6f2dc')]);layer(im,c,m)
            layer(im,np.broadcast_to(A(.14,.36,.30),c.shape),np.clip(blur(m,.5*ps)*(1-blur(m,.5*ps))*4,0,1)*m*.55)
    rot=r.random()*6.28
    for k in[0,2,4,1,3]:
        a0=rot+k*2*math.pi/5;u=x*math.cos(a0)+y*math.sin(a0);v=-x*math.sin(a0)+y*math.cos(a0);U=u/R;q=.60*np.sin(np.clip(U*1.02,0,1)**.62*math.pi*.80)**.9*R*(1-.0*U);tip=1-.10*np.exp(-(v/(R*.10))**2);inside=(np.minimum(q-abs(v),(tip-U)*R*1.1));m=np.clip(inside*ps*.8+.5,0,1)*(U>0)
        sh=blur(m,R*.07*ps);im[...,:3]*=1-(1-A(.66,.45,.62))*(sh*.55*(1-m))[...,None]
        t=np.clip(U,0,1);l=.70+.24*np.clip(-(x*LK[0]*-1+y*LK[1]*-1)/R,-1,1)-.16*np.exp(-((v)/(R*.05))**2)*(t<.75)+.10*(abs(v)/(R*.4));c=grad4(l,[(0,'#b79ac4'),(.35,'#e2cfe0'),(.62,'#fbf1f2'),(1,'#ffffff')]);g=np.exp(-(t/.34)**2)[...,None];c=c*(1-g*.75)+A(*heart[0])*.75*g*.55+A(1.,.72,.62)*.75*g*.45;ray=np.exp(-(t/.55)**2)*np.clip(np.cos(np.arctan2(v,u+1e-3)*26),0,1)*.30;c=c*(1-ray[...,None])+A(.93,.36,.42)*ray[...,None];layer(im,np.clip(c,0,1),m)
        e=np.clip(blur(m,.55*ps)*(1-blur(m,.55*ps))*4,0,1)*m;layer(im,np.broadcast_to(A(.62,.36,.48),c.shape),e*.50)
    for k in range(9):
        a0=k*.698+r.random()*.3;q=R*(.17+.05*r.random());px,py=q*math.cos(a0),q*math.sin(a0);dd=np.sqrt((x-px)**2+(y-py)**2);layer(im,np.broadcast_to(A(*heart[1]),x.shape+(3,)),np.clip((R*.060-dd)*ps+.5,0,1));layer(im,np.ones(x.shape+(3,),np.float32),np.clip((R*.024-np.sqrt((x-px+R*.02)**2+(y-py+R*.02)**2))*ps+.5,0,1)*.9)
    layer(im,np.broadcast_to(A(.98,.62,.22),x.shape+(3,)),np.clip((R*.085-d)*ps+.5,0,1));return im,ps
def star_glint(r=10.,ps=6,c=(1.,1.,.94)):
    x,y,n=small(r*1.1,ps);d=np.sqrt(x*x+y*y)/r;g=np.exp(-(d*5.5)**2)*1.;a=np.exp(-abs(x)/r*22)*np.clip(1-abs(y)/r,0,1)**2.2+np.exp(-abs(y)/r*22)*np.clip(1-abs(x)/r,0,1)**2.2+.5*np.exp(-(d*2.6)**2)*.35;a=np.clip(g+a,0,1);return np.dstack([np.broadcast_to(A(*c),(n,n,3))*a[...,None],a]).astype(np.float32),ps
