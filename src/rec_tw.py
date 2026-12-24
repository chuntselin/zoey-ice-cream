# record every Chinese line with the Taiwanese voice. resumable: one wav per line in tts/tw. usage: rec_tw.py [pack [all]]
import os,sys,json,re,hashlib,time,numpy as np,soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('tts/tw',exist_ok=True)
from spk import spk
EX=['翅膀刺到了，痛痛！','身體刺到了，痛痛！','肚子擦破皮了！','頭上黏到葉子了！','刷一刷，刷乾淨！']
L=json.load(open('lines.json'));L+=[t for t in EX if t not in L];fn=lambda t:'tts/tw/'+hashlib.md5(spk(t).encode()).hexdigest()[:16]+'.wav'
if 'pack' in sys.argv:
    from tts2 import master,mp3
    V={} if 'all' in sys.argv else json.loads(open('data/voice-zh.js').read().split('window.VZH=')[1].rstrip().rstrip(';'));V={t:V[t] for t in L if t in V};n=0      # only lines that have no recording in the game yet; 'pack all' redoes every line that has a wav
    for t in L:
        if t in V:continue
        if os.path.exists(fn(t)):y,o=sf.read(fn(t));V[t]=mp3(master(y,o),56);n+=1
        else:print('missing',t)
    open('data/voice-zh.js','w').write('/* 中文旁白：台灣國語女聲 */\nwindow.VZH='+json.dumps(V,indent=0,ensure_ascii=False)+';\n');print('packed',len(V),'new',n);sys.exit()
from zv import *;from asrm import hear,score;from wavinfo import f0s;from speechmos import dnsmos;import scipy.signal as ss
REF,RO=sf.read('tts/ref_tw.wav');RT='哇！好漂亮喔！我們一起來玩吧！';D='tts/zv/m/sherpa-onnx-zipvoice-distill-fp32-zh-en-emilia'
W=[t for t in L if not os.path.exists(fn(t))];print('to record',len(W),flush=True)
z=Z([spk(t) for t in W]+[RT],D,'encoder.onnx','decoder.onnx',guid=1.);t0=time.time();bad=[]
for i,t in enumerate(W):
    s=spk(t);best=None;n=len([1 for c,p in g2p(s) if p])
    for k,sp in enumerate((.92,.88,.96,.84,.9)):
        y,o=z.say(s,RT,REF,RO,sp,6);h=hear(y,o);q=score(s,h);y16=ss.resample_poly(y,16000,o);m=dnsmos.run(np.r_[np.zeros(1600),y16/max(1,abs(y16).max()),np.zeros(1600)],16000)['p808_mos'];f=f0s(y,o);rg=12*np.log2(np.percentile(f,92)/np.percentile(f,8)) if len(f)>8 else 0
        v=q*3+.35*(m-3.4)+.02*min(rg,14)-(.6 if len(y)/o/n>.62 else 0)
        if best is None or v>best[0]:best=(v,y,o,q,m,rg,h)
        if q>=.93 and m>3.1 and rg>6 or k>=1 and best[3]>=.88 and best[4]>3.1 or k>=3 and best[3]>=.8:break
    sf.write(fn(t),best[1],best[2],subtype='FLOAT')
    if best[3]<.8:bad.append((s,best[6],round(best[3],2)));print('LOW',s,'|',best[6],round(best[3],2),flush=True)
    if i%20==19:print(i+1,'/',len(W),'%.0fs'%(time.time()-t0),flush=True)
print('done',len(W),'low',len(bad),flush=True)
