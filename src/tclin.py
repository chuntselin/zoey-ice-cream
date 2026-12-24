# clinic walk-through: every step of every treatment, L and P
from th import *
sizes=dict(L=(1133,744),P=(744,1133),S=(844,390),T=(390,844))
which=sys.argv[1] if len(sys.argv)>1 else 'L';b=int(sys.argv[2]) if len(sys.argv)>2 else 0;tag=which+(str(b) if b else '')
with sync_playwright() as p:
    w,h=sizes[which];t=T(p,w,h,wait=False)
    t.ev("(()=>{done=%d;PX=okPx({v:2,t:2,own:{0:[0,1]},o:{...setsOf(%d)[1]},run:{%d:{w:2,f:[1,1,1,1,1],c:[0,0,0,0,0]}}});enter('clinic',{});return 0})()"%(b*5+5,b,b))
    n=0;last=None;t0=time.time();t.shot(f'c{tag}_00',1.3)
    while time.time()-t0<200:
        s=t.ev("[scene,D.st,D.i,D.p,D.q?D.q[D.i].z[D.p]:'',D.pg||0,D.s||0]")
        if s[0]!='clinic':break
        k=(s[1],s[2],s[3])
        if s[1]=='do' and k!=last and s[6]>.75:
            last=k;n+=1;t.shot(f'c{tag}_{s[2]}{s[3]}_{s[4]}_a');t.sp(.1);t.sp(.25)
            s2=t.ev("[D.st,D.p]")
            t.shot(f'c{tag}_{s[2]}{s[3]}_{s[4]}_b')
        elif s[1]=='do' and k==last:t.sp(.18)
        else:
            if s[1]=='ok' and s[4]=='hug' and s[6]>.8:t.shot(f'c{tag}_{s[2]}_hug')
            time.sleep(.06)
    print(which,'left clinic at',round(time.time()-t0),'s',s,t.ev("JSON.stringify(PX.run)"),t.e[:3]);t.shot(f'c{tag}_zz',1.5);t.b.close()
