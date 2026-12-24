import time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);c=b.new_context(viewport={"width":1133,"height":744});g=c.new_page();e=[];g.on("pageerror",lambda x:e.append(str(x)))
    d=c.new_cdp_session(g);d.send("Network.enable");d.send("Network.emulateNetworkConditions",{"offline":False,"latency":80,"downloadThroughput":5e6/8,"uploadThroughput":1e6/8})
    t=time.time();g.goto("http://localhost:8123/index.html",wait_until="commit");g.wait_for_function("window.__g&&__g.s.scene==='home'",timeout=90000);print('playable after %.1fs on 5 Mbps'%(time.time()-t))
    g.mouse.click(300,300);n0=g.evaluate("(()=>{window.__pl=[];const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){if(this.buffer&&this.buffer.duration>.35&&this.buffer.sampleRate)__pl.push(+this.buffer.duration.toFixed(2));return o.apply(this,a)}})()")
    g.evaluate("__g.done=40;__g.enter('map')");time.sleep(1);g.evaluate("__g.enter('make',37)")
    for i in range(12):
        time.sleep(1.5);print('%.0fs'%(time.time()-t),g.evaluate("[Object.keys(VOICE).length,Object.keys(VZH).length,!!VOICE.stork,window.__vall||0]"),end=' ')
        if g.evaluate("!!VOICE.stork&&!!VOICE.berry"):break
    print();g.evaluate("__g.enter('make',37)");time.sleep(4);print('speech played (s):',g.evaluate("__pl.filter(x=>x>.5)")[-4:]);g.wait_for_function("window.__vall",timeout=90000);print('all speech in after %.0fs'%(time.time()-t),e[:2])
