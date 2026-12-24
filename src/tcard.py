# the card end to end: home button, hold, screenshot (complete) and typed code (without animal colours and hearts) on another device, camera link, cookie fallback. usage: tcard.py
from th import *
import json
Q="done=37;LOOK={bear:'berry',cat:'kiwi',ele:'rainbow',goat:'matcha'};PX=okPx({v:2,t:2,fav:{bear:12,ele:150,fox:1},g:[0,1,2,3,4,5,6],own:{0:[0,1,2],1:[0],2:[1],3:[2],4:[0,1],5:[0],6:[2]},rd:{0:3,1:1,2:1,3:1,4:2,5:1,6:1},run:{7:{w:1,f:[1,1,0,0,0],c:[0,0,0,0,0]}},lr:7,h:LEVELS.map((l,i)=>i).slice(0,35),o:{...setsOf(7)[1]}})"
ST="JSON.stringify([done,nWear(PX),PX.g.length,PX.h.length,PX.run,PX.o,Object.entries(LOOK).sort(),Object.entries(PX.fav).sort()])";bad=[]
with sync_playwright() as p:
    mk();b=p.chromium.launch()
    for nm,w,h in(('L',1133,744),('P',744,1133),('T',390,844)):
        def page(**k):
            c=b.new_context(viewport=dict(width=w,height=h),has_touch=True,device_scale_factor=2);g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)[:200]));g.goto(BASE+k.get('u',''));g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=60000);return c,g,e,(lambda q:g.evaluate("q=>window.__ev(q)",q))
        c,g,e,ev=page();ev(f"(()=>{{{Q};save();enter('home');return 0}})()");time.sleep(.8);g.screenshot(path=f'shots/home_{nm}.png');want=ev(ST);code=ev("codeEnc()");full=ev("fullEnc()");x,y=ev("btns()[0].slice(1,3)");g.touchscreen.tap(x,y);time.sleep(2.4);s=ev("scene");g.screenshot(path=f'shots/page_{nm}.png');ck=ev("document.cookie")
        ok=s=='card' and ck=='zoey='+code+'.'+full;print(nm,'card opens from home, cookie holds the code','ok' if ok else ('NO',s,ck));ok or bad.append(nm+' open')
        # every other place is gone, only the cookie is left
        cs=c.cookies();c.close()
        for how in('screenshot','typed','camera link','cookie'):
            if how=='camera link':c,g,e,ev=page(u='?c='+code+'&x='+full)
            elif how=='cookie':
                c=b.new_context(viewport=dict(width=w,height=h));c.add_cookies(cs);g=c.new_page();e=[];g.goto(BASE);g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=60000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q)
            else:
                c,g,e,ev=page();ev("(()=>{done=2;PX=okPx({v:2,t:2,own:{9:[1]},h:[0,1]});save();enter('card');return 0})()");time.sleep(1);x,y=ev("SCN.card.bt().slice(0,2)")
                g.mouse.move(x,y);g.mouse.down();time.sleep(.3);g.mouse.up();time.sleep(.2);early=g.locator('#rp').count();g.mouse.move(x,y);g.mouse.down();time.sleep(1.5);g.mouse.up();time.sleep(.3);g.screenshot(path=f'shots/ask_{nm}.png')
                if early or not g.locator('#rp').count():bad.append(nm+' hold');print('hold button NO',early)
                if how=='screenshot':g.set_input_files('#rp input[type=file]',f'shots/home_{nm}.png');time.sleep(1.2);print('   wrong picture:',g.inner_text('#rp .m'));g.set_input_files('#rp input[type=file]',f'shots/page_{nm}.png')
                else:g.fill('#rp .t',code[:9]+'X'+code[10:]);print('   wrong code:',g.inner_text('#rp .m'),'| button off',g.is_disabled('#rp .y'));g.fill('#rp .t',ev(f"codeTxt('{code}')").lower())
                time.sleep(.9);print('   ',g.inner_text('#rp .m'));g.screenshot(path=f'shots/ask2_{nm}.png');g.click('#rp .y');time.sleep(1.5)
            got=ev(ST);G=json.loads(got);A=json.loads(want);A[6:]=[[],[]] if how=='typed' else A[6:];extra=how in('screenshot','typed')
            ok=G[0]==A[0] and G[1]==A[1]+extra and G[2:]==A[2:] and not e;g.reload();g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=60000);ok=ok and ev(ST)==got;print(nm,how,'ok' if ok else ('NO',got,want,e));ok or bad.append(nm+' '+how);c.close()
    b.close()
print('PASS' if not bad else ('FAIL',bad));sys.exit(bool(bad))
