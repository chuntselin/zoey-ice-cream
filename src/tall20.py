# every island: outfit -> (levels ticked off) -> bridge -> home -> clinic (all 5 animals) -> ball -> gem -> home -> bridge. follows the finger only. usage: tall20.py L|P from to [round]
from th import *
which=sys.argv[1];a,z=int(sys.argv[2]),int(sys.argv[3]);rd=int(sys.argv[4]) if len(sys.argv)>4 else 0;sizes=dict(L=(760,500),P=(500,760))
with sync_playwright() as p:
    w,h=sizes[which];t=T(p,w,h);t.g.mouse.click(4,h-3);t.ev("SPD=9");bad=[]
    for b in range(a,z):
        t.ev("(()=>{done=%d;SV.cur=null;PX=okPx({v:2,t:2,h:LEVELS.map((l,i)=>i).slice(0,%d),own:{},rd:%s});enter('dress',%d);return 0})()"%(b*5,b*5,'{%d:%d}'%(b,rd) if rd else '{}',b*5))
        log=[];last=None;t0=time.time();lv=b*5;ok=False;T0=t.ev("T")
        while time.time()-t0<150 and not t.e:
            s=t.ev("[scene,!!tr,D&&D.st]")
            if s[0]!=last:last=s[0];log.append(last)
            if s[0]=='walk' and not s[1]:
                # tick this level off as if the ice cream had been made
                r=t.ev("(()=>{const lv=D.lv;if(isl(lv)!==%d)return -1;if(lv+1>done)done=lv+1;SV.cur=null;SV.last=lv;fedLv(lv);save();enter('clear',{lv,f:'berry'});return lv})()"%b)
                if r==-1:ok=True;break
            elif s[0]=='bub' or s[0]=='corn':t.ev("go('map',{auto:D.next})");time.sleep(.25)
            elif s[0]=='home' and not s[1] and t.ev("D.sel===undefined&&ballOf()<0&&!fullWait()"):
                if t.ev("PX.rd[%d]||0"%b)>rd and t.ev("PX.nx")<0:ok=True;break
                x,y=t.ev('homeSpots()[0].slice(0,2)');t.g.mouse.click(x,y);time.sleep(.15)
            elif s[0]=='map' and b==19 and t.ev("PX.rd[19]||0")>rd:ok=True;break
            else:t.sp(.07)
        px=t.ev("JSON.stringify([PX.own,PX.rd,PX.run,PX.g,PX.h.length,PX.o&&PX.o.d])");m=t.g.evaluate("[...new Set(window.__miss||[])]")
        print('OK ' if ok else 'BAD',which,b,round(t.ev("T")-T0),'game s',' '.join(log),px,'missing',m,t.e[:1],flush=True)
        if not ok:bad.append(b);t.shot(f'bad{b}');
        if t.e:break
    print('failed islands',bad);t.b.close()
