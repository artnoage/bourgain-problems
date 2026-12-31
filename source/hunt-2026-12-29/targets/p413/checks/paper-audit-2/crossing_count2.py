# same as crossing_count.py, small window; the f=0 values are compared with the exact list E_a(y0+xi)-E_b(y0-xi)
import numpy as np
from crossing_count import h,HQ,phi
import scipy.sparse.linalg as sla
def near(A,w,k0):
    ev=sla.eigsh(A,k=k0,sigma=1.234e-9,which='LM',return_eigenvectors=False)
    assert np.max(np.abs(ev))>w, "increase k"
    return np.sort(ev[np.abs(ev)<=w])
w=2e-3
y0=(0.5-phi)/2
for lam in (3.,4.,6.):
    for N in (20,40,60):
        for u in (0.,1.,lam/2,2.5*lam):
            row=[]
            for xi in (0.,1e-6,1e-5,3e-5,1e-4,3e-4,1e-3):
                Ep=np.linalg.eigvalsh(h(y0+xi,N,lam)); Em=np.linalg.eigvalsh(h(y0-xi,N,lam))
                D=Ep[:,None]-Em[None,:]
                diag=int(np.sum(np.abs(np.diag(D))<=w)); tot=int(np.sum(np.abs(D)<=w))
                c=len(near(HQ(xi,N,lam,u),w,k0=3*N+60))
                row.append(f"{xi:g}:{c}({diag}/{tot})")
            print(f"lam={lam:g} N={N} 2N+1={2*N+1} u={u:4.1f} |E|<={w:g}  xi:#H_Q (#a=b / #all pairs, f=0): "+"  ".join(row),flush=True)
