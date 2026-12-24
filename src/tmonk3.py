# toddler test for clinic and ball on several islands: random taps and swipes only. usage: tmonk3.py L|P seed islands...
from th import *
import random
which=sys.argv[1];random.seed(int(sys.argv[2]));sizes=dict(L=(760,500),P=(500,760),S=(844,390),T=(390,844))
with sync_playwright() as p:
    w,h=sizes[which];t=T(p,w,h,wait=False);t.ev("SPD=4");m=t.g.mouse
    def tap(y0=.18,y1=.97):
        x,y=random.uniform(w*.05,w*.95),random.uniform(h*y0,h*y1);m.move(x,y);m.down()
        if random.random()<.4:m.move(random.uniform(w*.05,w*.95),random.uniform(h*y0,h*y1),steps=4)
        elif random.random()<.2:time.sleep(.1)
        m.up()
    def run(name,setup,until,lim):
        t.ev(setup);t0=time.time();T0=t.ev("T");seen=[]
        while time.time()-t0<lim:
            tap();k=t.ev("scene==='clinic'&&D.st==='do'?SCN.clinic.key():''")
            if k and (not seen or seen[-1]!=k):seen.append(k)
            if t.ev(until):print(which,name,'ok',round(t.ev("T")-T0),'game s',' '.join(seen),flush=True);return
            if t.e:break
        print(which,name,'STALL' if not t.e else 'ERROR',t.ev("JSON.stringify([scene,D.st,D.i,D.p,D.k,D.r,D.n,D.pg])"),t.e[:1],' '.join(seen[-4:]),flush=True);t.shot('monk_'+name)
    for b in map(int,sys.argv[3:]):
        run(f'clinic{b}',"(()=>{done=%d;PX=okPx({v:2,t:2,run:{%d:{w:0,f:[1,1,1,1,1],c:[0,0,0,0,0]}}});enter('clinic',{});return 0})()"%(b*5+5,b),"scene!=='clinic'",130)
        run(f'ball{b}',"(()=>{done=%d;PX=okPx({v:2,t:2,run:{%d:{w:0,f:[1,1,1,1,1],c:[1,1,1,1,1]}}});enter('gala',{isl:%d});return 0})()"%(b*5+5,b,b),"scene==='home'",80)
    t.b.close()
