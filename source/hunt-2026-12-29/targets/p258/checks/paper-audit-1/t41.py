# Lemma 4.1: random and adversarial tests. ratio = |w_m| (2+mM) / (|w_0| s delta^2), must be >= 1 for the largest admissible delta
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(1)
def sl2(p,q,r):   # rot(p) diag(e^r,e^-r) rot(q)
    c,s=np.cos(p),np.sin(p); C,S=np.cos(q),np.sin(q); a,b=np.exp(r),np.exp(-r)
    return np.array([[c*a*C-s*b*S, -c*a*S-s*b*C],[s*a*C+c*b*S, -s*a*S+c*b*C]])
def ratio(params,m,M):
    params=np.asarray(params).reshape(m,3)
    P=np.eye(2); w=np.array([1.0,0.0]); mn=1.0
    lm=np.log(M)
    for p,q,x in params:
        r=lm*np.sin(x)**2          # 0<=r<=log M, so ||S||<=M
        S=sl2(p,q,r); P=S@P; w=S@w
        mn=min(mn,np.hypot(*w))
    s=np.linalg.norm(P,2)
    return np.hypot(*w)*(2+m*M)/(s*mn**2)
best=1e9
cnt=0
for m in (1,2,3,4,6,10,20):
    for M in (1.01,1.5,2,4,10,50):
        mr=1e9
        for _ in range(4000):
            v=ratio(rng.uniform(-np.pi,np.pi,3*m),m,M); mr=min(mr,v); cnt+=1
        mo=1e9
        if m<=6:
            for _ in range(12):
                res=minimize(lambda p:np.log(ratio(p,m,M)),rng.uniform(-np.pi,np.pi,3*m),method='Nelder-Mead',options=dict(maxiter=6000,maxfev=6000,xatol=1e-10,fatol=1e-12))
                mo=min(mo,np.exp(res.fun))
        print(f"m={m:2d} M={M:5.2f} random min={mr:9.4f} optimized min={mo:9.4f}")
        best=min(best,mr,mo)
print("number of random samples",cnt,"overall min of ratio (must be >=1):",best)
