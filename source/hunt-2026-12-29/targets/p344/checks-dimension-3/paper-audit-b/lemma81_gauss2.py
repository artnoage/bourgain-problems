# Exact Gaussian criterion for Lemma 8.1 (sw=0): v_i=exp(-<A_i x,x>), A_i>=0, A_i n_i=0, n_i=e_i-mu c_i, |c_i|<=2. Scale so that 4t=1.
# P_t v(x)=det(1+A)^(-1/2) exp(-<A(1+A)^-1 x,x>).  With A=a*sum A_i:
#   ratio(x)=det(1+A)^(-1/2) prod det(1+A_i)^(a/2) * exp(<Q x,x>),  Q=a*sum A_i(1+A_i)^-1 - A(1+A)^-1.
# The lemma requires Q<=0 (otherwise the ratio is unbounded in x) and ratio(0)<=2.
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(3)
def mats(par,mu):
    As=[]
    for i in range(3):
        p=par[6*i:6*i+6]
        th=p[0]; l1=np.exp(np.clip(p[1],-12,12)); l2=np.exp(np.clip(p[2],-12,12))
        c=p[3:6]; nn=np.linalg.norm(c); c=c*(2*np.tanh(nn)/nn) if nn>0 else c
        n=np.eye(3)[i]-mu*c; n/=np.linalg.norm(n)
        Q,_=np.linalg.qr(np.column_stack([n,np.eye(3)[(i+1)%3],np.eye(3)[(i+2)%3]]))
        E=Q[:,1:]; R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]])
        As.append((E@R)@np.diag([l1,l2])@(E@R).T)
    return As
I=np.eye(3)
def f(A): 
    w,V=np.linalg.eigh(A); w=np.maximum(w,0); return V@np.diag(w/(1+w))@V.T, np.log1p(w).sum()
def crit(par,mu,a):
    As=mats(par,mu)
    fs=[f(A) for A in As]; FA,ldA=f(a*sum(As))
    Q=a*sum(x[0] for x in fs)-FA
    lam=np.linalg.eigvalsh(Q)[-1]
    lr=0.5*a*sum(x[1] for x in fs)-0.5*ldA
    return lam,lr
for a,mus in [(0.4,[0,0.02,0.05,0.08,0.09,0.1]),(0.5-2.0**-12,[0,4e-5,1e-4,1.5e-4,1.8e-4,2.5e-4,1e-3])]:
    for mu in mus:
        bl=-9; br=-9
        for trial in range(6):
            p0=rng.normal(size=18)*3
            r=minimize(lambda p:-crit(p,mu,a)[0],p0,method='Nelder-Mead',options=dict(maxiter=2500,maxfev=2500,xatol=1e-9,fatol=1e-14))
            bl=max(bl,-r.fun)
            r=minimize(lambda p:-crit(p,mu,a)[1],p0,method='Nelder-Mead',options=dict(maxiter=2500,maxfev=2500,xatol=1e-9,fatol=1e-14))
            br=max(br,-r.fun)
        print(flush=True,end="");print(f"a={a:.6f} mu={mu:.1e}: max eigenvalue of Q = {bl:.3e}   max ratio at x=0 = {np.exp(br):.6f}")
print("first-order threshold for mu: (1/a-2)/(4 sqrt 2):", [(a,(1/a-2)/(4*2**0.5)) for a in (0.4,0.5-2.0**-12)])
