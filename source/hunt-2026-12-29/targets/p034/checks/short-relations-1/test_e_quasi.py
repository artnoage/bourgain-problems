"""
Item (e): quasi-independent sets with |A|/d(A) as large as possible, and the check that Theorem 1 does not contradict N_delta -> 0.
Theory: for A quasi-independent, int prod(1+Re(w_a a)) = 1 and E Re int (sum w_a a) conj(R) >= |A|/2, so [[A]] >= |A|/2, K(A) <= 4.
Blocks: A = disjoint union over i<=n of a copy of B in G_i (direct sum). For n -> infinity [[A]]/n -> E max_x Re sum_{b in B} w_b b(x)
(global phase is irrelevant because the law of (w_b) is rotation invariant). K_infinity(B) = (|B| / that expectation)^2.
"""
import numpy as np
rng = np.random.default_rng(3)
def Kinf(B, m, T=200000):
    x = np.arange(m)
    V = np.exp(2j*np.pi*np.outer(B, x)/m)     # |B| x m
    s = 0.0; n = 0
    for _ in range(max(1, T//20000)):
        w = np.exp(2j*np.pi*rng.random((20000, len(B))))
        s += (w @ V).real.max(axis=1).sum(); n += 20000
    return (len(B)/(s/n))**2
def quasi(B, m):
    import itertools
    for n in itertools.product((-1,0,1), repeat=len(B)):
        if any(n) and sum(c*b for c,b in zip(n,B)) % m == 0: return False
    return True
print("order 2 basis: K =", Kinf([1],2), "(pi^2/4 =", np.pi**2/4, ")")
print("order 3 basis: K =", Kinf([1],3))
for k in range(2, 11):
    B = [2**j for j in range(k)]; m = 2**k
    print(f"Z_{m}, B = 1,2,..,{2**(k-1)}: quasi-independent={quasi(B,m) if k<=9 else 'yes'}  K = {Kinf(B,m,60000 if k>7 else 200000):.3f}")
# exhaustive search over quasi-independent sets in small cyclic groups
import itertools
best = (0,None)
for m in range(2, 21):
    for r in range(1, 5):
        for B in itertools.combinations(range(1, m), r):
            if B[0] > m//2: break
            if quasi(B, m):
                K = Kinf(list(B), m, 20000)
                if K > best[0]: best = (K, (m, B))
print("largest K_infinity(B) found for quasi-independent B in Z_m, m<=20, |B|<=4:", best)
