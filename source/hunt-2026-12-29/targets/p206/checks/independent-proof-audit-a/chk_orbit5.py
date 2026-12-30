"""Step (D) of Prop. 5.3 (several primes), N=35, M=2 (42875 points), larger h so that every point has enough resonant lines; scaled form.
With one prime K_r alone every function lambda(x) sin 2Psi with an H_r-invariant lambda is almost in the kernel (many small eigenvalues);
with both primes only the constants lambda should remain."""
import numpy as np
from chk_orbit2 import build
from chk_orbit3 import run
TP=2*np.pi; rng=np.random.default_rng(5); n=35**3; Psi=rng.random(n)*TP
for h in (.3,.15):
    B5=build(35,2,Psi,5,h,30.,1/12); B7=build(35,2,Psi,7,h,30.,1/16)
    run('N=35 M=2 h=%.2f, prime 5 only'%h,[B5],n,Psi,k=6,tol=1e-3)
    run('N=35 M=2 h=%.2f, prime 7 only'%h,[B7],n,Psi,k=6,tol=1e-3)
    run('N=35 M=2 h=%.2f, primes 5 and 7'%h,[B5,B7],n,Psi,k=6,tol=1e-4)
