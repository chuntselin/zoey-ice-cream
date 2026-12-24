# plays a little in every archived build and stores the save it writes -> tests/saves/<version>.json
import json,os,time,subprocess,sys
from playwright.sync_api import sync_playwright
os.makedirs('tests/saves',exist_ok=True);srv=subprocess.Popen(['python3','-m','http.server','8199','-d','/tmp/old'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
D=dict(v25=8,v45=17,v55=23,v65=37,v75=44,v85=58,v100=71,v101=71,v102=83,v103=37,v104=37)
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    for v,n in D.items():
        c=b.new_context(viewport=dict(width=760,height=500));g=c.new_page();e=[];g.on("pageerror",lambda x:e.append(str(x)[:120]));g.goto(f'http://localhost:8199/{v}/game/index.html');g.wait_for_function("window.__g",timeout=40000);time.sleep(1.2)
        g.evaluate("n=>{const G=window.__g;G.done=n-2;try{G.spd(5)}catch(e){};G.enter('make',n-2)}",n);t=time.time();dn=lambda:g.evaluate("window.__g.s.done")
        while time.time()-t<45 and dn()<n:g.keyboard.press('Space');time.sleep(.12)
        t=time.time()
        while time.time()-t<20 and not (g.evaluate("window.__g.s.scene")=='make' and (g.evaluate("window.__g.s.i") or 0)>=2):g.keyboard.press('Space');time.sleep(.12)
        s=g.evaluate("localStorage.getItem('zoey.save')");print(v,'done',dn(),g.evaluate("window.__g.s.scene"),(s or 'none')[:150],e[:1],flush=True)
        if s:json.dump(json.loads(s),open(f'tests/saves/{v}.json','w'),ensure_ascii=False,indent=1)
        c.close()
    b.close()
srv.kill()
