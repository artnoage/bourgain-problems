# True frequencies of small DNLS systems (weighted Birkhoff averages) versus omega^{B}-type formulas.
import numpy as np, itertools
from scipy.integrate import solve_ivp
rng=np.random.default_rng(11)
n=4; W=4.0
V0=W*rng.random(n); b=1+rng.random(n)
T=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
lam,Q=np.linalg.eigh(np.diag(V0)+T)   # columns
phi=Q.T
S=phi**2; G=(b*phi**4).sum(1)
B=2*np.einsum('x,ix,jx->ij',b,S,S); B[np.diag_indices(n)]/=2
z=rng.normal(size=n)+1j*rng.normal(size=n); z/=np.abs(z).max()
hh=rng.normal(size=n)
def run(eps,Tm=6000.0,npts=60001):
    q0=eps*z; h=eps**2*hh; V=V0+h
    u0=phi@q0
    def f(t,y):
        q=y[:n]+1j*y[n:]
        d=-1j*(V*q+T@q+b*np.abs(q)**2*q)
        return np.concatenate([d.real,d.imag])
    t=np.linspace(0,Tm,npts)
    sol=solve_ivp(f,(0,Tm),np.concatenate([q0.real,q0.imag]),method='DOP853',rtol=1e-13,atol=1e-15,t_eval=t)
    q=(sol.y[:n]+1j*sol.y[n:]).T
    u=q@phi.T
    du=(V*q+(q@T)+b*np.abs(q)**2*q)@phi.T      # = i du/dt
    inst=np.real(du/u)
    s=(np.arange(npts)+0.5)/npts; w=np.exp(-1/(s*(1-s))); w/=w.sum()
    om=(w[:,None]*inst).sum(0)
    act=(w[:,None]*np.abs(u)**2).sum(0)
    pred1=lam+S@h+B@np.abs(u0)**2
    return om,pred1,np.abs(u0)**2,act,np.abs(u).min(0),h
print("eigenvalues",lam)
prev=None
for eps in (0.2,0.1,0.05,0.025):
    om,p1,J0,act,mn,h=run(eps)
    err=np.abs(om-p1)
    print("eps",eps,"|omega-(lam+Sh+B xi)|=",err,"ratio",(prev/err if prev is not None else ""),"min|u|/eps",mn.min()/eps)
    # effective potential identity: (Sh)+B xi = S g + v
    g=h+2*b*(S.T@J0); v=-G*J0
    print("    identity (6.3) with R_1 = everything:",np.abs(S@h+B@J0-(S@g+v)).max())
    prev=err
