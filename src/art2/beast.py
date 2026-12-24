# paint one animal from the recorded shapes
import sys,json,time;sys.path.insert(0,'/tmp/art/lib')
from paint import *
AN=json.load(open('/tmp/art/animals.json'))
def beast(key,sc=3.,look=(0,0),iris='#5a3420',lash=False,skip=(),fur=None,recolor=None,k=1.,dens=1.,L_=(5.5,10),horn=(),post=None,smooth=()):
    ops=AN[key];X=[p for o in ops if 'p' in o for q in o['p'] for p in q];xs=[p[0] for p in X];ys=[p[1] for p in X];pad=30;x0,y0,x1,y1=min(xs)-pad,min(ys)-pad,max(xs)+pad,max(ys)+pad;W,H=int((x1-x0)*sc),int((y1-y0)*sc);S=Sprite(W,H,sc,-x0*sc,-y0*sc);n=len(ops);i=0;box=lambda pp:np.array([f([p[k] for q in pp for p in q]) for f in(min,max) for k in(0,1)]);vol=[]          # outlines of furry parts: when the game draws one again, it is skipped
    while i<n:
        o=ops[i];nx=ops[i+1] if i+1<n else None;solid=nx is not None and nx['t']=='line' and 'p' in o and nx['p']==o['p'] and o['t']!='line'
        if i in skip or (i==0 and o['t']=='fill' and o['c'].startswith('rgba(80')):i+=1;continue
        if o['t']=='eye':S.eye(*o['ctr'],o['r'],o['happy'],iris,(1 if o['ctr'][0]>0 else -1) if lash else False,look)
        elif o['t'] in('fill','blob'):
            c,a=col(o['c']);a*=o['a'];m=S.m(o['p'],o['clip'])
            if recolor:c=recolor(i,c)
            area=float(m.sum())/sc**2;dark=c.max()<.34;xs_=[p[0] for q in o['p'] for p in q];ys_=[p[1] for q in o['p'] for p in q];bw,bh=max(xs_)-min(xs_),max(ys_)-min(ys_);cx,cy=(max(xs_)+min(xs_))/2,(max(ys_)+min(ys_))/2
            red=abs(c-A(.549,.184,.208)).max()<.06 or (c[0]-c[1]>.32 and o['clip'] and area<900)
            if i in horn:S.smooth(m,c,.25)
            elif solid and area<200 and c.min()>.9:          # teeth
                S.over(ramp(c,np.full((H,W),.86,np.float32)),m)
                for q in o['p']:S.line(q,'#a77f74',1.1,.75,.8)
                yb=min(ys_);S.line([(cx,yb+1),(cx,max(ys_)-1)],'#c9a89c',.8,.6,.5)
            elif red and (solid or o['clip']):          # open mouth and tongue
                S.over(ramp(c,np.full((H,W),.62 if not o['clip'] else .75,np.float32)),m)
                if solid:
                    for q in o['p']:S.line(q,'#4a1c1c',1.5,.8,.7)
            elif a<.6 and not solid:S.blush(m,c,min(1,a*1.25))
            elif (dark and 20<area<700 and .6<bw/max(1,bh)<2.6) or (solid and area<240 and abs(cx)<16):          # nose
                S.smooth(m,c*.9+A(.05,.02,.02),.12,out=.5,cast=False);S.gloss(cx-bw*.10,cy-bh*.20,bw*.26,bh*.17,.8);S.gloss(cx+bw*.05,cy+bh*.26,bw*.28,bh*.10,.18)
            elif solid or area>1500 and i<3:
                vol.append(box(o['p']))
                S.fur(m,c,k=k,dens=dens,L_=L_)
            else:S.mark(m,c,min(1,a),dens=dens)
            if solid:i+=1
        elif o['t']=='line':
            c,a=col(o['c'])
            if o['w']>=7 and o['c']=='#5a3825' or any(abs(box(o['p'])-q).max()<1.5 for q in vol):i+=1;continue          # the dark outline under a thick limb
            if o['w']>=7:
                m=S.m(o['p'],o['clip'],o['w']+(2 if i not in horn else 1))
                if recolor:c=recolor(i,c)
                if i in horn or 'horn'in horn:S.smooth(m,c,.22)
                else:S.fur(m,c,k=k,dens=dens*1.35,L_=L_)
                i+=1;continue
            if o['w']>=3.4 and c.max()>.1 and abs(c-A(.29,.18,.13)).max()>.12:S.mark(S.m(o['p'],o['clip'],o['w']*1.1),c,1.,dens=1.4);i+=1;continue
            for q in o['p']:S.line(q,c*.9,max(1.1,o['w']*.80),.86*o['a'],.3,.4)
        i+=1
    if post:post(S)
    return S
if __name__=='__main__':
    t=time.time();T=[]
    for k in sys.argv[1:]:S=beast(k,3.,horn=dict(deer=(3,4,10,11)).get(k,()));T.append(S.img());print(k,S.W,S.H,round(time.time()-t,1))
    h=max(x.shape[0] for x in T);G=np.zeros((h,sum(x.shape[1] for x in T),4),np.float32);x=0
    for q in T:G[h-q.shape[0]:,x:x+q.shape[1]]=q;x+=q.shape[1]
    save('/tmp/art/beasts.png',G,A(.93,.86,.84))
