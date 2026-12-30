# True frequencies as functions of (g,v,theta0): fixed effective potential g and angles, vary v_j -> d omega_i/d v_j ~ delta_ij ?
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(3)
n=4; W=3.0
V0=W*rng.random(n); b=1+rng.random(n)
T=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
lam,Q=np.linalg.eigh(np.diag(V0)+T); phi=Q.T
S=phi**2; G=(b*phi**4).sum(1)
B=2*np.einsum('x,ix,jx->ij',b,S,S); B[np.diag_indices(n)]/=2
th0=2*np.pi*rng.random(n)
def freq(h,u0,Tm=4000.0,npts=40001):
    V=V0+h; q0=phi.T@u0
    def f(t,y):
        q=y[:n]+1j*y[n:]; d=-1j*(V*q+T@q+b*np.abs(q)**2*q)
        return np.concatenate([d.real,d.imag])
    t=np.linspace(0,Tm,npts)
    sol=solve_ivp(f,(0,Tm),np.concatenate([q0.real,q0.imag]),method='DOP853',rtol=1e-13,atol=1e-15,t_eval=t)
    q=(sol.y[:n]+1j*sol.y[n:]).T; u=q@phi.T
    du=(V*q+(q@T)+b*np.abs(q)**2*q)@phi.T
    s=(np.arange(npts)+0.5)/npts; w=np.exp(-1/(s*(1-s))); w/=w.sum()
    return (w[:,None]*np.real(du/u)).sum(0)
def point(g,v):
    xi=-v/G; h=g-2*b*(S.T@xi)
    return h,np.sqrt(xi)*np.exp(-1j*th0)
print("Jacobian of the first approximation in the action variables alone, B: cond =",np.linalg.cond(B)," det B/prod G =",np.linalg.det(B)/np.prod(G))
for eps in (0.1,0.05):
    xi=eps**2*np.array([1.0,0.7,0.8,0.9]); h0=eps**2*0.3*np.ones(n)
    g=h0+2*b*(S.T@xi); v=-G*xi
    Jm=np.zeros((n,n)); d=0.05*eps**2
    for j in range(n):
        vp=v.copy();vp[j]+=d*G[j]; vm=v.copy();vm[j]-=d*G[j]
        Jm[:,j]=(freq(*point(g,vp))-freq(*point(g,vm)))/(2*d*G[j])
    print("eps",eps," max|d omega_i/d v_j - delta_ij| =",np.abs(Jm-np.eye(n)).max())
    print(np.round(Jm,4))
