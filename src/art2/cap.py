# record what the game draws for a few animals as a list of shapes (flattened outlines, colours, clips)
import json,time
from playwright.sync_api import sync_playwright
REC=r"""
(()=>{
 class Rec{
  constructor(){this.ops=[];this.m=new DOMMatrix();this.stk=[];this.clip_=[];this.globalAlpha=1;this.fillStyle='#000';this.strokeStyle='#000';this.lineWidth=1;this.lineCap='butt';this.lineJoin='miter';this.p=[];this.c=null;this.globalCompositeOperation='source-over';this.font='';this.textAlign='';this.textBaseline='';this.shadowBlur=0;this.shadowColor='';this.filter='none';this.imageSmoothingEnabled=true}
  save(){this.stk.push([this.m,this.clip_.slice(),this.globalAlpha,this.fillStyle,this.strokeStyle,this.lineWidth])}
  restore(){const s=this.stk.pop();if(s)[this.m,this.clip_,this.globalAlpha,this.fillStyle,this.strokeStyle,this.lineWidth]=s}
  translate(x,y){this.m=this.m.translate(x,y)} rotate(a){this.m=this.m.rotate(a*180/Math.PI)} scale(a,b){this.m=this.m.scale(a,b===undefined?a:b)}
  transform(a,b,c,d,e,f){this.m=this.m.multiply(new DOMMatrix([a,b,c,d,e,f]))} setTransform(a,b,c,d,e,f){this.m=typeof a==='object'?new DOMMatrix([a.a,a.b,a.c,a.d,a.e,a.f]):new DOMMatrix([a,b,c,d,e,f])} getTransform(){return this.m} resetTransform(){this.m=new DOMMatrix()}
  T(x,y){const m=this.m;return[+(m.a*x+m.c*y+m.e).toFixed(3),+(m.b*x+m.d*y+m.f).toFixed(3)]}
  beginPath(){this.p=[];this.c=null}
  moveTo(x,y){this.c=[this.T(x,y)];this.p.push(this.c);this.u=[x,y]} lineTo(x,y){if(!this.c)return this.moveTo(x,y);this.c.push(this.T(x,y));this.u=[x,y]}
  quadraticCurveTo(a,b,x,y){const[u,v]=this.u||[a,b];for(let i=1;i<=24;i++){const t=i/24,s=1-t;this.lineTo2(s*s*u+2*s*t*a+t*t*x,s*s*v+2*s*t*b+t*t*y)}this.u=[x,y]}
  bezierCurveTo(a,b,c,d,x,y){const[u,v]=this.u||[a,b];for(let i=1;i<=28;i++){const t=i/28,s=1-t;this.lineTo2(s*s*s*u+3*s*s*t*a+3*s*t*t*c+t*t*t*x,s*s*s*v+3*s*s*t*b+3*s*t*t*d+t*t*t*y)}this.u=[x,y]}
  lineTo2(x,y){if(!this.c){this.c=[];this.p.push(this.c)}this.c.push(this.T(x,y))}
  ellipse(x,y,rx,ry,r,a,b,cc){let d=b-a;if(cc)d=-(((a-b)%(2*Math.PI)+2*Math.PI)%(2*Math.PI)||2*Math.PI);else if(d>=2*Math.PI)d=2*Math.PI;else d=(d%(2*Math.PI)+2*Math.PI)%(2*Math.PI);const n=Math.max(8,Math.ceil(Math.abs(d)*14));for(let i=0;i<=n;i++){const t=a+d*i/n,X=rx*Math.cos(t),Y=ry*Math.sin(t),q=[x+X*Math.cos(r)-Y*Math.sin(r),y+X*Math.sin(r)+Y*Math.cos(r)];if(i===0&&!this.c)this.moveTo(...q);else this.lineTo(...q)}}
  arc(x,y,r,a,b,cc){this.ellipse(x,y,r,r,0,a,b,cc)}
  arcTo(a,b,c,d,r){this.lineTo(a,b)}
  rect(x,y,w,h){this.moveTo(x,y);this.lineTo(x+w,y);this.lineTo(x+w,y+h);this.lineTo(x,y+h);this.closePath()}
  roundRect(x,y,w,h,r){let q=Array.isArray(r)?r:[r];q=q.length===1?[q[0],q[0],q[0],q[0]]:q.length===2?[q[0],q[1],q[0],q[1]]:q.length===3?[q[0],q[1],q[2],q[1]]:q;if(w<0){x+=w;w=-w}if(h<0){y+=h;h=-h}const k=Math.min(1,w/Math.max(1e-6,q[0]+q[1]),w/Math.max(1e-6,q[2]+q[3]),h/Math.max(1e-6,q[0]+q[3]),h/Math.max(1e-6,q[1]+q[2]));q=q.map(v=>v*k);const P=Math.PI;this.c=null;this.moveTo(x+q[0],y);this.lineTo(x+w-q[1],y);this.arc(x+w-q[1],y+q[1],q[1],-P/2,0);this.lineTo(x+w,y+h-q[2]);this.arc(x+w-q[2],y+h-q[2],q[2],0,P/2);this.lineTo(x+q[3],y+h);this.arc(x+q[3],y+h-q[3],q[3],P/2,P);this.lineTo(x,y+q[0]);this.arc(x+q[0],y+q[0],q[0],P,P*1.5);this.closePath()}
  closePath(){if(this.c&&this.c.length){this.c.push(this.c[0].slice());this.c.closed=1;const s=this.c[0];this.c=null}}
  k(){return Math.sqrt(Math.abs(this.m.a*this.m.d-this.m.b*this.m.c))}
  sty(s){return typeof s==='string'?s:(s&&s.__g)||'#888'}
  add(o){o.a=this.globalAlpha;o.clip=this.clip_.map(q=>q);this.ops.push(o)}
  fill(){if(this.p.length)this.add({t:'fill',p:this.p.map(q=>q.slice()),c:this.sty(this.fillStyle)})}
  stroke(){if(this.p.length)this.add({t:'line',p:this.p.map(q=>q.slice()),c:this.sty(this.strokeStyle),w:this.lineWidth*this.k()})}
  clip(){this.clip_=this.clip_.concat([this.p.map(q=>q.slice())])}
  fillRect(x,y,w,h){const o=this.p,c=this.c;this.p=[];this.c=null;this.rect(x,y,w,h);this.fill();this.p=o;this.c=c}
  clearRect(){} strokeRect(){} drawImage(){} fillText(){} strokeText(){} measureText(){return{width:10}} setLineDash(){} getLineDash(){return[]}
  createLinearGradient(){const o={st:[],addColorStop(t,c){this.st.push([t,c]);this.__g=c}};return o} createRadialGradient(){return this.createLinearGradient()} createPattern(){return'#888'}
 }
 window.__rec=(fn)=>{const o=g,b=blob,e=eye;const R=new Rec();g=R;
  blob=(x,y,rx,ry,c,d,r=0)=>{R.beginPath();R.ellipse(x,y,rx,ry,r,0,7);R.add({t:'blob',p:R.p.map(q=>q.slice()),c,d,ctr:R.T(x,y),rx:rx*R.k(),ry:ry*R.k(),r});st()};
  eye=(x,y,r,o={},white=true)=>{R.add({t:'eye',ctr:R.T(x,y),r:r*R.k(),white,happy:!!o.happy,ec:o.ec||null})};
  try{fn()}finally{g=o;blob=b;eye=e}return R.ops};
 return 1})()
"""
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)[:300]));g.goto('http://localhost:8188/t.html');g.wait_for_function("window.__ev&&window.__ev('!!GI&&!!DI')",timeout=60000);ev=lambda q:g.evaluate("q=>window.__ev(q)",q)
    print(ev(REC));out={}
    ks=ev("LEVELS.map(l=>l.a)");print(ks[:60])
    ev("(()=>{T=0;LOOK={};return 0})()")
    for k in ks:
        try:out[k]=ev("window.__rec(()=>{T=0;animal('%s',0,0,1,{})})"%k);out[k+'_h']=ev("window.__rec(()=>{T=0;animal('%s',0,0,1,{happy:1,mouth:.8,up:1})})"%k)
        except Exception as x:print(k,str(x)[:160])
    json.dump(out,open('/tmp/art/animals.json','w'));print(len(out),e,{k:len(v) for k,v in list(out.items())[:12]});b.close()
