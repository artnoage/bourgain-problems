import numpy as np
from t_spec_fn import setup,Lm
from ps import delta
n=44; nodes,P=setup(n)
for sg in (delta,delta-0.02):
    for th in (0,1):
        bs=np.arange(0,48.01,0.5)
        r=np.array([np.abs(np.linalg.eigvals(Lm(sg+1j*b,n,nodes,P,th))).max() for b in bs])
        o=np.argsort(-r)[:8]
        print("sigma-delta",round(sg-delta,3),"theta",th,"b=0:",round(r[0],5)," max b>=1:",round(r[bs>=1].max(),5)," top:",[(float(bs[k]),round(float(r[k]),4)) for k in o],flush=True)
