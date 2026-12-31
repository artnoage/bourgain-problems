"""Test of Theorem 3 for TWO factors.
(A) Gamma_1 = Gamma_2 = Z, F_1 = F_2 = {0,1,3}; X = F_1 x F_2 (9 characters of T^2).
    (a) reduction modulo (p1,p2);  (b) phi(n1,n2) = n1 + Q n2 into Z, Q > 2 R_1.
    sup norm of random polynomials with spectrum in X and of numerically optimised ones: the ratio
    ||p o Psi|| / ||p|| must lie in [1/||rho||, 1], ||rho|| <= ||rho_1|| ||rho_2||.
(B) with torsion: Gamma_1 = Z x Z/4, F_1 = {(0,0),(1,1),(3,2),(2,3)}, Gamma_2 = Z, F_2 = {0,1,3}; H_1 = Z/M x Z/4.
(C) hypothesis violated: p <= R-range (phi not injective on D or not even on X) -> ratio may collapse.
"""
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(2)
def rho1(F,R): return 1+sum(1/(1-abs(k)/(R+1))-1 for k in F)

def grid(n): return np.exp(2j*np.pi*np.arange(n)/n)
F=[0,1,3]; X=[(a,b) for a in F for b in F]
N=96
z=grid(N)
T2=np.stack([np.outer(z**a,z**b).ravel() for a,b in X],1)              # characters on a 96x96 grid of T^2
def sub(p1,p2):
    u,v=grid(p1),grid(p2); return np.stack([np.outer(u**a,v**b).ravel() for a,b in X],1)
def line(Q,m=None):
    m=m or 16*(3+3*Q); w=grid(m); return np.stack([w**(a+Q*b) for a,b in X],1)
def worst(S,starts=40):
    """minimise ||p||_S/||p||_{T^2} (smooth p-norm surrogate, then exact evaluation on the grids)"""
    best=1.0
    def ratio(x):
        a=x[:9]+1j*x[9:]; return np.abs(S@a).max()/np.abs(T2@a).max()
    for _ in range(starts):
        x=rng.normal(size=18)
        r=minimize(ratio,x,method='Powell',options=dict(maxiter=6000,maxfev=6000,xtol=1e-6,ftol=1e-9))
        best=min(best,r.fun)
    return best
def rand(S,m=4000):
    a=rng.normal(size=(9,m))+1j*rng.normal(size=(9,m))
    r=np.abs(S@a).max(0)/np.abs(T2@a).max(0); return r.min(),r.max()
print("(A)(a) reduction modulo (p1,p2)")
for p1,p2 in [(9,9),(9,21),(21,21),(41,41),(5,5),(4,4),(3,3)]:
    R1,R2=(p1-1)//2,(p2-1)//2
    b=rho1(F,R1)*rho1(F,R2) if min(R1,R2)>=3 else float('inf')
    lo,hi=rand(sub(p1,p2)); w=worst(sub(p1,p2),6)
    print("  p=(%2d,%2d) random ratios in [%.4f,%.4f], optimised minimum %.4f, lower bound 1/||rho|| >= %.4f  ok=%s"%(p1,p2,lo,hi,w,1/b,w>=1/b-1e-3 and hi<=1+2e-3))
print("(A)(b) phi(n1,n2)=n1+Q n2, Q>2R1")
for Q in [3,4,7,9,21,41]:
    R1=(Q-1)//2
    b=rho1(F,R1)*rho1(F,1000) if R1>=3 else float('inf')
    lo,hi=rand(line(Q)); w=worst(line(Q),6)
    print("  Q=%2d random ratios in [%.4f,%.4f], optimised minimum %.4f, lower bound 1/||rho|| >= %.4f  ok=%s"%(Q,lo,hi,w,1/b,w>=1/b-1e-3 and hi<=1+2e-3))
