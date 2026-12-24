import sys,numpy as np,soundfile as sf,scipy.signal as ss
def f0s(a,sr):
    n=int(.04*sr);h=int(.01*sr);r=[]
    for i in range(0,len(a)-n,h):
        w=a[i:i+n]*np.hanning(n)
        if np.sqrt((w**2).mean())<.01:continue
        c=np.correlate(w,w,'full')[n-1:];lo,hi=int(sr/450),int(sr/70);k=lo+np.argmax(c[lo:hi])
        if c[k]/c[0]>.45:r.append(sr/k)
    return np.array(r)
if __name__=='__main__':
  for f in sys.argv[1:]:
      a,sr=sf.read(f);a=a if a.ndim==1 else a.mean(1);r=f0s(a,sr);sp=np.abs(np.fft.rfft(a))**2;fr=np.fft.rfftfreq(len(a),1/sr);cum=np.cumsum(sp)/sp.sum()
      q=np.sort(np.abs(a));print(f.split('/')[-1],'sr',sr,'dur %.2f'%(len(a)/sr),'F0 median %.0f p10 %.0f p90 %.0f'%(np.median(r),*np.percentile(r,[10,90])),'peak %.2f'%q[-1],'noise floor %.5f'%np.percentile([np.sqrt((a[i:i+480]**2).mean()) for i in range(0,len(a)-480,480)],5),'95%% energy < %.0f Hz'%fr[np.searchsorted(cum,.95)])
