# record every line with the chosen voices; keeps the clearest of several takes. usage: rec.py [all|new]
import os,json,re,base64,subprocess,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));exec(open('asrc.py').read().split("V=json")[0]);exec(open('tts2.py').read().split("if __name__")[0])
from difflib import SequenceMatcher as M
NUM=dict(one='1',two='2',three='3',four='4',five='5',six='6',seven='7',eight='8',nine='9',ten='10')
def score(t,h):
    x=re.sub(r'[^a-z]','',t.lower());y=h.lower()
    for a,b in NUM.items():y=re.sub(rf'\b{b}\b',a,y)
    return M(None,x,re.sub(r'[^a-z]','',y)).ratio()
ALL=sys.argv[1]=='all'
src=open('tts.py').read();T=eval(re.search(r"T=(dict\(.*?\))\nA=",src,re.S)[1]);T.update(flip="Flip it!",achoo="Ah, choo!",roll="Roll it!");
if os.path.exists('extra_en.json'):T.update(json.load(open('extra_en.json')))
def load(f,k):
    return {} if ALL else json.loads(open(f).read().split(k)[1].rstrip().rstrip(';'))
E=load('data/voice.js','window.VOICE=');V=load('data/voice-zh.js','window.VZH=')
K=Kokoro('tts/kokoro-v1.0.onnx','tts/voices-v1.0.bin')
NV=K.get_voice_style('af_nova')
if not ALL:E.pop('n6',None)
for k,t in T.items():
    if k in E:continue
    best=(-1,None);w=t.rstrip('!')
    for tx,sp in((t,.95),(t,.85),(w+'.',.95),(w+'.',.85),(w,.9),(w+',',.82),(t,.75)):
        a=master(K.create(tx,voice=(NV if k!='n6' else NV*.5+K.get_voice_style('af_heart')*.5),speed=sp,lang='en-us')[0]);z=score(t,asr(a,24000))
        if z>best[0]+.02:best=(z,a)
        if z>=.97:break
    E[k]=mp3(best[1],80)
    if best[0]<.85:print('EN',t,round(best[0],2),flush=True)
Z=Kokoro('tts/kokoro-v1.1-zh.onnx','tts/voices-v1.1-zh.bin');L=json.load(open('lines.json'))
P=lambda t:lp(re.sub(r'\W','',cc.convert(t)))
for t in L:
    if t in V:continue
    best=(-1,None)
    for sp in(.92,.84,1.0):
        a=master(Z.create(G(cc.convert(t))[0],voice='zf_001',speed=sp,is_phonemes=True)[0]);z=M(None,P(t),P(asr(a,24000))).ratio()
        if z>best[0]+.02:best=(z,a)
        if z>=.95:break
    V[t]=mp3(best[1],64)
    if best[0]<.85:print('ZH',t,round(best[0],2),flush=True)
V={t:V[t] for t in L}
open('data/voice.js','w').write('/* 英文單字與稱讚：女聲 */\nwindow.VOICE='+json.dumps(E,indent=0)+';\n');open('data/voice-zh.js','w').write('/* 中文旁白：女聲 */\nwindow.VZH='+json.dumps(V,indent=0,ensure_ascii=False)+';\n');print('done',len(E),len(V))
