# the four styles on one picture, and the same four beside Zoey
import numpy as np,cv2,os
from PIL import Image,ImageDraw,ImageFont
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',s,index=3)
N=[('book','1','繪本手繪'),('plush','2','絨毛玩偶'),('film','3','3D 動畫'),('paper','4','紙雕')]
OUT=os.environ.get('OUT','/tmp/art/')
def load(n):
    z=np.load(f's_{n}.npz');return z['img'].astype(np.float32),z['al'].astype(np.float32),z['bg'].astype(np.float32)
def cut(n):
    """premultiplied bear and the shadow it throws, for any background"""
    c,a,g=load(n);w=(a<.004).astype(np.float32);s=np.clip(c/np.maximum(g,.05),0,1.05);k=lambda x,q:cv2.GaussianBlur(x,(0,0),q);num=np.dstack([k(s[...,j]*w,5) for j in range(3)]);den=k(w,5);far=np.dstack([k(s[...,j]*w,40) for j in range(3)])/np.maximum(k(w,40),1e-4)[...,None];e=np.where((den>.02)[...,None],num/np.maximum(den,.02)[...,None],far);s=np.where((w>0)[...,None],s,e);s=np.clip(np.minimum(s,1),0,1);p=np.clip(c-g*s*(1-a[...,None]),0,1);return p,a,s
def rounded(w,h,r,ss=3):
    m=Image.new('L',(w*ss,h*ss),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w*ss-1,h*ss-1),r*ss,fill=255);return np.asarray(m.resize((w,h),Image.LANCZOS)).astype(np.float32)/255
def sheet(cells,w,h,path,lab=128,gap=44,bgc=(255,244,226)):
    W=w*2+gap*3;H=(h+lab)*2+gap*3-10;B=np.ones((H,W,3),np.float32)*np.array(bgc,np.float32)/255;m=rounded(w,h,46);pos=[]
    for i,c in enumerate(cells):
        x=gap+(i%2)*(w+gap);y=gap+(i//2)*(h+lab+gap);sh=cv2.GaussianBlur(cv2.copyMakeBorder(m,40,40,40,40,cv2.BORDER_CONSTANT),(0,0),13)*.20;y0,x0=max(0,y-40+9),max(0,x-40);q=B[y0:y+h+40+9,x0:x+w+40];sh=sh[y0-(y-31):,x0-(x-40):][:q.shape[0],:q.shape[1]];q*=1-sh[...,None]*(1-np.array([.45,.28,.22]));r=B[y:y+h,x:x+w];r[...]=r*(1-m[...,None])+c*m[...,None];pos.append((x,y+h))
    im=Image.fromarray((np.clip(B,0,1)*255+.5).astype(np.uint8));d=ImageDraw.Draw(im)
    for (x,y),(n,k,t) in zip(pos,N):
        f=F(66);tw=d.textlength(t,f);tot=92+24+tw;x0=x+(w-tot)/2;cy=y+lab/2+8;d.ellipse((x0,cy-46,x0+92,cy+46),fill=(242,134,124));kw=d.textlength(k,F(62));d.text((x0+46,cy-3),k,(255,255,255),F(62),anchor='mm');d.text((x0+116,cy-3),t,(94,58,46),f,anchor='lm')
    im.save(path,quality=93,subsampling=0);print(path,im.size)
if __name__=='__main__':
    w,h=1000,1040;wall=load('film')[2]
    def cell(n):
        if n!='book':return load(n)[0]
        p,a,s=cut(n);return p+wall*s*(1-a[...,None])
    sheet([cv2.resize(cell(n),(w,h),interpolation=cv2.INTER_AREA) for n,_,_ in N],w,h,OUT+'台灣黑熊-四種風格.jpg')
