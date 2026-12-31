# Cheap attempts to break the elementary inequalities in the proofs of Lemmas 7.1, 7.2 (exact rational arithmetic),
# and the size of the constant in Schur's test for the matrix 1/d_hj.  Evidence only, not part of a proof.
from fractions import Fraction as F
import itertools, random
import numpy as np
random.seed(1)

def case_gamma(kp, nA):
    s = sum(kp); xi = [F(x) - F(s, nA) for x in kp] + [-F(s, nA)]*(nA-len(kp))
    n2 = sum(x*x for x in xi); n1 = sum(abs(x) for x in xi)
    dot = sum(F(a)*b for a, b in zip(kp, xi))
    return dot, n2, n1, sum(xi)

worst = F(0); cnt = 0
# exhaustive for small K: k' with |k'|_1 <= K, #A = 2w-1 >= 2K (weaker than w >= 32K)
for K in range(1, 6):
    for nA in (2*K, 2*K+1, 64*K-1):
        for kp in itertools.product(range(-K, K+1), repeat=min(K, 4)):
            if not any(kp) or sum(map(abs, kp)) > K: continue
            dot, n2, n1, sm = case_gamma(kp, nA)
            assert dot == n2 and sm == 0 and n1 <= 4*n2 and 2*n2 >= sum(x*x for x in kp)
            worst = max(worst, n1/n2); cnt += 1
# random, large
for _ in range(3000):
    K = random.randint(1, 200); nA = random.choice([2*K, 2*K+1, 3*K, 64*K-1])
    kp = [0]*K
    for _ in range(K): kp[random.randrange(K)] += random.choice([1, 1, 1, -1])
    if not any(kp): continue
    dot, n2, n1, sm = case_gamma(kp, nA)
    assert dot == n2 and sm == 0 and n1 <= 4*n2
    worst = max(worst, n1/n2); cnt += 1
print("case (gamma):", cnt, "vectors, k.xi=|xi|^2, sum xi=0, max |xi|_1/|xi|^2 =", float(worst), "(paper uses <= 4)")

# Lemma 7.2: |xi|_1 <= |k|^2+2p^2, and the main term
worst = F(0)
for _ in range(20000):
    L = random.randint(1, 12); k = [random.randint(-4, 4) for _ in range(L)]
    if not any(k): continue
    p = sum(k); n1 = sum(map(abs, k)) + 2*abs(p); q = sum(x*x for x in k) + 2*p*p
    assert n1 <= q
    worst = max(worst, F(n1, q))
print("Lemma 7.2: max |xi|_1/(|k|^2+2p^2) =", float(worst))

# l2 norm of (1/d_hj), d_hj = max(<h>,<j>) for h != j, d_hh = 1
for R in (50, 200, 800, 2000):
    n = np.arange(-R, R+1); a = np.maximum(1, np.abs(n)).astype(float)
    Mx = 1/np.maximum(a[:, None], a[None, :]); np.fill_diagonal(Mx, 1.0)
    v = np.ones(len(n))
    for _ in range(400):
        w = Mx@v; lam = np.linalg.norm(w)/np.linalg.norm(v); v = w/np.linalg.norm(w)
    print("R=%d  norm of (1/d_hj) = %.4f" % (R, lam))
# weighted Schur constant  sup_j <j>^{1/2} sum_h <h>^{-1/2}/d_hj
R = 200000; h = np.arange(-R, R+1); a = np.maximum(1, np.abs(h)).astype(float)
best = 0
for j in list(range(0, 50))+[100, 1000, 10000]:
    jj = max(1, j); d = np.maximum(a, jj); d[j+R] = 1.0
    best = max(best, jj**0.5*np.sum(a**-0.5/d))
print("Schur constant (sum over |h|<=2e5) about %.3f" % best)
