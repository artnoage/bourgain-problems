# exact enumeration of E ||A_I(e)||^{-1} for Bernoulli {0,sigma}, compare with q_0^{floor(n/2)}
import numpy as np
from q0 import q0
def norms(e,sigma,n):
    # all 2^n products
    A = np.eye(2)[None,:,:]
    mats=[np.array([[e-v,-1.],[1.,0.]]) for v in (0.,sigma)]
    for _ in range(n):
        A = np.concatenate([m@A for m in mats])
    s = np.linalg.norm(A,ord=2,axis=(1,2))
    return s
for sigma,K,N in ((0.3,80,4096),(1.,320,16384),(2.,320,32768)):
    q=max(q0(sigma,0.5,K,N))
    print("sigma",sigma,"q0(lower approx)=%.6f"%q)
    for n in (2,3,4,6,8,10,12,14,16):
        worst=-1
        for e in np.linspace(-4,4+sigma,81 if n<=12 else 25):
            m = np.mean(1/norms(e,sigma,n))
            if m>worst: worst,ew=m,e
        print("  n=%2d  max_e E||A||^-1 = %.5f at e=%.2f   bound q0^[n/2] = %.5f   ok=%s"%(n,worst,ew,q**(n//2),worst<=q**(n//2)))
