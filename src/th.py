# test page = game + __ev(code) so tests can draw anything. usage: from th import *
import time,sys
from playwright.sync_api import sync_playwright
def mk():
    s=open('game/index.html').read();k="const hot=window.claude";assert s.count(k)>=1
    open('game/_t.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
BASE='http://localhost:8123/_t.html'      # over http: browser storage on file:// pages is unreliable in this Chromium
def srv():
    import socket,subprocess
    with socket.socket() as k:
        if k.connect_ex(('localhost',8123)):subprocess.Popen([sys.executable,'-m','http.server','8123','-d','game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
srv()
class T:
    def __init__(s,p,w=1133,h=744,wait=True,store=None):
        mk();s.b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]);s.e=[];s.c=s.b.new_context(viewport={"width":w,"height":h});s.g=s.c.new_page();s.w,s.h=w,h
        s.g.on("pageerror",lambda x:s.e.append(str(x)+' '+str(x.stack)[:420]))
        if store:s.c.add_init_script("try{if(!localStorage.getItem('zoey.save'))localStorage.setItem('zoey.save',"+repr(store)+")}catch(e){}")
        s.g.goto(BASE)
        if wait:s.g.wait_for_function("window.__vall",timeout=90000)
        s.g.wait_for_function("window.__ev('!!GI&&!!DI')",timeout=60000)
    def ev(s,q):return s.g.evaluate("q=>window.__ev(q)",q)
    def shot(s,n,t=0):
        if t:time.sleep(t)
        s.g.screenshot(path=f"shots/{n}.png")
    def sp(s,t=.05):s.g.keyboard.press("Space");time.sleep(t)
