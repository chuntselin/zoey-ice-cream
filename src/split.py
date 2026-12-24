# data/voice*.js (masters) -> game/v00.js (shared) + one voice file per island, so the game can start before all speech is downloaded
import re,json,glob,os
E=json.loads(open('data/voice.js').read().split('window.VOICE=')[1].rstrip().rstrip(';'));V=json.loads(open('data/voice-zh.js').read().split('window.VZH=')[1].rstrip().rstrip(';'))
s=open('game/index.html').read();L=re.findall(r"\{a:'(\w+)',\s*name:'([^']+)'(.*?)\]\]\}",s,re.S);N=(len(L)+4)//5;e={};z={}
for i,(a,n,b) in enumerate(L):
    e.setdefault(a,i//5+1);z[n+'！叮叮，搖鈴鐺！']=i//5+1
    for t in re.findall(r"(?:want|yum):'([^']+)'",b):z.setdefault(t,i//5+1)
core=open('base.html').read()+open('scenes.js').read()+open('map.js').read()
home=open('princess.js').read()+open('clinic.js').read()+open('castle.js').read()+open('code.js').read()
# princess, clinic and castle speech goes in its own file (N+1), fetched right after the shared one
pack='\n'.join(open(x).read() for x in glob.glob('isl/*.js'))
for k in E:
    if k not in e and not re.search(rf"\b{k}\b",pack) and re.search(rf"'{k}'",home) and not re.search(rf"['\"]{k}['\"]",core):e[k]=N+1
for k in V:
    if k not in z and "'"+k+"'" in home and k not in core:z[k]=N+1
# outfit names travel with their island
for b,row in re.findall(r"^ (\d+):\[(\[.*\])\]",open('wear.js').read(),re.M):
    for i in re.findall(r"\['(\w+)','#",row):
        for x in 'dcw':e[x+'_'+i]=int(b)+1
for q,f in enumerate(sorted(glob.glob('isl/*.js'))[1:]):
    t=open(f).read()
    for k in E:
        if k not in e and re.search(rf"'{k}'",t) and not re.search(rf"\b{k}\b",core):e[k]=q+4
    for k in V:
        if k not in z and "'"+k+"'" in t:z[k]=q+4
for f in glob.glob('game/v*.js'):os.remove(f)
for b in range(N+2):
    A={k:E[k] for k in sorted(E) if e.get(k,0)==b};B={k:V[k] for k in sorted(V) if z.get(k,0)==b}
    open(f'game/v{b:02d}.js','w').write('VADD('+json.dumps(A,indent=0)+','+json.dumps(B,indent=0,ensure_ascii=False)+f',{b});\n')
print('voice files',N+2,[os.path.getsize(f'game/v{b:02d}.js')//1024 for b in range(N+2)],'KB')
