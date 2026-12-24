# style: soft 3D film fur
from model import *
B.fur.argtypes=[I,I,F,F,F,I,fp,fp,fp,fp,fp,I];B.fur.restype=I
def lin(c):c=np.asarray(c,np.float32);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4).astype(np.float32)
def hexl(h):return lin([int(h[i:i+2],16)/255 for i in(1,3,5)])
def tone(x,ex=1.):
    """soft shoulder, colours stay clean"""
    x=np.maximum(x*ex,0);a=x*(1+x/6.)/(1+x*.78);return np.clip(np.where(a<=.0031308,a*12.92,1.055*np.maximum(a,1e-8)**(1/2.4)-.055),0,1)
def eyes(o,b,G,iris=('#1c0c07','#54290f','#b8702a'),pupil=.66,look=(0.,.07)):
    """wet eyes: iris, pupil, soft-box reflection, warm glow at the lower edge. returns linear colour for eye pixels"""
    i=o[...,0];m=(i==EYEL)|(i==EYER);p=o[...,5:8];R=b.p['eye'];s=np.where(i==EYEL,-1.,1.)[...,None];c=np.concatenate([s*EX,np.full_like(s,EY),np.full_like(s,EZ-R)],-1);n=(p-c)/R;gx,gy=look;d=np.stack([n[...,0]-gx+.10*s[...,0]*-1*0,n[...,1]-gy],-1);r=np.hypot(d[...,0],d[...,1]);a=np.arctan2(d[...,1],d[...,0]);k=lin([0,0,0]);c0,c1,c2=[hexl(q) for q in iris]
    fib=.5+.5*np.sin(a*46+4*np.sin(a*9));t=np.clip((r-pupil*.9)/(.93-pupil*.9),0,1);low=np.clip(-d[...,1]*.9+.25,0,1)*np.clip(1.15-abs(d[...,0]),0,1);C=c0+(c1-c0)*(1-abs(t*2-1)**1.5)[...,None]*(.6+.5*fib[...,None]);C=C+c2*(low**2.2)[...,None]*(.75+.45*fib[...,None])*np.clip(1-(t-.5)**2*3,0,1)[...,None]*.9;C=C*(1-np.clip((r-pupil)/-.05,0,1)[...,None]*.97);ring=np.clip((r-.90)/.12,0,1)[...,None];C=C*(1-ring*.9)
    top=np.clip((d[...,1]-.25)/.7,0,1)[...,None];C=C*(1-.55*top)
    def spot(x,y,w,h_,s_=.06,sq=2.):q=(abs((n[...,0]-x)/w)**sq+abs((n[...,1]-y)/h_)**sq)**(1/sq);return np.clip((1-q)/s_+.5,0,1)
    hx0=np.where(i==EYEL,-.30,-.24)*1.;sp=spot(hx0,.38,.27,.29,.10,2.4)*3.2+spot(.34,-.38,.13,.12,.25)*1.5+spot(hx0+.38,.54,.080,.066,.3)*1.2;C=C+sp[...,None]*lin([1.,.985,.96]);fr=(1-np.clip(n[...,2],0,1))[...,None]**4;C=C+fr*.05*np.array([.8,.85,1.]);return m,C.astype(np.float32)
def shadehard(o,G,alb,spec=.4,pw=60,rough=.0):
    """nose, tongue, claws, pads: smooth materials in the same light"""
    N=o[...,2:5];K,R_,U,Am,Fl=[o[...,8+k:9+k] for k in range(5)];L=np.array([-.50,.74,.60]);L/=np.linalg.norm(L);h=L+np.array([0,0,1.]);h/=np.linalg.norm(h);s=np.clip((N*h).sum(-1,keepdims=True),0,1);return (alb*(K*G[0:3]+R_*G[3:6]+U*G[6:9]+Fl*G[9:12])+s**pw*spec*np.clip(K*2+.15,0,1)*G[0:3]*.5).astype(np.float32)
def hx(h):return np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],np.float32)
def backdrop(b,q=2,top='#fff8ec',bot='#fdebd2',shadow='#a98272',k=.95):
    """display colours at the final size: soft paper-white wall and the shadow on the floor"""
    W,H=b.W//q,b.H//q;yy=np.linspace(0,1,H,dtype=np.float32)[:,None,None];c=hx(top)*(1-yy)+hx(bot)*yy;f=cv2.resize(b.floor(28),(W,H),interpolation=cv2.INTER_AREA);f=cv2.GaussianBlur(f,(0,0),3)[...,None];return c*(1-(1-f)*(1-hx(shadow))*k)
def comp(f,bg,q=2,ex=1.):
    x=down(f,q);a=np.clip(x[...,3:],0,1);c=tone(x[...,:3]/np.maximum(a,1e-4),ex);return c*a+bg*(1-a)
def keep(name,b,f,ex=1.):
    """final picture, and the bear alone for other backgrounds"""
    c=comp(f,backdrop(b),2,ex);out(f'/tmp/art/bear/{name}.png',c);np.savez(f'/tmp/art/bear/s_{name}.npz',img=c.astype(np.float16),al=np.clip(down(f[...,3]),0,1).astype(np.float16),bg=np.broadcast_to(backdrop(b,2,k=0.),c.shape).astype(np.float16))
def out(p,x):cv2.imwrite(p,cv2.cvtColor((np.clip(x,0,1)*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR))
def down(x,q=2):return cv2.resize(x,(x.shape[1]//q,x.shape[0]//q),interpolation=cv2.INTER_AREA)
def film(W=1150,H=1290,S=470,q=2,n=900000,spp=20,test=False):
    b=Bear(W*q,H*q,S*q,claws=1.,pads=1.,eye=.160,eyefur=.13,sock=.112,key=(-.52,.72,.58),rim=(.60,.46,-.64),kr=.26);o=b.g(spp);i=o[...,0].astype(int);G=np.array([3.3,3.0,2.62, 2.1,2.35,3.3, 1.05,1.10,1.28, .62,.46,.36],np.float32)
    reg=np.round(b.dirs()[...,3]);A=np.zeros((b.H,b.W,3),np.float32);A[...]=hexl('#120d0f');A[reg==1]=hexl('#b58758');c=shadehard(o,G,A,0.)*.55;so=o.copy();ks=1.6*S*q/470
    for id_ in(NOSE,TONGUE,PAD,CLAW,MOUTH):          # smooth parts: take the grain out of the light, inside the part only
        w_=(i==id_).astype(np.float32);ys,xs=np.nonzero(w_)
        if not len(xs):continue
        z_=int(9*q);sl=np.s_[max(0,ys.min()-z_):ys.max()+z_,max(0,xs.min()-z_):xs.max()+z_];ww=cv2.GaussianBlur(w_[sl],(0,0),ks)
        for k in range(8,13):v_=cv2.GaussianBlur(o[sl][...,k]*w_[sl],(0,0),ks)/np.maximum(ww,1e-4);t_=so[sl];t_[...,k]=np.where(w_[sl]>0,v_,t_[...,k])
    for k,(a_,sp,pw) in {NOSE:('#1c1416',1.5,38),TONGUE:('#e8686e',.8,40),PAD:('#8a5548',.10,14),CLAW:('#5d4a42',.9,50)}.items():m=i==k;c[m]=shadehard(so,G,np.broadcast_to(hexl(a_),A.shape),sp,pw)[m]
    # inside of the mouth
    inn=i==MOUTH;dp=np.clip((o[...,7]-.60)/.20,0,1)[...,None];c[inn]=((shadehard(so,G,np.broadcast_to(hexl('#9a2f38'),A.shape),.25,30)*.8+hexl('#6b1620')*.35)*(.30+.70*dp))[inn]
    m,C=eyes(o,b,G);sh=np.clip(o[...,8:9]*.55+o[...,10:11]*.9,0,1.15);c[m]=(C*(.35+.65*sh)+0)[m];a=(i>0).astype(np.float32);bf=np.dstack([c*a[...,None],a]).astype(np.float32);dep=o[...,1].copy()
    prm=np.array([.104,.80,.05,.50,.046,1.9*q/2,.15,1.05,46,.28,.95,6,.18,0],np.float32);pal=np.concatenate([hexl(x) for x in('#0a0708','#332b2d','#4c3932','#a4784c','#f2d2a6','#b0946c','#fff6e0','#8d6353','#382f31')]).astype(np.float32)
    m=B.fur(b.W,b.H,b.S,b.x0,b.y0,n,ptr(prm),ptr(pal),ptr(G),ptr(np.ascontiguousarray(dep)),ptr(bf),3);print('hairs',m);return b,o,bf
if __name__=='__main__':
    t=time.time();full=len(sys.argv)>1;b,o,f=film(1240,1290,470,2,2900000,14) if full else film(660,700,254,2,700000,6);keep('film',b,f);print(round(time.time()-t,1),'s')
