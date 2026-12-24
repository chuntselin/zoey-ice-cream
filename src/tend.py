import time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={"width":1133,"height":744});e=[];g.on("pageerror",lambda x:e.append(str(x)))
    g.goto("http://localhost:8123/index.html");g.wait_for_function("window.__vall",timeout=60000);G=lambda q:g.evaluate("window.__g."+q)
    fps=lambda:g.evaluate("()=>new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t>2500?r(Math.round(n/2.5)):requestAnimationFrame(f)};f()})")
    ms=lambda s:g.evaluate("(()=>{const t=performance.now();for(let i=0;i<40;i++)"+s+";return +((performance.now()-t)/40).toFixed(2)})()")
    G("done=99");G("enter('map')");time.sleep(1);print('map fps',fps());g.screenshot(path="shots/e0.png")
    G("enter('make',99)");time.sleep(1);print('party100 fps',fps());G("spd(3)")
    seen=[];last=None;t=time.time();shot=0
    while time.time()-t<150:
        s=G("s.scene")
        if s!=last:
            seen.append(s);last=s;time.sleep(.9);g.screenshot(path=f"shots/e{len(seen)}.png")
        if len(seen)>=5 and s in('map','home'):break
        g.keyboard.press("Space");time.sleep(.2)
    print(seen,'done',G("s.done"),e[:3]);time.sleep(2.5);g.screenshot(path="shots/e9.png");g.mouse.click(566,380);time.sleep(4);print('then',G("s.scene"))
