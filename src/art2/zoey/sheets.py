# the three pictures for CT: book and model side by side; all sides and faces; with the bear
from book_cmp import *
from PIL import Image,ImageDraw,ImageFont
Fo=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',s,index=3)
OUT=__import__('os').environ.get('OUT','/tmp/art/');CREAM=(255,244,226);INK=(94,58,46);CORAL=(242,134,124)
def rounded(w,h,r,k=3):m=Image.new('L',(w*k,h*k),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w*k-1,h*k-1),r*k,fill=255);return np.asarray(m.resize((w,h),Image.LANCZOS)).astype(np.float32)/255
def tile(B,c,x,y,r=42):
    h,w=c.shape[:2];m=rounded(w,h,r);p=40;sh=gb(cv2.copyMakeBorder(m,p,p,p,p,cv2.BORDER_CONSTANT),13)*.20;Y0,X0=y-p+9,x-p;a0,b0=max(0,Y0),max(0,X0);q=B[a0:Y0+h+2*p,b0:X0+w+2*p];sh=sh[a0-Y0:,b0-X0:][:q.shape[0],:q.shape[1]];q*=1-sh[...,None]*(1-np.array([.45,.28,.22],np.float32));r_=B[y:y+h,x:x+w];r_[...]=r_*(1-m[...,None])+c*m[...,None]
def label(d,x,y,t,s=54,c=INK):d.text((x,y),t,c,Fo(s),anchor='mm')
def pic(I):return Image.fromarray((np.clip(I,0,1)*255+.5).astype(np.uint8))
def head(e,m,S=250,w=760,h=640,q=2,look=(0,0),lift=0.,sad=0.,yaw=10,roll=0,spp=8,cy=.02,pitch=0,bg='#fff6e8'):
    z=Zoey(w*q,h*q,S*q,.02,3.87+cy,yaw=yaw,roll=roll,pitch=pitch,pack=False);s=Pic(z,spp);zoey(s,e,m,look,lift,sad);return cv2.resize(paper(s.C,hx(bg),s.u),(w,h),interpolation=cv2.INTER_AREA)
def body(S,w,h,q=2,spp=8,cx=0.,bg='#fff6e8',**k):
    a=k.pop('face',('open','smile'));z=Zoey(w*q,h*q,S*q,cx,h/2/S-.14,**k);s=Pic(z,spp);f=z.floor(14);zoey(s,*a);B=np.broadcast_to(hx(bg),s.C.shape[:2]+(3,)).copy();sh=np.clip(1-f,0,1)[...,None];B=B*(1-sh*(1-hx('#c9a99c'))*.62);return cv2.resize(paper(s.C,B,s.u),(w,h),interpolation=cv2.INTER_AREA)
def sheet_cmp(q=2,spp=9):
    n=1000;A=R('/tmp/zo/r_p02.png',300,8,1060,768);k=n/760.;up=lambda I:np.clip(cv2.resize(I,(n,n),interpolation=cv2.INTER_CUBIC),0,1);A=up(A);a=pair(A,310*k,(770-300-24)*k,(345-8)*k,q,spp,yaw=24,roll=-17,pitch=0,byaw=4,eyes='laugh',mouth_='laugh',pack=False)
    x0=214;C=R('/tmp/zo/r_cover.png',x0,12,x0+1000,1012);C=up(C);c=pair(C,492,700+12-x0,470-2,q,spp,yaw=26,roll=-21,pitch=0,byaw=0,eyes='open',mouth_='laugh',look=(.014,.012),pack=False)
    g=44;top=120;B=np.ones((top+2*n+g*2,2*n+3*g,3),np.float32)*np.array(CREAM,np.float32)/255
    for i,I in enumerate((A,a,C,c)):tile(B,I,g+(i%2)*(n+g),top+(i//2)*(n+g))
    im=pic(B);d=ImageDraw.Draw(im);label(d,g+n/2,64,'繪本原圖',62);label(d,2*g+n*1.5,64,'重新建模',62,CORAL);im.save(OUT+'小羽-繪本與新模型對照.jpg',quality=93,subsampling=0);return im
def sheet_turn(q=2,spp=8):
    g=40;w,h=510,900;T=[('正面',0),('斜側',36),('側面',72),('背面',180)];E=[('大笑',dict(e='laugh',m='laugh',roll=-6,yaw=12)),('微笑',dict(e='open',m='smile',yaw=8)),('哇！',dict(e='open',m='wow',lift=.045,yaw=-10,roll=3)),('好奇',dict(e='open',m='soft',look=(.030,.022),yaw=20,roll=6,lift=.02)),('難過',dict(e='open',m='sad',sad=1.,look=(-.01,-.018),yaw=-12,roll=-5)),('睡著了',dict(e='sleep',m='small',yaw=6,roll=9))]
    W=4*w+5*g;w2=(W-4*g)//3;h2=600;lab=84;H=g+h+lab+g+2*(h2+lab)+20;B=np.ones((H,W,3),np.float32)*np.array(CREAM,np.float32)/255;L=[]
    for i,(t,y) in enumerate(T):x=g+i*(w+g);tile(B,body(171,w,h,q,spp,yaw=y,byaw=y if y>90 else y*.9),x,g);L.append((x+w/2,g+h+lab/2+2,t))
    for i,(t,k) in enumerate(E):x=g+(i%3)*(w2+g);y=2*g+h+lab+(i//3)*(h2+lab);tile(B,head(k.pop('e'),k.pop('m'),S=224,w=w2,h=h2,q=q,spp=spp,**k),x,y);L.append((x+w2/2,y+h2+lab/2+2,t))
    im=pic(B);d=ImageDraw.Draw(im)
    for x,y,t in L:label(d,x,y,t,50)
    im.save(OUT+'小羽-轉一圈與表情.jpg',quality=93,subsampling=0);return im
if __name__=='__main__':
    t=time.time();w=sys.argv[1];q=int(sys.argv[2]) if len(sys.argv)>2 else 2;im={'cmp':sheet_cmp,'turn':sheet_turn}[w](q,8 if q>1 else 4);print(im.size,round(time.time()-t,1),'s')
