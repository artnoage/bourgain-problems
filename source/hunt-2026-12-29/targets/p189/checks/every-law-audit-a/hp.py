# high precision eigenpairs of Jacobi matrices Delta+V on [0,n-1]
import mpmath as mp, numpy as np
from scipy.linalg import eigh_tridiagonal
def charpoly(e,V):
    p0,p1=mp.mpf(0),mp.mpf(1); d0,d1=mp.mpf(0),mp.mpf(0)
    for v in V:
        p0,p1,d0,d1 = p1,(e-v)*p1-p0,d1,p1+(e-v)*d1-d0
    return p1,d1
def eigs(V,dps):
    mp.mp.dps=dps
    V=[mp.mpf(v) for v in V]; n=len(V)
    if n==1: return [V[0]],[[mp.mpf(1)]]
    # bisection with Sturm counts for robust separation, then Newton
    def count(e):  # number of eigenvalues < e
        c=0; q=mp.mpf(1)
        for i,v in enumerate(V):
            q=(v-e)-(1/q if i>0 else 0)
            if q==0: q=mp.mpf(10)**(-dps)
            if q<0: c+=1
        return c
    w=eigh_tridiagonal(np.array([float(v) for v in V]),np.ones(n-1),eigvals_only=True)
    E=[]
    for k in range(n):
        lo=mp.mpf(w[k])-mp.mpf(10)**(-12); hi=mp.mpf(w[k])+mp.mpf(10)**(-12)
        while count(lo)>k: lo-=mp.mpf(10)**(-11)
        while count(hi)<k+1: hi+=mp.mpf(10)**(-11)
        # isolate
        while count(lo)!=k or count(hi)!=k+1:
            mid=(lo+hi)/2
            if count(mid)<=k: lo=mid
            else: hi=mid
        # a number of bisection steps then Newton
        for _ in range(30):
            mid=(lo+hi)/2
            if count(mid)<=k: lo=mid
            else: hi=mid
        e=(lo+hi)/2
        for _ in range(60):
            p,d=charpoly(e,V); s=p/d
            enew=e-s
            if not (lo<=enew<=hi):
                mid=(lo+hi)/2
                if count(mid)<=k: lo=mid
                else: hi=mid
                enew=(lo+hi)/2
            if abs(enew-e)<mp.mpf(10)**(-dps+8): e=enew; break
            e=enew
        E.append(e)
    P=[]
    for e in E:
        # glue left and right solutions at the maximum of the double precision vector for stability
        L=[mp.mpf(1)]; prev=mp.mpf(0)
        for i in range(n-1):
            L.append((e-V[i])*L[i]-(L[i-1] if i>0 else 0))
        R=[mp.mpf(0)]*n; R[n-1]=mp.mpf(1)
        for i in range(n-1,0,-1):
            R[i-1]=(e-V[i])*R[i]-(R[i+1] if i<n-1 else 0)
        # choose gluing point: maximises |L*R|
        j=max(range(n),key=lambda i:abs(L[i]*R[i]))
        f=[L[i]/L[j] if i<=j else R[i]/R[j] for i in range(n)]
        nn=mp.sqrt(mp.fsum(x*x for x in f))
        P.append([x/nn for x in f])
    return E,P
def residual(V,E,P):
    n=len(V); r=mp.mpf(0)
    for e,f in zip(E,P):
        for i in range(n):
            s=(f[i-1] if i>0 else 0)+(f[i+1] if i<n-1 else 0)+(mp.mpf(V[i])-e)*f[i]
            r=max(r,abs(s))
    return r
if __name__=="__main__":
    rng=np.random.default_rng(0)
    V=[int(x) for x in rng.integers(0,2,40)]
    E,P=eigs(V,80); print("residual",mp.nstr(residual(V,E,P),5)," min gap",mp.nstr(min(E[i+1]-E[i] for i in range(len(E)-1)),8))
