import sys;sys.path.insert(0,'/tmp/art/lib')
from cloth import *
SC=3.;S=Sheet(-120,-330,620,760,SC);X,Y=S.X,S.Y            # units: the game's gown picture (pose c2); its y=0 is 203 below the puppet's zero
def rgba(p):
    q=cv2.cvtColor(cv2.imread(p,cv2.IMREAD_UNCHANGED),cv2.COLOR_BGRA2RGBA).astype(np.float32)/255;q[...,:3]*=q[...,3:];return q
def lay(im,ps,x,y,sc=1.,rot=0.,ax=0.,ay=0.,sh=None,k=0.,flt=cv2.INTER_LANCZOS4,target=None,tone=None):
    """im: premultiplied picture, ps pixels per unit; its point (ax,ay) in units goes to (x,y)"""
    z=sc*SC/ps;c,s=math.cos(rot)*z,math.sin(rot)*z;px,py=(x-S.x0)*SC,(y-S.y0)*SC;M=np.float32([[c,-s,px-c*ax*ps+s*ay*ps],[s,c,py-s*ax*ps-c*ay*ps]])
    if z<.7:im=cv2.GaussianBlur(im,(0,0),.42/z);flt=cv2.INTER_LINEAR
    q=np.clip(cv2.warpAffine(im,M,(S.W,S.H),flags=flt),0,1);q[...,:3]=np.minimum(q[...,:3],q[...,3:])
    if tone is not None:q[...,:3]=np.clip(tone(q[...,:3],q[...,3]),0,1)
    if sh:S.cast(q[...,3],*sh)
    S.b[...]=S.b*(1-q[...,3:])+q;return q[...,3]
gown=np.load('/tmp/art/gown.npy').astype(np.float32);crown=np.load('/tmp/art/crown.npy').astype(np.float32);wand=np.load('/tmp/art/wand.npy').astype(np.float32)
body=rgba('/tmp/art/src/gown_33_c2.png');h,w=body.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
f=lambda c,k=.5:np.clip(c*k+.5,0,1)
armL=f(150-xx)*f(238-yy);armR=f(xx-372)*f(238-yy)
# arms: warmer light from above, soft shadow at the lower edge
def skin(c,a):
    d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5);H_=blur(np.sqrt(np.clip(1-(1-np.clip(d/(17*SC),0,1))**2,0,1)).astype(np.float32)*17*SC,4*SC);t=np.clip(shade(H_,1.)-.80,-.34,.10)[...,None];c=c*(1+t*.62*A(.55,1.,1.25))*A(1.,.985,.985)+a[...,None]*A(.0,.0,.0);return c
# neck and shoulders in the colour of the face
hd=rgba('/tmp/art/src/art_15_hhead.png');u_=hd[...,:3][hd[...,3]>.98];u_=u_[(u_[:,0]>.93)&(u_[:,1]>.78)&(u_[:,1]<.90)&(u_[:,2]>.62)&(u_[:,2]<.80)];FC=np.median(u_,0);print('skin',FC,len(u_))
sk=S.m([[(224,84),(221,122),(213,138),(196,150),(196,196),(328,196),(328,150),(311,138),(303,122),(300,84)]]);S.over(np.broadcast_to(FC,sk.shape+(3,)),sk);u=np.clip((Y-96)/62,0,1);S.b[...,:3]*=1-(1-A(.86,.68,.62))*((1-sst(0,1,u))*sk)[...,None];S.b[...,:3]*=1-(1-A(.90,.74,.68))*(np.clip(1-abs(abs(X-262)-(34-6*np.clip((Y-150)/30,-1,1))-6)/7,0,1)*np.clip(1-abs(Y-154)/14,0,1)*.35*sk)[...,None]
lay(body*armL[...,None],1,0,0,tone=skin)
K=.76;HX,HY=262,131;R=.0
def hp(x,y):return HX+(x-226)*K*math.cos(R)-(y-404)*K*math.sin(R),HY+(x-226)*K*math.sin(R)+(y-404)*K*math.cos(R)
lay(rgba('/tmp/art/src/art_19_htailF.png'),1,*hp(442,251),K,R-.10,7,14)
wp=(489,64);lay(wand,5,wp[0],wp[1],1.18,.20,90,80+118,sh=(1.5,5,4,.35))          # the wand, then the fist that holds it
lay(body*armR[...,None],1,0,0,tone=skin,sh=(1.5,5,4,.35))
lay(gown,3,0,0,ax=70,ay=70,sh=(0,4,4,.42),flt=cv2.INTER_LINEAR)
# head: the book's own painting. puppet units: neck point (262,334-203), picture scale .76, turning point (226,404)
shd=(1.5,8,9,.46)
lay(rgba('/tmp/art/src/art_18_htailN.png'),1,*hp(54,341),K,R+.06,110,21,sh=(1.5,5,5,.40))
def chin(c,a):          # a soft pencil line where the cut-out ends, darkest under the chin
    lo=np.clip(a-cv2.warpAffine(blur(a,1.6),np.float32([[1,0,0],[0,1,-4]]),(S.W,S.H)),0,1)*a;hi=np.clip(blur(a,1.2)*(1-blur(a,1.2))*4,0,1)*a;return c*(1-(1-A(.70,.44,.34))*np.clip(lo*1.3,0,1)[...,None])*(1-(1-A(.72,.52,.44))*(hi*.55)[...,None])
lay(hd,1,*hp(0,0),K,R,sh=shd,tone=chin)
lay(crown,6,*hp(222,44),1.12,-.035+R,100,110+6,sh=(1.2,4,3,.50))
np.save('/tmp/art/zoey.npy',S.b.astype(np.float16));u=np.dstack([np.clip(S.b[...,:3]/np.maximum(S.b[...,3:],1e-3),0,1),S.b[...,3:]]);save('/tmp/art/zoey.png',u,A(.55,.45,.62));print(S.W,S.H)
