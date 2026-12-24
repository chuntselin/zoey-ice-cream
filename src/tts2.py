import json,base64,subprocess,re,sys,io,warnings;warnings.filterwarnings('ignore')
import numpy as np,soundfile as sf,pyloudnorm as pyln,opencc,scipy.signal as ss
from kokoro_onnx import Kokoro
from misaki import zh
sys.path.insert(0,'tts')
G=zh.ZHG2P(version='1.1');cc=opencc.OpenCC('t2s');met=pyln.Meter(24000,block_size=.2)
rng=np.random.default_rng(1);n=int(.22*24000);ir=rng.normal(0,1,n)*np.exp(-np.arange(n)/(.05*24000));ir=ss.sosfilt(ss.butter(2,[300,5000],'band',fs=24000,output='sos'),ir);ir/=np.sqrt((ir**2).sum())
def master(a,sr=24000):
    a=np.asarray(a,float);e=np.sqrt(np.convolve(a**2,np.ones(240)/240,'same'));i=np.where(e>.0035)[0];a=a[max(0,i[0]-1200):i[-1]+2400]          # keep soft S, F, H at both ends
    a=ss.sosfilt(ss.butter(2,85,'high',fs=sr,output='sos'),a);b=ss.sosfilt(ss.butter(1,[2600,6500],'band',fs=sr,output='sos'),a);a=a+.16*b      # clarity
    en=np.sqrt(np.convolve(a**2,np.ones(480)/480,'same'))+1e-5;g=np.minimum(1,(.13/en))**.35;g=np.convolve(g,np.ones(480)/480,'same');a=a*g    # gentle levelling
    a=np.r_[a,np.zeros(4000)];a=a+.055*np.convolve(a,ir)[:len(a)]                                                                              # a touch of room
    f=np.minimum(1,np.arange(len(a))/120.)*np.minimum(1,np.arange(len(a))[::-1]/2400.);a=a*f;l=met.integrated_loudness(a);a=a*10**((-17-l)/20);p=np.abs(a).max();return a*(.95/p) if p>.95 else a
def mp3(a,br):
    sf.write('t.wav',a,24000);subprocess.run(f'ffmpeg -y -loglevel error -i t.wav -ac 1 -b:a {br}k t.mp3',shell=True,check=True);return 'data:audio/mpeg;base64,'+base64.b64encode(open('t.mp3','rb').read()).decode()
if __name__=='__main__':
    src=open('tts.py').read();T=eval(re.search(r"T=(dict\(.*?\))\nA=",src,re.S)[1])
    E=Kokoro('tts/kokoro-v1.0.onnx','tts/voices-v1.0.bin');ev='af_heart';A={}
    for k,t in T.items():
        a,_=E.create(t,voice=ev,speed=.9 if len(t)>12 else .86,lang='en-us');A[k]=mp3(master(a),80)
    open('game/voice.js','w').write('/* 英文單字與稱讚：女聲 */\nwindow.VOICE='+json.dumps(A,indent=0)+';\n');print('en',len(A))
    Z=Kokoro('tts/kokoro-v1.1-zh.onnx','tts/voices-v1.1-zh.bin');V={}
    L=json.load(open('lines.json'))
    for t in L:
        a,_=Z.create(G(cc.convert(t))[0],voice='zf_093',speed=.92,is_phonemes=True);V[t]=mp3(master(a),64)
    open('game/voice-zh.js','w').write('/* 中文旁白：女聲 */\nwindow.VZH='+json.dumps(V,indent=0,ensure_ascii=False)+';\n');print('zh',len(V))
    # audition reel
    gap=np.zeros(14000);sayE=lambda t:master(E.create(t,voice='af_heart',lang='en-us')[0])
    zl=['小羽好棒！','轉圈圈，剉冰冰！'];el=['Great job, Zoey!','Strawberry!'];R=[]
    for n,v in zip('ABC',('zf_093','zf_027','zf_001')):
        R+=[sayE('Voice '+n+'.'),gap]
        for t in zl:R+=[master(Z.create(G(cc.convert(t))[0],voice=v,speed=.92,is_phonemes=True)[0]),gap]
    for n,v in zip('123',('af_heart','af_bella','af_nova')):
        R+=[sayE('Number '+n+'.'),gap]
        for t in el:R+=[master(E.create(t,voice=v,speed=.9,lang='en-us')[0]),gap]
    sf.write('t.wav',np.concatenate(R),24000);subprocess.run('ffmpeg -y -loglevel error -i t.wav -b:a 128k voice-samples.mp3',shell=True,check=True)
