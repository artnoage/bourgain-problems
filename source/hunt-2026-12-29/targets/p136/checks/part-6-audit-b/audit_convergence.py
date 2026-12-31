#!/usr/bin/env python3
"""Finding F2: convergence of the series (35.3) and of its vector field.
We evaluate the single terms of P (block j) on test vectors supported in block j.
  KdV: h^p-norm with weights (2 pi n)^(2p+1);  NLS: weights max(1,|n|)^(2p) (p=0: l^2).
sup over the unit ball of the j-th term does not tend to 0 for NLS (p=0), but it tends to 0 like j^-9 for KdV (degree 18, |v_n|<=(2 pi n)^(-1/2)|v|_0)."""
import math
def q(t):
    d = {}
    for a in (0, 4, 7, 11): d[t+a] = d.get(t+a, 0)+1
    for b in (1, 2, 9, 10): d[t+b] = d.get(t+b, 0)-1
    return d
def Y(j): return {n: 2*k for n, k in q(24*j+13).items()}
def term18(v, j):      # I_{s_j} Re zeta^{Y_{j+1}} for real zeta_n=v[n]/sqrt2 (all phases 0)
    s = 24*j+6
    val = v.get(s, 0)**2/2
    for n, k in Y(j+1).items(): val *= (abs(v.get(n, 0))/math.sqrt(2))**abs(k)
    return val
print("  j     sup-type value KdV (|v|_0=1)   NLS (|v|_l2=1)")
for j in (0, 1, 10, 100, 1000, 10000):
    modes = [24*j+6]+list(Y(j+1))
    # equal share of the norm for the 9 modes
    vk = {n: math.sqrt(1/9/(2*math.pi*n)) for n in modes}
    vn = {n: math.sqrt(1/9) for n in modes}
    assert abs(sum(2*math.pi*n*x*x for n, x in vk.items())-1) < 1e-12 and abs(sum(x*x for x in vn.values())-1) < 1e-12
    print("%6d   %.6e   (times (2 pi n)^9: %.6e)     %.6e" % (j, term18(vk, j), term18(vk, j)*math.prod(2*math.pi*n for n in modes), term18(vn, j)))
print("""
=> For KdV the tail of the series is uniformly small on bounded sets of h^0.
=> For NLS sup_{|v|<=r}|j-th term| = const*r^18 for every j: the series converges at every point (absolutely, sum <= C(1+|v|)^78*2|v|^2),
   uniformly on compact sets, but NOT uniformly on any ball of l^2.  Analyticity must be deduced from
   'partial sums holomorphic + uniformly bounded on bounded sets + pointwise convergence => limit holomorphic on every complex line (Cauchy formula,
   dominated convergence) and locally bounded => analytic'.  The same argument works for the vector field in h^p.""")
