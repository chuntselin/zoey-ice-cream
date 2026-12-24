# game_v7.html -> base.html : registries + balloons / bubbles / popcorn / park
import re
s=open('game_v7.html').read()
def r(a,b,must=True):
    global s
    if a not in s:
        assert not must,a[:120]
        return
    s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i+len(a));s=s[:i]+new+s[j:]
# ===== registries, declared early
r("let D=null;\nconst FL=",r'''let D=null;
/* ========== 擴充登記處：新島只要往這裡登記，不用改核心 ==========
 MACH[動作]={g:[點一下進度,滑動除數], hint, say, en, draw(m,p), upd, fin(p), goal(p), item, it:[下移,縮放], still, hold}
 DISH[外形]={draw(p,D), front, back, main, sh, ty, notops}  TOOLK[動作]=工具種類  LAND[動作](p,q)=放上去的效果
 FXA/RXA[動物]=吃完的動作/特效  SURP[場景]=摸風景的驚喜  ISLE=島的資料  SCN[場景名]=獨立玩法 */
const MACH={},DISH={},TOOLK={},LAND={},FXA={},RXA={},SURP={},SCN={},AIR={},ISLE=[
 {name:'台灣島',rel:'balloon',bg:'night'},{name:'義大利島',next:'義大利',rel:'hotair',bg:'etna',hi:'ciao'},{name:'肯亞島',next:'肯亞',rel:'star',bg:'camp',hi:'jambo',art:()=>kenya()}];
const FL=''')
r("const FL={nut:","const FL={caramel:{c:'#e8a13a',d:'#b36a1a',n:'焦糖'},cheese:{c:'#ffd84a',d:'#dda51f',n:'起司'},grape:{c:'#a583d6',d:'#7552ab',n:'葡萄'},peach:{c:'#ffb59a',d:'#ec8468',n:'水蜜桃'},kiwi:{c:'#9ccc4a',d:'#6b9a26',n:'奇異果'},coco:{c:'#fffaf0',d:'#dccdb4',n:'椰子'},nut:")
r(" nut(){el(0,4,20,21,'#c98d55')",""" caramel(){rr(-20,-18,40,36,8,'#e8a13a');st();rr(-14,-13,12,7,3,'rgba(255,255,255,.55)')},
 cheese(){pa('#ffd84a',()=>{g.moveTo(-26,16);g.lineTo(24,-18);g.lineTo(26,16);g.closePath()});st();for(const[x,y,q]of[[-4,8,4],[12,2,5],[16,-8,3]])el(x,y,q,q,'#e0a520')},
 grape(){for(const[x,y]of[[-13,-6],[0,-9],[13,-6],[-7,5],[7,5],[0,16]]){el(x,y,9,9,'#8f6cc7');st(INK,2);el(x-3,y-3,2.6,2,'rgba(255,255,255,.6)')}ln([[0,-16],[3,-26]],'#7a5a34',4)},
 peach(){el(0,2,24,22,'#ffb59a');st();pa(0,()=>{g.moveTo(2,-20);g.quadraticCurveTo(-8,0,2,22)});st('#ec8468',2.6);el(10,-22,11,5,'#7fb95a',-.4)},
 kiwi(){el(0,0,24,22,'#8a6a42');st();el(0,0,19,17,'#9ccc4a');el(0,0,6,5,'#f4f7d8');for(let i=0;i<9;i++)el(cos(i*.7)*11,sin(i*.7)*10,1.6,2.4,'#2f3a1a',i*.7)},
 coco(){el(0,0,25,23,'#7a5236');st();el(2,-2,18,15,'#fffaf0',-.3);el(3,-1,12,9,'#e9f3ee',-.3)},
 nut(){el(0,4,20,21,'#c98d55')""")
r("(F[k]||F.milk)()})","(EXF[k]||F[k]||F.milk)()})")
r("const MACH={},","const EXF={},EXW={},MACH={},")
r("function wafer(k){","function wafer(k){if(EXW[k])return EXW[k]();")
r("const spoutY=()=>","const spoutY=()=>DISH[D.L.type]&&DISH[D.L.type].spout?DISH[D.L.type].spout:")
r("function paws(o,c){","function paws(o,c){if(c[0]==='r'&&c.endsWith(',0)'))return;")
# songs per scene
r("const songOf=()=>","const songOf=()=>SCN[scene]?SCN[scene].song:")
# compose / dishes
r("function compose(p){const o=g,P=PATH[p.type],D=()=>{","function compose(p){const o=g,P=PATH[p.type],X=DISH[p.type],D=()=>{")
r(" if(p.type==='pop'){g.save();g.clip(P);liquid(p);"," if(X)X.draw(p,D);\n if(p.type==='pop'){g.save();g.clip(P);liquid(p);")
r("if(p.type!=='tar'&&p.type!=='giant')p.tops.forEach","if(p.type!=='tar'&&p.type!=='giant'&&!(X&&X.notops))p.tops.forEach")
r("()=>{if(p.type==='pop')stick();","()=>{const X=DISH[p.type];if(X&&X.back)X.back(p);if(p.type==='pop')stick();")
r("if(p.type==='lem')lemS();if(p.type==='melon')melS()","if(p.type==='lem')lemS();if(p.type==='melon')melS();if(X&&X.front)X.front(p)")
r("mainF=p=>","mainF=p=>DISH[p.type]&&DISH[p.type].main?DISH[p.type].main(p):")
i=s.index("const goals=LEVELS.map(l=>{");j=s.index("return p});",i)
g0=s[i+len("const goals=LEVELS.map(l=>{"):j]
g0=g0.replace("for(const[k,o]of l.steps){const f=o&&(o.includes(l.fav)?l.fav:o[0]);","for(const[k,o,nn]of l.steps){const f=o&&(o.includes(l.fav)?l.fav:o[0]);if(MACH[k]&&MACH[k].goal)MACH[k].goal(p);if(k==='layerr'||k==='layerj'){p.lr=[];for(let i=0;i<(nn||4);i++)p.lr.push(i?o[i%o.length]:f)}if(k==='dipch')p.dc=[f,o[1],o[2]];if(LAND[k])for(let i=0;i<(nn||3);i++)LAND[k](p,{f:i%2&&o[1]&&k!=='scoop'?o[1]:f,n:i},{});")
s=s[:i]+"""/* 完成的冰品要用兩塊大畫布，只留最近用到的四種，其他的馬上把記憶體還回去；整張地圖看過一遍也不會越積越多 */
const GOALS=new Map(),goal=i=>{let p=GOALS.get(i);if(p)GOALS.delete(i);else p=goalOf(LEVELS[i]);GOALS.set(i,p);if(GOALS.size>4){const[k,q]=GOALS.entries().next().value;GOALS.delete(k);for(const c of[q.D,q.C])c.width=c.height=0}return p};
function goalOf(l){"""+g0+"return p}"+s[j+len("return p});"):]
r("['cake','bri'].includes(l.type)?60:","DISH[l.type]&&DISH[l.type].ty?DISH[l.type].ty:['cake','bri'].includes(l.type)?60:")
# the dessert canvas: wide and tall enough for the biggest one, or its edges are cut off (tclip.py checks all 100)
r("const PW=240,PH=350,","const PW=340,PH=430,");r("setTransform(2,0,0,2,PW,350)","setTransform(2,0,0,2,PW,PH)")
r("(['cake','bri'].includes(p.type)?70:","(DISH[p.type]&&DISH[p.type].ty?DISH[p.type].ty:['cake','bri'].includes(p.type)?70:")
r("drawPop(goals[m.lv]","drawPop(goal(m.lv)");r("drawPop(goals[w.lv]","drawPop(goal(w.lv)")
# toppings: popcorn sprinkles
r("rainbow:['#f7708a','#ffd166','#7bc9a4','#7187dc','#fff']};","rainbow:['#f7708a','#ffd166','#7bc9a4','#7187dc','#fff'],pcorn:['#fff3cf','#ffe6a0'],coc:['#fffdf6','#f4ead6'],stars:['#ffd34d','#f7a0b2','#8fd8ff']};\nconst PCS={};\nfunction pcSprite(f){if(PCS[f])return PCS[f];const c=f==='plain'?{c:'#fff6dc',d:'#ecd293'}:FL[f],o=g,L=[];for(let v=0;v<3;v++){const q=document.createElement('canvas');q.width=q.height=80;g=q.getContext('2d');g.setTransform(2,0,0,2,40,40);const B=[[-7,2,8],[6,4,8],[-1,-7,9],[8,-5,6],[-9,-6,6]].map(b=>[b[0]*(v===1?-1:1),b[1]*(v===2?-1:1),b[2]]);for(const b of B){el(b[0],b[1],b[2]+1.6,b[2]+1.6,INK)}for(const b of B)el(b[0],b[1],b[2],b[2],c.d);for(const b of B)el(b[0]-1.2,b[1]-1.6,b[2]*.82,b[2]*.78,c.c);el(1,1,2.6,2,'#b8752e');L.push(q)}g=o;return PCS[f]=L}\nconst pc=(f,x,y,s,r,v=0)=>{const q=pcSprite(f)[v%3];g.save();g.translate(x,y);g.rotate(r);g.drawImage(q,-20*s,-20*s,40*s,40*s);g.restore()};")
r("if(k==='sugar'){el(x,y+1,6.5","if(k==='pcorn')pc('plain',x,y,.62,i,i);else if(k==='stars')at(x,y,1,()=>star(8,c),i);else if(k==='coc')at(x,y,1,()=>rr(-6,-2,12,4,1.5,c),i);else if(k==='sugar'){el(x,y+1,6.5")
# animals
r(" g.fillStyle='rgba(80,45,30,.18)';el(x+dx*s,y+2,46*s*"," if(o.fx&&FXA[k]){let u=o.fx.t-(o.fx.miss?1.35:0);if(u>0){const w=ez(u/.4)*(1-ez((u-2.6)/.4)),e={hop:0,rot:0,dx:0,sx:1,sy:1};FXA[k](e,u,w,q);hop=e.hop;rot=e.rot;dx=e.dx;sx=e.sx;sy=e.sy}}\n g.fillStyle='rgba(80,45,30,.18)';el(x+dx*s,y+2,46*s*")
r("function react(e,miss){","function react(e,miss){if(RXA[e.k])RXA[e.k](e);")
# scenery
r("if(k==='night'||k==='etna'||k==='camp'){","if(k==='night'||k==='etna'||k==='camp'||p.night){")
r("if(k==='camp')for(let i=0;i<16;i++)","if(AIR[k])AIR[k](W,gy,s);else if(k==='night'||p.night)for(let i=0;i<7;i++){const q=(T*.018+sr(i+3))%1;balloon((sr(i+20)*1.1)*W,gy-q*gy*1.1,(.3+sr(i)*.3)*s,i)}else if(k==='camp')for(let i=0;i<16;i++)")
r("function scenery(k,wx,gy,s){",r'''const BC=[['red','#f0605a','#c23f3f'],['cblue','#5a9be8','#3a6fbd'],['yellow','#ffd34d','#e0a820'],['green','#74c47a','#4a9a55'],['pink','#f79ab5','#db6a8c'],['orange','#ff9f45','#dd7420'],['purple','#a583d6','#7a57b0']];
function balloon(x,y,s,i=0,face=true){const[,c,d]=BC[((i%7)+7)%7],k=((i*3)%5+5)%5,sw=sin(T*1.3+i)*.08;at(x,y,s,()=>{pa(0,()=>{g.moveTo(0,46);g.bezierCurveTo(-10,70,12,86,sin(T*2+i)*8,118)});st('rgba(120,80,60,.65)',2.4);if(k===1)at(0,2,1,()=>{heart(38,d);at(-3,-3,.93,()=>heart(38,c));heart(38);st()});else if(k===2)at(0,0,1,()=>{star(48,d);at(-2,-2,.93,()=>star(48,c));star(48);st()});else{if(k===3)for(const q of[-1,1]){el(q*22,-38,14,15,c);st();el(q*22,-37,7,8,'rgba(255,255,255,.5)')}if(k===4)for(const q of[-1,1]){el(q*13,-58,9,24,c,q*.12);st();el(q*13,-56,4,16,'rgba(255,255,255,.5)',q*.12)}blob(0,0,38,45,c,d)}el(-15,-19,8,13,'rgba(255,255,255,.65)',.5);pa(d,()=>{g.moveTo(-6,52);g.lineTo(6,52);g.lineTo(0,42);g.closePath()});st(INK,2);if(face){el(-10,0,3.2,4.4,INK);el(10,0,3.2,4.4,INK);g.beginPath();g.arc(0,6,6,.3,PI-.3);st(INK,2.4);el(-18,8,5,3.4,'rgba(255,120,120,.4)');el(18,8,5,3.4,'rgba(255,120,120,.4)')}},sw)}
function scenery(k,wx,gy,s){''')
r("function surprise(b,x,y){const gy=gY(),s=wS();S.note(Math.floor(rnd()*6));","function surprise(b,x,y){const gy=gY(),s=wS();S.note(Math.floor(rnd()*6));if(SURP[b])return SURP[b](x,y,gy,s);")
# ===== island packs go here
r("/* ========== 狀態","/*@ISLANDS@*/\n/* ========== 狀態")
# making
r("taught={};","taught={};for(const k in MACH)if(MACH[k].g)GEST[k]=MACH[k].g;")
r("need=k=>k==='scoop'?","need=k=>cur()&&cur()[2]?cur()[2]:k==='scoop'?")
r("petal:'fruit',toss:'fruit',","petal:'fruit',toss:'fruit',...TOOLK,")
r("const xx","",False)
r("deco:'裝飾一下，再請大家吃！'}[k];","deco:'裝飾一下，再請大家吃！'}[k]||(MACH[k]||{}).say;")
r("if(k==='toss'){S.bite();","if(LAND[k]){LAND[k](p,q,m);puff(L.x,L.y-20*L.s,8,(FL[q.f]||FL.milk).c,{v:160})}else if(k==='toss'){S.bite();")
r("m.fly=m.fly.filter(q=>{q.t+=dt*1.9;","m.fly=m.fly.filter(q=>{q.t+=dt*1.9;")
r("m.spin=max(0,(m.spin||0)-13*dt);","m.spin=max(0,(m.spin||0)-13*dt);const Q=MACH[k];if(Q){m.sx=mix(m.sx||0,ptr.down?cl((ptr.x-L.x)/L.s,-62,62):m.press>.1?sin(T*11)*58:0,1-Math.exp(-14*dt));if(Q.hold&&ptr.down&&!m.fin){m.prog=min(1,m.prog+dt*Q.hold);m.press=1;m.spin=.3}if(Q.upd)Q.upd(dt,m,p,L);if(m.pg>.965&&!m.fin){m.prog=m.pg=1;m.ft=m.t;if(Q.fin)Q.fin(p,m,L);S.yay();party(L.x,L.y,10);adv(Q.wait||.8)}return}")
r("function gest(v,tap){const m=D,k=cur()[0],L=lay();if(m.fin)return;","function gest(v,tap){const m=D,k=cur()[0],L=lay();if(m.fin)return;if(MACH[k]&&(tap||rnd()<.25))(MACH[k].sfx||(()=>S.glug()))(m);")
r("if(GEST[k]||k==='freeze'||k==='pull')en(k,2.2);","if(GEST[k]||k==='freeze'||k==='pull')en(MACH[k]?MACH[k].en||k:k,2.2);")
r("if(m.drag){tx=ptr.x;","if(MACH[k]&&MACH[k].it){ty+=MACH[k].it[0]*L.s;ss=MACH[k].it[1]}if(m.drag){tx=ptr.x;")
r(" if(k==='shave'){shd(118);it();"," if(MACH[k]){const Q=MACH[k];el(X,Y+(Q.sh||150)*u,(Q.sw||118)*u,13*u,'rgba(110,60,30,.2)');if(Q.item)it();at(X,Y+(Q.still?0:en),u,()=>Q.draw(m,p));if(Q.over)Q.over(m,p,L)}\n else if(k==='shave'){shd(118);it();")
r("['cake','bri','tar','giant','stripe','sun'].includes(p.type)?el(X,Y+(","DISH[p.type]&&DISH[p.type].sh?el(X,Y+DISH[p.type].sh*u,100*u,12*u,'rgba(110,60,30,.2)'):['cake','bri','tar','giant','stripe','sun'].includes(p.type)?el(X,Y+(")
r(" if(k==='rollc')return P(",r""" const Q=MACH[k]&&MACH[k].hint;if(Q){const[t,a=0,b=0,c=70,d=0]=Q,ax=L.x+a*u,ay=L.y+b*u;if(t==='circle')return P(ax+c*u,ay,q=>[ax+cos(q*PI*4)*c*u,ay+sin(q*PI*4)*(d||c)*u]);if(t==='side')return P(ax,ay,q=>[ax+sin(q*PI*4)*c*u,ay]);if(t==='tap')return P(ax,ay,q=>[ax,ay-20*u+abs(sin(q*PI*3))*36*u]);if(t==='zig')return P(ax,ay,q=>[ax+sin(q*PI*5)*c*u,ay+mix(-d,d,q)*u]);return v(ax,ay,L.x+c*u,L.y+d*u)}
 if(k==='rollc')return P(""")
r("['carve','spread','crack',","[...Object.keys(MACH),'carve','spread','crack',")
r("['fruit','jug','tub','wafer']","['fruit','jug','tub','wafer','cookie']")
r("k==='wafer'?({umb:'umb',flag:'flag'}[best.f]||'wafer'):best.f","best.k==='wafer'?({stickw:'wafer',heartw:'wafer'}[best.f]||best.f):best.f")
r("for(const k of POPK)if(m.pop[k]!==undefined)o[k]=m.pop[k];","for(const k in m.pop)if(k!=='D'&&k!=='C'&&k!=='bites'&&m.pop[k]!==undefined)o[k]=m.pop[k];")
cut("const POPK=[","\n","")
r("SCNX","",False)
r("bg:b.bg,steps:st","bg:b.bg,steps:st")
r("{k:'shake',f:'rainbow'},{k:'fruit',f:'berry'}]","{k:'shake',f:'rainbow'},{k:'shake',f:'pcorn'},{k:'fruit',f:'berry'}]")
r("n===6?[.07,.185,.3,.7,.815,.93]:","n===6?[.07,.185,.3,.7,.815,.93]:n===5?[.07,.19,.31,.72,.88]:")
r("if(n===6&&!port)L.ts*=.82","if(n>4&&!port)L.ts*=.82")
# popcorn topping used in the journey
r("['slide'],['shake',['sugar','rainbow']]","['slide'],['shake',['sugar','pcorn']]");r("['cream'],['shake',['rainbow','sugar']]","['cream'],['shake',['pcorn','rainbow']]");r("['toss',['berry','mango','blue']],['shake',['rainbow','sugar']]","['toss',['berry','mango','blue']],['shake',['pcorn','rainbow']]")
# JUGFILL: jugs used by registered steps pour one layer per pick
r("else if(k==='hot'){p.hf=t.f;","else if(k==='layerr'||k==='layerj'||k==='dipch'){m.jp=(m.jp||0)+dt*1.5;const A=k==='dipch'?(p.dc||(p.dc=[])):p.lr||(p.lr=[]);if(m.jp>=1){m.jp=0;A.push(t.f);m.held=null;S.plop();en(t.f,.2);full=A.length>=need(k)}}else if(k==='hot'){p.hf=t.f;")
# ===== flow
r("walk(lv){if(lv===5)later(.3,()=>en('ciao'));if(lv===10)later(.3,()=>en('jambo'));","walk(lv){const hi=lv%5===0&&ISLE[lv/5].hi;if(hi)later(.3,()=>en(hi));")
cut(" party(end){D={end","\n"," party(end){const i=end&&end.isl!==undefined?end.isl:0;D={end:true,isl:i,t:0,l:[],n:0};later(.6,()=>say('大家都來了！爸爸媽媽也來了！點一點，'+{balloon:'放氣球！',hotair:'放熱氣球！',star:'放星星！'}[ISLE[i].rel]))},")
r("'下一站，'+['義大利','肯亞','日本'][D.isl]+'！'","'下一站，'+(ISLE[D.isl+1]?ISLE[D.isl+1].next:NEXT)+'！'")
r("const INIT={","/*@NEXT@*/\nconst INIT={")
r("function enter(s,a){scene=s;","function enter(s,a){scene=s;held=null;fish=[];")
r("INIT[s](a)}","(SCN[s]?SCN[s].init:INIT[s])(a)}")
r("w.lv%5===4?go('party',{isl:Math.floor(w.lv/5)}):go('walk',w.lv+1)","{const q=w.lv%5;q===4?go('party',{isl:Math.floor(w.lv/5)}):q===1?go('bub',w.lv+1):q===3?go('corn',w.lv+1):go('walk',w.lv+1)}")
i=s.index("if(w.t>4.6&&!w.out){w.out=1;{const q");assert i>0
# party with balloons
def fn(n):
    i=s.index('function '+n+'(){');return s[i:s.index('\n',i)]
KEN,JAP=fn('kenya'),fn('japan')
cut("function partyUpd(dt){","function bridgeUpd(dt){",r'''/* ========== 會飄的東西：按住變大、放開飛走、碰到就破 ========== */
let held=null;
const REL={balloon:(l,s)=>balloon(l.x,l.y,l.r*s*.95,l.i),hotair:(l,s)=>hotair(l.x,l.y,l.r*s*.85,l.i),star:(l,s)=>at(l.x,l.y,s*l.r,()=>{el(0,0,44,44,'rgba(255,240,150,.2)');star(30,BC[l.i%7][1]);st('#a35a38',2);el(-5,-4,3,4,INK);el(6,-4,3,4,INK);g.beginPath();g.arc(0,2,5,.3,PI-.3);st(INK,2)},sin(T*1.4+l.p)*.25)};
function floatDown(w){const s=wS();let b=null,bd=1e9;for(const l of w.l){const d=Math.hypot(ptr.x-l.x,ptr.y-l.y);if(d<max(46*s*l.r,30)&&d<bd){bd=d;b=l}}
 if(b){w.l.splice(w.l.indexOf(b),1);w.pp=(w.pp||0)+1;S.pop();en('popw',.7);const c=BC[b.i%7];puff(b.x,b.y,22,[c[1],c[2],'#fff','#ffd34d'],{v:330,s:8,l:1.1});puff(b.x,b.y,8,c[1],{v:240,k:'heart',s:11,l:1.5});return}
 w.n++;const i=w.n+(w.off||0);held={x:ptr.x,y:ptr.y,v:0,r:.25,p:rnd()*7,i,t:0};w.l.push(held);S.note(w.n);en(BC[i%7][0],.3);if(w.l.length>26)w.l.shift()}
function floatUpd(w,dt){for(const l of w.l){l.t=(l.t||0)+dt;if(l===held){l.r=min(1.75,l.r+dt*(l.r<.8?2.4:.75));l.x=mix(l.x,ptr.x,.2);l.y=mix(l.y,ptr.y,.2);if(rnd()<dt*9)tone(260+l.r*240,.07,.07);if(l.r>=1.75&&l.t>2.4||!ptr.down&&l.r>.7){held=null;S.wob()}}else{if(l.r<.9)l.r=min(.9,l.r+dt*2.4);l.v=min(l.v+46*dt,H*.12/l.r**.4);l.y-=l.v*dt;l.x+=sin(T*1.3+l.p)*16*dt}}w.l=w.l.filter(l=>l.y>-120)}
function partyUpd(dt){const w=D;w.t+=dt;floatUpd(w,dt);if(w.end&&(w.n+(w.pp||0)>=11&&w.t>11||w.t>28)&&!w.out){w.out=1;S.yay();party(W/2,H*.4,40);en('good');say(ISLE[w.isl].name+'，完成！');{const i=w.isl;later(2.6,()=>go('bridge',i))}}}
function partyTap(){floatDown(D)}
function partyDraw(){const y=H*(port?.66:.78),s=wS(),w=D,I=ISLE[w.isl];scenery(I.bg,40,y,s);for(const l of w.l)if(l!==held)REL[I.rel](l,s);
 family(W*.5,y+14*s,s*(port?.92:.86));
 LEVELS.slice(w.isl*5,w.isl*5+5).map(l=>l.a).forEach((k,i)=>{const n=5,sl=port?W*(i+.5)/n:W*(i<3?.06+.1*i:.93-.12*(n-1-i));animal(k,sl,port?H*(.86+(i%2)*.06):y+(i%2?40:14)*s,s*(port?.72:.74),{hop:.8,look:[0,-1],happy:w.t%3<1.2})});if(held)REL[I.rel](held,s)}
/*@SCENES@*/
''')
r("if(w.isl===1)return kenya();if(w.isl===2)return japan();","if(w.isl>0)return(ISLE[w.isl+1]&&ISLE[w.isl+1].art||NEXTART)();")
r("(D.isl+1)*5<LEVELS.length?go('walk',(D.isl+1)*5):go('home')","(D.isl+1)*5<LEVELS.length?go('walk',(D.isl+1)*5):go('home')")
r("/*@SCENES@*/",KEN+"\n"+JAP+"\n/*@SCENES@*/")
# frame: separate update from draw so tests can run faster than real time
i=s.index("function frame(ms){");j=s.index(" requestAnimationFrame(frame)}",i);f=s[i:j]
f=f.replace("function frame(ms){const dt=min(.04,(ms-last)/1000||.016);last=ms;T+=dt;","let SPD=1;\nfunction tick(dt){T+=dt;")
f=f.replace("if(scene==='bridge')bridgeUpd(dt);\n","if(scene==='bridge')bridgeUpd(dt);if(SCN[scene]&&SCN[scene].upd)SCN[scene].upd(dt);\n if(tr){tr.t+=dt;if(tr.t>=.56&&!tr.m){tr.m=true;const q=tr;enter(q.s,q.a)}if(tr.t>1.2)tr=null}}\nfunction frame(ms){const dt=min(.04,(ms-last)/1000||.016);last=ms;for(let i=0;i<SPD;i++)tick(dt);\n")
f=f.replace("bridge:bridgeDraw})[scene](dt)","bridge:bridgeDraw})[scene]||SCN[scene].draw)(dt)").replace("g.clearRect(0,0,W,H);({home","g.clearRect(0,0,W,H);(({home")
f=f.replace(" if(tr){tr.t+=dt;if(tr.t>=.56&&!tr.m){tr.m=true;const q=tr;enter(q.s,q.a)}const f="," if(tr){const f=").replace("  if(tr.t>1.2)tr=null}\n","  }\n")
s=s[:i]+f+s[j:]
r("else if(scene==='make'||scene==='free')makeDown()}","else if(scene==='make'||scene==='free')makeDown();else if(SCN[scene])SCN[scene].down()}")
r("if(scene==='make'||scene==='free')makeMove(dx,dy)}","if(scene==='make'||scene==='free')makeMove(dx,dy);if(SCN[scene]&&SCN[scene].move)SCN[scene].move(dx,dy)}")
r("function up(){if(!ptr.down)return;ptr.down=false;if(tr)return;","function up(){if(!ptr.down)return;ptr.down=false;if(held){held.t=9;held=null}if(tr)return;if(SCN[scene]&&SCN[scene].up)return SCN[scene].up();")
r("if(scene==='party')return P(W*.3,H*.4);","if(scene==='party')return P(W*.3,H*.4);if(SCN[scene])return SCN[scene].hint?SCN[scene].hint(P):null;")
# ===== home menu
cut("/* 首頁三個圓窗","const homeB=",r'''/* 首頁與遊樂園：三個圓窗。第 0 個最大 */
const spots3=n=>port?[[W*.5,H*.45,min(W*.4,H*.19),n[0]],[W*.265,H*.755,min(W*.215,H*.125),n[1]],[W*.735,H*.755,min(W*.215,H*.125),n[2]]]:[[W*.5,H*.515,min(H*.285,W*.19),n[0]],[W*.15,H*.6,min(H*.215,W*.123),n[1]],[W*.85,H*.6,min(H*.215,W*.123),n[2]]];
const homeSpots=()=>spots3(scene==='park'?['爆米花','吹泡泡','放氣球']:['出發！','自己做','遊樂園']);
''')
i=s.index(" [1,2,0].map(i=>[q[i],i]).forEach(");j=s.index(" homeFr().forEach(",i)
s=s[:i]+r''' ring3(q,D.sel,dt,(i,R,u)=>{
   if(i===0){const c=u*.44;cart(R*.3,R*.72,c,{d:T*60,flags:min(5,done)});zoey(R*.3-222*c,R*.72+2*c,c,{push:true,walk:1,ph:T*7})}
   if(i===1){slide(-R*.3,R*.62,u*.68);const n=Math.floor(T/2.4)%LEVELS.length;drawPop(goal(n),R*.44,R*.16+sin(T*2.4)*R*.03,u*.38,.12)}
   if(i===2){for(let k=0;k<3;k++)balloon((k-1)*R*.5,-R*.3+abs(k-1)*R*.2+sin(T*1.6+k)*R*.05,u*.55,k*2+1);for(let k=0;k<5;k++)bubble(-R*.7+k*R*.36,R*.1-((T*.13+sr(k))%1)*R*.9,R*(.08+sr(k)*.07),k);zoey(-R*.3,R*.92,u*.5,{cheer:true,happy:true});cornBox(R*.42,R*.72,u*.62,'plain')}},[['#7fccf0','#ffe9c4','#f3c68a'],['#bfeadf','#fff6d2','#a5d58c'],['#8fd0f2','#ffe7d6','#9fd28a']]);
'''+s[j:]
r("function homeDraw(dt){",r'''function ring3(q,sel,dt,inner,sky){const turn=Math.floor(T/1.7)%3;[1,2,0].forEach(i=>{let[x,Y,R,name]=q[i];if(scene==='home'&&i===0&&SV.cur&&SV.cur.i>0)name='繼續！';const on=i===turn?sin(((T/1.7)%1)*PI):0,pr=sel===i?back(cl(D.st*4))*.12:0,z=1+on*.045+pr;D.st=(D.st||0)+(i?0:dt);
  at(x,Y,z,()=>{const u=R/100;el(0,0,R*(1.15+on*.12),R*(1.15+on*.12),'rgba(255,250,215,'+(.35+on*.4)+')');el(0,R*.05,R*1.06,R*1.06,'rgba(120,60,40,.28)');el(0,0,R*1.06,R*1.06,'#fffaf0');st(INK,3);g.save();el(0,0,R*.96,R*.96);g.clip();g.fillStyle=lg(-R,R*.6,sky[i][0],sky[i][1]);g.fillRect(-R,-R,R*2,R*2);el(R*.55,-R*.55,R*.17,R*.17,'#fff3c4');el(-R*.45,-R*.5,R*.24,R*.08,'rgba(255,255,255,.85)');el(-R*.38,-R*.56,R*.13,R*.09,'rgba(255,255,255,.85)');el(0,R*1.1,R*1.5,R*.62,sky[i][2]);if(i)inner(i,R,u);g.restore();el(0,0,R*.96,R*.96);st(INK,3);if(!i)inner(i,R,u);
   const f=R*(i?.3:.235);g.font=f+'px Huninn,"PingFang TC",ui-rounded,sans-serif';g.textAlign='center';g.textBaseline='middle';const tw=g.measureText(name).width+f*1.1;rr(-tw/2,R*.84,tw,f*1.55,f*.75,['#f2867c','#6fb68f','#8878c9'][i]);st(INK,3);g.fillStyle='#fffaf0';g.fillText(name,0,R*.84+f*.8)})})}
function homeDraw(dt){''')
r("en(['go','make','lantern'][b]);later(.8,()=>b===0?goNext():b===1?go('free'):go('party',false))","en(['go','make','park'][b]);later(.8,()=>b===0?goNext():b===1?go('free'):go('park'))")
# keep a tiny debug handle for automated tests
r("window.__g={","window.__g={spd(n){SPD=n},LEVELS,FL,SCN,MACH,TOP,goal,AN,PAL,DECO,PATH,DISH,LAND,TOOLK,GEST,SURP,SONG,ISLE,get D(){return D},")
s=s.replace("放天燈會數","放氣球會說顏色")
r("function save(){SV.done=done;","function save(){try{const q=JSON.parse(localStorage.getItem('zoey.save')||'null');if(okSave(q)&&+q.done>done){done=cl(+q.done,0,LEVELS.length);LOOK={...q.look,...LOOK}}}catch(e){}SV.done=done;")
r("if(!best)return;en(k==='batter'","if(best&&m.held===best&&best.auto>0&&(best.k==='sauce'||best.k==='shake')){best.auto=min(.98,best.auto+.06);m.need+=.05;S.tick();return}if(!best)return;en(k==='batter'")
r("if(rnd()<dt*9)S.glug()}else t.lx=null}","if(rnd()<dt*9)S.glug()}else{t.lx=null;if(t.auto)m.need+=dt*.2}}")
r("else if(k==='hot'){p.hf=t.f;p.hot=","else if(LAND[k]){m.jp=(m.jp||0)+dt*1.5;if(m.jp>=1){m.jp=0;m.jn=(m.jn||0)+1;LAND[k](p,{f:t.f,n:m.jn-1},m);m.held=null;S.plop();en(t.f,.2);full=m.jn>=need(k)}}else if(k==='hot'){p.hf=t.f;p.hot=")
r("need:0,cnt:0,held:null,tools:[]","need:0,cnt:0,jn:0,jp:0,held:null,tools:[]")
r('<script src="voice.js"></script>\n<script src="voice-zh.js"></script>\n','')
r("async function loadVoice(){for(const k in window.VOICE||{})try{const b=atob(VOICE[k].split(',')[1]),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);VB[k]=await new Promise((y,n)=>{const q=ac.decodeAudioData(u.buffer,y,n);q&&q.catch&&q.catch(()=>{})})}catch(e){}}",
"""/* 語音分島下載：畫面先出來，正在玩的島優先，其餘在背景慢慢下載 */
window.VOICE={};window.VZH={};const VS={};let vBusy=false,vWant=[];
window.VADD=(e,z,b)=>{Object.assign(VOICE,e);Object.assign(VZH,z);VS[b]=2};
function vNext(){if(vBusy)return;const N=Math.ceil(LEVELS.length/5);let b=vWant.find(q=>!VS[q]);if(b===undefined)for(let q=0;q<=N;q++)if(!VS[q]){b=q;break}if(b===undefined){window.__vall=1;return}vBusy=true;VS[b]=1;const s=document.createElement('script'),end=ok=>{vBusy=false;if(!ok){VS[b]=0;return setTimeout(vNext,3000)}vNext()};s.src='v'+String(b).padStart(2,'0')+'.js';s.onload=()=>end(1);s.onerror=()=>{s.remove();end(0)};document.head.appendChild(s)}
function vFor(lv){const b=Math.floor(lv/5)+1;vWant=[0,b,Math.min(b+1,Math.ceil(LEVELS.length/5))];vNext()}
async function decE(k){const b=atob(VOICE[k].split(',')[1]),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return VB[k]=await new Promise((y,n)=>{const q=ac.decodeAudioData(u.buffer,y,n);q&&q.catch&&q.catch(()=>{})})}
async function loadVoice(){for(const k of ['n1','n2','n3','bell','good','berry','milk','choco','mango','go','yum','feed'])try{if(VOICE[k]&&!VB[k])await decE(k)}catch(e){}}""")
r("if(!VB[k]){if(T-enT>.01&&!en.w){en.w=1;setTimeout(()=>{en.w=0;if(VB[k])en(k)},350)}return}","if(!VB[k]){const t0=T;en.w=k;if(VOICE[k])decE(k).then(()=>{if(en.w===k&&T-t0<.8)en(k)}).catch(()=>{});return}en.w=0;")
r("const v=window.VZH&&VZH[t];if(!v)return null;","const v=window.VZH&&VZH[t];if(!v)return null;const K=Object.keys(ZB);if(K.length>24)delete ZB[K[0]];")
r("if(!b){(window.__miss","if(!b){if(window.__vall)(window.__miss")
r("function enter(s,a){scene=s;","function enter(s,a){if((s==='walk'||s==='make')&&a>=0)vFor(a);else vNext();rimT=performance.now()+400;scene=s;")
# MAPFLOW: home -> map -> level -> clear -> (bonus) -> map
r("later(.8,()=>b===0?goNext():","later(.8,()=>b===0?go('map'):")
r("q===1?go('bub',w.lv+1):q===3?go('corn',w.lv+1):go('walk',w.lv+1)}","q===1?go('bub',w.lv+1):q===3?go('corn',w.lv+1):go('map',{auto:w.lv+1})}")
r("(D.isl+1)*5<LEVELS.length?go('walk',(D.isl+1)*5):go('home')","(D.isl+1)*5<LEVELS.length?go('map',{auto:(D.isl+1)*5}):go('map')")
r("if(tr)return;puff(x,y,5,","if(tr)return;btnDraw.on=btnHit();if(btnDraw.on)return;puff(x,y,5,")
r("ptr.down=false;if(held){held.t=9;held=null}if(tr)return;","ptr.down=false;if(held){held.t=9;held=null}if(btnDraw.on){const k=btnDraw.on;btnDraw.on=null;if(!tr&&btnHit()===k)btnGo(k);return}if(tr)return;")
r("ptr.mv+=d;ptr.sp=","ptr.mv+=d;if(btnDraw.on)return;ptr.sp=")
r("praiseDraw(dt);hand(dt);","praiseDraw(dt);if(!tr)btnDraw();hand(dt);")
r("if(!tr)btnDraw();hand(dt);","if(!tr){if(scene==='clear'&&D.t>.5||scene==='gala'&&D.st==='open'||scene==='gem'&&D.f)ticket();btnDraw()}hand(dt);")
r("if(w.lv%5===4)","if(w.lv%5===4)",False)
# HOMEBTN
r("if(m.free)bell(max(46,W*.055),max(84,H*.12),1.35);","")
r("const bellHit=()=>ptr.x<max(96,W*.13)&&ptr.y<max(130,H*.17);","const bellHit=()=>false;")
# PRINCESS
r("function zoey(x,y,s,o={}){","function zoey(x,y,s,o={}){const W2=wearing(o);if(W2)return zoeyGown(x,y,s,o,W2);")
r("part('htailN',54,341,110,21,ta);pic('hhead',0,0);return}","part('htailN',54,341,110,21,ta);pic('hhead',0,0);if(o.crown)at(226,26,1.95,()=>CR[o.crown].draw(),.03);return}")
r("part('tailN',66,458,108-0,10,ta);pic('head',0,0);","part('tailN',66,458,108-0,10,ta);pic('head',0,0);if(o.crown)at(292,40,2.8,()=>CR[o.crown].draw(),-.02);")
r("if(p.k==='heart')at(p.x,p.y,1,()=>heart(p.s,p.c),sin(p.r+T*3)*.4);","if(p.k==='heart')at(p.x,p.y,1,()=>heart(p.s,p.c),sin(p.r+T*3)*.4);\n else if(p.k==='star')at(p.x,p.y,1,()=>star(p.s*1.3,p.c),p.r+T*3);\n else if(p.k==='flo')at(p.x,p.y,1,()=>{for(let i=0;i<5;i++){g.rotate(PI*.4);el(0,-p.s*.62,p.s*.44,p.s*.55,p.c)}el(0,0,p.s*.36,p.s*.36,'#ffd34d')},p.r+T*2);")
r("done=SV.done;LOOK=SV.look}","done=SV.done;LOOK=SV.look;PX=okPx(q.px);upPx(q.px)}")
r("LOOK={...q.look,...LOOK}}}catch(e){}SV.done=done;","LOOK={...q.look,...LOOK}}if(q&&q.px)mixPx(q.px)}catch(e){}SV.px=outPx();SV.done=done;")
r("done=max(done,+q.done||0);LOOK={...q.look,...LOOK}}try{","done=max(done,+q.done||0);LOOK={...q.look,...LOOK};mixPx(q.px)}try{")
r("else if(+q.done>done){done=+q.done}DB=db;","else{if(+q.done>done)done=+q.done;mixPx(q.px)}DB=db;")
r("later(2.6,()=>go('bridge',i))","later(2.6,()=>go('gem',i))")
r("q===4?go('party',{isl:Math.floor(w.lv/5)})","q===4?go(WEAR[Math.floor(w.lv/5)]?'gala':'party',{isl:Math.floor(w.lv/5)})")
r("puff(x,y,5,['#fff','#ffe39a'],{v:110,g:0,l:.5,s:5});","PX.o&&SCN[scene]!==SCN.gala?magic(x,y,5,130):puff(x,y,5,['#fff','#ffe39a'],{v:110,g:0,l:.5,s:5});")
r(" bun:_('E:2"," lav:_('C G G G F:.5 E:.5 D:.5 C:.5 C A A A:3 C G G G F:.5 E:.5 D:.5 C:.5 F E D C:3'),\n bun:_('E:2")
r("if(beat%2<.02||beat%2>1.98){","const BM=n==='lav'?3:2,q3=beat%BM;if(q3<.02||q3>BM-.02){")
r("bt*.8,.016,'triangle',0,nextT+bt,mus)}","bt*.8,.016,'triangle',0,nextT+bt,mus);if(BM>2)for(const k of[1,2])tone(261.63*2**(c[k]/12),bt*.8,.014,'triangle',0,nextT+bt*2,mus)}")
r("spd(n){SPD=n},","spd(n){SPD=n},gown:gowned,go:n=>GO[n],get px(){return PX},set px(v){PX=okPx(v)},")
# LOOP: injured animals -> ice cream -> home -> clinic -> ball -> next island
# faces: one eye shut (sand), worried brows, a small frown
r("function eye(x,y,r,o,white=true){if(o.happy){","function eye(x,y,r,o,white=true){if(o.sad&&!o.happy){const k=x<0?-1:1;ln([[x-k*r*.85,y-r*1.95],[x+k*r*.75,y-r*1.4]],o.ec||INK,r*.3)}if(o.wink&&x*o.wink>0&&!o.happy){g.beginPath();g.arc(x,y-r*.35,r*.85,PI*.14,PI*.86);st(o.ec||INK,r*.32);for(const k of[-1,1])ln([[x+k*r*.72,y+r*.12],[x+k*r*1.15,y+r*.42]],o.ec||INK,r*.22);return}if(o.happy){")
r("else{g.beginPath();g.moveTo(x-w*.8,y);g.quadraticCurveTo(x,y+w*.8,x+w*.8,y);st(INK,2.6)}}","else if(o.sad){g.beginPath();g.moveTo(x-w*.66,y+w*.5);g.quadraticCurveTo(x,y-w*.35,x+w*.66,y+w*.5);st(INK,2.6)}else{g.beginPath();g.moveTo(x-w*.8,y);g.quadraticCurveTo(x,y+w*.8,x+w*.8,y);st(INK,2.6)}}")
r("function animal(k,x,y,s,o={}){","const anD=(k,o)=>{if(k==='bird'&&!o.ec)o.ec='#ffd34d';AN[k](o);if((o.ow||o.mk)&&o.roll===undefined)owDraw(k,o.ow,o.mk||{},o)};\nfunction animal(k,x,y,s,o={}){")
r("g.translate(0,70);AN[k](o2)}","g.translate(0,70);anD(k,o2)}")
r("()=>AN[k](o2),rot,s*sq*sy)}","()=>anD(k,o2),rot,s*sq*sy)}")
r("if(!o.happy&&!o.blink){el(k*24,-148,15,16)","if(!o.happy&&!o.blink&&!(o.wink&&k*o.wink>0)){el(k*24,-148,15,16)")
# state
r("SV.cur.i>0?SV.cur.lv:done<LEVELS.length?done:(SV.last+1)%LEVELS.length","SV.cur.i>0?SV.cur.lv:PX.t<2?0:runNext()>=0?runNext():done<LEVELS.length?done:lowRd()*5")
r("scene=s;held=null;","scene=s;if((s==='walk'||s==='make')&&a>=0)wearRun(a);held=null;")
r(" home(){D={st:0}},"," home(){D={st:0,fr:pickFr(),fx:{}};later(.9,()=>{if(ballOf()>=0)say('城堡亮起來了！來跳舞！');else if(fullWait())say('動物們在等小羽醫生！')})},")
r(" bridge(isl){D={t:0,isl:isl||0};later(.8,()=>say('下一站，'+"," bridge(a){const o=a&&typeof a==='object'?a:{isl:a||0};D={t:0,isl:o.isl,home:o.home};if(o.home){later(.8,()=>say('大家都吃飽了！回家看醫生！'));return}PX.nx=-1;later(.8,()=>say('下一站，'+")
r("SV.cur=null;SV.last=m.lv;save()","SV.cur=null;SV.last=m.lv;fedLv(m.lv);save()")
# the hurt animal while walking, waiting for its ice cream, and afterwards
r("if(w.st==='come'&&w.t>1.5)go('make',w.lv)","if(w.st==='come'&&w.t>(owA(w.lv).ow?3.1:1.5))go('make',w.lv)")
r("S.bell();en(LEVELS[D.lv].a)}\nfunction walkDraw","S.bell();en(LEVELS[D.lv].a);const q=owA(D.lv).ow;if(q)later(1,()=>owSay[q](LEVELS[D.lv].a))}\nfunction walkDraw")
r("ask:w.st!=='go',happy:w.st==='come'});\n const fr=LEVELS.slice(w.lv-w.lv%5,w.lv);","ask:w.st!=='go',happy:w.st==='come'&&!hurt.ow||w.st==='come'&&w.t>2.2,...hurt});\n const fr=fellow(w.lv);")
r("const ax=cx+(1150-w.x+","const hurt=owA(w.lv,1);const ax=cx+(1150-w.x+")
r("animal(f.a,cx-(320+i*92)*s,y+(i%2?16:2)*s,s*.7,{hop:mv})","animal(LEVELS[f].a,cx-(320+i*92)*s,y+(i%2?16:2)*s,s*.7,{hop:mv,...owA(f)})")
r("animal(f.a,cx+(40-i*108)*s,y+(138+(i%2)*26)*s,s*.74,{hop:mv})","animal(LEVELS[f].a,cx+(40-i*108)*s,y+(138+(i%2)*26)*s,s*.74,{hop:mv,...owA(f)})")
r("cart(cx,y+8*s,s,{d:w.x,flags:w.lv%5})","cart(cx,y+8*s,s,{d:w.x,flags:fr.length})")
r("animal(m.L.a,L.ax-sh,L.ay,L.as,{","animal(m.L.a,L.ax-sh,L.ay,L.as,{...owA(m.lv),")
r("animal(l.a,cx+(port?150:285)*s,y,s*q*1.02,{happy:1,hop:1})","animal(l.a,cx+(port?150:285)*s,y,s*q*1.02,{happy:1,hop:1,...owA(w.lv)})")
r("{const q=w.lv%5;q===4?go(WEAR[Math.floor(w.lv/5)]?'gala':'party',{isl:Math.floor(w.lv/5)}):q===1?go('bub',w.lv+1):q===3?go('corn',w.lv+1):go('map',{auto:w.lv+1})}","afterClear(w.lv)")
r("function bridgeUpd(dt){D.t+=dt;","function bridgeUpd(dt){D.t+=dt;if(D.home){if(D.t>8)go('home');return}")
r("at(ix,iy,s*(port?.86:1.15),()=>{if(w.isl>0)return","at(ix,iy,s*(port?.86:1.15),()=>{if(w.home)return homeA();if(w.isl>0)return")
r("(x,y)=>animal(l.a,x,y,z*.74,{hop:1})","(x,y)=>animal(l.a,x,y,z*.74,{hop:1,...(w.home?owA(w.isl*5+i):{})})")
# home screen lives in castle.js
cut("const homeSpots=()=>spots3(","function slide(","const fellow=lv=>{const R=runOf(lv),b=isl(lv)*5;return R?R.f.map((x,i)=>x?b+i:-1).filter(i=>i>=0&&i!==lv):[0,1,2,3,4].map(i=>b+i).filter(i=>i<lv)};\n")
cut("function homeDraw(dt){","function homeDown(){","")
cut("function homeUp(){","function walkUpd(","")
r("const turn=Math.floor(T/1.7)%3;[1,2,0].forEach(i=>{let[x,Y,R,name]=q[i];","const N4=q.length>3,turn=Math.floor(T/1.7)%q.length;(N4?[0,1,2,3]:[1,2,0]).forEach(i=>{let[x,Y,R,name]=q[i];")
r("if(i)inner(i,R,u);g.restore();el(0,0,R*.96,R*.96);st(INK,3);if(!i)inner(i,R,u);","if(i||N4||scene!=='home')inner(i,R,u);g.restore();el(0,0,R*.96,R*.96);st(INK,3);if(!i&&!N4&&scene==='home')inner(i,R,u);")
r("const f=R*(i?.3:.235);","const f=R*(i||N4?.3:.235);")
r("['#f2867c','#6fb68f','#8878c9'][i]);st(INK,3);g.fillStyle='#fffaf0';g.fillText(name","(scene==='home'?['#f2867c','#c884c9','#6fb68f']:['#f2867c','#6fb68f','#8878c9','#e8a13d'])[i]);st(INK,3);g.fillStyle='#fffaf0';g.fillText(name")
r("if(scene==='home'){if(D.sel!==undefined)return null;const c=homeSpots()[Math.floor(T/1.7)%3];return P(c[0]+c[2]*.62,c[1]+c[2]*.1)}","if(scene==='home')return homeHint(P);")
r("lim=scene==='home'?2:","lim=SCN[scene]&&SCN[scene].lim?SCN[scene].lim():scene==='home'?(waitQ().length||ballOf()>=0?1.6:2.4):")
# clinic / castle speech is its own download (chunk 21)
r("const N=Math.ceil(LEVELS.length/5);let b=vWant","const N=Math.ceil(LEVELS.length/5)+1;let b=vWant")
r("Math.min(b+1,Math.ceil(LEVELS.length/5))];vNext()}","Math.min(b+1,Math.ceil(LEVELS.length/5)),Math.ceil(LEVELS.length/5)+1];vNext()}")
r("vWant=[];\nwindow.VADD","vWant=[0,Math.ceil(LEVELS.length/5)+1];\nwindow.VADD",False)
r("get px(){return PX},","get px(){return PX},px0:()=>okPx({}),save,homeFr,waitQ,")
r("vFor(a);else vNext();","vFor(a);else{if(['clinic','castle','garden','closet','gala','dress','tale'].includes(s))vWant=[Math.ceil(LEVELS.length/5)+1,0];vNext()}")
# a finger that went down during a transition (or on the previous screen) must not count as a tap on the new one
r("Object.assign(ptr,{x,y,down:true,id,t:0,mv:0,","Object.assign(ptr,{x,y,down:true,sc:tr?'':scene,id,t:0,mv:0,")
r("btnGo(k);return}if(tr)return;if(SCN[scene]&&SCN[scene].up)","btnGo(k);return}if(tr||ptr.sc!==scene)return;if(SCN[scene]&&SCN[scene].up)")
# GEO: where are an animal's eyes, head, hands? recorded by drawing it once off screen
r("function blob(x,y,rx,ry,c,d,r=0){","let REC=null;const recP=(x,y,rx,ry)=>{const m=g.getTransform(),k=Math.hypot(m.a,m.b);return[m.a*x+m.c*y+m.e,m.b*x+m.d*y+m.f,rx*k,ry*Math.hypot(m.c,m.d)]};\nfunction blob(x,y,rx,ry,c,d,r=0){")
r("function eye(x,y,r,o,white=true){","function eye(x,y,r,o,white=true){if(REC)REC.e.push(recP(x,y,r,r));")
r("function blob(x,y,rx,ry,c,d,r=0){","function blob(x,y,rx,ry,c,d,r=0){if(REC)REC.b.push(recP(x,y,rx,ry));")
r("if(c[0]==='r'&&c.endsWith(',0)'))return;","if(c[0]==='r'&&c.endsWith(',0)'))return;if(REC)REC.p=1;")
r("const db=await claude.use('db');if(!db)return;","const u=await claude.use('user');if(!u||!await u.isOwner())return;const db=await claude.use('db');if(!db)return;")      # no sign-in bar for visitors
# canvas size: measure the canvas itself (a home-screen app on iPad can report a wrong innerHeight), and look again after turning the iPad
r("W=innerWidth;H=innerHeight;cv.width=W*d;","W=cv.clientWidth||innerWidth;H=cv.clientHeight||innerHeight;cvY=cv.offsetTop||0;rimT=performance.now()+300;SAT=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--sat'))||0;cv.width=W*d;")
r("addEventListener('resize',size);size();","addEventListener('resize',size);for(const n of['orientationchange','pageshow'])addEventListener(n,()=>{setTimeout(size,120);setTimeout(size,700)});size();")
r("function size(){","let SAT=0,cvY=0,rimT=1; /* SAT 上方被狀態列蓋住的高度；cvY 畫布從哪裡開始（主畫面圖示版從狀態列下面開始畫，所以 SAT 是 0） */\nfunction size(){")
# SAVES: rules that every later version must keep (see the comment in the page); samples of old saves live in tests/saves
r("function take(q){SV={done:","""/* ---------- 存檔規則（改版一定要遵守）----------
 1. 欄位只能增加，不能改名、改意思或刪掉；不認得的欄位原樣留著，退回舊版也不會掉
 2. 每個版本的存檔樣本放在 tests/saves，上線前每一份都要讀得回來
 3. 每次打開先把上次的存檔留一份（zoey.b0 最新，共三份；換版本時一定留），主存檔讀不到就用最新的備份 */
const VER=/*@VER@*/0,SK='zoey.save',BK=['zoey.b0','zoey.b1','zoey.b2'];let XT={},XP={};
const rdS=k=>{try{const q=JSON.parse(localStorage.getItem(k)||'null');return okSave(q)?q:null}catch(e){return null}};
const keepX=q=>{for(const k in q)if(!(k in SV)&&k!=='px'&&k!=='ver')XT[k]=q[k];const o=outPx();if(q.px&&typeof q.px==='object')for(const k in q.px)if(!(k in o))XP[k]=q.px[k]};
function bakup(q){try{const b=rdS(BK[0]),A=JSON.stringify(q);if(b&&(JSON.stringify(b)===A||(b.ver||0)===(q.ver||0)&&(q.ver||0)===VER&&(+q.t||0)-(+b.t||0)<144e5))return;for(let i=2;i>0;i--){const v=localStorage.getItem(BK[i-1]);if(v)localStorage.setItem(BK[i],v)}localStorage.setItem(BK[0],A)}catch(e){}}
function take(q){SV={done:""")
r("PX=okPx(q.px);upPx(q.px)}","PX=okPx(q.px);upPx(q.px);keepX(q)}")
r("try{const q=JSON.parse(localStorage.getItem('zoey.save')||'null');if(okSave(q))take(q);else take(","try{let q=rdS(SK);if(q)bakup(q);else q=BK.map(rdS).filter(x=>x).sort((a,b)=>(+b.t||0)-(+a.t||0))[0];if(q)take(q);else take(")
r("SV.px=outPx();SV.done=done;SV.look=LOOK;SV.t=Date.now();const j=JSON.stringify(SV);","SV.px={...XP,...outPx()};SV.done=done;SV.look=LOOK;SV.t=Date.now();SV.ver=VER;const j=JSON.stringify({...XT,...SV});")
r("const j=JSON.stringify({...XT,...SV});try{localStorage.setItem('zoey.save',j)}catch(e){}","const j=JSON.stringify({...XT,...SV});try{localStorage.setItem('zoey.save',j)}catch(e){}try{ckPut()}catch(e){}")
r("set(JSON.parse(JSON.stringify(SV)))","set(JSON.parse(JSON.stringify({...XT,...SV})))")
r("const nextLv=()=>","""/* 搬家連結：網址帶 ?s=（存檔的 base64url）就併進來，只併一次 */
try{const h=/[?#&]s=([\\w-]+)/.exec(location.search+location.hash);if(h&&localStorage.getItem('zoey.imp')!==h[1].slice(0,60)){const q=JSON.parse(decodeURIComponent(escape(atob(h[1].replace(/-/g,'+').replace(/_/g,'/')))));if(okSave(q)){if(rdS(SK)){done=max(done,cl(+q.done,0,LEVELS.length));LOOK={...q.look,...LOOK};mixPx(q.px)}else take(q);save();localStorage.setItem('zoey.imp',h[1].slice(0,60))}}}catch(e){}
const nextLv=()=>""")
r("s.src='v'+String(b).padStart(2,'0')+'.js';","s.src=U('v'+String(b).padStart(2,'0')+'.js');")
r("'use strict';\n{\n","'use strict';\n{\n/* 獨立網站版在檔名後面加內容指紋，改版時只重抓有變的檔案 */\nconst U=f=>f+(window.HV&&HV[f]?'?'+HV[f]:'');\n")
# ---------- v111: small hands, whole sentences, never stuck ----------
r("function en(k,gap=1.4){zhStop();say.n=(say.n||0)+1;if(!ac||mute||!k||(k===enL&&T-enT<gap))return;","""/* 說話排隊：旁白會講完，不會被下一次點擊切掉。旁白進行中點到的英文只留最後一個，講完再說；
 新旁白等前一句講完（還剩太久才切掉），同時只留最新的一句 */
const SQ={end:0,zh:null,zt:0,en:null,et:0,load:0},acT=()=>ac?ac.currentTime:0;
function en(k,gap=1.4){if(!ac||mute||!k||(k===enL&&T-enT<gap))return;if(SQ.zh||SQ.load||acT()<SQ.end){SQ.en=k;SQ.et=T;return}enNow(k)}
function speechTick(){if(!ac||mute){SQ.zh=SQ.en=null;return}if(SQ.load)return;const c=acT();
 if(SQ.zh){if(T-SQ.zt>4){SQ.zh=null;return}if(SQ.end-c>1.8){zhStop();SQ.end=0}if(c<SQ.end||(en.end||0)>T)return;const t=SQ.zh;SQ.zh=null;SQ.load=1;
  zhBuf(t).then(b=>{SQ.load=0;if(mute)return;if(!b){if(window.__vall)(window.__miss=window.__miss||[]).push(t);return}const o=ac.createBufferSource(),q=ac.createGain();o.buffer=b;q.gain.value=1.25;o.connect(q).connect(mg);o.start();zhSrc=o;SQ.end=acT()+b.duration+.1;duck(b.duration)}).catch(()=>{SQ.load=0});return}
 if(SQ.en&&c>=SQ.end){const k=SQ.en;SQ.en=null;if(T-SQ.et<2.6)enNow(k)}}
function enNow(k){""")
i=s.index("function say(t){zhStop();");j=s.index("document.addEventListener('visibilitychange'",i)
s=s[:i]+"function say(t){if(mute||!ac)return;SQ.zh=t;SQ.zt=T}\n"+s[j:]
r("if(en.w===k&&T-t0<.8)en(k)","if(en.w===k&&T-t0<.8)en(k,0)")
r("{const k=btnDraw.on;btnDraw.on=null;if(!tr&&btnHit()===k)btnGo(k);return}","{const k=btnDraw.on,hit=btnHit()===k;btnDraw.on=null;if(!tr&&hit)btnGo(k);return}")
# on a narrow phone the thought bubble makes room for the bigger buttons
r("L.bub=[W*.47,H*.1,min(W/390,H/800)]","L.bub=[W*(W<500?.55:.47),H*.1,min(W/390,H/800)]")
# pouring: the stream ends on the liquid or on the food, not at one fixed height behind it
r("const h=m.held;if(h&&h.k==='jug'&&h.r<-.85){const y0=Y-spoutY()*u,y1=k==='batter'?","const h=m.held;if(h&&h.k==='jug'&&h.r<-.85){const fy=k==='batter'?undefined:FALL[m.L.type],y0=Y-spoutY()*u,y1=fy!==undefined?Y+max(16-spoutY(),typeof fy==='function'?fy(p):fy)*u:k==='batter'?")
r("const spoutY=()=>","""/* 倒下去的那一道落在哪裡（冰品座標）：杯子落在液面，實心的落在表面 */
const nL=a=>(a||[]).length,lvl=(a,b)=>p=>mix(a,b,p.hot||0),FALL={soda:lvl(130,-36),date:lvl(130,-56),float:lvl(130,-56),mint:lvl(130,-62),bagt:lvl(110,-58),slidec:lvl(130,-70),milkb:p=>min(p.mk?40:124,mix(126,-70,p.hot||0)),lassi:p=>p.hot?mix(60,-62,p.hot):p.yg?40:120,slush:-80,trif:-14,
 rock:p=>84-46*nL(p.lr),aur:p=>nL(p.lr)?128-58*nL(p.lr):120,jelly:p=>nL(p.lr)?190-62*nL(p.lr):166,mum:p=>nL(p.lr)?102-112*nL(p.lr):88,sandg:p=>121-46*nL(p.sd),pav2:p=>nL(p.lr)?-6:70,tailc:48,fishp:-6,
 chur:-126,fanp:-50,crep:60,eclair:-36,coins:45,lotus:-52,cotton:52,soft:p=>p.sw3?p.sw3.length>2?-152:[-10,-70,-112][p.sw3.length]:-10,carpet:8,coil:p=>nL(p.cl3)?86-60*nL(p.cl3):78,holi:-86,poncho:-97,corni:-119,picar:-46,butt:-50,cake100:-80};
const spoutY=()=>""")
# several fingers or a palm on the screen
i=s.index("cv.addEventListener('pointerdown',e=>{");j=s.index("for(const n of['touchstart','touchmove'",i)
s=s[:i]+"""/* 好幾根手指（或手掌）一起放在螢幕上：正在拖的那一根不會被打斷；它停住時，新點的或另一根在動的手指才接手 */
const evY=e=>e.clientY-cvY,PT=new Map(),busy=()=>ptr.down&&PT.has(ptr.id)&&ptr.mv>12&&T-(ptr.lm||-9)<.35;
cv.addEventListener('pointerdown',e=>{e.preventDefault();try{cv.setPointerCapture(e.pointerId)}catch(_){}PT.set(e.pointerId,[e.clientX,evY(e)]);if(busy())return;if(ptr.down)up();down(e.clientX,evY(e),e.pointerId)});
cv.addEventListener('pointermove',e=>{const q=PT.get(e.pointerId);if(!q||ptr.down&&e.pointerId===ptr.id){if(!ptr.down||e.pointerId===ptr.id)move(e.clientX,evY(e));if(q){q[0]=e.clientX;q[1]=evY(e)}return}
 if(Math.hypot(e.clientX-q[0],evY(e)-q[1])>24&&!busy()&&(!ptr.down||T-(ptr.lm||-9)>.35)){q[0]=e.clientX;q[1]=evY(e);if(ptr.down)up();down(e.clientX,evY(e),e.pointerId)}});
for(const n of['pointerup','pointercancel'])cv.addEventListener(n,e=>{PT.delete(e.pointerId);if(e.pointerId===ptr.id)up()});
"""+s[j:]
r("ptr.x=x;ptr.y=y;ptr.t=0;if(!ptr.down)return;ptr.mv+=d;","ptr.x=x;ptr.y=y;ptr.t=0;if(!ptr.down)return;ptr.mv+=d;if(d>1)ptr.lm=T;")
r("Object.assign(ptr,{x,y,down:true,","Object.assign(ptr,{x,y,down:true,lm:T,")
# a mistake in one picture must not freeze the game: keep drawing, and go home if it keeps failing
r("function frame(ms){const dt=","""function frame(ms){requestAnimationFrame(frame);try{frame1(ms);oops.n=0}catch(e){oops(e)}}
/* 畫面出錯也不會卡住：先把畫布重設再畫，連續出錯就存檔回首頁，還是不行就重新載入一次 */
function oops(e){console.error(e);oops.n=(oops.n||0)+1;g=main;size();ps=[];if(oops.n<9)return;oops.n=0;oops.k=(oops.k||0)+1;tr=null;speakQ=[];held=null;btnDraw.on=null;ptr.down=false;try{SV.cur=null;save()}catch(x){}try{if(oops.k>3&&!sessionStorage.getItem('zoey.r')){sessionStorage.setItem('zoey.r',1);location.reload();return}}catch(x){}try{enter('home')}catch(x){}}
/* iPadOS 26 的主畫面版：狀態列那一條、最底下網頁畫不到的那一條，都跟著場景換顏色。
 WebKit 看到上緣有一塊「固定、滿版、不透明」的元素，就用它的底色填狀態列，不會再把畫面糊掉（.rim，寫在 web.py） */
const rimC=document.createElement('canvas');rimC.width=16;rimC.height=2;
function rim(){const L=document.querySelectorAll('.rim');if(!L.length)return;try{const x=rimC.getContext('2d',{willReadFrequently:true});x.drawImage(cv,0,3,cv.width,2,0,0,16,1);x.drawImage(cv,0,cv.height-4,cv.width,2,0,1,16,1);const d=x.getImageData(0,0,16,2).data,c=j=>'rgb('+[0,1,2].map(k=>{let v=0;for(let i=0;i<16;i++)v+=d[(j*16+i)*4+k];return Math.round(v/16)})+')',top=scene==='make'||scene==='free'?'#f2867c':c(0);
 for(const e of L)e.style.backgroundColor=top;document.documentElement.style.backgroundColor=document.body.style.backgroundColor=c(1)}catch(e){}}
function frame1(ms){speechTick();if(rimT&&!tr&&ms>rimT){rimT=0;rim()}const dt=""")
r(" requestAnimationFrame(frame)}\n","}\n")
r("window.__g={spd(n){SPD=n},","window.__g={spd(n){SPD=n},btns:()=>btns(),")
open('base.html','w').write(s);print(len(s))
