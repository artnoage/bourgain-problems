import numpy as np
from common import *
def prof(pot,e,ys):
    Ls=np.array([green_avg(pot,e,y,nx=2048,nit=60)[1] for y in ys])
    return Ls, np.diff(Ls)/np.diff(ys)/2/np.pi
ys=np.arange(0.20,0.32,0.01)
for e in (-3.95,-4.5,-5.0,-5.4,-5.6,-5.8,-5.84):
    Ls,s=prof(POT_A,e,ys)
    print(e,np.array2string(s,precision=3,suppress_small=True))
