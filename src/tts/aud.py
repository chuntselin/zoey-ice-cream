import numpy as np,sherpa_onnx,soundfile as sf,librosa,warnings;warnings.filterwarnings('ignore')
from kokoro_onnx import Kokoro
from misaki import zh
D='sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/'
R=sherpa_onnx.OfflineRecognizer.from_sense_voice(D+'model.int8.onnx',D+'tokens.txt',use_itn=False)
def asr(a,sr):
    s=R.create_stream();s.accept_waveform(sr,a.astype('f4'));R.decode_stream(s);return s.result.text
def meas(a,sr):
    f,v,_=librosa.pyin(a.astype('f4'),fmin=100,fmax=600,sr=sr,frame_length=2048);f=f[~np.isnan(f)];return (round(float(np.median(f))),round(float(np.std(12*np.log2(f/np.median(f)))),1)) if len(f) else (0,0)
G=zh.ZHG2P(version='1.1');L=['小羽好棒！','黑熊想吃，蜂蜜冰棒！','轉圈圈，磨芝麻！','好好吃！謝謝小羽！']
import opencc
cc=opencc.OpenCC('t2s');S=[cc.convert(x) for x in L]
if __name__=='__main__':
    T=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(matcha=sherpa_onnx.OfflineTtsMatchaModelConfig(acoustic_model='matcha-icefall-zh-baker/model-steps-3.onnx',vocoder='vocos.onnx',lexicon='matcha-icefall-zh-baker/lexicon.txt',tokens='matcha-icefall-zh-baker/tokens.txt',dict_dir='matcha-icefall-zh-baker/dict'),num_threads=2)))
    for x in S:
        a=T.generate(x,speed=.9);w=np.array(a.samples);sf.write(f'm_{S.index(x)}.wav',w,a.sample_rate);print('baker',asr(w,a.sample_rate),meas(w,a.sample_rate))
    K=Kokoro('kokoro-v1.1-zh.onnx','voices-v1.1-zh.bin');V=[v for v in K.get_voices() if v.startswith('zf')]
    P=[G(x)[0] for x in S];print(P[1])
    for v in V[::2]:
        o=[];ms=[]
        for p in P[:2]:
            a,sr=K.create(p,voice=v,speed=.9,is_phonemes=True);o.append(asr(a,sr));ms.append(meas(a,sr))
        print(v,o,ms,flush=True)
