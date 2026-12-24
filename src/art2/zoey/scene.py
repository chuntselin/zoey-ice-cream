# Zoey hands the bear an ice cream: a page in the picture-book style
from sheets import *
sys.path.insert(0,'/tmp/art/bear')
W,H=2000,1680;GY=1500
def bear(k,x,y):
    """the bear of style 1, cut out: premultiplied colour, alpha, the shadow it throws"""
    z=np.load('/tmp/art/bear/s_book.npz');c,a,g=[z[n].astype(np.float32) for n in('img','al','bg')];w=(a<.004).astype(np.float32);s=np.clip(c/np.maximum(g,.05),0,1);d=gb(w,40);far=np.dstack([gb(s[...,j]*w,40) for j in range(3)])/np.maximum(d,1e-3)[...,None];s=np.where((w>0)[...,None],s,np.minimum(far,1));p=np.clip(c-g*s*(1-a[...,None]),0,1);M=np.float32([[k,0,x-620*k],[0,k,y-1218*k]]);f=lambda q,b=0:cv2.warpAffine(gb(q,.42/k) if k<.75 else q,M,(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR,borderValue=b);sh=gb(1-s.mean(-1),3);m=np.zeros_like(a);m[30:-6,30:-30]=1;return np.dstack([f(p),f(a)]),f((sh*gb(m,12)).astype(np.float32))
class Page:
    """watercolour on paper"""
    def __init__(s,seed=3):s.C=np.ones((H,W,3),np.float32)*hx('#fffaf0');s.rg=np.random.default_rng(seed);s.yy,s.xx=np.mgrid[0:H,0:W].astype(np.float32);s.gran=noise(H,W,5,2,3);s.mid=noise(H,W,60,4,4);s.big=noise(H,W,300,5,3);s.tooth=np.clip(.62+.5*noise(H,W,2.8,1,3),0,1)
    def wash(s,m,c,a=1.,edge=.35,soft=1.6,c2=None,v=None):
        w=gb(m.astype(np.float32),soft);e=np.clip((gb(w,2.2)-gb(w,9))*3,0,1)*w;t=np.clip(a*w*(1+.10*s.gran+.13*s.mid),0,1);cc=np.asarray(hx(c),np.float32)
        if c2 is not None:k=(ss(-.9,.9,s.big+.4*s.mid) if v is None else v)[...,None];cc=cc*(1-k)+hx(c2)*k
        s.C*=1-(1-cc)*t[...,None];s.C*=1-(1-np.minimum(cc*1.0,1))*(e*edge)[...,None]
    def cover(s,m,c,a=1.):w=(gb(m.astype(np.float32),1.2)*a)[...,None];s.C[...]=s.C*(1-w)+hx(c)*w
    def strokes(s,x,y,an,l,w,c,a,follow=None):
        n=len(x);C4=np.ascontiguousarray(np.dstack([s.C,np.ones((H,W),np.float32)]).astype(np.float32));c=np.asarray(c,np.float32);c=np.broadcast_to(c,(n,3)) if c.ndim==1 else c;Q=np.ascontiguousarray(np.c_[x,y,np.cos(an),np.sin(an),l,w,c,np.broadcast_to(a,n),s.rg.normal(0,.010,n),np.full(n,.8)].astype(np.float32));PT.L.strokes(PT.P(C4),W,H,PT.P(Q),n,None,0.,PT.P(s.tooth));s.C=C4[...,:3].copy()
def ridge(s,y,amp,sc,seed,oct=3):x=np.arange(W)/sc;r=np.random.default_rng(seed);v=np.zeros(W);k=1.;f=1.;return (y-amp*sum(np.interp(np.arange(W),np.linspace(0,W,int(W/(sc/2**o))+3),r.standard_normal(int(W/(sc/2**o))+3))*.55**o for o in range(oct))).astype(np.float32)
def blob(s,x,y,rx,ry,seed,n=9,am=.10):a=np.arctan2(s.yy-y,s.xx-x);r=np.random.default_rng(seed);w=1+sum(am/(1+.25*k)*math.sin(1)*np.sin(k*a+r.uniform(0,6.28))*r.uniform(.4,1) for k in range(2,n));return np.clip((w-np.hypot((s.xx-x)/rx,(s.yy-y)/ry))*min(rx,ry)*.8+.5,0,1).astype(np.float32)
def landscape():
    s=Page();yy,xx=s.yy,s.xx;t=ss(1000,0,yy);cl=np.maximum.reduce([blob(s,330,250,250,64,1),blob(s,480,205,150,74,2),blob(s,190,225,110,50,3),blob(s,1540,190,270,62,4),blob(s,1700,150,150,70,5),blob(s,1420,165,110,46,6)]);cl=gb(cl,9);s.wash(np.clip(t*1.15,0,1)*(1-.93*cl),'#bfe0ec',.95,.0,40,c2='#d6e8ee');s.wash(cl*ss(150,300,yy),'#dfe6ee',.45,.0,14)
    hz=930;far=ridge(s,hz-190,70,520,11);m=np.clip(yy-far[None,:]+.5,0,1);fade=ss(hz+140,hz-160,yy);s.wash(m,'#c2d9e4',.95,.25,1.5,c2='#cfe0e4');s.C[...]=s.C+(hx('#fdf6e6')-s.C)*(m*(1-fade)*.75)[...,None]
    md=ridge(s,hz-60,62,420,12);m=np.clip(yy-md[None,:]+.5,0,1);s.cover(m,'#f7f8ea',.80);s.wash(m,'#b7d6c2',.95,.30,1.5,c2='#c6dfc0')
    nr=ridge(s,hz+40,20,640,13,2);m=np.clip(yy-nr[None,:]+.5,0,1);s.cover(m,'#fbf8e6',.9);s.wash(m,'#cfe2a2',1.,.35,1.6,c2='#dfe9ae',v=ss(hz,H,yy+60*s.big));s.wash(m*ss(1180,1640,yy),'#c6dc98',.55,.0,30)
    # a path that comes forward
    u=np.clip((yy-nr[None,:].mean())/(H-nr.mean()),0,1);cx=1010+250*np.sin(u*2.7+.35)*(1-u)**.8-60*u;hw=26+560*u**1.55;w=np.clip((hw-np.abs(xx-cx)+10*s.mid+6*s.gran)*.5,0,1)*(yy>nr[None,:]+4);s.cover(w,'#fff6e2',.94);s.wash(w,'#f1dcb9',.95,.35,1.4,c2='#f6e6ca')
    # round trees far away and one near the edge
    for x,y,r_,sd,c1,c2,c3 in((150,905,86,31,'#a3cb8c','#bcd99a','#7fae74'),(262,935,60,32,'#afd295','#c6dfa2','#88b47a'),(1800,880,104,33,'#9fc88a','#b9d798','#78a86f'),(1690,930,62,34,'#b2d49a','#c8e0a6','#8ab67c'),(1925,935,70,35,'#a9cf90','#c0dc9e','#82b076')):
        tr=np.clip((r_*.10-np.abs(xx-x-3*np.sin(yy*.04)))+.5,0,1)*((yy>y)&(yy<y+r_*1.25));s.cover(tr,'#fdf2df',.9);s.wash(tr,'#b88f6a',.95,.4,1.);b=blob(s,x,y-r_*.45,r_,r_*.98,sd,11,.16);s.cover(b,'#fbfbe8',.95);s.wash(b,c1,1.,.45,1.4,c2=c2);s.wash(b*blob(s,x+r_*.22,y-r_*.12,r_*.86,r_*.72,sd+50,9,.2),c3,.42,.0,7)
        n=int(r_*3);a=s.rg.uniform(0,6.28,n);q=np.sqrt(s.rg.uniform(0,1,n))*.93;px,py=x+np.cos(a)*q*r_,y-r_*.45+np.sin(a)*q*r_*.96;s.strokes(px,py,s.rg.uniform(.6,1.4,n),s.rg.uniform(7,15,n),s.rg.uniform(1.6,3.,n),np.array([hx(c3)*k for k in s.rg.uniform(.80,1.12,n)]),s.rg.uniform(.25,.55,n))
    # grass in pencil, small flowers
    n=5200;y=nr.mean()+30+(H-nr.mean()-30)*s.rg.uniform(0,1,n)**.80;x=s.rg.uniform(0,W,n);iy,ix=np.clip(y.astype(int),0,H-1),np.clip(x.astype(int),0,W-1);ok=(w[iy,ix]<.15)&(y>nr[ix]+14);x,y=x[ok],y[ok];d=(y-nr.mean())/(H-nr.mean());n=len(x);o=np.argsort(y);x,y,d=x[o],y[o],d[o];col=np.array([hx(c) for c in('#8fb86a','#a4c678','#7aa65e','#bcd58a')])[s.rg.integers(0,4,n)];s.strokes(x,y,-math.pi/2+s.rg.normal(0,.28,n),(7+34*d)*s.rg.uniform(.6,1.3,n),(1.4+2.6*d)*s.rg.uniform(.7,1.2,n),col,s.rg.uniform(.35,.75,n))
    for k in range(86):
        yv=nr.mean()+50+(H-nr.mean()-70)*s.rg.uniform(0,1)**.9;xv=s.rg.uniform(0,W);iy,ix=int(min(H-1,yv)),int(min(W-1,xv))
        if w[iy,ix]>.05 or (420<xv<1700 and yv>1330 and yv<1560):continue
        d=(yv-nr.mean())/(H-nr.mean());r_=3.2+9.5*d;c=hx(['#f7a8b8','#ffd76e','#fffaf2','#f9b48c','#c9b2e6'][s.rg.integers(5)]);s.strokes(np.array([xv]),np.array([yv+r_*2.6]),np.array([-math.pi/2]),np.array([r_*2.6]),np.array([1.3+1.6*d]),hx('#7ea661'),.8)
        a=np.arange(5)*2*math.pi/5+s.rg.uniform(0,1);px,py=xv+np.cos(a)*r_*.62,yv+np.sin(a)*r_*.50
        for X,Y in zip(px,py):q=np.s_[max(0,int(Y-r_*2)):int(Y+r_*2),max(0,int(X-r_*2)):int(X+r_*2)];e=np.clip((r_*.60-np.hypot(xx[q]-X,yy[q]-Y))+.5,0,1);ed=np.clip(1-np.abs(np.hypot(xx[q]-X,yy[q]-Y)-r_*.58)/1.2,0,1)*.45;s.C[q]=s.C[q]*(1-e[...,None])+c*e[...,None];s.C[q]*=1-(1-c*.72)*ed[...,None]
        q=np.s_[max(0,int(yv-r_)):int(yv+r_),max(0,int(xv-r_)):int(xv+r_)];e=np.clip((r_*.34-np.hypot(xx[q]-xv,yy[q]-yv))+.5,0,1);s.C[q]=s.C[q]*(1-e[...,None])+hx('#f2b63e')*e[...,None]
    return s.C
def scene(q=2,spp=9,S=286,kb=.86):
    B=landscape();zx=610;w,h=1040,1500;z=Zoey(w*q,h*q,S*q,.02,h/2/S-.18,yaw=22,byaw=15,roll=6,pitch=0,pose=GIVE,curl=(.05,1.0),ice=grip(GIVE,.98));s=Pic(z,spp);f=z.floor(16);zoey(s,'open','laugh',(.016,.004));C=cv2.resize(s.C,(w,h),interpolation=cv2.INTER_AREA);f=gb(cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA),3);x0,y0=zx-w//2,GY-(h-int(.18*S))
    bb,bs=bear(kb,1420,GY+16);SH=hx('#a99db4')
    sh=np.zeros((H,W),np.float32);sh[y0:y0+h,x0:x0+w]=np.clip(1-f,0,1)[:H-y0];m=np.zeros_like(sh);m[y0:y0+h,x0+20:x0+w-20]=1;sh*=gb(m,14);B=B*(1-(np.clip(sh*.95,0,1)*.80)[...,None]*(1-SH));B=B*(1-(np.clip(bs*2.3,0,1)*.80)[...,None]*(1-SH))
    def ground(x,y,a,b,k):
        nonlocal B
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d=np.hypot((xx-x-a*.10)/a,(yy-y)/b);B=B*(1-(np.clip(1.15-d,0,1)**1.25*k)[...,None]*(1-hx('#7e6a86')))
    ft=[z.at([(sx*.30,.02,.14)],0)[0]/q for sx in(-1,1)]
    for fx,fy,_ in ft:ground(x0+fx+8,y0+fy+6,112,22,.62);ground(x0+fx+4,y0+fy+5,74,11,.70)
    ground(zx+60,GY+2,300,40,.34);ground(1420+40,GY+12,330,46,.40)
    for dx in(-112,132):ground(1420+dx+8,GY+15,122,22,.62);ground(1420+dx+3,GY+14,86,12,.70)
    B=bb[...,:3]+B*(1-bb[...,3:]);r=B[y0:y0+h,x0:x0+w];r[...]=C[...,:3]+r*(1-C[...,3:]);u=1.;return np.clip(B*(1+.012*np.clip(noise(H,W,2.4,11,2),-2,2)+.009*noise(H,W,9,12,2))[...,None],0,1)
if __name__=='__main__':
    t=time.time();q=int(sys.argv[1]) if len(sys.argv)>1 else 1;I=scene(q,9 if q>1 else 5);pic(I).save(OUT+'小羽和台灣黑熊.jpg',quality=94,subsampling=0);out('/tmp/art/zoey/sc.png',cv2.resize(I,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA));print(round(time.time()-t,1),'s')
