import sys,ctypes,math,time;sys.path.insert(0,'/tmp/art/lib')
import numpy as np,cv2
B=ctypes.CDLL('/tmp/art/zoey/libzoey.so');F=ctypes.c_float;fp=ctypes.POINTER(F);I=ctypes.c_int
B.setp.argtypes=[fp]*5;B.lights.argtypes=[fp];B.render.argtypes=[I,I,F,F,F,I,fp];B.floorshade.argtypes=[I,I,F,F,F,I,fp];B.project.argtypes=[I,fp,I,F,F,F,fp];B.rotate.argtypes=[I,fp,I,fp];B.down.argtypes=[fp];B.onfront.argtypes=[I,fp,I];B.flow.argtypes=[I,I,F,F,F,fp,fp];B.trail.argtypes=[fp,I,F,F,fp];B.trail.restype=I
ptr=lambda a:a.ctypes.data_as(fp)
FACE,EARL,EARR,HAIR,NECK,TOP,SLVL,SLVR,HANDL,HANDR,PANT,SHOEL,SHOER,TIE,PACK,SOCK,COLLAR,HEM,CUFFL,CUFFR,PCUFF,WAFER,SCOOP,CHERRY=range(1,25)
def R(ax,a):
    c,s=math.cos(a),math.sin(a);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax],np.float64)
D=math.pi/180
STAND=dict(SHL=(-.400,2.555,-.02),ELL=(-.585,2.07,-.02),WRL=(-.665,1.60,.12),FL=(-.05,-1,.12),NL=(.9,0,.3),SHR=(.400,2.555,-.02),ELR=(.585,2.07,-.02),WRR=(.665,1.60,.12),FR=(.05,-1,.12),NR=(-.9,0,.3),HIL=(-.245,1.20,0),KNL=(-.262,.80,.03),ANL=(-.275,.295,0),HIR=(.245,1.20,0),KNR=(.262,.80,.03),ANR=(.275,.295,0),TL=(-.16,0,1),TR=(.16,0,1))
class Zoey:
    """yaw: + turns the face to the right of the picture; pitch: + looks up; roll: + tilts the top of the head to the right. degrees"""
    def __init__(s,W,H,S,cx,cy,yaw=0,pitch=0,roll=0,byaw=0,broll=0,jaw=1.,head=False,pack=True,curl=(0.,0.),cam=3.,shift=(0,0,0),pose=None,ice=None,key=(-.55,.72,.55),rim=(.62,.46,-.62),kr=.5,rr=.2):
        p=np.zeros(64,np.float32);p[5]=jaw;p[6]=1. if head else 0.;p[7]=float(pack);p[8:10]=curl;p[10:13]=shift;j={**STAND,**(pose or {})};a=np.zeros((32,3),np.float32)
        for k,n in enumerate(('SHL','ELL','WRL','FL','NL','SHR','ELR','WRR','FR','NR','HIL','KNL','ANL','HIR','KNR','ANR','TL','TR')):a[k]=j[n]
        if ice:p[16]=1;p[17]=ice[2];a[18]=ice[0];a[19]=ice[1]
        s.J=j;s.ice=ice;s.MB=(R('z',-broll*D)@R('y',byaw*D)).astype(np.float32);s.MH=(R('z',-roll*D)@R('y',yaw*D)@R('x',-pitch*D)).astype(np.float32);s.MC=R('x',cam*D).astype(np.float32);s.dx=-.30*math.sin(yaw*D)*max(0,math.cos(yaw*D));p[15]=s.dx;s.p,s.a=p,a;s.l=np.array([*key,*rim,kr,rr],np.float32);s.W,s.H,s.S=W,H,S;s.x0=cx-W/2/S;s.y0=cy+H/2/S;s.use()
    def use(s):s.c=[np.ascontiguousarray(z) for z in(s.p,s.a,s.MH,s.MB,s.MC)];B.setp(*[ptr(z) for z in s.c]);B.lights(ptr(s.l))
    def g(s,spp=8):o=np.zeros((s.H,s.W,13),np.float32);B.render(s.W,s.H,s.S,s.x0,s.y0,spp,ptr(o));s.o=o;return o
    def flow(s):f=np.zeros((s.H,s.W,2),np.float32);B.flow(s.W,s.H,s.S,s.x0,s.y0,ptr(s.o),ptr(f));return f
    def floor(s,spp=16,q=4):
        w,h=s.W//q,s.H//q;o=np.zeros((h,w),np.float32);B.floorshade(w,h,s.S/q,s.x0,s.y0,spp,ptr(o));return cv2.resize(cv2.GaussianBlur(o,(0,0),1.5),(s.W,s.H),interpolation=cv2.INTER_CUBIC)
    def at(s,p,head=1):p=np.ascontiguousarray(np.asarray(p,np.float32).reshape(-1,3));o=np.zeros_like(p);B.project(len(p),ptr(p),int(head),s.S,s.x0,s.y0,ptr(o));return o
    def rot(s,p,head=1):p=np.ascontiguousarray(np.asarray(p,np.float32).reshape(-1,3));o=np.zeros_like(p);B.rotate(len(p),ptr(p),int(head),ptr(o));return o
    def front(s,xy,what=0,lift=0.):xy=np.asarray(xy,np.float32).reshape(-1,2);p=np.ascontiguousarray(np.c_[xy,np.zeros(len(xy))].astype(np.float32));B.onfront(len(p),ptr(p),what);p[:,2]+=lift;return p
    def hang(s):o=np.zeros(3,np.float32);B.down(ptr(o));return o
    def trail(s,p,n=60,step=.04,lift=0.):o=np.zeros((n,3),np.float32);k=B.trail(ptr(np.array(p,np.float32)),n,step,lift,ptr(o));return o[:k]
COL={FACE:(.99,.80,.62),EARL:(.98,.74,.55),EARR:(.98,.74,.55),HAIR:(.36,.23,.17),NECK:(.95,.68,.46),TOP:(.98,.92,.80),SLVL:(.96,.89,.76),SLVR:(.96,.89,.76),HANDL:(.99,.80,.62),HANDR:(.99,.80,.62),PANT:(.96,.62,.62),SHOEL:(.95,.95,.95),SHOER:(.95,.95,.95),TIE:(.90,.35,.28),PACK:(.93,.45,.68),SOCK:(1,1,1),COLLAR:(.93,.84,.70),HEM:(.93,.84,.70),CUFFL:(.93,.84,.70),CUFFR:(.93,.84,.70),PCUFF:(.90,.52,.54)}
def quick(z,spp=5,bg=(1,.97,.92)):
    o=z.g(spp);i=o[...,0].astype(int);c=np.ones((z.H,z.W,3),np.float32)*np.array(bg,np.float32);L=o[...,8:9]*np.array([.62,.58,.52])+o[...,10:11]*np.array([.42,.43,.46])+o[...,12:13]*.15+.18
    for k,v in COL.items():m=i==k;c[m]=(np.array(v)*np.minimum(L,1.12))[m]
    return np.clip(c,0,1)
def out(p,x):cv2.imwrite(p,cv2.cvtColor((np.clip(x,0,1)*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR))
if __name__=='__main__':
    t=time.time();a=[quick(Zoey(420,1000,170,0,2.75,yaw=y,byaw=y*.7)) for y in(0,35,80,180)];out('/tmp/art/zoey/m.png',np.hstack(a));print(round(time.time()-t,1),'s')
