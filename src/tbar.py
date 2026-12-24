# the home-screen app on iPadOS 26: a status bar of 32 points lies over the page and the page may be one status bar too short. Nothing of the game may be under the bar, touches must land where the picture is, and WebKit must find a colour for the bar. usage: tbar.py [pictures]
import http.server,threading,functools,os,time,sys,shutil,subprocess
from playwright.sync_api import sync_playwright
R='/tmp/pgbar';shutil.rmtree(R,ignore_errors=True);os.makedirs(R+'/z');subprocess.run([sys.executable,'web.py',R+'/z'],check=True,stdout=subprocess.DEVNULL)
f=R+'/z/index.html';s=open(f).read();k="const hot=window.claude";assert s.count(k)>=1;open(f,'w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
v=http.server.ThreadingHTTPServer(('localhost',8157),functools.partial(H,directory=R));threading.Thread(target=v.serve_forever,daemon=True).start()
bad=[]
def ok(n,c,x=''):print(' ','ok ' if c else 'NO ',n,x if not c else '');c or bad.append(n)
# what WebKit does to colour the status bar (LocalFrameView::fixedContainerEdges): topmost fixed element 4 px below the top centre, at least 90 % wide, more than 10 px high, with a solid background colour
RULE="""(()=>{for(const e of document.elementsFromPoint(innerWidth/2,4).concat([...document.querySelectorAll('.rim')].reverse())){const c=getComputedStyle(e);if(c.position!=='fixed')continue;const b=e.getBoundingClientRect();if(b.width<.9*(innerWidth-8)||b.height<=10||b.height>=1.05*innerHeight)continue;const m=c.backgroundColor.match(/[\\d.]+/g).map(Number);if(m.length>3&&m[3]<.75)continue;return[e.id,m.slice(0,3)]}return null})()"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm,w,h,top in(('L old icon',1133,712,32),('L new icon',1133,712,0),('P old icon',744,1101,32),('P new icon',744,1101,0),('phone old icon',393,793,59)):
        print(nm);c=b.new_context(viewport=dict(width=w,height=h),has_touch=True,device_scale_factor=2);g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)[:200]));cd=c.new_cdp_session(g);cd.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':top}});g.goto('http://localhost:8157/z/');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=60000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q);time.sleep(1.2)
        ok('picture starts below the status bar and fills the rest',ev("[cvY,W,H,SAT]")==[top,w,h-top,0],ev("[cvY,W,H,SAT]"))
        def rgb(q):return[int(float(x)) for x in q[q.index('(')+1:q.index(')')].split(',')[:3]]
        def row(y):return ev("(()=>{const c=document.createElement('canvas');c.width=16;c.height=1;const x=c.getContext('2d');x.drawImage(cv,0,%s,cv.width,2,0,0,16,1);const d=x.getImageData(0,0,16,1).data;return[0,1,2].map(k=>{let v=0;for(let i=0;i<16;i++)v+=d[i*4+k];return v/16})})()"%y)
        near=lambda a,b:max(abs(x-y) for x,y in zip(a,b))<14
        for sc,q in(('home',"enter('home')"),('map',"(()=>{done=40;PX=okPx({v:2,t:2,own:{0:[0]},rd:{0:1},h:[0,1,2],o:{...setsOf(0)[0]}});enter('map');return 0})()"),('make',"enter('make',30)"),('walk',"enter('walk',12)"),('garden',"enter('garden',{b:2})"),('closet',"enter('closet')")):
            ev(q);time.sleep(1.5);r=g.evaluate(RULE);t=row(3);bt=row('cv.height-4');body=rgb(g.evaluate("getComputedStyle(document.documentElement).backgroundColor"))
            ok(f'{sc}: the bar gets a colour that fits',r and (sc=='make' and r[1]==[242,134,124] or near(r[1],t)),(r,t));ok(f'{sc}: the strip below fits',near(body,bt),(body,bt))
            if len(sys.argv)>1:g.screenshot(path=f"shots/bar_{nm.replace(' ','_')}_{sc}.png")
        # a finger on the middle of the home button, and one at its lower edge
        for dy in(0,1.2):
            ev("enter('garden',{b:2})");time.sleep(.5);x,y,r=ev("btns()[0].slice(1)");g.touchscreen.tap(x,y+top+r*dy);time.sleep(1.3);ok(f'home button answers where it is drawn ({dy})',ev('scene')=='home',ev('scene'))
        ok('no errors',not e,e[:2]);c.close()
    b.close()
print('PASS' if not bad else ('FAIL',bad));sys.exit(bool(bad))
