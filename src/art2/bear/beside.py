# each style standing beside Zoey, whose face comes from the picture book
from sheet4 import *
Z=np.load('/tmp/art/zoey.npy').astype(np.float32);PW,PH=1100,900
def place(src,ox,oy,z,x,y):
    q=cv2.GaussianBlur(src,(0,0),.42/z) if z<.75 else src;return np.clip(cv2.warpAffine(q,np.float32([[z,0,x-ox*z],[0,z,y-oy*z]]),(PW,PH),flags=cv2.INTER_LINEAR),0,1)
yy,xx=np.mgrid[0:PH,0:PW].astype(np.float32)
def panel(n):
    t=yy/PH;B=np.array([1.,.973,.925],np.float32)*(1-t[...,None])+np.array([.992,.918,.815],np.float32)*t[...,None];fy=846
    def shade(x,w,y=fy,k=.55):
        nonlocal B
        for sx,sy,q in((w,26,.45),(w*.78,15,.75),(w*.62,8,.9)):d=np.sqrt(((xx-x-6)/sx)**2+((yy-y-3)/sy)**2);B=B*(1-(1-np.array([.62,.42,.36],np.float32))*(np.clip(1.2-d,0,1)**1.3*q*k)[...,None])
    shade(318,215);z=place(Z,(262+120)*3,(716+330)*3,.275,318,fy+4);B=B*(1-z[...,3:])+z[...,:3]
    p,a,s=cut(n);h=640/1190.;q=place(np.dstack([p,a]),620,1232,h,800,fy+6);sm=cv2.warpAffine(s,np.float32([[h,0,800-620*h],[0,h,fy+6-1232*h]]),(PW,PH),flags=cv2.INTER_AREA,borderValue=(1,1,1));m=cv2.warpAffine(np.ones(a.shape,np.float32),np.float32([[h,0,800-620*h],[0,h,fy+6-1232*h]]),(PW,PH));m=cv2.GaussianBlur(cv2.erode(m,np.ones((61,61)),borderValue=0),(0,0),14)[...,None];sm=1-(1-sm)*m;shade(800,175,fy+2,.35);B=B*sm;return np.clip(B*(1-q[...,3:])+q[...,:3],0,1).astype(np.float32)
if __name__=='__main__':sheet([panel(n) for n,_,_ in N],PW,PH,OUT+'台灣黑熊-站在小羽旁邊.jpg')
