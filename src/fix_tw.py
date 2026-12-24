# second pass: re-record the lines qa_tw.py flags, keep a new take only if it scores better. usage: fix_tw.py [takes]
import sys,os,json,hashlib,time,numpy as np,soundfile as sf,scipy.signal as ss
os.chdir(os.path.dirname(os.path.abspath(__file__)));N=int(sys.argv[1]) if len(sys.argv)>1 else 6;sys.argv=['x']
from spk import spk;from zv import *;from asrm import hear,score;from wavinfo import f0s;from speechmos import dnsmos
import sherpa_onnx as so
E=so.SpeakerEmbeddingExtractor(so.SpeakerEmbeddingExtractorConfig(model='tts/spkm/campplus.onnx',num_threads=1))
def emb(y,o):
    s=E.create_stream();s.accept_waveform(o,y.astype('float32'));s.input_finished();v=np.array(E.compute(s));return v/np.linalg.norm(v)
REF,RO=sf.read('tts/ref_tw.wav');er=emb(REF,RO);RT='哇！好漂亮喔！我們一起來玩吧！';D='tts/zv/m/sherpa-onnx-zipvoice-distill-fp32-zh-en-emilia'
fn=lambda t:'tts/tw/'+hashlib.md5(spk(t).encode()).hexdigest()[:16]+'.wav'
def rate(y,o,s):
    n=len([1 for c,p in g2p(s) if p]);q=score(s,hear(y,o));y16=ss.resample_poly(y,16000,o);m=float(dnsmos.run(np.r_[np.zeros(1600),y16/max(1,abs(y16).max()),np.zeros(1600)],16000)['p808_mos']);F=f0s(y,o);f=float(np.median(F)) if len(F) else 0;rg=12*np.log2(np.percentile(F,92)/np.percentile(F,8)) if len(F)>8 else 0;sim=float(emb(y,o)@er);sp=len(y)/o/n
    v=q*3+.35*(m-3.4)+.025*min(rg,13)+1.2*(sim-.8)-.012*max(0,f-318)-.012*max(0,228-f)-2.*max(0,sp-.42)-3*max(0,.17-sp)
    return v,dict(q=round(q,2),m=round(m,2),f=round(f),rg=round(float(rg),1),sim=round(sim,2),sp=round(sp,2))
Q=json.load(open('qa_tw.json'))
def bad(q,s):
    return q['sim']<.6 or q['p8']<3.08 or q['f0']>345 or 0<q['f0']<203 or q['rg']<4.6 or q['sp']>.38 or q['pause']>.6
W=[t for t,q in Q.items() if bad(q,q['s'])];low={}
for f in('rec_tw.log','rec_tw2.log'):
    for l in open(f):
        if l.startswith('LOW '):low[l[4:].split(' | ')[0].strip()]=1
W+=[t for t in Q if t not in W and Q[t]['s'] in low];print('to fix',len(W),flush=True)
z=Z([spk(t) for t in W]+[RT],D,'encoder.onnx','decoder.onnx',guid=1.);t0=time.time();up=0
for i,t in enumerate(W):
    s=spk(t);f=fn(t);y,o=sf.read(f);b0,i0=rate(y,o,s);best=(b0,y,o,i0)
    for k in range(N):
        y,o=z.say(s,RT,REF,RO,(.92,.88,.95,.85,.9,.97,.86,.93)[k%8],6);v,inf=rate(y,o,s)
        if v>best[0]:best=(v,y,o,inf)
        if k>=1 and best[0]>3.1 and best[3]['q']>=.93:break
    if best[0]>b0+.03:sf.write(f,best[1],best[2],subtype='FLOAT');up+=1
    print(i+1,s,i0,'->' if best[0]>b0+.03 else '==',best[3],'%.0fs'%(time.time()-t0),flush=True)
print('done, improved',up,'of',len(W))
