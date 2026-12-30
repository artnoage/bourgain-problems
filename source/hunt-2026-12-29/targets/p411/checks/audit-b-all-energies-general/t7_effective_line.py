# tau=+1, line n1-n2=p with x-y+p*om = s (small), U = eta on this line.  First-order (degenerate) perturbation theory on the flat modes
# Phi_a = psi_a x phi_a gives the one-dimensional operator  s*diag(g_a) + eta*M,  M_ab = sum_n psi_a(n)^2 psi_b(n)^2  (M*1 = 1).
# Purpose: how small must eta be compared with s?  (dependence of the admissible size of U on the phase difference)
import numpy as np, scipy.linalg as sl
om=(5**.5-1)/2
def run(lam,mu,x=0.2137,R=700,keep=600):
    n=np.arange(-R,R+1)
    v=lambda y: 2*lam*np.cos(2*np.pi*y)+2*mu*np.sin(4*np.pi*y)
    dv=lambda y: -4*np.pi*lam*np.sin(2*np.pi*y)+8*np.pi*mu*np.cos(4*np.pi*y)
    e,psi=sl.eigh_tridiagonal(v(x+n*om),np.ones(2*R))
    c=n[np.argmax(np.abs(psi),axis=0)]
    idx=np.argsort(c); idx=idx[np.abs(c[idx])<=keep]
    P=psi[:,idx]**2; g=(dv(x+n*om)[:,None]*P).sum(0); M=P.T@P; lab=np.arange(len(idx))
    print(f"lambda={lam}, mu={mu}: {len(idx)} labels, max|g|={np.abs(g).max():.1f}, min|g|={np.abs(g).min():.2e}, mean of 1-M_aa = {np.mean(1-np.diag(M)):.3f}")
    for q in (0,1,10,100,300,1000,3000,10000,100000):
        w,u=sl.eigh(np.diag(g)+q*M)
        ce=(lab[:,None]*u**2).sum(0); sp=np.sqrt(np.maximum(((lab**2)[:,None]*u**2).sum(0)-ce**2,0))
        inner=np.abs(ce-len(idx)/2)<0.35*len(idx)
        print(f"  eta/s={q:7d}: median spread {np.median(sp[inner]):8.2f}  max spread {sp[inner].max():8.2f}  min IPR {(u**4).sum(0)[inner].min():.4f}")
run(4.0,0.9)
run(1.3,0.05)
