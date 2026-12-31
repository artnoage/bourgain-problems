import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(2)
def sl2(p,q,r):
    c,s=np.cos(p),np.sin(p); C,S=np.cos(q),np.sin(q); a,b=np.exp(r),np.exp(-r)
    return np.array([[c*a*C-s*b*S, -c*a*S-s*b*C],[s*a*C+c*b*S, -s*a*S+c*b*C]])
def rat(par,m,M):
    par=np.asarray(par).reshape(m,3); P=np.eye(2); w=np.array([1.,0.]); rho=[1.0]
    for p,q,x in par:
        S=sl2(p,q,np.log(M)*np.sin(x)**2); P=S@P; w=S@w; rho.append(np.hypot(*w))
    F=1+M*sum(1/(rho[i-1]*rho[i]) for i in range(1,m+1))+rho[-1]**-2
    return rho[-1]*F/np.linalg.norm(P,2)
mn=1e9
for m in (1,2,3,5,8,15):
    for M in (1.05,1.5,3,10,40):
        a=min(rat(rng.uniform(-np.pi,np.pi,3*m),m,M) for _ in range(3000)); b=1e9
        if m<=5:
            for _ in range(8):
                r=minimize(lambda p:np.log(rat(p,m,M)),rng.uniform(-np.pi,np.pi,3*m),method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000)); b=min(b,np.exp(r.fun))
        mn=min(mn,a,b)
print("derivation B: min of rho_m*F/||P|| over all tests (must be >=1):",mn)
