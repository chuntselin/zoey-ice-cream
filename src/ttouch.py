# hands of a two-year-old: a palm on the glass while dragging, a resting palm while tapping, a finger that slides off a button, small targets, island strip, closet arrows; and a drawing error must not freeze the game. usage: ttouch.py
from th import *
import json
bad=[]
def ok(n,v,x=''):print(' ','ok ' if v else 'NO ',n,x if not v else '');v or bad.append(n)
with sync_playwright() as p:
    for nm,w,h in(('L',1133,744),('P',744,1133)):
        print(nm);b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);c=b.new_context(viewport=dict(width=w,height=h),has_touch=True);g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)[:200]));mk();g.goto(BASE);g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=60000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q);cd=c.new_cdp_session(g)
        P={}
        def send(k):cd.send('Input.dispatchTouchEvent',dict(type=k,touchPoints=[dict(x=x,y=y,id=i) for i,(x,y) in P.items()]))
        def dn(i,x,y):P[i]=(x,y);send('touchStart')
        def mv(i,x,y,n=8,t=.02):
            a,q=P[i]
            for k in range(1,n+1):P[i]=(a+(x-a)*k/n,q+(y-q)*k/n);send('touchMove');time.sleep(t)
        def upp(i):
            x,y=P.pop(i);cd.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[dict(x=x,y=y,id=i)]))
        ev("(()=>{done=40;PX=okPx({v:2,t:2,own:{0:[0,1,2,3,4,5],1:[0]},rd:{0:2,1:1},h:LEVELS.map((l,i)=>i).slice(0,40),o:{...setsOf(0)[0]}});enter('ball');window.__L=[];const d0=down,u0=up;down=(...a)=>{__L.push(['down',a[2]]);d0(...a)};up=()=>{__L.push(['up',ptr.id]);u0()};return 0})()");time.sleep(.6)
        # one finger drags, then the palm lands in a corner: the drag goes on
        dn(1,w*.3,h*.5);mv(1,w*.45,h*.45);n0=len(ev("__L"));dn(2,w-12,h-12);mv(1,w*.7,h*.5);s=ev("[ptr.down,ptr.x,ptr.mv]");n1=len(ev("__L"));ok('palm does not interrupt a drag',n0==n1 and s[0] and abs(s[1]-w*.7)<3,(n0,n1,s))
        upp(1);time.sleep(.1);ok('drag ends when the finger lifts',not ev("ptr.down"))
        # the palm stays: other fingers can still tap
        for k in range(3):n0=len(ev("__L"));dn(1,w*(.3+k*.1),h*.4);time.sleep(.05);upp(1);time.sleep(.05);L=ev("__L")[n0:];ok(f'tap {k+1} beside a resting palm',[q[0] for q in L]==['down','up'],L)
        # palm first, finger drags, stops, second touch, finger goes on
        dn(1,w*.3,h*.5);mv(1,w*.4,h*.5);time.sleep(.6);dn(3,w*.8,h*.8);time.sleep(.1);upp(3);mv(1,w*.6,h*.5);ok('the finger takes over again',ev("ptr.down&&Math.abs(ptr.x-%f)<3"%(w*.6)),ev("[ptr.down,ptr.x]"));upp(1);upp(2);time.sleep(.1);ok('nothing stays pressed',not ev("ptr.down") and ev("PT.size")==0)
        # home button: slightly beside it, and sliding off while pressing
        ev("enter('garden',{b:2})");time.sleep(.5);x,y,r=ev("btns()[0].slice(1)");dn(1,x+r*1.3,y+r*.3);time.sleep(.06);upp(1);time.sleep(1.4);ok('home from the edge of the button',ev("scene")=='home',ev("scene"))
        ev("enter('garden',{b:2})");time.sleep(.5);dn(1,x,y);mv(1,x+r*1.6,y+r*.6,4);upp(1);time.sleep(1.4);ok('home when the finger slides off',ev("scene")=='home',ev("scene"))
        # garden: arrow, strip tap, strip swipe
        ev("enter('garden',{b:2})");time.sleep(.6);x,y,r=ev("SCN.garden.arrow(1)");dn(1,x-r*1.1,y+r*.6);time.sleep(.05);upp(1);time.sleep(.2);ok('garden arrow',ev("D.b")==3,ev("D.b"))
        time.sleep(.6);q=ev("W/stN()");X=ev("(5-ST.x+.5)*W/stN()");
        if X>w-20:X=ev("(4-ST.x+.5)*W/stN()");want=4
        else:want=5
        dn(1,X,h-40);time.sleep(.05);upp(1);time.sleep(.2);ok('strip tap goes to that island',ev("D.b")==want,(ev("D.b"),want));time.sleep(.6)
        x0=ev("ST.x");dn(1,w*.8,h-40);mv(1,w*.2,h-40);upp(1);time.sleep(.5);ok('strip swipe scrolls, island stays',ev("ST.x")>x0+1.5 and ev("D.b")==want,(x0,ev("ST.x"),ev("D.b")))
        for k in range(8):dn(1,w*.85,h-40);mv(1,w*.1,h-40,4,.01);upp(1)
        time.sleep(.5);X=ev("(19-ST.x+.5)*W/stN()");ok('strip reaches the last island',0<X<w,X);dn(1,X,h-40);time.sleep(.05);upp(1);time.sleep(.3);ok('and opens it',ev("D.b")==19,ev("D.b"))
        # closet: every page with the arrows, there and back; choosing works on the second Taiwan page
        ev("(()=>{PX.o={...setsOf(0)[0]};enter('closet');return 0})()");time.sleep(.6);pg=[ev("[D.b,D.h]")]
        for k in range(22):
            x,y,r=ev("SCN.closet.arrow(1)");dn(1,x,y);time.sleep(.03);upp(1);time.sleep(.03);pg.append(ev("[D.b,D.h]"))
        ok('closet pages forward',pg[0]==[0,0] and pg[1]==[0,1] and pg[2]==[1,0] and pg[20]==[19,0] and pg[22]==[19,0],pg[:4])
        for k in range(22):x,y,r=ev("SCN.closet.arrow(0)");dn(1,x,y);time.sleep(.03);upp(1);time.sleep(.03)
        ok('and back',ev("[D.b,D.h]")==[0,0],ev("[D.b,D.h]"));x,y,r=ev("SCN.closet.arrow(1)");dn(1,x,y);upp(1);time.sleep(.1);x,y=ev("SCN.closet.geo().A.find(a=>a[0]==='d'&&a[1]===setsOf(0)[4].d).slice(2,4)");dn(1,x,y);upp(1);time.sleep(.1);ok('fifth Taiwan dress can be chosen',ev("PX.o.d===setsOf(0)[4].d"),ev("PX.o.d"))
        ev("enter('closet')");time.sleep(.3);ok('closet opens on the page of the dress she wears',ev("[D.b,D.h]")==[0,1],ev("[D.b,D.h]"))
        ev("(()=>{PX.o=null;enter('closet');return 0})()");time.sleep(.3);ok('closet opens in day clothes',ev('scene')=='closet' and ev('D.h')==0);ev("(()=>{PX.o={...setsOf(0)[4]};return 0})()")
        # map: the stars of this island are never behind the home button, at none of its five stops
        ev("(()=>{done=39;PX=okPx({v:2,t:2,own:{7:[0]},rd:{7:1},run:{7:{w:1,f:[1,1,1,1,0],c:[1,0,0,0,0]}},lr:7,h:LEVELS.map((l,i)=>i).slice(0,39)});enter('map');return 0})()");Q=[]
        for k in range(5):ev(f"(()=>{{roundSign.x0=9999;D.st2=undefined;D.v=0;D.sc=NODE({35+k})[0];return 0}})()");time.sleep(.15);Q.append(ev("(()=>{const h=btns()[0];return [roundSign.x0-h[1]-h[3],roundSign.y0,h[2]+h[3]]})()"))
        ok('stars beside the home button, not behind it',all(a>=0 or y>=b or y<-60 for a,y,b in Q),Q)
        # sizes in millimetres on an iPad mini
        mm=lambda v:round(v/6.417,1);S={'home button touch':2*1.45*ev("btnR()"),'strip cell':ev("W/stN()"),'closet arrow touch':2*1.4*ev("SCN.closet.arrow(1)[2]"),'garden arrow touch':2*1.4*ev("SCN.garden.arrow(1)[2]")};print('   mm:',{k:mm(v) for k,v in S.items()},'smallest closet cell',ev("Math.min(...SCN.closet.geo().A.map(a=>Math.min(a[4],a[5])))/6.417"));ok('all at least 2 cm',all(mm(v)>=20 for v in S.values()),S);ok('closet cells at least 1.4 cm',ev("Math.min(...SCN.closet.geo().A.map(a=>Math.min(a[4],a[5])))/6.417")>13.9)
        # a scene that fails to draw: back home, progress kept, still running
        ev("(()=>{window.__d=SCN.garden.draw;SCN.garden.draw=()=>{g.save();g.scale(9,9);throw new Error('test')};enter('garden',{b:1});return 0})()");time.sleep(1.2);t0=ev("T");time.sleep(.4);ok('a broken picture leads home, not to a frozen screen',ev("scene")=='home' and ev("T")>t0 and ev("done")==40,(ev("scene"),ev("done")));g.screenshot(path=f'shots/oops_{nm}.png');ev("(()=>{SCN.garden.draw=__d;return 0})()")
        ok('no errors',not e,e[:2]);b.close()
print('PASS' if not bad else ('FAIL',bad));sys.exit(bool(bad))
