# Home Screen icon: Zoey's head and shoulders, drawn by the game itself. usage: icon.py [try]  (try: only writes shots/icon_*.png to compare)
import sys,base64,io
from PIL import Image
from th import *
# head top to shoulders fills the picture; both pigtails stay clear of the corners that iOS rounds off
JS="""([S,o,bg])=>{const c=document.createElement('canvas');c.width=c.height=S;window.__ic=[c,S,o,bg];window.__ev(`(()=>{const[c,S,o,bg]=__ic,G=g,t=T,p=PX.o,tl=tail.map(q=>q.a);g=c.getContext('2d');T=1;PX.o=null;tail[0].a=.06;tail[1].a=-.06;try{
 const q=g.createRadialGradient(S*.5,S*.42,S*.05,S*.5,S*.5,S*.78);q.addColorStop(0,bg[0]);q.addColorStop(1,bg[1]);g.fillStyle=q;g.fillRect(0,0,S,S);
 g.save();g.translate(S*.5,S*.46);g.fillStyle=bg[2];for(let i=0;i<14;i++){g.rotate(Math.PI/7);g.beginPath();g.moveTo(0,0);g.lineTo(-S*.115,-S);g.lineTo(S*.115,-S);g.fill()}g.restore();
 const k=S*(o.k||.00222),X=S*.5-(o.cx||268)*k,Y=S*(o.top||.075)-34*k;/* art units -> icon */zoey(X+250*k,Y+925*k,k/.285,o);
 }finally{g=G;T=t;PX.o=p;tail.forEach((q,i)=>{q.a=tl[i]})}return 0})()`);return c.toDataURL('image/png')}"""
BEST=dict(k=.00238,top=.07)
P=['#fff6df','#ffb3c6','rgba(255,255,255,.28)'];Y=['#fffbe9','#ffd069','rgba(255,255,255,.35)'];B=['#eefaff','#8fd3ee','rgba(255,255,255,.30)']
with sync_playwright() as p:
    t=T(p,900,600,wait=False);draw=lambda o,bg,S=2048:Image.open(io.BytesIO(base64.b64decode(t.g.evaluate(JS,[S,o,bg]).split(',')[1]))).convert('RGB')
    if 'try' in sys.argv:
        for n,(o,bg) in dict(pink=(BEST,P),blue=(BEST,B),yellow=(BEST,Y),happy=(dict(happy=True,cx=262),P),flowers=(dict(crown='flo',top=.13,k=.0021),P)).items():draw(o,bg,1024).save(f'shots/icon_{n}.png')
    else:
        im=draw(BEST,P)
        for z in(512,192,180):im.resize((z,z),Image.LANCZOS).save(f'web/icon-{z}.png',optimize=True)
    print(t.e[:2]);t.b.close()
