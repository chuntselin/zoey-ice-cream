# the ballroom, repainted. final pixels: 2266 x 1488 (iPad mini, landscape)
import sys;sys.path.insert(0,'/tmp/art/lib')
from cloth import *
W,H=2266,1488;FY=922;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r=np.random.default_rng(4)
def M(p,line=0,clip=()):return mask(p,W,H,1,0,0,clip,line)
def lin(stops,t):return grad4(t,stops)
def over(B,rgb,a):a=a[...,None];B[...]=B*(1-a)+np.asarray(rgb,np.float32)*a
def screen(B,rgb,a=1.):B[...]=1-(1-B)*(1-np.clip(np.asarray(rgb,np.float32)*a,0,1))
def glow(B,x,y,R,c,a):d=np.sqrt((xx-x)**2+(yy-y)**2)/R;screen(B,A(*c),(np.exp(-(d*1.7)**2)*a)[...,None])
def metal(B,m,rad,k=1.4,st=GOLD,out='#4a220a',base=.48,amp=.95,oa=.8,sp=1.,cast=None):
    if cast:q=cv2.warpAffine(blur(m,cast[2]),np.float32([[1,0,cast[0]],[0,1,cast[1]]]),(W,H))*cast[3]*(1-m);B*=1-(1-A(.30,.12,.24))*q[...,None]
    h,_=puff(m,rad);d,s,n=light(h,k);w=base+amp*(d-LK[2]*.86);c=lin(st,w);q=(s**14*sp+s**60*sp)[...,None];c=np.clip(c+(1-c)*q,0,1);over(B,c,m);e=np.clip(blur(m,.8)*(1-blur(m,.8))*4,0,1)*np.clip(m*1.6,0,1);over(B,col(out)[0],e*oa)
# ================= the sky outside
t=np.clip(yy/900,0,1);SKY=lin([(0,'#0d0b33'),(.30,'#241a5c'),(.55,'#4b2f86'),(.76,'#8b4c9c'),(.90,'#d9789d'),(1,'#ffb48f')],t)
n1=noise(W,H,260,1,5);n2=noise(W,H,120,2,5);neb=np.clip(n1*.7+n2*.5,-1,1.4);SKY=np.clip(SKY+np.clip(neb,0,1)[...,None]*A(.20,.10,.26)*(1-t*.6)[...,None]-np.clip(-neb,0,1)[...,None]*A(.04,.03,.05),0,1)
for _ in range(1100):
    x,y=r.uniform(0,W),r.uniform(0,760);s=r.random()**5;c=[(1,.96,.86),(.82,.88,1),(1,.84,.92)][r.integers(3)];R=1.0+2.3*s;x0,x1,y0,y1=int(max(0,x-9)),int(min(W,x+10)),int(max(0,y-9)),int(min(H,y+10))
    if x1<=x0 or y1<=y0:continue
    d=np.sqrt((xx[y0:y1,x0:x1]-x)**2+(yy[y0:y1,x0:x1]-y)**2);q=np.clip(np.exp(-(d/R)**2)*(.35+.65*s+.2)+np.exp(-(d/(R*3))**2)*.22*s,0,1)*(1-.55*y/760);SKY[y0:y1,x0:x1]=1-(1-SKY[y0:y1,x0:x1])*(1-q[...,None]*A(*c))
def bigstar(x,y,k):
    im,ps=star_glint(26*k,2,(1.,.97,.84));h=im.shape[0];x0,y0=int(x-h/2),int(y-h/2)
    if x0<0 or y0<0 or x0+h>W or y0+h>H:return
    SKY[y0:y0+h,x0:x0+h]=1-(1-SKY[y0:y0+h,x0:x0+h])*(1-im[...,:3])
for x,y,k in((470,360,.9),(706,640,.7),(480,690,.6),(998,330,.8),(1180,640,.6),(1500,560,.7),(1660,330,1.),(1980,350,.8),(2190,560,.9),(2050,690,.6),(90,420,.9),(170,620,.7)):bigstar(x,y,k)
# moon
mx,my,mr=604,430,66;d=np.sqrt((xx-mx)**2+(yy-my)**2);glow(SKY,mx,my,300,(1.,.72,.62),.26);glow(SKY,mx,my,130,(1.,.92,.72),.60);mm=np.clip(mr-d+.5,0,1);z=np.sqrt(np.clip(1-(d/mr)**2,0,1));mar=np.clip(noise(W,H,34,9,3)*1.1,0,1);mc=lin([(0,'#d8a86a'),(.4,'#f6d79a'),(.75,'#fff3cf'),(1,'#ffffff')],np.clip(.55+.35*z-.30*mar-.10*((xx-mx)*.6+(yy-my))/mr,0,1));over(SKY,mc,mm)
# clouds lit from below
cl=np.zeros((H,W),np.float32);cs=np.zeros((H,W),np.float32)
for k in range(120):
    x,y=r.uniform(-50,W+50),760-abs(r.normal(0,46))+30;R=r.uniform(26,70);d=np.sqrt(((xx-x)/1.5)**2+(yy-y)**2);q=np.exp(-(d/R)**2.4);cl=1-(1-cl)*(1-q*.75);cs=np.maximum(cs,q*np.clip(.5+(yy-y)/R*.5,0,1))
over(SKY,lin([(0,'#7a4a9a'),(.4,'#c56fa4'),(.7,'#ffa79a'),(1,'#ffe0b8')],np.clip(.25+cs*.9+.15*n2,0,1)),blur(cl,3)*.72)
# far hills and the town
def hill(b,a,f,s,c,al):y=b+a*np.sin(xx[0]*f+s)+a*.5*np.sin(xx[0]*f*2.3+s*2);over(SKY,c,np.clip(yy-y[None],0,1)*al)
hill(800,26,.004,1,A(.36,.22,.50),.9);hill(836,18,.006,3,A(.26,.16,.42),.95)
for k in range(150):
    x=r.uniform(-20,W);w=r.uniform(18,46);h=r.uniform(24,120)*(1.3 if abs(x-1604)<200 else 1);y=930-h-28;c=A(.17,.11,.32)*r.uniform(.75,1.2);m=M([[(x,y),(x+w,y),(x+w,935),(x,935)]]);over(SKY,c,m)
    for i in range(int(w//7)):
        for j in range(int(h//9)):
            if r.random()<.42:X_,Y_=int(x+3+i*7),int(y+5+j*9);SKY[max(0,Y_):Y_+4,max(0,X_):X_+3]=A(1.,.80,.48)*r.uniform(.6,1.)
# Taipei 101
TX=1604;y=884.
def seg(y0,y1,w0,w1,lit=1.):
    m=M([[(TX-w0,y0),(TX+w0,y0),(TX+w1,y1),(TX-w1,y1)]]);u=np.clip((xx-TX)/max(w0,w1),-1,1);over(SKY,lin([(0,'#1c1546'),(.5,'#3c2c78'),(.8,'#6a4ca0'),(1,'#9a78c4')],np.clip(.62-.45*u*u-.28*u,0,1)),m)
    for q in np.arange(min(y0,y1)+5,max(y0,y1)-3,6.5):
        row=m*np.clip(1.3-abs(yy-q),0,1)*(np.sin(xx*1.05)>-.2);over(SKY,A(1.,.86,.55),row*(.42+.30*np.sin(q*7.7))*lit)
    e=M([[(TX-w0,y0),(TX+w0,y0)]],2.6);screen(SKY,A(.42,1.,.92),e[...,None]*.9);screen(SKY,A(.30,.90,.95),(blur(e,5)*1.6)[...,None])
seg(884,792,52,46)
for i in range(8):seg(792-i*40-40,792-i*40,40-i*.9,31-i*.9)
seg(472-24,472,20,24);seg(448-20,448,13,17);m=M([[(TX-3.4,428),(TX+3.4,428),(TX+1,330),(TX-1,330)]]);over(SKY,A(.80,.70,.95),m);glow(SKY,TX,330,34,(1.,.5,.5),.9);glow(SKY,TX,620,250,(.55,.42,1.),.26)
# fireworks
def burst(x,y,R,c,n=84,seed=0,c2=None):
    q=np.random.default_rng(seed);T=np.zeros((H,W,4),np.float32);
    for k in range(n):
        a=k*2*math.pi/n+q.normal(0,.03);L_=R*q.uniform(.80,1.04);g_=R*.16;p=[]
        for i in range(20):u=i/19;v_=1-(1-u)**1.9;p.append((x+math.cos(a)*L_*v_,y+math.sin(a)*L_*v_+g_*u*u,.8+2.0*u,(.05+.95*u**1.3)))
        k_=np.ascontiguousarray(np.array(p,np.float32));cc=c if (k%2 or not c2) else c2;L.line(P(T),W,H,P(k_),len(p),*[float(v) for v in cc],None)
        ex,ey=p[-1][0],p[-1][1];X0,X1,Y0,Y1=int(max(0,ex-6)),int(min(W,ex+7)),int(max(0,ey-6)),int(min(H,ey+7))
        if X1>X0 and Y1>Y0:d=np.exp(-((xx[Y0:Y1,X0:X1]-ex)**2+(yy[Y0:Y1,X0:X1]-ey)**2)/5.);e_=np.append(np.asarray(cc,np.float32)*.45+.55,1.);T[Y0:Y1,X0:X1]=T[Y0:Y1,X0:X1]*(1-d[...,None])+d[...,None]*e_
    g_=np.stack([blur(T[...,i],9) for i in range(3)],-1);sat=g_-g_.mean(-1,keepdims=True)*.45;SKY[...]=np.clip(SKY*(1-T[...,3:]*.55)+T[...,:3]*.95+np.clip(sat,0,1)*1.1,0,1);glow(SKY,x,y,R*1.25,c,.26)
burst(1010,400,100,(1.,.28,.44),84,1,(1.,.72,.36));burst(1176,560,72,(.30,.78,1.),76,2,(.80,1.,.95));burst(1508,430,70,(1.,.62,.16),80,3,(1.,.92,.55));burst(1694,560,62,(.62,.42,1.),66,4,(.95,.75,1.));burst(2110,460,108,(1.,.30,.60),90,5,(1.,.80,.45));burst(96,510,94,(.28,.95,.72),80,6,(1.,.96,.60));burst(500,600,60,(1.,.42,.62),60,7)
# ================= the wall
t=np.clip(yy/FY,0,1);B=lin([(0,'#24164a'),(.35,'#43286c'),(.7,'#694189'),(1,'#8a5ca0')],t);B=B*(1+.03*noise(W,H,60,5,4)[...,None])
gx,gy=84.,112.;row=np.floor(yy/gy);u=((xx+(row%2)*gx/2)/gx%1-.5)*gx;w_=(yy/gy%1-.5)*gy;R_=np.hypot(u,w_*.80);th=np.arctan2(w_*.8,u);ros=24+9*np.cos(6*th)-R_;ros2=11+4*np.cos(6*th+math.pi)-R_;scr=np.cos(np.hypot(abs(u)-24,w_-30)*.62)*(np.hypot(abs(u)-24,w_-30)<15);dm=np.clip(ros*.6,0,1)*(1-np.clip(ros2*.6,0,1))+np.clip((5-R_)*.6,0,1)+np.clip(scr*1.5-.3,0,1)*.8+np.clip(2.2-abs(np.hypot(u,w_)-44)*1.2,0,1)*.35
over(B,A(.96,.76,.72),np.clip(dm,0,1)*(.11+.06*(1-t)))
# wainscot: rose panels with gold beading
m=M([[(0,800),(W,800),(W,FY),(0,FY)]]);over(B,lin([(0,'#5a3a7c'),(.5,'#8d66a8'),(1,'#c3a0cf')],np.clip(.62-.35*(yy-800)/120+.05*noise(W,H,40,8,3),0,1)),m);metal(B,M([[(0,792),(W,792),(W,804),(0,804)]]),6,cast=(0,5,4,.45));metal(B,M([[(0,908),(W,908),(W,924),(0,924)]]),8)
for k in range(-1,6):
    for dx in(-0,):
        for s in(-1,1):
            x=305+504*k+s*66;a,b=(x-0,x+18) if s>0 else (x-18,x)
            metal(B,M([[(a,822),(b,822),(b,892),(a,892),(a,822)]],3.),1.6,cast=(1,2,2,.35))
# ================= windows
CXS=[76+504*k for k in range(5)]
def arch(cx,hw_,top,bot,n=60):
    p=[(cx-hw_,bot)];hgt=300.
    for i in range(n+1):a=math.pi-i*math.pi/n;p.append((cx+hw_*math.cos(a)*(1),top+hgt-hgt*abs(math.sin(a))**.86))
    p.append((cx+hw_,bot));return p
G=np.zeros((H,W),np.float32)
for cx in CXS:
    # deep reveal, then glass
    o=arch(cx,162,200,FY-2);i_=arch(cx,139,226,FY-24);mo=M([o]);q=blur(mo,16)*(1-mo);B*=1-(1-A(.40,.18,.34))*(q*.55)[...,None];mi=M([i_]);G=np.maximum(G,mi);over(B,SKY,mi)
    # inner shadow of the frame on the glass, soft reflections
    ins=np.clip(mi-blur(mi,12),0,1);over(B,A(.05,.03,.16),np.clip(ins*1.3,0,1)*mi*.55);ref=np.clip(np.sin((xx*.62+yy*.36-cx*.62)*.028+1.)*3-2.1,0,1);screen(B,A(.80,.78,1.),(ref*mi*.10)[...,None])
    # bars
    bars=[]
    for s in(-1/3,1/3):bars.append([(cx+139*s,FY-24),(cx+139*s,526)])
    for yb in(FY-150,FY-290,526):bars.append([(cx-139,yb),(cx+139,yb)])
    m=M(bars,6.2)*mi;metal(B,m,3.1,cast=(2,3,2.5,.45));a_=np.linspace(math.pi,0,40);m=M([[(cx+70*math.cos(a),526-96*math.sin(a)) for a in a_]],5.4)*mi;metal(B,m,2.7,cast=(2,3,2.5,.4))
    for a in(math.pi*.25,math.pi*.5,math.pi*.75):m=M([[(cx+70*math.cos(a),526-96*math.sin(a)),(cx+139*math.cos(a)*1.02,226+300-300*abs(math.sin(a))**.86)]],5.)*mi;metal(B,m,2.5)
    # gilt frame: two mouldings and a keystone
    fr=np.clip(mo-mi,0,1);metal(B,fr,11,1.5,cast=(0,8,8,.55));over(B,A(.42,.20,.06),np.clip(1.3-abs(cv2.distanceTransform((fr>.5).astype(np.uint8),cv2.DIST_L2,5)-6.5),0,1)*fr*.65)
    m=M([[(cx-20,186),(cx+20,186),(cx+13,240),(cx-13,240)]]);metal(B,m,9,1.4,cast=(0,5,4,.5))
    im,ps=gem(9,((.90,.12,.34),(1.,.66,.76),(.42,.02,.14)),6,sy=1.25);im=cv2.resize(im,None,fx=1/6*1.15,fy=1/6*1.15,interpolation=cv2.INTER_AREA);h_=im.shape[0];x0,y0=int(cx-h_/2),int(212-h_/2)
    if x0>0 and x0+h_<W:q=im;B[y0:y0+h_,x0:x0+h_]=B[y0:y0+h_,x0:x0+h_]*(1-q[...,3:])+q[...,:3]
np.save('/tmp/art/glass.npy',G.astype(np.float16))
# ================= marble columns
for k in range(-1,5):
    cx=305+504*k;hw_=44
    if cx<-60 or cx>W+60:continue
    m=M([[(cx-hw_+4,60),(cx+hw_-4,60),(cx+hw_,870),(cx-hw_,870)]]);q=cv2.warpAffine(blur(m,14),np.float32([[1,0,16],[0,1,6]]),(W,H))*(1-m);B*=1-(1-A(.35,.14,.28))*(q*.55)[...,None];u=np.clip((xx-cx)/hw_,-1,1);ph=np.arcsin(u);z=np.sqrt(1-u*u);fl=np.cos(ph*13);vein=np.clip(1-abs(noise(W,H,46,20+k,5)+.35*np.sin(yy*.011+xx*.05))*9,0,1);w=np.clip(.16+.50*z-.30*u+.13*fl*z-.05*vein,0,1)
    c=lin([(0,'#8a5a78'),(.28,'#c795a4'),(.55,'#f2d3cb'),(.78,'#fff1e6'),(1,'#ffffff')],w);c=c*(1-.10*vein[...,None]*A(.3,.7,.6));over(B,c,m)
    # capital and base
    def slab(a,b,y0,y1,rr=5):return M([[(cx-a,y0+rr),(cx-a+rr,y0),(cx+a-rr,y0),(cx+a,y0+rr),(cx+b,y1-rr),(cx+b-rr,y1),(cx-b+rr,y1),(cx-b,y1-rr)]])
    metal(B,slab(50,46,92,106),7,1.4,cast=(0,5,4,.5));lv=slab(66,46,46,96)
    metal(B,lv,20,1.1,cast=(0,3,3,.4))
    for i in range(-3,4):
        a=i*15.5;m=M([[(cx+a*1.22+math.cos(t_)*9.5*(1-.25*math.sin(t_)),72+math.sin(t_)*21) for t_ in np.linspace(0,2*math.pi,30)]])*np.clip(lv+.2,0,1);metal(B,m,7,1.5,cast=(0,2,2,.45));over(B,A(.45,.22,.06),M([[(cx+a*1.22,56),(cx+a*1.2,90)]],1.4)*.6)
    for s in(-1,1):
        t_=np.linspace(0,10.5,90);p=[(cx+s*(58+(14-1.15*q_)*math.cos(q_)*.95),46+(14-1.15*q_)*math.sin(q_)) for q_ in t_];metal(B,M([p],5.2),2.6,1.6,cast=(0,2,2,.4))
    metal(B,slab(74,70,16,38),9,1.4,cast=(0,5,5,.5));metal(B,slab(54,58,852,872),9,1.4);metal(B,slab(60,66,870,892),10,1.4);metal(B,slab(70,72,892,926),10,1.2,cast=(0,6,6,.5))
# ================= velvet swags along the top, with fringe
VEL=[(0,'#4a0c2c'),(.25,'#7e1a45'),(.5,'#b43566'),(.72,'#dc6488'),(.9,'#f7a0b4'),(1,'#ffd9de')]
for k in range(-1,5):
    x0,x1=305+504*k,305+504*(k+1);u=np.clip((xx-x0)/(x1-x0),0,1);SN=np.maximum(0,np.sin(u*math.pi));dep=30+132*SN**.85;ins=(xx>=x0)*(xx<=x1);m=np.clip(dep-yy+.5,0,1)*ins;sag=yy/np.maximum(dep,1);f_=.5+.5*np.cos(sag**1.25*23+1.5*np.sin(u*math.pi*2+k)+1.1*n2+.7*n1);h=(f_**.9*11*(.35+sag))*SN**.4;q=cv2.warpAffine(blur(m,12),np.float32([[1,0,0],[0,1,14]]),(W,H))*(1-m);B*=1-(1-A(.30,.10,.22))*(q*.60)[...,None]
    d,s,n=light(h.astype(np.float32),1.1);w=.46+.62*(d-LK[2]*.86)-.10*(1-f_)*sag-.10*(1-SN);c=lin(VEL,w);c=np.clip(c+(1-c)*(s**10*.22)[...,None],0,1);over(B,c,m)
    fr=np.clip(dep+20-yy+.5,0,1)*np.clip(yy-dep+4,0,1)*ins;w=.45+.40*np.cos(xx*.9)+.2*np.cos(xx*.31);over(B,lin(GOLD,np.clip(w-.25*(yy-dep)/22,0,1)),fr*(.72+.28*(np.cos(xx*.9)>-.6)));e=np.clip(3.4-abs(yy-dep),0,1)*ins;over(B,lin(GOLD,np.clip(.72+.25*np.cos(xx*.35)-.12*(yy-dep),0,1)),e)
for k in range(-1,5):   # tassels on the columns
    cx=305+504*k
    if -40<cx<W+40:
        m=M([[(cx-12,30),(cx+12,30),(cx+20,120),(cx+12,128),(cx-12,128),(cx-20,120)]]);h=(np.cos((xx-cx)*.9)*1.6+np.sqrt(np.clip(1-((xx-cx)/20)**2,0,1))*16).astype(np.float32);d,s,n=light(h,1.1);q=cv2.warpAffine(blur(m,5),np.float32([[1,0,4],[0,1,6]]),(W,H))*(1-m);B*=1-.5*(q)[...,None]*A(.6,.85,.75);over(B,lin(GOLD,.44+.9*(d-LK[2]*.86)),m);im,ps=pearl(17,2,(1.,.82,.45));metal(B,M([[(cx+15*math.cos(a),26+15*math.sin(a)) for a in np.linspace(0,6.3,40)]]),14,1.4,cast=(0,4,4,.5))
np.save('/tmp/art/wall.npy',B.astype(np.float16));save('/tmp/art/wall.png',B);print('wall done')
