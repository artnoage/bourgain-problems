# (12.3) by the known lemma on almost idempotents (Daws-Horvath, arXiv:1912.07108v2, Prop. 2.6): p = (G-1/2)s+1/2, s = sum binom(2n,n) r^n, must be 0.
# Matrices over the convolution algebra of the multipliers of L_s (coefficients on I_s); check only the coefficients (exact values at each n) and the constant.
import numpy as np
from math import comb, sqrt
rng = np.random.default_rng(5)
worst = 0; big = 0
for _ in range(2000):
    k = rng.integers(1,5); z = rng.normal(size=(k,k))+1j*rng.normal(size=(k,k))
    z *= 0.125*rng.uniform(0.2,1)/np.abs(z).sum(1).max()
    r = z-z@z; s = sum(comb(2*n,n)*np.linalg.matrix_power(r,n) for n in range(60))
    p = (z-np.eye(k)/2)@s+np.eye(k)/2
    worst = max(worst, np.abs(p).sum(1).max()); big = max(big, np.abs(p-z).sum(1).max())
print("max ||p^(n)|| = %.1e (must be 0);  max ||p^(n)-G^(n)|| = %.4f <= (1/8+1/2)((1-9/16)^(-1/2)-1) = %.4f" % (worst, big, 0.625*(1/sqrt(7/16)-1)))
