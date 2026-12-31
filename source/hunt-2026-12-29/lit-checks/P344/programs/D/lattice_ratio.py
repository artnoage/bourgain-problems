"""Numerical test (evidence, not a proof): lattice sums
F(x,t)=sum_{k in {1..N}^d} e(k.x+|k|^2 t).  Since F factorises,
  R_d(N,p)=int |F|^p / (#k)^(p/2) = int_0^1 g_p(t)^d dt / N^(d p/2),  g_p(t)=int_0^1 |S_N(x,t)|^p dx.
Theorem 1.2 (or Cor. 1.5) says: bounded in N for p<2+4/d.  At p=2+4/d the ratio must grow like log N,
above it like the power N^(d p/2-d-2)."""
import numpy as np, sys
from multiprocessing import Pool
def block(args):
    N,ps,ds,t=args
    k=np.arange(1,N+1); L=4*N
    out=np.zeros((len(ds),len(ps[0])))
    ph=np.exp(2j*np.pi*np.outer(t,(k*k)%(1<<60)))
    A=np.zeros((len(t),L),dtype=complex); A[:,1:N+1]=ph
    S=np.abs(np.fft.fft(A,axis=1))
    for i,d in enumerate(ds):
        for j,p in enumerate(ps[i]):
            g=np.mean(S**p,axis=1); out[i,j]=np.sum(g**d)
    return out
if __name__=='__main__':
    ds=[2,3,4,5]
    ps=[[2+4/d-0.5*(4/d)*x for x in (1.0,0.3)]+[2+4/d]+[2+4/d+0.3] for d in ds]
    for i,d in enumerate(ds): print('d=%d: p = '%d,['%.3f'%p for p in ps[i]],' (sub, sub, critical, super)')
    pool=Pool()
    for N in (8,16,32,64,128,256):
        n=8*N*N; t=(np.arange(n)+0.5)/n*0.5   # symmetric about 1/2
        ch=max(1,min(2048,n//64))
        parts=[(N,ps,ds,t[i:i+ch]) for i in range(0,n,ch)]
        tot=sum(pool.imap_unordered(block,parts))/n
        print('N=%4d'%N,'  '.join('d=%d: '%d+' '.join('%8.4f'%(tot[i,j]/N**(d*ps[i][j]/2)) for j in range(4)) for i,d in enumerate(ds)),flush=True)
