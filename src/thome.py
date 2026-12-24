import time
from playwright.sync_api import sync_playwright
S=[("map","0"),("walk","2"),("make","2"),("clear","{lv:2}"),("free","0"),("park","0"),("ball","undefined"),("bub","undefined"),("corn","undefined"),("bub","2"),("corn","4"),("party","{isl:1}"),("gala","{isl:0}"),("gem","1"),("bridge","0"),("tale","0"),("dress","0"),("closet","0"),("card","0")]
with sync_playwright() as p:
    b=p.chromium.launch();e=[];files=[]
    for n,w,h in(("L",1133,744),("P",744,1133)):
        g=b.new_page(viewport={"width":w,"height":h});g.on("pageerror",lambda x:e.append(str(x)+str(x.stack)[:200]));g.goto("http://localhost:8123/index.html");time.sleep(2);G=lambda q:g.evaluate("window.__g."+q);bad=[]
        r=max(25,min(w,h)*.043);k=min(1.3,h/760)
        for i,(s,a) in enumerate(S):
            G(f"enter('{s}',{a})");time.sleep(.7)
            if n=='L':g.screenshot(path=f"shots/h{i}.png");files.append(f"shots/h{i}.png")
            y=r*1.35+(k*(20 if n=='P' else 24)*1.3+6 if s in('make','free') else 4);g.mouse.click(r*1.5,y);time.sleep(1.4)
            if G("s.scene")!='home':bad.append((s,a,G("s.scene")))
        print(n,'home button failed in:',bad)
    print(e[:2]);open('files.txt','w').write(' '.join(files))
