import numpy as np, ctypes, math
from numpy.ctypeslib import ndpointer
lib=ctypes.CDLL('./libwin.so'); lib.maxbad.restype=ctypes.c_int
lib.maxbad.argtypes=[ndpointer(ctypes.c_double),ctypes.c_int,ctypes.c_double,ctypes.c_double,ctypes.c_double,ndpointer(ctypes.c_int)]
al=(math.sqrt(5)-1)/2
def eig(p):
    n=len(p); H=np.diag(p)+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1); return np.linalg.eigvalsh(H)
def lyap(v,e,N=200000):
    # Lyapunov exponent by long product
    x=(0.1234567+np.arange(N)*al); p=v(x); a,b=1.0,0.3; lg=0
    for q in p:
        a,b=(e-q)*a-b,a
        s=abs(a)+abs(b)
        if s>1e50: a/=s;b/=s;lg+=math.log(s)
    return (lg+math.log(abs(a)+abs(b)))/N
def count(p,e,L,T):
    ep=np.zeros(400,dtype=np.int32); c=lib.maxbad(p,len(p),e,L,T,ep); return c,ep[:2*c].reshape(-1,2)
rng=np.random.default_rng(1)
M=250; n=np.arange(-M,M+1)
print("=== almost Mathieu, J=1, lambda=2")
lam=2.0; v=lambda x:2*lam*np.cos(2*np.pi*x); L=math.log(lam)
for T in (8,12,16,24):
    best={}
    for x in [0.0,al/2,0.5,(7*al)%1/2]+list(rng.random(12)):
        p=v(x+n*al); ev=eig(p); 
        cs=[count(p,e,L,T)[0] for e in np.concatenate([ev[::5],rng.uniform(ev[0],ev[-1],40)])]
        best[round(x,4)]=max(cs)
    print("T=%d"%T,"max number of disjoint bad windows over all tested (x,e):",max(best.values()),best)
