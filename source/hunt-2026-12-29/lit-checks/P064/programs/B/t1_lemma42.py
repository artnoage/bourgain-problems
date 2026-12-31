# Test of Lemma 4.2: sup norm of W_p and the sum over k of the largest correlation, for random polynomials.
import numpy as np, random
from sympy import primerange
random.seed(1)
def W(p, coeffs):
    n = np.arange(p, dtype=object)
    v = np.zeros(p, dtype=object)
    for c in coeffs:           # coeffs highest first
        v = (v*n + c) % p
    cnt = np.bincount(v.astype(np.int64), minlength=p).astype(float)
    F = np.fft.fft(cnt).conj()/np.sqrt(p)    # sum_v cnt[v] e(a v/p)
    F[0] = 0
    return F
def test(p, coeffs, c):
    w = W(p, coeffs)
    j = np.arange(p)
    best = np.zeros(p)
    offdiag = 0.0
    base = w[(c*j) % p]
    for s in range(p):          # a = 0 without loss: replace j by j - a/c ; b - a = s
        prod = base*np.conj(w[(c*j + s) % p])
        f = np.abs(np.fft.fft(prod))
        best = np.maximum(best, f)
        if s: offdiag = max(offdiag, f.max())
    return np.abs(w).max(), best.sum()/p**1.5, offdiag/np.sqrt(p)
for d in (2,3,4,5):
    worst = [0,0,0]
    for p in list(primerange(d**3+1, d**3+60))[:8] + [211, 499]:
        for _ in range(3 if p < 200 else 1):
            coeffs = [random.randrange(1,p)] + [random.randrange(p) for _ in range(d)]
            if _ == 0: coeffs = [1]+[0]*d            # monomial
            c = random.randrange(1,p)
            r = test(p, coeffs, c)
            worst = [max(a,b) for a,b in zip(worst, r)]
    print("d=%d  max|W_p| = %.3f (2d-1=%d; Weil d-1=%d),  max sum_k sup_ab / p^1.5 = %.3f, max offdiag corr/sqrt p = %.3f (3d^2-3d+...=%d)"
          % (d, worst[0], 2*d-1, d-1, worst[1], worst[2], 3*d*d-3*d))
