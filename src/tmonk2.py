# toddler test on the new scenes: random taps and swipes only; nothing may stall or throw. usage: tmonk2.py L|P seed
from th import *
import random
which=sys.argv[1];random.seed(int(sys.argv[2]));sizes=dict(L=(1133,744),P=(744,1133),S=(844,390),T=(390,844))
with sync_playwright() as p:
    w,h=sizes[which];t=T(p,w,h);t.ev("SPD=3");m=t.g.mouse
    def rnd_tap(y0=.18,y1=.97,x0=.05,x1=.95):
        x,y=random.uniform(w*x0,w*x1),random.uniform(h*y0,h*y1);m.move(x,y);m.down()
        if random.random()<.4:m.move(random.uniform(w*x0,w*x1),random.uniform(h*y0,h*y1),steps=4)
        elif random.random()<.2:time.sleep(.15)
        m.up()
    def run(name,setup,until,lim):
        t.ev(setup);t0=time.time();T0=t.ev("T")
        while time.time()-t0<lim:
            rnd_tap()
            if t.ev(until):print(which,name,'ok',round(t.ev("T")-T0),'game s');return
            if t.e:break
        print(which,name,'STALL' if not t.e else 'ERROR',t.ev("JSON.stringify([scene,D.st,D.i,D.p,D.k,D.r,D.n,D.pg])"),t.e[:1]);t.shot('monk_'+name)
    run('tale',"(()=>{done=0;PX=okPx({});enter('tale',0);return 0})()","scene==='dress'",30)
    run('dress',"0","scene==='walk'",40)
    run('clinic',"(()=>{done=5;PX=okPx({t:2,run:{0:{w:0,f:[1,1,1,1,1],c:[0,0,0,0,0]}}});enter('clinic',{});return 0})()","scene!=='clinic'",150)
    run('ball',"(()=>{done=5;PX=okPx({t:2,h:[0,1,2,3,4],run:{0:{w:0,f:[1,1,1,1,1],c:[1,1,1,1,1]}}});enter('gala',{isl:0});return 0})()","scene==='gem'",60)
    run('gem',"0","scene==='home'",30)
    # screens without an end: only look for errors
    for sc in("enter('card')","enter('garden')","enter('closet')","enter('castle')","enter('home')","enter('clinic',{})","enter('gala',{isl:0,free:1})","enter('park')","enter('map')"):
        t.ev("(()=>{done=37;PX=okPx({t:2,h:[0,1,2,3,4],g:[0,1],own:{0:[0,4]},rd:{0:2}});"+sc+";return 0})()");t0=time.time();seen=set()
        while time.time()-t0<9:rnd_tap(.02,.99,.01,.99);seen.add(t.ev("scene"))
        print(which,sc,'visited',sorted(seen),'errors',t.e[:1])
    t.b.close()
