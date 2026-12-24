/* ========== 世界路線圖：選關、看冰品、看進度 ========== */
const ICON={};
/* 冰品小圖只畫一次就存起來，地圖捲動才順 */
function goalIcon(i){if(ICON[i])return ICON[i];const c=document.createElement('canvas');c.width=200;c.height=290;const o=g;g=c.getContext('2d');g.setTransform(1,0,0,1,100,138);try{drawPop(goal(i),0,0,.62,0)}catch(e){}g=o;return ICON[i]=c}
const dishName=l=>(l.want.split('，').slice(1).join('')||l.want).replace(/[！!]/g,'');
function taiwanA(){pa('#7fb069',()=>{g.moveTo(-150,0);g.quadraticCurveTo(-90,140,0,160);g.quadraticCurveTo(90,140,150,0)});st();el(0,0,152,32,'#cfe0a0');st();for(let k=0;k<6;k++)pa('#7fb0c9',()=>{const y=-4-k*22,w=24-k*2;g.moveTo(-w*.7,y);g.lineTo(-w,y-22);g.lineTo(w,y-22);g.lineTo(w*.7,y)}),st(INK,2.4);ln([[0,-136],[0,-172]],INK,8);for(const[x,c]of[[-92,'#ee5b4c'],[-64,'#ffb13d'],[72,'#ee5b4c'],[100,'#ffb13d']]){ln([[x,0],[x,-64]],'#7a5640',5);el(x,-76,14,17,c);st()}}
function italyA(){pa('#e8b06a',()=>{g.moveTo(-120,0);g.lineTo(0,200);g.lineTo(120,0);g.closePath()});st();blob(-64,-18,62,50,'#a5cf8a','#83b368');blob(64,-18,62,50,'#f7a0b2','#e07f94');blob(0,-46,70,56,'#fff6e6','#ecd6b4');at(20,-84,.9,()=>{for(let i=0;i<4;i++){rr(-20+i,-24-i*24,40-i*2,23,4,'#fffaf0');st(INK,2);for(let k=-1;k<2;k++)rr(k*11-3,-19-i*24,6,13,3,'#e2c9a0')}},.14)}
ISLE[0].art=taiwanA;ISLE[1].art=italyA;
const MAPN=()=>LEVELS.length,SEG=1010,NODE=i=>{const b=Math.floor(i/5),k=i%5;return[b*SEG+150+k*165,sin(i*1.25+.4)*122+(k%2?26:-26)]};
const mU=()=>port?W/600:H/600,mXY=(a,c)=>port?[W/2+c*mU(),H*.64-(a-D.sc)*mU()]:[W*.36+(a-D.sc)*mU(),(H-stH())*.615+c*mU()*.93];
/* ---------- 全螢幕 ----------
 首頁右上角的鈕，按了才進。Safari 的網頁全螢幕往下滑就會退出（蘋果的設計，網頁關不掉），所以不自動重進。
 從主畫面圖示打開時本來就是全螢幕，不顯示這顆鈕 */
const fsEl=()=>document.fullscreenElement||document.webkitFullscreenElement;let fsOK=false,fsT=-9;
const fsCan=()=>{if(T-fsT>1||T<fsT){fsT=T;try{fsOK=!!(document.fullscreenEnabled||document.webkitFullscreenEnabled)&&!fsEl()&&!navigator.standalone&&!matchMedia('(display-mode:standalone),(display-mode:fullscreen)').matches}catch(e){fsOK=false}}return fsOK};
/* 要在 touchend / click 裡面呼叫，Safari 才承認是手指按的 */
function goFull(){if(!goFull.w)return;goFull.w=0;const e=document.documentElement,f=e.requestFullscreen||e.webkitRequestFullscreen;if(f)try{const q=f.call(e);q&&q.catch&&q.catch(()=>{})}catch(x){}}
for(const n of['touchend','click'])cv.addEventListener(n,goFull);for(const n of['fullscreenchange','webkitfullscreenchange'])document.addEventListener(n,()=>{fsT=-9;size();setTimeout(size,350)});
/* 左上角的小房子（回主畫面）和地圖（看路線）。兩歲的手指要大目標：畫出來約 1.4 公分，摸得到的範圍約 2 公分。
 首頁右上角的進度卡和全螢幕是給大人的，維持小顆。Safari 全螢幕時左上角有系統的叉叉，讓開一點 */
const btnR=()=>max(34,min(W,H)*.06),btns=()=>{const r=btnR(),aw=scene==='make'||scene==='free',y=r*1.22+SAT*.8+(aw?min(1.3,H/760)*(port?20:24)*1.1+4:4),ox=fsEl()&&navigator.maxTouchPoints>1?84:0;if(scene==='home'){const r=max(25,min(W,H)*.043),y=r*1.35+SAT*.8+4,a=[['card',W-r*1.5,y,r]];if(fsCan())a.push(['full',W-r*1.5,y+r*2.5,r]);return a}const a=[['home',r*1.25+ox,y,r]];/* 除了首頁，每個畫面都能回家；在旅程裡的還能看地圖 */
 if(['walk','make','clear','gala','gem','bridge','party'].includes(scene)||(['bub','corn'].includes(scene)&&D.next!==undefined)||(['dress','tale'].includes(scene)&&D.lv>=0))a.push(['map',r*3.6+ox,y,r]);return a};
function btnDraw(){for(const[k,x,y,r0]of btns()){const r=r0*(btnDraw.on===k?.9:1);el(x,y+r*.12,r,r,'rgba(90,50,30,.3)');el(x,y,r,r,'#fffaf0');st(INK,3);el(x,y,r*.84,r*.84,k==='home'?'#ffd98a':k==='full'?'#ffc4d2':k==='card'?'#cfe6fb':'#a9dcc4');at(x,y,r/34,()=>{if(k==='card'){rr(-19,-15,38,30,5,'#fffaf0');st(INK,2.6);rr(-15,-11,13,22,3,'#ffc4d2');el(-8.5,-3,4,4,'#7a4a35');el(-8.5,7,6,4,'#7a4a35');at(8,-6,1,()=>star(6.5,'#ffc531'));for(const u of[3,8])ln([[1,u],[15,u]],'#c9a48e',2.6)}else if(k==='full'){for(const[a,b]of[[1,1],[1,-1],[-1,1],[-1,-1]])for(const[c,w]of[['#7a4a35',9],['#fffaf0',4.6]])ln([[a*17,b*6],[a*17,b*17],[a*6,b*17]],c,w)}else if(k==='home'){pa('#f2867c',()=>{g.moveTo(-23,0);g.lineTo(0,-21);g.lineTo(23,0);g.closePath()});st();rr(-15,-1,30,20,3,'#fff6e6');st();rr(-5,6,10,13,3,'#c98d55');st(INK,2)}else{pa('#fff6e6',()=>{g.moveTo(-22,-13);g.lineTo(-8,-18);g.lineTo(8,-12);g.lineTo(22,-17);g.lineTo(22,13);g.lineTo(8,18);g.lineTo(-8,12);g.lineTo(-22,17);g.closePath()});st();ln([[-8,-18],[-8,12]],'#c9b48a',2);ln([[8,-12],[8,18]],'#c9b48a',2);g.setLineDash([4,4]);ln([[-15,8],[-3,-2],[6,5],[15,-6]],'#f0605a',3.4);g.setLineDash([]);el(15,-7,4,4,'#f0605a')}})}}
/* 按下去之後手指滑開一點也算 */
function btnHit(){let k=null,bd=1e9;for(const[n,x,y,r]of btns()){const d=Math.hypot(ptr.x-x,ptr.y-y)/r;if(d<bd){bd=d;k=n}}return bd<(btnDraw.on?1.9:1.45)?k:null}
function btnGo(k){if(k==='full'){goFull.w=1;S.bell();en('fullw');return}if(k==='card'){S.bell();en('cardw');go('card');return}/* 舞會或派對中途離開，寶石也算拿到 */if((['party','gem'].includes(scene)||scene==='gala'&&D.st==='open')&&D.isl>=0&&!PX.g.includes(D.isl))PX.g.push(D.isl);S.bell();en(k==='home'?'homew':'mapw');try{save()}catch(e){}go(k==='home'?'home':'map')}
const pick=lv=>WEAR[isl(lv)]&&!PX.run[isl(lv)]?go(PX.t<2?'tale':'dress',lv):SV.cur&&SV.cur.lv===lv?go('make',lv):go('walk',lv);
/* 地圖底部的小島快速列：點或拖就跳到那座島 */
const ISLI={};function isleIcon(b){if(ISLI[b])return ISLI[b];const c=document.createElement('canvas');c.width=c.height=160;const o=g;g=c.getContext('2d');g.setTransform(.345,0,0,.345,80,87);try{ISLE[b].art()}catch(e){}g=o;return ISLI[b]=c}
const mB=()=>Math.ceil(LEVELS.length/5);
/* 一次只露出幾座島，每一格至少兩公分寬；左右滑會捲動，點一下就去那座島。旁邊露出半座，看得出來還有 */
const ST={x:0,to:0,cur:-9,sc:'',t:-9,d:null},stN=()=>{let n=W/max(128,min(W,H)*.2);if(n%1<.35)n=Math.floor(n)-.4;return min(mB(),n)},stH=()=>cl(min(W/stN()*.62,H*.13),58,100)+8,inStrip=()=>D.auto===undefined&&ptr.y>H-stH()-8,stMax=()=>max(0,mB()-stN());
const stDown=()=>{ST.d={x:ST.x,px:ptr.x,m:0}},stMove=()=>{const q=ST.d;if(!q)return;q.m=max(q.m,abs(ptr.x-q.px));if(q.m>14)ST.x=ST.to=cl(q.x-(ptr.x-q.px)*stN()/W,-.3,stMax()+.3)};
/* 放開：沒有滑動就回傳點到哪一座島 */
const stUp=()=>{const q=ST.d;ST.d=null;ST.to=cl(ST.to,0,stMax());if(!q||q.m>14)return null;S.tick();return cl(Math.floor(ptr.x*stN()/W+ST.x),0,mB()-1)};
/* 小島列：現在這座島放大並捲到中間，到過或有收集到東西的才亮 */
function isleStrip(cur,any){const h=stH(),n=mB(),q=W/stN(),k=min(q*.96,h-8),C=cl(cur-(stN()-1)/2,0,stMax());if(ST.sc!==scene||T-ST.t>.4){ST.x=ST.to=C;ST.cur=cur}if(ST.cur!==cur){ST.cur=cur;if(!ST.d)ST.to=C}ST.sc=scene;ST.t=T;ST.x+=(cl(ST.to,-.3,stMax()+.3)-ST.x)*.16;g.fillStyle='rgba(255,250,240,.9)';g.fillRect(0,H-h,W,h);ln([[0,H-h],[W,H-h]],INK,2.5);for(let b=max(0,Math.floor(ST.x));b<min(n,Math.ceil(ST.x+stN()));b++){const x=(b-ST.x+.5)*q,on=b===cur,z=on?1.12:1;if(on)rr(x-q*.48,H-h+3,q*.96,h-5,10,'#ffd98a');g.globalAlpha=any(b)?1:.32;g.drawImage(isleIcon(b),x-k*z/2,H-h/2-k*z/2,k*z,k*z);g.globalAlpha=1}}
/* 這一輪借的衣服＋五顆星（吃過冰亮星星、治好變愛心）；沒有進行中就列出還有哪些衣服可以拿 */
function roundSign(b,s,u){const R=PX.run[b],S2=setsOf(b),own=PX.own[b]||[],w=R?(R.w>=0?270:214):S2.length*46+26,oy=R?-64:62;/* 回首頁的鈕會蓋到左上角的星星：讓星星靠在鈕的右邊，旁邊有小羽時縮小一點；這座島滑走了才一起離開 */let ox=0,z=1;const h=R&&btns()[0];if(h){const k=cl(1-(abs(s[1]+oy*u-h[2])-h[3]-30*u)/(26*u),0,1),L=h[1]+h[3]+9,p=max(0,L+w/2*u-s[0])/u;if(!port)z=mix(1,cl(1-(p-90)/130*.33,.67,1),k);ox=k*max(0,min(L+w/2*u*z,port?W:mXY(b*SEG+700,0)[0])-s[0])/u;roundSign.x0=s[0]+(ox-w/2*z)*u;roundSign.y0=s[1]+(oy-29*z)*u}at(ox,oy,z,()=>{rr(-w/2,-29,w,60,26,'rgba(255,250,240,.94)');st(INK,3);if(R){const x0=R.w>=0?-64:-78;if(R.w>=0)setIcon(S2[R.w],-103,2,56);for(let i=0;i<5;i++)at(x0+i*39,1,1,()=>{if(R.c[i]){heart(14,'#ff5f86');st(INK,2.6)}else{star(17,R.f[i]?'#ffc531':'#e6dccf');st(INK,2.6)}})}
 else S2.forEach((q,i)=>{const x=(i-(S2.length-1)/2)*46;if(own.includes(i))wearIcon('d',q.d,x,1,48);else if(GI){const m=silo('d'+q.d,200,200,()=>wearIcon('d',q.d,0,0,180));g.drawImage(m,x-27,-27,54,54)}})})}
SCN.map={song:'twinkle',
 init(o){const a=o&&o.auto!==undefined?min(o.auto,LEVELS.length-1):undefined,c=a===undefined?nextLv():a;D={cur:c,auto:a,from:a>0?a-1:a,sc:NODE(a>0?a-1:c)[0],v:0,t:0,mv:0,hold:0,card:null};later(.7,()=>{if(a===undefined)say('選一個地方，出發！');else say('往下一站，走囉！')})},
 cam(a){return cl(a,60,(Math.ceil(LEVELS.length/5)+.25)*SEG)},
 upd(dt){const w=D;w.t+=dt;if(w.auto!==undefined&&!w.card){const q=ez((w.t-1)/1.5);w.q=q;w.sc=mix(NODE(w.from)[0],NODE(w.auto)[0],q);if(w.t>3.3&&!w.out){w.out=1;SCN.map.open(w.auto)}}
  else if(w.st2!==undefined){w.sc=mix(w.sc,SCN.map.cam(w.st2),1-Math.exp(-9*dt));if(!ptr.down&&abs(w.sc-SCN.map.cam(w.st2))<4)w.st2=undefined}
  else if(!ptr.down&&!w.card){w.sc=SCN.map.cam(w.sc+w.v*dt);w.v*=Math.exp(-3*dt)}
  if(ptr.down&&w.lock!==undefined&&w.mv<14){w.hold+=dt;if(w.hold>2.5){const i=w.lock;w.lock=undefined;done=max(done,i);save();w.cur=i;S.yay();party(ptr.x,ptr.y,30);en('good')}}
  if(w.card){w.card.t+=dt;if(w.card.t>2.1&&!w.card.go){w.card.go=1;pick(w.card.i)}}},
 open(i){vFor(i);D.card={i,t:0};S.pop();en(LEVELS[i].a)},
 down(){D.strip=0;if(!D.card&&inStrip()){D.strip=1;D.v=0;D.lock=undefined;return stDown()}D.st2=undefined;D.mv=0;D.hold=0;D.v=0;D.lock=undefined;if(D.card)return;const i=SCN.map.at();if(i!==null&&i>done)D.lock=i},
 move(dx,dy){const w=D;if(w.strip)return stMove();w.mv+=Math.hypot(dx,dy);if(w.card||w.auto!==undefined)return;const d=(port?dy:-dx)/mU();w.sc=SCN.map.cam(w.sc+d);w.v=mix(w.v,d*60,.35)},
 at(){for(let i=0;i<LEVELS.length;i++){const q=mXY(...NODE(i));if(Math.hypot(ptr.x-q[0],ptr.y-q[1])<62*mU())return i}return null},
 up(){const w=D;w.lock=undefined;if(w.strip){w.strip=0;const b=stUp();if(b!==null)w.st2=b*SEG+(port?430:470);return}if(w.mv>14||w.card||w.hold>2.5)return;const i=SCN.map.at();if(i===null){if(w.auto!==undefined&&!w.out){w.out=1;SCN.map.open(w.auto)}return}if(i>done){S.wob();en('lockw');puff(ptr.x,ptr.y,8,'#d9d4cc',{v:120});return}w.out=1;party(ptr.x,ptr.y,12);SCN.map.open(i)},
 hint(P){if(D.card||D.auto!==undefined)return null;const q=mXY(...NODE(D.cur));return P(q[0]+14*mU(),q[1]+18*mU())},
 draw(dt){const w=D,u=mU(),N=LEVELS.length,B=Math.ceil(N/5);g.fillStyle=lg(0,H,'#8fd6ec','#6fc3e0');g.fillRect(0,0,W,H);
  for(let i=0;i<46;i++){const x=((sr(i)*W*1.2-(port?0:w.sc*u*.5)+sin(T*.7+i)*8)%(W*1.2)+W*1.2)%(W*1.2)-W*.1,y=((sr(i+60)*H*1.1+(port?w.sc*u*.5:0))%(H*1.1)+H*1.1)%(H*1.1);g.beginPath();g.moveTo(x-14*u,y);g.quadraticCurveTo(x-7*u,y-6*u,x,y);g.quadraticCurveTo(x+7*u,y-6*u,x+14*u,y);st('rgba(255,255,255,.5)',2.6*u)}
  const vis=a=>{const q=mXY(a,0);return port?q[1]>-H*.75&&q[1]<H*1.75:q[0]>-W*.75&&q[0]<W*1.75};
  for(let b=0;b<=B;b++){const mid=b*SEG+480;if(!vis(mid))continue;const I=ISLE[b],soon=b>=B,p=soon?null:PAL[LEVELS[b*5].bg],pts=[];for(let k=0;k<22;k++){const a=k*PI*2/22,ra=(soon?300:455)*(1+.05*sin(k*2.3+b)),rc=(soon?170:262)*(1+.09*sin(k*1.7+b*2));pts.push(mXY(mid+cos(a)*ra,sin(a)*rc))}
   const land=(f,dy,sc)=>{const c=mXY(mid,0);pa(f,()=>{const Q=pts.map(q=>[c[0]+(q[0]-c[0])*sc,c[1]+(q[1]-c[1])*sc+dy]);for(let k=0;k<22;k++){const a=Q[k],n=Q[(k+1)%22];k?g.quadraticCurveTo(a[0],a[1],(a[0]+n[0])/2,(a[1]+n[1])/2):g.moveTo((a[0]+n[0])/2,(a[1]+n[1])/2)}g.quadraticCurveTo(Q[0][0],Q[0][1],(Q[0][0]+Q[1][0])/2,(Q[0][1]+Q[1][1])/2)})};
   if(soon){land('rgba(255,255,255,.55)',0,1.06);land('rgba(255,255,255,.8)',0,.94);const c=mXY(mid,0);at(c[0],c[1],u*1.1,()=>{el(-60,20,70,40,'#fff');el(50,24,80,44,'#fff');el(0,-10,76,52,'#fff');g.fillStyle='#8fb6c6';g.font='62px Huninn,ui-rounded,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('？',0,4)});continue}
   land('rgba(40,110,140,.35)',16*u,1.05);land('#f6e2b0',7*u,1.045);land('#f6e2b0',0,1.045);land(p.top==='#fff'||p.night?({hanabi:'#c9bfe0',aurora:'#d3e2f0',fiesta:'#e8c9a0',carnival:'#d9b8e0'}[LEVELS[b*5].bg]||'#eef5fa'):p.top,0,.985);land('rgba(255,255,255,.16)',-9*u,.93);
   for(let k=0;k<9;k++){const q=mXY(mid-390+sr(b*9+k)*780,(sr(b*7+k)>.5?1:-1)*(170+sr(k+b)*50));el(q[0],q[1],(10+sr(k)*9)*u,(8+sr(k)*6)*u,'rgba(80,140,70,.22)')}
   const s=mXY(b*SEG+(port?905:480),port?(NODE(b*5+4)[1]>0?-120:120):-214);if(I.art)at(...mXY(b*SEG+(port?300:890),port?(NODE(b*5+1)[1]>0?-190:190):-150),u*.62,I.art);
   at(s[0],s[1],u,()=>{const t=I.name,f=34;g.font=f+'px Huninn,"PingFang TC",sans-serif';g.textAlign='center';g.textBaseline='middle';const tw=g.measureText(t).width+58;rr(-tw/2,-28,tw,56,26,done>=b*5?'#f2867c':'#b9b4ae');st(INK,3);g.fillStyle='#fffaf0';g.fillText(t,0,2);if(WEAR[b])roundSign(b,s,u)})}
  // 路線
  const seg=(i,on)=>{const a=NODE(i),b=NODE(i+1),n=(i%5===4)?16:9;for(let k=1;k<n;k++){const t=k/n,q=mXY(mix(a[0],b[0],t),mix(a[1],b[1],t)+sin(t*PI)*(i%2?-24:24));if(q[0]<-20||q[0]>W+20||q[1]<-20||q[1]>H+20)continue;el(q[0],q[1],8*u,8*u,INK);el(q[0],q[1],5.6*u,5.6*u,i%5===4?['#f0605a','#ff9f45','#ffd34d','#74c47a','#5a9be8','#a583d6'][k%6]:on?'#ffd34d':'#fff')}};for(let i=0;i<N-1;i++)seg(i,i<done);
  // 關卡點
  for(let i=0;i<N;i++){const q=mXY(...NODE(i));if(q[0]<-90*u||q[0]>W+90*u||q[1]<-110*u||q[1]>H+110*u)continue;const l=LEVELS[i],ok=i<=done,c=i===w.cur,z=c&&w.auto===undefined?1+sin(T*4)*.05:1;
   at(q[0],q[1],u*z,()=>{if(c)el(0,0,74+sin(T*4)*5,74+sin(T*4)*5,'rgba(255,240,150,.55)');el(0,6,56,54,'rgba(90,50,30,.3)');el(0,0,56,54,ok?'#fffaf0':'#d5d0ca');st(INK,3.4);el(0,0,48,46,0);st(i<done?'#ffc531':ok?'#f2867c':'#b9b4ae',5);g.globalAlpha=ok?1:.22;g.drawImage(goalIcon(i),-33,-48.6,66,95.7);g.globalAlpha=1;
    if(ok)at(-48,38,.34,()=>{g.translate(0,20);AN[l.a]({look:[0,0],blink:blinkOf(i)});if(PX.run[isl(i)]&&!PX.run[isl(i)].f[i%5])plaster(0,-196,1.9,1,-.3)});else{rr(-13,-6,26,22,6,'#8f8a84');st(INK,2.6);g.beginPath();g.arc(0,-6,9,PI,0);st(INK,5);el(0,4,3.4,3.4,'#fff')}
    if(i<done)for(let k=-1;k<2;k++)at(k*21,58-abs(k)*5,1,()=>{star(13,'#ffc531');st(INK,2)},k*.2);el(41,-38,16,16,ok?'#f2867c':'#a39e98');st(INK,2.6);g.fillStyle='#fff';g.font='19px ui-rounded,"SF Pro Rounded",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(i+1,41,-37)});
   const bonus=i%5===1?'bub':i%5===3?'corn':i%5===4?'ball':null;if(bonus&&i<N-1){const a=NODE(i),b=NODE(i+1),r=mXY(mix(a[0],b[0],.5),mix(a[1],b[1],.5)+(i%2?-66:66));at(r[0],r[1],u*.9,()=>{bonus==='bub'?(bubble(-8,4,17,0),bubble(13,-10,12,1),bubble(9,14,9,2)):bonus==='corn'?cornBox(0,16,.62,'plain',7):balloon(0,-10,.52,i)})}}
  {const a=w.auto===undefined?NODE(w.cur):[mix(NODE(w.from)[0],NODE(w.auto)[0],w.q||0),mix(NODE(w.from)[1],NODE(w.auto)[1],w.q||0)],q=mXY(a[0],a[1]),mv=w.auto!==undefined&&w.q>0&&w.q<1,X=q[0]+(port?(NODE(w.auto===undefined?w.cur:w.auto)[1]>40?-128:128):0)*u,Y=q[1]-(port?-34:72)*u-(mv?abs(sin(T*9))*8*u:0);cart(X+44*u,Y,u*.36,{d:T*(mv?160:0),flags:min(5,done)});zoey(X-36*u,Y,u*.36,{push:true,walk:mv?1:0,ph:T*8})}
  // 小島快速列
  if(w.auto===undefined&&!w.card)isleStrip(cl(Math.floor((w.sc+60)/SEG),0,mB()-1),b=>done>=b*5)
  // 選關卡片
  if(w.card){const l=LEVELS[w.card.i],z=back(w.card.t*2.6),k=min(W,H)/620;g.fillStyle='rgba(60,40,40,'+.35*cl(w.card.t*3)+')';g.fillRect(0,0,W,H);at(W/2,H/2,k*z,()=>{rr(-230,-215,460,430,44,'#fffaf0');st(INK,5);rr(-214,-199,428,398,34);st('#f2c98a',4);el(-88,-36,108,108,'#ffeed0');drawPop(goal(w.card.i),-88,-38,.62,sin(T*3)*.05);animal(l.a,112,84,1.02,{hop:.6,happy:1});g.fillStyle='#8f4637';g.textAlign='center';g.textBaseline='middle';g.font='40px Huninn,"PingFang TC",sans-serif';g.fillText(dishName(l),0,132);g.fillStyle='#b9826a';g.font='27px Huninn,"PingFang TC",sans-serif';g.fillText('第 '+(w.card.i+1)+' 關　'+l.name,0,176);for(let i=-1;i<2;i++)at(i*46,-172,1,()=>{star(20,w.card.i<done?'#ffc531':'#e3dccf');st(INK,2.6)},i*.16)})}}};
