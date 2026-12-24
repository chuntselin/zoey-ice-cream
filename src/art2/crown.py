import sys;sys.path.insert(0,'/tmp/art/lib')
from cloth import *
def bez(p,n=30):
    p=[np.array(q,float) for q in p];t=np.linspace(0,1,n)[:,None];q=(1-t)**2*p[0]+2*t*(1-t)*p[1]+t*t*p[2] if len(p)==3 else (1-t)**3*p[0]+3*t*(1-t)**2*p[1]+3*t*t*(1-t)*p[2]+t**3*p[3];return [tuple(v) for v in q]
def path(*s):
    o=[]
    for q in s:o+=bez(q) if len(q)>2 else [tuple(v) for v in q]
    return [o]
def crown(SC=6):
    S=Sheet(-100,-110,100,40,SC);X,Y=S.X,S.Y;yb=lambda x:15-15*(x/74)**2
    T=[(-78,-34),(-46,-54),(0,-78),(46,-54),(78,-34)];V=[(-62,-10),(-24,-15),(24,-15),(62,-10)]
    seg=[[(-72,2),(-80,-14),T[0]],[T[0],(-70,-16),V[0]],[V[0],(-52,-18),T[1]],[T[1],(-36,-22),V[1]],[V[1],(-10,-26),T[2]],[T[2],(10,-26),V[2]],[V[2],(36,-22),T[3]],[T[3],(52,-18),V[3]],[V[3],(70,-16),T[4]],[T[4],(80,-14),(72,2)],[(72,2),(40,18),(0,18)],[(0,18),(-40,18),(-72,2)]]
    m=S.m(path(*seg));hole=np.zeros_like(m)
    def drop(cx,cy,w,h_,a=0):
        p=path([(0,-h_),(w,-h_*.1),(0,h_)],[(0,h_),(-w,-h_*.1),(0,-h_)]);c_,s_=math.cos(a),math.sin(a);return S.m([[(cx+x*c_-y*s_,cy+x*s_+y*c_) for x,y in p[0]]])
    for cx,cy,w,h_,a in((-14,-24,11,12,.30),(14,-24,11,12,-.30),(-47,-24,11,13,-.12),(47,-24,11,13,.12),(-73,-18,7,8,-.3),(73,-18,7,8,.3)):hole=np.maximum(hole,drop(cx,cy,w,h_,a))
    m2=np.clip(m-hole,0,1);h,_=puff(m2,5.2*SC);S.satin(m2,h/SC,GOLD,1.5,sp=1.,gl=14,out='#4a220a',outw=.9,outa=.85,base=.46,amp=.95,tex=.03)
    # filigree inside the openings
    for s in(-1,1):
        for cx,cy,r_ in((14,-24,4.4),(47,-23,4.6)):
            t=np.linspace(0,5.6,60);p=[(s*(cx+r_*(1-.12*q)*math.cos(q*1.25+1)*.8),cy+r_*(1-.12*q)*math.sin(q*1.25+1)) for q in t];q=S.m([p],1.7) if False else mask([p],S.W,S.H,SC,-S.x0*SC,-S.y0*SC,(),1.7)
            h,_=puff(q,1.*SC);S.satin(q,h/SC,GOLD,1.6,sp=1.,out='#4a220a',outw=.4,outa=.6,base=.55)
    bn=path([(-74,-7),(-40,8),(0,8)],[(0,8),(40,8),(74,-7)],[(74,-7),(75,0),(73,6)],[(73,6),(40,22),(0,22)],[(0,22),(-40,22),(-73,6)],[(-73,6),(-75,0),(-74,-7)]);q=S.m(bn);S.cast(q,0,2,2,.45);h,_=puff(q,4*SC);S.satin(q,h/SC,GOLD,1.6,sp=1.,gl=14,out='#4a220a',outw=.8,outa=.85,base=.50,amp=.95)
    for i,x in enumerate(np.linspace(-66,66,15)):
        y=15-15*(x/74)**2*.98
        if i%2==0:S.put(pearl(4.1,10),x,y,1.,0,(.4,1.2,1.,.45))
        else:S.put(gem(3.9,((.30,.80,.66),(.86,1.,.95),(.05,.36,.31)) if i%4==1 else ((.93,.30,.52),(1.,.80,.88),(.50,.04,.20)),10),x,y,1.,0,(.4,1.2,1.,.45))
    for (x,y),r_ in zip(T,(5.4,6.4,8.4,6.4,5.4)):S.put(pearl(r_,8),x,y-1,1.,0,(.6,1.6,1.5,.5))
    S.put(blossom(20,8,21,leaf=True),0,-17,.92,.15,(.8,2.,1.8,.5));S.put(gem(4.6,((.90,.10,.28),(1.,.62,.72),(.42,.02,.12)),12),0,-17,1.,0,(.3,.8,.8,.4))
    for x in(-46,46):S.put(gem(4.6,((.90,.10,.28),(1.,.62,.72),(.42,.02,.12)),12,sy=1.35),x,-36,1.,0,(.3,.9,.9,.45))
    for x,y,k in((-2,-81,1.),(-47,-56,.7),(30,6,.6),(70,-36,.5)):S.put(star_glint(13,6),x,y,k,.2,None)
    return S
def wand(SC=5):
    S=Sheet(-90,-80,90,215,SC);X,Y=S.X,S.Y
    st=path([(-5.2,0),(-5.2,196)],[(-5.2,196),(0,204),(5.2,196)],[(5.2,196),(5.2,0)]);m=S.m(st);x=np.clip(X/5.2,-1,1);h=np.sqrt(np.clip(1-x*x,0,1))*5.2;tw=np.clip(np.sin((Y+X*1.5)*.30)*4+.5,0,1);S.satin(m,h,IVORY,1.,sp=.9,gl=26,out='#7a2450',outw=.7,outa=.8,base=.58);S2=S.b.copy();S.satin(m*tw,h,PINK,1.,sp=.9,gl=26,out='#7a2450',outw=.4,outa=.3)
    for y in(6,196):S.put(gem(7,((.95,.70,.22),(1.,.96,.70),(.5,.26,.05)),10,sy=.62),0,y,1.,0,(.4,1.,1.,.4))
    def rib(pp,rad,kx=0,ky=-14,n=13,am=2.8):
        m=S.m(pp);S.cast(m,.8,3,3,.42);h,_=puff(m,rad*SC);an=np.arctan2(Y-ky,abs(X-kx)+1e-3);d=np.hypot(X-kx,Y-ky);S.satin(m,h/SC*.9+am*np.cos(an*n)*np.clip(1.15-d/66,0,1)+am*.5*np.cos(an*n*1.9+1),PINK,1.05,sp=.8,gl=18,ao=.10*(np.cos(an*n)<-.5)*np.clip(1.1-d/60,0,1),out='#7a2450',outw=1.,outa=.8)
    ky=-14
    for s in(-1,1):rib(path([(s*3,ky+4),(s*22,ky+30),(s*16,ky+62),(s*42,ky+88)],[(s*42,ky+88),(s*34,ky+88),(s*28,ky+82)],[(s*28,ky+82),(s*24,ky+92),(s*16,ky+98)],[(s*16,ky+98),(s*-2,ky+66),(s*6,ky+36),(s*-4,ky+8)]),8,n=15,am=1.6)
    for s in(-1,1):
        rib(path([(s*3,ky-5),(s*20,ky-46),(s*64,ky-48),(s*70,ky-16)],[(s*70,ky-16),(s*76,ky+16),(s*58,ky+38),(s*38,ky+28)],[(s*38,ky+28),(s*18,ky+21),(s*3,ky+7)]),13);q=S.m(path([(s*32,ky-15),(s*48,ky-24),(s*60,ky-15)],[(s*60,ky-15),(s*63,ky+4),(s*48,ky+13)],[(s*48,ky+13),(s*38,ky+4),(s*32,ky-15)]));S.over(np.broadcast_to(A(.44,.10,.28),q.shape+(3,)),blur(q,2.6*SC)*.55)
    q=S.m(path([(-14,ky-14),(0,ky-20),(14,ky-14)],[(14,ky-14),(18,ky),(14,ky+15)],[(14,ky+15),(0,ky+20),(-14,ky+15)],[(-14,ky+15),(-18,ky),(-14,ky-14)]));S.cast(q,0,2.5,2.5,.5);h,_=puff(q,13*SC);S.satin(q,h/SC+1.5*np.cos((Y-ky)*.6),PINK,1.05,sp=.7,out='#7a2450',outw=1.,outa=.8);S.put(gem(9.5,((1.,.80,.30),(1.,.98,.80),(.62,.34,.06)),10),0,ky,1.,0,(.5,1.4,1.3,.45))
    for x,y,k in((-52,-46,1.),(60,-30,.7),(10,-2,.6),(-22,40,.5)):S.put(star_glint(14,6),x,y,k,.2,None)
    return S
if __name__=='__main__':
    c=crown();w=wand();np.save('/tmp/art/crown.npy',c.b.astype(np.float16));np.save('/tmp/art/wand.npy',w.b.astype(np.float16))
    h=max(c.H,w.H);G=np.zeros((h,c.W+w.W,4),np.float32);G[:c.H,:c.W]=c.b;G[:w.H,c.W:]=w.b;save('/tmp/art/cw.png',np.dstack([np.clip(G[...,:3]/np.maximum(G[...,3:],1e-3),0,1),G[...,3:]]),A(.50,.42,.56))
