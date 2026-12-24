# 100 animals x the three newer injuries (mud, sprain, ear), before and after. usage: tinj3.py page(0-3)
from th import *
pg=int(sys.argv[1])
with sync_playwright() as p:
    t=T(p,2500,1230,wait=False)
    t.ev("""SCN.dbg={init(){D={}},draw(){g.fillStyle='#e8f4ee';g.fillRect(0,0,W,H);const R=[['mud',{sad:1}],['mud',{mk:{soap:1}}],['bone',{sad:1}],['bone',{mk:{cast:1,castc:1}}],['bone',{mk:{cast:1,castc:0},happy:1}],['ear',{sad:1}]];LEVELS.slice(%d,%d).forEach((l,i)=>R.forEach(([w,o],j)=>{const x=(i%%25+.5)*100,y=(j+1)*204-8;at(x,y,1,()=>animal(l.a,0,0,.66,{ow:w,look:[0,0],ask:0,...o}))}))}},0"""%(pg*25,pg*25+25))
    t.ev("enter('dbg')");t.shot(f'inz{pg}',1.2);print(t.e[:2]);t.b.close()
