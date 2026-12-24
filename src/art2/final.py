# floor, lanterns, characters, buttons, light -> the finished picture
import sys;sys.path.insert(0,'/tmp/art/lib')
from cloth import *
W,H=2266,1488;FY=922;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r=np.random.default_rng(12)
def M(p,line=0,clip=()):return mask(p,W,H,1,0,0,clip,line)
def over(B,rgb,a):a=a[...,None];B[...]=B*(1-a)+np.asarray(rgb,np.float32)*a
def screen(B,rgb,a=1.):B[...]=1-(1-B)*(1-np.clip(np.asarray(rgb,np.float32)*a,0,1))
def win(x,y,R):return slice(max(0,int(y-R)),min(H,int(y+R)+1)),slice(max(0,int(x-R)),min(W,int(x+R)+1))
def glow(B,x,y,R,c,a):
    q=win(x,y,R*1.6);d=np.sqrt((xx[q]-x)**2+(yy[q]-y)**2)/R;B[q]=1-(1-B[q])*(1-np.clip(A(*c)*(np.exp(-(d*1.7)**2)*a)[...,None],0,1))
wall=np.load('/tmp/art/wall.npy').astype(np.float32)
B=np.dstack([blur(wall[...,k],1.25) for k in range(3)])          # the wall stands a little out of focus, so that the characters come forward
# ================= polished marble floor
yh=752.;d=np.maximum(yy-yh,1);X_=(xx-1133)*728/330/d;Z_=1790./d;a,b=X_+Z_,X_-Z_;ck=((np.floor(a)+np.floor(b))%2);fa,fb=abs((a%1)-.5)*2,abs((b%1)-.5)*2;px=d/728*330/1.5
vn=np.clip(1-abs(noise(W,H,120,31,5)+.5*np.sin(X_*2.2+Z_*1.3))*5.5,0,1);v2=noise(W,H,90,32,5)
c1=np.array([.985,.905,.875],np.float32)*(1+.035*v2[...,None])*(1-.13*vn[...,None]*A(.4,1.,.9));c2=np.array([.66,.50,.72],np.float32)*(1+.06*v2[...,None])*(1+.14*vn[...,None]);ed=np.clip((1-np.maximum(fa,fb))*px*.5,0,1)
aa=np.clip((np.minimum(1-fa,1-fb)*px*.25),0,1);F=c1*(1-ck[...,None])+c2*ck[...,None];mid=(c1+c2)*.5;F=mid*(1-aa[...,None])+F*aa[...,None]
gl=np.clip(1.25-np.minimum(1-fa,1-fb)*px*.55,0,1)*np.clip((yy-FY)/110,0,1);F=F*(1-gl[...,None]*.75)+A(.93,.70,.36)*gl[...,None]*.75            # fine brass inlay
dep=np.clip((yy-FY)/(H-FY),0,1);F=F+(mid-F)*(.45*(1-dep)**2)[...,None];F=F*(.76+.24*np.clip(dep*1.6+.15,0,1))[...,None]*A(1.,.955,.97)
ys=np.clip(FY-(yy-FY)*1.02,0,H-1);rf=cv2.remap(wall,xx+2.5*noise(W,H,26,33,2),ys,cv2.INTER_LINEAR);r1=cv2.GaussianBlur(rf,(0,0),sigmaX=3,sigmaY=9);r2=cv2.GaussianBlur(rf,(0,0),sigmaX=11,sigmaY=34);rf=r1*(1-dep[...,None])+r2*dep[...,None]
k=(.46*(1-dep)**1.5+.13)[...,None];F=F*(1-k)+(F*.35+rf*.9)*k+np.clip(rf-.55,0,1)*k*.6
m=np.clip(yy-FY+.5,0,1);over(B,np.clip(F,0,1),m);B*=1-(.42*np.exp(-np.clip(yy-FY,0,None)/16)*m)[...,None]*A(.7,1.,.8)
# round inlay and the pool of light
cx,cy=1133.,1312.;e=np.sqrt(((xx-cx)/640)**2+((yy-cy)/112)**2);ring=np.clip(1-abs(e-1)*640*(.18+.82*abs((xx-cx)/640/np.maximum(e,.01)))/5.5,0,1)*m;over(B,grad4(np.clip(.55+.35*np.sin((xx+yy)*.012),0,1),GOLD),ring*.85);ring=np.clip(1-abs(e-.93)*640*(.18+.82*abs((xx-cx)/640/np.maximum(e,.01)))/2.4,0,1)*m;over(B,A(.93,.70,.36),ring*.7)
screen(B,A(1.,.86,.62),(np.exp(-(e*.98)**2.6)*.50*m)[...,None]);sx=(xx-cx)/(120+(yy/1312)*520);beam=np.exp(-(abs(sx)*1.12)**4)*np.clip(yy/1312,0,1)**.8*np.clip((1330-yy)/60,0,1);screen(B,A(1.,.88,.72),(beam*.075)[...,None])
# ================= a string of small lanterns under the swags
def lantern(R=30,c=0,ps=4):
    n=int(R*3.6*ps);y,x=np.mgrid[0:n,0:n].astype(np.float32);x=(x-n/2)/ps;y=(y-n/2)/ps;im=np.zeros((n,n,4),np.float32);u=x/R;v=y/(R*.86);dd=np.sqrt(u*u+v*v);z=np.sqrt(np.clip(1-dd*dd,0,1));ph=np.arcsin(np.clip(u/np.sqrt(np.clip(1-v*v,1e-3,1)),-1,1));rib=np.clip(abs(np.sin(ph*4.5)),0,1);P_=[[(0,'#7d1220'),(.35,'#d9302f'),(.65,'#ff7a3c'),(.88,'#ffd27a'),(1,'#fff8dc')],[(0,'#8a4a08'),(.35,'#e8921c'),(.65,'#ffc348'),(.88,'#ffe9a4'),(1,'#fffdf0')],[(0,'#8a1c50'),(.35,'#e4568a'),(.65,'#ff9ab0'),(.88,'#ffdcc8'),(1,'#fffaf0')]][c]
    w=.10+.80*z**1.3*np.exp(-((v-.10)/.95)**2)-.16*(1-rib)**3+.06;layer(im,grad4(np.clip(w,0,1),P_),np.clip((1-dd)*R*ps*.8+.5,0,1))
    def bar(y0,y1,w0,w1):
        t=np.clip((y-y0)/(y1-y0),0,1);hw_=w0+(w1-w0)*t;mm=np.clip((np.minimum(y-y0,y1-y))*ps+.5,0,1)*np.clip((hw_-abs(x))*ps+.5,0,1);layer(im,grad4(np.clip(.62+.35*np.cos((x/hw_)*1.8-.6)-.2*t,0,1),GOLD),mm)
    bar(-R*1.0,-R*.78,R*.26,R*.46);bar(R*.78,R*.98,R*.46,R*.26);bar(-R*1.75,-R*1.0,.9,.9)
    fr=np.clip((np.minimum(y-R*.98,R*1.72-y))*ps+.5,0,1)*np.clip((R*.17*(1+.35*(y-R)/R)-abs(x))*ps+.5,0,1)*(.62+.38*(np.cos(x*4.2)>-.3));layer(im,grad4(np.clip(.52+.3*np.cos(x*4.2),0,1),GOLD),fr);return im,ps
def put(B,im,x,y,sc,ps,rot=0.,a=1.,add=False,mirror=False):
    """premultiplied sprite, centre at x,y"""
    z=sc/ps;h,w=im.shape[:2];R=int(math.hypot(w,h)*z/2)+3;n=2*R+1;ax,ay=int(x)-R,int(y)-R;c_,s_=math.cos(rot)*z,math.sin(rot)*z;q=im if z>.72 else cv2.GaussianBlur(im,(0,0),.40/z);M_=np.float32([[c_,-s_,x-ax-c_*w/2+s_*h/2],[s_,c_,y-ay-s_*w/2-c_*h/2]]);q=cv2.warpAffine(q,M_,(n,n),flags=cv2.INTER_LINEAR);x0,y0,x1,y1=max(0,ax),max(0,ay),min(W,ax+n),min(H,ay+n)
    if x1<=x0 or y1<=y0:return
    q=q[y0-ay:y1-ay,x0-ax:x1-ax]*a;b_=B[y0:y1,x0:x1];b_[...]=(1-(1-b_)*(1-q[...,:3])) if add else b_*(1-q[...,3:])+q[...,:3]
LN=[lantern(30,c) for c in range(3)];pos=[]
for k in range(-1,5):
    x0=305+504*k
    for i in range(1,5):u=i/5.;x=x0+504*u;y=30+132*math.sin(u*math.pi)**.85+22;pos.append((x,y+44+(6 if i%2 else -2),(k*4+i)%3))
for x,y,c in pos:glow(B,x,y,150,[(1.,.45,.28),(1.,.72,.30),(1.,.50,.55)][c],.50)
for x,y,c in pos:im,ps=LN[c];put(B,im,x,y,.92,ps);glow(B,x,y,46,(1.,.80,.50),.38)
# ================= characters
def sprite(b,ox,oy,sc,x,y,k,rot=0.):
    """place a premultiplied sprite: its point (ox,oy) px goes to x,y; k = final px per unit"""
    z=k/sc;q=cv2.GaussianBlur(b,(0,0),.42/z) if z<.75 else b;return np.clip(cv2.warpAffine(q,np.float32([[z,0,x-ox*z],[0,z,y-oy*z]]),(W,H),flags=cv2.INTER_LINEAR),0,1)
def stand(B,q,x,y,w,warm=.30,cool=.26,refl=.34,sh=.62):
    a=q[...,3]
    # reflection
    f=cv2.warpAffine(q,np.float32([[1,0,0],[0,-1,2*y+2]]),(W,H));f=cv2.GaussianBlur(f,(0,0),sigmaX=3.5,sigmaY=8);fd=(refl*np.exp(-np.clip(yy-y,0,None)/150))*(yy>y-6);B[...]=B*(1-f[...,3:]*fd[...,None])+f[...,:3]*fd[...,None]*A(.95,.85,.90)
    # shadow on the floor
    for sx_,sy_,k_ in((w*.86,40,sh*.60),(w*.66,22,sh*.85),(w*.50,10,sh*.95)):dd=np.sqrt(((xx-x-8)/sx_)**2+((yy-y-3)/sy_)**2);B*=1-(1-A(.36,.16,.30))*(np.clip(1.25-dd,0,1)**1.4*k_)[...,None]
    # soft dark air behind the figure, so that it separates from the wall
    g_=blur(a,26)*(1-a)*.34;B*=1-(1-A(.42,.24,.42))*g_[...,None]
    B[...]=B*(1-a[...,None])+q[...,:3]
    # warm light from the lanterns above, cool light from the windows
    ra=np.clip(a-cv2.warpAffine(blur(a,2.2),np.float32([[1,0,3],[0,1,7]]),(W,H)),0,1)*a;screen(B,A(1.,.84,.56),(ra*warm)[...,None]);rb=np.clip(a-cv2.warpAffine(blur(a,2.),np.float32([[1,0,-6],[0,1,2]]),(W,H)),0,1)*a;screen(B,A(.62,.60,1.),(rb*cool)[...,None])
def beast_(k,x,y,s):q=np.load(f'/tmp/art/b_{k}.npy').astype(np.float32);j=json.load(open(f'/tmp/art/b_{k}.json'));return sprite(q,j['ox'],j['oy'],j['sc'],x,y,s)
stand(B,beast_('deer',196,1300,1.66),196,1300,150);stand(B,beast_('hare',1812,1300,1.70),1812,1300,130)
z=np.load('/tmp/art/zoey.npy').astype(np.float32);stand(B,sprite(z,(262+120)*3,(716+330)*3,3.,872,1306,.955),872,1300,310,warm=.26,cool=.18,sh=.86,refl=.24)
stand(B,beast_('bear_h',1392,1312,2.30),1392,1312,230,warm=.34,cool=.42)
stand(B,beast_('cat',452,1408,1.72),452,1408,165);stand(B,beast_('lion',2064,1408,1.72),2064,1408,175)
# ================= air: petals, sparkles, soft lights
for _ in range(34):
    x,y=r.uniform(0,W),r.uniform(170,1250);R=r.uniform(10,34);q=win(x,y,R*1.3);dd=np.sqrt((xx[q]-x)**2+(yy[q]-y)**2)/R;c=[(1.,.80,.52),(1.,.62,.72),(.75,.70,1.)][r.integers(3)];al=(np.clip((1-dd)*R*.25+.5,0,1)*(.55+.45*np.clip(dd,0,1)**4))*r.uniform(.05,.15);B[q]=1-(1-B[q])*(1-A(*c)*al[...,None])
def petal(R=16,ps=5):
    x,y,n=small(R*1.2,ps);u=(y/R+1)/2;w_=.62*np.maximum(0,np.sin(np.clip(u,0,1)**.8*math.pi))**.8*R;tip=np.clip((1-.16*np.exp(-(x/(R*.12))**2)-u)*R*2*ps+.5,0,1);mm=np.clip((w_-abs(x))*ps*.8+.5,0,1)*(u>0)*tip;im=np.zeros((n,n,4),np.float32);layer(im,grad4(np.clip(.42+.45*u-.22*x/R,0,1),[(0,'#d9688f'),(.4,'#f6a3bb'),(.7,'#ffd5df'),(1,'#fffafa')]),mm);return im,ps
PT=petal()
for x,y,s,ro,a in((330,470,1.1,.6,1),(604,300,.8,2.1,.95),(1150,820,.8,2.6,1),(1238,340,1.,.3,1),(1660,560,1.1,1.9,1),(1500,250,.8,.9,.9),(1900,470,1.,2.4,1),(2170,660,1.1,.5,1),(60,760,1.1,1.6,1),(300,960,.9,.2,1),(640,1390,1.3,1.4,1),(1180,1420,1.2,.4,1),(1600,1400,1.2,2.2,1),(1660,1180,.9,.8,1),(2230,1190,1.2,1.1,1),(30,1130,1.1,2.4,1)):im,ps=PT;put(B,im,x,y,s*1.15,ps,ro,a)
SG=star_glint(30,4,(1.,.95,.78))
for x,y,s in((1118,560,1.35),(1056,470,.8),(1176,640,.7),(1060,640,.55),(1130,430,.6),(560,820,.8),(1620,760,.9),(1240,980,.7),(690,980,.6),(1010,1010,.5),(905,398,.8),(330,1180,.6),(1980,1010,.8),(1560,1000,.55),(2150,900,.6),(120,960,.6)):im,ps=SG;put(B,im,x,y,s,ps,.0,1.,True)
glow(B,1110,540,210,(1.,.62,.78),.26)
# ================= buttons
def disc(x,y,R):return np.clip(R-np.sqrt((xx-x)**2+(yy-y)**2)+.5,0,1)
def metal(m,rad,k=1.4,st=GOLD,out='#4a220a',base=.50,amp=.95):
    h,_=puff(m,rad);d_,s_,n_=light(h,k);w=base+amp*(d_-LK[2]*.86);c=grad4(w,st);q=(s_**14+s_**60)[...,None];c=np.clip(c+(1-c)*q,0,1);over(B,c,m);e_=np.clip(blur(m,.8)*(1-blur(m,.8))*4,0,1)*np.clip(m*1.6,0,1);over(B,col(out)[0],e_*.8)
def drop(m,dx,dy,sg,k_):global B;B*=1-(1-A(.25,.08,.20))*(cv2.warpAffine(blur(m,sg),np.float32([[1,0,dx],[0,1,dy]]),(W,H))*k_*(1-m))[...,None]
def button(x,y,R,st):
    m=disc(x,y,R);drop(m,0,9,8,.55);ri=np.clip(m-disc(x,y,R-15),0,1);metal(ri,7.5,1.5);mi=disc(x,y,R-14);dd=np.sqrt((xx-x)**2+(yy-y)**2)/R;w=.62-.34*(yy-y)/R-.16*dd**3;over(B,grad4(np.clip(w,0,1),st),mi);ins=np.clip(mi-cv2.warpAffine(blur(mi,6),np.float32([[1,0,0],[0,1,7]]),(W,H)),0,1)*mi;over(B,col('#5a2a14')[0],ins*.45)
    return mi
def gloss(x,y,R,mi):g_=np.clip(1-np.sqrt(((xx-x)/(R*.74))**2+((yy-y+R*.46)/(R*.36))**2),0,1)*np.clip((y-yy)/R*1.2+.2,0,1);screen(B,A(1,1,1),(np.clip(g_*2.2,0,1)*.38*mi)[...,None])
def part(pp,st,rad=9,base=.52,amp=.8,k=1.,o='#5a2a1c',sh=(1,3,3,.4)):m=M(pp);drop(m,*sh);h,_=puff(m,rad);d_,s_,n_=light(h,k);c=grad4(base+amp*(d_-LK[2]*.86),st);c=np.clip(c+(1-c)*(s_**22*.5)[...,None],0,1);over(B,c,m);e_=np.clip(blur(m,.8)*(1-blur(m,.8))*4,0,1)*np.clip(m*1.6,0,1);over(B,col(o)[0],e_*.75);return m
x,y,R=112,117,90;mi=button(x,y,R,[(0,'#e79a2e'),(.45,'#ffca5e'),(.8,'#ffe9a8'),(1,'#fffbe6')]);WD=[(0,'#5e2e12'),(.4,'#a9642c'),(.7,'#d79a58'),(1,'#ffe2b0')];RD=[(0,'#8e1f2c'),(.35,'#d9494e'),(.62,'#f58078'),(.85,'#ffb9a8'),(1,'#fff0e8')]
part([[(x-38,y+2),(x+38,y+2),(x+38,y+46),(x+32,y+51),(x-32,y+51),(x-38,y+46)]],[(0,'#b98f7c'),(.35,'#ead0b8'),(.62,'#fff3e0'),(1,'#ffffff')],10);part([[(x+18,y-44),(x+31,y-44),(x+31,y-14),(x+18,y-20)]],WD,5);part([[(x,y-60),(x+58,y+0),(x+54,y+9),(x+44,y+9),(x,y-36),(x-44,y+9),(x-54,y+9),(x-58,y+0)]],RD,8);part([[(x,y-38),(x+42,y+5),(x-42,y+5)]],RD,16,sh=(0,1,1,.2));
part([[(x-13,y+51),(x-13,y+27)]+[(x-13*math.cos(a_),y+27-13*math.sin(a_)) for a_ in np.linspace(0,math.pi,16)]+[(x+13,y+51)]],WD,6);im,ps=pearl(2.6,8,(1.,.84,.45));put(B,im,x+7,y+36,1.,ps);gloss(x,y,R,mi)
x=322;mi=button(x,y,R,[(0,'#2f8f7c'),(.45,'#6fcab0'),(.8,'#b9f0dc'),(1,'#f2fffa')]);PP=[(0,'#c79a62'),(.35,'#ecd0a0'),(.62,'#fdf0d2'),(1,'#ffffff')]
for i,(a_,b_) in enumerate(((-54,-18),(-18,18),(18,54))):y0,y1=(-10,10) if i%2==0 else (10,-10);part([[(x+a_,y-38+y0*.8+0),(x+b_,y-38+y1*.8),(x+b_,y+42+y1*.8),(x+a_,y+42+y0*.8)]],PP,14,base=.56+(.06 if i%2==0 else -.10),amp=.35,sh=(0,3,3,.35))
def dash(p):
    q=np.array(p,float);dd=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
    for s_ in np.arange(0,dd[-1]-8,17):t_=np.linspace(s_,min(s_+9.5,dd[-1]),4);m=M([[(float(np.interp(u,dd,q[:,0])),float(np.interp(u,dd,q[:,1]))) for u in t_]],6.4);over(B,col('#e2463e')[0],m)
dash([(x-40,y+24),(x-22,y+6),(x-4,y+20),(x+14,y+4),(x+30,y-6)]);pin=[[(x+34,y+4),(x+20,y-20)]+[(x+34+15*math.cos(a_),y-28+15*math.sin(a_)) for a_ in np.linspace(math.pi*.86,math.pi*2.14,26)]+[(x+48,y-20)]];part(pin,RD,8);over(B,A(1.,.96,.92),disc(x+34,y-28,5.6));gloss(x,y,R,mi)
# ================= one light over everything, and paper grain like the book
lum=(B*A(.3,.59,.11)).sum(-1,keepdims=True);bl=np.dstack([blur(np.clip(B[...,k]-.72,0,1),22) for k in range(3)]);screen(B,bl,.95);vg=1-.30*np.clip(np.sqrt(((xx-W/2)/(W*.62))**2+((yy-H*.56)/(H*.72))**2)-.62,0,1)**1.4;B*=vg[...,None]
B=np.clip(B,0,1);B=B+(B*B*(3-2*B)-B)*.22;B=B*A(1.012,.996,.99)+A(.004,.0,.008)
fi=noise(W,H,2.0,77,2)*.6+noise(W,H,1.3,78,1)*.4;B=np.clip(B*(1+.010*fi[...,None])+.002*fi[...,None],0,1)
save('/tmp/art/after.png',B);print('ok')
