# quality check of every recorded line: speed, pauses, pitch, same speaker as the reference, clarity. usage: qa_tw.py [all]
import sys,os,json,re,hashlib,numpy as np,soundfile as sf,scipy.signal as ss
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import sherpa_onnx as so
from spk import spk;from twg2p import g2p;from wavinfo import f0s
from speechmos import dnsmos
E=so.SpeakerEmbeddingExtractor(so.SpeakerEmbeddingExtractorConfig(model='tts/spkm/campplus.onnx',num_threads=1))
def emb(y,o):
    s=E.create_stream();s.accept_waveform(o,y.astype('float32'));s.input_finished();v=np.array(E.compute(s));return v/np.linalg.norm(v)
ref,ro=sf.read('tts/ref_tw.wav');er=emb(ref,ro)
fn=lambda t:'tts/tw/'+hashlib.md5(spk(t).encode()).hexdigest()[:16]+'.wav'
L=json.load(open('lines.json'));R=[]
old=json.load(open('qa_tw.json')) if os.path.exists('qa_tw.json') and 'all' not in sys.argv else {}
for t in L:
    f=fn(t)
    if not os.path.exists(f):continue
    k=f+str(int(os.path.getmtime(f)))
    if t in old and old[t].get('k')==k:R.append((t,old[t]));continue
    y,o=sf.read(f);s=spk(t);n=len([1 for c,p in g2p(s) if p]);e=np.sqrt(np.convolve(y**2,np.ones(int(o*.02))/int(o*.02),'same'));th=max(e.max()*.03,1e-4);on=np.where(e>th)[0]
    a,b=on[0]/o,on[-1]/o;g=np.diff(on);pause=g.max()/o if len(g) else 0
    F=f0s(y,o);y16=ss.resample_poly(y,16000,o);d=dnsmos.run(np.r_[np.zeros(1600),y16/max(1,abs(y16).max()),np.zeros(1600)],16000)
    q=dict(k=k,s=s,n=n,dur=len(y)/o,lead=a,tail=len(y)/o-b,sp=(b-a)/n,pause=float(pause),f0=float(np.median(F)) if len(F) else 0,rg=float(12*np.log2(np.percentile(F,92)/np.percentile(F,8))) if len(F)>8 else 0,sim=float(emb(y,o)@er),p8=float(d['p808_mos']),ov=float(d['ovrl_mos']),bak=float(d['bak_mos']),pk=float(abs(y).max()));R.append((t,q))
json.dump(dict(R),open('qa_tw.json','w'),ensure_ascii=False)
A=lambda k:np.array([q[k] for _,q in R])
print(len(R),'lines')
for k in('sp','pause','lead','tail','f0','rg','sim','p8','ov','bak','pk'):
    v=A(k);print(k,'p5 %.2f p25 %.2f med %.2f p75 %.2f p95 %.2f'%tuple(np.percentile(v,[5,25,50,75,95])),'min',round(v.min(),2),'max',round(v.max(),2))
def bad(q):
    r=[]
    if q['sim']<.45:r.append('voice %.2f'%q['sim'])
    if not 215<q['f0']<340:r.append('pitch %.0f'%q['f0'])
    if q['sp']>.42 or q['sp']<.13:r.append('speed %.2f'%q['sp'])
    if q['pause']>.75:r.append('pause %.2f'%q['pause'])
    if q['p8']<3.05:r.append('mos %.2f'%q['p8'])
    if q['rg']<4.5:r.append('flat %.1f'%q['rg'])
    return r
B=[(t,q,bad(q)) for t,q in R if bad(q)]
print('flagged',len(B))
for t,q,r in B[:80]:print(' ',q['s'],r)
