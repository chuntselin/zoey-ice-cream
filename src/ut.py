# UT: static data checks + automated play-through. usage: ut.py from to [scenes]
import time,sys,json,threading
from playwright.sync_api import sync_playwright
a,z=int(sys.argv[1]),int(sys.argv[2]);ori=sys.argv[3];sc=len(sys.argv)>4
import os
sm=os.environ.get("SMALL");w,h=((760,500) if sm else (1133,744)) if ori=='L' else ((500,760) if sm else (744,1133))
STATIC="""()=>{const G=window.__g,E=[],B=new Set(['pour','freeze','pull','shave','slide','swirl','batter','flip','scoop','press','sauce','top','dip','shake','feed','churn','wafer','roll','slice','squeeze','scrape','hot','cream','rollc','stack','spread','stamp','peel','blend','petal','crack','carve','pump','toss']);
 const seen={};G.LEVELS.forEach((l,i)=>{const t='L'+i+' '+l.a+': ';if(!G.AN[l.a])E.push(t+'no animal');if(seen[l.a])E.push(t+'duplicate animal');seen[l.a]=1;if(!G.PAL[l.bg]||!G.DECO[l.bg])E.push(t+'no scenery '+l.bg);if(!G.PATH[l.type])E.push(t+'no shape '+l.type);if(!VOICE[l.a])E.push(t+'no English '+l.a);
  if(l.song&&!G.SONG[l.song])E.push(t+'no song');if(l.steps[l.steps.length-1][0]!=='feed')E.push(t+'no feed');if(l.steps.length<4||l.steps.length>6)E.push(t+'steps '+l.steps.length);
  for(const x of[l.want,l.yum,l.name+'！叮叮，搖鈴鐺！'])if(!VZH[x])E.push(t+'no zh '+x);
  for(const[k,o]of l.steps){if(!B.has(k)&&!G.MACH[k]&&!G.TOOLK[k])E.push(t+'unknown step '+k);if(G.MACH[k]){if(!VZH[G.MACH[k].say])E.push(t+'no zh step '+k);if(!VOICE[G.MACH[k].en||k])E.push(t+'no en step '+k)}for(const f of o||[]){if(!G.FL[f]&&!G.TOP[f])E.push(t+'unknown flavour '+f);if(!VOICE[f]&&!['stickw','heartw'].includes(f))E.push(t+'no English flavour '+f)}}
  if(!['lem','snow'].includes(l.type)&&!l.steps.some(s=>(s[1]||[]).includes(l.fav))&&l.type!=='lem')E.push(t+'favourite not offered');try{G.goal(i)}catch(e){E.push(t+'goal '+e.message)}});return E}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);e=[];fail=[]
    g=b.new_page(viewport={"width":w,"height":h});g.on("pageerror",lambda x:e.append(str(x)+' '+str(x.stack)[:260]));g.goto("http://localhost:8123/index.html");g.wait_for_function("window.__vall",timeout=60000);time.sleep(1.2)
    st=g.evaluate(STATIC)
    if ori=='L':print('static',len(st),'problems',st[:12])
    fail+=st;G=lambda q:g.evaluate("window.__g."+q);g.mouse.click(4,h-3);G("spd(%s)"%os.environ.get("SPD","3"))
    for lv in range(a,z):
        G(f"done={lv}");g.evaluate("([lv,w])=>{const G=window.__g,b=Math.floor(lv/5);G.px={v:2,t:2,own:{},run:{[b]:{w,f:[0,1,2,3,4].map(i=>i<lv%5?1:0),c:[0,0,0,0,0]}},lr:b}}",[lv,lv%3]);G(f"enter('walk',{lv})");t=time.time();seen=[];last=None;ts=t;ok=False
        while time.time()-t<70 and not e:
            s=G("s");k=(s['scene'],s['step'],s['st'] if s['scene']=='walk' else 0,s['i'])
            if k!=last:
                last=k;ts=time.time()
                if s['scene']=='make' and s['step']:
                    seen.append(s['step']);time.sleep(.42);g.screenshot(path=f"shots/{ori}{lv}_{s['i']}.png")
                if s['scene']=='walk' and s['st']=='go':g.screenshot(path=f"shots/{ori}{lv}_w.png")
            if s['scene']=='clear':ok=True;time.sleep(.9);g.screenshot(path=f"shots/{ori}{lv}_c.png");break
            if time.time()-ts>16:break
            if s['step']=='feed' and s['look'].get(G(f"LEVELS[{lv}].a")):g.screenshot(path=f"shots/{ori}{lv}_r.png")
            g.keyboard.press("Space");time.sleep(.16)
        want=[x[0] for x in G("LEVELS")[lv]['steps']] if False else g.evaluate(f"window.__g.LEVELS[{lv}].steps.map(s=>s[0])")
        if not ok or seen!=want:fail.append(f'{ori} level {lv} ok={ok} seen={seen} want={want} at={last}')
        if e:break
    if sc and not e:
        G("done=15")
        for n in('park','ball','bub','corn','free','party','bridge','home'):
            G(f"enter('{n}')");time.sleep(.8)
            if n in('home','park'):g.screenshot(path=f"shots/{ori}_{n}.png");continue
            for i in range(26 if n=='corn' else 12):
                g.mouse.move(w*(.2+.05*(i%12)),h*.45);g.mouse.down();g.mouse.move(w*(.25+.05*(i%12)),h*.4,steps=5) if n in('bub','corn') else time.sleep(.12);g.mouse.up();time.sleep(.13)
                if n=='corn' and i%5==4:g.screenshot(path=f"shots/{ori}_{n}{i//5}.png")
                if G("s.scene")!=n:break
            g.screenshot(path=f"shots/{ori}_{n}.png")
    m=g.evaluate("[...new Set(window.__miss||[])]")
    if m:fail.append('missing zh '+str(m))
    if e:fail.append('errors '+str(e[:2]))
    print(ori,f'levels {a}-{z-1}','PASS' if not fail else 'FAIL',*fail,sep='\n  ' if fail else ' ',flush=True)
