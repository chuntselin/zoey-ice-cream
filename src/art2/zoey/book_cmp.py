# the book on the left, the model in the same pose on the right
from pose import *
def pair(ref,S,cx,cy,q=2,spp=8,crop=None,**k):
    """S: px per unit in the reference; cx,cy: where the centre of the head lies in it"""
    H,W=ref.shape[:2];eyes,mo,look,lift=k.pop('eyes'),k.pop('mouth_'),k.pop('look',(0,0)),k.pop('lift',0.);z=Zoey(W*q,H*q,S*q,0,0,**k);h=z.at([(0,.06,0)])[0]/q;z.x0+=(h[0]-cx)/S;z.y0-=(h[1]-cy)/S;s=Pic(z,spp);zoey(s,eyes,mo,look,lift);I=paper(s.C,hx('#fdf0dc'),s.u);return cv2.resize(I,(W,H),interpolation=cv2.INTER_AREA)
R=lambda p,a,b,c,d:cv2.cvtColor(cv2.imread(p)[b:d,a:c],cv2.COLOR_BGR2RGB).astype(np.float32)/255
if __name__=='__main__':
    t=time.time();q=2 if len(sys.argv)>1 else 1
    A=R('/tmp/zo/r_p02.png',300,0,1060,980);a=pair(A,310,770-300,345,q,8 if q>1 else 5,yaw=24,roll=-17,pitch=0,byaw=4,eyes='laugh',mouth_='laugh',pack=False,pose=dict(ELL=(-.66,2.02,.06),WRL=(-.40,1.66,.46),FL=(.9,-.25,.1),NL=(0,.1,-1),ELR=(.66,2.02,.06),WRR=(.40,1.66,.46),FR=(-.9,-.25,.1),NR=(0,.1,-1)))
    C=R('/tmp/zo/r_cover.png',12,10,1540,1010);c=pair(C,492,700,470,q,8 if q>1 else 5,yaw=26,roll=-21,pitch=0,byaw=0,eyes='open',mouth_='laugh',look=(.014,.012),pack=False)
    out('/tmp/art/zoey/c1.png',np.hstack([A,a]));out('/tmp/art/zoey/c2.png',np.hstack([C,c]));print(round(time.time()-t,1),'s')
