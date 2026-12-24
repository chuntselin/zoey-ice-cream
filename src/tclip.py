# nothing may touch the edge of the picture it is drawn into (that means a part is cut off): 100 finished desserts, their map icons, island icons, crowns and wands
import sys,json
from th import *
JS="""(()=>{const hit=c=>{const w=c.width,h=c.height,k=document.createElement('canvas');k.width=w;k.height=h;const x=k.getContext('2d',{willReadFrequently:true});x.drawImage(c,0,0);const d=x.getImageData(0,0,w,h).data,s=[];const on=(i,j)=>d[(j*w+i)*4+3]>40;let l=0,r=0,t=0,b=0;for(let j=0;j<h;j++){l+=on(0,j)||on(1,j);r+=on(w-1,j)||on(w-2,j)}for(let i=0;i<w;i++){t+=on(i,0)||on(i,1);b+=on(i,h-1)||on(i,h-2)}if(l)s.push('left');if(r)s.push('right');if(t)s.push('top');if(b)s.push('bottom');return s.join('+')};
const out=[],add=(n,c)=>{const q=hit(c);if(q)out.push(n+' '+q)};
LEVELS.forEach((l,i)=>{const p=goal(i);compose(p);add('dessert '+(i+1),p.C);add('icon '+(i+1),goalIcon(i))});ISLE.forEach((q,i)=>add('island '+i,isleIcon(i)));
for(const id in {...MO,...MOF})add('ornament '+id,orn(id));return JSON.stringify(out)})()"""
with sync_playwright() as p:
    t=T(p,900,600,wait=False);r=json.loads(t.ev(JS));print('cut off:',r);t.b.close();sys.exit(bool(r))
