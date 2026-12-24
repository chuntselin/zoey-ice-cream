/* ========== 工具箱：用參數快速做出新動物與新甜點 ========== */
const ears2=(q,c)=>{const hy=q.hy||HEAD,x=q.ex||42,y=hy+(q.ey||-44),r=q.er||18,ec=q.ec||'#ffd0c0';for(const k of[-1,1]){if(q.ears==='round'){el(k*x,y,r,r,c);st();el(k*x,y+1,r*.55,r*.55,ec)}
 if(q.ears==='point'){pa(c,()=>{g.moveTo(k*(x-28),y+4);g.quadraticCurveTo(k*(x+4),y-r*2.3,k*(x+16),y+22);g.closePath()});st();pa(ec,()=>{g.moveTo(k*(x-16),y+4);g.quadraticCurveTo(k*(x+3),y-r*1.5,k*(x+9),y+16);g.closePath()})}
 if(q.ears==='flop'){el(k*(x+10),y+22,r*.8,r*1.7,q.fc||c,k*-.35);st()}if(q.ears==='long')at(k*(x-20),y,1,()=>{el(0,-r*1.6,r*.8,r*2.2,c);st();el(0,-r*1.5,r*.42,r*1.6,ec)},k*.18)
 if(q.ears==='side'){el(k*(x+18),y+16,r*1.3,r*.7,c,k*-.3);st();el(k*(x+18),y+17,r*.8,r*.36,ec,k*-.3)}
 if(q.ears==='horn'){pa(q.hc||'#f0dfc0',()=>{g.moveTo(k*(x-24),y+6);g.quadraticCurveTo(k*(x+10),y-6,k*(x+10),y-r*1.8);g.quadraticCurveTo(k*(x-6),y-18,k*(x-34),y-2);g.closePath()});st();el(k*(x+20),y+20,r,r*.62,c,k*-.3);st()}}};
function critter(o,q){const{c,d}=q,hw=q.hw||56,hh=q.hh||50,hy=q.hy||HEAD,E=q.gap||23,ey=hy+(q.eyy===undefined?-6:q.eyy),my=hy+(q.my===undefined?20:q.my);if(q.pre)q.pre(o);if(q.ears)ears2(q,q.earc||c);paws(o,q.pc||c);blob(0,-53,q.bw||44,q.bh||49,c,d);if(q.b)el(0,-46,(q.bw||44)*.62,(q.bh||49)*.68,q.b);if(q.body)q.body(o);
 blob(0,hy,hw,hh,c,d);if(q.mark){g.save();el(0,hy,hw,hh);g.clip();q.mark(o);g.restore();el(0,hy,hw,hh);st()}if(q.mz){el(0,my-2,q.mw||28,q.mh||20,q.mz);if(q.mzs)st(INK,2)}for(const k of[-1,1]){if(q.ck!==0)el(k*(hw*.68),hy+16,8,5.5,'rgba(244,130,120,.4)');eye(k*E,ey,q.er2||12,o)}
 if(q.nose==='tri'){pa(q.nc||'#e87f86',()=>{g.moveTo(-7,my-13);g.lineTo(7,my-13);g.lineTo(0,my-5);g.closePath()});st(INK,1.6)}else if(q.nose!=='none')el(0,my-11,q.nw||9,q.nh||6.5,q.nc||'#33211a');if(q.nose!=='beak')mouth(0,my,q.mo||12,o);if(q.post)q.post(o)}
/* 會張合的鳥嘴 */
const beak=(o,x,y,w,h,c,d)=>{const m=(o.chew?.3+.3*sin(T*16):max(o.mouth||0,o.happy?.5:0))*h*.9;pa(d,()=>{g.moveTo(x-w*.8,y);g.lineTo(x+w*.8,y);g.quadraticCurveTo(x+w*.3,y+h*.7+m,x,y+h*.8+m);g.quadraticCurveTo(x-w*.3,y+h*.7+m,x-w*.8,y)});st(INK,2);pa(c,()=>{g.moveTo(x-w,y);g.quadraticCurveTo(x,y-h*.8,x+w,y);g.quadraticCurveTo(x+w*.3,y+h*.5,x,y+h*.72);g.quadraticCurveTo(x-w*.3,y+h*.5,x-w,y)});st(INK,2)};
const wings=(o,c,d)=>{if(REC)REC.w=1;const f=o.happy?sin(T*18)*.8:sin(T*2)*.06;for(const k of[-1,1])at(k*42,-84,1,()=>{el(k*4,26,15,34,c,k*-.25);st();if(d)ln([[k*4,40],[k*8,54]],d,5)},k*-(f>0?f:0)*1.4)};
const birdFeet=c=>{for(const k of[-1,1])ln([[k*14,-12],[k*14,-2],[k*24,0]],c,6),ln([[k*14,-2],[k*4,0]],c,6)};
const ballG=(x,y,r,f,q=.93)=>{blob(x,y,r,r*q,FL[f].c,FL[f].d);el(x-r*.35,y-r*.38,r*.24,r*.14,'rgba(255,255,255,.6)',-.4)};
const whipT=(p,y0,w=1)=>{if(!p.cream)return;const n=p.cream*4;[[0,62,22],[-20,48,19],[-38,34,16],[-53,20,13]].forEach(([y,rx,ry],i)=>{const q=cl(n-i);if(q>0){blob(0,y0+y,rx*w*(.5+q*.5),ry*q,'#fffdf6','#ecdcc4',-.08);g.beginPath();g.ellipse(0,y0+y-1,rx*w*.7,ry*.5,-.08,PI*.1,PI*.8);st('#e6d3b6',3)}})};
const glassP=(a,b,t,h)=>()=>{g.beginPath();g.moveTo(-a,t);g.lineTo(a,t);g.lineTo(b,h);g.quadraticCurveTo(0,h+16,-b,h);g.closePath()};
const glassD=(P,body)=>{P();g.fillStyle='rgba(226,242,246,.75)';g.fill();g.save();P();g.clip();body();g.restore();P();st('#86aab6',5)};
const foot=(y,w=44)=>{rr(-8,y,16,26,4,'#cfe3e8');st(INK,2.4);el(0,y+30,w,9,'#dfeef1');st(INK,2.4)};
const plateB=y=>{el(0,y+6,126,19,'#e4eef0');st(INK,3);el(0,y,120,16,'#fff');st(INK,2);el(0,y-1,82,8,'#e9f1f2')};
const bowlF=(c,d)=>{pa(c,()=>{g.moveTo(-112,46);g.quadraticCurveTo(-104,136,-46,146);g.lineTo(46,146);g.quadraticCurveTo(104,136,112,46);g.closePath()});st(INK,3);rr(-117,40,234,14,7,d);st(INK,2.6);ln([[-88,72],[-72,110]],'rgba(255,255,255,.7)',8)};
const spoonS=(X,Y,L=150,c='#dba870')=>{ln([[X*1.3,Y-L],[X,Y]],INK,18);ln([[X*1.3,Y-L],[X,Y]],c,12)};
const P2=(k,p)=>{PATH[k]=typeof p==='string'?new Path2D(p):p};
const circP=(x,y,r)=>{const p=new Path2D();p.arc(x,y,r,0,7);return p},rectP=(x,y,w,h,r)=>{const p=new Path2D();p.roundRect(x,y,w,h,r);return p};
const wave=(c,y0=-52,h=64)=>{g.fillStyle=c;g.fillRect(-4,y0,212,h);for(let q=0;q<3;q++){pa(0,()=>{const y=y0+12+q*17;for(let k=0;k<4;k++){g.moveTo(k*50+sin(T+q)*8,y);g.quadraticCurveTo(k*50+14+sin(T+q)*8,y-7,k*50+28+sin(T+q)*8,y)}});st('rgba(255,255,255,.6)',3)}};
const mound=(i,c,h,v=30)=>pa(c,()=>{g.moveTo(-10,10);g.quadraticCurveTo(100,-h-sr(i)*v,214,10)});
/* 擠鮮奶油：任何杯子都能用 */
MACH.whip={g:[.22,1500],hold:.34,item:1,still:1,it:[34,1],hint:['tap',20,-196],say:'按住，擠奶油！',en:'cream',draw:(m,p)=>{const w=DISH[p.type].cy||-60;at(0,w+92,1,()=>bagM(m));if(m.press>.1&&p.cream<1){ln([[0,w-34-m.pg*44],[0,w+20-p.cream*50]],'#ecdcc4',20);ln([[0,w-34-m.pg*44],[0,w+20-p.cream*50]],'#fffdf6',15)}},upd:(dt,m,p)=>{p.cream=m.pg},goal:p=>{p.cream=1}};
const driftS=(x,y,n,k,c,o={})=>{for(let i=0;i<n;i++)ps.push({x:x+(rnd()-.5)*(o.w||200),y:y+(rnd()-.5)*(o.h||80),vx:(rnd()-.5)*(o.vx||120),vy:o.vy===undefined?-60-rnd()*80:o.vy*(.6+rnd()*.8),g:o.g===undefined?40:o.g,l:2.4,m:2.4,s:(o.s||13)*(.7+rnd()*.6),c:Array.isArray(c)?c[i%c.length]:c,k,r:rnd()*7})};
