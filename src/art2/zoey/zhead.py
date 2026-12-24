# Zoey's head: skin, eyes, mouth, ears, hair, fringe and pigtails. all shapes are measured from the book and placed on the model
from zpaint import *
def cr(p,n=12,closed=False):
    """smooth curve through points"""
    p=np.asarray(p,np.float32);q=np.vstack([p[-1:],p,p[:2]]) if closed else np.vstack([2*p[:1]-p[1:2],p,2*p[-1:]-p[-2:-1]]);o=[]
    t=np.linspace(0,1,n,endpoint=False)[:,None]
    for i in range(len(q)-3):a,b,c,d=q[i:i+4];o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o=np.vstack(o);return o if closed else np.vstack([o,p[-1:]])
CC=np.array([0,.10,-.01],np.float32);CRR=np.array([1.,.92,.982],np.float32);CROWN=np.array([0,.985,.21],np.float32);TIE_=np.array([.985,-.215,-.215],np.float32);EC=np.array([.800,-.470,.130],np.float32)
# ================================================================= face
def skin(s):
    z=s.z;ids=(FACE,EARL,EARR);mk=s.m(*ids);y=s.o[...,6];V=np.clip(.675+.46*(s.V-.60),.24,.88);f=(s.i==FACE).astype(np.float32);V=V-.16*ss(.52,.80,y)*f;s.fill(mk,'skin',V,.40)
    s.strokes(mk*(V<.60),900*s.area(ids),'skin',(-.10,.02),(20,46),(1.6,3.),(.10,.24),None,.25,V=V);s.strokes(mk,700*s.area(ids),'skin',(.05,.16),(18,40),(1.6,3.),(.10,.22),None,.25,V=V)
    s.VS=V;return mk
def blush(s):
    F=s.m(FACE)
    for k in(-1,1):
        c=s.fp([(k*.485,-.335)])[0];a,b=s.fp([(k*.485+.19,-.335)])[0],s.fp([(k*.485,-.335+.125)])[0];rx=max(20*s.u,abs(a[0]-c[0]));cs=(s.xx-c[0])*(b[1]-c[1])-(s.yy-c[1])*(b[0]-c[0])
        if s.z.rot(np.array([[k*.60,0,.80]]))[0,2]<.12:continue
        ex=(s.xx-c[0]);ey=(s.yy-c[1]);ax=np.array([a[0]-c[0],a[1]-c[1]]);bx=np.array([b[0]-c[0],b[1]-c[1]]);M=np.linalg.inv(np.array([ax,bx]).T);p=M[0,0]*ex+M[0,1]*ey;q=M[1,0]*ex+M[1,1]*ey;g=np.exp(-(p*p+q*q)*1.15)*F;s.mul(hx('#f3897a'),g*.46*(.72+.28*s.tooth));s.add(hx('#ff9c8c'),g*.10)
        for j in range(5):x=k*.485+(j-2)*.042;s.line(s.fp([(x+.012,-.300+.006*(j%2)),(x,-.345),(x-.016,-.392)]),hx('#dd6f5c'),4.2,.50,mk=F)
        for j in range(3):x=k*.485+(j-1)*.050-.01;s.line(s.fp([(x+.006,-.283),(x-.002,-.308)]),hx('#fff6ee'),7.5,.85,(.7,.7),mk=F)
def brows(s,lift=0.,sad=0.):
    F=s.m(FACE)
    for k in(-1,1):
        P_=cr([(k*.212,.160+lift+sad*.05),(k*.300,.192+lift+sad*.02),(k*.400,.188+lift),(k*.505,.132+lift-sad*.02),(k*.600,.040+lift-sad*.04)],14);q=s.fp(P_);s.line(q,hx('#bb754a'),37,.62,(.55,.18),press=.06,mk=F);n=len(q)
        for j in range(26):
            a=s.rg.uniform(0,.86);i=int(a*(n-1));l=s.rg.uniform(.10,.20);e=min(n-1,int((a+l)*(n-1)));o=s.rg.normal(0,1)*(1-.65*a)*.012;g=P_[i:e+1].copy()
            if len(g)<3:continue
            g[:,1]+=o+np.linspace(-.008,.008,len(g))*(1-a);s.line(s.fp(g),hx('#8d4d28'),4.,.42,(.4,.1),mk=F)
def eye_laugh(s,k):
    F=s.m(FACE);t=np.linspace(-1,1,40);y0=-.118;x=k*(.380+.166*t);end=y0+.004-.012*t;up=end+.090*np.maximum(0,1-t*t)**.80+.007;lo=end+.050*np.maximum(0,1-t*t)**.9-.005
    s.poly_f([np.r_[np.c_[x,up],np.c_[x[::-1],lo[::-1]]]],hx('#23130e'),.97,F);s.line(s.fp(np.c_[x,up]),hx('#1b0e0a'),6.,.95,(.5,.6),mk=F)
    a,b=(.16,.40) if k<0 else (-.30,-.05)
    for u0,u1,w in((a-.42,a-.10,7.),(a+.28,a+.42,5.)):v=np.linspace(u0,u1,8);m=np.interp(v,t,(up+lo)/2)+.006;s.line(s.fp(np.c_[k*(.380+.166*v),m]),hx('#d9b9a4'),w,.75,mk=F)
    v=np.linspace(-.78,.98,24);s.line(s.fp(np.c_[k*(.380+.170*v),np.interp(v,t,end)+.090*np.maximum(0,1-v*v)**.80+.040]),hx('#a65a30'),4.6,.80,mk=F)
    for dx,dy,l in((.030,-.020,1),(.042,-.004,1),(.040,.014,.9)):e=np.array([k*(.380+.166*.95),end[-2]+.004]);s.line(s.fp([e,e+np.array([k*dx*.55,dy*.45]),e+np.array([k*dx*1.25,dy*1.25])]),hx('#5a2512'),4.6,.85,(.9,.15),mk=F)
    v=np.linspace(-.55,.45,12);s.line(s.fp(np.c_[k*(.380+.166*v),y0-.045+.012*(1-v*v)]),hx('#e08a5c'),4.,.35,mk=F)
EYE=[(.146,-.055),(.104,.020),(.058,.070),(.002,.098),(-.056,.104),(-.110,.082),(-.146,.036),(-.152,-.014),(-.140,-.064),(-.108,-.098),(-.050,-.110),(.014,-.106),(.080,-.090),(.128,-.073)]
def eye_open(s,k,look=(0.,0.),wide=1.):
    F=s.m(FACE);cx,cy=.382,-.105;E=np.array(EYE,np.float32)*[1.,wide];P_=cr(E,8,True);W_=lambda q:s.fp(np.c_[k*(cx+q[:,0]),cy+q[:,1]]);op=s.poly([W_(P_)])*F
    s.over(hx('#fffdf9'),op);sh=gb(np.clip(op-cv2.warpAffine(op,np.float32([[1,0,2*s.u],[0,1,26*s.u]]),(s.W,s.H)),0,1),5*s.u)*op;s.mul(hx('#b9a6ae'),sh*.65)
    ix,iy=-.012-.040*abs(float(s.z.MH[0,2]))+k*look[0],-.002+look[1];t=np.linspace(0,2*math.pi,48,endpoint=False);el=lambda a,b,dx=0,dy=0:np.c_[ix+dx+a*np.cos(t),iy+dy+b*np.sin(t)]
    ir=s.poly([W_(el(.098,.108))])*op;s.over(hx('#2a1510'),ir);s.over(hx('#4b2a1d'),s.poly([W_(el(.083,.093))])*op);c0=s.fp([(k*(cx+ix),cy+iy)])[0];rr=max(4*s.u,.09*s.z.S);g=ss(.05,.95,(s.yy-c0[1])/rr)*ss(1.02,.62,np.hypot((s.xx-c0[0])/rr/.92,(s.yy-c0[1])/rr/1.05));s.over(hx('#a4684a'),g*s.poly([W_(el(.083,.093))])*op*.92)
    v=np.linspace(math.pi*1.18,math.pi*1.82,16);s.line(W_(np.c_[ix+.060*np.cos(v),iy+.069*np.sin(v)]),hx('#d59a74'),7.,.55,mk=op)
    s.over(hx('#120908'),s.poly([W_(el(.057,.065,0,.004))])*op*.97);s.mul(hx('#6a4a44'),sh*ir*.8)
    hl=lambda dx,dy,a,b:s.poly([s.fp(np.c_[k*(cx+ix)+dx+a*np.cos(t),cy+iy+dy+b*np.sin(t)])])
    s.over(hx('#ffffff'),hl(-.026,.036,.027,.025)*op);s.over(hx('#fff4ea'),hl(.034,-.040,.011,.011)*op*.85)
    U=cr([(.172,-.086),(.146,-.050),(.104,.024),(.058,.075),(.002,.103),(-.056,.109),(-.112,.086),(-.150,.036)],10)*[1.,wide];q=W_(U);n=len(q);ww=np.interp(np.linspace(0,1,n),[0,.12,.45,.80,1],[.35,1.05,1.,.72,.25])
    for d,w in((0,30),(.004,22)):Q=q.copy();s.lineW(Q,hx('#1c0f0b'),w*ww,.96,F)
    for a,b in(((.150,-.050),(.186,-.046)),((.126,-.012),(.160,.004))):s.line(W_(np.array([a,((a[0]+b[0])/2,(a[1]+b[1])/2-.003),b],np.float32)),hx('#2a150e'),6.,.85,(1.,.12),mk=F)
    L_=cr([(.130,-.078),(.070,-.100),(.012,-.115),(-.050,-.119),(-.104,-.106)],8);s.line(W_(L_),hx('#a3603c'),4.4,.62,mk=F);Y=cr([(.120,.066),(.058,.118),(-.004,.140),(-.070,.142),(-.120,.118)],8)*[1.,wide];s.line(W_(Y),hx('#b0673f'),4.2,.62,mk=F)
def eye_sleep(s,k):
    F=s.m(FACE);t=np.linspace(-1,1,30);y=-.150-.050*np.maximum(0,1-t*t)**.8+.012*t;q=s.fp(np.c_[k*(.380+.160*t),y]);s.lineW(q,hx('#23130e'),np.interp(t,[-1,-.4,.3,1],[6,13,15,7]),.95,F)
    for a,dx,dy in((.55,.018,-.040),(.80,.034,-.034),(.98,.044,-.018)):x=.380+.160*a;yy=np.interp(a,t,y);s.line(s.fp([(k*x,yy),(k*(x+dx*.6),yy+dy*.6),(k*(x+dx),yy+dy)]),hx('#3a1c10'),6.,.9,(1.,.15),mk=F)
    v=np.linspace(-.8,.8,16);s.line(s.fp(np.c_[k*(.380+.16*v),-.095-.022*(1-v*v)]),hx('#c07a4e'),4.,.45,mk=F)
def nose(s):
    F=s.m(FACE)
    for k in(-1,1):
        a=np.linspace(-.25*math.pi,.62*math.pi,14);s.line(s.fp(np.c_[k*(.092+.040*np.cos(a)),-.262+.044*np.sin(a)]),hx('#cf7a48'),4.2,.55,(.2,.2),mk=F)
        s.line(s.fp(cr([(k*.034,-.300),(k*.052,-.288),(k*.074,-.291),(k*.086,-.301)],6)),hx('#6e341d'),7.,.88,(.35,.35),mk=F)
    c=s.fp([(0,-.268)])[0];g=np.exp(-(((s.xx-c[0])/(88*s.u))**2+((s.yy-c[1])/(48*s.u))**2)*1.6)*F;s.mul(hx('#f7a583'),g*.30);c=s.fp([(-.012,-.232)])[0];g=np.exp(-(((s.xx-c[0])/(34*s.u))**2+((s.yy-c[1])/(17*s.u))**2)*1.4)*F;s.add(hx('#fff3e4'),g*.70)
def mouth(s,kind='laugh'):
    F=s.m(FACE)
    if kind in('soft','sad','small'):
        t=np.linspace(-1,1,26);a,yc,b={'soft':(.120,-.470,-.050),'sad':(.085,-.520,.038),'small':(.050,-.500,-.020)}[kind];q=s.fp(np.c_[a*t,yc+b*(1-t*t)]);s.lineW(q,hx('#8a3a20'),np.interp(t,[-1,-.5,.5,1],[5,8,8,5]),.95,F)
        for k in(-1,1):s.line(s.fp([(k*(a-.004),yc+.016),(k*(a+.014),yc+.002),(k*(a+.010),yc-.016)]),hx('#c4673c'),4.6,.6,mk=F)
        s.line(s.fp(np.c_[.05*t,yc+b-.048+.006*t*t]),hx('#e08a68'),7.,.35,mk=F);return
    a,b,yc,bow={'laugh':(.242,.275,-.462,.040),'smile':(.190,.165,-.480,.026),'wow':(.105,.150,-.520,.100)}[kind];t=np.linspace(-1,1,40)
    if kind=='wow':th=np.linspace(0,2*math.pi,60,endpoint=False);top=None;poly=np.c_[a*np.cos(th),yc-.02+b*.80*np.sin(th)]
    else:
        cw=.034*b/.275;top=np.c_[a*np.sin(t*math.pi/2)*1.0,yc+bow*(1-np.sin(t*math.pi/2)**2)**.8-cw*np.abs(np.sin(t*math.pi/2))**14];t=np.sin(t*math.pi/2);an=np.linspace(0,math.pi,44);bot=np.c_[a*np.cos(an),yc-cw-(b-cw)*np.sin(an)**.94];poly=np.r_[top,bot[1:-1]]
    P_=s.fp(poly);m=s.poly([P_])*F;s.over(hx('#7d2a1f'),m);c=s.fp([(0,yc-.02)])[0];s.mul(hx('#8a3a30'),m*ss(1.,.1,np.hypot((s.xx-c[0])/(a*1.1*s.z.S),(s.yy-c[1])/(b*.75*s.z.S)))*.55)
    an=np.linspace(0,2*math.pi,60,endpoint=False);ty={'laugh':(-.190,.183,.130),'smile':(-.122,.138,.080),'wow':(-.120,.075,.062)}[kind];tg=s.poly([s.fp(np.c_[ty[1]*np.cos(an),yc+ty[0]+ty[2]*np.sin(an)])])*m;s.over(hx('#ec7565'),tg);t2=s.poly([s.fp(np.c_[ty[1]*1.02*np.cos(an),yc+ty[0]-ty[2]*.42+ty[2]*.98*np.sin(an)])])*tg;s.over(hx('#f8998a'),gb(t2,5*s.u)*tg);c=s.fp([(-.045,yc+ty[0]-.01)])[0];s.add(hx('#ffd9cf'),np.exp(-(((s.xx-c[0])/(60*s.u))**2+((s.yy-c[1])/(26*s.u))**2)*1.5)*tg*.55)
    s.line(s.fp([(0.,yc+ty[0]+ty[2]*.55),(.004,yc+ty[0]-.01)]),hx('#cf5b4e'),4.,.45,mk=tg);s.outline(tg,hx('#a8402f'),3.6,.55,sm=3.)
    if top is not None:
        d=.060 if kind=='laugh' else .042;w=.70;v=np.linspace(-w,w,40);tt=np.interp(v,t,top[:,1]);lo=tt-d*(1-.55*np.abs(v/w)**4)*1.0;edges=np.array([-w,-.41,0.,.40,w]);cut=np.min([np.abs(v-e) for e in edges[1:-1]],0);lo=lo+.007*np.exp(-(cut/.035)**2);te=s.poly([s.fp(np.r_[np.c_[a*v,tt+.012],np.c_[a*v[::-1],lo[::-1]]])])*m;s.mul(hx('#8a4034'),gb(cv2.warpAffine(te,np.float32([[1,0,0],[0,1,9*s.u]]),(s.W,s.H)),4*s.u)*m*(1-te)*.6);s.over(hx('#fff5e9'),te)
        for e in edges[1:-1]:y=np.interp(e,t,top[:,1]);s.line(s.fp([(a*e,y),(a*e,y-d*.92)]),hx('#d8a98c'),3.4,.75,mk=te)
        s.line(s.fp(np.c_[a*v,lo]),hx('#a86248'),3.,.55,mk=m)
    s.line(np.r_[P_,P_[:3]] if top is None else s.fp(top),hx('#8a3a20'),6.,.92,(.7,.7),mk=F)
    if top is not None:
        s.line(s.fp(bot),hx('#7a2f1b'),6.6,.92,(.7,.7),mk=F)
        for k in(-1,1):s.line(s.fp(cr([(k*(a-.006),yc+.030),(k*(a+.020),yc+.012),(k*(a+.018),yc-.022)],6)),hx('#d17a4c'),5.,.60,mk=F)
        v=np.linspace(-.42,.42,14);s.line(s.fp(np.c_[a*v,yc-b-.030+.014*(v/.42)**2]),hx('#fff0e0'),8.,.70,mk=F);s.line(s.fp(np.c_[a*v,yc-b-.052+.014*(v/.42)**2]),hx('#e39a6a'),5.,.35,mk=F)
def ears(s):
    for id_,k in((EARL,-1),(EARR,1)):
        E=s.m(id_)
        if E.sum()<60*s.u**2:continue
        def q(p,c=.035):p=np.asarray(p,np.float32).reshape(-1,2);b=p[:,1]*.226;a=(p[:,0]*.86+.20*(1-abs(p[:,0])))*.172*(1+.45*b);h=EC+a[:,None]*np.array([.766,0,-.643])+b[:,None]*np.array([0,1,0])+c*np.array([.643,0,.766]);h[:,0]*=k;return s.z.at(h)
        s.over(hx('#f0a066'),gb(s.poly([q(cr([(.50,.62),(.66,.42),(.70,.05),(.55,-.35),(.22,-.56),(-.20,-.55),(-.42,-.20),(-.38,.28),(-.10,.62),(.22,.72)],8,True))]),6*s.u)*E*.50);s.mul(hx('#eda069'),gb(s.poly([q(cr([(.48,.62),(.19,.68),(-.04,.57),(-.08,.44),(.10,.32),(.34,.34),(.46,.44)],6,True))]),2.5*s.u)*E*.60);co=s.poly([q(cr([(.13,.18),(-.08,.30),(-.30,.28),(-.37,.12),(-.28,-.05),(-.38,-.21),(-.57,-.26),(-.55,-.41),(-.30,-.41),(-.04,-.37),(.13,-.17),(.17,.02)],6,True))])*E;s.mul(hx('#f0aa76'),gb(co,5*s.u)*E*.58);s.mul(hx('#eaa878'),gb(np.clip(co-cv2.warpAffine(co,np.float32([[1,0,6*s.u],[0,1,14*s.u]]),(s.W,s.H)),0,1),7*s.u)*gb(co,3*s.u)*.45)
        s.outline(co,hx('#a25c34'),3.8,.62,sm=4.);s.line(q(cr([(.06,.74),(.44,.66),(.66,.44),(.72,.05),(.56,-.37),(.27,-.59),(-.08,-.63)],8)),hx('#b8683a'),4.6,.75,mk=E);s.line(q(cr([(-.04,.57),(-.08,.44),(.10,.32)],6)),hx('#a85c30'),4.,.7,mk=E)
        s.outline(E,LN,6.4,.92,vis=cv2.dilate((s.i!=FACE).astype(np.uint8),np.ones((3,3)))*1.)
def faceline(s):
    """the outline of the face: cheeks and chin, where it stands before something else"""
    F=(s.i==FACE);o=~np.isin(s.i,(FACE,EARL,EARR,HAIR));k=int(5*s.u)|1;v=cv2.dilate(o.astype(np.uint8),np.ones((k+2,k+2)));h=(s.i==HAIR)&(s.o[...,6]<-.20);v=v|cv2.dilate(h.astype(np.uint8),np.ones((k+2,k+2)));e=np.isin(s.i,(EARL,EARR));mk=(F|e).astype(np.float32);s.outline(mk,LN,6.8,.95,vis=v)
    v=cv2.dilate(e.astype(np.uint8),np.ones((k+2,k+2)))&(s.o[...,6]<-.60).astype(np.uint8);s.outline(F.astype(np.float32),LN,5.,.7,vis=v)
# ================================================================= hair
def onhead(p,lift=0.):q=(np.asarray(p,np.float32)-CC)/CRR;q/=np.linalg.norm(q,axis=-1,keepdims=True);return CC+q*(CRR+lift)
def ribbon(s,g,w,rp,V,side=None,strands=5,out=.85,mk=None,lw=1.,seed=0,fade=0.,dark=LH,hide=.10,hair=(-.16,.26)):
    """one lock of hair along a 3D curve g (head space), w = half width along it (head units), V = tone along it. fade: soft start"""
    z=s.z;n=len(g);p=z.at(g)
    if side is not None:e=z.at(g+side*w[:,None]);f=z.at(g-side*w[:,None]);a=e[:,:2]-p[:,:2];b=f[:,:2]-p[:,:2]
    else:t=np.gradient(p[:,:2],axis=0);t/=np.hypot(*t.T)[:,None]+1e-5;nn=np.c_[-t[:,1],t[:,0]];a=nn*(w*z.S)[:,None];b=-a
    A_,B_=p[:,:2]+a,p[:,:2]+b;m=s.poly([np.r_[A_,B_[::-1]]])
    if mk is not None:m=m*mk
    if m.max()<=0:return m
    ys,xs=np.nonzero(m>0);x0,x1,y0,y1=max(0,xs.min()-2),xs.max()+3,max(0,ys.min()-2),ys.max()+3;X,Y=s.xx[y0:y1,x0:x1],s.yy[y0:y1,x0:x1];d=(X[...,None]-p[:,0])**2+(Y[...,None]-p[:,1])**2 if n<=80 else None;j=d.argmin(-1);v=V[j];al=m[y0:y1,x0:x1]*(ss(0,fade,j/(n-1)) if fade else 1.)
    if hide:hd=(s.dep[y0:y1,x0:x1]<p[:,2][j]+hide);al=al*gb(hd.astype(np.float32),.6);fm=np.zeros_like(m);fm[y0:y1,x0:x1]=hd;mk=fm if mk is None else mk*fm
    c=ramp(rp,v+.03*s.mid[y0:y1,x0:x1]);C=s.C[y0:y1,x0:x1];C[...,:3]=C[...,:3]*(1-al[...,None])+c*al[...,None];C[...,3]=C[...,3]*(1-al)+al
    tt=np.linspace(0,1,n);kf=lambda u0,u1:ss(0,max(fade,.02),tt)*(tt>=u0)*(tt<=u1)
    for i in range(strands):
        o=s.rg.uniform(-.86,.86);u0=s.rg.uniform(0,.35);u1=s.rg.uniform(.70,1.);dv=s.rg.uniform(*hair);q=p[:,:2]+(a if o>0 else b)*abs(o);sl=(tt>=u0)&(tt<=u1)
        if sl.sum()<4:continue
        s.line(q[sl],ramp(rp,np.array([np.interp((u0+u1)/2,tt,V)+dv]))[0],s.rg.uniform(3.,6.)*lw,s.rg.uniform(.45,.85),(.3,.1),keep=ss(0,max(fade,.02),tt)[sl],mk=mk)
    if out:
        for q in(A_,B_):s.line(q,dark,4.8*lw,out,(.4,.5),keep=ss(0,max(fade*1.4,.02),tt),mk=mk)
    return m
def hairtone(s):
    h=s.o[...,5:8];q=(h-CC)/CRR;q/=np.linalg.norm(q,axis=-1,keepdims=True)+1e-6;c=(CROWN-CC)/CRR;c/=np.linalg.norm(c);th=np.degrees(np.arccos(np.clip((q*c).sum(-1),-1,1)));az=np.arctan2(q[...,0],q[...,2]);wob=5*np.sin(az*7+1)+4*np.sin(az*13+2);sh=np.exp(-((th-50-wob)/17)**2)*(.62+.24*np.sin(az*17+1)+.14*np.sin(az*41));lo=ss(-.30,-.62,h[...,1]);return np.clip(.225+.30*s.soft(s.K,14*s.u+.6)+.14*s.U+.36*sh-.07*lo-.08*ss(100,140,th),.04,.90).astype(np.float32),th
def cap(s):
    """hair on the head: base tone, long strokes from the crown to the ties, darker and lighter hairs along the locks"""
    H=s.m(HAIR,TIE);f=s.z.flow();V,th=hairtone(s);s.VH=V;ar=s.area((HAIR,));s.fill(H,'hair',V,.5)
    s.strokes(H,900*ar,'hair',(-.22,-.05),(130,330),(5.,11.),(.35,.65),f,.05,1.4,V=V);s.strokes(H,1500*ar,'hair',(-.05,.12),(120,320),(3.4,6.5),(.35,.65),f,.05,1.4,V=V);s.strokes(H,900*ar,'hair',(-.36,-.18),(140,340),(2.6,4.6),(.45,.8),f,.05,1.4,V=V);s.strokes(H,560*ar,'hair',(0,0),(110,280),(3.,6.),(.34,.66),f,.05,1.4,V=V,pw=np.clip(V-.28,.004,1)**2,c=hx('#c4824f'));s.strokes(H,800*ar,'hair',(.14,.34),(120,300),(2.2,4.2),(.40,.75),f,.05,1.4,V=V,pw=np.clip(V-.18,.02,1)**1.5)
    for k in(-1,1):
        for j,a in enumerate(np.radians([62,78,93,108,124,141,158,172])):
            st=np.array([k*math.sin(a)*.10,.985,.21+math.cos(a)*.10]);g=s.z.trail(st,70,.036,.004)
            if len(g)<6:continue
            p=s.z.at(g);v=s.seen(p).astype(np.float32);t=np.linspace(0,1,len(g));o=s.rg.normal(0,1);s.line(p,LH,s.rg.uniform(5.,8.),.80,(.35,.5),keep=v*ss(0,.10,t),mk=H);s.line(p+[3.4*s.u*8/5*(1 if o>0 else -1),2*s.u,0],hx('#b98260'),4.2,.60,(.2,.2),keep=v*ss(.10,.35,t)*ss(1.,.7,t),mk=H)
    return H
def rows(n,lo,hi,rg):return lo+(hi-lo)*(np.arange(n)+rg.uniform(.2,.8,n))/n
BANGS=[(-0.722,-0.115,0.046),(-0.65,0.01,0.013),(-0.592,0.085,0.052),(-0.505,0.14,0.012),(-0.415,0.182,0.064),(-0.315,0.215,0.011),(-0.212,0.238,0.07),(-0.11,0.26,0.012),(-0.076,0.232,0.009),(0.024,0.253,0.072),(0.122,0.264,0.012),(0.226,0.238,0.067),(0.318,0.228,0.012),(0.35,0.198,0.009),(0.432,0.176,0.062),(0.528,0.128,0.012),(0.602,0.078,0.05),(0.66,0.0,0.012),(0.722,-0.11,0.046)]
def bang(zz,xe,ye,dx,n=48,lift=.026):
    """guide of one fringe lock: from the crown over the forehead, falling straight at the end"""
    ze=.86*math.sqrt(max(.05,1-(xe/.98)**2-((ye-.1)/1.02)**2));E=onhead([xe*1.0,ye,max(.30,ze)],lift);A_=onhead(CROWN,-.004);M=onhead([xe*1.04,.80-.10*abs(xe),.62-.25*abs(xe)],lift+.012);t=np.linspace(0,1,n)[:,None];g=(1-t)**2*A_+2*t*(1-t)*M+t*t*E;g=onhead(g,(lift+.010*np.sin(math.pi*t[:,0])[:,None])*ss(0,.22,t)-.004);g[:,0]+=dx*.55*t[:,0]**1.2;f=zz.front(np.c_[g[:,0]*.97,g[:,1]],0,.050)[:,2];g[:,2]-=max(0.,float(g[-1,2]-f[-1]))*ss(.10,1.,t[:,0]);g[:,2]=np.maximum(g[:,2],np.where(g[:,1]<.70,f-.02,-9));return g
def sideways(g):T=np.gradient(g,axis=0);N=(g-CC)/CRR**2;N/=np.linalg.norm(N,axis=1,keepdims=True);d=np.cross(N,T);return d/np.linalg.norm(d,axis=1,keepdims=True)
def bangs(s,set_=BANGS):
    """see-through fringe: flat locks with a comb of fine tips, single hairs in the gaps, the forehead shines through"""
    z=s.z;rg=np.random.default_rng(3);n=48;t=np.linspace(0,1,n);L=[]
    for xe,ye,w in set_:
        g=bang(z,xe,ye,z.dx,n);sd=sideways(g);thick=w>.03;wd=w*(np.interp(t,[0,.20,.45,.56,.70,.93,1],[.34,1.30,1.58,1.36,1.08,.90,.74]) if thick else np.interp(t,[0,.3,.8,1],[.6,1.,.75,.1]))
        if z.rot((g-CC)/CRR**2)[24:,2].max()>-.02 and z.MH[2,2]>-.45:L.append((g,sd,wd,w,xe))
    F=s.m(FACE);sh=np.zeros((s.H,s.W),np.float32)
    for g,sd,wd,w,xe in L:a,b=z.at(g+sd*wd[:,None]),z.at(g-sd*wd[:,None]);sh=np.maximum(sh,s.poly([np.r_[a,b[::-1]]]))
    q=gb(cv2.warpAffine(sh,np.float32([[1,0,8*s.u],[0,1,18*s.u]]),(s.W,s.H)),7*s.u);s.mul(hx('#ea9a62'),q*F*.62)
    out=np.zeros_like(sh)
    for g,sd,wd,w,xe in sorted(L,key=lambda l:-abs(l[4])):
        thick=w>.03;V=np.clip(.325+.29*np.exp(-((t-.47)/.14)**2)-.12*t**4+rg.normal(0,.03)-.05*xe,.08,.9)
        if not thick:out=np.maximum(out,ribbon(s,g,wd,'hair',V,sd,1,.8,None,.8,fade=.45));continue
        k=int(n*.74);out=np.maximum(out,ribbon(s,g[:k],wd[:k],'hair',V[:k],sd[:k],13,.0,None,1.,fade=.30,hair=(-.20,.34)));T_=np.gradient(g,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True);a=int(n*.42);u=np.linspace(0,1,n-a)
        for o in(-.655,.0,.655):          # towards the end the lock opens into three, with the forehead between them
            tip=rg.uniform(-.022,.016);o=o+rg.uniform(-.03,.03);sl=rg.uniform(-.45,.45);g2=g[a:]+sd[a:]*(wd[a:]*o)[:,None]+np.array([0,1,0])*(tip*u**5)[:,None];w2=wd[a:]*.365*np.interp(u,[0,.45,.80,.96,1],[1.12,1.06,.93,.80,.52]);s2=sd[a:]+T_[a:]*(sl*ss(.86,1.,u))[:,None];out=np.maximum(out,ribbon(s,g2,w2,'hair',np.clip(V[a:]+rg.uniform(-.05,.05),0,1),s2,6,.0,None,.9,fade=.25,hair=(-.18,.30)))
            for e_ in(-1,1):s.line(z.at(g2+s2*(w2*e_*.96)[:,None]),LH if e_*o>0 else hx('#4a2a1a'),3.6,.62,(.1,.4),keep=ss(.25,.6,u)*(s.seen(z.at(g2),.10)))
        for o in rg.uniform(-.9,.9,3):          # single hairs run on a little further
            tip=rg.uniform(-.050,-.012);g2=g[a:]+sd[a:]*(wd[a:]*o)[:,None]+np.array([0,1,0])*(tip*u**4)[:,None];ribbon(s,g2,w*rg.uniform(.05,.09)*np.interp(u,[0,.6,.90,1],[.7,1.,.80,.05]),'hair',np.clip(V[a:]-.06,0,1),sd[a:],0,.0,None,.8,fade=.35)
        for o in(-1,1):
            e=z.at(g+sd*(wd*o*.99)[:,None]);s.line(e,LH,5.2,.88,(.4,.25),keep=ss(.22,.5,t)*ss(.86,.74,t)*(s.seen(e,.10)));e=z.at(g+sd*(wd*o*.80)[:,None]);s.line(e,hx('#b06c42'),4.6,.62,(.2,.2),keep=ss(.30,.6,t)*ss(.97,.80,t)*(s.seen(e,.10)))
        for o in(-.38,.30):e=z.at(g+sd*(wd*(o+rg.uniform(-.1,.1)))[:,None]);s.line(e,LH,3.8,.62,(.3,.2),keep=ss(.10,.3,t)*(s.seen(e,.10)))
    s.bm=out;return out
def wisps(s):
    """single hairs: before the ear, over the outline, at the nape"""
    z=s.z;rg=np.random.default_rng(11)
    if z.MH[2,2]<-.30:return
    for k in(-1,1):
        for j in range(13):
            x=k*rg.uniform(.725,.815);y1=-.06-.46*rg.uniform(0,1)**1.3;y0=rg.uniform(.10,.46);g=cr([(x*(.93 if y0>.3 else .97),y0,.60-.1*rg.uniform()),(x*1.00,y0*.55+y1*.45+.05,.54),(x*1.012,y0*.2+y1*.8,.48),(x*(1.0+rg.uniform(-.04,.03)),y1,.45)],10);g[:,0]+=z.dx*.40
            if s.z.rot(np.array([[k*.8,0,.45]]))[0,2]<.10:continue
            s.line(z.at(g),ramp('hair',np.array([rg.uniform(.12,.55)]))[0],rg.uniform(3.6,8.),.86,(.25,.06),keep=ss(0,.25,np.linspace(0,1,len(g))))
        if s.z.rot(np.array([[k*.8,0,.45]]))[0,2]>.10:
            for j in range(9):
                x=k*(.640+.022*j+rg.uniform(-.008,.008));y1=.10-.052*j-rg.uniform(0,.12);u=np.linspace(0,1,26);g=cr([(x*.93,.52,.62),(x*.985,.30,.62),(x*1.01,(y1+.30)/2,.60),(x*(1.01-.02*rg.uniform()),y1,.57)],9);g[:,0]+=z.dx*.45;u=np.linspace(0,1,len(g));w=rg.uniform(.010,.022)*np.interp(u,[0,.4,.75,1],[1.1,1.,.62,.05]);ribbon(s,g,w,'hair',np.clip(.26+rg.uniform(-.06,.12)+.10*np.exp(-((u-.4)/.2)**2),0,1),None,2,.70,None,.8,fade=.30)
        for j in range(3):
            a=math.radians(rg.uniform(60,160));st=np.array([k*math.sin(a)*.10,.985,.21+math.cos(a)*.10]);g=z.trail(st,60,.04,rg.uniform(.012,.045));p=z.at(g);X=np.clip(p[:,0].astype(int),0,s.W-1);Y=np.clip(p[:,1].astype(int),0,s.H-1);o=(s.i[Y,X]==0).astype(np.float32);s.line(p,ramp('hair',np.array([rg.uniform(.15,.5)]))[0],3.2,.75,(.1,.1),keep=gb(o.reshape(-1,1),1.5).ravel()*ss(.02,.2,np.linspace(0,1,len(g))))
def overear(s):
    z=s.z;rg=np.random.default_rng(31)
    for k in(-1,1):
        if z.rot(np.array([[k*.75,0,.62]]))[0,2]<.15:continue
        for j in range(2):
            x=.90+.045*j+rg.uniform(-.01,.01);g=cr([(k*(x-.05),-.06,.30),(k*x,-.20,.24),(k*(x+.010),-.30,.21),(k*(x+.03*rg.uniform(-1,1)),-.38-.08*rg.uniform(),.19)],10);s.line(z.at(g),ramp('hair',np.array([rg.uniform(.10,.45)]))[0],rg.uniform(3.4,5.4),.82,(.2,.06),keep=ss(0,.2,np.linspace(0,1,len(g))))
def nape(s):
    """loose hair behind the ears ends in single strands"""
    z=s.z;rg=np.random.default_rng(41);H=(s.i==HAIR)
    for k in(-1,1):
        for j in range(15):
            a=rg.uniform(0,1);x=k*(.90-.50*a);y0=-.45-.28*a;ln=rg.uniform(.12,.26);g=cr([(x,y0,-.22),(x-k*.03,y0-ln*.5,-.18),(x-k*(.03+.10*a+.04*rg.uniform()),y0-ln,-.16)],10);p=z.at(g);v=s.seen(p,.35)
            if v.mean()<.6:continue
            s.line(p,ramp('hair',np.array([rg.uniform(.06,.42)]))[0],rg.uniform(4.,7.),.86,(.3,.05),keep=ss(0,.3,np.linspace(0,1,len(g)))*v)
def hairline_(s):
    H=np.isin(s.i,(HAIR,));out_=(s.i==0)|np.isin(s.i,(NECK,TOP,COLLAR,SLVL,SLVR,PACK));k=int(5*s.u)|1;v=cv2.dilate(out_.astype(np.uint8),np.ones((k+2,k+2)));s.outline(H.astype(np.float32),LH,6.4,.92,vis=v)
def tail(s,k):
    """one pigtail: locks that leave the tie, spread and fall"""
    z=s.z;rg=np.random.default_rng(21+k);d=z.hang();T=TIE_*[k,1,1]+np.array([k*.018,-.004,0]);n=34;t=np.linspace(0,1,n)[:,None];L=[]
    A=[66,54,42,30,19,8,-3,-14,-25,-37,-50,-63]
    for j,a in enumerate(A):
        f=j/(len(A)-1);l=(.30+.16*math.sin(math.pi*min(1,f*1.25+.12)))*rg.uniform(.92,1.08);fall=(.40+.20*math.sin(math.pi*min(1,f*1.1+.1)))*rg.uniform(.90,1.10);a=math.radians(a+rg.uniform(-4,4));o=np.array([k*math.cos(a),math.sin(a)*.9,(.40*math.sin(j*2.4+.6)+rg.uniform(-.06,.06))]);curl=np.array([k*-.12*rg.uniform(.2,1.4),0,0]);g=T+o*l*(1-(1-t)**1.7)+d*fall*t**1.9+curl*t**4;w=rg.uniform(.030,.043)*np.interp(t[:,0],[0,.12,.42,.74,1],[.60,1.0,1.18,.66,.03]);L.append((g,w,j,rg.uniform(-.06,.08)))
    m=np.zeros((s.H,s.W),np.float32)
    for g,w,j,dv in sorted(L,key=lambda q:z.rot(q[0][-1:])[0,2]):V=np.clip(.30+.31*np.exp(-((t[:,0]-.36)/.16)**2)-.12*t[:,0]**2+dv,.08,.86);m=np.maximum(m,ribbon(s,g,w,'hair',V,None,7,.86,hair=(-.18,.34)))
    for j in range(13):
        a=math.radians(rg.uniform(-66,70));o=np.array([k*math.cos(a),math.sin(a),rg.uniform(-.1,.1)]);l=rg.uniform(.28,.50);g=T+o*l*(1-(1-t)**1.6)+d*rg.uniform(.30,.64)*t**2+np.array([k*-.12*rg.uniform(-.3,1.3),0,0])*t**4;s.line(z.at(g),ramp('hair',np.array([rg.uniform(.10,.62)]))[0],rg.uniform(3.4,6.4),.85,(.4,.05))
    return m
def tie(s,k):
    """the red band, on top of the hair that runs through it"""
    z=s.z;ax=np.array([k*.95,-.30,.02]);ax/=np.linalg.norm(ax);u=np.cross(ax,[0,0,1.]);u/=np.linalg.norm(u);v=np.cross(ax,u);c=TIE_*[k,1,1]+ax*.012;a=np.linspace(0,2*math.pi,40,endpoint=False);R,h=.068,.034
    ring=lambda q,r:c+ax*q+r*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v)
    P_=np.vstack([z.at(ring(q,r))[:,:2] for q,r in((-h,R*.90),(-h*.5,R),(h*.5,R),(h,R*.90))]).astype(np.float32);hull=cv2.convexHull(P_)[:,0,:];c2=z.at([c])[0];m=s.poly([hull])*gb((s.dep<c2[2]+.10).astype(np.float32),.6);e=z.at([c+ax*.1])[0]-c2;l=np.hypot(e[0],e[1])+1e-3;nx,ny=-e[1]/l,e[0]/l
    if ny>0:nx,ny=-nx,-ny
    f=((s.xx-c2[0])*nx+(s.yy-c2[1])*ny)/(R*z.S);V=np.clip(.46+.30*f+.10*np.exp(-((f-.45)/.16)**2),0,1).astype(np.float32);s.mul(hx('#7a4a3a'),gb(np.clip(cv2.warpAffine(m,np.float32([[1,0,3*s.u],[0,1,9*s.u]]),(s.W,s.H))-m,0,1),4*s.u)*.55);s.over(ramp('tie',V),m);s.outline(m,hx('#7a1f14'),5.4,.92,sm=4.)
    for q in(-.35,.35):g=ring(q*h*1.2,R*1.01);p=z.at(g);w=z.rot((g-c-ax*q*h*1.2))[:,2];s.line(p[w>.01] if (w>.01).sum()>3 else p[:0],hx('#a8321f'),3.6,.55,mk=m)
