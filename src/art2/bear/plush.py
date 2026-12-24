# style: sewn plush toy - short dense pile, button eyes, embroidered nose and mouth, felt pads, seams
from film import *
def thread(img,pts,w,c,G,shadow=.5,twist=True):
    """a sewn thread through pixel points, drawn in linear light on an RGBA picture"""
    H,W=img.shape[:2];p=np.array(pts,np.float32);d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];n=max(4,int(d[-1]/.7));t=np.linspace(0,d[-1],n);x=np.interp(t,d,p[:,0]);y=np.interp(t,d,p[:,1]);x0,x1,y0,y1=int(max(0,x.min()-w*3)),int(min(W,x.max()+w*3)),int(max(0,y.min()-w*3)),int(min(H,y.max()+w*3));yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);best=np.full(xx.shape,1e9,np.float32);side=np.zeros_like(best);tt=np.zeros_like(best);tx=np.gradient(x);ty=np.gradient(y);l=np.hypot(tx,ty)+1e-6;tx/=l;ty/=l
    for i in range(n):
        dx=xx-x[i];dy=yy-y[i];q=dx*dx+dy*dy;m=q<best;best[m]=q[m];side[m]=(dx*-ty[i]+dy*tx[i])[m];tt[m]=t[i]
    r=np.sqrt(best);a=np.clip(w-r+.5,0,1);s=np.clip(side/w,-1,1);z=np.sqrt(np.clip(1-s*s,0,1));tw=.5+.5*np.sin(tt/w*2.4+s*2.2) if twist else 1.;L=np.clip(.35+.55*z-.35*s*0+.0,0,1)*(.62+.38*tw);B=img[y0:y1,x0:x1];sh=np.clip(1-(r-w)/(w*1.6),0,1)*(r>w*.6)*shadow;sh=np.roll(sh,int(w*.7),0);B[...,:3]*=(1-sh*(1-a))[...,None];C=hexl(c)*(L[...,None]*np.array([2.6,2.45,2.3],np.float32)*.62)+(tw*z**6*.06)[...,None] if twist else hexl(c)*L[...,None]*1.6;B[...]=B*(1-a[...,None])+np.dstack([C,np.ones_like(a)])*a[...,None]
def surf(b,o,x,y,head=1,z0=1.2):
    """pixel where the line x,y (head or body space) meets the visible surface: search along z"""
    best=None
    for z in np.linspace(z0,-.2,160):
        p=b.at(x,y,z,head);X,Y=int(p[0]),int(p[1])
        if 0<=X<b.W and 0<=Y<b.H and o[Y,X,0]>0 and o[Y,X,1]>=p[2]-.012:return p[0],p[1]
    p=b.at(x,y,.5,head);return p[0],p[1]
def plush(W=1240,H=1290,S=470,q=2,n=3300000,spp=14):
    b=Bear(W*q,H*q,S*q,pads=1.,eye=.138,eyefur=.26,eyez=.030,sock=.112,mouth=0.,seams=.020,lumps=.0075,key=(-.52,.74,.60),rim=(.62,.46,-.62),kr=.34);o=b.g(spp);i=o[...,0].astype(int);G=np.array([2.7,2.55,2.34, .95,1.05,1.35, 1.15,1.16,1.24, .66,.52,.42],np.float32)
    A=np.zeros((b.H,b.W,3),np.float32);A[...]=hexl('#151012');A[i==MUZ]=hexl('#a88358');c=shadehard(o,G,A,0.)*.6;nz=(noise2(b.H,b.W,3.2*q,5)*.5+.5)[...,None]
    m=i==PAD;c[m]=(shadehard(o,G,hexl('#b98a6e')*(.82+.36*nz),.02,8))[m]                                   # felt pads
    m=(i==EYEL)|(i==EYER);p=o[...,5:8];R=b.p['eye'];s=np.where(i==EYEL,-1.,1.)[...,None];cc=np.concatenate([s*EX,np.full_like(s,EY),np.full_like(s,EZ-R+b.p['eyez'])],-1);nn=(p-cc)/R
    def spot(x,y,w,h_,k=.10,sq=3.):q_=(abs((nn[...,0]-x)/w)**sq+abs((nn[...,1]-y)/h_)**sq)**(1/sq);return np.clip((1-q_)/k+.5,0,1)
    rr=np.hypot(nn[...,0],nn[...,1]);hx0=np.where(i==EYEL,-.32,-.25);C=hexl('#100a09')*(.6+.8*np.clip(o[...,10:11],0,1))+hexl('#a35a2a')*(np.clip(-nn[...,1]*.9+.05,0,1)**1.8*np.clip(1.06-rr,0,1)*2.0)[...,None]+(spot(hx0,.40,.25,.26)*2.6+spot(.34,-.42,.12,.10,.3,2)*.8)[...,None]*lin([1.,.99,.97]);ring=np.clip((rr-.885)/.03+.5,0,1)[...,None];lt=np.clip(o[...,8:9]*.9+o[...,10:11]*.6,.12,1.3);C=C*(1-ring)+ring*hexl('#7d655c')*lt*(1.1-.5*np.clip((rr-.90)/.1,0,1))[...,None];c[m]=C[m]
    # nose: satin stitch
    m=i==NOSE;N=o[...,2:5];th=np.sin(p[...,0]*430+3*np.sin(p[...,1]*60)*.15);N=N+1e-9;n2=N.copy();n2[...,0]+=.42*th;n2/=np.linalg.norm(n2,axis=-1,keepdims=True);o2=o.copy();o2[...,2:5]=n2;c[m]=(shadehard(o2,G,hexl('#241a1b')*(.75+.5*(th[...,None]*.5+.5)),.55,16))[m]
    a=(i>0).astype(np.float32);bf=np.dstack([c*a[...,None],a]).astype(np.float32);dep=np.ascontiguousarray(o[...,1])
    prm=np.array([.050,.30,.85,.42,.034,2.1*q/2,1.3,.42,13,.40,.95,6,.20,0],np.float32);pal=np.concatenate([hexl(x) for x in('#130e10','#3f383a','#4c3f3b','#a07a50','#f0d2a6','#c9b184','#fff5df','#a5785c','#443d3f')]).astype(np.float32)
    k=B.fur(b.W,b.H,b.S,b.x0,b.y0,n,ptr(prm),ptr(pal),ptr(G),ptr(dep),ptr(bf),5);print('hairs',k)
    # embroidery
    w=.0125*b.S;P_=lambda *q_:[surf(b,o,x,y) for x,y in q_];t=np.linspace(0,1,14)
    thread(bf,P_(*[(0.,1.462-.085*u) for u in t]),w,'#2a1d1d',G)
    for s_ in(-1,1):thread(bf,P_(*[(s_*(.150*u),1.377-.058*math.sin(u*math.pi*.86)+.030*u*u) for u in t]),w,'#2a1d1d',G)
    for s_ in(-1,1):
        for x in(-.085,0,.085):thread(bf,[surf(b,o,s_*.32+x*(1-.12*u)+.0,.030+.120*u,0) for u in t],w*.95,'#d9bd8f',G)
    H_=(-1.01,1.31)
    for a_ in(-.62,-.02,.58):thread(bf,[surf(b,o,H_[0]+math.sin(a_)*(.135+.075*u),H_[1]+.02+math.cos(a_)*(.115+.075*u),0) for u in t],w*.8,'#d9bd8f',G) if False else None
    return b,o,bf
def noise2(H,W,sc,seed):
    r=np.random.default_rng(seed);a=np.zeros((H,W),np.float32);k=1.
    for j in range(3):a+=k*cv2.resize(r.standard_normal((int(H/sc)+3,int(W/sc)+3)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);k*=.6;sc=max(1.5,sc/2)
    return np.clip(a/2.4,-1,1)
if __name__=='__main__':
    t=time.time();full=len(sys.argv)>1;b,o,f=plush() if full else plush(660,700,254,2,900000,6);keep('plush',b,f);print(round(time.time()-t,1),'s')
