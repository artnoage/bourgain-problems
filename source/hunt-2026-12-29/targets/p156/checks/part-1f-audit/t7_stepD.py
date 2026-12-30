# quick random test of step 4 of the second derivation: |q(xi)| >= 2^{-d} prod |xi-w_g|/max(1,|w_g|) if the largest coefficient of q has modulus 1
import numpy as np
rng=np.random.default_rng(3); worst=9e9
for _ in range(200000):
    d=int(rng.integers(1,9)); s=10.0**rng.uniform(-6,0,d+1)*np.where(rng.random(d+1)<.3,1,rng.random(d+1))
    c=(rng.normal(size=d+1)+1j*rng.normal(size=d+1))*s; c/=np.abs(c).max()
    w=np.roots(c)
    xi=(rng.normal()+1j*rng.normal())*10**rng.uniform(-3,3)
    if len(w) and rng.random()<.5: xi=w[rng.integers(len(w))]*(1+1e-2*(rng.normal()+1j*rng.normal()))
    lhs=abs(np.polyval(c,xi)); rhs=np.prod(np.abs(xi-w)/np.maximum(1,np.abs(w)))*2.0**(-d)
    if rhs>1e-9: worst=min(worst,lhs/rhs)
print('min of lhs/rhs over 200000 samples:',worst,'(must be >=1)')
