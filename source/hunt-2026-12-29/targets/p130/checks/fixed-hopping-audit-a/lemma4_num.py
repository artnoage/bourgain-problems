import numpy as np, ctypes, time, sys
lib=ctypes.CDLL('./libquad.so'); lib.min_gradient.restype=ctypes.c_double; lib.min_f.restype=ctypes.c_double
from scipy.linalg import eigh_tridiagonal
def eig(V):
    return eigh_tridiagonal(V,np.ones(len(V)-1))
def minG(U,nt=8):
    P=np.ascontiguousarray(U**2); q=(ctypes.c_int*4)(); n=P.shape[0]
    g=lib.min_gradient(n,P.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),q,nt); return g,list(q)
def minf(E):
    q=(ctypes.c_int*4)(); E=np.ascontiguousarray(E); f=lib.min_f(len(E),E.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),q); return f,list(q)
def brute(U):
    P=U**2; n=P.shape[0]; best=9
    pr=[(a,b) for a in range(n) for b in range(a,n)]
    for i,(a,b) in enumerate(pr):
        for (c,d) in pr[i+1:]:
            if len({a,b}&{c,d}) or (a==b and c==d): continue
            best=min(best,np.abs(P[:,a]+P[:,b]-P[:,c]-P[:,d]).max())
    return best
if __name__=='__main__':
    rng=np.random.default_rng(1)
    V=rng.uniform(0,2,12); E,U=eig(V); print('self-test',minG(U)[0],brute(U))
    n=100
    for W in [0.05,0.2,1,2,4,8]:
        t=time.time(); G=[];F=[];gap=[]
        for s in range(400):
            V=rng.uniform(0,W,n); E,U=eig(V); G.append(minG(U)[0]); F.append(minf(E)[0]); gap.append(np.diff(E).min())
        G=np.array(G);F=np.array(F);gap=np.array(gap)
        print('n=%d W=%g: min G: min %.2e median %.2e | min gap: min %.1e med %.1e | min|f|: min %.1e med %.1e | corr(log G,log gap)=%.2f | min over samples of G/gap = %.2e  (%.0fs)'%(n,W,G.min(),np.median(G),gap.min(),np.median(gap),F.min(),np.median(F),np.corrcoef(np.log(G),np.log(gap))[0,1],(G/gap).min(),time.time()-t),flush=True)
