# style: picture book - watercolour washes, coloured pencil along the fur, thin brown lines, paper
from film import *
import paint as PT
from plush import surf
rg=np.random.default_rng(8)
def noise(H,W,sc,seed,oct=4,fall=.55):
    r=np.random.default_rng(seed);a=np.zeros((H,W),np.float32);k=1.;t=0
    for j in range(oct):a+=k*cv2.resize(r.standard_normal((int(H/sc)+3,int(W/sc)+3)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);t+=k*k;k*=fall;sc=max(1.4,sc/2)
    return a/math.sqrt(t)
gb=lambda a,s:cv2.GaussianBlur(a,(0,0),s) if s>.2 else a
def ss(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def book(W=1240,H=1290,S=470,q=2,k=1.,spp=12):
    b=Bear(W*q,H*q,S*q,claws=1.,pads=1.,eye=.150,key=(-.55,.72,.55),rim=(.62,.46,-.62),kr=.5);o=b.g(spp);d=b.dirs();H_,W_=b.H,b.W;u=S*q/940.          # u: 1 at full size
    i=o[...,0].astype(int);yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32);C=np.ones((H_,W_,4),np.float32);paper=hx('#fffaf0');C[...,:3]=paper
    tooth=noise(H_,W_,3.0*u,1,3);T1=np.clip(.62+.55*tooth,0,1).astype(np.float32);gran=noise(H_,W_,5*u,2,3);big=noise(H_,W_,240*u,3,3);mid=noise(H_,W_,60*u,4,4)
    wob=np.stack([noise(H_,W_,46*u,5,3),noise(H_,W_,46*u,6,3)],-1)*3.4*u
    warp=lambda m,z=1.:cv2.remap(m.astype(np.float32),xx+wob[...,0]*z,yy+wob[...,1]*z,cv2.INTER_LINEAR)
    def over(c,a):a=np.clip(a,0,1)[...,None];C[...,:3]=C[...,:3]*(1-a)+np.asarray(c,np.float32)*a
    def mul(c,a):a=np.clip(a,0,1)[...,None];C[...,:3]*=1-(1-np.asarray(c,np.float32))*a
    def wash(m,c,a=1.,edge=.30,soft=3.,gr=.13,z=1.,c2=None):
        """a transparent wash: pigment settles in the paper and gathers at the rim"""
        w=gb(warp(m,z),soft*u);e=np.clip((gb(w,2.2*u)-gb(w,9*u))*3.2,0,1)*w;t=a*w*(1+gr*gran+.10*mid);cc=np.asarray(c,np.float32) if c2 is None else np.asarray(c,np.float32)*(1-ss(-.9,.9,big+.5*mid))[...,None]+np.asarray(c2,np.float32)*ss(-.9,.9,big+.5*mid)[...,None];mul(cc,t);mul(cc,e*edge*3*a);return w
    # ---------- the floor: one loose cool wash
    f=b.floor(26);sh=np.clip(1-f,0,1);bear=(i>0).astype(np.float32);sh=gb(sh.astype(np.float32),14*u);wash(ss(.08,.60,sh),hx('#dccfd6'),.95,.18,9.,.10,2.);wash(ss(.42,.90,sh),hx('#c4b2c0'),.8,.12,9.,.10,2.)
    over(paper,warp(bear,.6)*.96)
    fur=(i==HEAD)|((i>=EARL)&(i<=LEGR))|(i==MUZ);reg=np.round(d[...,3]).astype(int);p0,p1,p2=[b.at(*z)[:2] for z in((0,1.3,.80),(.1,1.3,.80),(0,1.4,.80))];Mi=np.linalg.inv(np.array([(p1-p0)/.1,(p2-p0)/.1]).T);hx_=(xx-p0[0])*Mi[0,0]+(yy-p0[1])*Mi[0,1];hy_=(xx-p0[0])*Mi[1,0]+(yy-p0[1])*Mi[1,1]+1.3-1.45*hx_**2;md=(np.clip((1-np.sqrt((hx_/.172)**2+((hy_-1.296)/.108)**2))*60*u+.5,0,1)*np.clip((1.310-hy_)*b.S+.5,0,1)).astype(np.float32);mw=((i==TONGUE)|(i==MOUTH))&(md<.5);tan=(fur&(reg==1))|mw;fur=fur|mw;ear=fur&(reg==3);px,py,pz=[o[...,j] for j in(5,6,7)];ax=abs(px);v=(abs(py-.800-.62*ax**1.25)<.088-.052*np.clip(ax/.46,0,1))&(ax<.50)&(pz>.05)&(i>=BODY)&(i<=ARMR);blk=fur&~tan&~ear&~v
    K,R_,U,Am,Fl=[o[...,8+j] for j in range(5)];V=gb((.10+.62*K+.34*U+.10*Fl).astype(np.float32),7*u);V=V+.045*mid
    B=blk.astype(np.float32)
    # ---------- colours by light: every region has its own five tones, and every pencil stroke takes its tone from the light under it
    RP=dict(blk=[(0,'#211a1f'),(.28,'#372d33'),(.52,'#54484f'),(.74,'#81747b'),(1.,'#c6bac0')],tan=[(0,'#a4693f'),(.30,'#cb935f'),(.55,'#e8ba87'),(.78,'#f8dab2'),(1.,'#fff3dc')],ear=[(0,'#7d443c'),(.35,'#b67466'),(.62,'#dba391'),(1.,'#f6d3c2')],v=[(0,'#c5a06e'),(.28,'#e6cb9e'),(.50,'#f8e9ca'),(.72,'#fff7e2'),(1.,'#fffdf6')])
    def ramp(n,w):
        t=[z[0] for z in RP[n]];c=np.array([hx(z[1]) for z in RP[n]]);w=np.clip(w,0,1);return np.stack([np.interp(w,t,c[:,z]) for z in range(3)],-1).astype(np.float32)
    V=np.clip(gb((.04+.60*K+.27*U+.06*Fl+.16*R_).astype(np.float32),5*u),0,1.05);tint=np.dstack([-.012*big,-.004*big,.020*big])
    for n,m in(('blk',B),('tan',tan),('ear',ear),('v',v)):
        w=gb(warp(m.astype(np.float32),.45),1.6*u);c=ramp(n,V+.035*mid+.02*gran)+(tint if n=='blk' else 0);over(np.clip(c,0,1),w);e=np.clip((gb(w,1.6*u)-gb(w,7*u))*3.,0,1)*w;mul(hx('#8d7a76'),e*.55)
    fl=np.ascontiguousarray(d[...,:2]);fl=np.dstack([gb(fl[...,0],3*u),gb(fl[...,1],3*u)]).astype(np.float32);nn=np.hypot(fl[...,0],fl[...,1])+1e-5;fl/=nn[...,None]
    swirl=noise(H_,W_,120*u,31,2)*.22
    def strokes(m,n,rp,dv,L_,w,a,pw=None,jit=.14,curl=.005,cj=.035,t0=.30,tm=T1,follow=.55,c=None):
        """n strokes on mask m; tone = light at the root + dv"""
        ys,xs=np.nonzero(m>.4)
        if not len(xs):return
        n=int(n*k)
        if pw is None:j=rg.integers(0,len(xs),n)
        else:p=pw[ys,xs].astype(np.float64)+1e-9;j=rg.choice(len(xs),n,p=p/p.sum())
        X,Y=xs[j],ys[j];an=np.arctan2(fl[Y,X,1],fl[Y,X,0])+swirl[Y,X]+rg.normal(0,jit,n);ln=np.clip(d[Y,X,2],.22,1.2);cc=ramp(rp,V[Y,X]+rg.uniform(*dv,n)) if c is None else np.broadcast_to(np.asarray(c,np.float32),(n,3));cc=np.clip(cc*(1+rg.normal(0,cj,(n,1)))+rg.normal(0,cj*.35,(n,3)),0,1);l=rg.uniform(*L_,n)*u*(.40+.60*ln)
        o_=np.argsort(Y+rg.normal(0,60*u,n));Q=np.c_[X-np.cos(an)*l*.35,Y-np.sin(an)*l*.35,np.cos(an),np.sin(an),l,rg.uniform(*w,n)*u*(.55+.45*ln),cc,rg.uniform(*a,n),rg.normal(0,curl,n)/u,np.full(n,t0)].astype(np.float32)[o_];Q=np.ascontiguousarray(Q);PT.L.strokes(PT.P(C),W_,H_,PT.P(Q),n,PT.P(np.ascontiguousarray(fl)),follow,PT.P(tm))
    T2=np.clip(T1*.45+.62,0,1).astype(np.float32);dark=np.clip(1.05-V,0.03,1)**1.3;lite=np.clip(V-.38,0,1)**1.4+.002
    strokes(B,5200,'blk',(-.16,.06),(46,92),(4.5,8.5),(.35,.62),None,.13,tm=T2);strokes(B,7600,'blk',(-.26,-.06),(38,80),(2.8,5.2),(.45,.80),None,.15,tm=T2);strokes(B,5600,'blk',(.05,.20),(36,78),(2.4,4.4),(.40,.72),lite,.13,tm=T2);strokes(B,1700,'blk',(.22,.42),(34,70),(1.8,3.2),(.45,.80),lite**1.5,.12,tm=T2);strokes(B,900,'blk',(0,0),(34,66),(2.,3.4),(.30,.55),None,.2,c=hx('#8a5d48'));strokes(B,600,'blk',(0,0),(34,66),(2.,3.4),(.25,.45),None,.2,c=hx('#7f88ad'))
    strokes(tan,1700,'tan',(-.20,.0),(18,38),(2.2,4.),(.35,.65),None,.25,tm=T2);strokes(tan,1300,'tan',(.06,.24),(18,38),(1.8,3.2),(.45,.8),None,.25,tm=T2);strokes(tan,420,'tan',(-.42,-.22),(14,28),(1.5,2.4),(.35,.6),dark,.3)
    strokes(ear,900,'ear',(-.25,.02),(24,48),(2.4,4.2),(.35,.65),None,.22,tm=T2);strokes(ear,500,'ear',(.10,.30),(22,42),(1.8,3.),(.4,.7),None,.22,tm=T2)
    vv=cv2.dilate(v.astype(np.uint8),np.ones((int(5*u)|1,)*2));strokes(vv,1000,'v',(-.12,.10),(34,64),(3.2,6.),(.65,.95),None,.16,tm=T2);strokes(v,520,'v',(-.40,-.18),(26,50),(1.8,3.),(.35,.6),dark,.18);strokes(vv,420,'v',(.15,.35),(28,56),(2.,3.6),(.6,.95),None,.16,tm=T2)
    vb=((cv2.dilate(v.astype(np.uint8),np.ones((int(13*u)|1,)*2))-cv2.erode(v.astype(np.uint8),np.ones((3,3))))>0)&(blk);strokes(vb,520,'blk',(-.2,.05),(26,50),(2.4,4.2),(.6,.9),None,.22,tm=T2)
    # ---------- lines: short overlapping pencil strokes along the outlines
    dep=o[...,1].copy();dep[i==0]=-3
    def contour(m,c,w,a,step=15,L_=(20,36),flick=.35,vis=None,off=0.,jit=.10):
        cs,_=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);R=[]
        for z in cs:
            z=z[:,0,:].astype(np.float32);n=len(z)
            if n<40*u:continue
            zs=np.stack([gb(np.r_[z[-40:,j],z[:,j],z[:40,j]].reshape(-1,1),4*u).ravel()[40:-40] for j in(0,1)],1) if n>90 else z
            for e in np.arange(0,n,step*u*.8):
                j=int(e);p=zs[j];g=zs[(j+6)%n]-zs[(j-6)%n];g=g/(np.hypot(*g)+1e-5);X,Y=int(np.clip(p[0],2,W_-3)),int(np.clip(p[1],2,H_-3))
                if X<=3 or Y<=3 or X>=W_-4 or Y>=H_-4:continue
                if vis is not None and not vis[Y,X]:continue
                fd=fl[Y,X];s=1. if (g*fd).sum()>=0 else -1.;t=g*s*(1-flick)+fd*flick;an=math.atan2(t[1],t[0])+rg.normal(0,jit);l=rg.uniform(*L_)*u;R.append([p[0]-math.cos(an)*l*.45,p[1]-math.sin(an)*l*.45,math.cos(an),math.sin(an),l,rg.uniform(*w)*u,*np.clip(np.asarray(c)*(1+rg.normal(0,.06)),0,1),rg.uniform(*a),rg.normal(0,.004)/u,.3])
        if R:Q=np.ascontiguousarray(np.array(R,np.float32));PT.L.strokes(PT.P(C),W_,H_,PT.P(Q),len(Q),None,0.,PT.P(np.clip(T1+.15,0,1)))
    ln=hx('#2e1c1b');contour(gb(bear,1.5*u)>.5,ln,(3.4,5.6),(.65,.95),10,(24,46),.40)
    for part,wd in((0,(2.6,4.4)),(3,(2.6,4.2)),(4,(2.6,4.2)),(5,(2.6,4.2)),(1,(2.4,4.))):
        pm=b.part(part);ed=gb(pm,2*u)>.5;near=cv2.erode(dep,np.ones((int(7*u)|1,int(7*u)|1)));far=cv2.dilate(dep,np.ones((int(7*u)|1,int(7*u)|1)));vis=((far-near)>.045)&(i>0);vis=cv2.dilate(vis.astype(np.uint8),np.ones((3,3)))>0;contour(ed,hx('#231820'),wd,(.55,.9),11,(20,38),.40,vis)
    contour(ear,hx('#5b342c'),(2.,3.2),(.4,.7),12,(16,30),.5);tb=((cv2.dilate(tan.astype(np.uint8),np.ones((int(9*u)|1,)*2))-cv2.erode(tan.astype(np.uint8),np.ones((int(9*u)|1,)*2)))>0)&(md<.3)&(i!=NOSE)&(i!=EYEL)&(i!=EYER);strokes(tb,900,'tan',(-.16,.10),(26,46),(2.4,4.2),(.65,.95),None,.16,tm=T2);strokes(tb,260,'tan',(.12,.28),(24,42),(2.,3.2),(.6,.9),None,.16,tm=T2);eb=(cv2.dilate(ear.astype(np.uint8),np.ones((int(15*u)|1,)*2))>0)&~ear&(i>0);strokes(eb,420,'blk',(-.2,.05),(26,50),(2.2,3.8),(.55,.85),None,.3,tm=T2)
    # ---------- pads, claws
    for id_,c1,c2,cl in((PAD,'#f3bfae','#e0a898','#7a3f38'),(CLAW,'#fdf5e6','#ecdcc2','#5a3d33')):
        m=(i==id_);over(paper,gb(m.astype(np.float32),.8*u));wash(m,hx(c1),1.,.3,1.2,.08,.3);wash(m*(1-ss(.45,.9,V)),hx(c2),.7,.1,3.,.1,.3);contour(m,hx(cl),(1.8,2.8),(.6,.9),8,(10,20),0.)
        if id_==PAD:strokes(m,160,'blk',(0,0),(16,30),(1.6,2.6),(.3,.55),dark,.5,c=hx('#bb7468'));
    # ---------- mouth, tongue, nose
    pr=lambda x,y,z=1.2,h=1:np.array(surf(b,o,x,y,h,z),np.float32);over(paper,gb(md,1*u));wash(md,hx('#a5433f'),1.,.2,1.2,.08,.2);wash(md,hx('#b9696a'),.8,.2,2.,.08,.2);tg=(i==TONGUE);tg=tg&(md>.3);over(paper,gb(tg.astype(np.float32),1*u)*.95);wash(tg,hx('#f7a9a2'),1.,.35,1.2,.06,.2);wash(tg*(1-ss(.5,1.,V)),hx('#ee9490'),.5,.1,3.,.06,.2);contour(tg,hx('#8f3233'),(1.8,2.8),(.5,.8),8,(12,22),0.);contour(md,hx('#5a201f'),(2.6,4.2),(.7,.95),7,(14,26),0.,None,0,.05)
    m=(i==NOSE);over(paper,gb(m.astype(np.float32),.8*u));wash(m,hx('#5d4a50'),1.,.2,1.2,.08,.2);wash(m*(1-ss(.35,1.0,gb(K.astype(np.float32),3*u))),hx('#6a565c'),.95,.1,3.,.08,.2);strokes(m,420,'blk',(0,0),(16,32),(1.8,3.),(.40,.75),dark,.9,c=hx('#21171b'));contour(m,hx('#1d1216'),(2.6,4.),(.75,.95),7,(12,24),0.,None,0,.04);c_=pr(-.040,1.560);yyx=((xx-c_[0])/(30*u))**2+((yy-c_[1])/(11*u))**2;over(hx('#fffaf6'),ss(1.15,.65,yyx)*.88)
    # ---------- eyes, drawn like Zoey's: dark, one big light, brown glow below
    em=gb(cv2.dilate(((i==EYEL)|(i==EYER)).astype(np.float32),np.ones((int(5*u)|1,)*2)),1.6*u);over(hx('#21140f'),ss(.25,.65,em))
    for s in(-1,1):
        c0=b.at(s*EX,EY,EZ);R=b.p['eye']*b.S*.92;ex,ey=(xx-c0[0]),(yy-c0[1]);r=np.sqrt((ex/R)**2+(ey/(R*1.10))**2)+.012*mid;over(hx('#2a1a16'),ss(1.22,1.04,r)*.55);over(hx('#1b100e'),ss(1.02,.96,r));bw=ss(.94,.60,np.sqrt((ex/(R*.98))**2+((ey-R*.10)/(R*1.02))**2))*ss(-.10,.85,ey/R)*(r<.93);over(hx('#8a4d28'),bw*.85);bw=np.exp(-((np.hypot(ex,ey-R*.16)-R*.60)/(R*.14))**2)*ss(.15,.9,ey/R);over(hx('#d99a5a'),bw*.70*(.75+.25*T1));pu=ss(.60,.52,np.hypot(ex/R,(ey+R*.06)/(R*1.06)));over(hx('#120a0a'),pu*.96)
        over(hx('#fffdf8'),ss(1.12,.90,np.sqrt(((ex+R*.30)/(R*.27))**2+((ey+R*.42)/(R*.31))**2)));over(hx('#fffdf8'),ss(1.2,.8,np.hypot((ex-R*.36)/(R*.12),(ey-R*.40)/(R*.12)))*.85)
        t=np.linspace(math.pi*1.06,math.pi*1.94,40);pts=np.stack([c0[0]+np.cos(t)*R*1.06,c0[1]+np.sin(t)*R*1.17],1);w_=(3.+5.5*np.sin(np.linspace(0,math.pi,40))**.7)*u;Q=np.ascontiguousarray(np.c_[pts,w_,np.full(40,.95)],np.float32);PT.L.line(PT.P(C),W_,H_,PT.P(Q),40,.10,.05,.05,None)
        lo=np.stack([c0[0]+np.cos(t-math.pi)*R*1.13,c0[1]+np.sin(t-math.pi)*R*1.22],1)[6:-6];Q=np.ascontiguousarray(np.c_[lo,np.full(len(lo),2.*u),np.full(len(lo),.30)],np.float32);PT.L.line(PT.P(C),W_,H_,PT.P(Q),len(lo),.62,.52,.52,None)
    # rosy cheeks in pencil, as on Zoey's face
    for s in(-1,1):
        c0=pr(s*.545,1.44);m=np.exp(-(((xx-c0[0])/(62*u))**2+((yy-c0[1])/(42*u))**2));over(hx('#d9807c'),m*.40);Q=[]
        for j in range(9):Q.append([c0[0]+(j-4)*13*u+rg.normal(0,2)*u,c0[1]-14*u+rg.normal(0,3)*u,-.35,.94,rg.uniform(22,34)*u,2.6*u,*hx('#f0a09a'),.55,0,.4])
        Q=np.ascontiguousarray(np.array(Q,np.float32));PT.L.strokes(PT.P(C),W_,H_,PT.P(Q),len(Q),None,0.,PT.P(T1))
    # ---------- paper
    C[...,:3]*=(1+.011*np.clip(noise(H_,W_,2.4*u,11,2),-2,2)+.008*noise(H_,W_,9*u,12,2))[...,None];al=np.maximum(gb(cv2.dilate(bear,np.ones((int(5*u)|1,)*2)),1.5*u),ss(.30,.55,(paper-C[...,:3]).mean(-1))*(cv2.dilate(bear,np.ones((int(81*u)|1,)*2))>0));return b,o,np.clip(C[...,:3],0,1),al
if __name__=='__main__':
    import time;t=time.time();full=len(sys.argv)>1;c,al=[down(z,2) if full else z for z in (book() if full else book(1240,1290,470,1,1.,6))[2:]];out('/tmp/art/bear/book.png',c);np.savez('/tmp/art/bear/s_book.npz',img=c.astype(np.float16),al=al.astype(np.float16),bg=np.broadcast_to(hx('#fffaf0'),c.shape).astype(np.float16));print(round(time.time()-t,1),'s')
