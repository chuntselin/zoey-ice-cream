# all 100 animals x 5 injuries. usage: tinj2.py page(0-3) before|after
from th import *
pg=int(sys.argv[1]);aft=sys.argv[2]=='after'
with sync_playwright() as p:
    t=T(p,2500,1230,wait=False)
    t.ev("""SCN.dbg={init(){D={}},draw(){g.fillStyle='#e8f4ee';g.fillRect(0,0,W,H);const B={bump:{ice:1,wrap:1},thorn:{out:1,cream:1,band:1},leg:{clean:1,band:0},eye:{sand:1,shot:1},fur:{comb:1,shot:1}};LEVELS.slice(%d,%d).forEach((l,i)=>OWK.slice(0,5).forEach((w,j)=>{const x=(i%%25+.5)*100,y=(j+1)*244-14;at(x,y,1,()=>animal(l.a,0,0,.68,{ow:w,look:[0,0],ask:w==='thorn'?1:0,...(%d?{mk:B[w],happy:i%%2}:{sad:1,...(w==='eye'?{wink:1}:{})})}))}))}},0"""%(pg*25,pg*25+25,1 if aft else 0))
    t.ev("btns=undefined") if False else None
    t.ev("enter('dbg')");t.shot(f'inj{pg}{"b" if aft else "a"}',1.2);print(t.e[:2]);t.b.close()
