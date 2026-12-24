import sys,json,base64,re,subprocess,soundfile as sf,os
os.chdir('tts');exec(open('aud.py').read().split("G=zh")[0]);os.chdir(os.path.dirname(os.path.abspath(__file__)))
from difflib import SequenceMatcher as M
import opencc;cc=opencc.OpenCC('t2s')
from pypinyin import lazy_pinyin as lp
def dec(u):open('q.mp3','wb').write(base64.b64decode(u.split(',')[1]));subprocess.run('ffmpeg -y -loglevel error -i q.mp3 q.wav',shell=True);return sf.read('q.wav')
V=json.loads(open('game/voice-zh.js').read().split('window.VZH=')[1].rstrip().rstrip(';'));bad=0
for t,u in V.items():
    a,sr=dec(u);h=asr(a,sr);x=lp(re.sub(r'\W','',cc.convert(t)));y=lp(re.sub(r'\W','',h));q=M(None,x,y).ratio()
    if q<.8:bad+=1;print('ZH',t,'->',h,round(q,2))
E=json.loads(open('game/voice.js').read().split('window.VOICE=')[1].rstrip().rstrip(';'));src=open('tts.py').read();T=eval(re.search(r"T=(dict\(.*?\))\nA=",src,re.S)[1])
for k,u in E.items():
    a,sr=dec(u);h=asr(a,sr);x=re.sub(r'[^a-z]','',T[k].lower());y=re.sub(r'[^a-z]','',h.lower());q=M(None,x,y).ratio()
    if q<.7:print('EN',T[k],'->',h,round(q,2))
print('checked',len(V),len(E))
