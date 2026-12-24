/* ========== 進度代碼與進度卡 ==========
 代碼 = 三位數關卡 + 其餘進度 + 三碼檢查碼，例如 037-K7QF-2M9X-…，對照表在 CODE.md。
 相容規則：
 1. 新版一定讀得懂舊代碼：第 1 版的欄位順序和衣服編號不能改，只能往後加
 2. 新的收集品放在最後的擴充區（標籤 4 位元、長度 8 位元、內容）；舊遊戲看不懂的標籤會整段跳過，其他照樣讀回
 3. 截圖靠 QR 讀，和卡片長什麼樣子無關，改版面不影響舊截圖
 4. 每一版的代碼與截圖樣本在 tests/codes，上線前全部要讀得回來 */
const B32='0123456789ABCDEFGHJKMNPQRSTVWXYZ',CSITE='https://chuntselin.github.io/zoey-ice-cream/?c=';
const sumC=t=>{let h=2166136261;for(let i=0;i<t.length;i++){h^=t.charCodeAt(i);h=Math.imul(h,16777619)>>>0}h=(h^h>>>15)>>>0;return B32[h&31]+B32[h>>>5&31]+B32[h>>>10&31]};
/* 衣服編號：台灣島 0–5，之後每座島三套 6–62；皇冠和魔法棒用同一個編號 */
const wGid=(k,v)=>{for(const b in WEAR){const i=WEAR[b][k].indexOf(v);if(i>=0)return+b?3+b*3+i:i}return 63},wAt=n=>n<6?[0,n]:[1+Math.floor((n-6)/3),(n-6)%3];
function codeEnc(dn=done,P=PX){const bt=[],put=(v,n)=>{for(let i=n-1;i>=0;i--)bt.push(v>>i&1)};put(1,3);put(P.t,2);
 let N=Math.ceil(dn/5);for(const b in P.own)if(P.own[b].length)N=max(N,+b+1);for(const b of P.g)N=max(N,b+1);put(N,5);
 for(let b=0;b<N;b++){const n=b?3:6;let m=0;for(const i of P.own[b]||[])if(i<n)m|=1<<i;put(m,n);put(P.g.includes(b)?1:0,1)}
 const R=Object.keys(P.run).map(Number).sort((a,b)=>(b===P.lr)-(a===P.lr)||b-a).slice(0,3);put(R.length,2);for(const b of R){const r=P.run[b];put(b,5);put(r.w<0?7:r.w,3);for(const x of r.f)put(x?1:0,1);for(const x of r.c)put(x?1:0,1)}
 if(P.o){const q=[wGid('d',P.o.d),wGid('c',P.o.c),wGid('w',P.o.w)];put(1,1);if(q[0]===q[1]&&q[1]===q[2]){put(0,1);put(q[0],6)}else{put(1,1);for(const x of q)put(x,6)}}else put(0,1);
 if(P.nx>=0){put(1,1);put(P.nx,5)}else put(0,1);
 /* 擴充區：每一段是 1、標籤、長度、內容；最後一個 0 代表結束。目前沒有 */put(0,1);while(bt.length%5)bt.push(0);
 let s=String(dn).padStart(3,'0');for(let i=0;i<bt.length;i+=5)s+=B32[bt[i]*16+bt[i+1]*8+bt[i+2]*4+bt[i+3]*2+bt[i+4]];return s+sumC(s)}
/* 打錯也認得：O 當 0，I 和 L 當 1；大小寫、空格、橫線都不管 */
const codeOk=t=>{t=String(t).toUpperCase().replace(/[^0-9A-Z]/g,'').replace(/O/g,'0').replace(/[IL]/g,'1').replace(/U/g,'V');return t.length>8&&/^\d{3}/.test(t)&&sumC(t.slice(0,-3))===t.slice(-3)?t:null};
function codeDec(t){t=codeOk(t);if(!t)return null;const s=t.slice(0,-3),dn=+t.slice(0,3);
 const bt=[];for(const c of s.slice(3)){const v=B32.indexOf(c);if(v<0)return null;for(let i=4;i>=0;i--)bt.push(v>>i&1)}let p=0;const get=n=>{let v=0;while(n--)v=v*2+(bt[p++]||0);return v};if(get(3)!==1)return null;
 const P={o:null,g:[],s:{},t:get(2),own:{},rd:{},run:{},h:[],fav:{},nx:-1,lr:-1,v:2},N=get(5);
 for(let b=0;b<N;b++){const n=b?3:6,m=get(n),a=[];for(let i=0;i<n;i++)if(m>>i&1)a.push(i);if(a.length){P.own[b]=a;P.rd[b]=a.length;P.s[b]=1}if(get(1))P.g.push(b)}
 for(let j=0,k=get(2);j<k;j++){const b=get(5),w=get(3),f=[],c=[];for(let i=0;i<5;i++)f.push(get(1));for(let i=0;i<5;i++)c.push(get(1));P.run[b]={w:w===7?-1:w,f,c};P.s[b]=1;if(!j)P.lr=b}
 if(get(1)){const a=get(1)?[get(6),get(6),get(6)]:[get(6)],X=(k,i)=>{const[b,j]=wAt(a.length>1?a[i]:a[0]);return WEAR[b]&&WEAR[b][k][j]};P.o={d:X('d',0),c:X('c',1),w:X('w',2)}}if(get(1))P.nx=get(5);
 while(get(1)){const tag=get(4),n=get(8);/* 認得的標籤在這裡處理 */switch(tag){default:p+=n}if(p>bt.length)break}
 for(let i=0,n=min(dn,LEVELS.length);i<n;i++){const r=P.run[isl(i)];if(!r||P.rd[isl(i)]||r.c[i%5])P.h.push(i)}
 return{done:min(dn,LEVELS.length),look:{},cur:null,last:min(dn,LEVELS.length)-1,t:0,px:okPx(P)}}
const codeTxt=s=>s.slice(0,3)+'-'+s.slice(3).match(/.{1,4}/g).join('-'),nWear=P=>Object.values(P.own).reduce((a,b)=>a+b.length,0);
/* 讀回進度：只加不減，現在有的都留著 */
function joinSave(q){done=max(done,min(q.done,LEVELS.length));const p=q.px;mixPx(p);if(p.o)PX.o={...p.o};if(p.nx>=0&&PX.nx<0&&done===(p.nx+1)*5)PX.nx=p.nx;if(PX.lr<0)PX.lr=p.lr;save()}
/* ---------- QR code：版本 1–5、糾錯 L，剛好是單一區塊 ---------- */
const QRV=[0,[19,7],[34,10],[55,15],[80,20],[108,26]],QMASK=[(x,y)=>(x+y)%2===0,(x,y)=>y%2===0,x=>x%3===0,(x,y)=>(x+y)%3===0,(x,y)=>(Math.floor(x/3)+Math.floor(y/2))%2===0,(x,y)=>x*y%2+x*y%3===0,(x,y)=>(x*y%2+x*y%3)%2===0,(x,y)=>((x+y)%2+x*y%3)%2===0];
/* 固定圖形：F 標出哪些格子不是資料 */
function qrBase(v){const n=17+4*v,M=Array.from({length:n},()=>Array(n).fill(0)),F=Array.from({length:n},()=>Array(n).fill(0)),set=(x,y,b)=>{if(x>=0&&y>=0&&x<n&&y<n){M[y][x]=b?1:0;F[y][x]=1}};
 for(let i=0;i<n;i++){set(6,i,i%2===0);set(i,6,i%2===0)}for(const[a,b]of[[3,3],[n-4,3],[3,n-4]])for(let y=-4;y<=4;y++)for(let x=-4;x<=4;x++){const r=max(abs(x),abs(y));set(a+x,b+y,r!==2&&r!==4)}
 if(v>1)for(let y=-2;y<=2;y++)for(let x=-2;x<=2;x++)set(n-7+x,n-7+y,max(abs(x),abs(y))!==1);
 for(let i=0;i<9;i++){if(!F[8][i])set(i,8,0);if(!F[i][8])set(8,i,0)}for(let i=0;i<8;i++){set(n-1-i,8,0);set(8,n-1-i,0)}set(8,n-8,1);return{n,M,F,set}}
function qrWalk(n,F,fn){let i=0,up=true;for(let x=n-1;x>0;x-=2){if(x===6)x=5;for(let k=0;k<n;k++){const y=up?n-1-k:k;for(let j=0;j<2;j++)if(!F[y][x-j])fn(x-j,y,i++)}up=!up}}
function qrMake(txt){const by=[...new TextEncoder().encode(txt)];let v=1;while(v<6&&by.length+2>QRV[v][0])v++;if(v>5)return null;const[nd,ne]=QRV[v],b=[],put=(x,n)=>{for(let i=n-1;i>=0;i--)b.push(x>>i&1)};put(4,4);put(by.length,8);for(const x of by)put(x,8);for(let i=0;i<4&&b.length<nd*8;i++)b.push(0);while(b.length%8)b.push(0);
 const d=[];for(let i=0;i<b.length;i+=8)d.push(b.slice(i,i+8).reduce((a,c)=>a*2+c,0));for(let i=0;d.length<nd;i++)d.push(i%2?17:236);
 const E=[],L=[];for(let i=0,x=1;i<255;i++){E[i]=x;L[x]=i;x<<=1;if(x>255)x^=285}const mul=(a,c)=>a&&c?E[(L[a]+L[c])%255]:0;let G=[1];for(let i=0;i<ne;i++){const q=Array(G.length+1).fill(0);G.forEach((c,j)=>{q[j]^=c;q[j+1]^=mul(c,E[i])});G=q}
 const r=d.concat(Array(ne).fill(0));for(let i=0;i<nd;i++){const c=r[i];if(c)for(let j=0;j<G.length;j++)r[i+j]^=mul(G[j],c)}const cw=d.concat(r.slice(nd));
 let best=null;for(let m=0;m<8;m++){const{n,M,F,set}=qrBase(v);qrWalk(n,F,(x,y,i)=>{M[y][x]=(i<cw.length*8?cw[i>>3]>>7-(i&7)&1:0)^(QMASK[m](x,y)?1:0)});
  let q=8|m,e=q;for(let i=0;i<10;i++)e=e<<1^(e>>9)*1335;const f=(q<<10|e&1023)^21522,o=i=>f>>i&1;for(let i=0;i<6;i++)set(8,i,o(i));set(8,7,o(6));set(8,8,o(7));set(7,8,o(8));for(let i=9;i<15;i++)set(14-i,8,o(i));for(let i=0;i<8;i++)set(n-1-i,8,o(i));for(let i=8;i<15;i++)set(8,n-15+i,o(i));set(8,n-8,1);
  let p=0,k=0;const A=[M,M[0].map((_,x)=>M.map(R=>R[x]))];for(const R of A)for(const l of R){let run=1;for(let i=1;i<=n;i++)if(i<n&&l[i]===l[i-1])run++;else{if(run>4)p+=run-2;run=1}const s=l.join('');for(const t of['10111010000','00001011101'])for(let i=s.indexOf(t);i>=0;i=s.indexOf(t,i+1))p+=40}
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){k+=M[y][x];if(x&&y&&M[y][x]===M[y-1][x]&&M[y][x]===M[y][x-1]&&M[y][x]===M[y-1][x-1])p+=3}p+=Math.floor(abs(k*20/n/n-10))*10;if(!best||p<best.p)best={p,M,n}}return best}
/* 從截圖找出進度卡的 QR：先找三個角的方框，再逐格取樣。截圖沒有歪斜，所以不用做透視校正 */
function qrRead(px,w,h){const Y=new Uint8Array(w*h);for(let i=0;i<w*h;i++)Y[i]=(px[i*4]*3+px[i*4+1]*6+px[i*4+2])/10;
 for(const th of[128,90,170]){const C=[],near=(a,b,t)=>abs(a-b)<=t,five=(r,m)=>near(r[0],m,m*.6+.8)&&near(r[1],m,m*.6+.8)&&near(r[2],3*m,m*1.3+.8)&&near(r[3],m,m*.6+.8)&&near(r[4],m,m*.6+.8);
  const scan=(x,y,dx,dy,m)=>{/* 從中心往兩邊量，回傳五段長度和中心 */const lim=m*6,go=(d,c)=>{let n=0,i=d>0?c+1:c-1;const S=[0,0,0];let k=0,want=1;for(;n<lim;n++,i+=d){const X=dx?i:x,Z=dy?i:y;if(X<0||Z<0||X>=w||Z>=h)break;const b=Y[Z*w+X]<th?1:0;if(b!==want){if(++k>2)break;want=b}S[k]++}return S};const c=dx?x:y,A=go(-1,c),B=go(1,c);return{r:[A[2],A[1],A[0]+B[0]+1,B[1],B[2]],c:c+(B[0]-A[0])/2}};
  for(let y=0;y<h;y++){let x=0,R=[],o=y*w,b=Y[o]<th,s=0;for(x=1;x<=w;x++){const q=x<w?Y[o+x]<th:!b;if(q!==b){R.push([s,x-s,b]);s=x;b=q}}
   for(let i=0;i+4<R.length;i++){if(!R[i][2])continue;const r=[0,1,2,3,4].map(j=>R[i+j][1]),m=(r[0]+r[1]+r[2]+r[3]+r[4])/7;if(m<1.6||!five(r,m))continue;const cx=Math.round(R[i+2][0]+r[2]/2-.5),V=scan(cx,y,0,1,m),mv=V.r.reduce((a,c)=>a+c,0)/7;if(!five(V.r,mv)||!near(mv,m,m*.35+.5))continue;const cy=Math.round(V.c),Hh=scan(cx,cy,1,0,m),mh=Hh.r.reduce((a,c)=>a+c,0)/7;if(!five(Hh.r,mh))continue;
    const k=C.find(c=>near(c.x,Hh.c,m*2)&&near(c.y,V.c,m*2));if(k)k.n++;else C.push({x:Hh.c,y:V.c,m:(mh+mv)/2,n:1})}}
  for(const a of C)for(const b of C)for(const c of C){const d1=b.x-a.x,d2=c.y-a.y,m=(a.m+b.m+c.m)/3;if(d1<m*10||d2<m*10||!near(a.y,b.y,m*1.2)||!near(a.x,c.x,m*1.2)||!near(d1,d2,m*2))continue;
   for(let v=1;v<6;v++){const n=17+4*v,ux=d1/(n-7),uy=d2/(n-7);if(!near(ux,m,m*.14+.25))continue;const{F}=qrBase(v),B=[],gt=(i,j)=>{let k=0;for(const[p,q]of[[0,0],[.22,0],[-.22,0],[0,.22],[0,-.22]]){const X=Math.round(a.x+(i-3+p)*ux),Z=Math.round(a.y+(j-3+q)*uy);k+=X>=0&&Z>=0&&X<w&&Z<h&&Y[Z*w+X]<th?1:0}return k>2?1:0};qrWalk(n,F,(x,y)=>B.push([x,y,gt(x,y)]));
    for(const M of QMASK){const t=B.map(q=>q[2]^(M(q[0],q[1])?1:0)),g8=(i,l)=>{let z=0;for(let j=0;j<l;j++)z=z*2+t[i+j];return z};if(g8(0,4)!==4)continue;const len=g8(4,8);if(len+2>QRV[v][0])continue;let s='';for(let i=0;i<len;i++)s+=String.fromCharCode(g8(12+i*8,8));const z=/[?&]c=([0-9A-Za-z-]+)/.exec(s);if(z&&codeOk(z[1]))return z[1]}}}}
 return null}
/* ---------- 畫面 ---------- */
let TK={k:'',t:-9};
/* 代碼半秒重算一次，內容沒變就不重畫 QR */
function tkNow(){if(abs(T-TK.t)<.5&&TK.im)return TK;const k=codeEnc();if(k!==TK.k||!TK.im){const q=qrMake(CSITE+k),c=document.createElement('canvas'),z=8;c.width=c.height=(q.n+8)*z;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.width);x.fillStyle='#000';for(let i=0;i<q.n;i++)for(let j=0;j<q.n;j++)if(q.M[i][j])x.fillRect((j+4)*z,(i+4)*z,z,z);const t=codeTxt(k).split('-');TK={k,im:c,n:q.n+8,L:t}}TK.t=T;return TK}
const cFont=(n,b)=>{g.font=(b?'700 ':'')+n+'px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace'},hFont=n=>{g.font=n+'px Huninn,"PingFang TC",sans-serif'};
/* 畫 QR：格子對齊螢幕像素，縮小也不會糊 */
function qrDraw(x,y,w){const k=tkNow(),d=min(devicePixelRatio||1,2),M=g.getTransform(),sc=M.a/d,z=max(1,Math.floor(w*sc*d*1.06/k.n)),W2=z*k.n,X=Math.round(M.a*x+M.e-W2/2),Y=Math.round(M.d*y+M.f-W2/2);g.save();g.setTransform(1,0,0,1,0,0);g.imageSmoothingEnabled=false;g.drawImage(k.im,X,Y,W2,W2);g.restore();return W2/d/sc}
function codeRows(x,y,n,f,lh){const L=tkNow().L;cFont(f,1);g.textAlign='center';g.textBaseline='middle';g.fillStyle='#5a3a2c';const R=[];for(let i=0;i<L.length;i+=n)R.push(L.slice(i,i+n).join('-')+(i+n<L.length?'-':''));R.forEach((t,i)=>g.fillText(t,x,y+i*lh));return R.length}
/* 過關和拿到新衣服時，右上角貼一張小卡，截圖就留得住進度 */
function ticket(){const r=btnR(),L=tkNow().L,n=Math.ceil(L.length/3),tx=(x,y,f1,f2,dy,mw)=>{hFont(f1);g.textAlign='center';g.textBaseline='middle';g.fillStyle='#d9604f';g.fillText('過了 '+done+' 關',x,y);hFont(f2);g.fillStyle='#6b4636';g.fillText('寶石 '+PX.g.length+'  衣服 '+nWear(PX)+'  動物 '+PX.h.length,x,y+dy,mw)};g.save();
 if(port){const s=min(1.2,(W-r*5.4)/304,(H*.23-54*1.25*min(W/620,H/620)-r*.5)/120),lh=n>3?14:17;g.translate(W-300*s-r*.45,r*.4+SAT);g.scale(s,s);rr(3,6,300,118,16,'rgba(90,50,30,.22)');rr(0,0,300,118,16,'#fff');st(INK,3);qrDraw(59,59,108);tx(206,22,24,14.5,24,178);codeRows(206,85-(n-1)*lh/2,3,13.5,lh)}
 else{const s=min(W/1060,H/680),h=227+n*17;g.translate(W-158*s-r*.5,r*.55+SAT);g.scale(s,s);rr(3,6,158,h,16,'rgba(90,50,30,.22)');rr(0,0,158,h,16,'#fff');st(INK,3);tx(79,20,21,13,23,146);qrDraw(79,130,146);codeRows(79,217,3,13,17)}g.restore()}
SCN.card={song:'lav',init(){D={t:0,hd:0,tp:{}};later(.6,()=>say('這是小羽的進度卡！'))},
 geo(){const w=port?590:980,h=port?800:500,s=min((W-24)/w,(H-SAT-(port?120:78))/h);return{w,h,s,cx:W/2,cy:SAT+(H-SAT)*(port?.485:.48)+(port?14:12)*s}},
 /* 三樣收集品的位置 */
 pos(){return port?[[-190,-40],[0,-40],[190,-40]]:[[-118,92],[20,92],[158,92]]},
 bt(){const G=SCN.card.geo(),z=cl(G.s*1.1,.72,1),h=23*z;return[G.cx,min(H-h-5,G.cy+G.h/2*G.s+12+h),150*z,h]},
 inBt(){const[x,y,w,h]=SCN.card.bt();return abs(ptr.x-x)<w&&abs(ptr.y-y)<h+8},
 upd(dt){const w=D;w.t+=dt;w.hd=ptr.down&&w.on&&SCN.card.inBt()?w.hd+dt:max(0,w.hd-dt*3);if(w.hd>.9){w.hd=0;w.on=0;S.bell();askCode()}},
 down(){const w=D,G=SCN.card.geo();w.on=SCN.card.inBt();if(w.on)return;const x=(ptr.x-G.cx)/G.s,y=(ptr.y-G.cy)/G.s;SCN.card.pos().forEach(([a,b],i)=>{if(Math.hypot(x-a,y-b)<62){w.tp[i]=T;S.note(i*2);en(['gemsw','closetw','friendsw'][i]);party(ptr.x,ptr.y,8)}})},
 hint:P=>{const b=btns()[0];return D.t>9?P(b[1],b[2]):null},
 draw(){const w=D,G=SCN.card.geo(),I=ISLE[min(19,Math.floor(max(0,done-(done%5?0:1))/5))];sky2('#ffd9e4','#fff1d6','#d9f0e6');for(let i=0;i<16;i++)at(sr(i)*W,sr(i+30)*H,.5+sr(i+9)*.5,()=>i%2?heart(12,'rgba(255,150,170,.35)'):star(13,'rgba(255,205,90,.45)'),sin(T+i)*.3);
  at(G.cx,G.cy,G.s*back(cl(w.t*2.2)),()=>{const a=G.w/2,b=G.h/2;rr(-a+6,-b+10,G.w,G.h,40,'rgba(120,70,40,.2)');rr(-a,-b,G.w,G.h,40,'#fffaf0');st(INK,5);rr(-a+15,-b+15,G.w-30,G.h-30,30);g.setLineDash([3,11]);g.lineCap='round';st('#f2b48a',4.5);g.setLineDash([]);
   rr(-150,-b-26,300,58,29,'#f2867c');st(INK,4);hFont(33);g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fffaf0';g.fillText('小羽的進度卡',0,-b+4);
   const zx=port?-172:-348,zy=port?-116:178,zz=port?.8:1.3;el(zx,zy-(port?92:150),port?100:128,port?108:176,'#ffe3ea');st('#ffc4d2',4);el(zx,zy+2,(port?66:88),11,'rgba(120,70,60,.16)');zoey(zx,zy,zz,{happy:T%5<2.6,cheer:true});
   const tx=port?118:20,ty=port?-262:-128;g.textAlign='center';g.fillStyle='#8a5a44';hFont(27);g.fillText('過了',tx,ty-50);hFont(104);g.fillStyle='#e8685c';g.fillText(String(done),tx,ty+16);hFont(27);g.fillStyle='#8a5a44';g.fillText('關',tx+(done>99?104:done>9?78:50),ty+38);if(!port&&I){hFont(22);g.fillStyle='#a87b62';g.fillText(done?I.name:'還沒出發',tx,ty+88)}
   const val=[[PX.g.length,20],[nWear(PX),63],[PX.h.length,LEVELS.length]];SCN.card.pos().forEach(([x,y],i)=>{const k=w.tp[i]!==undefined?cl(1-(T-w.tp[i])*2.2):0;at(x,y,1+k*.14,()=>{rr(-58,-58,116,122,24,['#e7dcfb','#ffe0ea','#dcf2d8'][i]);st(INK,3);g.globalAlpha=val[i][0]?1:.35;if(i===0)gemBig(0,-16,.62,GEMC[(PX.g.length||1)-1],sin(T*2)*.1);if(i===1){if(GI)setIcon(PX.o||{d:'tw_red',c:'flo',w:'star'},0,-14,74)}if(i===2)animal(LEVELS[PX.h.length?PX.h[PX.h.length-1]:0].a,0,24,.36,{happy:k>0});g.globalAlpha=1;hFont(23);g.textAlign='center';g.textBaseline='middle';g.fillStyle='#6b4636';g.fillText(val[i][0]+' / '+val[i][1],0,44)})});
   const qx=port?0:348,qy=port?164:-62,qw=port?212:220;rr(qx-qw/2-8,qy-qw/2-8,qw+16,qw+16,18,'#fff');st(INK,3.4);qrDraw(qx,qy,qw);const n=port?4:3,m=codeRows(qx,port?306:88,n,port?25:22,port?32:28);const d=new Date();cFont(16);g.fillStyle='#b08a72';g.textAlign='center';g.fillText(d.getFullYear()+'/'+(d.getMonth()+1)+'/'+d.getDate()+' '+String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0')+'  v'+VER,qx,port?376:222)});
  const[x,y,bw,bh]=SCN.card.bt(),p=cl(w.hd/.9);rr(x-bw,y-bh,bw*2,bh*2,bh,'rgba(255,250,240,.92)');if(p>0){g.save();rr(x-bw,y-bh,bw*2,bh*2,bh);g.clip();g.fillStyle='#ffc4b8';g.fillRect(x-bw,y-bh,bw*2*p,bh*2);g.restore()}rr(x-bw,y-bh,bw*2,bh*2,bh);st('#c9a48e',2.4);hFont(bh*.78);g.textAlign='center';g.textBaseline='middle';g.fillStyle='#8a5a44';g.fillText('大人按住：讀回進度',x,y+1)}};
/* ---------- 讀回進度：大人用的小視窗 ---------- */
function askCode(){if(document.getElementById('rp'))return;const p=document.createElement('div');p.id='rp';p.innerHTML='<style>#rp{position:fixed;inset:0;z-index:9;display:flex;align-items:flex-start;justify-content:center;padding:calc(6vh + env(safe-area-inset-top)) 16px 16px;box-sizing:border-box;background:rgba(70,40,40,.45);overflow:auto;font:18px/1.5 Huninn,"PingFang TC",sans-serif;color:#5a3a2c}#rp *{box-sizing:border-box}#rp>div{width:min(460px,100%);background:#fffaf0;border:4px solid #5a3a2c;border-radius:28px;padding:20px 22px}#rp h2{margin:0 0 12px;font-size:26px;font-weight:400;text-align:center}#rp label,#rp button{display:block;width:100%;min-height:54px;padding:12px;border:3px solid #5a3a2c;border-radius:20px;font:inherit;font-size:20px;color:#5a3a2c;text-align:center;cursor:pointer}#rp label{background:#ffd98a}#rp label:focus-within,#rp button:focus-visible,#rp .t:focus{outline:4px solid #8fc9f0;outline-offset:2px}#rp label input{position:absolute;width:1px;height:1px;opacity:0}#rp .o{margin:12px 0 6px;text-align:center}#rp .t{width:100%;min-height:54px;padding:10px 12px;border:3px solid #c9a48e;border-radius:16px;background:#fff;color:#5a3a2c;font:700 20px ui-monospace,Menlo,monospace;text-transform:uppercase;text-align:center}#rp .m{min-height:54px;margin:10px 0;text-align:center}#rp .r{display:flex;gap:12px}#rp .n{background:#fff}#rp .y{background:#a9dcc4}#rp .y:disabled{opacity:.4}</style><div role="dialog" aria-modal="true" aria-labelledby="rph"><h2 id="rph">讀回進度</h2><label>選進度卡的截圖<input type="file" accept="image/*"></label><p class="o">或輸入代碼</p><input class="t" type="text" autocomplete="off" autocorrect="off" autocapitalize="characters" spellcheck="false" placeholder="037-XXXX-XXXX" aria-label="進度代碼"><p class="m" role="status"></p><div class="r"><button class="n" type="button">取消</button><button class="y" type="button" disabled>讀回</button></div></div>';
 const $=q=>p.querySelector(q),m=$('.m'),y=$('.y'),t=$('.t');let ok=null;const show=(k,bad)=>{ok=k?codeDec(k):null;y.disabled=!ok;m.textContent=ok?'過了 '+ok.done+' 關，寶石 '+ok.px.g.length+'、衣服 '+nWear(ok.px)+'、動物 '+ok.px.h.length+'。現在有的進度會保留。':codeOk(k)?'這張卡是比較新的版本做的。把遊戲關掉再打開，更新後再讀一次。':bad||''},end=()=>{p.remove();scrollTo(0,0);size();setTimeout(size,400)};
 for(const n of['keydown','keyup'])p.addEventListener(n,e=>e.stopPropagation());t.addEventListener('input',()=>show(t.value,t.value.replace(/[^0-9a-z]/gi,'').length>12?'代碼還不對，檢查有沒有漏字或打錯。':''));
 t.addEventListener('keydown',e=>{if(e.key==='Enter'&&ok)y.click()});$('.n').addEventListener('click',end);
 $('label input').addEventListener('change',async e=>{const f=e.target.files[0];if(!f)return;show('','讀取中…');let k=null;try{const u=URL.createObjectURL(f),im=new Image();await new Promise((a,b)=>{im.onload=a;im.onerror=b;im.src=u});URL.revokeObjectURL(u);const z=min(1,3000/max(im.naturalWidth,im.naturalHeight)),c=document.createElement('canvas');c.width=Math.round(im.naturalWidth*z);c.height=Math.round(im.naturalHeight*z);const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0,c.width,c.height);k=qrRead(x.getImageData(0,0,c.width,c.height).data,c.width,c.height)}catch(x){}e.target.value='';if(k)t.value=codeTxt(k.replace(/-/g,''));show(k||'','這張圖裡找不到進度卡。換一張截圖，或直接輸入代碼。')});
 y.addEventListener('click',()=>{if(!ok)return;joinSave(ok);end();S.yay();party(W/2,H*.4,40);say('進度讀回來了！');go('home')});document.body.appendChild(p)}
/* 最後一層備份：代碼也放進 cookie（save 每次都會更新）。主存檔和三份備份都不見時才用 */
const ckDir=()=>location.pathname.replace(/[^/]*$/,'')||'/',ckPut=()=>{document.cookie='zoey='+codeEnc()+';max-age=31536000;path='+ckDir()+';samesite=lax'+(location.protocol==='https:'?';secure':'')},ckGet=()=>(/(?:^|; )zoey=([0-9A-Z]+)/.exec(document.cookie)||[])[1];
try{const k=!rdS(SK)&&!BK.some(rdS)&&ckGet(),q=k&&codeDec(k);if(q)joinSave(q)}catch(e){}
/* 用相機掃進度卡會打開帶 ?c= 的網址：併進來，同一個代碼只併一次 */
try{const h=/[?#&]c=([\w-]+)/.exec(location.search+location.hash),q=h&&localStorage.getItem('zoey.imp')!==h[1]&&codeDec(h[1]);if(q){joinSave(q);localStorage.setItem('zoey.imp',h[1])}}catch(e){}
