"""Proposition 8.1.  W = F_2^m, m = 22, A = random set of n = 2^16 m different nonzero elements.
(8.3): max_{x != 0} |sum_{a in A} a(x)| <= n/64 by a fast Walsh-Hadamard transform.
(8.5): #{chi in W : |kappa^(chi)| > delta} >= c_delta 2^m for several kernels with |kappa^| >= 1/2 on at least half of A, delta = c_*,
       and for kernels that nearly violate the condition.
(8.4): only a check on random subspaces of small dimension spanned by elements of A (this is evidence, not a proof).
Remark after Proposition 8.1: the Riesz product of a basis."""
import math

import numpy as np

rng = np.random.default_rng(81)
m = 22
N = 1 << m
n = (1 << 16) * m
cs = math.exp(-2) / (3 * math.sqrt(2))


def wht(v):
    v = v.astype(np.float64).copy()
    h = 1
    while h < len(v):
        v = v.reshape(-1, 2 * h)
        a, b = v[:, :h].copy(), v[:, h:].copy()
        v[:, :h], v[:, h:] = a + b, a - b
        v = v.reshape(-1)
        h *= 2
    return v


A = 1 + rng.choice(N - 1, size=n, replace=False)
ind = np.zeros(N)
ind[A] = 1
S = wht(ind)
print("m = %d, n = %d, max over x != 0 of |sum a(x)| = %d,  n/64 = %d" % (m, n, np.abs(S[1:]).max(), n // 64))
assert np.abs(S[1:]).max() <= n / 64


def spectrum(points, weights, haar=0.):
    k = np.zeros(N)
    np.add.at(k, points, np.array(weights) * (1 - haar))
    k += haar / N
    return wht(k)


c = 1 / 576 - cs ** 2
print("c_delta = %.6f for delta = c_* = %.5f" % (c, cs))
kernels = {
    "unit mass": ([0], [1.], 0),
    "2 points": ([0, 5], [.5, .5], 0),
    "2 points, weights .7, .3": ([0, 77], [.7, .3], 0),
    "half unit mass, half Haar": ([0], [1.], .5),
    "3 points": ([0, 9, 1000], [1 / 3] * 3, 0),
    "5 points": (list(rng.integers(0, N, size=5)), [.2] * 5, 0),
    "3 points and Haar measure": (list(rng.integers(0, N, size=3)), [1 / 3] * 3, .2),
}
for r in (1, 2, 3):                                                     # Haar measure of a subgroup of order 2^r: kappa^ = 1 on 2^-r of W
    kernels["subgroup of order %d" % 2 ** r] = (list(range(2 ** r)), [2. ** -r] * 2 ** r, 0)
for name, (p, w, h) in kernels.items():
    k = spectrum(p, w, h)
    frac = (np.abs(k[A]) >= .5 - 1e-12).mean()
    big = (np.abs(k) > cs).mean()
    print("  %-28s share of A with |kappa^| >= 1/2: %.3f  %s  2^-m #{|kappa^| > delta} = %.4f" % (name, frac, "(8.1) holds" if frac >= .5 else "(8.1) fails", big))
    if frac >= .5:
        assert big >= c

mx = 0
for d in range(1, 11):
    for _ in range(200):
        B = rng.choice(A, size=d, replace=False)
        V = np.zeros(1, dtype=np.int64)
        for b in B:
            V = np.concatenate([V, V ^ b])
        V = np.unique(V)
        dim = int(round(math.log2(len(V))))
        mx = max(mx, ind[V].sum() / dim)
print("(8.4) largest |A n V|/dim V in 2000 random subspaces of dimension <= 10: %.1f   (n/N = %.3f; bound 2^17)" % (mx, n / N))

# remark: Riesz product over a basis (coordinates): kappa^(chi) = 2^-|chi|
wt = np.array([bin(i).count("1") for i in range(1 << 11)])
wt = (wt[:, None] + wt[None, :]).reshape(-1)
sz = int((2. ** -wt[1:] > cs).sum())
L = math.log2(1 / cs)
print("remark: |S_delta| = %d <= (1 + m)^{log2(1/delta)} = %.0f;  sums of fewer than %.2f elements: %d" % (sz, (1 + m) ** L, L, sum(math.comb(m, i) for i in range(1, m) if i < L)))
assert sz <= (1 + m) ** L and sz == sum(math.comb(m, i) for i in range(1, m) if i < L)
