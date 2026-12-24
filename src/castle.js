/* ========== 主畫面：中間出發、左邊城堡、右邊遊樂園、下面診所 ========== */
const homeSpots=()=>scene==='park'?(port?[[W*.28,H*.33,min(W*.21,H*.145),'做冰淇淋'],[W*.72,H*.33,min(W*.21,H*.145),'爆米花'],[W*.28,H*.685,min(W*.21,H*.145),'吹泡泡'],[W*.72,H*.685,min(W*.21,H*.145),'放氣球']]:[.14,.38,.62,.86].map((x,i)=>[W*x,H*(i%2?.56:.45),min(H*.27,W*.112),['做冰淇淋','爆米花','吹泡泡','放氣球'][i]]))
 :scene==='castle'?spots3(['花園','衣櫃','舞會']):port?[[W*.5,H*.385,min(W*.37,H*.155),'出發！'],[W*.265,H*.665,min(W*.215,H*.112),'城堡'],[W*.735,H*.665,min(W*.215,H*.112),'遊樂園']]:[[W*.5,H*.425,min(H*.25,W*.17),'出發！'],[W*.155,H*.45,min(H*.205,W*.122),'城堡'],[W*.845,H*.45,min(H*.205,W*.122),'遊樂園']];
const clinXY=()=>port?{x:W*.215,y:H*.982,k:min(H*.155/215,W*.37/250)}:{x:W*.5,y:H*.982,k:min(H*.25/215,W*.24/250)};
/* 首頁的朋友：2 隻最新的、2 隻她最常點的、其他隨機；每次回來都會換 */
/* 點朋友的次數：過一下再存，不用每點一下就寫 */
let favT=0;const favUp=k=>{PX.fav[k]=(PX.fav[k]||0)+1;clearTimeout(favT);favT=setTimeout(()=>{try{save()}catch(e){}},1500)};
const pickFr=()=>{const wq=waitQ(),a=LEVELS.map((l,i)=>i).filter(i=>got(i)&&!wq.includes(i)),R=[],add=i=>i!==undefined&&a.includes(i)&&!R.includes(i)&&R.push(i);if(!a.length)return R;add(PX.h[PX.h.length-1]);add(a[a.length-1]);[...a].filter(i=>PX.fav[LEVELS[i].a]).sort((x,y)=>PX.fav[LEVELS[y].a]-PX.fav[LEVELS[x].a]).slice(0,2).forEach(add);for(let n=0;R.length<min(6,a.length)&&n<60;n++)add(a[Math.floor(rnd()*a.length)]);return R};
/* [關卡, x, y, 大小, 是不是病人] */
function homeFr(){const q=waitQ().slice(0,5),f=D.fr||[],z=port?min(W/390*.235,H/820*.44):H/820*.47,y=H*(port?.985:.985),R=[0,1,2,3,4].map(i=>port?W*(.485+i*.11):W*(.66+i*.075)),L=[0,1,2,3].map(i=>W*(.34-i*.082)),A=q.map((lv,i)=>[lv,R[i],y-(i%2)*8*z,z,1]),S2=q.length?port?R.slice(q.length):L:port?R:[L[0],R[0],L[1],R[1],L[2],R[2]];f.slice(0,S2.length).forEach((lv,i)=>A.push([lv,S2[i],y-(i%2)*8*z,z,0]));return A}
/* 診所小房子，底部中央是原點，寬約 250、高約 215 */
function clinicB(x,y,s,on=0,label=1){at(x,y,s,()=>{if(on)el(0,-90,176+sin(T*4)*7,136+sin(T*4)*6,'rgba(255,240,150,.5)');g.fillStyle='rgba(80,45,30,.2)';el(0,3,132,10);g.fill();rr(-104,-122,208,124,8,lg(-122,0,'#fffdf8','#ffeade'));st(INK,3.6);for(const k of[-1,1]){rr(k*66-25,-86,50,44,9,on?'#ffe58a':'#cdeefa');st(INK,3);ln([[k*66,-86],[k*66,-42]],INK,2.4);ln([[k*66-25,-64],[k*66+25,-64]],INK,2.4);rr(k*66-29,-42,58,9,4,'#ff9fbc');st(INK,2.4);for(let i=-1;i<2;i++)flo5(k*66+i*17,-46,6.5,['#ffd34d','#ff7f9d','#fff'][i+1])}
  rr(-29,-88,58,90,[29,29,0,0],'#ff9f8a');st(INK,3.4);rr(-20,-78,40,34,[20,20,4,4],on?'#fff3b8':'#e8f7fd');st(INK,2.6);el(17,-30,4.4,4.4,'#ffd34d');st(INK,2);
  pa(lg(-190,-116,'#8fdccb','#62bba9'),()=>{g.moveTo(-128,-116);g.lineTo(-88,-176);g.lineTo(88,-176);g.lineTo(128,-116);g.closePath()});st(INK,3.6);for(let i=0;i<8;i++){pa(i%2?'#fffaf0':'#8fdccb',()=>{const a=-128+i*32;g.moveTo(a,-118);g.lineTo(a+32,-118);g.lineTo(a+32,-108);g.arc(a+16,-108,16,0,PI);g.closePath()});st(INK,2.4)}
  at(0,-180,1+(on?.07*sin(T*6):0),()=>{el(0,0,38,37,'#fffaf0');st(INK,3.6);heart(23,'#ff5f86');st(INK,2.8);rr(-10,-5,20,7,2,'#fff');rr(-3.5,-11.5,7,20,2,'#fff')});
  if(label){g.font='29px Huninn,"PingFang TC",ui-rounded,sans-serif';g.textAlign='center';g.textBaseline='middle';rr(-49,-137,98,40,20,'#3fa596');st(INK,3);g.fillStyle='#fffaf0';g.fillText('診所',0,-116)}})}
/* 城堡，底部中央是原點，寬約 240、高約 270 */
function castleArt(x,y,s,lit=0){at(x,y,s,()=>{const w=lit?'#ffe27a':'#bfe4f5',roof=(x,y,w,h,c,d)=>{pa(lg(y-h,y,c,d),()=>{g.moveTo(x-w,y);g.quadraticCurveTo(x-w*.32,y-h*.45,x,y-h);g.quadraticCurveTo(x+w*.32,y-h*.45,x+w,y);g.quadraticCurveTo(x,y+9,x-w,y)});st(INK,3.4)},flag=(x,y,c)=>{ln([[x,y],[x,y-26]],INK,3.4);pa(c,()=>{const f=sin(T*5+x)*3;g.moveTo(x,y-26);g.quadraticCurveTo(x+13,y-30+f,x+25,y-19+f);g.lineTo(x,y-11);g.closePath()});st(INK,2.4)},win=(x,y,r)=>{rr(x-r,y-r*1.5,r*2,r*2.6,[r,r,2,2],w);st(INK,2.6)};
  if(lit)el(0,-110,190+sin(T*3)*8,170+sin(T*3)*8,'rgba(255,236,140,.4)');rr(-26,-196,52,130,6,lg(-196,-66,'#fff0f5','#f3c9dc'));st(INK,3.4);roof(0,-192,40,74,'#c89af0','#9a6fd6');flag(0,-262,'#ffd34d');win(0,-160,10);
  for(const k of[-1,1]){rr(k*84-25,-146,50,146,6,lg(-146,0,'#fff0f5','#f3c9dc'));st(INK,3.4);roof(k*84,-142,38,66,'#ff9fbc','#ec6f95');flag(k*84,-204,k<0?'#8fc4f2':'#8fd6b4');win(k*84,-104,9.5);win(k*84,-52,9.5)}
  rr(-66,-104,132,106,4,lg(-104,0,'#ffe3ec','#f7bfd3'));st(INK,3.4);for(let i=0;i<5;i++){rr(-66+i*28,-120,20,22,3,'#ffe3ec');st(INK,3)}rr(-62,-103,124,8,1,'#ffe3ec');win(-40,-66,9);win(40,-66,9);rr(-25,-66,50,68,[25,25,0,0],lit?'#fff0a8':'#b06f9a');st(INK,3.4);if(!lit)ln([[0,-64],[0,0]],INK,2.4);at(0,-84,1,()=>{heart(8.5,'#f0506a');st(INK,2.2)})})}
function homeA(){pa('#7fb069',()=>{g.moveTo(-178,0);g.quadraticCurveTo(-110,150,0,172);g.quadraticCurveTo(110,150,178,0)});st();el(0,0,180,34,'#cfe8a0');st();castleArt(-62,2,.92,0);clinicB(92,12,.66,1,0);for(const[x,c]of[[-158,'#ff9fbc'],[22,'#ffd34d'],[164,'#c89af0']])flo5(x,4,10,c)}
/* 遊樂園的小圖：溜滑梯＋氣球＋爆米花 */
function parkArt(R,u){for(let k=0;k<3;k++)balloon((k-1)*R*.52,-R*.38+abs(k-1)*R*.16+sin(T*1.6+k)*R*.05,u*.46,k*2+1);slide(-R*.3,R*.66,u*.62);cornBox(R*.45,R*.62,u*.6,'plain');for(let k=0;k<4;k++)bubble(-R*.1+k*R*.24,R*.3-((T*.13+sr(k))%1)*R*.9,R*(.07+sr(k)*.06),k)}
function homeDraw(dt){const s=wS(),y=port?H*.6:H*.74,q=homeSpots(),ball=ballOf()>=0,wq=waitQ();scenery('market',60,y,s);g.fillStyle='rgba(255,236,205,.28)';g.fillRect(0,0,W,H);
 if(ball&&rnd()<dt*2.2){const c=q[1];puff(c[0]+(rnd()-.5)*c[2]*2.4,c[1]-c[2]*(.8+rnd()*.6),18,[BC[Math.floor(rnd()*7)][1],'#fff','#ffd34d'],{v:200,g:130,l:1.2,s:6})}
 ring3(q,D.sel,dt,(i,R,u)=>{
  if(i===0){const c=u*.44;cart(R*.3,R*.72,c,{d:T*60,flags:min(5,done)});zoey(R*.3-222*c,R*.72+2*c,c,{push:true,walk:1,ph:T*7})}
  if(i===1)castleArt(0,R*.7,u*.56,ball);
  if(i===2)parkArt(R,u)},[['#7fccf0','#ffe9c4','#f3c68a'],ball?['#3a2a78','#c98ad0','#b7a4e6']:['#d3c4f7','#ffe3ee','#a5d58c'],['#8fd0f2','#ffe7d6','#9fd28a']]);
 const c=clinXY(),pr=D.sel===3?back(cl(D.st*4))*.1:0;clinicB(c.x,c.y,c.k*(1+pr),wq.length?1:0);
 for(const f of homeFr()){const[lv,x,Y,z,sick]=f,k=LEVELS[lv].a,t=D.fx&&D.fx[lv];animal(k,x,Y,z,sick?{ow:owOf(lv),hop:.16}:t!==undefined?{fx:{t}}:{hop:.3})}
 if(D.fx)for(const k in D.fx)if((D.fx[k]+=dt)>3.1)delete D.fx[k];
 const fs=port?min(W*.165,H*.085):min(W*.088,H*.1,80),ty=H*(port?.075:.085);g.textAlign='center';g.textBaseline='middle';g.font=fs+'px Huninn,"PingFang TC",ui-rounded,sans-serif';
 (port?['小羽的','冰淇淋車']:['小羽的冰淇淋車']).forEach((t,ln)=>{const ws=[...t].map(c=>g.measureText(c).width),tot=ws.reduce((a,b)=>a+b,0);let x=W/2-tot/2;[...t].forEach((c,i)=>{const cx=x+ws[i]/2,cy=ty+ln*fs*1.16+sin(T*2+i*.7)*3-sin((cx-W/2+tot/2)/tot*PI)*fs*.16;g.lineJoin='round';g.lineWidth=fs*.26;g.strokeStyle='#8f4637';g.strokeText(c,cx,cy+3);g.lineWidth=fs*.16;g.strokeStyle='#fff9ef';g.strokeText(c,cx,cy);g.fillStyle=['#e8685c','#f0943a','#d9608a'][(i+ln)%3];g.fillText(c,cx,cy);x+=ws[i]})});
 if(mute)at(W/2,ty+fs*(port?2.15:.95),.8,()=>{el(0,0,24,24,'rgba(255,249,239,.9)');st();pa(INK,()=>{g.moveTo(-13,-5);g.lineTo(-6,-5);g.lineTo(3,-12);g.lineTo(3,12);g.lineTo(-6,5);g.lineTo(-13,5)});ln([[8,-6],[16,6]],'#d9594c',4);ln([[16,-6],[8,6]],'#d9594c',4)})}
/* 逛太久了，手指改指左上角的小房子，才不會走進來出不去 */
const homeBtnHint=P=>{const b=btns()[0];return b?P(b[1]+10,b[2]+12):null};
const goStart=()=>PX.nx>=0&&done===(PX.nx+1)*5?go('bridge',PX.nx):go('map');
const goClinic=lv=>{const c=clinXY();D.sel=3;D.st=0;S.bell();party(c.x,c.y-120*c.k,16);en('clinicw');later(.8,()=>go('clinic',lv===undefined?{}:{lv}))};
function homeUp(){const h=hold;hold=0;if(h>1.2||tr||D.sel!==undefined)return;
 /* 首頁的朋友：小手指點到附近，就算最近的那一隻 */
 let f=null,fd=1e9;for(const q of homeFr()){const d=Math.hypot(ptr.x-q[1],ptr.y-q[2]+80*q[3]);if(d<fd){fd=d;f=q}}if(f&&fd<max(66*f[3],58)){if(f[4])return goClinic(f[0]);const k=LEVELS[f[0]].a;S.yay();en(k);favUp(k);D.fx[f[0]]=0;party(f[1],f[2]-100*f[3],10);return}
 const c=clinXY();if(abs(ptr.x-c.x)<136*c.k&&ptr.y>c.y-218*c.k)return goClinic();
 const q=homeSpots();let b=0,bd=1e9;q.forEach((c,i)=>{const d=Math.hypot(ptr.x-c[0],ptr.y-c[1])/c[2];if(d<bd){bd=d;b=i}});if(bd>1.3){S.wob();return}
 D.sel=b;D.st=0;S.pop();party(q[b][0],q[b][1],16);en(['go','castlew','park'][b]);later(.8,()=>{const i=ballOf();b===0?goStart():b===1?go(i>=0?'gala':'castle',i>=0?{isl:i}:undefined):go('park')})}
/* 手指先指最該去的地方：城堡亮燈 → 病人等看診 → 出發 */
function homeHint(P){if(D.sel!==undefined)return null;const q=homeSpots(),w=waitQ(),full=fullWait(),c=clinXY(),cp=()=>P(c.x+18*c.k,c.y-52*c.k),sp=i=>P(q[i][0]+q[i][2]*.62,q[i][1]+q[i][2]*.1);if(ballOf()>=0)return sp(1);if(full)return cp();if(PX.nx>=0)return sp(0);const n=Math.floor(T/1.7);return w.length?n%2?cp():sp(0):[0,1,0,3,0,2][n%6]===3?cp():sp([0,1,0,3,0,2][n%6])}

/* ========== 城堡：花園（動物）、衣櫃、舞會、寶石皇冠 ========== */
SCN.castle={song:'lav',init(){D={st:0,ct:-1};later(.6,()=>say('歡迎來到小羽的城堡！'))},
 crown:()=>port?[W*.5,H*.16,min(W/560,H/900)]:[W*.5,H*.16,min(H/760,W/1000)*.72],
 upd(dt){const w=D;if(w.ct>=0){w.cq=(w.cq||0)-dt;if(w.cq<=0){if(w.ct<min(10,PX.g.length)){w.ct++;w.cq=.85;en('n'+w.ct,0);S.note(w.ct%6);const[x,y,s]=SCN.castle.crown(),p=GEMP[GEMO[PX.g[w.ct-1]]];puff(x+p[0]*s,y+p[1]*s,10,[GEMC[PX.g[w.ct-1]],'#fff'],{v:150,k:'star',s:7,l:.9})}else{w.ct=-1;S.yay();en('good')}}}},
 draw(dt){const s=wS();sky2('#c9b4f2','#ffd9e8','#fff1da');for(let i=0;i<7;i++)at(((sr(i)*W*1.3+T*(5+i*2))%(W*1.3))-W*.15,H*(.1+sr(i+4)*.4),s*(.6+sr(i)*.5),()=>{el(0,0,80,26,'rgba(255,255,255,.8)');el(-26,-18,38,28,'rgba(255,255,255,.8)');el(26,-14,34,24,'rgba(255,255,255,.8)')});
  /* 兩側高塔和城牆 */
  const wy=H*(port?.94:.93),bh=H*(port?.5:.52);for(let i=0;i<Math.ceil(W/(76*s))+1;i++){rr(i*76*s-20*s,wy-bh-26*s,48*s,40*s,6*s,'#f9cfde');st(INK,3)}g.fillStyle=lg(wy-bh,wy,'#ffe3ec','#f3bfd3');g.fillRect(0,wy-bh,W,bh);ln([[0,wy-bh+13*s],[W,wy-bh+13*s]],INK,3);for(let j=0;j<8;j++)for(let i=0;i<12;i++)if(sr(i*8+j)>.62)rr((i+(j%2)*.5)*W/11,wy-bh+30*s+j*bh/8,W/15,bh/15,6*s,'rgba(255,255,255,.35)');g.fillStyle=lg(wy,H,'#b7dd8f','#93c873');g.fillRect(0,wy,W,H-wy);ln([[0,wy],[W,wy]],INK,3);for(let i=0;i<14;i++)flo5(W*(i+.5)/14,wy+(H-wy)*(.35+sr(i)*.4),7*s,['#ff9fbc','#ffd34d','#fff','#c89af0'][i%4]);
  ring3(homeSpots(),D.sel,dt,(i,R,u)=>{
   if(i===0){const a=(D.g3||(D.g3=(()=>{const z=pickFr();return z.length?z.slice(0,3):[0]})()));a.forEach((lv,j)=>animal(LEVELS[lv].a,(j-(a.length-1)/2)*R*.6,R*(.72+(j%2)*.14),u*.46,{hop:.5,happy:(T+j)%4<1.4}));for(let k=0;k<6;k++)flo5(-R*.8+k*R*.32,R*.9,u*8,['#ff9fbc','#ffd34d','#fff'][k%3])}
   if(i===1){const a=Object.keys(PX.own).flatMap(b=>(PX.own[b]||[]).map(i=>setsOf(b)[i])).filter(Boolean),q=a.length?a[Math.floor(T/1.9)%a.length]:null;ln([[-R*.7,-R*.52],[R*.7,-R*.52]],INK,u*7);ln([[-R*.7,-R*.52],[R*.7,-R*.52]],'#d99a6e',u*3.6);if(q)setIcon(q,0,R*.06,R*1.24);else wearIcon('d','day',0,R*.06,R*1.05)}
   if(i===2){for(const k of[-1,1])at(k*R*.62,-R*.42,u*.72,()=>{el(0,0,25,28,'#ffb13d');st();rr(-11,-32,22,7,2,'#ffd34d');rr(-11,25,22,7,2,'#ffd34d')},sin(T*1.5+k)*.1);zoey(-R*.26,R*.74,u*.5,{cheer:true,happy:true});animal(LEVELS[0].a,R*.34,R*.74,u*.5,{happy:1,hop:.8})}},[['#a9e2ea','#eafbe8','#9fd28a'],['#ffd3e2','#fff0f5','#f3c9b0'],['#4a3a9a','#e88aa5','#f2c4b0']]);
  const[x,y,z]=SCN.castle.crown();shine(x,y-30*z,z*.8,10);bigCrown(x,y+sin(T*1.6)*3*z,z,PX.g,D.ct>0?PX.g[D.ct-1]:-1,1.5)},
 down(){},up(){if(D.sel!==undefined)return;const[x,y,z]=SCN.castle.crown();if(abs(ptr.x-x)<130*z&&abs(ptr.y-y+30*z)<100*z){if(D.ct<0){S.bell();D.ct=0;D.cq=PX.g.length?.5:0;en('gemw')}return}const q=homeSpots();let b=0,bd=1e9;q.forEach((c,i)=>{const d=Math.hypot(ptr.x-c[0],ptr.y-c[1])/c[2];if(d<bd){bd=d;b=i}});if(bd>1.35){S.wob();return}D.sel=b;D.st=0;S.pop();party(q[b][0],q[b][1],16);en(['gardenw','closetw','dancew'][b]);later(.8,()=>b===0?go('garden'):b===1?go('closet'):go('gala',{isl:0,free:1}))},
 hint(P){if(D.sel!==undefined)return null;if((D.st||0)>16)return homeBtnHint(P);const c=homeSpots()[Math.floor(T/1.7)%3];return P(c[0]+c[2]*.62,c[1]+c[2]*.1)}};

const bigArrow=(x,y,r,k)=>at(x+sin(T*4)*3*(k?1:-1),y,r/40*(k?1:-1),()=>{el(0,4,40,40,'rgba(90,50,30,.3)');el(0,0,40,40,'#fffaf0');st(INK,3.6);pa('#ff8f9f',()=>{g.moveTo(-13,-21);g.lineTo(20,0);g.lineTo(-13,21);g.closePath()});st(INK,3)},0,r/40);
/* ---- 花園：一座島一頁，五隻動物；還沒來的是剪影 ---- */
SCN.garden={song:'bun',init(a){const l=PX.h.length?PX.h[PX.h.length-1]:max(0,done-1),b=a&&a.b!==undefined?a.b:isl(l);D={x:b,b,t:0,fx:{},mv:0,v:0,wob:{}};later(.6,()=>say('動物們都住在花園裡！'))},
 N:()=>Math.ceil(LEVELS.length/5),
 pos(k){const s=wS();return port?[W*[.25,.74,.5,.24,.76][k],H*[.5,.52,.665,.81,.825][k],s*.92]:[W*[.17,.335,.5,.665,.83][k],H*(k%2?.665:.815),s*.92]},
 arrow:k=>{const r=max(34,min(W,H)*.068);return[k?W-r*1.25:r*1.25,H*(port?.33:.42),r]},
 to(b){D.b=cl(b,0,SCN.garden.N()-1);S.tick()},
 upd(dt){const w=D;w.t+=dt;if(!(ptr.down&&w.dr))w.x=mix(w.x,w.b,1-Math.exp(-8*dt));for(const k in w.fx)if((w.fx[k]+=dt)>3.1)delete w.fx[k]},
 down(){const w=D;w.mv=0;w.dr=0;if(ptr.y>H-stH()-8){w.strip=1;return stDown()}w.strip=0;w.dr=1;w.x0=w.x;w.px0=ptr.x},
 move(dx,dy){const w=D;if(w.strip)return stMove();if(!w.dr)return;w.mv+=Math.hypot(dx,dy);w.x=cl(w.x0-(ptr.x-w.px0)/W,-.35,SCN.garden.N()-.65)},
 up(){const w=D,G=SCN.garden;if(w.strip){w.strip=0;const b=stUp();if(b!==null)G.to(b);return}w.dr=0;if(w.mv>14){const d=w.x-w.x0;G.to(abs(d)>.12?w.b+Math.sign(d):w.b);return}
  for(const k of[0,1]){const[x,y,r]=G.arrow(k);if((k?w.b<G.N()-1:w.b>0)&&Math.hypot(ptr.x-x,ptr.y-y)<r*1.4){S.pop();return G.to(w.b+(k?1:-1))}}
  let b=-1,bd=1e9;for(let k=0;k<5;k++){const[x,y,z]=G.pos(k),d=Math.hypot(ptr.x-x,ptr.y-y+92*z);if(d<bd){bd=d;b=k}}const lv=w.b*5+b;if(bd>105*G.pos(0)[2]||!LEVELS[lv]){S.note(Math.floor(rnd()*6));return}const k=LEVELS[lv].a;if(got(lv)){if(w.fx[lv]!==undefined&&w.fx[lv]<1)return;S.yay();en(k);favUp(k);w.fx[lv]=0;party(ptr.x,ptr.y-20,10)}else{S.wob();w.wob[lv]=T;en('findit')}},
 hint(P){const w=D;if(w.t>24)return homeBtnHint(P);for(let k=0;k<5;k++){const i=(k+Math.floor(T/3))%5;if(got(w.b*5+i)){const[x,y,z]=SCN.garden.pos(i);return P(x+20*z,y-80*z)}}const[x,y]=SCN.garden.arrow(w.b>0?0:1);return P(x+6,y+8)},
 draw(){const w=D,s=wS(),G=SCN.garden,gy=H*(port?.36:.52);scenery('garden',300+w.x*W/s*.9,gy,s);at(W*.5-(w.x-Math.round(w.x))*W*.12,gy+8*s,s*(port?.62:.7),()=>castleArt(0,0,1,0));
  for(let b=Math.floor(w.x);b<=Math.ceil(w.x);b++){if(b<0||b>=G.N())continue;const ox=(b-w.x)*W,I=ISLE[b],n=[0,1,2,3,4].filter(k=>got(b*5+k)).length;
   for(const k of port?[0,1,2,3,4]:[1,3,0,2,4]){const lv=b*5+k,l=LEVELS[lv];if(!l)continue;const[x,y,z]=G.pos(k);el(x+ox,y+4*z,66*z,15*z,'rgba(255,255,255,.4)');if(got(lv)){const t=w.fx[lv];animal(l.a,x+ox,y,z,{...owA(lv),...(t!==undefined?{fx:{t}}:{hop:.22})})}else{const m=silo('an'+l.a,190,190,()=>{g.scale(.66,.66);g.translate(0,136);AN[l.a]({look:[0,0]})},'#a9bf9c'),j=w.wob[lv]?sin((T-w.wob[lv])*28)*7*z*Math.exp(-(T-w.wob[lv])*3.5):0,q=z/.66;g.globalAlpha=.75;g.drawImage(m,x+ox-95*q+j,y-(95+136*.66)*q,190*q,190*q);g.globalAlpha=1;g.fillStyle='#fffdf0';g.font=62*z+'px Huninn,ui-rounded,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('？',x+ox+j,y-80*z)}}
   at(W/2+ox,H*(port?.135:.115),s*.95,()=>{g.font='36px Huninn,"PingFang TC",sans-serif';g.textAlign='center';g.textBaseline='middle';const t=I.name,tw=g.measureText(t).width+130;rr(-tw/2,-31,tw,62,28,'#fffaf0');st(INK,3.4);g.drawImage(isleIcon(b),-tw/2+8,-27,54,54);g.fillStyle='#8f4637';g.fillText(t,20,-7);for(let k=0;k<5;k++)at(-24+k*22,17,1,()=>{heart(7,k<n?'#ff5f86':'#e3d6cc');st(INK,1.6)})})}
  for(const k of[0,1]){if(k?w.b>=G.N()-1:w.b<=0)continue;const[x,y,r]=G.arrow(k);bigArrow(x,y,r,k)}
  isleStrip(w.b,b=>[0,1,2,3,4].some(k=>got(b*5+k)))}};
