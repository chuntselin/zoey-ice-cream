# every old save must still load, keep its progress, and be playable. run before each release. usage: saves.py
import json,glob,os,re
from th import *
bad=0
with sync_playwright() as p:
    for f in sorted(glob.glob('tests/saves/*.json'),key=lambda f:int(re.sub(r'\D','',os.path.basename(f)))):
        raw=json.load(open(f));raw['zz_future']={'keep':1};t=T(p,500,330,store=json.dumps(raw,ensure_ascii=False));px=raw.get('px') or {}
        q=json.loads(t.ev("JSON.stringify({done,look:LOOK,cur:SV.cur,px:outPx()})"));t.ev("save()");s=json.loads(t.g.evaluate("localStorage.getItem('zoey.save')"));w=[]
        if q['done']!=raw['done']:w.append(f"done {raw['done']}->{q['done']}")
        if any(q['look'].get(k)!=v for k,v in raw['look'].items()):w.append('favourite colours lost')
        if (raw.get('cur') or {}).get('lv')!=(q['cur'] or {}).get('lv') or (raw.get('cur') or {}).get('i')!=(q['cur'] or {}).get('i'):w.append('half-made dessert lost')
        for k in('g','h'):
            if not set(px.get(k,[]))<=set(q['px'][k]):w.append(k+' lost')
        for k,v in (px.get('own') or {}).items():
            if not set(v)<=set(q['px']['own'].get(k,[])):w.append('outfits lost')
        for k in('rd','run'):
            if any(q['px'][k].get(b)!=v for b,v in (px.get(k) or {}).items()):w.append(k+' changed')
        if len(q['px']['h'])<raw['done'] and not px.get('own'):w.append('garden friends missing')
        if s.get('zz_future')!={'keep':1}:w.append('unknown field dropped')
        if json.loads(t.g.evaluate("localStorage.getItem('zoey.b0')") or '{}').get('t')!=raw['t']:w.append('no backup of the old save')
        t.g.mouse.click(4,327);t.ev("SPD=8");t0=time.time();ok=False
        while time.time()-t0<40 and not t.e:
            v=t.ev("[scene,!!tr]")
            if v[0]=='make' and not v[1]:ok=True;break
            if v[0]=='home' and not v[1] and t.ev("D.sel===undefined&&ballOf()<0&&!fullWait()"):x,y=t.ev('homeSpots()[0].slice(0,2)');t.g.mouse.click(x,y);time.sleep(.15)
            else:t.sp(.06)
        if not ok:w.append('cannot reach the kitchen: '+str(v))
        if t.e:w.append(t.e[0][:160])
        bad+=bool(w);print('OK ' if not w else 'BAD',os.path.basename(f),'done',raw['done'],'; '.join(w),flush=True);t.b.close()
print('all old saves load' if not bad else f'{bad} BROKEN');sys.exit(bad>0)
