# Tail of (b): P(|E2-E1 - 2|b|| <= s) for N=2, Cantor / uniform; and P( min_{k in Z} |sum k_i E_i - e0| <= s ) for small N
import numpy as np, itertools
rng=np.random.default_rng(5)
def cantor(sz):
    d=rng.integers(0,2,size=sz+(34,))*2
    return (d*3.0**(-np.arange(1,35))).sum(axis=-1)
M=4_000_000
b1=1.0
for name,al,V in (("uniform",1.0,rng.random((M,2))),("cantor",np.log(2)/np.log(3),cantor((M//2,2)))):
    gap=np.sqrt((V[:,0]-V[:,1])**2+4*b1*b1)-2*b1
    prev=None
    print(name,"alpha=%.3f"%al)
    for s in 3.0**(-np.arange(2,14)):
        p=(gap<=s).mean()
        print("   s=%.2e P=%.3e  P/s^(alpha/2)=%.3f"%(s,p,p/s**(al/2)))
# small N, all k with |k|_1=m
def Zset(N,m):
    out=[]
    for k in itertools.product(range(-m,m+1),repeat=N):
        if sum(map(abs,k))==m: out.append(k)
    return np.array(out)
for N in (3,4,5):
    for m in (2,3,4):
        Z=Zset(N,m)
        M=40000
        V=rng.random((M,N))
        J=np.zeros((M,N,N)); 
        for i in range(N): J[:,i,i]=V[:,i]
        for i in range(N-1): J[:,i,i+1]=J[:,i+1,i]=1.0
        E=np.linalg.eigvalsh(J)
        T=np.abs(E@Z.T)          # e0=0
        mn=T.min(axis=1)
        line="N=%d m=%d |Z|=%d  "%(N,m,len(Z))
        for s in (1e-2,1e-3,1e-4): line+=" P(min<=%.0e)=%.4f"%(s,(mn<=s).mean())
        print(line)
