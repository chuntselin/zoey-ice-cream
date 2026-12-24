/* ========== 遊樂園：爆米花機、泡泡園地、放氣球 ==========
 過關後也會路過：每座島第 2 關後是泡泡園地、第 4 關後是爆米花機、第 5 關後放氣球慶祝 */
const goHome=()=>{S.bell();en('bell');bellA=1;go(D.next!==undefined?'walk':D.up||'home',D.next)};
const bellXY=()=>[max(46,W*.055),max(84,H*.12)];
const inBell=()=>bellHit();
SCN.park={song:'lou',init(){D={st:0};later(.6,()=>say('想玩什麼呢？'))},
 draw(dt){const s=wS(),y=port?H*.6:H*.8;scenery('garden',60,y,s);g.fillStyle='rgba(255,250,225,.22)';g.fillRect(0,0,W,H);
  ring3(homeSpots(),D.sel,dt,(i,R,u)=>{
   if(i===0){const n=Math.floor(T/2.4)%LEVELS.length;zoey(-R*.48,R*.86,u*.56,{cheer:true,happy:true});drawPop(goal(n),R*.34,R*.12+sin(T*2.4)*R*.03,u*.46,.12)}
   if(i===1)cornMachine(0,R*.84,u*.36,null);
   if(i===2){for(let k=0;k<9;k++)bubble(-R*.7+sr(k)*R*1.4,R*.8-((T*.12+sr(k+5))%1)*R*1.7,R*(.09+sr(k+2)*.12),k);wand(R*.35,R*.35,u*.8,-.4)}
   if(i===3)for(let k=0;k<4;k++)balloon((k-1.5)*R*.44,(k%2?-.1:-.34)*R+sin(T*1.5+k)*R*.05,u*.62,k+2)},[['#ffd0dc','#fff3e0','#f3c68a'],['#ffc9b8','#fff1d6','#f3c68a'],['#a9e2ea','#eafbe8','#9fd28a'],['#8fd0f2','#ffe7d6','#a5d58c']])},
 down(){},up(){if(D.sel!==undefined)return;const q=homeSpots();let b=0,bd=1e9;q.forEach((c,i)=>{const d=Math.hypot(ptr.x-c[0],ptr.y-c[1])/c[2];if(d<bd){bd=d;b=i}});if(bd>1.35)return;D.sel=b;D.st=0;S.pop();party(q[b][0],q[b][1],16);en(['make','popcorn','bubble','balloonw'][b]);later(.8,()=>go(['free','corn','bub','ball'][b]))},
 hint(P){if(D.sel!==undefined)return null;const c=homeSpots()[Math.floor(T/1.7)%4];return P(c[0]+c[2]*.62,c[1]+c[2]*.1)}};
PAL.garden={sky:['#8ed3f0','#d6f3ec','#fff6d6'],far:'#b5dfa8',mid:'#8fca7c',gr:'#9ed07e',top:'#bfe39a'};
DECO.garden={f:i=>hill('garden',110)(i),m(i){pa('#8fca7c',()=>{g.moveTo(-10,10);g.quadraticCurveTo(100,-60-sr(i)*36,214,10)});if(((i%4)+4)%4===1){rr(84,-150,34,150,5,'#fff3dc');st(INK,2);pa('#f2867c',()=>{g.moveTo(74,-146);g.lineTo(101,-182);g.lineTo(128,-146)});st(INK,2);at(101,-146,1,()=>{for(let k=0;k<4;k++){g.rotate(PI/2);pa('#fffaf0',()=>{g.moveTo(-4,0);g.lineTo(-13,-66);g.lineTo(13,-66);g.lineTo(4,0);g.closePath()});st(INK,2)}el(0,0,7,7,'#ffc94a');st(INK,2)},T*.7)}else if(i%2===0){ln([[60,6],[60,-60]],'#9a6b43',11);el(60,-92,46,42,'#6cb765');el(40,-106,26,22,'rgba(255,255,255,.16)');for(let k=0;k<5;k++)el(32+sr(i+k)*58,-118+sr(i+k+7)*50,6,6,'#f7708a')}for(let k=0;k<5;k++){const x=8+k*42,h=16+sr(i*5+k)*12,c=['#f7a0b2','#ffd166','#fff','#a583d6'][(k+i+8)%4];ln([[x,5],[x,-h]],'#5f9a48',3.4);for(let q=0;q<5;q++)el(x+cos(q*1.26)*6,-h+sin(q*1.26)*6,4.6,4.6,c);el(x,-h,4,4,'#ff9f2e')}}};
/* ---------- 氣球 ---------- */
SCN.ball={song:'twinkle',init(next){D={l:[],n:0,off:Math.floor(rnd()*7),t:0,next,a:0};later(.6,()=>say('按住，吹一個大氣球！'))},
 upd(dt){const w=D;w.t+=dt;floatUpd(w,dt);w.a+=dt;if(w.a>2.4&&w.l.length<9){w.a=0;w.off++;w.l.push({x:W*(.1+rnd()*.8),y:H*.96,v:H*.05,r:.6+rnd()*.5,p:rnd()*7,i:w.n+w.off,t:1})}},
 draw(){const s=wS(),y=H*(port?.74:.82);scenery('garden',900,y,s);for(const l of D.l)if(l!==held)balloon(l.x,l.y,l.r*s*.95,l.i);zoey(W*.5,y+18*s,s*1.05,{cheer:true,happy:T%4<2.4});parkCrew(y,s);if(held)balloon(held.x,held.y,held.r*s*.95,held.i);0},
 down(){if(inBell())return goHome();floatDown(D)},hint:P=>P(W*.32,H*.42)};
function parkCrew(y,s,mouths){const c=LEVELS.slice(0,max(3,done)).map(l=>l.a),n=port?4:6,a=[];for(let i=0;i<n;i++)a.push(c[(i*3+1)%c.length]);[...new Set(a)].forEach((k,i,q)=>{const m=q.length,h=Math.ceil(m/2),x=port?W*(i+.5)/m:W*(i<h?.07+i*.11:.93-(m-1-i)*.11);animal(k,x,port?H*(.9+(i%2)*.05):y+(i%2?46:18)*s,s*.72,{hop:.6,happy:(T+i)%5<1.4,...(mouths&&mouths[k]||{})})});return[...new Set(a)]}
/* ---------- 泡泡園地 ---------- */
function bubble(x,y,r,i=0,inner){const w=1+sin(T*3+i)*.035;g.save();g.translate(x,y);g.scale(w,2-w);if(inner)inner(r);const q=g.createRadialGradient(-r*.3,-r*.35,r*.1,0,0,r);q.addColorStop(0,'rgba(255,255,255,.12)');q.addColorStop(.72,'rgba(200,236,255,.16)');q.addColorStop(.9,['rgba(255,190,225,.5)','rgba(180,225,255,.55)','rgba(200,255,220,.5)'][i%3]);q.addColorStop(1,'rgba(150,200,240,.65)');el(0,0,r,r,q);el(0,0,r,r);st('rgba(255,255,255,.9)',max(1.5,r*.05));g.beginPath();g.arc(0,0,r*.76,PI*1.08,PI*1.42);st('rgba(255,255,255,.95)',max(2,r*.13));el(r*.38,r*.42,r*.1,r*.07,'rgba(255,255,255,.8)',-.6);g.restore()}
function wand(x,y,s,a){at(x,y,s,()=>{ln([[0,24],[0,96]],INK,13);ln([[0,24],[0,96]],'#f7a0b2',8);heart(30);st(INK,13);heart(30);st('#f7a0b2',8);g.globalAlpha=.4;heart(26,'#cfeeff');g.globalAlpha=1},a)}
const BFR=['berry','mango','blue','lemon','grape','peach','kiwi','coco'];
SCN.bub={song:'row',init(next){D={b:[],d:[],n:0,t:0,a:0,trail:0,next,fl:{},id:0};later(.6,()=>say('吹泡泡囉！劃一劃，戳一戳！'))},
 add(x,y,r,vx=0,vy=0){const w=D,k=rnd();if(w.b.length>34)w.b.shift();const b={x,y,r,tr:r,vx,vy,p:rnd()*7,i:w.id++,t:0,c:k<.3?['f',BFR[Math.floor(rnd()*BFR.length)]]:k<.62?['a',LEVELS[Math.floor(rnd()*LEVELS.length)].a]:k<.74?['s']:null};w.b.push(b);return b},
 pop(b){const w=D;w.b.splice(w.b.indexOf(b),1);w.n++;tone(500+rnd()*500,.12,.22,'sine',1500);hiss(.05,3000,.12);for(let i=0;i<12;i++){const a=i*PI/6;ps.push({x:b.x+cos(a)*b.r,y:b.y+sin(a)*b.r,vx:cos(a)*110,vy:sin(a)*110,g:220,l:.55,m:.55,s:b.r*.09+2,c:'rgba(225,245,255,.95)',k:'dot',r:0})}
  if(!b.c){en('popw',1.6);return}if(b.c[0]==='s'){en('starw');for(let i=0;i<14;i++)ps.push({x:b.x,y:b.y,vx:(rnd()-.5)*420,vy:-rnd()*360,g:420,l:1.5,m:1.5,s:9+rnd()*7,c:BC[i%7][1],k:'heart',r:rnd()*7});return}en(b.c[1],.2);w.d.push({c:b.c,x:b.x,y:b.y,vy:-60,s:b.r/70,t:0,g:0});if(w.d.length>9)w.d.shift()},
 upd(dt){const w=D,s=wS(),gy=H*(port?.76:.84);w.t+=dt;w.a+=dt;if(w.a>1.1){w.a=0;const b=SCN.bub.add(W*(.12+rnd()*.76),gy-20*s,(26+rnd()*30)*s,(rnd()-.5)*30,-60);b.tr=b.r;b.r*=.3}
  if(w.big){const b=w.big;b.tr=min(135*s,b.tr+dt*78*s);b.x=mix(b.x,ptr.x,.3);b.y=mix(b.y,ptr.y-b.r*.3,.3);if(rnd()<dt*8)tone(240+b.r,.06,.05)}
  for(const b of w.b){b.t+=dt;b.r=mix(b.r,b.tr,1-Math.exp(-6*dt));if(b!==w.big){b.vy=mix(b.vy,-(34+26*(50*s/b.tr))*s,1-Math.exp(-1.2*dt));b.vx=mix(b.vx,sin(T*.9+b.p)*22*s,1-Math.exp(-1.2*dt));b.x+=b.vx*dt;b.y+=b.vy*dt;b.x=cl(b.x,b.r*.6,W-b.r*.6)}}
  for(let i=0;i<w.b.length;i++)for(let j=i+1;j<w.b.length;j++){const a=w.b[i],b=w.b[j],dx=b.x-a.x,dy=b.y-a.y,d=Math.hypot(dx,dy)||1,o=(a.r+b.r)*.94-d;if(o>0){const q=o*.08/d;a.x-=dx*q;a.y-=dy*q;b.x+=dx*q;b.y+=dy*q}}
  w.b=w.b.filter(b=>b.y>-b.r*1.2);for(const d of w.d){d.t+=dt;if(d.y<gy+30*s||d.vy<0){d.vy+=(d.c[0]==='a'?430:900)*dt;d.y+=d.vy*dt;if(d.y>=gy+30*s){d.y=gy+30*s;d.vy*=d.c[0]==='a'?-.25:-.5;if(abs(d.vy)<60)d.vy=0}}}w.d=w.d.filter(d=>d.t<6);
  for(const k in w.fl){w.fl[k]+=dt;if(w.fl[k]>3.4)delete w.fl[k]}
  if(w.next!==undefined&&!w.out&&(w.n>=14&&w.t>13||w.t>34)){w.out=1;w.big=null;S.yay();party(W/2,H*.4,30);praise();later(2,()=>go('map',{auto:w.next}))}},
 draw(dt){const w=D,s=wS(),gy=H*(port?.76:.84);scenery('garden',420,gy,s);for(const d of w.d)if(d.c[0]==='a')animal(d.c[1],d.x,d.y,s*(.34+.16*ez(d.t)),{hop:d.vy===0?1:0,happy:1});else at(d.x,d.y-14*s,s*1.1*(d.t>5?6-d.t:1),()=>fruit(d.c[1]),d.t*2*(d.vy?1:0));
  const c=LEVELS.slice(0,max(3,done)).map(l=>l.a),n=port?3:4;w.pos=[];for(let i=0;i<n;i++){const k=c[(i*4+2)%c.length];if(w.pos.some(q=>q[0]===k))continue;const x=port?W*(.42+i*.22):W*(.36+i*.16),f=w.fl[k]||0,u=f?sin(cl(f/3.2)*PI)*H*.3:0,y=(port?H*.93:gy+46*s)-u;w.pos.push([k,x,y]);if(f>0&&f<3.1)bubble(x,y-92*s*.72,118*s*.72,i,()=>{g.save();g.translate(0,92*s*.72);animal(k,0,0,s*.7,{happy:1});g.restore()});else animal(k,x,y,s*.72,{hop:.5})}
  zoey(W*(port?.17:.16),port?H*.93:gy+30*s,s*1.05,{cheer:true,happy:T%5<2.6});wand(W*(port?.17:.16)+64*s,(port?H*.93:gy+30*s)-236*s,s*.72,.3+sin(T*3)*.12);
  for(const b of w.b)bubble(b.x,b.y,b.r,b.i,b.c?r=>{if(b.c[0]==='f')at(0,0,r/44,()=>fruit(b.c[1]),sin(T+b.p)*.4);else if(b.c[0]==='s')at(0,0,1,()=>{star(r*.55,'#ffd34d');st(INK,2)},T*.7);else animal(b.c[1],0,r*.62,r/160,{})}:null);
  praiseDraw(dt)},
 hit(m=1){let b=null,bd=1e9;for(const q of D.b){const d=Math.hypot(ptr.x-q.x,ptr.y-q.y);if(d<max(q.r*1.12*m,24)&&d<bd&&q.t>.25){bd=d;b=q}}return b},
 down(){const w=D;if(w.out)return;if(w.next===undefined&&inBell())return goHome();const b=SCN.bub.hit();if(b){w.mode='pop';return SCN.bub.pop(b)}const s=wS();for(const[k,x,y]of w.pos||[])if(!w.fl[k]&&Math.hypot(ptr.x-x,ptr.y-y+80*s)<78*s){w.fl[k]=.01;w.mode='';S.wob();en(k);return}
  w.mode='blow';w.trail=0;w.big=SCN.bub.add(ptr.x,ptr.y,16*s);w.big.tr=36*s;en('bubble',3)},
 move(dx,dy){const w=D,s=wS();if(w.out)return;if(w.mode==='pop'){const b=SCN.bub.hit(.9);if(b)SCN.bub.pop(b)}else if(w.mode==='blow'){w.trail+=Math.hypot(dx,dy);if(w.trail>40*s){w.trail=0;w.big=null;const b=SCN.bub.add(ptr.x,ptr.y,10*s,dx*3,dy*3-20);b.tr=(16+rnd()*34)*s;tone(420+rnd()*300,.05,.06)}}},
 up(){const w=D;if(w.big){if(w.big.tr>95*wS())en('bigb',.5);w.big=null}w.mode=''},
 hint:P=>{const b=D.b.find(q=>q.y>H*.2&&q.y<H*.6);return Math.floor(T/5)%2&&b?P(b.x,b.y):P(W*.3,H*.5,q=>[W*mix(.25,.75,ez(q)),H*(.48-sin(q*PI*2)*.09)])}};
/* ---------- 爆米花機 ---------- */
function cornBox(x,y,s,f='plain',n=9){at(x,y,s,()=>{for(let i=0;i<n;i++)pc(f,-26+(i%4)*17+(i>3?8:0),-48-Math.floor(i/4)*13,.92,i,i);pa('#fff6e6',()=>{g.moveTo(-40,-46);g.lineTo(40,-46);g.lineTo(30,30);g.lineTo(-30,30);g.closePath()});g.save();g.clip();for(let i=-2;i<3;i++)pa('#f0605a',()=>{g.moveTo(i*20-5,-48);g.lineTo(i*20+5,-48);g.lineTo(i*15+4,32);g.lineTo(i*15-4,32)});g.restore();pa(0,()=>{g.moveTo(-40,-46);g.lineTo(40,-46);g.lineTo(30,30);g.lineTo(-30,30);g.closePath()});st()})}
const CW=20,CX=c=>-138+c*276/(CW-1);
function cornMachine(x,y,s,m){at(x,y,s,()=>{g.fillStyle='rgba(80,45,30,.18)';el(0,3,190,14);g.fill();for(const k of[-1,1])at(k*118,-26,1,()=>{el(0,0,28,28,INK);el(0,0,20,20,'#fff6e6');for(let i=0;i<4;i++){g.rotate(PI/4);ln([[-18,0],[18,0]],'#e07a5f',4)}el(0,0,6,6,'#ffc94a')},m?0:T*.3);
  rr(-172,-150,344,124,16,'#f0605a');st();for(let i=0;i<5;i++)rr(-150+i*64,-138,30,100,8,'#fff6e6');rr(-172,-150,344,124,16);st();el(0,-88,50,42,'#fffaf0');st();for(let i=0;i<5;i++)pc('plain',-20+(i%3)*20,-94+(i>2?16:-6),1.15,i,i);
  rr(-164,-430,328,284,10,'rgba(255,250,225,.55)');g.save();rr(-164,-430,328,284,10);g.clip();el(0,-300,210,150,'rgba(255,236,170,.4)');if(m){for(const q of m.h)pc(q.f,q.x,q.y,.98,q.r,q.v)}else for(let i=0;i<70;i++)pc('plain',-150+sr(i)*300,-156-sr(i+9)*sr(i+20)*110,.98,i,i);g.restore();
  const sh=m?sin(T*46)*m.heat*4:0;ln([[0,-430],[0,-398]],INK,9);at(sh,-364,1,()=>{for(const k of[-1,1])ln([[k*52,-20],[k*80,-46]],INK,8);const t=m?m.lid:.15;at(-52,-26,1,()=>{rr(0,-14,104,14,6,'#e8eff2');st();el(52,-18,9,6,'#f0605a');st(INK,2)},-t*.9);pa('#c5d3d8',()=>{g.moveTo(-56,-24);g.lineTo(56,-24);g.quadraticCurveTo(54,34,0,36);g.quadraticCurveTo(-54,34,-56,-24)});st();ln([[-38,-10],[-32,14]],'rgba(255,255,255,.85)',7);if(m&&m.k>0)for(let i=0;i<min(9,m.k);i++)el(-32+i*8,-26-(i%2)*4,4.4,5.4,'#ffc22e')});
  if(m&&m.heat>.05)for(let i=0;i<3;i++){const f=sin(T*14+i*2)*3;pa('#ff8a3a',()=>{g.moveTo(-26+i*20,-316);g.quadraticCurveTo(-30+i*20,-330,-17+i*20+f,-338-m.heat*8);g.quadraticCurveTo(-4+i*20,-330,-8+i*20,-316)})}
  rr(-164,-430,328,284,10);st(INK,5);rr(-164,-430,328,284,10);st('#ffc94a',2);ln([[-146,-410],[-146,-300]],'rgba(255,255,255,.8)',8);awning(-184,-462,368,28,9);rr(-190,-480,380,20,9,'#f0605a');st();el(0,-486,20,20,'#ffc94a');st();pc('plain',0,-487,1,.4,1)})}
SCN.corn={song:'farm',init(next){D={next,ph:'seed',h:[],c:Array(CW).fill(0),f:[],sd:[],heat:0,lid:0,k:0,taps:0,left:0,t:0,pt:0,tools:[],mth:{},cw:{},picks:0,fed:0,jug:null};later(.6,()=>say('倒玉米粒！點一點！'))},
 geo(){const m=port?min(W*.94/400,H*.6/520):min(W*.5/400,H*.8/520);return port?{x:W*.5,y:H*.67,s:m}:{x:W*.5,y:H*.86,s:m}},
 phase(p){const w=D;w.ph=p;w.pt=0;w.touched=0;idle=0;if(p==='pop')say('搖一搖，砰砰砰！');if(p==='flav'){w.tools=['caramel','berry','choco','cheese','matcha'].map((f,i)=>({f,x:0,y:0,r:0,a:0}));say('選口味，淋上去！')}if(p==='eat')say('點一點，請大家吃爆米花！')},
 burst(n){const w=D;for(let i=0;i<n&&w.left>0;i++){w.left--;w.k=max(0,w.k-.12);w.f.push({x:(rnd()-.5)*50,y:-392,vx:(rnd()-.5)*430,vy:-60-rnd()*230,r:rnd()*7,v:Math.floor(rnd()*3),f:'plain'});w.lid=1;tone(300+rnd()*500,.07,.13,'triangle',900);hiss(.04,2600,.14)}},
 upd(dt){const w=D,G=SCN.corn.geo();w.t+=dt;w.pt+=dt;w.heat=mix(w.heat,w.ph==='pop'?(ptr.down?1.4:.7):0,1-Math.exp(-4*dt));w.lid=mix(w.lid,w.ph==='seed'?.9:0,1-Math.exp(-5*dt));
  w.sd=w.sd.filter(q=>{q.vy+=900*dt;q.y+=q.vy*dt;q.x=mix(q.x,(sr(q.i)-.5)*60,.06);if(q.y>-390){w.k+=.5;S.tick();return false}return true});
  if(w.ph==='seed'&&w.taps>=3&&!w.sd.length&&w.pt>.5){w.left=170;S.yay();praise();SCN.corn.phase('pop')}
  if(w.ph==='pop'){w.acc=(w.acc||0)+dt*(w.pt<.8?0:ptr.down?26:5);while(w.acc>1){w.acc--;SCN.corn.burst(1)}if(!w.left&&!w.f.length&&!w.go){w.go=1;S.yay();praise();later(1,()=>{w.go=0;SCN.corn.phase('flav')})}}
  w.f=w.f.filter(q=>{q.vy+=1050*dt;q.x+=q.vx*dt;q.y+=q.vy*dt;q.r+=dt*7;if(q.y<-418){q.y=-418;q.vy=abs(q.vy)*.4}if(abs(q.x)>146){q.x=Math.sign(q.x)*146;q.vx*=-.5}let c=cl(Math.round((q.x+138)/276*(CW-1)),0,CW-1);if(q.vy>0&&q.y>-164-w.c[c]){for(let i=0;i<4;i++){const l=c>0?w.c[c-1]:1e9,r=c<CW-1?w.c[c+1]:1e9;if(w.c[c]>min(l,r)+9)c+=l<r?-1:1;else break}w.h.push({x:CX(c)+(rnd()-.5)*9,y:-164-w.c[c],r:q.r,v:q.v,f:q.f,c});w.c[c]+=11.5;S.tick();return false}return true});
  if(w.jug){const j=w.jug;j.a+=dt;if(rnd()<dt*30){const n=w.h.filter(q=>q.f!==j.f);if(n.length&&j.n>0){n.sort((a,b)=>a.y-b.y);const q=n[Math.floor(rnd()*min(16,n.length))];q.f=j.f;j.n--;puff(G.x+q.x*G.s,G.y+q.y*G.s,2,FL[j.f].c,{v:70,s:4});S.glug()}}if(j.a>1.9){w.jug=null;w.picks++;if(w.picks===2)praise()}}
  if(w.ph==='flav'&&!w.jug&&w.picks>=2&&w.pt>3&&idle>1.6||w.ph==='flav'&&w.picks>=5&&!w.jug){SCN.corn.phase('eat')}
  if(w.ph==='flav'&&!w.jug&&w.picks>0&&idle>5)SCN.corn.phase('eat');
  for(const k in w.cw)w.cw[k]=max(0,w.cw[k]-dt);
  w.fz=(w.fz||[]).filter(q=>{q.t+=dt*1.35;if(q.t<0)return true;if(q.t>=1){w.cw[q.k]=.45;w.last=q.f;S.bite();puff(q.x1,q.y1,3,FL[q.f]?FL[q.f].c:'#fff3cf',{v:120,s:4});return false}return true});
  if(w.ph==='eat'&&!w.out&&w.h.length<8&&!w.fz.length){w.out=1;S.yay();party(W/2,H*.4,36);praise();later(2.2,()=>w.next!==undefined?go('map',{auto:w.next}):enter('corn'))}
  if(w.ph==='eat'&&w.next!==undefined&&w.pt>16&&!w.fz.length&&!w.out){w.out=1;S.yay();praise();later(1.6,()=>go('map',{auto:w.next}))}},
 who(){const c=LEVELS.slice(0,max(3,done)).map(l=>l.a),b=D.next!==undefined?Math.max(0,D.next-4):0,n=3,a=[];for(let i=0;i<n;i++){const k=c[D.next!==undefined?cl(b+i,0,c.length-1):(i*5+Math.floor(c.length/3))%c.length];if(!a.includes(k))a.push(k)}return a},
 seats(){const s=wS(),a=D.wh||(D.wh=SCN.corn.who()),n=a.length;return a.map((k,i)=>port?[k,W*(.36+(i+.5)*.6/n),H*.935,s*.84]:[k,W*[.2,.79,.92][i%3],H*.93+(i%2?6:0),s*.84])},
 draw(dt){const w=D,G=SCN.corn.geo(),s=wS();scenery('garden',1300,port?H*.62:H*.82,s);cornMachine(G.x,G.y,G.s,w);
  for(const q of w.sd)el(G.x+q.x*G.s,G.y+q.y*G.s,6*G.s,8*G.s,'#ffc22e'),st(INK,1.6);for(const q of w.f)pc(q.f,G.x+q.x*G.s,G.y+q.y*G.s,.98*G.s,q.r,q.v);
  zoey(port?W*.17:W*.075,H*(port?.935:.93),s*(port?.9:1),{cheer:w.ph==='pop'||w.ph==='eat'||w.ph==='seed',happy:w.ph!=='flav'});
  const eat=w.ph==='eat';for(const[k,x,y,q]of SCN.corn.seats())animal(k,x,y,q,{mouth:eat&&w.fz.some(z=>z.k===k)?1:eat?.35:0,chew:w.cw[k]>0,hop:w.cw[k]>0?.6:0,happy:w.ph==='pop'});
  for(const q of w.fz||[])if(q.t>0){const t=cl(q.t);pc(q.f,mix(q.x0,q.x1,t),mix(q.y0,q.y1,t)-sin(t*PI)*H*.13,G.s,q.t*9+q.v,q.v)}
  if(w.ph==='flav'){const n=w.tools.length,ts=port?min(.95,W/(n*128)):H*.22/130,y=H*.975;if(port){g.fillStyle='rgba(255,246,225,.9)';rr(W*.02,y-150*ts,W*.96,160*ts,26);g.fill();st(INK,3)}else{rr(W*.12,y-146*ts,W*.76,158*ts,26,'rgba(255,246,225,.92)');st(INK,3)}
   w.tools.forEach((t,i)=>{t.x=port?W*(i+.5)/n:W*(.2+i*.15);t.y=y-8*ts;const on=w.jug&&w.jug.f===t.f;if(on){const q=ez(w.jug.a*2.4)*(1-ez((w.jug.a-1.55)*3)),jx=mix(t.x,G.x+sin(w.jug.a*5)*80*G.s+60*G.s,q),jy=mix(t.y,G.y-470*G.s,q);at(jx,jy-62*ts,ts*1.1,()=>{g.translate(0,62);jug(t.f)},-1.05*q);if(q>.8)for(let k=0;k<4;k++){const z=(T*2.6+k/4)%1;el(jx-70*ts+sin(k*3)*16,jy-60*ts+z*150*G.s,6*G.s,9*G.s,FL[t.f].c)}}else at(t.x,t.y-62*ts+abs(sin(T*2.6+i))*-5*ts,ts,()=>{g.translate(0,62);jug(t.f)})})}
  praiseDraw(dt)},
 down(){const w=D,G=SCN.corn.geo();if(w.out)return;if(w.next===undefined&&inBell())return goHome();
  if(w.ph==='seed'){if(w.taps>=3)return;w.taps++;en('corn1',1);for(let i=0;i<11;i++)w.sd.push({x:(ptr.x-G.x)/G.s+(rnd()-.5)*40,y:min(-520,(ptr.y-G.y)/G.s)-rnd()*120,vy:0,i:w.taps*20+i});w.pt=0;return}
  if(w.ph==='pop'){en('poppop',2);SCN.corn.burst(9);return}
  if(w.ph==='flav'){if(w.jug)return;let b=null,bd=1e9;for(const t of w.tools){const d=Math.hypot(ptr.x-t.x,(ptr.y-t.y+60)*.7);if(d<bd){bd=d;b=t}}if(bd>W*.16&&ptr.y<H*.7){b=w.tools[w.picks%5]}w.jug={f:b.f,a:0,n:Math.ceil(w.h.length*.4)};en(b.f);S.plop();return}
  if(w.ph==='eat'){let b=null,bd=1e9;const q=SCN.corn.seats();for(const c of q){const d=Math.hypot(ptr.x-c[1],ptr.y-c[2]+100*c[3]);if(d<bd){bd=d;b=c}}if(bd>170*b[3]){b=q[w.fed%q.length]}w.fed++;en(b[0],.8);const h=[...w.h].sort((a,c)=>a.y-c.y).slice(0,14);for(const[i,z]of h.entries()){w.h.splice(w.h.indexOf(z),1);w.c[z.c]=max(0,w.c[z.c]-11.5);w.fz.push({k:b[0],f:z.f,v:z.v,x0:G.x+z.x*G.s,y0:G.y+z.y*G.s,x1:b[1],y1:b[2]-112*b[3],t:-i*.07})}S.pop()}},
 move(dx,dy){if(D.ph==='pop'&&!D.out){D.mv=(D.mv||0)+Math.hypot(dx,dy);if(D.mv>46){D.mv=0;SCN.corn.burst(3)}}},
 hint(P){const w=D,G=SCN.corn.geo();if(w.out||w.jug||(w.fz&&w.fz.length))return null;if(w.ph==='seed')return P(G.x,G.y-440*G.s);if(w.ph==='pop')return P(G.x,G.y-300*G.s,q=>[G.x+sin(q*PI*6)*90*G.s,G.y-300*G.s]);if(w.ph==='flav')return w.picks>=2?null:P(w.tools[w.picks%5].x,w.tools[w.picks%5].y-50);const c=SCN.corn.seats()[Math.floor(T/3)%SCN.corn.seats().length];return P(c[1],c[2]-100*c[3])}};
