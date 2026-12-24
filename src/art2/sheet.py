# all animals on one page: a trial of the automatic painter. usage: sheet.py out.jpg
import sys;sys.path.insert(0,'/tmp/art')
from beast import *
from PIL import Image
K=[k for k in AN if not k.endswith('_h')];bad=[];C=300;N=10;R=math.ceil(len(K)/N);G=np.ones((R*C+40,N*C+40,3),np.float32)*A(1.,.957,.886)
for i,k in enumerate(K):
    try:q=beast(k,2.,horn=dict(deer=(3,4,10,11)).get(k,())).img()
    except Exception as e:bad.append((k,str(e)[:60]));continue
    ys,xs=np.nonzero(q[...,3]>.05);q=q[ys.min():ys.max()+1,xs.min():xs.max()+1];h,w=q.shape[:2];z=min(.92*C/h,.92*C/w,.50);p=np.dstack([q[...,:3]*q[...,3:],q[...,3:]]);p=cv2.resize(cv2.GaussianBlur(p,(0,0),.40/z),(int(w*z),int(h*z)),interpolation=cv2.INTER_AREA);h,w=p.shape[:2];y=20+(i//N+1)*C-12-h;x=20+i%N*C+(C-w)//2
    g=np.zeros((h+30,w),np.float32);yy,xx=np.mgrid[0:h+30,0:w];g=np.clip(1-np.hypot((xx-w/2)/(w*.36),(yy-h+3)/9),0,1)*.30;B=G[y:y+h+12,x:x+w];B*=1-g[:B.shape[0],:,None]*A(.45,.75,.75);B=G[y:y+h,x:x+w];B[...]=B*(1-p[...,3:])+p[...,:3]
Image.fromarray((np.clip(G,0,1)*255+.5).astype(np.uint8)).save(sys.argv[1],quality=92,subsampling=0);print(len(K),'animals, failed',bad,G.shape)
