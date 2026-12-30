# Lemma 6 and (3.4)-type elimination: check gamma_k = (1/n) e(a-na) gamma_{nk} + Delta, |Delta|<=4, ||Delta||_2 <= C n sigma^2, for random laws nu with (N).
import numpy as np
rng=np.random.default_rng(3); worst=0;wD=0;wz=0
for trial in range(20000):
    m=rng.integers(2,30); Q=int(rng.integers(m,2000)); v=rng.integers(0,Q,m); pr=rng.dirichlet(np.ones(m)*rng.choice([.3,1,5]))
    t=rng.uniform(.01,.5); k=rng.integers(-3*Q,3*Q)
    if rng.random()<.6: k=int(rng.integers(-6,7)); v=rng.integers(0,max(2,Q//int(rng.integers(5,200))),m)
    E=lambda kk:np.exp(2j*np.pi*((kk*v)%Q)/Q)
    mu=(pr*E(k)).sum(); g=E(k)-mu; s=np.sqrt((pr*abs(g)**2).sum())
    if not (1e-9<s<t/2): continue
    L4=(pr*abs(g)**4).sum()**.25; Cs=L4/s
    a=np.angle(mu)/2/np.pi; ze=(k*v/Q-a+.5)%1-.5; n=int(np.floor(t/s)); assert n>=2 and 1/n<=2*s/t+1e-12
    z4=(pr*ze**4).sum()**.25; wz=max(wz,4*z4/((Cs+1)*s))
    gn=E(n*k)-(pr*E(n*k)).sum(); D=g-np.exp(2j*np.pi*(a-n*a))*gn/n
    wD=max(wD,abs(D).max()); worst=max(worst,np.sqrt((pr*abs(D)**2).sum())/(4*np.pi**2*(1+n)*z4**2+1e-300))
print('max |Delta|',wD,'(<=4); max ||Delta||_2/(4 pi^2 (1+n)||zeta||_4^2)=',worst,'(<=1); max 4||zeta||_4/((C_*+1) sigma)=',wz,'(<=1)')
