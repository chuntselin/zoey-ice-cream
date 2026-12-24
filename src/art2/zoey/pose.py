from zbody import *
# holds an ice cream out to the right and waves with the other hand
GIVE=dict(ELL=(-.76,2.22,.12),WRL=(-1.03,2.60,.30),FL=(-.20,1,.08),NL=(.10,0,1),ELR=(.70,2.12,.24),WRR=(1.03,2.30,.56),FR=(.80,.22,.42),NR=(-.35,.05,.94),TL=(-.24,0,1),TR=(.20,0,1),HIL=(-.24,1.20,0),KNL=(-.27,.80,.05),ANL=(-.30,.295,.02),KNR=(.27,.80,.02),ANR=(.29,.295,-.03))
def grip(p,sz=1.,s=(.10,1,.12)):
    W=np.array(p['WRR'],float);f=np.array(p['FR'],float);f/=np.linalg.norm(f);n=np.array(p['NR'],float);n-=f*(n@f);n/=np.linalg.norm(n);a=np.array(s,float);a/=np.linalg.norm(a);c=W+f*.182+n*.112;return (c-a*.15*sz,a,sz)
if __name__=='__main__':
    t=time.time();S=230;z=Zoey(900,1220,S,.12,2.50,yaw=20,byaw=12,roll=5,pitch=2,pose=GIVE,curl=(.05,1.0),ice=grip(GIVE,.92));s=Pic(z,6);print(round(time.time()-t,1));zoey(s,*(sys.argv[1:3] or ('open','laugh')));out('/tmp/art/zoey/b.png',paper(s.C,hx('#fff6e8'),s.u));print(round(time.time()-t,1),'s')
