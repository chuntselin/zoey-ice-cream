import sys;sys.path.insert(0,'/tmp/art')
from beast import *
for k,look,ir in(('deer',(.9,-.35),'#5a3018'),('cat',(.9,-.4),'#7a5a18'),('hare',(-.9,-.3),'#5a2c26'),('lion',(-.9,-.4),'#6a3a14'),('bear_h',(0,0),'#5a3420')):
    S=beast(k,4.,look=look,iris=ir,horn=dict(deer=(3,4,10,11)).get(k,()));np.save(f'/tmp/art/b_{k}.npy',S.b.astype(np.float16));json.dump(dict(ox=S.ox,oy=S.oy,sc=S.sc),open(f'/tmp/art/b_{k}.json','w'));print(k,S.W,S.H)
