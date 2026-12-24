# progress codes: random round trips, old codes, typing mistakes, QR read by another decoder and by the game. usage: tcode.py [make]  (make: add this version's samples to tests/codes)
import json,os,glob,random,time,sys,io
import numpy as np
from PIL import Image
from th import *
MK='make' in sys.argv;VER=open('VERSION').read().strip();D='tests/codes';os.makedirs(D,exist_ok=True);bad=[]
RND="""n=>{let bad=[],len=[0,99],typo=0;const R=k=>Math.floor(Math.random()*k);for(let z=0;z<n;z++){const P=window.__ev('okPx({})'),W=window.__ev('WEAR'),dn=R(101),L=Math.floor(dn/5);P.t=R(3);for(let b=0;b<20;b++){const k=b?3:6;if(b<=L&&R(3)){const a=[];for(let i=0;i<k;i++)if(R(2))a.push(i);if(a.length){P.own[b]=a;P.rd[b]=a.length;P.s[b]=1}}if(b<L&&R(9))P.g.push(b)}
 for(let q=R(4);q--;){const b=R(L+1);if(b>19)continue;P.run[b]={w:R(b?4:7)-1,f:[0,0,0,0,0].map(()=>R(2)),c:[0,0,0,0,0]};P.run[b].c=P.run[b].f.map(x=>x&&R(2));P.lr=b;P.s[b]=1}
 if(R(5)){const s=()=>{const b=R(20);return[b,R(b?3:6)]},a=s(),b=R(3)?a:s(),c=R(3)?a:s();P.o={d:W[a[0]].d[a[1]],c:W[b[0]].c[b[1]],w:W[c[0]].w[c[1]]}}if(!R(6)&&L)P.nx=R(20);
 window.__p=P;window.__d=dn;const s=window.__ev('codeEnc(__d,__p)');len=[Math.max(len[0],s.length),Math.min(len[1],s.length)];window.__c=window.__ev('codeTxt')(s).toLowerCase().replace(/0/g,'o').replace(/1/g,'l');const q=window.__ev('codeDec(__c)');if(!q){bad.push(['null',s]);continue}const e=q.px,J=JSON.stringify;for(const k of['o','g','t','own','rd','run','nx','lr'])if(J(e[k])!==J(P[k]))bad.push([k,s,J(P[k]),J(e[k])]);if(q.done!==dn)bad.push(['done',s])
 /* one wrong character: the 15-bit checksum misses one in 32768 */const i=R(s.length),A='0123456789ABCDEFGHJKMNPQRSTVWXYZ';let c;do c=A[R(32)];while(c===s[i]);window.__c=s.slice(0,i)+c+s.slice(i+1);if(window.__ev('codeDec(__c)'))typo++}return{bad:bad.slice(0,6),n:bad.length,typo,len}}"""
def cv(im):
    import zxingcpp;q=zxingcpp.read_barcodes(im.convert('RGB'));return q[0].text if q else ''      # pip install zxing-cpp: the same kind of reader a phone camera uses
READ="async u=>{const im=new Image();await new Promise(r=>{im.onload=r;im.src=u});const c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;const x=c.getContext('2d');x.drawImage(im,0,0);const t=performance.now(),d=x.getImageData(0,0,c.width,c.height).data;window.__a=[d,c.width,c.height];const k=window.__ev('qrRead(__a[0],__a[1],__a[2])');return[k,Math.round(performance.now()-t)]}"
def b64(im,f,**k):
    import base64;b=io.BytesIO();im.convert('RGB').save(b,f,**k);return 'data:image/'+f.lower()+';base64,'+base64.b64encode(b.getvalue()).decode()
with sync_playwright() as p:
    t=T(p,1133,744,wait=False);r=t.g.evaluate(RND,6000);print('round trips',r);(r['n'] or r['typo']>3) and bad.append('round trip')
    for f in sorted(glob.glob(D+'/*.json')):
        for s in json.load(open(f)):
            t.g.evaluate("c=>{window.__c=c}",s['code']);q=t.ev("codeDec(__c)");g=q and dict(done=q['done'],o=q['px']['o'],g=q['px']['g'],own=q['px']['own'],run=q['px']['run'],h=q['px']['h'],nx=q['px']['nx']);ok=g==s['is'];print('old code',os.path.basename(f),s['code'],'ok' if ok else 'BROKEN');ok or bad.append(f)
    for f in sorted(glob.glob(D+'/*.png')+glob.glob(D+'/*.jpg')):
        k=t.g.evaluate(READ,b64(Image.open(f),'PNG'));ok=k[0]==os.path.basename(f).split('_')[1].split('.')[0];print('old screenshot',os.path.basename(f),k,'ok' if ok else 'BROKEN');ok or bad.append(f)
    # a card from a later game with 25 islands, 117 levels, an outfit from island 22 and an unknown item: everything this version knows is read, the rest is skipped, and no scene breaks
    k=t.ev("""(()=>{const bt=[],put=(v,n)=>{for(let i=n-1;i>=0;i--)bt.push(v>>i&1)};put(1,3);put(2,2);put(24,5);for(let b=0;b<24;b++){put(b?7:63,b?3:6);put(1,1)}
put(2,2);for(const[b,w,f,c]of[[23,1,[1,1,0,0,0],[1,0,0,0,0]],[22,2,[1,1,1,1,1],[1,1,1,1,1]]]){put(b,5);put(w,3);f.forEach(x=>put(x,1));c.forEach(x=>put(x,1))}put(1,1);put(0,1);put(63,6);put(1,1);put(22,5);put(1,1);put(1,4);put(27,8);put(70,9);put(71,9);put(72,9);put(0,1);while(bt.length%5)bt.push(0);
let s='117';for(let i=0;i<bt.length;i+=5)s+=B32[bt[i]*16+bt[i+1]*8+bt[i+2]*4+bt[i+3]*2+bt[i+4]];s+=sumC(s);done=12;PX=okPx({v:2,t:2,own:{0:[1]},rd:{0:1},g:[0],o:{...setsOf(0)[1]},h:[0,1,2,3,4]});joinSave(codeDec(s));return JSON.stringify([done,PX.g.length,nWear(PX),PX.h.length,PX.o.d,Object.keys(PX.run).length,PX.nx])})()""");print('card from a larger game',k);k=='[100,20,63,100,"tw_blue",0,-1]' or bad.append('larger game')
    for q in("'home'","'card'","'castle'","'closet'","'garden'","'map'","'clinic',{}","'gala',{isl:0,free:1}"):t.ev(f"(()=>{{enter({q});return 0}})()");time.sleep(.7)
    t.e and bad.append(('larger game',t.e[:2]))
    # a whole new format (version 2): not readable, but it says so
    k=t.ev("(()=>{const s='012G'+'0'.repeat(9),z=s+sumC(s);return JSON.stringify([codeDec(z),codeOk(z)===z])})()");print('new format',k);k=='[null,true]' or bad.append('new format')
    # a newer game's code with an item this version does not know
    k=t.ev("(()=>{const P=okPx({t:2,own:{0:[1]},g:[0]}),s=codeEnc(7,P),bt=[];for(const c of s.slice(3,-3)){const v=B32.indexOf(c);for(let i=4;i>=0;i--)bt.push(v>>i&1)}/* rebuild: base fields, then 1 + tag 9 + length 12 + 12 bits, then outfits stay readable */const base=3+2+5+7+4+2+1+1;const b=bt.slice(0,base).concat([1,1,0,0,1,0,0,0,0,1,1,0,0],[1,0,1,1,0,1,0,1,1,0,1,1],[0]);while(b.length%5)b.push(0);let z='007';for(let i=0;i<b.length;i+=5)z+=B32[b[i]*16+b[i+1]*8+b[i+2]*4+b[i+3]*2+b[i+4]];const q=codeDec(z+sumC(z));return q&&JSON.stringify([q.done,q.px.own,q.px.g])})()");print('code from a future version',k);k=='[7,{"0":[1]},[0]]' or bad.append('future')
    t.b.close()
    S=[('start',"done=0;PX=okPx({})"),('mid',"done=37;PX=okPx({v:2,t:2,g:[0,1,2,3,4,5,6],own:{0:[0,1,2],1:[0],2:[1],3:[2],4:[0,1],5:[0],6:[2]},rd:{0:3,1:1,2:1,3:1,4:2,5:1,6:1},run:{7:{w:1,f:[1,1,0,0,0],c:[0,0,0,0,0]}},lr:7,h:LEVELS.map((l,i)=>i).slice(0,35),o:{...setsOf(7)[1]}})"),('all',"done=100;PX=okPx({v:2,t:2,g:LEVELS.map((l,i)=>i).slice(0,20),own:Object.fromEntries(Object.keys(WEAR).map(b=>[b,WEAR[b].d.map((_,i)=>i)])),h:LEVELS.map((l,i)=>i),o:{d:'tw_red',c:'star',w:'moon'}})")]
    out=[]
    for nm,w,h,sc in(('L',1133,744,2),('P',744,1133,2),('S',844,390,3),('T',390,844,3),('A',1024,768,1)):
        b=p.chromium.launch();g=b.new_context(viewport=dict(width=w,height=h),device_scale_factor=sc,has_touch=True).new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)[:200]));g.goto(BASE);g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=60000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q)
        for sn,q in S:
            ev(f"(()=>{{{q};TK.t=-9;enter('card');return 0}})()");time.sleep(1.5);f=f'shots/card_{nm}_{sn}.png';g.screenshot(path=f);k=ev("codeEnc()");im=Image.open(f);res=[]
            for lab,i,u in(('png',im,b64(im,'PNG')),('jpg60 1280',None,None),('line 1040',None,None)):
                if lab!='png':z=int(lab.split()[-1])/max(im.size);i=im.convert('RGB').resize((round(im.width*z),round(im.height*z)),Image.LANCZOS) if z<1 else im;bb=io.BytesIO();i.convert('RGB').save(bb,'JPEG',quality=60);i=Image.open(io.BytesIO(bb.getvalue()));u=b64(i,'PNG')
                a=g.evaluate(READ,u);c=cv(i);res.append(f"{lab}: game {'ok' if a[0]==k else 'NO '+str(a[0])} {a[1]}ms camera {'ok' if c.endswith('?c='+k) else 'no'}");a[0]==k or bad.append((nm,sn,lab))
            print(nm,sn,k,'|',' | '.join(res),e[:1])
            if MK and nm in('L','P') and sn=='mid':im.convert('RGB').resize((im.width//2,im.height//2),Image.LANCZOS).save(f'{D}/v{VER}{nm}_{k}.jpg',quality=80)
            if MK and nm=='L':out.append(dict(code=k,**{'is':json.loads(ev("(()=>{const q=codeDec(codeEnc()),x=q.px;return JSON.stringify({done:q.done,o:x.o,g:x.g,own:x.own,run:x.run,h:x.h,nx:x.nx})})()"))}))
        for sc2,q in(('clear',"enter('clear',{lv:36,f:'berry'})"),('gala',"PX.run={7:{w:1,f:[1,1,1,1,1],c:[1,1,1,1,1]}};enter('gala',{isl:7});SCN.gala.to('box');SCN.gala.open()"),('gem',"enter('gem',7);D.t=2;SCN.gem.take()")):
            ev(f"(()=>{{{S[1][1]};TK.t=-9;{q};return 0}})()");time.sleep(2.6);f=f'shots/card_{nm}_{sc2}.png';g.screenshot(path=f);k=ev("codeEnc()");im=Image.open(f);a=g.evaluate(READ,b64(im,'PNG'));c=cv(im).endswith('?c='+k);print(nm,sc2,'game','ok' if a[0]==k else 'NO',a[1],'ms camera','ok' if c else 'no',e[:1]);a[0]==k and c or bad.append((nm,sc2))
        b.close()
    if MK:json.dump(out,open(f'{D}/v{VER}.json','w'),ensure_ascii=False,indent=1)
print('PASS' if not bad else ('FAIL',bad));sys.exit(bool(bad))
