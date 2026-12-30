# illustration of the second derivation of step (4) of Prop. B.2: for eps>0 the operator -(i+eps)L has exactly n(L) eigenvalues
# with positive real part (counted in each angular sector), apart from the kernel.  d=2, cubic, vortices m=1,2.  Evidence only.
import numpy as np, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('vortex_spec.py').read().split("for m,lm in")[0])
for m,lmax in [(1,5),(2,8)]:
    R=vortex(m); I=np.eye(len(r)); print("m=%d"%m)
    for l in range(lmax+1):
        Hp=Dk(m+l)+I-2*np.diag(R**2); Hm=Dk(m-l)+I-2*np.diag(R**2); V=np.diag(R**2)
        nn=int(np.sum(np.linalg.eigvals(np.block([[Hp,-V],[-V,Hm]])).real<-1e-3)); txt=""
        for e in (0.3,0.1,0.03):
            A=np.block([[-(1j+e)*Hp,(1j+e)*V],[(-1j+e)*V,(1j-e)*Hm]]); mu=np.linalg.eigvals(A); mu=mu[(mu.real>-0.3*e)]; mu=mu[np.argsort(-mu.real)]
            txt+="  eps=%g: %s"%(e,", ".join("%.4f%+.4fi"%(z.real,z.imag) for z in mu))
        print(" l=%d n(L_l)=%d; eigenvalues of -(i+eps)L_l with Re>-0.3 eps:%s"%(l,nn,txt))
