"""Audit: L(E) by a Fourier-Galerkin computation of the stationary measure in the adapted coordinates g of Theorem 1,
at E=0, in the bulk, in the critical window and at 2+lambda; compared with lambda^2/20736 <= L <= C lambda^{1/3}
and with the known asymptotics. Also ||g||, ||X_pm||, epsilon as claimed in Theorem 1. Floating point."""
import numpy as np
from math import gamma

def coords(E, l):
    if E < 0:
        g,R,eps,case = coords(-E,l); D=np.diag([1.,-1.]); return D@g@D, -D@R@D, eps, case
    c=E/2; k=max(abs(1-c*c)**.5, l**(2/3))
    g=np.array([[1,-c],[0,k]])/k**.5
    if 1-c*c>=l**(4/3): return g, np.array([[c,-k],[k,c]]), l/k, 1
    return g, np.eye(2), l**(1/3), 2

def L_of(E,l,N=768):
    g,R,eps,case=coords(E,l); gi=np.linalg.inv(g)
    At=[g@np.array([[E-l*v,-1],[1,0]])@gi for v in (1,-1)]
    X=[(np.linalg.inv(R)@A-np.eye(2))/eps for A in At]
    M=1<<15; th=2*np.pi*np.arange(M)/M
    ns=np.arange(-N,N+1)*2                      # functions on P^1: even frequencies
    T=np.zeros((len(ns),len(ns)),complex); logs=np.zeros(M)
    for A in At:
        x=A[0,0]*np.cos(th)+A[0,1]*np.sin(th); y=A[1,0]*np.cos(th)+A[1,1]*np.sin(th)
        tau=np.unwrap(np.arctan2(y,x)); logs+=.5*np.log(np.hypot(x,y))
        for i in range(0,len(ns),256):
            F=np.exp(1j*np.outer(ns[i:i+256],tau))
            T[:,i:i+256]+=.5*(np.fft.fft(F,axis=1)/M)[:,ns%M].T
    # c_n = int e_n dnu,  c_n = sum_m T_{mn} c_m ; c_0=1
    K=T.T-np.eye(len(ns)); z=N; idx=[i for i in range(len(ns)) if i!=z]
    c=np.zeros(len(ns),complex); c[z]=1
    c[idx]=np.linalg.solve(K[np.ix_(idx,idx)],-K[idx,z])
    lh=np.fft.fft(logs)/M
    L=np.real(np.sum(lh[ns%M]*c))
    return L, np.linalg.norm(g,2)*l**(1/3), max(np.linalg.norm(x,2) for x in X), eps, case, abs(c[[z+N//2,z+N]])

a0=(gamma(.75)/gamma(.25))**2
print("L(0)/lambda^2 predicted (band centre anomaly)", a0)
for l in (0.1,0.05,0.02,0.01,0.005):
    for nm,E in (("0",0.),("1e-3*l^2",1e-3*l*l),("l^2",l*l),("0.5",.5),("1",1.),("1.5",1.5),("2-l^(4/3)",2-l**(4/3)),("2-l^2",2-l*l),("2",2.),("2+l^(4/3)",min(2+l**(4/3),2+l)),("2+l",2+l),("-2-l",-2-l)):
        L,ng,nx,eps,case,tail=L_of(E,l)
        extra=f" L/(l^2/(2(4-E^2)))={L*2*(4-E*E)/l**2:.4f}" if abs(E)<1.9 else f" L/l^(2/3)={L/l**(2/3):.4f}"
        ok = (l*l/20736<=L) and ng<=2 and l*(1-1e-12)<=eps<=l**(1/3)*(1+1e-12)
        print(f"l={l:<6} E={nm:10} case {case} L={L:.6e} L/l^2={L/l**2:.4f} L/l^(1/3)={L/l**(1/3):.4f}{extra}  |g|l^(1/3)={ng:.3f} |X|={nx:.3f} tail={tail[0]:.1e},{tail[1]:.1e} {'ok' if ok else 'VIOLATION'}",flush=True)
