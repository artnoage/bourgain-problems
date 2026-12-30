# Lemma 5 in high precision
import mpmath as mp, numpy as np
from hp import eigs
mp.mp.dps=90
rng=np.random.default_rng(5)
ra=rb=rc=mp.mpf(0); cnt=0; ident=mp.mpf(0); uniq=0; smallden=mp.inf
for trial in range(60):
    n=int(rng.integers(12,46)); law=[(0,1),(0,2),(-2,2),(0,0.3),(0,5)][trial%5]
    V=[mp.mpf(law[int(x)]) for x in rng.integers(0,2,n)]
    E,P=eigs(V,90); gam=min([mp.mpf(1)]+[E[i+1]-E[i] for i in range(n-1)])
    for z in range(1,n-1):          # Lambda'=[0,z], Lambda''=[z+1,n-1]
        E1,P1=eigs(V[:z+1],90)
        for k,l0 in enumerate(E1):
            psi=P1[k][z]
            if abs(psi)>gam/8: continue
            cand=[i for i in range(n) if abs(E[i]-l0)<=gam/4]
            assert len(cand)==1; uniq+=1
            i=cand[0]; e=E[i]; phi=P[i]
            g=mp.fsum(P1[j][z]**2/(E1[j]-l0) for j in range(z+1) if j!=k)
            # u^+ = phi(z+1), u^0=phi(z), phi(n)=0, phi(n-1)=1 at energy l0
            hi,lo=mp.mpf(0),mp.mpf(1)     # phi(y+1),phi(y) with y=n-1
            for y in range(n-1,z,-1):
                hi,lo=lo,(l0-V[y])*lo-hi
            up,u0=hi,lo
            den=u0+g*up; m=up/den
            smallden=min(smallden,abs(den)/mp.hypot(up,u0))
            # m(lambda0) computed independently from the resolvent of H^perp is tested through E below
            ra=max(ra,abs(e-l0)/(2/gam*psi**2))
            rb=max(rb,abs(e-l0-psi**2*m)/(8/gam**3*psi**4))
            rc=max(rc,abs(phi[z])/(3/gam*abs(psi)))
            cnt+=1
print("cases",cnt,"ratio (a) %s  (b) %s  (c) %s (all must be <=1)"%tuple(mp.nstr(x,6) for x in (ra,rb,rc)))
