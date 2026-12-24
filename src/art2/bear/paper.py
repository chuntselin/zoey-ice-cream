# style: layered paper - every part is several sheets, cut like fur, lit from the upper left
from film import *
import paint as PT,cairocffi as cairo
from book import noise,gb,ss
from plush import surf
rp=np.random.default_rng(21)
def paper(W=1240,H=1290,S=470,q=2):
    b=Bear(W*q,H*q,S*q,claws=1.,pads=1.,eye=.140);H_,W_=b.H,b.W;u=S*q/940.;yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32);C=backdrop(b,1,k=0.).astype(np.float32).copy();C=np.broadcast_to(C,(H_,W_,3)).copy();BG=C.copy();AL=np.zeros((H_,W_),np.float32)
    # paper texture: fibres and a fine tooth, one large map that every sheet samples at another place
    F=np.zeros((H_,W_,4),np.float32);n=int(9000*u*u);an=rp.uniform(0,6.28,n);Q=np.ascontiguousarray(np.c_[rp.uniform(0,W_,n),rp.uniform(0,H_,n),np.cos(an),np.sin(an),rp.uniform(14,60,n)*u,rp.uniform(1.2,2.6,n)*u,np.repeat(rp.choice([0.,1.],(n,1)),3,1),rp.uniform(.10,.34,n),rp.normal(0,.03,n)/u,np.full(n,.3)].astype(np.float32));PT.L.strokes(PT.P(F),W_,H_,PT.P(Q),n,None,0.,None);tx=(F[...,0]-F[...,3]*.5)*1.0+.050*noise(H_,W_,2.6*u,41,3)+.035*noise(H_,W_,22*u,42,3)
    nm=lambda m:np.clip(m,0,1).astype(np.float32)
    def sheet(m,c,h=9.,tex=1.,grad=.10,rim=1.,blurk=.62,op=.46):
        """lay one cut sheet on the picture. h = height above what lies below, in pixels at full size"""
        nonlocal C
        m=nm(m);ys,xs=np.nonzero(m>.5)
        if not len(xs):return
        h=h*u;pad=int(h*3+12*u);y0,y1,x0,x1=max(0,ys.min()-pad),min(H_,ys.max()+pad),max(0,xs.min()-pad),min(W_,xs.max()+pad);sl=np.s_[y0:y1,x0:x1];M=m[sl];B=C[sl];AL[sl]=1-(1-AL[sl])*(1-M)
        for k_,o_ in((1.,op),(.35,op*.72)):sh=cv2.warpAffine(M,np.float32([[1,0,h*.62*k_],[0,1,h*1.0*k_]]),(M.shape[1],M.shape[0]));sh=gb(sh,max(.8,h*blurk*k_))*(1-M)*o_;B*=1-(1-hx('#4a3040'))*sh[...,None]
        ry,rx=rp.integers(0,H_),rp.integers(0,W_);t=np.roll(np.roll(tx,ry,0),rx,1)[sl];Y,X=yy[sl],xx[sl];g=1+grad*(1-((X-xs.min())/(xs.max()-xs.min()+1)*.8+(Y-ys.min())/(ys.max()-ys.min()+1)*1.2))
        col_=hx(c)*g[...,None]*(1+t[...,None]*.42*tex)+t[...,None]*.035*tex
        e1=np.clip(M-cv2.warpAffine(gb(M,1.1*u),np.float32([[1,0,2.0*u],[0,1,2.6*u]]),(M.shape[1],M.shape[0])),0,1)*M;e2=np.clip(M-cv2.warpAffine(gb(M,1.1*u),np.float32([[1,0,-1.8*u],[0,1,-2.4*u]]),(M.shape[1],M.shape[0])),0,1)*M
        col_=col_+(1-col_)*(e1*.42*rim)[...,None];col_=col_*(1-(e2*.38*rim)[...,None]);B[...]=B*(1-M[...,None])+np.clip(col_,0,1)*M[...,None]
    fl=b.dirs();fl=np.dstack([gb(fl[...,0],14*u),gb(fl[...,1],14*u)])
    def draw(polys):
        su=cairo.ImageSurface(cairo.FORMAT_A8,W_,H_);c=cairo.Context(su);c.set_antialias(cairo.ANTIALIAS_BEST)
        for p in polys:
            c.move_to(*p[0])
            for z in p[1:]:c.curve_to(*z) if len(z)==6 else c.line_to(*z)
            c.close_path();c.fill()
        su.flush();return np.frombuffer(su.get_data(),np.uint8).reshape(H_,su.get_stride())[:,:W_].astype(np.float32)/255
    def fringe(m,w=26,L_=(30,48),mix_=.55,where=None,flow=None,inset=6,jit=.10):
        """cut the edge of a sheet into pointed locks that follow the fur"""
        cs,_=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);P=[]
        for z in cs:
            z=z[:,0,:].astype(np.float32);n=len(z)
            if n<60*u:continue
            a=int(30*u)+1;zz=np.stack([gb(np.r_[z[-a:,j],z[:,j],z[:a,j]].reshape(-1,1),6*u).ravel()[a:-a] for j in(0,1)],1);e=0.
            while e<n:
                wd=w*u*rp.uniform(.75,1.3);j=int(e)%n;e+=wd*.62;p=zz[j];g=zz[(j+8)%n]-zz[(j-8)%n];g/=np.hypot(*g)+1e-5;nr=np.array([g[1],-g[0]]);X,Y=int(np.clip(p[0]+nr[0]*4,0,W_-1)),int(np.clip(p[1]+nr[1]*4,0,H_-1))
                if m[Y,X]>.5:nr=-nr
                if where is not None and not where[int(np.clip(p[1],0,H_-1)),int(np.clip(p[0],0,W_-1))]:continue
                X,Y=int(np.clip(p[0]-nr[0]*10*u,0,W_-1)),int(np.clip(p[1]-nr[1]*10*u,0,H_-1));f_=fl[Y,X] if flow is None else np.array(flow);f_=f_/(np.hypot(*f_)+1e-5);t=nr*(1-mix_)+f_*mix_;t/=np.hypot(*t)+1e-5;t_=math.atan2(t[1],t[0])+rp.normal(0,jit);t=np.array([math.cos(t_),math.sin(t_)]);l=rp.uniform(*L_)*u;s_=g;o=p-nr*inset*u;A_,B_=o-s_*wd*.62,o+s_*wd*.62;T_=p+t*l;P.append([tuple(A_),(*(A_+t*l*.45-s_*wd*.05),*(T_-t*l*.30-s_*wd*.10),*T_),(*(T_-t*l*.30+s_*wd*.10),*(B_+t*l*.45+s_*wd*.05),*B_)])
        return np.maximum(m,draw(P)) if P else m
    pr=lambda x,y,h=1,z=1.2:np.array(surf(b,o_,x,y,h,z),np.float32);o_=b.g(1);dt=lambda m:cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)
    head,ears,body,al,ar,legs,muz=[b.part(k) for k in(0,1,2,3,4,5,6)];both=np.maximum.reduce([head,ears,body,al,ar,legs])
    K=['#2b2529','#353034','#443d42','#534a50','#635a60']
    # shadow on the wall and on the table
    f=b.floor(20)[...,None];C*=1-(1-f)*(1-hx('#a98272'))*.75
    # legs, then the body in rows, from the ground up
    sheet(fringe(legs,24,(16,28),.5,where=yy<(b.at(0,.16,0,0)[1])),K[1],15);
    fy=lambda y:b.at(0,y,.3,0)[1]
    lt=legs*(yy<fy(.235)+10*u*np.sin(xx/(38*u)));sheet(fringe(lt,24,(26,42),.7,flow=(0,1)),K[2],8)
    for s in(-1,1):
        for k_ in range(4):p=b.at(s*.32+(-.12+k_*.08),.075,.47,0);sheet(draw([[(p[0]-15*u,p[1]-15*u),(p[0]-15*u,p[1]+16*u,p[0]-5*u,p[1]+27*u,p[0],p[1]+27*u),(p[0]+5*u,p[1]+27*u,p[0]+15*u,p[1]+16*u,p[0]+15*u,p[1]-15*u),(p[0]+6*u,p[1]-24*u,p[0]-6*u,p[1]-24*u,p[0]-15*u,p[1]-15*u)]]),'#f3e2c4',4,.7,.05)
    cx=b.at(0,.6,.4,0)[0]
    sheet(fringe(body,26,(26,42),.6,flow=(0,1)),K[1],14)
    for k_,(y,c,er) in enumerate(((.46,K[2],10),(.64,K[3],16),(.82,K[2],14))):
        er_=cv2.erode(body,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(er*u)|1,)*2));m=er_*(yy<fy(y)-((xx-cx)/(260*u))**2*46*u+7*u*np.sin(xx/(31*u)+k_*2));sheet(fringe(m,28,(34,56),.75,flow=(0,1)),c,9)
    # arms: rows from the hand back to the shoulder
    def limb(m,pts,cuts,cl):
        P_=[b.at(*p,0)[:2] for p in pts];t=np.full((H_,W_),9.,np.float32);best=np.full((H_,W_),1e9,np.float32);Ls=[np.hypot(*(P_[k+1]-P_[k])) for k in range(len(P_)-1)];T_=sum(Ls);acc=0
        for k in range(len(P_)-1):
            v=P_[k+1]-P_[k];l=Ls[k];a=((xx-P_[k][0])*v[0]+(yy-P_[k][1])*v[1])/l/l;ac=np.clip(a,0 if k else -9,1 if k<len(P_)-2 else 9);d=np.hypot(xx-P_[k][0]-v[0]*np.clip(a,0,1),yy-P_[k][1]-v[1]*np.clip(a,0,1));w=d<best;best[w]=d[w];t[w]=(acc+ac[w]*l)/T_;acc+=l
        sheet(fringe(m,24,(22,36),.62),cl[0],13)
        for c,k in zip(cuts,cl[1:]):er=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(13*u)|1,)*2));sheet(fringe(er*(t<c+.018*np.sin((xx+yy)/(26*u))),25,(30,48),.8),k,8)
    limb(al,((-.40,.98,.1),(-.76,.90,.18),(-1.00,1.28,.30)),(.62,.34),(K[1],K[2],K[3]));limb(ar,((.40,.98,.1),(.68,.74,.18),(.70,.44,.32)),(.66,.36),(K[1],K[2],K[1]))
    # cream V
    def bodypt(x,y):return b.at(x,y,.45,0)[:2]
    X_=np.linspace(-.47,.47,60);c_=.800+.62*abs(X_)**1.25;t_=.074-.044*np.clip(abs(X_)/.44,0,1);V=draw([[tuple(bodypt(x,y+t)) for x,y,t in zip(X_,c_,t_)]+[tuple(bodypt(x,y-t)) for x,y,t in zip(X_[::-1],c_[::-1],t_[::-1])]]);sheet(fringe(V,22,(24,40),.8,flow=(0,1)),'#f3e3c3',9,.8,.04);V2=draw([[tuple(bodypt(x,y+t*.8+.010)) for x,y,t in zip(X_*.93,c_,t_)]+[tuple(bodypt(x,y-t*.25+.010)) for x,y,t in zip(X_[::-1]*.93,c_[::-1],t_[::-1])]]);sheet(fringe(V2,20,(18,30),.8,flow=(0,1)),'#fff6e2',6,.8,.03)
    def blob(pts):return draw([[tuple(p) for p in pts]])
    def oval(c,rx,ry,a=0,n=60):t=np.linspace(0,2*math.pi,n);return blob([(c[0]+rx*math.cos(z)*math.cos(a)-ry*math.sin(z)*math.sin(a),c[1]+rx*math.cos(z)*math.sin(a)+ry*math.sin(z)*math.cos(a)) for z in t])
    hp=(-1.01,1.275);p=b.at(hp[0],hp[1],.35,0);sheet(oval(p,.092*b.S,.076*b.S),'#d99a86',6,.8)
    for k_ in range(4):a=-1.05+k_*.70;p=b.at(hp[0]+math.sin(a)*.124,hp[1]+.040+math.cos(a)*.098,.33,0);sheet(oval(p,.036*b.S,.041*b.S,a*.6),'#d99a86',5,.8)
    def claw(c,a,l=30,w=13):v=np.array([math.sin(a),-math.cos(a)]);s_=np.array([v[1],-v[0]]);c=np.array(c[:2]);A_,B_,T_=c-s_*w*u,c+s_*w*u,c+v*l*u;sheet(draw([[tuple(A_),(*(A_+v*l*u*.6),*(T_-s_*w*u*.4),*T_),(*(T_+s_*w*u*.4),*(B_+v*l*u*.6),*B_),(*(B_-v*8*u),*(A_-v*8*u),*A_)]]),'#f3e2c4',4,.7,.05)
    for k_ in range(4):a=-.78+k_*.52;claw(b.at(-1.01+math.sin(a)*.170,1.325+math.cos(a)*.176,.25,0),a)
    for k_ in range(4):claw(b.at(.605+k_*.062,.265+.012*abs(k_-1.5),.36,0),math.pi+(k_-1.5)*-.10)
    # ears and head
    sheet(fringe(ears,24,(22,36),.75),K[1],16);er=cv2.erode(ears,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(44*u)|1,)*2));sheet(fringe(er,24,(20,34),.8),K[2],7)
    for s in(-1,1):p=b.at(s*.605,2.150,.10);sheet(oval(p,.150*b.S,.148*b.S),'#c98a78',6,.8);sheet(oval((p[0]+4*u,p[1]+12*u),.108*b.S,.100*b.S),'#dba592',5,.8)
    mz=draw([[tuple(b.at(.300*math.cos(t)*(1+.03*math.cos(2*t)),1.394+.214*math.sin(t),.62)[:2]) for t in np.linspace(0,2*math.pi,90)]]);din,dout=dt(mz<.5),dt(head>.5);rho=din/(din+dout+1e-3)
    sheet(fringe(head,27,(26,46),.75),K[1],24)
    for c,k_,h_ in((.80,K[2],12),(.58,K[3],12),(.36,K[4],10)):sheet(fringe(((rho<c+.018*np.sin(np.arctan2(yy-b.at(0,1.5,.5)[1],xx-b.at(0,1.5,.5)[0])*17))&(head>.5)).astype(np.float32),28,(34,58),.85),k_,h_)
    # face
    for s in(-1,1):
        p=pr(s*.555,1.435);sheet(oval(p,37*u,25*u,-s*.12),'#d98f8a',4,.8,.03)
    sheet(fringe(mz,20,(14,24),.8),'#dcae7c',9,.8);mz2=draw([[tuple(b.at(.255*math.cos(t),1.392+.176*math.sin(t),.70)[:2]) for t in np.linspace(0,2*math.pi,90)]]);sheet(mz2,'#f0cf9f',6,.8)
    # the mouth is cut out: dark red paper shows from below, the edge throws its shadow inside
    mp=lambda x,y:tuple(b.at(x,y+1.45*x*x,.80)[:2]);a_=np.linspace(0,math.pi,40);mo=blob([mp(.158*math.cos(t),1.312) for t in a_[::-1]]+[mp(.158*math.cos(t),1.312-.116*math.sin(t)) for t in a_]);m=mo[...,None];tg=oval(mp(0,1.212),.092*b.S,.056*b.S)*mo;t=tx[...,None];C=C*(1-m)+np.clip(hx('#8e2f36')*(1+t*.4),0,1)*m;q_=nm(tg)[...,None];C=C*(1-q_)+np.clip(hx('#ee8d8b')*(1+t*.4),0,1)*q_
    ins=gb(np.clip(mo-cv2.warpAffine(mo,np.float32([[1,0,6*u],[0,1,13*u]]),(W_,H_)),0,1),4*u)*mo;C*=1-(ins*.62)[...,None]*(1-hx('#3a1820'));rm=np.clip(gb(1-mo,1.*u)*gb(mo,1.*u)*4,0,1)*(1-mo);C=C+(1-C)*(rm*.35)[...,None]
    L_=lambda pts,w:PT.mask([[tuple(p) for p in pts]],W_,H_,1,0,0,(),w)
    sheet(L_([pr(0,1.468-.150*t) for t in np.linspace(0,1,12)],6.5*u),'#4a2a24',2.2,.5,0.)
    nz=blob([tuple(b.at(.118*math.cos(t)*(1-.16*(math.sin(t)<0)*abs(math.sin(t))),1.515+(.076 if math.sin(t)>0 else .088)*math.sin(t),.87)[:2]) for t in np.linspace(0,2*math.pi,70)]);sheet(nz,'#231b1e',10,.7);p=b.at(-.036,1.553,.88);sheet(oval(p,24*u,9.5*u,-.08),'#8d8084',2.5,.5,0.)
    for s in(-1,1):
        p=b.at(s*EX,EY,.655);R=.150*b.S;sheet(oval(p,R*1.02,R*1.08),'#1c1517',7,.6);sheet(oval((p[0],p[1]+R*.10),R*.80,R*.80),'#8a5431',4,.8,.0);sheet(oval((p[0],p[1]-R*.02),R*.68,R*.72),'#140d0e',4,.5,0.);sheet(oval((p[0]-R*.28,p[1]-R*.36),R*.27,R*.29),'#fffaf2',3.5,.5,0.);sheet(oval((p[0]+R*.32,p[1]+R*.34),R*.12,R*.12),'#fffaf2',2.5,.5,0.)
    return b,np.clip(C,0,1),AL,BG
if __name__=='__main__':
    t=time.time();full=len(sys.argv)>1;c,al,bg=[down(z,2) if full else z for z in (paper() if full else paper(1240,1290,470,1))[1:]];out('/tmp/art/bear/paper.png',c);np.savez('/tmp/art/bear/s_paper.npz',img=c.astype(np.float16),al=al.astype(np.float16),bg=bg.astype(np.float16));print(round(time.time()-t,1),'s')
