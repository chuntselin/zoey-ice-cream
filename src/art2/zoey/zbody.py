# Zoey's everyday clothes from the game: cream sweater with an ice cream, pink trousers, trainers, pink backpack; and her hands
from zhead import *
def around(p,ax,r,n=60,z=None):
    """ring of points round an axis"""
    ax=np.asarray(ax,np.float64);ax/=np.linalg.norm(ax);u=np.cross(ax,[0,0,1.]);u=u/np.linalg.norm(u) if np.linalg.norm(u)>.1 else np.array([1.,0,0]);v=np.cross(ax,u);a=np.linspace(0,2*math.pi,n,endpoint=False);return np.asarray(p)+r*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v),a,u,v
def cloth(s,ids,rp,lo=.0,k=1.,mid=.78,edge=.45,hatch=1.,patch=.45):
    mk=s.m(*ids);V=np.clip(mid+k*(s.V-.62)+lo,.05,.97);s.fill(mk,rp,V,edge);q=gb(ss(.0,.035,mid-.10-V+.035*s.mid+.02*s.big),.8*s.u+.4)*mk;c=ramp(rp,np.array([.42]))[0]/np.maximum(ramp(rp,np.array([.66]))[0],.05);s.mul(np.minimum(c*1.0,1),q*patch);a=s.area(ids);s.strokes(mk*(V<.66),1500*a*hatch,rp,(-.12,.0),(26,60),(2.,4.),(.14,.32),None,.30,V=V);s.strokes(mk,900*a*hatch,rp,(.05,.16),(22,50),(2.,3.6),(.14,.30),None,.35,V=V);return mk,V
def ln3(s,p,c,w,a,head=0,eps=.05,taper=(.2,.2),mk=None):
    q=s.z.at(p,head);v=s.seen(q,eps).astype(np.float32)
    if v.mean()<.12:return
    s.line(q,c,w,a,taper,keep=gb(v.reshape(-1,1),1.).ravel()*(v>0),mk=mk)
def ribs(s,p0,p1,c,w=3.4,a=.5):
    for x,y in zip(p0,p1):ln3(s,np.linspace(x,y,6),c,w,a,taper=(.7,.7))
LC=hx('#754522');LP=hx('#8c3638');LW=hx('#6e5144');LK=hx('#84285a')
def trousers(s):
    mk,V=cloth(s,(PANT,PCUFF),'pink',patch=.26);J=s.z.J
    for k,(kn,an) in enumerate(((J['KNL'],J['ANL']),(J['KNR'],J['ANR']))):
        kn,an=[np.array(q,np.float64) for q in(kn,an)];sg=-1 if k==0 else 1;leg=lambda y:an+(kn-an)*np.clip((y-an[1])/(kn[1]-an[1]),0,1.3)
        for y,a0,a1,o,w in((an[1]+.135,.02,.42,.030,.6),(an[1]+.215,.62,.98,-.026,.5),(kn[1]+.03,.04,.34,.030,.45)):
            a=np.linspace(a0,a1,12)*math.pi;c=leg(y);p=np.c_[c[0]+sg*.226*np.cos(a),y+o*np.sin(np.linspace(0,math.pi,12))*1.+np.linspace(0,-.03,12),c[2]+.226*np.sin(a)];ln3(s,p,LP,4.4,w,eps=.10,taper=(.6,.08))
        q,a,_,_=around(an+np.array([0,.052,0]),(0,1,0),.191,38);ribs(s,q-np.array([0,.044,0]),q+np.array([0,.046,0]),LP,3.,.38);q=np.vstack([q,q[:1]]);ln3(s,q+np.array([0,.054,0]),LP,4.8,.8,eps=.03)
    ln3(s,cr([(0,1.34,.44),(-.008,1.15,.38),(0,.98,.27)],8),LP,4.8,.75,eps=.16)
    for sg in(-1,1):ln3(s,cr([(sg*.03,1.06,.32),(sg*.12,1.09,.34),(sg*.21,1.16,.33)],8),LP,4.2,.50,eps=.12,taper=(.7,.05))
    return mk
def shoes(s):
    for id_,k in((SHOEL,'L'),(SHOER,'R')):
        mk=s.m(id_);y=s.o[...,6];V=np.clip(.74+.85*(s.V-.62),.1,.98);s.fill(mk,'white',V,.4);J=s.z.J;an=np.array(J['AN'+k],np.float64);t=np.array(J['T'+k],np.float64);t[1]=0;t/=np.linalg.norm(t);q=s.o[...,5:8]-np.array([an[0],0,an[2]]);f=(q*t).sum(-1);y=y-(an[1]-.295);so=gb((y<.092).astype(np.float32),.6)*mk;c=f+1.35*(y-.20)      # c: runs over the instep, from the toes up to the ankle
        g=gb((np.abs(f-.165-.30*(y-.22))<.062).astype(np.float32)*(y>.105),.9*s.u+.4)*mk;s.over(ramp('pink',np.clip(.60+.8*(s.V-.6),.1,1)),g*.95);s.outline((g>.5).astype(np.float32),LP,4.,.75,sm=2.5)
        g=gb(((f>.385-.10*(y-.1))&(y>.092)).astype(np.float32),.9*s.u+.4)*mk;s.over(ramp('pink',np.clip(.72+.8*(s.V-.6),.1,1)),g*.55);s.over(ramp('sole',np.clip(.66+.8*(s.V-.5),.1,1)),so);s.outline(((y>=.092)&(s.i==id_)).astype(np.float32),LW,4.6,.8,vis=cv2.dilate(((y<.092)&(s.i==id_)).astype(np.uint8),np.ones((5,5))))
    mk=s.m(SOCK);s.fill(mk,'white',np.clip(.62+.8*(s.V-.6),.05,1),.4)
def chest(xy,lift=.004):
    """points on the front of the sweater, whatever the arms do"""
    p=np.asarray(xy,np.float32).reshape(-1,2);x,y=p[:,0],p[:,1];a=.470*np.sqrt(np.maximum(0,1-(x/.590)**2-((y-1.90)/.82)**2));c=-.03+.325*np.sqrt(np.maximum(0,1-(x/.445)**2-((y-2.46)/.32)**2));m=np.maximum(a,np.where((x/.445)**2+((y-2.46)/.32)**2<1,c,-9));k=.20;q=np.maximum(k-np.abs(a-c),0)/k;return np.c_[x,y,np.where(c>-.02,m+q**3*k/6,a)+lift].astype(np.float32)
def cone_(s):
    """the ice cream on her chest"""
    if s.z.rot(np.array([[0,0,1.]]),0)[0,2]<.06:return
    f=lambda q:s.z.at(chest(q),0);T=s.m(TOP);t=np.linspace(0,math.pi,24);cx,cy=.0,2.06
    co=f([(cx-.125,cy),(cx+.125,cy),(cx+.018,cy-.33),(cx,cy-.345),(cx-.018,cy-.33)]);m=s.poly([co])*T;s.over(hx('#e6ab62'),m);s.mul(hx('#c98f52'),m*np.clip((s.xx-co[3,0])/(.12*s.z.S),0,1)*.45)
    for j in range(-3,5):
        s.line(f([(cx-.16+j*.075,cy+.02),(cx+.02+j*.075,cy-.33)]),hx('#a8672f'),3.,.65,(.9,.9),mk=m);s.line(f([(cx+.16-j*.075,cy+.02),(cx-.02-j*.075,cy-.33)]),hx('#a8672f'),3.,.65,(.9,.9),mk=m)
    s.outline(m,hx('#7c4a26'),4.6,.9,sm=2.5)
    an=np.linspace(-.12,math.pi+.12,40);top=np.c_[cx+.150*np.cos(an),cy+.035+.165*np.sin(an)];x=np.linspace(-.150,.150,40);wav=np.c_[cx+x,cy+.012-.030*np.abs(np.sin((x+.150)/.300*math.pi*3.5))];p=f(np.r_[top,wav]);m=s.poly([p])*T;V=np.clip(.55-.55*((s.xx-s.z.at(chest([(cx,cy)]),0)[0,0])/(.15*s.z.S))*.5+.35*ss(.5,-.5,(s.yy-p[:,1].mean())/(.15*s.z.S)),0,1);s.over(ramp('pack',V),m);c=f([(cx-.060,cy+.125)])[0];s.add(hx('#fff2f6'),np.exp(-(((s.xx-c[0])/(.040*s.z.S))**2+((s.yy-c[1])/(.022*s.z.S))**2)*1.6)*m*.9);s.outline(m,hx('#9a3560'),4.8,.9,sm=2.5)
    a=np.linspace(0,2*math.pi,30,endpoint=False);m=s.poly([f(np.c_[cx+.045*np.cos(a),cy+.235+.045*np.sin(a)])])*T;s.over(hx('#e2413c'),m);c=f([(cx-.014,cy+.250)])[0];s.add(hx('#ffffff'),np.exp(-(((s.xx-c[0])/(.016*s.z.S))**2+((s.yy-c[1])/(.011*s.z.S))**2)*1.6)*m*.9);s.outline(m,hx('#8a1f1c'),4.4,.9,sm=2.)
def sweater(s,cone=True):
    ids=(TOP,SLVL,SLVR,HEM,COLLAR,CUFFL,CUFFR);mk,V=cloth(s,ids,'knit',hatch=.9);J=s.z.J;T=s.m(TOP)
    if cone:cone_(s)
    rib=hx('#c79a6a')
    a=np.linspace(0,2*math.pi,76,endpoint=False);ring=lambda y,k=1.:np.c_[.553*k*np.sin(a),np.full(76,y),.437*k*np.cos(a)]
    ribs(s,ring(1.372),ring(1.492),rib,3.4,.60);g=np.vstack([ring(1.508,.985),ring(1.508,.985)[:1]]);ln3(s,g,LC,4.4,.60,eps=.035)
    a=np.linspace(0,2*math.pi,46,endpoint=False);co,si=.930,.367;rot=lambda r_,y:np.c_[r_/math.sqrt(.80)*np.sin(a),y*co-r_/math.sqrt(1.02)*np.cos(a)*si,y*si+r_/math.sqrt(1.02)*np.cos(a)*co]+np.array([0,2.735,-.030]);ribs(s,rot(.262,np.full(46,.052)),rot(.322,np.full(46,-.030)),rib,3.2,.55)
    for k in('L','R'):
        E,W=[np.array(J[q+k],np.float64) for q in('EL','WR')];S_=np.array(J['SH'+k],np.float64);f=(W-E)/np.linalg.norm(W-E);we=W-f*.115;q,_,_,_=around(we,f,.140,32);ribs(s,q+f*.012,q+f*.080,rib,3.,.50);q2=np.vstack([q,q[:1]]);ln3(s,q2-f*.004,LC,4.6,.62,eps=.04)
        # creases in the bend of the elbow, and where the sleeve bunches above the cuff
        up=(S_-E)/np.linalg.norm(S_-E);inn=up+f;be=min(1.,np.linalg.norm(inn)/.8);inn=inn/np.linalg.norm(inn) if np.linalg.norm(inn)>.12 else np.array([0,0,1.]);sd=np.cross(up,f);sd=sd/np.linalg.norm(sd) if np.linalg.norm(sd)>.1 else np.array([0,0,1.]);u2=np.cross(f,[0,0,1.]);u2/=np.linalg.norm(u2)+1e-6;v2=np.cross(f,u2)
        for d,l in((.0,.95),(.085,.70),(-.095,.62)):
            if be<.35:continue
            b=np.linspace(-l,l,14);x=f if d>0 else up;p=E+x*abs(d)+inn*(.185*np.cos(b))[:,None]+sd*(.185*np.sin(b))[:,None]+x*(.02*np.cos(b*2))[:,None];q=s.z.at(p,0);X=np.clip(q[:,0].astype(int),0,s.W-1);Y=np.clip(q[:,1].astype(int),0,s.H-1);s.line(q,LC,4.4,.60*be,(.1,.1),keep=(q[:,2]>s.dep[Y,X]-.09).astype(np.float32))
        for d,b0,b1,o in((.05,.15,1.15,.03),(.125,1.7,2.7,-.02),(.17,.5,1.2,.02)):b=np.linspace(b0,b1,12);p=we-f*d+(u2*np.cos(b)[:,None]+v2*np.sin(b)[:,None])*.190+f*(o*np.sin(np.linspace(0,math.pi,12)))[:,None];ln3(s,p,LC,4.2,.50,eps=.07,taper=(.5,.05))
    f=lambda q:s.z.at(chest(q),0)
    for g in(((-.395,2.22),(-.35,2.13),(-.28,2.06)),((.395,2.22),(.355,2.13),(.29,2.07)),((-.47,1.74),(-.37,1.68),(-.25,1.66)),((.47,1.78),(.38,1.71),(.27,1.69)),((-.17,1.60),(-.05,1.575),(.08,1.585))):s.line(f(cr(g,8)),LC,4.2,.42,(.1,.1),mk=T)
    return mk
def backpack(s):
    mk=s.m(PACK)
    if mk.sum()<20:return
    V=np.clip(.52+.75*(s.V-.6),.05,.95);s.fill(mk,'pack',V,.5);s.outline((s.i==PACK).astype(np.float32),LK,6.2,.9)
    x=lambda *g:cr(g,10)
    ln3(s,x((-.40,2.12,-.80),(-.2,2.10,-.81),(0,2.095,-.81),(.2,2.10,-.81),(.40,2.12,-.80)),LK,4.8,.75,eps=.05);ln3(s,x((-.45,2.10,-.62),(-.45,2.10,-.56),(-.45,2.10,-.44)),LK,4.4,.6,eps=.05);ln3(s,x((.45,2.10,-.62),(.45,2.10,-.56),(.45,2.10,-.44)),LK,4.4,.6,eps=.05)
    ln3(s,x((-.285,1.98,-.86),(-.31,1.87,-.87),(-.285,1.72,-.86),(-.15,1.68,-.88),(0,1.675,-.88),(.15,1.68,-.88),(.285,1.72,-.86),(.31,1.87,-.87),(.285,1.98,-.86),(0,1.995,-.89),(-.285,1.98,-.86)),LK,4.4,.7,eps=.05);a=np.linspace(math.pi,0,16);ln3(s,np.c_[.10*np.cos(a),2.50+.085*np.sin(a),np.full(16,-.52)],LK,11.,.85,eps=.30)
def straps(s):
    """backpack straps over the shoulders"""
    T=s.m(TOP)
    for k in(-1,1):
        P_=cr([(k*.285,2.86),(k*.312,2.70),(k*.335,2.48),(k*.350,2.22),(k*.382,1.98),(k*.445,1.83),(k*.535,1.73)],10);g_=np.gradient(P_,axis=0);g_/=np.hypot(*g_.T)[:,None];a,b=P_+np.c_[g_[:,1],-g_[:,0]]*.055,P_-np.c_[g_[:,1],-g_[:,0]]*.055;L_=s.z.at(chest(a,.020),0);R_=s.z.at(chest(b,.020),0);ce=s.z.at(chest(P_,.020),0);ok=np.nonzero(s.seen(ce,.09))[0]
        if len(ok)<6:continue
        e0,e1=ok.min(),ok.max()+1;L_,R_,a,b,P_=L_[e0:e1],R_[e0:e1],a[e0:e1],b[e0:e1],P_[e0:e1];m=s.poly([np.r_[L_,R_[::-1]]])*T;s.mul(hx('#c9a184'),gb(np.clip(cv2.warpAffine(m,np.float32([[1,0,5*s.u],[0,1,9*s.u]]),(s.W,s.H))-m,0,1),4*s.u+.3)*T*.45);V=np.clip(.55+.7*(s.V-.62),.1,.95);s.over(ramp('pack',V+.02*s.gran),m);s.outline(m,LK,5.,.88,sm=4.)
        for q in(a,b):q2=q+(P_-q)*.33;s.line(s.z.at(chest(q2,.020),0),hx('#fbd0e0'),3.,.6,(.8,.8),mk=m)
def hands(s):
    for id_,k in((HANDL,'L'),(HANDR,'R')):
        mk=s.m(id_)
        if mk.sum()<20:continue
        V=np.clip(.655+.50*(s.V-.60),.20,.88);s.fill(mk,'skin',V,.5);H=(s.i==id_).astype(np.uint8);s.outline(H.astype(np.float32),LN,5.6,.92,sm=3.)
        # lines between the fingers: where the depth jumps inside the hand
        d=np.where(H>0,s.dep,np.nan).astype(np.float32);d0=np.nan_to_num(d,nan=-9.);kz=max(3,int(5*s.u)|1);lo=cv2.erode(np.where(H>0,d0,9.).astype(np.float32),np.ones((kz,kz)));e=(np.where(H>0,d0-lo,0)>.022)&(H>0);e=gb(e.astype(np.float32),.8)*cv2.erode(H,np.ones((3,3)));s.mul(hx('#b5653a'),np.clip(e*1.2,0,1)*.75)
def neck(s):
    mk=s.m(NECK)
    if mk.sum()<10:return
    V=np.clip(.34+.55*(s.V-.45),.06,.62);s.fill(mk,'skin',V,.4);v=cv2.dilate(((s.i==0)|(s.i==HAIR)|(s.i==PACK)).astype(np.uint8),np.ones((5,5)));s.outline((s.i==NECK).astype(np.float32),LN,5.4,.9,vis=v)
def bodylines(s):
    """outlines of the clothes: against the background, and between the parts"""
    g=lambda *ids:np.isin(s.i,ids);k=max(3,int(5*s.u)|1)
    def ol(ids,c,w=6.,a=.92,other=None):
        m=g(*ids);far=cv2.erode(np.where(m,s.dep,9).astype(np.float32),np.ones((k,k)));o=~m if other is None else (g(*other)|(s.i==0));v=cv2.dilate(o.astype(np.uint8),np.ones((k+2,k+2)));s.outline(m.astype(np.float32),c,w,a,vis=v)
    ol((PANT,PCUFF),LP);ol((SOCK,),LW,4.4,.8);ol((SHOEL,),LW);ol((SHOER,),LW)
    ol((TOP,HEM),LC,6.,.92,(PANT,PCUFF,HANDL,HANDR,PACK,NECK));ol((COLLAR,),LC,5.2,.85)
    for a,b in((SLVL,CUFFL),(SLVR,CUFFR)):
        m=g(a,b);ys=s.o[...,6];jump=cv2.dilate((np.abs(s.dep-cv2.blur(s.dep,(k,k)))>.05).astype(np.uint8),np.ones((k+2,k+2)));v=cv2.dilate((~m).astype(np.uint8),np.ones((k+2,k+2)))&((jump>0)|(ys<2.44)).astype(np.uint8);s.outline(m.astype(np.float32),LC,6.,.92,vis=v)
def icecream(s):
    """the ice cream in her hand"""
    if not s.z.ice:return
    c,a,k=[np.array(q,np.float64) for q in s.z.ice];a/=np.linalg.norm(a);q=s.o[...,5:8]-c;t=(q*a).sum(-1)/k;u=np.cross(a,[.02,.01,1.]);u/=np.linalg.norm(u);v=np.cross(a,u);an=np.arctan2((q*v).sum(-1),(q*u).sum(-1))
    m=s.m(WAFER);V=np.clip(.60+.95*(s.V-.60),.05,1);s.fill(m,'wafer',V,.6);g=0
    for sg in(-1,1):w=((t*9.+sg*an*1.25)%1.);d=np.abs(w-.5);g=np.maximum(g,ss(.09,.03,np.abs(d-.5)))
    s.mul(hx('#b87838'),gb(g.astype(np.float32),.5)*m*.75);s.outline((s.i==WAFER).astype(np.float32),hx('#7a4620'),5.,.92,sm=3.)
    m=s.m(SCOOP);V=np.clip(.66+1.0*(s.V-.62),.05,1);s.fill(m,'berry',V,.55);s.strokes(m*(V<.62),260*s.area((SCOOP,))*9,'berry',(-.14,-.02),(14,34),(2.,4.),(.2,.4),None,.6,V=V);h=ss(.80,1.0,s.o[...,2:5]@np.array([-.50,.62,.60],np.float32));s.add(hx('#fff6f4'),h*m*.75);s.outline((s.i==SCOOP).astype(np.float32),hx('#9a3a52'),5.2,.92,sm=3.)
    m=s.m(CHERRY);V=np.clip(.55+.9*(s.V-.6),.05,1);s.fill(m,'cherry',V,.5);h=ss(.86,.97,s.o[...,2:5]@np.array([-.50,.62,.60],np.float32));s.add(hx('#ffffff'),h*m*.9);s.outline((s.i==CHERRY).astype(np.float32),hx('#7a1418'),4.6,.92,sm=2.);p=s.z.at([c+a*k*1.0,c+a*k*1.06+u*k*.03,c+a*k*1.13+u*k*.08],0);s.line(cr(p[:,:2],8),hx('#6a4a20'),5.,.9,(.8,.6))
def zoey(s,eyes='laugh',mouth_='laugh',look=(0,0),lift=0.,sad=0.,cone=True):
    z=s.z;order=sorted((-1,1),key=lambda k:z.rot(TIE_*[k,1,1])[0,2]);far=[k for k in order if z.rot(TIE_*[k,1,1])[0,2]<.02];full=z.p[6]<.5
    if full:
        backpack(s);trousers(s);shoes(s);neck(s);sweater(s,cone)
        if z.p[7]>.5:straps(s)
        bodylines(s)
    for k in far:tail(s,k)
    cap(s);hairline_(s)
    for k in far:tie(s,k)
    skin(s);blush(s);nose(s);mouth(s,mouth_);brows(s,lift,sad)
    for k in(-1,1):
        if z.rot(np.array([[k*.50,0,.87]]))[0,2]<.10:continue
        {'laugh':eye_laugh,'open':eye_open,'sleep':eye_sleep}[eyes](s,k,*((look,) if eyes=='open' else ()))
    nape(s);faceline(s);ears(s);overear(s);bangs(s);wisps(s)
    if full:hands(s);icecream(s)
    for k in order:
        if k not in far:tail(s,k);tie(s,k)
def paper(C,bg,u,seed=11):
    """onto a background, with the grain of the paper over everything"""
    H,W=C.shape[:2];I=C[...,:3]+bg*(1-C[...,3:]);return np.clip(I*(1+.012*np.clip(noise(H,W,max(1.5,2.4*u),seed,2),-2,2)+.008*noise(H,W,max(3,9*u),seed+1,2))[...,None],0,1)
if __name__=='__main__':
    t=time.time();S=460;z=Zoey(1240,2480,S,0,2.60,yaw=16,byaw=8,roll=4,pitch=2);s=Pic(z,8);print(round(time.time()-t,1));zoey(s,*(sys.argv[1:3] or ('open','smile')));out('/tmp/art/zoey/b.png',cv2.resize(paper(s.C,hx('#fff6e8'),s.u),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA));print(round(time.time()-t,1),'s')
