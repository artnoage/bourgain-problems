from bad413 import get
from badcheck import *
import numpy as np
np.set_printoptions(precision=5,suppress=True,linewidth=160)
for seed,fam,idx in ((11,1,413),(12,1,434)):
    C,pt=get(seed,fam,idx); K=WallCoin(C,pt)
    print('|C|=\n',abs(C)); print('unitarity',abs(C.conj().T@C-np.eye(4)).max())
    print('x,y,z',pt)
    x,y,z=pt; d=np.array([z*x,z/x,z*y,z/y]); s=np.linalg.svd(np.eye(4)-np.diag(d)@C)[1]; print('sing. values of 1-dC at p',s)
    P=disc_poly(K.q); print('Disc coefficients (abs)',abs(P[4:21]))
    w=K.w1; print('crit',[ (abs(X),abs(Y),abs(w2-w)) for X,Y,w2,e in K.cp])
