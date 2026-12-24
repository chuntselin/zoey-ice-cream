import sys,ctypes,math,time;sys.path.insert(0,'/tmp/art/lib')
import numpy as np,cv2
B=ctypes.CDLL('/tmp/art/bear/libbear.so');F=ctypes.c_float;fp=ctypes.POINTER(F);I=ctypes.c_int
B.setp.argtypes=[fp,I];B.socket_.argtypes=[F];B.lights.argtypes=[fp];B.render.argtypes=[I,I,F,F,F,I,fp];B.floorshade.argtypes=[I,I,F,F,F,I,fp];B.dirs.argtypes=[I,I,F,F,F,fp];B.partmask.argtypes=[I,I,F,F,F,I,fp];B.project.argtypes=[fp,I,F,F,F,fp]
ptr=lambda a:a.ctypes.data_as(fp)
HEAD,MUZ,NOSE,EARL,EARR,BODY,ARML,ARMR,LEGL,LEGR,EYEL,EYER,MOUTH,TONGUE,PAD,CLAW,EARIN,GROUND=range(1,19)
BASE=dict(pitch=.10,byaw=.06,hyaw=.10,hroll=.075,eye=.118,mouth=1.,claws=0.,pads=0.,seams=0.,lumps=0.,hpitch=-.04,eyefur=.13,eyez=0.,sock=.135)
EX,EY,EZ=.322,1.672,.652
class Bear:
    def __init__(s,W,H,S,key=(-.50,.74,.60),rim=(.64,.42,-.62),kr=.24,rr=.20,**k):
        p={**BASE,**k};s.p=p;B.socket_(p['sock']);a=np.zeros(16,np.float32);a[:10]=[p['pitch'],p['byaw'],p['hyaw'],p['hroll'],p['eye'],p['mouth'],p['claws'],p['pads'],p['seams'],p['lumps']];a[11]=p['hpitch'];a[12]=p['eyefur'];a[13]=p['eyez'];s.par=a;B.setp(ptr(a),16);l=np.array([*key,*rim,kr,rr],np.float32);B.lights(ptr(l));s.W,s.H,s.S=W,H,S;s.x0=-W/2/S-.045;s.y0=H/S-.16
    def g(s,spp=8):
        o=np.zeros((s.H,s.W,13),np.float32);B.render(s.W,s.H,s.S,s.x0,s.y0,spp,ptr(o));return o
    def floor(s,spp=16,q=4):
        w,h=s.W//q,s.H//q;o=np.zeros((h,w),np.float32);B.floorshade(w,h,s.S/q,s.x0,s.y0,spp,ptr(o));return cv2.resize(cv2.GaussianBlur(o,(0,0),1.5),(s.W,s.H),interpolation=cv2.INTER_CUBIC)
    def part(s,k):o=np.zeros((s.H,s.W),np.float32);B.partmask(s.W,s.H,s.S,s.x0,s.y0,k,ptr(o));return o
    def dirs(s):o=np.zeros((s.H,s.W,4),np.float32);B.dirs(s.W,s.H,s.S,s.x0,s.y0,ptr(o));return o
    def at(s,x,y,z,head=1):a=np.array([x,y,z],np.float32);o=np.zeros(3,np.float32);B.project(ptr(a),head,s.S,s.x0,s.y0,ptr(o));return o
def vmark(p):
    """the cream V on the chest, in body space: 0..1"""
    x,y=abs(p[...,0]),p[...,1];c=.800+.62*x**1.25;t=.070-.045*np.clip(x/.44,0,1);return np.clip((t-abs(y-c-.0))/.012+.5,0,1)*(x<.50)*(p[...,2]>.05)
if __name__=='__main__':
    t=time.time();W,H,S=620,700,250;b=Bear(W,H,S,claws=1,pads=1);o=b.g(6);i=o[...,0].astype(int);al={HEAD:(.16,.145,.15),MUZ:(.80,.61,.42),NOSE:(.05,.04,.045),EARL:(.16,.145,.15),EARR:(.16,.145,.15),BODY:(.16,.145,.15),ARML:(.16,.145,.15),ARMR:(.16,.145,.15),LEGL:(.16,.145,.15),LEGR:(.16,.145,.15),EYEL:(.05,.03,.02),EYER:(.05,.03,.02),TONGUE:(.95,.45,.45),PAD:(.62,.42,.36),CLAW:(.8,.74,.66)}
    c=np.zeros((H,W,3),np.float32)
    for k,v in al.items():c[i==k]=v
    v=vmark(o[...,5:8])*((i==BODY)|(i==ARML)|(i==ARMR));c=c*(1-v[...,None])+np.array([.95,.88,.72])*v[...,None]
    L=o[...,8:9]*np.array([2.2,2.0,1.7])+o[...,9:10]*np.array([1.2,1.3,1.8])+o[...,10:11]*np.array([.75,.80,.95])+o[...,12:13]*np.array([.4,.33,.28]);q=np.clip((c*L)**(1/2.2),0,1);bg=np.array([1.,.957,.886])*(.62+.38*b.floor(10)[...,None]);m=(i>0)[...,None];q=q*m+bg*(1-m)
    cv2.imwrite('/tmp/art/bear/m.png',cv2.cvtColor((q*255).astype(np.uint8),cv2.COLOR_RGB2BGR));print(round(time.time()-t,1),'s')
