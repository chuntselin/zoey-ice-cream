/* ========== 進度代碼與進度卡 ==========
 短代碼 = 三位數關卡 + 其餘進度 + 三碼檢查碼，例如 037-683S-NJWW-…，手打用。
 完整區 = 動物顏色、愛心次數等短代碼放不下的，只在 QR 和 cookie 裡。所以截圖就是完整存檔。對照表在 CODE.md。
 相容規則：
 1. 新版一定讀得懂舊代碼：短代碼第 1 版的欄位順序和各種編號不能改，只能往後加
 2. 新的收集品放在完整區的新標籤（要能手打的才放短代碼的擴充區）；舊遊戲看不懂的標籤會整段跳過，其他照樣讀回
 3. 截圖靠 QR 讀，和卡片長什麼樣子無關，改版面不影響舊截圖
 4. 每一版的代碼與截圖樣本在 tests/codes，上線前全部要讀得回來；關卡、口味、衣服的順序也要和 ids.json 一樣 */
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
/* ---------- 完整區 ----------
 一段一段接起來：標籤 5 位元、長度 12 位元、內容；看不懂的標籤整段跳過。最後三碼是檢查碼，和短代碼一起算 */
/* 口味編號：只能往後加 */
const FLID='caramel cheese grape peach kiwi coco nut pist lemon stickw heartw umb flag water honey milk berry mango blue sesame choco matcha ice cherry pocky starw_w straw scarf_w hat_w nose_w star_w ring_w crown_w pcorn coc rainbow orangef apple pist2'.split(' '),FVB=[3,5,7,10];
function fullEnc(k=codeEnc(),P=PX,L=LOOK){const bt=[],put=(b,v,n)=>{for(let i=n-1;i>=0;i--)b.push(v>>i&1)},seg=(t,f)=>{const b=[];f((v,n)=>put(b,v,n));put(bt,t,5);put(bt,b.length,12);for(const x of b)bt.push(x)},q=codeDec(k).px,end=A=>A.reduce((m,x,i)=>x>0?i+1:m,0);
 /* 1 動物染的顏色：每一關 1 位元有沒有、7 位元口味 */const A=LEVELS.map(l=>FLID.indexOf(L[l.a])+1),n=end(A);if(n)seg(1,w=>{w(n,10);for(const x of A.slice(0,n))if(x){w(1,1);w(x-1,7)}else w(0,1)});
 /* 2 點愛心的次數：1 位元有沒有、2 位元大小、次數減 1 */const F=LEVELS.map(l=>min(999,P.fav[l.a]||0)),m=end(F);if(m)seg(2,w=>{w(m,10);for(const x of F.slice(0,m))if(x){const c=x<9?0:x<33?1:x<129?2:3;w(1,1);w(c,2);w(x-1,FVB[c])}else w(0,1)});
 /* 3 每座島玩過幾輪：只記和「拿到幾套衣服」不一樣的 */const D=Object.keys(WEAR).filter(b=>(P.rd[b]||0)!==(q.rd[b]||0));if(D.length)seg(3,w=>{for(const b of D){w(+b,6);w(min(63,P.rd[b]||0),6)}});
 /* 4 住進花園的動物：和推算的不一樣才記 */const H=LEVELS.map((_,i)=>P.h.includes(i)?1:0);if(H.some((x,i)=>x!==(q.h.includes(i)?1:0)))seg(4,w=>{w(H.length,10);for(const x of H)w(x,1)});
 /* 5 玩到一半的島：短代碼只放三座，其他的在這裡 */const E=Object.keys(P.run).filter(b=>!q.run[b]);if(E.length)seg(5,w=>{for(const b of E){const r=P.run[b];w(+b,6);w(r.w<0?7:r.w,3);for(const x of[...r.f,...r.c])w(x?1:0,1)}});
 if(!bt.length)return'';while(bt.length%5)bt.push(0);let s='';for(let i=0;i<bt.length;i+=5)s+=B32[bt[i]*16+bt[i+1]*8+bt[i+2]*4+bt[i+3]*2+bt[i+4]];return s+sumC(k+s)}
/* 短代碼 + 完整區 → 存檔；完整區壞掉就只用短代碼 */
function fullDec(k,x){const q=codeDec(k);if(!q||!x)return q;x=String(x).toUpperCase();const s=x.slice(0,-3),bt=[];if(x.length<8||sumC(codeOk(k)+s)!==x.slice(-3))return q;for(const c of s){const v=B32.indexOf(c);if(v<0)return q;for(let i=4;i>=0;i--)bt.push(v>>i&1)}
 let p=0;const P=q.px,get=n=>{let v=0;while(n--)v=v*2+(bt[p++]||0);return v};while(p+17<=bt.length){const t=get(5),n=get(12),e=p+n;if(!t||e>bt.length)break;
  if(t===1)for(let i=0,m=get(10);i<m;i++){if(get(1)){const f=FLID[get(7)];if(LEVELS[i]&&FL[f])q.look[LEVELS[i].a]=f}}
  else if(t===2)for(let i=0,m=get(10);i<m;i++){if(get(1)){const v=get(FVB[get(2)])+1;if(LEVELS[i])P.fav[LEVELS[i].a]=v}}
  else if(t===3)while(p+12<=e){const b=get(6),v=get(6);if(WEAR[b]){if(v){P.rd[b]=v;P.s[b]=1}else delete P.rd[b]}}
  else if(t===4){P.h=[];for(let i=0,m=get(10);i<m;i++)if(get(1)&&LEVELS[i])P.h.push(i)}
  else if(t===5)while(p+19<=e){const b=get(6),w=get(3),f=[],c=[];for(let i=0;i<5;i++)f.push(get(1));for(let i=0;i<5;i++)c.push(get(1));if(WEAR[b]){P.run[b]={w:w===7?-1:w,f,c};P.s[b]=1}}
  p=e}q.px=okPx(P);q.full=1;return q}
const codeTxt=s=>s.slice(0,3)+'-'+s.slice(3).match(/.{1,4}/g).join('-'),nWear=P=>Object.values(P.own).reduce((a,b)=>a+b.length,0);
/* 讀回進度：只加不減，現在有的都留著 */
function joinSave(q){done=max(done,min(q.done,LEVELS.length));LOOK={...q.look,...LOOK};const p=q.px;mixPx(p);if(p.o)PX.o={...p.o};if(p.nx>=0&&PX.nx<0&&done===(p.nx+1)*5)PX.nx=p.nx;if(PX.lr<0)PX.lr=p.lr;save()}
/* ---------- QR code：版本 1–16、糾錯 L。自己畫、自己讀，不用函式庫 ---------- */
/* 每一版：[資料碼字, 每塊的糾錯碼字, 塊數] */
const QRV=[0,[19,7,1],[34,10,1],[55,15,1],[80,20,1],[108,26,1],[136,18,2],[156,20,2],[194,24,2],[232,30,2],[274,18,4],[324,20,4],[370,24,4],[428,26,4],[461,30,4],[523,22,6],[589,24,6]],QVM=QRV.length-1,QMASK=[(x,y)=>(x+y)%2===0,(x,y)=>y%2===0,x=>x%3===0,(x,y)=>(x+y)%3===0,(x,y)=>(Math.floor(x/3)+Math.floor(y/2))%2===0,(x,y)=>x*y%2+x*y%3===0,(x,y)=>(x*y%2+x*y%3)%2===0,(x,y)=>((x+y)%2+x*y%3)%2===0],QAN='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ $%*+-./:';
const GE=[],GL=[];for(let i=0,x=1;i<255;i++){GE[i]=GE[i+255]=x;GL[x]=i;x<<=1;if(x>255)x^=285}const gm=(a,b)=>a&&b?GE[GL[a]+GL[b]]:0;
const qFmt=m=>{let e=8|m;for(let i=0;i<10;i++)e=e<<1^(e>>9)*1335;return((8|m)<<10|e&1023)^21522},QFP=[];for(let i=0;i<15;i++)QFP.push(i<6?[8,i]:i<7?[8,7]:i<8?[8,8]:i<9?[7,8]:[14-i,8]);
/* 固定圖形：F 標出哪些格子不是資料 */
const QBS=[];function qrBase(v){if(!QBS[v]){const n=17+4*v,M=Array.from({length:n},()=>Array(n).fill(0)),F=Array.from({length:n},()=>Array(n).fill(0)),set=(x,y,b)=>{if(x>=0&&y>=0&&x<n&&y<n){M[y][x]=b?1:0;F[y][x]=1}};
 for(let i=0;i<n;i++){set(6,i,i%2===0);set(i,6,i%2===0)}for(const[a,b]of[[3,3],[n-4,3],[3,n-4]])for(let y=-4;y<=4;y++)for(let x=-4;x<=4;x++){const r=Math.max(Math.abs(x),Math.abs(y));set(a+x,b+y,r!==2&&r!==4)}
 if(v>1){const k=Math.floor(v/7)+2,s=Math.floor((v*8+k*3+5)/(k*4-4))*2,A=[6];for(let i=k-1;i>0;i--)A.push(n-7-s*(i-1));for(const a of A)for(const b of A)if(!(a===6&&b===6||a===6&&b===n-7||a===n-7&&b===6))for(let y=-2;y<=2;y++)for(let x=-2;x<=2;x++)set(a+x,b+y,Math.max(Math.abs(x),Math.abs(y))!==1)}
 for(let i=0;i<9;i++){if(!F[8][i])set(i,8,0);if(!F[i][8])set(8,i,0)}for(let i=0;i<8;i++){set(n-1-i,8,0);set(8,n-1-i,0)}set(8,n-8,1);
 if(v>6){let e=v;for(let i=0;i<12;i++)e=e<<1^(e>>11)*7973;const f=v<<12|e;for(let i=0;i<18;i++){const a=n-11+i%3,b=Math.floor(i/3);set(a,b,f>>i&1);set(b,a,f>>i&1)}}QBS[v]={n,M,F}}
 const{n,M,F}=QBS[v];return{n,M:M.map(r=>r.slice()),F}}
function qrWalk(n,F,fn){let i=0,up=true;for(let x=n-1;x>0;x-=2){if(x===6)x=5;for(let k=0;k<n;k++){const y=up?n-1-k:k;for(let j=0;j<2;j++)if(!F[y][x-j])fn(x-j,y,i++)}up=!up}}
/* 資料碼字怎麼分塊、交錯：回傳 [塊, 塊內位置] 的順序 */
function qrOrder(v){const[nd,ne,B]=QRV[v],s=Math.floor(nd/B),l=B-nd%B,len=b=>s+(b>=l?1:0),R=[];for(let i=0;i<=s;i++)for(let b=0;b<B;b++)if(i<len(b))R.push([b,i]);for(let i=0;i<ne;i++)for(let b=0;b<B;b++)R.push([b,len(b)+i]);return{R,len,B,ne}}
/* txt 可以是好幾段；只有大寫、數字和 $%*+-./: 的段落用比較省的英數模式 */
function qrMake(...txt){const S=txt.map(t=>/^[0-9A-Z $%*+\-./:]*$/.test(t)?[2,[...t].map(c=>QAN.indexOf(c))]:[4,[...new TextEncoder().encode(t)]]),bits=v=>S.reduce((a,[m,d])=>a+4+(m===2?(v<10?9:11)+Math.floor(d.length/2)*11+d.length%2*6:(v<10?8:16)+d.length*8),0);
 let v=1;while(v<=QVM&&bits(v)>QRV[v][0]*8)v++;if(v>QVM)return null;const nd=QRV[v][0],b=[],put=(x,n)=>{for(let i=n-1;i>=0;i--)b.push(x>>i&1)};
 for(const[m,d]of S){put(m,4);if(m===2){put(d.length,v<10?9:11);for(let i=0;i<d.length;i+=2)i+1<d.length?put(d[i]*45+d[i+1],11):put(d[i],6)}else{put(d.length,v<10?8:16);for(const x of d)put(x,8)}}
 for(let i=0;i<4&&b.length<nd*8;i++)b.push(0);while(b.length%8)b.push(0);const D=[];for(let i=0;i<b.length;i+=8)D.push(b.slice(i,i+8).reduce((a,c)=>a*2+c,0));for(let i=0;D.length<nd;i++)D.push(i%2?17:236);
 const{R,len,B,ne}=qrOrder(v);let G=[1];for(let i=0;i<ne;i++){const q=Array(G.length+1).fill(0);G.forEach((c,j)=>{q[j]^=c;q[j+1]^=gm(c,GE[i])});G=q}
 const K=[];for(let k=0,o=0;k<B;k++){const d=D.slice(o,o+=len(k)),r=d.concat(Array(ne).fill(0));for(let i=0;i<d.length;i++){const c=r[i];if(c)for(let j=0;j<G.length;j++)r[i+j]^=gm(G[j],c)}K.push(d.concat(r.slice(d.length)))}const cw=R.map(([k,i])=>K[k][i]);
 let best=null;for(let m=0;m<8;m++){const{n,M,F}=qrBase(v);qrWalk(n,F,(x,y,i)=>{M[y][x]=(i<cw.length*8?cw[i>>3]>>7-(i&7)&1:0)^(QMASK[m](x,y)?1:0)});
  const f=qFmt(m);QFP.forEach(([x,y],i)=>{M[y][x]=f>>i&1});for(let i=0;i<8;i++)M[8][n-1-i]=f>>i&1;for(let i=8;i<15;i++)M[n-15+i][8]=f>>i&1;M[n-8][8]=1;
  let p=0,k=0;const A=[M,M[0].map((_,x)=>M.map(R=>R[x]))];for(const R of A)for(const l of R){let run=1;for(let i=1;i<=n;i++)if(i<n&&l[i]===l[i-1])run++;else{if(run>4)p+=run-2;run=1}const s=l.join('');for(const t of['10111010000','00001011101'])for(let i=s.indexOf(t);i>=0;i=s.indexOf(t,i+1))p+=40}
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){k+=M[y][x];if(x&&y&&M[y][x]===M[y-1][x]&&M[y][x]===M[y][x-1]&&M[y][x]===M[y-1][x-1])p+=3}p+=Math.floor(Math.abs(k*20/n/n-10))*10;if(!best||p<best.p)best={p,M,n,v}}return best}
/* 一塊碼字的糾錯（Reed–Solomon）：改得回來就回傳改好的，改不回來回傳 null */
function rsFix(c,ne){const n=c.length,S=[];let bad=0;for(let i=0;i<ne;i++){let v=0;for(const x of c)v=gm(v,GE[i])^x;S.push(v);bad|=v}if(!bad)return c;
 let C=[1],B=[1],L=0,m=1,b=1;for(let i=0;i<ne;i++){let d=S[i];for(let j=1;j<=L;j++)d^=gm(C[j]||0,S[i-j]);if(!d){m++;continue}const O=C.slice(),k=gm(d,GE[255-GL[b]]);for(let j=0;j<B.length;j++)C[j+m]=(C[j+m]||0)^gm(k,B[j]||0);if(2*L<=i){L=i+1-L;B=O;b=d;m=1}else m++}if(L*2>ne)return null;
 const W=[];for(let i=0;i<ne;i++){let v=0;for(let j=0;j<=i&&j<C.length;j++)v^=gm(C[j]||0,S[i-j]);W.push(v)}
 const out=c.slice();let hit=0;for(let p=0;p<n;p++){const X=(255-p)%255;let v=0;for(let j=0;j<C.length;j++)v^=gm(C[j]||0,GE[X*j%255]);if(v)continue;hit++;let o=0,e=0;for(let j=0;j<ne;j++)o^=gm(W[j],GE[X*j%255]);for(let j=1;j<C.length;j+=2)e^=gm(C[j]||0,GE[X*(j-1)%255]);if(!e)return null;out[n-1-p]^=gm(gm(GE[p],o),GE[255-GL[e]])}
 return hit===L?out:null}
/* 取樣好的格子 → 文字 */
function qrBits(v,gt){const{n,F}=qrBase(v);let f=0;QFP.forEach(([x,y],i)=>{f|=gt(x,y)<<i});let m=-1,bd=4;for(let i=0;i<8;i++){let d=0;for(let q=f^qFmt(i);q;q&=q-1)d++;if(d<bd){bd=d;m=i}}if(m<0)return null;
 const{R,len,B,ne}=qrOrder(v),cw=Array(R.length).fill(0);qrWalk(n,F,(x,y,i)=>{if(i<cw.length*8&&gt(x,y)^(QMASK[m](x,y)?1:0))cw[i>>3]|=128>>(i&7)});const K=Array.from({length:B},()=>[]);R.forEach(([k,i],j)=>{K[k][i]=cw[j]});
 const D=[];for(let k=0;k<B;k++){const q=rsFix(K[k],ne);if(!q)return null;for(let i=0;i<len(k);i++)D.push(q[i])}
 let p=0;const get=n=>{let z=0;while(n--){z=z*2+(D[p>>3]>>7-(p&7)&1);p++}return z},out=[];while(p+4<=D.length*8){const k=get(4);if(!k)break;if(k===4){const l=get(v<10?8:16);if(p+l*8>D.length*8)return null;for(let i=0;i<l;i++)out.push(get(8))}else if(k===2){const l=get(v<10?9:11);for(let i=0;i<l;i+=2){if(p+(i+1<l?11:6)>D.length*8)return null;const z=get(i+1<l?11:6);for(const c of i+1<l?[Math.floor(z/45),z%45]:[z]){if(c>44)return null;out.push(QAN.charCodeAt(c))}}}else return null}
 return new TextDecoder().decode(new Uint8Array(out))}
/* 從截圖找出進度卡的 QR：先找三個角的方框，再逐格取樣。截圖沒有歪斜，所以不用做透視校正。want 決定讀到的文字是不是要的 */
function qrText(px,w,h,want){const Y=new Uint8Array(w*h);for(let i=0;i<w*h;i++)Y[i]=(px[i*4]*3+px[i*4+1]*6+px[i*4+2])/10;
 for(const th of[128,90,170]){const C=[],near=(a,b,t)=>Math.abs(a-b)<=t,five=(r,m)=>near(r[0],m,m*.6+.8)&&near(r[1],m,m*.6+.8)&&near(r[2],3*m,m*1.3+.8)&&near(r[3],m,m*.6+.8)&&near(r[4],m,m*.6+.8);
  const scan=(x,y,dx,dy,m)=>{/* 從中心往兩邊量，回傳五段長度和中心 */const lim=m*6,go=(d,c)=>{let n=0,i=d>0?c+1:c-1;const S=[0,0,0];let k=0,want=1;for(;n<lim;n++,i+=d){const X=dx?i:x,Z=dy?i:y;if(X<0||Z<0||X>=w||Z>=h)break;const b=Y[Z*w+X]<th?1:0;if(b!==want){if(++k>2)break;want=b}S[k]++}return S};const c=dx?x:y,A=go(-1,c),B=go(1,c);return{r:[A[2],A[1],A[0]+B[0]+1,B[1],B[2]],c:c+(B[0]-A[0])/2}};
  for(let y=0;y<h;y++){let x=0,R=[],o=y*w,b=Y[o]<th,s=0;for(x=1;x<=w;x++){const q=x<w?Y[o+x]<th:!b;if(q!==b){R.push([s,x-s,b]);s=x;b=q}}
   for(let i=0;i+4<R.length;i++){if(!R[i][2])continue;const r=[0,1,2,3,4].map(j=>R[i+j][1]),m=(r[0]+r[1]+r[2]+r[3]+r[4])/7;if(m<1.4||!five(r,m))continue;const cx=Math.round(R[i+2][0]+r[2]/2-.5),V=scan(cx,y,0,1,m),mv=V.r.reduce((a,c)=>a+c,0)/7;if(!five(V.r,mv)||!near(mv,m,m*.35+.5))continue;const cy=Math.round(V.c),Hh=scan(cx,cy,1,0,m),mh=Hh.r.reduce((a,c)=>a+c,0)/7;if(!five(Hh.r,mh))continue;
    const k=C.find(c=>near(c.x,Hh.c,m*2)&&near(c.y,V.c,m*2));if(k)k.n++;else C.push({x:Hh.c,y:V.c,m:(mh+mv)/2,n:1})}}
  for(const a of C)for(const b of C)for(const c of C){const d1=b.x-a.x,d2=c.y-a.y,m=(a.m+b.m+c.m)/3;if(d1<m*10||d2<m*10||!near(a.y,b.y,m*1.2)||!near(a.x,c.x,m*1.2)||!near(d1,d2,m*2))continue;
   for(let v=1;v<=QVM;v++){const n=17+4*v,ux=d1/(n-7),uy=d2/(n-7);if(!near(ux,m,m*.14+.25))continue;
    const gt=(i,j)=>{let k=0;for(const[p,q]of[[0,0],[.22,0],[-.22,0],[0,.22],[0,-.22]]){const X=Math.round(a.x+(i-3+p)*ux),Z=Math.round(a.y+(j-3+q)*uy);k+=X>=0&&Z>=0&&X<w&&Z<h&&Y[Z*w+X]<th?1:0}return k>2?1:0},s=qrBits(v,gt);if(s&&want(s))return s}}}
 return null}
/* 截圖 → [短代碼, 完整區] */
function qrRead(px,w,h){let r=null;qrText(px,w,h,s=>{const c=/[?&]c=([0-9A-Za-z-]+)/.exec(s),x=/[?&]x=([0-9A-Z]+)/.exec(s);if(!c||!codeOk(c[1]))return 0;r=[c[1],x?x[1]:''];return 1});return r}
/* ---------- 畫面 ---------- */
let TK={k:'',t:-9};
/* 代碼半秒重算一次，內容沒變就不重畫 QR */
function tkNow(){if(abs(T-TK.t)<.5&&TK.im)return TK;const k=codeEnc(),f=fullEnc(k);if(k!==TK.k||f!==TK.f||!TK.im){const q=f?qrMake(CSITE,k,'&x=',f):qrMake(CSITE,k),c=document.createElement('canvas'),z=8;c.width=c.height=(q.n+4)*z;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.width);x.fillStyle='#000';for(let i=0;i<q.n;i++)for(let j=0;j<q.n;j++)if(q.M[i][j])x.fillRect((j+2)*z,(i+2)*z,z,z);const t=codeTxt(k).split('-');TK={k,f,im:c,n:q.n+4,L:t}}TK.t=T;return TK}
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
   hFont(20);g.fillStyle='#a87b62';if(port){g.fillText('截圖下來',tx,ty+98);g.fillText('就是完整存檔',tx,ty+126)}else g.fillText('截圖下來就是完整存檔',tx,200);
   const val=[[PX.g.length,20],[nWear(PX),63],[PX.h.length,LEVELS.length]];SCN.card.pos().forEach(([x,y],i)=>{const k=w.tp[i]!==undefined?cl(1-(T-w.tp[i])*2.2):0;at(x,y,1+k*.14,()=>{rr(-58,-58,116,122,24,['#e7dcfb','#ffe0ea','#dcf2d8'][i]);st(INK,3);g.globalAlpha=val[i][0]?1:.35;if(i===0)gemBig(0,-16,.62,GEMC[(PX.g.length||1)-1],sin(T*2)*.1);if(i===1){if(GI)setIcon(PX.o||{d:'tw_red',c:'flo',w:'star'},0,-14,74)}if(i===2)animal(LEVELS[PX.h.length?PX.h[PX.h.length-1]:0].a,0,24,.36,{happy:k>0});g.globalAlpha=1;hFont(23);g.textAlign='center';g.textBaseline='middle';g.fillStyle='#6b4636';g.fillText(val[i][0]+' / '+val[i][1],0,44)})});
   const qx=port?0:348,qy=port?164:-62,qw=port?212:220;rr(qx-qw/2-12,qy-qw/2-12,qw+24,qw+24,20,'#fff');st(INK,3.4);qrDraw(qx,qy,qw);const n=port?4:3,m=codeRows(qx,port?306:88,n,port?25:22,port?32:28);const d=new Date();cFont(16);g.fillStyle='#b08a72';g.textAlign='center';g.fillText(d.getFullYear()+'/'+(d.getMonth()+1)+'/'+d.getDate()+' '+String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0')+'  v'+VER,qx,port?376:222)});
  const[x,y,bw,bh]=SCN.card.bt(),p=cl(w.hd/.9);rr(x-bw,y-bh,bw*2,bh*2,bh,'rgba(255,250,240,.92)');if(p>0){g.save();rr(x-bw,y-bh,bw*2,bh*2,bh);g.clip();g.fillStyle='#ffc4b8';g.fillRect(x-bw,y-bh,bw*2*p,bh*2);g.restore()}rr(x-bw,y-bh,bw*2,bh*2,bh);st('#c9a48e',2.4);hFont(bh*.78);g.textAlign='center';g.textBaseline='middle';g.fillStyle='#8a5a44';g.fillText('大人按住：讀回進度',x,y+1)}};
/* ---------- 讀回進度：大人用的小視窗 ---------- */
function askCode(){if(document.getElementById('rp'))return;const p=document.createElement('div');p.id='rp';p.innerHTML='<style>#rp{position:fixed;inset:0;z-index:9;display:flex;align-items:flex-start;justify-content:center;padding:calc(6vh + env(safe-area-inset-top)) 16px 16px;box-sizing:border-box;background:rgba(70,40,40,.45);overflow:auto;font:18px/1.5 Huninn,"PingFang TC",sans-serif;color:#5a3a2c}#rp *{box-sizing:border-box}#rp>div{width:min(460px,100%);background:#fffaf0;border:4px solid #5a3a2c;border-radius:28px;padding:20px 22px}#rp h2{margin:0 0 12px;font-size:26px;font-weight:400;text-align:center}#rp label,#rp button{display:block;width:100%;min-height:54px;padding:12px;border:3px solid #5a3a2c;border-radius:20px;font:inherit;font-size:20px;color:#5a3a2c;text-align:center;cursor:pointer}#rp label{background:#ffd98a}#rp label:focus-within,#rp button:focus-visible,#rp .t:focus{outline:4px solid #8fc9f0;outline-offset:2px}#rp label input{position:absolute;width:1px;height:1px;opacity:0}#rp .o{margin:12px 0 6px;text-align:center}#rp .t{width:100%;min-height:54px;padding:10px 12px;border:3px solid #c9a48e;border-radius:16px;background:#fff;color:#5a3a2c;font:700 20px ui-monospace,Menlo,monospace;text-transform:uppercase;text-align:center}#rp .m{min-height:54px;margin:10px 0;text-align:center}#rp .r{display:flex;gap:12px}#rp .n{background:#fff}#rp .y{background:#a9dcc4}#rp .y:disabled{opacity:.4}</style><div role="dialog" aria-modal="true" aria-labelledby="rph"><h2 id="rph">讀回進度</h2><label>選進度卡的截圖<input type="file" accept="image/*"></label><p class="o">或輸入代碼（不含動物顏色和愛心）</p><input class="t" type="text" autocomplete="off" autocorrect="off" autocapitalize="characters" spellcheck="false" placeholder="037-XXXX-XXXX" aria-label="進度代碼"><p class="m" role="status"></p><div class="r"><button class="n" type="button">取消</button><button class="y" type="button" disabled>讀回</button></div></div>';
 const $=q=>p.querySelector(q),m=$('.m'),y=$('.y'),t=$('.t');let ok=null,px=['',''];const show=(k,bad)=>{ok=k?fullDec(k,codeOk(k)===px[0]?px[1]:''):null;y.disabled=!ok;m.textContent=ok?'過了 '+ok.done+' 關，寶石 '+ok.px.g.length+'、衣服 '+nWear(ok.px)+'、動物 '+ok.px.h.length+(ok.full?'，還有動物的顏色和愛心':'')+'。現在有的進度會保留。':codeOk(k)?'這張卡是比較新的版本做的。把遊戲關掉再打開，更新後再讀一次。':bad||''},end=()=>{p.remove();scrollTo(0,0);size();setTimeout(size,400)};
 for(const n of['keydown','keyup'])p.addEventListener(n,e=>e.stopPropagation());t.addEventListener('input',()=>show(t.value,t.value.replace(/[^0-9a-z]/gi,'').length>12?'代碼還不對，檢查有沒有漏字或打錯。':''));
 t.addEventListener('keydown',e=>{if(e.key==='Enter'&&ok)y.click()});$('.n').addEventListener('click',end);
 $('label input').addEventListener('change',async e=>{const f=e.target.files[0];if(!f)return;show('','讀取中…');let k=null;try{const u=URL.createObjectURL(f),im=new Image();await new Promise((a,b)=>{im.onload=a;im.onerror=b;im.src=u});URL.revokeObjectURL(u);const z=min(1,3000/max(im.naturalWidth,im.naturalHeight)),c=document.createElement('canvas');c.width=Math.round(im.naturalWidth*z);c.height=Math.round(im.naturalHeight*z);const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0,c.width,c.height);k=qrRead(x.getImageData(0,0,c.width,c.height).data,c.width,c.height)}catch(x){}e.target.value='';if(k){px=[codeOk(k[0]),k[1]];t.value=codeTxt(px[0])}show(k?k[0]:'','這張圖裡找不到進度卡。換一張截圖，或直接輸入代碼。')});
 y.addEventListener('click',()=>{if(!ok)return;joinSave(ok);end();S.yay();party(W/2,H*.4,40);say('進度讀回來了！');go('home')});document.body.appendChild(p)}
/* 最後一層備份：代碼也放進 cookie（save 每次都會更新）。主存檔和三份備份都不見時才用 */
const ckDir=()=>location.pathname.replace(/[^/]*$/,'')||'/',ckPut=()=>{const k=codeEnc();document.cookie='zoey='+k+'.'+fullEnc(k)+';max-age=31536000;path='+ckDir()+';samesite=lax'+(location.protocol==='https:'?';secure':'')},ckGet=()=>/(?:^|; )zoey=([0-9A-Z]+)\.?([0-9A-Z]*)/.exec(document.cookie);
try{const k=!rdS(SK)&&!BK.some(rdS)&&ckGet(),q=k&&fullDec(k[1],k[2]);if(q)joinSave(q)}catch(e){}
/* 用相機掃進度卡會打開帶 ?c= 的網址：併進來，同一個代碼只併一次 */
try{const u=location.search+location.hash,h=/[?#&]c=([\w-]+)/.exec(u),x=(/[?#&]x=(\w+)/.exec(u)||['',''])[1],q=h&&localStorage.getItem('zoey.imp')!==h[1]+x.slice(-3)&&fullDec(h[1],x);if(q){joinSave(q);localStorage.setItem('zoey.imp',h[1]+x.slice(-3))}}catch(e){}
