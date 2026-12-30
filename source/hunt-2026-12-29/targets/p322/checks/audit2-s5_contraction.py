# evidence only: principal eigenvalue of (P_s g)(x) = 1/2 sum_v |A_{v,E} e_x|^{-2s} g(T_{v,E} x); Lemma 3 needs it < 1, also at |E| = 2+|lambda|
import numpy as np
def pe(lam,E,s,N=20000,it=6000):
    x=(np.arange(N)+0.5)*np.pi/N
    g=np.ones(N); ops=[]
    for v in (lam,-lam):
        X=(E-v)*np.cos(x)-np.sin(x); Y=np.cos(x)
        nrm=(X*X+Y*Y)**(-s)
        t=np.mod(np.arctan2(Y,X),np.pi)*N/np.pi-0.5
        i=np.floor(t).astype(int); f=t-i
        ops.append((nrm,i%N,(i+1)%N,f))
    r=1.0
    for k in range(it):
        h=sum(0.5*n*(g[i]*(1-f)+g[j]*f) for n,i,j,f in ops)
        r=h.max(); g=h/r
    return r
for lam in (0.1,0.25):
    for E in (0.0,1.0,1.9,2.0,2+lam/2,2+lam,-(2+lam)):
        print("lam=%.2f E=%+.3f "%(lam,E)+" ".join("s=%.2f: 1-rho=%.3e"%(s,1-pe(lam,E,s)) for s in (0.05,0.1,0.2)))
