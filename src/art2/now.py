import time
from playwright.sync_api import sync_playwright
S="done=62;LOOK={};PX=okPx({v:2,t:2,g:[0,1,2,3,4,5,6,7],own:{0:[0,1,2,3,4],1:[0,1],2:[1],3:[2],4:[0,1],5:[0],6:[2],7:[1]},rd:{0:5,1:2,2:1,3:1,4:2,5:1,6:1,7:1},h:LEVELS.map((l,i)=>i).slice(0,60),o:{...setsOf(0)[4]}})"
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);c=b.new_context(viewport=dict(width=1133,height=744),device_scale_factor=2);g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)[:300]))
    g.goto('http://localhost:8188/t.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=60000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q)
    ev(f"(()=>{{{S};SV.cur=null;tr=null;enter('gala',{{isl:0,free:1}});D.isl=0;D.c=['bear','deer','cat','hare','lion'];D.w=0;D.who=[0,0,0];SCN.gala.hy=()=>-900;D.t=9;D.st='ok';D.s=-30;return 0}})()")
    for i in range(6):time.sleep(1.1 if i else 3.6);g.screenshot(path=f'/tmp/art/before_{i}.png')
    print(e);b.close()
