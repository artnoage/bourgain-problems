"""Check of (3.1): martingale expansion of the bilinear form B_w and the bound by maximal correlations.

Random alphabets V_l (sizes 2..4), random common marginals pi_l, random couplings pi_{l,w} with both marginals pi_l.
Everything is computed by full enumeration; 40 digits (mpmath) for the identity, numpy for the inequality.
"""
import itertools
import numpy as np
import mpmath as mp

rng = np.random.default_rng(1)
mp.mp.dps = 40


def random_coupling(n):
    """Return (pi, coupling) with both marginals equal to pi, entries as mpf (exact marginals up to 1e-38)."""
    # start with the diagonal coupling / independent coupling / random circulation: K = D + eps*C, C has zero row and column sums
    pi = rng.random(n) + 0.05
    pi = [mp.mpf(float(x)) for x in pi]
    s = sum(pi)
    pi = [x / s for x in pi]
    kind = rng.integers(3)
    if kind == 0:
        K = mp.matrix(n, n)
        for i in range(n):
            K[i, i] = pi[i]
    elif kind == 1:
        K = mp.matrix(n, n)
        for i in range(n):
            for j in range(n):
                K[i, j] = pi[i] * pi[j]
    else:
        t = mp.mpf(float(rng.random()))
        K = mp.matrix(n, n)
        for i in range(n):
            for j in range(n):
                K[i, j] = t * pi[i] * pi[j] + (1 - t) * (pi[i] if i == j else 0)
    # random moves preserving the marginals
    for _ in range(20):
        i, i2 = rng.choice(n, 2, replace=False)
        j, j2 = rng.choice(n, 2, replace=False)
        m = min(K[i, j], K[i2, j2])
        t = m * mp.mpf(float(rng.random()))
        K[i, j] -= t
        K[i2, j2] -= t
        K[i, j2] += t
        K[i2, j] += t
    for i in range(n):
        assert abs(sum(K[i, j] for j in range(n)) - pi[i]) < mp.mpf(10) ** (-35)
        assert abs(sum(K[j, i] for j in range(n)) - pi[i]) < mp.mpf(10) ** (-35)
    return pi, K


def maxcorr(pi, K):
    n = len(pi)
    A = np.array([[float(K[i, j]) / np.sqrt(float(pi[i]) * float(pi[j])) for j in range(n)] for i in range(n)])
    u = np.sqrt(np.array([float(x) for x in pi]))
    A = A - np.outer(u, u)
    return np.linalg.svd(A, compute_uv=False)[0]


worst = 0.0
for trial in range(300):
    L = int(rng.integers(1, 5))
    sizes = [int(rng.integers(2, 5)) if L < 4 else int(rng.integers(2, 4)) for _ in range(L)]
    data = [random_coupling(n) for n in sizes]
    pts = list(itertools.product(*[range(n) for n in sizes]))
    prob = {a: mp.fprod(data[l][0][a[l]] for l in range(L)) for a in pts}
    p = {a: mp.mpf(float(rng.normal())) for a in pts}
    q = {a: mp.mpf(float(rng.normal())) for a in pts}
    if trial % 3 == 0:  # indicator functions
        p = {a: mp.mpf(int(rng.random() < 0.4)) for a in pts}
        q = {a: mp.mpf(int(rng.random() < 0.6)) for a in pts}

    def cond(f, m):
        """conditional expectation given the first m coordinates"""
        num = {}
        den = {}
        for a in pts:
            num[a[:m]] = num.get(a[:m], mp.mpf(0)) + prob[a] * f[a]
            den[a[:m]] = den.get(a[:m], mp.mpf(0)) + prob[a]
        return {a: num[a[:m]] / den[a[:m]] for a in pts}

    def B(f, g):
        tot = mp.mpf(0)
        for a in pts:
            for b in pts:
                k = mp.fprod(data[l][1][a[l], b[l]] for l in range(L))
                if k:
                    tot += k * f[a] * g[b]
        return tot

    def norm(f):
        return mp.sqrt(sum(prob[a] * f[a] ** 2 for a in pts))

    if len(pts) > 40 and trial > 60:
        continue
    cp = [cond(p, m) for m in range(L + 1)]
    cq = [cond(q, m) for m in range(L + 1)]
    dp = [{a: cp[m + 1][a] - cp[m][a] for a in pts} for m in range(L)]
    dq = [{a: cq[m + 1][a] - cq[m][a] for a in pts} for m in range(L)]
    lhs = B(p, q)
    rhs = cp[0][pts[0]] * cq[0][pts[0]]
    terms = [B(dp[l], dq[l]) for l in range(L)]
    rhs += sum(terms)
    assert abs(lhs - rhs) < mp.mpf(10) ** (-30), (trial, lhs - rhs)
    # orthogonality
    assert abs(norm(p) ** 2 - cp[0][pts[0]] ** 2 - sum(norm(d) ** 2 for d in dp)) < mp.mpf(10) ** (-30)
    for l in range(L):
        r = maxcorr(*data[l])
        bound = r * float(norm(dp[l]) * norm(dq[l]))
        assert abs(float(terms[l])) <= bound + 1e-12, (trial, l, float(terms[l]), bound)
        if bound > 1e-9:
            worst = max(worst, abs(float(terms[l])) / bound)
    # mixed terms vanish
    for l in range(L):
        for m in range(L):
            if l != m:
                assert abs(B(dp[l], dq[m])) < mp.mpf(10) ** (-30)
print("(3.1) ok; largest quotient |B(D_l p, D_l q)| / (r_l |D_l p| |D_l q|) =", worst)
