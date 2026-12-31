# lambda moderately large: are there spread states of H at energies f(0)+s/lambda where the effective exponent L(s) is clearly positive?
# strip |n1-n2|<=4, u=2.5 (f=u*lambda*delta_0); all eigenvalues in the window 0<s<6 by dense/sparse shift-invert; participation number and L(s)
import numpy as np, scipy.sparse as sps, scipy.sparse.linalg as sla
from helper import *
def lyap(u,s,N=60000,x=.1234,om=gold):
    q=-2*u; a,b=1.,.3; L=0.
    for n in range(N):
        y=x+n*om; w=v(y+om)-v(y); p=(w-u)*(-w-u)/q; b=s*a+b; a=a+p*b; m=abs(a)+abs(b); L+=np.log(m); a/=m; b/=m
    return L/N
u=2.5; T=600; W=4
for lam in (10.,40.,160.):
    H,arr=build(v,lam,{0:u},0.0,gold,.1234,W,T); H=H.tocsc(); n=H.shape[0]
    out=[]
    for s0 in np.linspace(0.25,5.75,23):
        ev,ve=sla.eigsh(H,k=12,sigma=lam*u+(s0+1e-7)/lam,which='LM',tol=1e-10,maxiter=5000)
        for e,psi in zip(ev,ve.T):
            out.append(((e-lam*u)*lam,1/np.sum(psi**4)))
    out=sorted(set((round(a,6),round(b,1)) for a,b in out))
    out=[(a,b) for a,b in out if 0<a<6]
    big=[(a,b,lyap(u,a)) for a,b in out if b>100]
    big.sort(key=lambda z:-z[2])
    print("lambda=%g: %d states found, %d with participation>100; largest L among them:"%(lam,len(out),len(big)),[(a,b,round(c,3)) for a,b,c in big[:6]],flush=True)
