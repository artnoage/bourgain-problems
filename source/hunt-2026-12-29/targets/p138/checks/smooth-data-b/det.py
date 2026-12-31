# |det(1+T)| >= prod(1-t_n) for sum_c |T_nc| <= t_n (used in Lemma 10.1); and the Lipschitz/volume argument in a toy case
import numpy as np
rng=np.random.default_rng(1)
worst=9e9
for _ in range(20000):
    n=rng.integers(2,9)
    T=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    if rng.random()<0.5: T=T*(rng.random((n,n))<0.4)
    t=rng.random(n)*0.95
    s=np.abs(T).sum(1); s[s==0]=1
    T=T/s[:,None]*t[:,None]
    if rng.random()<0.3: T=-np.diag(t)*(1-1e-3)+T*1e-3
    worst=min(worst,abs(np.linalg.det(np.eye(n)+T))/np.prod(1-t))
print('min |det(1+T)|/prod(1-t) =',worst)
