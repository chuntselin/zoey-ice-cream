# Zoey's gown, repainted: pink satin over an ivory lace front, mint sash, tung blossoms, pearls. Units: pixels of the game's own gown picture (pose c2)
import sys;sys.path.insert(0,'/tmp/art/lib')
from cloth import *
SC=float(sys.argv[1]) if len(sys.argv)>1 else 3.
S=Sheet(-70,-70,600,760,SC);X,Y=S.X,S.Y;CX=262.
def bez(p,n=40):
    p=[np.array(q,float) for q in p];t=np.linspace(0,1,n)[:,None]
    if len(p)==3:q=(1-t)**2*p[0]+2*t*(1-t)*p[1]+t*t*p[2]
    else:q=(1-t)**3*p[0]+3*t*(1-t)**2*p[1]+3*t*t*(1-t)*p[2]+t**3*p[3]
    return [tuple(v) for v in q]
def path(*seg):
    o=[]
    for s in seg:o+=bez(s) if len(s)>2 else [tuple(q) for q in s]
    return [o]
# ---------- skirt coordinates: u across (-1..1), v down (0 waist .. 1 hem)
Y0,LEN=306.,352.
hw=lambda v:66+172*np.sin(np.clip(v,0,1.25)*math.pi/2*.93)**.92
v=np.clip((Y-Y0)/LEN,0,1.3)
for _ in range(6):
    U=(X-CX-6*np.sin(v*2.2))/hw(v);cu=np.sqrt(np.clip(1-U*U,0,1));v=np.clip((Y-Y0)/(LEN+30*cu),0,1.3)
phi=np.arcsin(np.clip(U,-1,1));inside=lambda a,b,s=1.:np.clip((v-a)*LEN*SC*s+.5,0,1)*np.clip((b-v)*LEN*SC*s+.5,0,1)*np.clip((1-abs(U))*hw(v)*SC+.5,0,1)*(Y>Y0-6)
def folds(n,ph=0.,p=.75,drift=.25,jit=0):
    t=phi*n+ph+drift*np.sin(v*3.1+phi*2)+jit;return (.5+.5*np.cos(t))**p
cyl=np.sqrt(np.clip(1-U*U,0,1))
# ---------- shoes
for k in(-1,1):
    cx=CX+k*46;m=S.m(path([(cx-40,694),(cx-44,672),(cx-10,664),(cx+10,664)],[(cx+44,668),(cx+46,690),(cx+38,700),(cx+20,702)],[(cx+20,702),(cx-10,704),(cx-38,702),(cx-40,694)]));h,_=puff(m,18*SC);S.satin(m,h/SC,IVORY,1.,sp=.8,gl=30,out='#8a5a70')
# ---------- lace petticoat: gathered, scalloped, with small holes
def lace(a,b,n,sc_n,stops=LACE,alpha=.96,seed=0,holes=True,drop=.35,depth=5.):
    sca=abs(np.sin(phi*sc_n));edge=b-(1-sca**.8)*min(.16*(b-a),.020);m=inside(a,edge);f=folds(n,seed,.8,.5);t=np.clip((v-a)/(b-a),0,1);h=(f*depth*t+cyl*26);al=np.ones_like(m)
    if holes:
        q=phi*sc_n/math.pi;fx=(q%1)-.5
        for yc,r,ox in((.66,.17,0.),(.40,.10,.25),(.40,.10,-.25),(.84,.07,.20),(.84,.07,-.20)):
            d=np.sqrt(((fx-ox)*math.pi/sc_n*hw(v))**2+((t-yc)*(b-a)*LEN)**2)/((b-a)*LEN);al*=1-.62*np.clip((r-d)*(b-a)*LEN*SC*.8+.5,0,1)
        al*=1-.12*np.clip(np.cos(q*math.pi*2*5)*np.cos(t*math.pi*7)*2-.7,0,1)
    S.cast(m,0,3,3,.35);S.satin(m*al,h,stops,.9,sp=.22,gl=12,ao=(1-f)*.17*t+.07*(1-t)-.10,tex=.025,alpha=alpha,out='#b08fae',outw=.7,outa=.6,seed=seed,base=.66);S.over(np.ones(m.shape+(3,),np.float32),m*np.clip(1-abs((edge-v)*LEN-2.2)*.9,0,1)*.75)
    return m,edge
ul=inside(-.02,1.055);S.over(np.broadcast_to(A(.95,.90,.95),ul.shape+(3,))*(1-.22*np.clip((v-.95)/.1,0,1)[...,None]*(1-folds(60,1,.8,.5))[...,None]),ul);lace(.92,1.095,60,34,seed=1);lace(.84,1.035,66,37,seed=2)
# ---------- front panel: ivory tulle with three soft tiers, glitter and embroidery
f=folds(26,.6,.9,.3);m=inside(-.02,1.0);S.satin(m,f*7*np.clip(v,0,1)+cyl*60,IVORY,.85,sp=.18,gl=14,ao=(1-f)*.10*v-.13,out='#a86a86',outa=.4,base=.62)
for a,b,n,q_ in((.70,.985,64,34),(.52,.80,58,30),(.34,.61,52,26),(.16,.42,46,22),(.02,.23,40,18)):
    lace(a,b,n,q_,stops=[(0,'#d08fb0'),(.3,'#f0c3d4'),(.55,'#fdeaec'),(.78,'#fffaf6'),(1,'#ffffff')],alpha=.93,seed=int(a*50),drop=.2,holes=True,depth=7)
r=np.random.default_rng(3)
for _ in range(900):
    q=r.random();uu=r.uniform(-.5,.5);vv=q**.7*.98;xx=CX+6*math.sin(vv*2.2)+uu*float(hw(vv));yy=Y0+vv*(LEN+30*math.sqrt(1-uu*uu));d=r.uniform(.35,1.05);S.put(pearl(1.,10,(1.,.96,.86)),xx,yy,d,0,None,a=float(r.uniform(.5,1)))
fr=inside(-.02,1.12)[...,None]*S.b[...,3:]*.46;S.b[...,:3]=S.b[...,:3]*(1-fr)+np.clip(1-(1-np.clip(S.b[...,:3],0,1))*.42,0,1)*A(1.,.985,.965)*fr
# ---------- pink satin overskirt, open in front
op=.10+.44*np.clip(v,0,1)**.85;wob=.018*np.sin(v*17)*np.clip(v,0,1);side=np.clip((abs(U)-op-wob)*hw(v)*SC+.5,0,1);bot=.975+.018*np.cos(phi*9)
fo=.62*folds(9.5,.35,.62,.55)+.38*folds(21,1.2,.9,.8);amp=np.clip(v,0,1)**.7
near=np.exp(-((abs(U)-op)*hw(v)/11)**2)              # the turned edge rolls outward
m=inside(-.03,2.)*side*np.clip((bot-v)*LEN*SC+.5,0,1);S.cast(m,0,5,6,.50,(.40,.16,.32))
h=fo*27*amp+cyl*70+near*8*amp;pl=np.clip(1-v*5,0,1);w=S.satin(m,h,PINK,1.02,sp=.62,gl=16,ao=(1-fo)*.33*amp-.03+pl*.18*(1-folds(40,0,1.,0)),tex=.012,out='#7a2450',outw=1.0,outa=.75,bounce=.16)
SK=w
# gold embroidery along the opening and above the hem, following the folds
def vine(cm,al):
    c=grad4(np.clip(.40+(w-.5)*.95,0,1),GOLD);S.over(c,cm*al*m)
for s in(-1,1):
    e=(s*U-op-wob)*hw(v);z=np.clip(1.5-abs(e-9-3.2*np.sin(v*46))*.95,0,1)*(U*s>0)*(v>.06);vine(z,.95);z=np.clip(1.4-abs(np.hypot(e-9-6.2*np.sign(np.sin(v*46)),((v*46/math.pi)%1-.5)*24)-3.4)*1.,0,1)*(U*s>0)*(v>.08);vine(z,.85)
hv=(bot-v)*LEN;z=np.clip(1.6-abs(hv-36-6*np.sin(phi*34))*.9,0,1);vine(z,.95);q=phi*34/math.pi;z=np.clip(1-abs(np.hypot(((q%1)-.5)*math.pi/34*hw(v),hv-36)-3.8)*1.0+.35,0,1);vine(z,.9)
for k in(1.,-1.):z=np.clip(1-abs(np.hypot(((q%1)-.5)*math.pi/34*hw(v)-0,(hv-36-k*15*np.sign(np.sin(q*math.pi))))-2.6)*1.0+.35,0,1);vine(z,.85)
# mint band and white edge at the hem
bm=m*np.clip((v-(bot-.058))*LEN*SC+.5,0,1);fb=folds(70,0,1.,.2);S.satin(bm,fo*24*amp+cyl*70+fb*2.6,MINT,1.0,sp=.5,gl=16,ao=(1-fo)*.24+(1-fb)*.10,out='#2d6b5c',outw=.8,outa=.6)
for uu in np.linspace(-.985,.985,74):
    if abs(uu)<.545:continue
    vv=.975+.018*math.cos(math.asin(uu)*9)-.061;S.put(pearl(2.1,10),CX+6*math.sin(vv*2.2)+uu*float(hw(vv)),Y0+vv*(LEN+30*math.sqrt(1-uu*uu)),1.,0,(.4,.9,.8,.35))
# ruffle of white lace along the opening
for s in(-1,1):
    for i,vv in enumerate(np.linspace(.05,.955,58)):
        o_=.10+.44*vv**.85+.018*math.sin(vv*17)*vv;xx=CX+6*math.sin(vv*2.2)+s*(o_*float(hw(vv))-1.5);yy=Y0+vv*(LEN+30*math.sqrt(1-o_*o_));R_=4.2+4.6*vv;yy2=yy+math.sin(i*2.1)*.8
        im,ps=small(R_+1,6),6;x_,y_,n=im;d=np.sqrt((x_/R_)**2+(y_/(R_*.62))**2);an=np.arctan2(y_,x_);q=np.zeros((n,n,4),np.float32);w_=.62+.26*np.cos(an*9)*np.clip(d,0,1)-.25*(1-d);layer(q,grad4(w_,LACE),np.clip((1-d+.05*np.cos(an*9))*R_*6*.6+.5,0,1)*.97);S.put((q,6),xx,yy2,1.,s*(.55),(.6,1.4,1.2,.34))
# blossoms: garland down both sides of the opening, a few scattered on the satin
B=[blossom(20,6,k) for k in range(6)];BN=[blossom(20,6,k+10,leaf=False) for k in range(4)]
def on(uu,vv):return CX+6*math.sin(vv*2.2)+uu*float(hw(vv)),Y0+vv*(LEN+30*math.sqrt(max(0,1-uu*uu)))
for uu,vv,k,z in((-.80,.40,.50,0),(-.50,.56,.62,1),(-.86,.66,.62,2),(-.66,.80,.72,3),(.62,.36,.48,4),(.84,.52,.56,5),(.60,.62,.66,0),(.86,.78,.66,1),(-.42,.30,.44,4),(.44,.24,.38,2),(-.93,.86,.5,5)):S.put(B[z],*on(uu,vv),k,r.uniform(-.5,.5),(1.,2.4,2.2,.42),a=1.)
for s in(-1,1):
    for vv,k,z in((.90,.95,0),(.79,.72,1),(.69,.60,2),(.60,.50,3)):
        o_=.10+.44*vv**.85;S.put(B[z],*on(s*o_,vv),k,r.uniform(-.6,.6));S.put(BN[z],*on(s*(o_+.085),vv+.045),k*.55,r.uniform(-1,1))
        S.put(pearl(2.6,10),*on(s*(o_-.05),vv+.05),1.)
# ---------- bodice
bod=path([(176,178),(186,150),(206,146)],[(206,146),(222,178),(262,186)],[(262,186),(302,178),(318,146)],[(318,146),(338,150),(348,178)],[(348,178),(352,232),(334,300)],[(334,300),(300,320),(262,322)],[(262,322),(224,320),(190,300)],[(190,300),(172,232),(176,178)])
m=S.m(bod);S.cast(m,0,3,3,.30);bw=np.interp(Y,[150,178,232,300,320],[74,88,91,75,72]).astype(np.float32);bu=np.clip((X-CX)/bw,-1,1);bc=np.sqrt(np.clip(1-bu*bu,0,1));seam=np.exp(-((abs(X-CX)-(41-10*np.clip((Y-190)/115,0,1)))/1.6)**2);h=bc*46-seam*1.8+1.1*np.sin(bu*16+Y*.10)*np.clip((Y-262)/40,0,1)
bust=8*np.exp(-(((abs(X-CX)-28)/24)**2+((Y-222)/22)**2));S.satin(m,h+bust,PINK,1.,sp=.5,gl=16,ao=seam*.16+.10*np.clip((Y-285)/30,0,1),out='#7a2450',outw=1.,outa=.75)
pm=m*np.clip((26-9*np.clip((Y-190)/115,0,1)-abs(X-CX))*SC+.5,0,1);dm=(np.cos((X-CX)*.62+(Y)*.40)*np.cos((X-CX)*.62-(Y)*.40));S.satin(pm,bc*46+bust+dm*.8,IVORY,1.,sp=.35,gl=14,ao=.10*(dm<-.2),out='#a8607e',outw=.7,outa=.6)
for k,yy in enumerate(np.arange(236,300,11.5)):
    ww=20-6*(yy-236)/64
    for s in(-1,1):
        p=[(CX-s*ww,yy-5),(CX+s*ww,yy+6)];q=S.m([p],2.3);S.cast(q,.3,.9,.7,.30);S.satin(q,puff(q,2*SC)[0]/SC,MINT,1.,sp=.3,out='#2d6b5c',outw=.4,outa=.5)
    for s in(-1,1):S.put(pearl(1.7,10),CX+s*(ww+1),yy+(6 if s>0 else 6),1.,0,(.3,.7,.6,.3))
# neckline: gathered lace and a string of pearls
nk=bez([(203,148),(222,179),(262,187)],30)+bez([(262,187),(302,179),(321,148)],30)[1:]
for i in range(0,len(nk)-1,2):
    x_,y_=nk[i];tx,ty=nk[min(i+1,len(nk)-1)][0]-nk[max(i-1,0)][0],nk[min(i+1,len(nk)-1)][1]-nk[max(i-1,0)][1];R_=7.6;a_,b_,n=small(R_+1,6);d=np.sqrt((a_/(R_*.72))**2+(b_/R_)**2);q=np.zeros((n,n,4),np.float32);w_=.70+.24*np.cos(a_*1.9)*np.clip(b_/R_+.6,0,1)-.18*np.clip(-b_/R_,0,1);layer(q,grad4(w_,LACE),np.clip((1-d)*R_*6*.6+.5,0,1));S.put((q,6),x_,y_+5,1.,math.atan2(ty,tx),(.5,1.5,1.4,.34))
for i in np.linspace(0,len(nk)-1,29):
    j=int(i);S.put(pearl(2.5,10),nk[j][0],nk[j][1]+.5,1.,0,(.4,1.,.9,.36))
# ---------- puffed sleeves
for s in(-1,1):
    cx,cy=CX+s*88,180.;ex=[(cx+48*math.cos(t)*(1.+.02*math.cos(t*9)),cy+42*math.sin(t)*(1.+.03*math.cos(t*11))) for t in np.linspace(0,2*math.pi,120)];m=S.m([ex]);x_,y_=(X-cx)/48,(Y-cy)/42;d=np.clip(np.sqrt(x_*x_+y_*y_),0,1);an=np.arctan2(y_+1.55,x_*1.05);g1=np.cos(an*17+s*.4);an2=np.arctan2(y_-1.75,x_*1.1);g2=np.cos(an2*19);h=np.sqrt(np.clip(1-d*d,0,1))*38+g1*2.7*np.clip(.9-y_*.9,0,1)+g2*2.7*np.clip(.55+y_*.9,0,1)
    S.cast(m,-s*1.5,4,4,.42);S.satin(m,h,PINK,.92,sp=.55,gl=16,ao=.10*np.clip(-g1,0,1)*np.clip(.6-y_,0,1)+.14*np.clip(-g2,0,1)*np.clip(y_+.3,0,1),out='#7a2450',outw=1.1,outa=.8,bounce=.18)
    for bx,by,k,z in((-.35,-.35,.42,0),(.38,-.05,.50,1),(-.18,.34,.40,2)):S.put(B[z],cx+bx*48,cy+by*42,k,s*.3+z,(.8,1.8,1.6,.36))
    cu=path([(cx-32,cy+33),(cx,cy+46),(cx+32,cy+33)],[(cx+32,cy+33),(cx+34,cy+38),(cx+31,cy+45)],[(cx+31,cy+45),(cx,cy+58),(cx-31,cy+45)],[(cx-31,cy+45),(cx-34,cy+38),(cx-32,cy+33)])
    for i,t in enumerate(np.linspace(-.92,.92,15)):
        a_,b_,n=small(6.5,6);d_=np.sqrt((a_/4.0)**2+(b_/5.6)**2);q=np.zeros((n,n,4),np.float32);layer(q,grad4(.72+.2*np.cos(a_*2.4)-.15*np.clip(-b_/5,0,1),LACE),np.clip((1-d_)*5*6*.6+.5,0,1));S.put((q,6),cx+t*31,cy+50+7*(1-t*t)-1,1.,-t*.35,(.4,1.2,1.1,.32))
    m=S.m(cu);h,_=puff(m,6*SC);S.cast(m,0,1.5,1.5,.36);S.satin(m,h/SC+1.*np.cos((X-cx)*.9),MINT,1.,sp=.6,gl=18,out='#2d6b5c',outw=.8,outa=.75)
    S.put(gem(4.6,((.93,.62,.16),(1.,.93,.62),(.50,.24,.04)),10),cx,cy+45.5,1.,0,(.4,1.,.9,.4))
# ---------- sash and bow
sash=path([(187,280),(224,300),(262,301)],[(262,301),(300,300),(337,280)],[(337,280),(342,297),(342,314)],[(342,314),(302,334),(262,336)],[(262,336),(222,334),(182,314)],[(182,314),(182,297),(187,280)])
m=S.m(sash);S.cast(m,0,4,4,.50);sy=(Y-(301-20*((X-CX)/76)**2*.9))/35;h=np.sqrt(np.clip(1-((X-CX)/84)**2,0,1))*44+3.4*np.sin(sy*math.pi*2.6+.5*np.sin(X*.05))+1.2*np.sin(X*.33+sy*3)*np.exp(-((X-CX)/34)**2);S.satin(m,h,MINT,1.05,sp=.62,gl=16,ao=.10*(np.sin(sy*math.pi*2.6+.5*np.sin(X*.05))<-.4),out='#2d6b5c',outw=1.,outa=.8)
def ribbon(pp,rad,st=MINT,o='#2d6b5c',kx=0,ky=0,n=10,am=2.4,sh=.5):
    m=S.m(pp);S.cast(m,.6,4,3.5,sh);h,_=puff(m,rad*SC);an=np.arctan2(Y-ky,abs(X-kx)+1e-3);d=np.hypot(X-kx,Y-ky);S.satin(m,h/SC*.9+am*np.cos(an*n)*np.clip(1.15-d/62,0,1)+am*.5*np.cos(an*n*1.9+1),st,1.05,sp=.7,gl=18,ao=.10*(np.cos(an*n)<-.5)*np.clip(1.1-d/60,0,1),out=o,outw=1.,outa=.8)
kx,ky=262.,318.
for s in(-1,1):   # tails
    ribbon(path([(kx+s*4,ky+4),(kx+s*20,ky+40),(kx+s*22,ky+84),(kx+s*44,ky+128)],[(kx+s*44,ky+128),(kx+s*36,ky+126),(kx+s*28,ky+118)],[(kx+s*28,ky+118),(kx+s*22,ky+128),(kx+s*14,ky+134)],[(kx+s*14,ky+134),(kx+s*2,ky+90),(kx-s*2,ky+46),(kx-s*5,ky+8)]),9,kx=kx,ky=ky-30,n=16,am=1.8)
for s in(-1,1):   # loops
    ribbon(path([(kx+s*3,ky-5),(kx+s*20,ky-40),(kx+s*60,ky-42),(kx+s*66,ky-14)],[(kx+s*66,ky-14),(kx+s*72,ky+14),(kx+s*56,ky+34),(kx+s*36,ky+26)],[(kx+s*36,ky+26),(kx+s*18,ky+20),(kx+s*3,ky+7)]),13,kx=kx,ky=ky,n=13,am=2.6)
    q=S.m(path([(kx+s*30,ky-14),(kx+s*46,ky-22),(kx+s*58,ky-14)],[(kx+s*58,ky-14),(kx+s*60,ky+4),(kx+s*46,ky+12)],[(kx+s*46,ky+12),(kx+s*36,ky+4),(kx+s*30,ky-14)]));S.over(np.broadcast_to(A(.13,.36,.32),q.shape+(3,)),blur(q,2.4*SC)*.52)
kn=path([(kx-13,ky-13),(kx,ky-18),(kx+13,ky-13)],[(kx+13,ky-13),(kx+17,ky),(kx+13,ky+14)],[(kx+13,ky+14),(kx,ky+19),(kx-13,ky+14)],[(kx-13,ky+14),(kx-17,ky),(kx-13,ky-13)]);m=S.m(kn);S.cast(m,0,2.5,2.5,.5);h,_=puff(m,13*SC);S.satin(m,h/SC+1.5*np.cos((Y-ky)*.62),MINT,1.05,sp=.7,out='#2d6b5c',outw=1.,outa=.8);S.put(BN[1],kx,ky,.72,.2,(.6,1.6,1.5,.4));
# ---------- heart brooch
def heart(cx,cy,r_):return [[(cx+r_*.0625*16*math.sin(t)**3,cy-r_*.0625*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0,2*math.pi,80)]]
m=S.m(heart(262,207,15));S.cast(m,.6,2.2,2,.45);h,_=puff(m,7*SC);S.satin(m,h/SC,GOLD,1.25,sp=.9,gl=20,out='#5a2c0c',outw=.8,outa=.8);m=S.m(heart(262,206.6,9.6));h,_=puff(m,8*SC);S.satin(m,h/SC,[(0,'#5c0620'),(.3,'#b40f3a'),(.55,'#ea3560'),(.8,'#ff8aa2'),(1,'#ffe2e8')],1.2,sp=1.,gl=24,out='#5c0620',outw=.5,outa=.6)
r=np.random.default_rng(11)
for _ in range(70):
    uu=r.uniform(-.95,.95);vv=r.uniform(.1,.95);S.put(star_glint(4,8),*on(uu,vv),r.uniform(.35,1.),0,None,a=float(r.uniform(.4,1)))
np.save('/tmp/art/gown.npy',S.b.astype(np.float16));save('/tmp/art/gown.png',np.dstack([np.clip(S.b[...,:3]/np.maximum(S.b[...,3:],1e-3),0,1),S.b[...,3:]]),A(.80,.85,.92))
print(S.W,S.H)
