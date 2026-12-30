# Pairing (4) of 26.9 for g != 1 and time averaged moments of e^{-itH} g(H) delta_x, by full diagonalization of a box.
import numpy as np, scipy.linalg as sl, time
from t2_prop11 import build
L=36; lam=3.0; th1=0.1234; k=0
def bump(z):
    out=np.zeros_like(z); m=abs(z)<1; out[m]=np.exp(1-1/(1-z[m]**2)); return out
for u in (0.7372,2.9131,1.6240):
    H,n=build(L,lam,th1,k,{0:u},'cos'); N=len(n); idx=L*N+L
    t0=time.time(); e,V=sl.eigh(H.toarray(),driver='evd',overwrite_a=True)
    n1=np.repeat(n,N); n2=np.tile(n,N); diag=(n1==n2); psi0=np.where(diag,(-1.0)**n1,0.0)
    dist=np.maximum(abs(n1),abs(n2)).astype(float)
    c=V[idx]; pv=psi0@V
    for w in (0.5,0.1):
        g=bump((e-u)/w)
        # exact pairing for several t
        err=max(abs(np.sum(pv*np.exp(-1j*t*e)*g*c)-np.exp(-1j*t*u)) for t in (0.0,1.7,13.0,200.0))
        # time averaged second moment
        res=[]
        for T in (16,64,256,1024):
            ts=(np.arange(160)+0.5)*T/160; mom=0; Ab=np.zeros(N*N,complex)
            coef=(g*c)[:,None]*np.exp(-1j*np.outer(e,ts))
            sel=abs(g)>0
            A=V[:,sel]@coef[sel]
            mom=np.mean((dist**2)@(abs(A)**2)); Ab=(A*np.exp(1j*ts*u)[None,:]).mean(axis=1)
            res.append("T=%d: M_2=%.3f |Abar|^2 T^.5=%.3f"%(T,mom,np.sum(abs(Ab)**2)*T**.5))
        print("u=%.4f width=%.1f  pairing error %.1e  norm g(H)delta=%.3f  "%(u,w,err,np.sqrt(np.sum((g*c)**2)))+"; ".join(res),flush=True)
    print("   time",round(time.time()-t0,1))
