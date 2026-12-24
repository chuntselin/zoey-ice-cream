from th import *
which=sys.argv[1];sizes=dict(L=(1133,744),P=(744,1133))
with sync_playwright() as p:
    w,h=sizes[which];t=T(p,w,h,wait=False);S=lambda n,s=0:t.shot(f'i{which}_{n}',s)
    t.ev("(()=>{done=45;PX=okPx({v:2,t:2,h:LEVELS.map((l,i)=>i).slice(0,45),g:[0,1,2,3,4,5,6,7,8],own:{0:[0,1,2,3],5:[0],7:[1,2],2:[0,1]},o:{d:'aurora',c:'aurora',w:'aurora'}});enter('closet');return 0})()");S('closet0',1.6);t.ev("SCN.closet.page(2)");S('closet2',.7);t.ev("SCN.closet.page(0)");S('closetT',.7)
    t.ev("enter('dress',30)");S('dress6',1.6);t.sp(.1);S('dress6b',1.2)
    for b in(1,4,8,13):
        t.ev("(()=>{PX.run={%d:{w:1,f:[1,1,1,1,1],c:[1,1,1,1,1]}};PX.o={...setsOf(%d)[1]};enter('gala',{isl:%d});return 0})()"%(b,b,b));S(f'gala{b}',3.6)
    t.ev("(()=>{PX.run={5:{w:1,f:[1,1,0,0,0],c:[0,0,0,0,0]}};enter('map',{});D.sc=5*1010+480;return 0})()");S('map5',1.2);t.ev("(()=>{D.st2=undefined;D.sc=7*1010+480;return 0})()");S('map7',.6)
    t.ev("enter('walk',27)");t.ev("(()=>{D.x=1100;return 0})()");S('walk27',1.8);t.ev("enter('garden',{b:5})");S('garden5',1.2);t.ev("enter('castle')");S('castle',1.2)
    print(t.e[:3]);t.b.close()
