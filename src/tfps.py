from th import *
with sync_playwright() as p:
    t=T(p,1133,744)
    F="new Promise(r=>{let n=0,t0=performance.now(),w=0,l=t0;const f=()=>{const t=performance.now();w=Math.max(w,t-l);l=t;n++;t-t0>2600?r([Math.round(n/((t-t0)/1000)),Math.round(w)]):requestAnimationFrame(f)};requestAnimationFrame(f)})"
    for n,s in(('home',"enter('home')"),('home queue',"(()=>{PX.run={0:{w:0,f:[1,1,1,1,1],c:[0,0,0,0,0]}};enter('home');return 0})()"),('clinic',"enter('clinic',{})"),('castle',"enter('castle')"),('garden',"enter('garden')"),('closet',"enter('closet')"),('ball',"enter('gala',{isl:0,free:1})"),('dress',"enter('dress',0)"),('tale',"enter('tale',0)"),('walk',"enter('walk',3)"),('map',"enter('map')"),('park',"enter('park')"),('card',"enter('card')"),('clear',"enter('clear',{lv:12,f:'berry'})")):
        t.ev("(()=>{done=60;PX=okPx({t:2,h:[0,1,2,3,4],g:[0,1,2,3],own:{0:[0,1,2]},o:{d:'tw_pur',c:'but',w:'but'}});return 0})()");t.ev(s);time.sleep(1.2);print(n,t.g.evaluate(F),end='  ')
    print(t.e[:2]);t.b.close()
