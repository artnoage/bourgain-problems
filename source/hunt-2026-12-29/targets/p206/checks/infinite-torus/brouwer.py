# exact solutions P^ = eps*p of |P^| = |(VP)^| in the symmetric class, by averaged iteration
import numpy as np
rng=np.random.default_rng(1)
def setup(K,a):
    x=np.arange(K)/K
    # theta odd, degree one
    th=2*np.pi*x
    for m,am in enumerate(a,1): th=th+am*np.sin(2*np.pi*m*x)
    return x,th
def applyV(P_hat,v,K):
    # P_hat real coefficients (index 0..K-1) -> (V P)^
    P=np.fft.ifft(P_hat)*np.sqrt(K)
    return (np.fft.fft(v*P)/np.sqrt(K)).real
def solve(eps,v,K,p0,n=200000,tol=1e-13):
    p=p0.copy()
    for i in range(n):
        q=np.abs(applyV(eps*p,v,K))
        r=np.linalg.norm(q-p)
        p=(p+q)/2
        nn=np.linalg.norm(p)
        if r/nn<tol: break
    return p/np.linalg.norm(p), r/nn, nn, i
for a in ([0.0],[1.5],[2.0,1.0],[3.0,1.0,0.7]):
    for K in (31,101,301):
        x,th=setup(K,a); v=np.exp(-2j*th)
        # localized target at site j0 with phase phi
        out=[]
        for trial in range(4):
            j0=rng.integers(1,K//2); phi=rng.uniform(0,2*np.pi)
            P0=np.zeros(K,complex); P0[j0]=np.exp(1j*phi); P0[-j0]=np.exp(-1j*phi)
            P0h=(np.fft.fft(P0)/np.sqrt(K)).real
            eps=np.where(P0h>=0,1.0,-1.0)
            p,r,nn,it=solve(eps,v,K,np.abs(P0h)+0.0,n=40000)
            P=np.fft.ifft(eps*p)*np.sqrt(K)
            E=np.abs(P)**2
            out.append((round(E[j0]+E[-j0],3), round(p.sum()/np.sqrt(K),3), round(1/(K*np.sum(p**4)),3), f"{r:.0e}"))
        # random eps
        eps=rng.choice([-1.0,1.0],K)
        p,r,nn,it=solve(eps,v,K,np.ones(K)/np.sqrt(K),n=40000)
        print(a,K,"loc:",out,"rand: sum p/sqrtK",round(p.sum()/np.sqrt(K),3),"PR",round(1/(K*np.sum(p**4)),3),f"{r:.0e}")
