# Passage from B(x_j,r) to Lambda_N (Prop. 2): labels of Lemma 2, nearest eigenvalues of the box, injectivity of i -> k(i), |l.lambda| against the box value
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(11)
def eig(V): return eigh_tridiagonal(V,np.ones(len(V)-1))
for W,N,extra in [(2.,1000,150),(4.,1000,60),(8.,1000,40)]:
    V=rng.uniform(0,W,2*N+1); lam,U=eig(V); sites=np.arange(-N,N+1)
    xb=np.abs(U).argmax(0)-N; order=np.argsort(xb,kind='stable'); lam=lam[order]; U=U[:,order]; xj=xb[order]   # labels j=-N..N
    shift=np.abs(xj-sites).max()
    bad=0; maxdiff=0; tests=0; mindist=1e9
    for t in range(1500):
        j=rng.integers(-N,N+1); m=rng.integers(2,5); R0=rng.integers(4,60)
        supp={j}
        while len(supp)<m: supp.add(int(np.clip(j+rng.integers(-R0,R0+1),-N,N)))
        supp=list(supp); R=max(supp)-min(supp); r=R+extra
        lo,hi=max(-N,xj[j+N]-r),min(N,xj[j+N]+r)
        e=eig(V[lo+N:hi+N+1])[0]
        ks=[np.abs(e-lam[i+N]).argmin() for i in supp]
        d=[np.abs(e-lam[i+N]).min() for i in supp]; tests+=1
        if len(set(ks))<len(supp): bad+=1
        maxdiff=max(maxdiff,max(d))
    print('W=%g N=%d: max|x_j-j|=%d ; %d random supports: injectivity failures %d, max |E_k(i)-lambda_i|=%.1e'%(W,N,shift,tests,bad,maxdiff))
# second derivative formula used in Prop. 1
n=30; V=rng.uniform(0,2,n); y=11; h=1e-4
E0,U0=eig(V); Vp=V.copy();Vp[y]+=h; Vm=V.copy();Vm[y]-=h
num=(eig(Vp)[0]-2*E0+eig(Vm)[0])/h**2
P=U0[y]**2; ana=np.array([2*sum(P[i]*P[k]/(E0[i]-E0[k]) for k in range(n) if k!=i) for i in range(n)])
print('second derivative of eigenvalues: max |numerical-formula| = %.1e (size %.1e)'%(np.abs(num-ana).max(),np.abs(ana).max()))
