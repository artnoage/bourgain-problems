import numpy as np
from t_spec_fn import setup,Lm
from ps import delta
n=30; nodes,P=setup(n)
for th in (0,1):
    bs=np.arange(0.2,12,0.02)
    r=np.array([np.abs(np.linalg.eigvals(Lm(delta+1j*b,n,nodes,P,th))).max() for b in bs])
    m=bs>=1; k=np.argmax(np.where(m,r,0)); print("theta",th,"max over 1<=b<=12 on a grid of step .02:",r[k],"at b=",bs[k])
