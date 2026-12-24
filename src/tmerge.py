# merging two saves: a finished round must never come back, progress is never lost
from th import *
with sync_playwright() as p:
    t=T(p,900,600)
    R=t.ev("""(()=>{const J=JSON.stringify,o=[];const S=(px,q)=>{PX=okPx(px);mixPx(q);return J({own:PX.own,rd:PX.rd,run:PX.run,h:PX.h,t:PX.t})};const run=(w,f,c)=>({0:{w,f,c}});
    o.push(['finished here, old tab still mid-round',S({own:{0:[0]},rd:{0:1},h:[0,1,2,3,4],t:2},{own:{},rd:{},run:run(0,[1,1,1,0,0],[0,0,0,0,0]),t:2})]);
    o.push(['finished elsewhere, mid-round here',S({own:{},run:run(0,[1,1,0,0,0],[]),t:2},{own:{0:[0]},rd:{0:1},h:[0,1,2,3,4],t:2})]);
    o.push(['same round, two devices',S({own:{},run:run(1,[1,1,0,0,0],[1,0,0,0,0]),h:[0],t:2},{own:{},run:run(1,[1,0,1,0,0],[0,0,0,0,0]),t:2})]);
    o.push(['same round, other outfit',S({own:{},run:run(1,[1,1,0,0,0],[]),t:2},{own:{},run:run(2,[0,0,1,1,1],[]),t:2})]);
    o.push(['old format from cloud',S({own:{0:[0,3]},rd:{0:2},h:[0,1],t:2},{o:null,g:[1],s:{0:1},t:1})]);
    o.push(['garbage',S({own:{0:[9,-1,'x',2]},run:{0:{w:77,f:'x',c:[1]},5:{w:1}},h:[500,-2,3],fav:{bear:'a',cat:3,zz:4},nx:99,t:9},{own:7,rd:'a',run:[1],h:'q'})]);return o})()""")
    for a,b in R:print(a,'\n   ',b)
    # old-format save with an old tab writing over the new one
    print(t.ev("(()=>{done=12;PX=okPx({own:{0:[0,1,2,4]},rd:{0:1},h:[0,1,2,3,4],t:2});save();const q=JSON.parse(localStorage.getItem('zoey.save'));q.px={o:null,g:[0],s:{0:1},t:1};localStorage.setItem('zoey.save',JSON.stringify(q));save();return localStorage.getItem('zoey.save')})()"))
    print(t.e);t.b.close()
