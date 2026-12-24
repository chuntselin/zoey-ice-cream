# full-screen button: shows on the home page only, enters on touch and on mouse, gone in full screen, back after leaving; other corners unaffected
from th import *
with sync_playwright() as p:
    mk();b=p.chromium.launch()
    for touch in(True,False):
        c=b.new_context(viewport=dict(width=1024,height=768),has_touch=touch);g=c.new_page();e=[];g.on("pageerror",lambda x:e.append(str(x)));g.goto(BASE);g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=60000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q);time.sleep(.6)
        q=ev("btns()");print('touch' if touch else 'mouse','home buttons',q);g.screenshot(path=f"shots/full{int(touch)}.png")
        x,y=[b for b in q if b[0]=='full'][0][1:3];(g.touchscreen.tap if touch else g.mouse.click)(x,y);time.sleep(1.4);print('  in full screen',ev("!!fsEl()"),'scene',ev("scene"),'buttons',ev("btns()"))
        ev("enter('walk',3)");time.sleep(.3);print('  walk buttons in full screen',ev("btns()"));g.evaluate("document.exitFullscreen()");time.sleep(1.4);ev("enter('home')");time.sleep(1.2);print('  after leaving',ev("!!fsEl()"),ev("btns()"),e[:1]);c.close()
    b.close()
