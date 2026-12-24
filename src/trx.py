# injuries while each animal does its signature reaction. usage: trx.py page(0-3) round
from th import *
pg=int(sys.argv[1]);rd=int(sys.argv[2]) if len(sys.argv)>2 else 0
with sync_playwright() as p:
    t=T(p,2500,1250,wait=False)
    t.ev("""SCN.dbg={init(){D={}},draw(){g.fillStyle='#e8f4ee';g.fillRect(0,0,W,H);LEVELS.slice(%d,%d).forEach((l,i)=>[.35,.8,1.3,2.1,2.9].forEach((q,j)=>{const x=(i%%25+.5)*100,y=(j+1)*246-22;at(x,y,1,()=>animal(l.a,0,0,.6,{ow:owOf(%d+i,%d),look:[0,0],ask:0,happy:1,fx:{t:q}}))}))}},0"""%(pg*25,pg*25+25,pg*25,rd))
    t.ev("enter('dbg')");t.shot(f'rx{pg}',1.2);print(t.e[:2]);t.b.close()
